#!/usr/bin/env python3
"""Gives a fast voice a little room: adds silence at the ends of sentences until the voice lasts --target seconds.

  python3 breathe.py voice.mp3 work/words.json [--target 61] [--max-add 0.4]

Run after align.py / tighten.py; rewrites voice.mp3 and work/words.json. Does nothing if the voice is already long enough.
"""
import argparse, json, os, subprocess
import numpy as np
ap = argparse.ArgumentParser(); ap.add_argument("voice"); ap.add_argument("words")
ap.add_argument("--target", type=float, default=61); ap.add_argument("--max-add", type=float, default=.4)
a = ap.parse_args(); SR = 44100
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", a.voice, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], check=True, capture_output=True).stdout, "float32").copy()
raw = json.load(open(a.words)); W = raw["words"] if isinstance(raw, dict) else raw
ends = [i for i in range(len(W) - 1) if W[i]["w"].rstrip('"”»')[-1:] in tuple(".?!…:") and W[i + 1]["s"] - W[i]["e"] > .12]
need = a.target - len(x) / SR
if need <= .3 or not ends: print(f"voice {len(x) / SR:.1f} s: long enough"); raise SystemExit
add, out, pos, shift = min(a.max_add, need / len(ends)), [], 0, 0.0
f = int(.012 * SR); ramp = np.linspace(1, 0, f, dtype="float32")
for i, w in enumerate(W):
    s, e = w["s"], w["e"]; w["s"], w["e"] = round(s + shift, 3), round(e + shift, 3)
    if i in ends:
        c = int((e + W[i + 1]["s"]) / 2 * SR); seg = x[pos:c].copy(); seg[-f:] *= ramp
        out += [seg, np.zeros(int(add * SR), "float32")]; x[c:c + f] *= ramp[::-1]; pos = c; shift += int(add * SR) / SR
out.append(x[pos:]); y = np.concatenate(out)
tmp = a.voice + ".tmp.mp3"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-i", "-", "-c:a", "libmp3lame", "-b:a", "192k", tmp], input=y.tobytes(), check=True)
os.replace(tmp, a.voice); json.dump(raw, open(a.words, "w"), ensure_ascii=False)
print(f"voice {len(x) / SR:.1f} s -> {len(y) / SR:.1f} s (+{add:.2f} s at {len(ends)} sentence ends)")
