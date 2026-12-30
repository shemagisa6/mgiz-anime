#!/usr/bin/env python3
"""In-between images: Blender renders every other frame, this makes the frame in the middle, and says which ones it could not make well.

  python tween.py <imgdir> <pairs.json> <redo.json> [--limit 0.35] [--move 30]

pairs.json: [[before, middle, after], ...] frame numbers of the same shot. Writes f_<middle>.jpg.
When the two warped neighbours disagree somewhere (object that appears...) or when things move more than --move pixels, the middle frame goes to redo.json and Blender renders it for real.
Model: RIFE (MIT licence, github.com/hzwer/ECCV2022-RIFE), weights in /opt/rife (tools/setup_tween.sh). Runs with VoiceStudio's Python (torch CPU).
"""
import sys, json, os, time
import numpy as np, torch, torch.nn as nn, torch.nn.functional as F
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
from safetensors.torch import load_file

d, pairs, redo = sys.argv[1:4]; opt = lambda k, d: float(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
LIMIT, MOVE = opt('--limit', .35), opt('--move', 30)
torch.set_num_threads(int(os.environ.get('THREADS', os.cpu_count())))


def conv(a, b, s=1): return nn.Sequential(nn.Conv2d(a, b, 3, s, 1), nn.PReLU(b))
def up(c, o): return nn.Sequential(nn.ConvTranspose2d(c, c // 2, 4, 2, 1), nn.PReLU(c // 2), nn.ConvTranspose2d(c // 2, o, 4, 2, 1))
def rs(x, k): return F.interpolate(x, scale_factor=k, mode='bilinear', align_corners=False) if k != 1 else x


class Block(nn.Module):
    def __init__(s, n, c=90):
        super().__init__(); s.conv0 = nn.Sequential(conv(n, c // 2, 2), conv(c // 2, c, 2))
        for i in range(4): setattr(s, f'convblock{i}', nn.Sequential(conv(c, c), conv(c, c)))
        s.conv1, s.conv2 = up(c, 4), up(c, 1)

    def forward(s, x, flow, k):
        f = s.conv0(torch.cat((rs(x, 1 / k), rs(flow, 1 / k) / k), 1))
        for i in range(4): f = getattr(s, f'convblock{i}')(f) + f
        return rs(s.conv1(f), k) * k, rs(s.conv2(f), k)


def warp(x, fl):
    h, w = fl.shape[2:]
    gy, gx = torch.meshgrid(torch.linspace(-1, 1, h), torch.linspace(-1, 1, w), indexing='ij')
    g = torch.stack((gx[None] + fl[:, 0] / ((w - 1) / 2), gy[None] + fl[:, 1] / ((h - 1) / 2)), 3)
    return F.grid_sample(x, g, mode='bilinear', padding_mode='border', align_corners=True)


class Net(nn.Module):
    def __init__(s): super().__init__(); s.block0, s.block1, s.block2, s.block_tea = Block(11), Block(11), Block(11), Block(14)

    def forward(s, a, b):  # the motion is found on half-size pictures, then the full-size ones are moved
        A, B = F.avg_pool2d(a, 2), F.avg_pool2d(b, 2); fl = A.new_zeros(A.shape[0], 4, *A.shape[2:]); m = fl[:, :1]; wa, wb = A, B
        for bl, k in ((s.block0, 4), (s.block1, 2), (s.block2, 1)):
            f0, m0 = bl(torch.cat((wa, wb, m), 1), fl, k); f1, m1 = bl(torch.cat((wb, wa, -m), 1), fl[:, [2, 3, 0, 1]], k)
            fl = fl + (f0 + f1[:, [2, 3, 0, 1]]) / 2; m = m + (m0 - m1) / 2; wa, wb = warp(A, fl[:, :2]), warp(B, fl[:, 2:])
        bad = F.avg_pool2d((wa - wb).abs().mean(1, keepdim=True), 12, 6).amax().item()  # worst 24 px patch where the two sides disagree
        mv = F.avg_pool2d((fl[:, :2] ** 2).sum(1, keepdim=True).sqrt(), 8).flatten().quantile(.98).item() * 2  # how far things move, in pixels
        fl = rs(fl, 2) * 2; m = torch.sigmoid(rs(m, 2)); return warp(a, fl[:, :2]) * m + warp(b, fl[:, 2:]) * (1 - m), bad, mv


net = Net(); net.load_state_dict(load_file('/opt/rife/flownet.safetensors')); net.eval()
P = json.load(open(pairs)); name = lambda f: os.path.join(d, f'f_{f:05d}.jpg'); cache = {}; out = []; t0 = time.time()


def load(f):
    if f not in cache:
        if len(cache) > 3: cache.pop(next(iter(cache)))
        x = torch.from_numpy(np.asarray(Image.open(name(f)).convert('RGB')).copy()).permute(2, 0, 1)[None].float() / 255
        h, w = x.shape[2:]; cache[f] = (F.pad(x, (0, -w % 64, 0, -h % 64), 'replicate'), h, w)
    return cache[f]


def sharp(x): return (x.float() - F.avg_pool2d(F.pad(x.float(), (1, 1, 1, 1), 'replicate'), 3, 1)).abs().mean().item()


with torch.inference_mode():
    for i, (a, m, b) in enumerate(P):
        if os.path.exists(name(m)): continue
        (A, h, w), (B, _, _) = load(a), load(b)
        with torch.autocast('cpu', torch.bfloat16): r, bad, mv = net(A, B)
        if '--stats' in sys.argv: print(m, round(bad, 4), round(mv, 1))
        if bad > LIMIT or mv > MOVE: out.append(m); continue
        k = min(.9, max(0, 1.6 * ((sharp(A) + sharp(B)) / 2 / max(1e-6, sharp(r)) - 1))); r = r.float(); r = r + k * (r - F.avg_pool2d(F.pad(r, (1, 1, 1, 1), 'replicate'), 3, 1))  # as crisp as its neighbours, or the picture would pulse
        im = Image.fromarray((r[0, :, :h, :w].float().clamp(0, 1) * 255 + .5).byte().permute(1, 2, 0).numpy()); im.save(name(m) + '.tmp', 'JPEG', quality=95, subsampling=0); os.replace(name(m) + '.tmp', name(m))
json.dump(out, open(redo, 'w'))
print(f'in-between: {len(P)} images, {len(out)} to render for real, {(time.time() - t0) / max(1, len(P)):.2f} s each', flush=True)
