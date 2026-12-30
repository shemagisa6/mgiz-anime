#!/usr/bin/env python3
"""Blender (Cycles, CPU) renderer for Blocky World. Called by render.mjs blender / blender-stills.

  python blender_render.py <scene.jsonl> <outdir> [--size 720x1280] [--samples 2] [--frames 0-99,120] [--threads 4] [--tween]

scene.jsonl = one line per frame, written by window.exportFrame (engine.js): what changed since the frame before.
Every box becomes a rounded, slightly glossy "toy" block; soft sun, sky light, contact shadows.
Writes <outdir>/f_00000.jpg; frames already there are skipped, so a stopped render can simply be run again.
"""
import sys, os, json, base64, math, time, argparse
import zlib
import numpy as np
import bpy, bmesh
from mathutils import Matrix, Vector

ap = argparse.ArgumentParser()
ap.add_argument('scene'); ap.add_argument('out')
ap.add_argument('--size', default='720x1280'); ap.add_argument('--samples', type=int, default=3)
ap.add_argument('--frames', default=''); ap.add_argument('--threads', type=int, default=0)
ap.add_argument('--tween', action='store_true')  # render 1 image out of 2 or 4, tools/tween.py makes the ones in between; those it is not sure of are rendered too
a = ap.parse_args(sys.argv[1:])
W, H = map(int, a.size.split('x'))
os.makedirs(a.out, exist_ok=True)
texdir = os.path.join(a.out, 'tex'); os.makedirs(texdir, exist_ok=True)

want = None
if a.frames:
    want = set()
    for p in a.frames.split(','):
        s, _, e = p.partition('-'); want.update(range(int(s), int(e or s) + 1))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
C = sc.cycles
sc.render.engine = 'CYCLES'; C.device = 'CPU'
C.samples = a.samples; C.use_adaptive_sampling = False
C.use_denoising = True; C.denoiser = 'OPENIMAGEDENOISE'; C.denoising_quality = 'FAST'; C.denoising_prefilter = 'NONE'
C.max_bounces = 2; C.diffuse_bounces = 1; C.glossy_bounces = 1; C.transmission_bounces = 0; C.transparent_max_bounces = 6
C.caustics_reflective = C.caustics_refractive = False; C.sample_clamp_indirect = 4; C.sample_clamp_direct = 12
C.pixel_filter_type = 'BLACKMAN_HARRIS'
C.use_light_tree = False
sc.render.use_persistent_data = True
if a.threads: sc.render.threads_mode = 'FIXED'; sc.render.threads = a.threads
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = W, H, 100
sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 95
VT = os.environ.get('VT', 'Khronos PBR Neutral'); sc.view_settings.view_transform = VT
if os.environ.get('LK'): sc.view_settings.look = os.environ['LK']
EV = float(os.environ.get('EV', -.2))


def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)


# ---------- world, sun, fill, camera ----------
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
N, L = w.node_tree.nodes, w.node_tree.links; N.clear()
tc = N.new('ShaderNodeTexCoord'); sep = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sep.inputs[0])


def ramp(lo, hi):
    m = N.new('ShaderNodeMapRange'); m.interpolation_type = 'SMOOTHSTEP'; m.inputs[1].default_value = lo; m.inputs[2].default_value = hi
    L.new(sep.outputs[1], m.inputs[0])
    x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(m.outputs[0], x.inputs[0]); return x


mSky, mAmb = ramp(-.05, .55), ramp(-1, 1)
bSky, bAmb = N.new('ShaderNodeBackground'), N.new('ShaderNodeBackground')
L.new(mSky.outputs[2], bSky.inputs[0]); L.new(mAmb.outputs[2], bAmb.inputs[0])
lp = N.new('ShaderNodeLightPath'); mx = N.new('ShaderNodeMixShader'); wo = N.new('ShaderNodeOutputWorld')
L.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); L.new(bAmb.outputs[0], mx.inputs[1]); L.new(bSky.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], wo.inputs[0])
w.cycles.sampling_method = 'NONE'


def light(kind):
    d = bpy.data.lights.new(kind, kind); o = bpy.data.objects.new(kind, d); sc.collection.objects.link(o); return o


sun = light('SUN'); sun.data.angle = math.radians(5)
fill = light('POINT'); fill.data.shadow_soft_size = .6
rim = light('SUN'); rim.data.angle = math.radians(20)  # soft back light: detaches the characters from the background
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.sensor_fit = 'VERTICAL'; cam.data.clip_start = .05; cam.data.clip_end = 3000
FOG = bpy.data.node_groups.new('fog', 'ShaderNodeTree')  # same linear fog as the preview
FOG.interface.new_socket('S', in_out='INPUT', socket_type='NodeSocketShader'); FOG.interface.new_socket('S', in_out='OUTPUT', socket_type='NodeSocketShader')
fi, fo = FOG.nodes.new('NodeGroupInput'), FOG.nodes.new('NodeGroupOutput')
fc = FOG.nodes.new('ShaderNodeCameraData'); fm = FOG.nodes.new('ShaderNodeMapRange'); fe = FOG.nodes.new('ShaderNodeEmission'); fx = FOG.nodes.new('ShaderNodeMixShader')
flp = FOG.nodes.new('ShaderNodeLightPath'); fmul = FOG.nodes.new('ShaderNodeMath'); fmul.operation = 'MULTIPLY'
FOG.links.new(fc.outputs['View Distance'], fm.inputs[0]); FOG.links.new(fm.outputs[0], fmul.inputs[0]); FOG.links.new(flp.outputs['Is Camera Ray'], fmul.inputs[1])
FOG.links.new(fmul.outputs[0], fx.inputs[0]); FOG.links.new(fi.outputs[0], fx.inputs[1]); FOG.links.new(fe.outputs[0], fx.inputs[2]); FOG.links.new(fx.outputs[0], fo.inputs[0])


def aim(o, d):  # light shining along -d
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector(d).to_track_quat('Z', 'Y')


def apply_look(fr):
    k = fr['look']; night = bool(k.get('night'))
    mSky.inputs[6].default_value = (*lin(k['bottom']), 1); mSky.inputs[7].default_value = (*lin(k['top']), 1)
    bSky.inputs[1].default_value = 1.15
    mAmb.inputs[6].default_value = (*lin(k['hemi'][1]), 1); mAmb.inputs[7].default_value = (*lin(k['hemi'][0]), 1)
    bAmb.inputs[1].default_value = (k['hemi'][2] + k['amb']) * .72
    sun.data.color = lin(k['sun'][0]); sun.data.energy = k['sun'][1] * 1.5; aim(sun, fr['sun'])
    s = fr['sun']; rim.data.color = lin(k['hemi'][0]); rim.data.energy = .5 if night else .7; aim(rim, (-s[0], .7, -abs(s[2]) - .4))
    fl = fr['fill']; fill.hide_render = not fl
    if fl: fill.data.color = lin(fl['c']); fill.data.energy = fl['i'] * 9; fill.location = fl['p']
    fm.inputs[1].default_value, fm.inputs[2].default_value = k['fog'][1], k['fog'][2]
    fe.inputs[0].default_value = (*lin(k['fog'][0]), 1); fe.inputs[1].default_value = 1.1
    sc.view_settings.exposure = math.log2(k['exp']) + (.7 if night else .25) + EV


# ---------- textures, materials, geometry ----------
IMG, MAT, MATD, GEO = {}, {}, {}, {}


def material(k):
    if k in MAT: return MAT[k]
    d = MATD[k]; m = bpy.data.materials.new(k); m.use_nodes = True; T = m.node_tree; n, l = T.nodes, T.links
    n.clear(); out = n.new('ShaderNodeOutputMaterial'); col = (*lin(d['c']), 1); alpha = d['o']; tx = None
    if d['map']:
        tx = n.new('ShaderNodeTexImage'); tx.image = IMG[d['map']]; tx.interpolation = 'Linear'
        uv = n.new('ShaderNodeUVMap'); mp = n.new('ShaderNodeMapping'); mp.inputs[3].default_value = (*d['rep'], 1); l.new(uv.outputs[0], mp.inputs[0]); l.new(mp.outputs[0], tx.inputs[0])
        mul = n.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'; mul.inputs[0].default_value = 1; mul.inputs[7].default_value = col; l.new(tx.outputs[0], mul.inputs[6])
    cloud = d['basic'] and .9 <= alpha < 1 and not tx
    glow = d['e'] and d['ei'] > 0 and d['e'] != '#000000'
    if d['basic'] and not cloud:
        sh = n.new('ShaderNodeEmission'); sh.inputs[0].default_value = col; sh.inputs[1].default_value = 1.0
        if tx: l.new(mul.outputs[2], sh.inputs[0])
    else:
        sh = n.new('ShaderNodeBsdfPrincipled'); sh.inputs['Base Color'].default_value = col
        sh.inputs['Roughness'].default_value = .2 if alpha < .9 else .5; sh.inputs['Specular IOR Level'].default_value = .35
        if tx: l.new(mul.outputs[2], sh.inputs['Base Color'])
        if glow: sh.inputs['Emission Color'].default_value = (*lin(d['e']), 1); sh.inputs['Emission Strength'].default_value = d['ei'] * 1.6
        if cloud: sh.inputs['Emission Color'].default_value = col; sh.inputs['Emission Strength'].default_value = .45; alpha = 1
    last = sh.outputs[0]
    if d['fog'] and not d['basic']:
        g = n.new('ShaderNodeGroup'); g.node_tree = FOG; l.new(last, g.inputs[0]); last = g.outputs[0]
    if d['tr'] and (tx or alpha < 1):
        t = n.new('ShaderNodeBsdfTransparent'); x = n.new('ShaderNodeMixShader'); x.inputs[0].default_value = alpha
        if tx: l.new(tx.outputs[1], x.inputs[0])
        l.new(t.outputs[0], x.inputs[1]); l.new(last, x.inputs[2]); last = x.outputs[0]
    l.new(last, out.inputs[0]); m.cycles.emission_sampling = 'AUTO' if glow and d['ei'] >= 1 else 'NONE'
    MAT[k] = m; return m


# three.js BoxGeometry faces in order +x -x +y -y +z -z, with its UV corners
BOXF = [((1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)), ((-1, 1, -1), (-1, 1, 1), (-1, -1, -1), (-1, -1, 1)),
        ((-1, 1, -1), (1, 1, -1), (-1, 1, 1), (1, 1, 1)), ((-1, -1, 1), (1, -1, 1), (-1, -1, -1), (1, -1, -1)),
        ((-1, 1, 1), (1, 1, 1), (-1, -1, 1), (1, -1, 1)), ((1, 1, -1), (-1, 1, -1), (1, -1, -1), (-1, -1, -1))]


def box_geo(dim, r):
    """verts, polys (quads/tris as index lists), uvs per corner, material group per poly, smooth per poly"""
    mn = min(dim)
    char = r > 0
    if not char: r = 0 if mn < .03 else min(.045, mn * .16)
    r = min(r, mn * .47)
    if char and mn >= 2:  # giant blocks: same black overlap, bigger hair
        e = .02 + .013 * (zlib.crc32(repr([round(x, 2) for x in dim]).encode()) % 23); dim = [x - e for x in dim]
    if not char and mn >= .03:  # boxes that share a face plane (door frames, signs, keys) went black where they overlap: shrink each size by its own hair
        e = .0008 + .0011 * (zlib.crc32(repr([round(x, 3) for x in dim]).encode()) % 5); dim = [x - e for x in dim]
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new('uv'); vs = {}
    for i, f in enumerate(BOXF):
        q = []
        for c in f:
            if c not in vs: vs[c] = bm.verts.new([c[j] * dim[j] / 2 for j in range(3)])
            q.append(vs[c])
        fa = bm.faces.new((q[0], q[2], q[3], q[1])); fa.material_index = i
        for lo, u in zip(fa.loops, ((0, 1), (0, 0), (1, 0), (1, 1))): lo[uvl].uv = u
    bm.normal_update()
    if r > 0:
        res = bmesh.ops.bevel(bm, geom=list(bm.edges), offset=r, offset_type='OFFSET', segments=5 if char else 2, profile=.5, affect='EDGES', clamp_overlap=True)
        for f in res['faces']: f.smooth = True
        if char:
            for f in bm.faces: f.smooth = True
    bm.verts.index_update()
    v = np.array([x.co[:] for x in bm.verts], np.float32)
    P = [[x.index for x in f.verts] for f in bm.faces]; U = [lo[uvl].uv[:] for f in bm.faces for lo in f.loops]
    g = [f.material_index for f in bm.faces]; s = [f.smooth for f in bm.faces]; bm.free()
    return v, P, U, g, s


def raw_geo(d):
    v = np.array(d['p'], np.float32).reshape(-1, 3); uv = np.array(d['uv'], np.float32).reshape(-1, 2) if d['uv'] else np.zeros((len(v), 2))
    idx = d['i'] or list(range(len(v)))
    P = [idx[i:i + 3] for i in range(0, len(idx), 3)]
    return v, P, [tuple(uv[j]) for p in P for j in p], [0] * len(P), [bool(d.get('s'))] * len(P)


def mesh_from(parts):
    """parts: [(geo, matrix4x4 or None, [mat keys])] -> one mesh with one slot per material"""
    me = bpy.data.meshes.new('m'); slots, sl = [], {}
    V, LI, LS, MI, SM, UV = [], [], [], [], [], []; vo = lo = 0
    for (v, P, U, g, s), M, mk in parts:
        V.append(v if M is None else v @ M[:3, :3].T + M[:3, 3])
        ids = []
        for k in mk:
            if k not in sl: sl[k] = len(slots); slots.append(k)
            ids.append(sl[k])
        for p, gi in zip(P, g):
            LS.append(lo); lo += len(p); LI.extend(i + vo for i in p); MI.append(ids[gi] if gi < len(ids) else ids[0])
        SM.extend(s); UV.extend(U); vo += len(v)
    V = np.concatenate(V).astype(np.float32)
    me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel())
    me.loops.add(len(LI)); me.loops.foreach_set('vertex_index', np.array(LI, np.int32))
    me.polygons.add(len(LS)); me.polygons.foreach_set('loop_start', np.array(LS, np.int32)); me.polygons.foreach_set('material_index', np.array(MI, np.int32)); me.polygons.foreach_set('use_smooth', np.array(SM, bool))
    u = me.uv_layers.new(name='uv'); u.data.foreach_set('uv', np.array(UV, np.float32).ravel())
    for k in slots: me.materials.append(material(k))
    me.update(calc_edges=True); return me


# ---------- read the scene ----------
frames, shots = [], {}
t0 = time.time()
with open(a.scene) as fh:
    for line in fh:
        fr = json.loads(line)
        for k, u in fr['texs'].items():
            p = os.path.join(texdir, k + '.png')
            with open(p, 'wb') as f: f.write(base64.b64decode(u.split(',')[1]))
            IMG[k] = bpy.data.images.load(p)
        MATD.update(fr['mats'])
        for k, d in fr['geos'].items(): GEO[k] = box_geo(d['box'], d['r']) if 'box' in d else raw_geo(d)
        for i, e in fr['set'].items(): e[2] = np.array(e[2], np.float32).reshape(4, 4).T
        fr['texs'] = fr['mats'] = fr['geos'] = None
        frames.append(fr); shots.setdefault(fr['shot'], []).append(len(frames) - 1)
print(f'scene: {len(frames)} frames, {len(shots)} shots, {len(GEO)} shapes, {len(MATD)} materials, read in {time.time() - t0:.1f}s', flush=True)

# what moves inside each shot (the rest is welded into one mesh per shot: much faster)
moving = {}
for s, idx in shots.items():
    m = set()
    for i in idx[1:]: m.update(frames[i]['set']); m.update(map(str, frames[i]['gone']))
    moving[s] = m

state = {}          # id -> [geo, mats, matrix, cast]
objs = {}           # id -> blender object of a moving part
meshes = {}         # (geo, mats) -> mesh
statics = {}        # signature -> [objects]
inst = {}           # particles
shown, cur = [], None


def moving_obj(i, e):
    key = (e[0], tuple(e[1])); o = objs.get(i)
    if key not in meshes: meshes[key] = mesh_from([(GEO[e[0]], None, e[1])])
    if o is None: o = objs[i] = bpy.data.objects.new('o' + i, meshes[key]); sc.collection.objects.link(o)
    elif o.data is not meshes[key]: o.data = meshes[key]
    o.visible_shadow = bool(e[3])
    o.matrix_world = Matrix(e[2].tolist()); o.hide_render = False


def enter(s):
    global shown
    for o in shown: o.hide_render = True
    for o in objs.values(): o.hide_render = True
    st = [(i, e) for i, e in state.items() if i not in moving[s]]
    sig = hash(tuple((e[0], tuple(e[1]), e[2].tobytes()) for i, e in st))
    if sig not in statics:
        if len(statics) > 6:  # keep memory flat on long stories
            old = next(iter(statics))
            for o in statics.pop(old): me = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me)
        L_ = []
        for cast in (1, 0):
            parts = [(GEO[e[0]], e[2], e[1]) for i, e in st if e[3] == cast]
            if parts:
                o = bpy.data.objects.new('static', mesh_from(parts)); o.visible_shadow = bool(cast); sc.collection.objects.link(o); L_.append(o)
        statics[sig] = L_
    shown = statics[sig]
    for o in shown: o.hide_render = False
    for i in moving[s]:
        if i in state: moving_obj(i, state[i])


CUBE = np.array([[x, y, z] for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)], np.float32)
CF = np.array([[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]])


def particles(fr):
    for k, o in inst.items():
        if k not in fr['inst']: o.hide_render = True
    for k, d in fr['inst'].items():
        M = np.array(d['m'], np.float32).reshape(-1, 4, 4); ok = np.abs(M[:, :3, :3]).sum((1, 2)) > .004; M = M[ok]
        V = (np.einsum('vj,njk->nvk', CUBE, M[:, :3, :3]) + M[:, None, 3, :3]).reshape(-1, 3); n = len(M)
        F = (CF[None] + 8 * np.arange(n)[:, None, None]).reshape(-1, 4)
        me = bpy.data.meshes.new('p'); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel().astype(np.int32))
        me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, 4, dtype=np.int32))
        mk = 'p' + d['c'] + ('c' if d['col'] else '')
        if mk not in MAT:
            m = MAT[mk] = bpy.data.materials.new(mk); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = b.inputs['Emission Color'].default_value = (*lin(d['c']), 1); b.inputs['Emission Strength'].default_value = .6
            m.cycles.emission_sampling = 'NONE'
            if d['col']:
                at = m.node_tree.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'col'
                for s in ('Base Color', 'Emission Color'): m.node_tree.links.new(at.outputs[0], b.inputs[s])
        me.materials.append(MAT[mk])
        if d['col']:
            cl = np.array(d['col'], np.float32).reshape(-1, 3)[:len(ok)][ok]; at = me.attributes.new('col', 'FLOAT_COLOR', 'FACE')
            at.data.foreach_set('color', np.concatenate([np.repeat(cl, 6, 0), np.ones((len(F), 1))], 1).astype(np.float32).ravel())
        me.update(calc_edges=True)
        o = inst.get(k)
        if o is None: o = inst[k] = bpy.data.objects.new('part', me); sc.collection.objects.link(o)
        else: old = o.data; o.data = me; bpy.data.meshes.remove(old)
        o.hide_render = False


path = lambda fr: os.path.join(a.out, f"f_{fr['f']:05d}.jpg")
devnull = os.open(os.devnull, os.O_WRONLY); real = os.dup(1)


def render(ns, what):
    """Renders the frames ns (positions in the scene file) that are not there yet."""
    global cur
    todo = {n for n in ns if not os.path.exists(path(frames[n]))}
    last = max(todo) if todo else -1; done = 0; t0 = tl = time.time(); state.clear(); cur = None
    for n, fr in enumerate(frames):
        if n > last: break
        new = fr['shot'] != cur
        for i in fr['gone']: state.pop(str(i), None)
        for i, e in fr['set'].items(): state[i] = e
        if new: cur = None
        if n not in todo: continue
        if cur is None: cur = fr['shot']; enter(cur)
        else:
            for i in moving[cur]:
                if i in state: moving_obj(i, state[i])
                elif i in objs: objs[i].hide_render = True
        particles(fr); apply_look(fr)
        cam.matrix_world = Matrix(np.array(fr['cam']).reshape(4, 4).T.tolist()); cam.data.angle = math.radians(fr['fov'])
        p = path(fr); tmp = p[:-4] + '.part.jpg'; sc.render.filepath = tmp
        sys.stdout.flush(); os.dup2(devnull, 1)
        try: bpy.ops.render.render(write_still=True)
        finally: os.dup2(real, 1)
        os.replace(tmp, p); done += 1
        if time.time() - tl > 20 or done == len(todo):
            tl = time.time(); r = (tl - t0) / done; print(f'blender {what}: {done}/{len(todo)} images  {r:.2f} s/image  eta {(len(todo) - done) * r / 60:.1f} min', flush=True)


def jumps():
    """Frames where something changes at once (mouth, blink, object that appears): no in-between can guess those from far away."""
    out, st, shot = set(), {}, None
    for n, fr in enumerate(frames):
        same = fr['shot'] == shot; shot = fr['shot']
        if same and fr['gone']: out.add(n)
        for i in fr['gone']: st.pop(str(i), None)
        for i, e in fr['set'].items():
            v = (e[0], tuple(e[1]))
            if same and st.get(i) != v: out.add(n)
            st[i] = v
        if fr['inst']: out.add(n)   # confetti, snow, sparkles
    return out


def tween(tr, limit, move, what):
    """tr: [(before, middle, after)] -> the middles that must be rendered for real"""
    import subprocess
    tr = [t for t in tr if not os.path.exists(path(frames[t[1]]))]
    if not tr: return []
    pj, rj = os.path.join(a.out, 'pairs.json'), os.path.join(a.out, 'redo.json'); num = {frames[t[1]]['f']: t[1] for t in tr}
    json.dump([[frames[x]['f'] for x in t] for t in tr], open(pj, 'w')); print(what, end=' ', flush=True)
    subprocess.run([os.environ.get('TWEEN_PY', '/opt/voicestudio/app/.venv/bin/python'), os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tween.py'), a.out, pj, rj, '--limit', str(limit), '--move', str(move)], check=True)
    return [num[f] for f in json.load(open(rj))]


ok = [n for n, fr in enumerate(frames) if want is None or fr['f'] in want]
if not a.tween: render(ok, 'all')
else:
    J = jumps(); keys, t4, t2 = set(), [], []
    for s, idx in shots.items():
        idx = [n for n in idx if want is None or frames[n]['f'] in want]; i, z = 0, len(idx) - 1
        while i < z:
            keys.add(idx[i]); st = 4 if i + 4 <= z and not any(x in J for x in idx[i + 1:i + 5]) else 2 if i + 2 <= z else 1
            if st == 4: t4.append((idx[i], idx[i + 2], idx[i + 4])); t2 += [(idx[i], idx[i + 1], idx[i + 2]), (idx[i + 2], idx[i + 3], idx[i + 4])]
            elif st == 2: t2.append((idx[i], idx[i + 1], idx[i + 2]))
            i += st
        if idx: keys.add(idx[z])
    print(f'{len(ok)} images: {len(keys)} rendered first, {len(t4)} + {len(t2)} in between', flush=True)
    render(keys, 'keys'); render(tween(t4, .3, 13 * max(W, H) / 1280, 'every 4:'), 'fix 1'); render(tween(t2, .35, 28 * max(W, H) / 1280, 'every 2:'), 'fix 2')
print('blender done', flush=True)
