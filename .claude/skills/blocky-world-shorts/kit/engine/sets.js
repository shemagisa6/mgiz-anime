// Environments. buildSet(spec) -> {group, bounds, crowdSpots}. Action area is around the origin (|x|<6, |z|<6).
// Camera "front" = +z side. Back of the set = -z.
import * as THREE from './lib/three.module.min.js';
import { makeProp, M, TM } from './props.js';
import { surfaceTex, rng, hashStr } from './textures.js';
import { giantSet } from './giant.js';

function ground(g, kind, color, size = 400, rep = 100) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(size, size), new THREE.MeshLambertMaterial({ map: surfaceTex(kind, color, [rep, rep]) }));
  m.rotation.x = -Math.PI / 2; m.receiveShadow = true; g.add(m); return m;
}
function strip(g, kind, color, w, d, x, z, y = 0.01, rep) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), new THREE.MeshLambertMaterial({ map: surfaceTex(kind, color, rep || [w / 4, d / 4]) }));
  m.rotation.x = -Math.PI / 2; m.position.set(x, y, z); m.receiveShadow = true; g.add(m); return m;
}
const P = (g, o) => { const p = makeProp(o); g.add(p); return p; };
function backdrop(g, r, opt = {}) { // far hills / mountains / clouds ring
  const hillC = opt.hill ?? '#6fae4a';
  for (let i = 0; i < 14; i++) { const a = (i / 14) * Math.PI * 2 + r() * 0.2, R = 90 + r() * 40; P(g, { type: opt.mountains ? 'mountain' : 'hill', at: [Math.cos(a) * R, Math.sin(a) * R], size: opt.mountains ? 35 + r() * 30 : 30 + r() * 25, color: opt.mountains ? opt.mountainColor ?? '#7a8a9a' : hillC, snow: opt.snowcaps, rot: r() * 360, seed: i }); }
  if (opt.clouds !== false) for (let i = 0; i < 12; i++) { const a = r() * Math.PI * 2, R = 70 + r() * 70; P(g, { type: 'cloud', at: [Math.cos(a) * R, Math.sin(a) * R], y_offset: 28 + r() * 25, size: 8 + r() * 8, seed: i, color: opt.cloudColor }); }
}

export const SETS = {
  studio(g, o, r) { ground(g, 'tiles', o.color ?? '#cfd6e0', 200, 50); return { clouds: false }; },
  street(g, o, r) {
    ground(g, 'grass', o.grass ?? '#6fae4a');
    strip(g, 'cobble', o.road ?? '#a39a8c', 120, 12, 0, 0);
    strip(g, 'stone', '#c9c0b0', 120, 3, 0, -7.5, 0.02); strip(g, 'stone', '#c9c0b0', 120, 3, 0, 7.5, 0.02);
    const night = o.night;
    let x = -30; while (x < 30) { const w = 4 + Math.floor(r() * 3); P(g, { type: r() < 0.25 ? 'shop' : 'house', at: [x + w / 2, -11.2], w, d: 4.6, seed: x, night }); x += w + 0.4 + r() * 0.8; }
    x = -30; while (x < 30) { const w = 4 + Math.floor(r() * 3); P(g, { type: 'house', at: [x + w / 2, 11.5], rot: 180, w, d: 4.6, seed: x + 99, night }); x += w + 0.4 + r() * 0.8; }
    for (let lx = -24; lx <= 24; lx += 8) { P(g, { type: 'lamp', at: [lx, -6.6], night }); P(g, { type: 'lamp', at: [lx + 4, 6.6], night }); }
    backdrop(g, r, { hill: o.grass ?? '#6fae4a' });
    return { crowdArea: [[-10, -5], [10, 5]] };
  },
  square(g, o, r) {
    ground(g, 'grass', '#6fae4a');
    strip(g, 'cobble', o.road ?? '#b0a696', 44, 44, 0, 0);
    if (o.fountain !== false) P(g, { type: 'fountain', at: [0, -7] });
    const night = o.night;
    for (let i = 0; i < 16; i++) { const a = (i / 16) * Math.PI * 2; const R = 17; P(g, { type: i % 5 === 0 ? 'shop' : 'house', at: [Math.sin(a) * R, -Math.cos(a) * R], rot: -a * 180 / Math.PI, w: 5, d: 4.6, seed: i, night }); }
    if (o.clocktower !== false) P(g, { type: 'clocktower', at: [9, -13], rot: -30, hour: o.hour, minute: o.minute });
    for (const [lx, lz] of [[-6, -4], [6, -4], [-6, 6], [6, 6]]) P(g, { type: 'lamp', at: [lx, lz], night });
    P(g, { type: 'stall', at: [-9, 2], rot: 70, text: o.stall_text }); P(g, { type: 'bench', at: [8, 2], rot: -90 });
    backdrop(g, r, {});
    return { crowdArea: [[-9, -4], [9, 6]] };
  },
  castle(g, o, r) {
    ground(g, 'cobble', '#9a9286');
    const wc = o.color ?? '#8a5a4a';
    P(g, { type: 'castle_wall', at: [-12.5, -10], w: 18, h: 7, color: wc }); P(g, { type: 'castle_wall', at: [12.5, -10], w: 18, h: 7, color: wc });
    P(g, { type: 'gate', at: [0, -10], w: 5, h: 5.5, color: wc, open: o.gate_open ?? 0, glow: o.gate_glow });
    P(g, { type: 'tower', at: [-22, -10], w: 4, h: 11, color: '#9a8a7a' }); P(g, { type: 'tower', at: [22, -10], w: 4, h: 11, color: '#9a8a7a' });
    for (const bx of [-7, -4.5, 4.5, 7, -15, 15]) P(g, { type: 'banner', at: [bx, -9.1], y: 6.4, color: o.banner ?? '#b8323f', seed: bx });
    if (o.carpet !== false) P(g, { type: 'carpet', at: [0, 0], w: 2.6, d: 20, color: o.carpet_color ?? '#b8323f' });
    P(g, { type: 'castle_wall', at: [-20, 4], rot: 90, w: 26, h: 6, color: wc }); P(g, { type: 'castle_wall', at: [20, 4], rot: -90, w: 26, h: 6, color: wc });
    if (o.inner !== false) for (let i = 0; i < 5; i++) P(g, { type: 'house', at: [-14 + i * 7, 16], rot: 180, w: 5, d: 4, seed: i + 40, night: o.night });
    for (const lx of [-4, 4]) P(g, { type: 'lamp', at: [lx, -6], night: o.night });
    backdrop(g, r, { mountains: true, snowcaps: true });
    return { crowdArea: [[-12, -6], [12, 6]] };
  },
  room(g, o, r) {
    const style = o.style ?? 'home';
    const W = o.w ?? 12, D = o.d ?? 11, H = o.h ?? 4.6;
    const presets = {
      home: { floor: ['planks', '#b07a4a'], wall: ['plaster', '#e9d8b4'] },
      bakery: { floor: ['tiles', '#e8d8c0'], wall: ['plaster', '#f0dcb0'] },
      school: { floor: ['planks', '#c08a5a'], wall: ['plaster', '#cfe0d0'] },
      shop: { floor: ['planks', '#a87a4a'], wall: ['plaster', '#e4c8a0'] },
      hall: { floor: ['stone', '#8a8478'], wall: ['brick', '#8a5a4a'] },
      cupboard: { floor: ['planks', '#6b4a2e'], wall: ['stone', '#7a7a80'] },
      cave: { floor: ['stone', '#5a5560'], wall: ['stone', '#4a4550'] },
      lab: { floor: ['tiles', '#d8dce4'], wall: ['metal', '#b8c0cc'] },
    };
    const pr = presets[style] || presets.home;
    const fl = o.floor ? [o.floor_texture ?? pr.floor[0], o.floor] : pr.floor;
    const wl = o.wall ? [o.wall_texture ?? pr.wall[0], o.wall] : pr.wall;
    const floor = new THREE.Mesh(new THREE.PlaneGeometry(W, D), new THREE.MeshLambertMaterial({ map: surfaceTex(fl[0], fl[1], [W / 3, D / 3]) }));
    const z0 = -Math.min(4.5, D * 0.42), z1 = z0 + D;
    floor.rotation.x = -Math.PI / 2; floor.position.z = (z0 + z1) / 2; floor.receiveShadow = true; g.add(floor);
    const wm = TM(wl[0], wl[1], [W / 3, H / 3]);
    const wall = (w, x, z, ry) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, H, 0.3), wm); m.position.set(x, H / 2, z); m.rotation.y = ry; m.receiveShadow = true; m.castShadow = true; g.add(m); };
    wall(W, 0, z0 - 0.15, 0); wall(D, -W / 2 - 0.15, (z0 + z1) / 2, Math.PI / 2); wall(D, W / 2 + 0.15, (z0 + z1) / 2, Math.PI / 2); wall(W, 0, z1 + 0.15, 0);
    if (style !== 'cupboard' && style !== 'cave') {
      const win = makeProp({ type: 'window', w: 1.6, h: 1.4, glow: o.night ? null : '#cfeaff', sky: o.night ? '#1a2a50' : undefined }); win.position.set(o.window_x ?? 2.6, 2.4, z0 + 0.02); g.add(win);
      const door = makeProp({ type: 'door', open: o.door_open ?? 0, glow: o.door_glow }); door.position.set(-W / 2 + 0.02, 0, 0.5); door.rotation.y = Math.PI / 2; g.add(door);
      const trim = new THREE.Mesh(new THREE.BoxGeometry(W, 0.3, 0.1), M('#6b4226')); trim.position.set(0, 0.15, z0 + 0.05); g.add(trim);
    }
    const ceil = new THREE.Mesh(new THREE.PlaneGeometry(W + 1, D + 1), M('#3a2a1e', { side: THREE.DoubleSide })); ceil.rotation.x = Math.PI / 2; ceil.position.set(0, H, (z0 + z1) / 2); ceil.visible = !!o.ceiling; g.add(ceil);
    const add = (t, x, z, extra = {}) => P(g, { type: t, at: [x, z], ...extra });
    if (o.furnish !== false) switch (style) {
      case 'home': add('bed', -3.8, -3, { rot: 0 }); add('table', 3, -1.5); add('chair', 2.2, -0.8, { rot: 180 }); add('shelf', 0, -4.2); add('rug', 0, 1); add('candle', 3, -1.5, { y_offset: 0.96 }); break;
      case 'bakery': add('counter', 0, -2, { w: 5 }); add('oven', -4, -3.4); add('shelf', 4, -4.2); for (let i = 0; i < 4; i++) add('bread', -1.5 + i, -2, { y_offset: 1.15 }); break;
      case 'school': for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) { add('table', -3 + i * 3, -0.5 + j * 2.4, { w: 1.6, d: 0.9 }); } add('box', 0, -4.3, { w: 5, h: 2, d: 0.1, color: '#2f4a3a', y: 1.2 }); break;
      case 'shop': add('counter', 0, -2.4, { w: 5 }); add('shelf', -3.5, -4.2); add('shelf', 3.5, -4.2); add('crate', 4.6, 2); add('barrel', -4.8, 2); break;
      case 'hall': add('carpet', 0, 1, { w: 2.4, d: D }); add('box', 0, -3.8, { w: 1.6, h: 2.6, d: 1.0, color: '#b8323f' }); add('box', 0, -3.4, { w: 2, h: 0.6, d: 1.6, color: '#e8c547' }); for (const x of [-4, 4]) add('banner', x, -4.3, { y: 4.2, color: '#b8323f' }); break;
      case 'cupboard': add('broom', -0.9, z0 + 0.4, { y_offset: 1.6, rot: 10 }); add('broom', -0.6, z0 + 0.35, { y_offset: 1.6, rot: -8 }); add('bucket', 0.8, z0 + 0.5); break;
      case 'lab': add('table', 0, -2, { w: 4, color: '#cfd6e0' }); add('shelf', -3.5, -4.2); for (let i = 0; i < 3; i++) add('box', -1 + i, -2, { w: 0.3, h: 0.5, d: 0.3, color: ['#4ad8ff', '#7ae04a', '#ff6ad0'][i], glow: 0.8, y: 0.96 }); break;
    }
    const pad = 0.4;
    return { bounds: { x: [-W / 2 + pad, W / 2 - pad], z: [z0 + pad, z1 - pad], y: [0.3, H - 0.3] }, indoor: true, crowdArea: [[-4, -2], [4, 2]] };
  },
  beach(g, o, r) {
    ground(g, 'sand', o.sand ?? '#ecd9a0');
    P(g, { type: 'water', at: [0, -40], w: 220, d: 64, color: o.water ?? '#2f9ad8' });
    strip(g, 'sand', '#d8c088', 220, 3, 0, -7.4, 0.015);
    for (let i = 0; i < 6; i++) P(g, { type: 'palm', at: [-24 + i * 9 + r() * 3, 6 + r() * 8], seed: i });
    for (let i = 0; i < 5; i++) P(g, { type: 'rock', at: [-20 + i * 10, -5 + r() * 2], size: 0.8 + r() });
    if (o.boat !== false) P(g, { type: 'boat', at: [7, -12], rot: 60, y_offset: 0.05 });
    backdrop(g, r, { hill: '#7ab85a' });
    return { crowdArea: [[-8, -4], [8, 4]] };
  },
  forest(g, o, r) {
    ground(g, 'grass', o.grass ?? '#5f9e3f');
    strip(g, 'dirt', '#8a6a44', 3, 80, 0, 0, 0.015);
    const pine = o.pine;
    for (let i = 0; i < 70; i++) { const a = r() * Math.PI * 2, R = 8 + r() * 30; P(g, { type: pine ? 'pine' : (r() < 0.25 ? 'pine' : 'tree'), at: [Math.cos(a) * R, Math.sin(a) * R], seed: i, snow: o.snow }); }
    for (let i = 0; i < 20; i++) { const a = r() * Math.PI * 2, R = 6 + r() * 12; P(g, { type: r() < 0.6 ? 'bush' : 'rock', at: [Math.cos(a) * R, Math.sin(a) * R], seed: i, flowers: r() < 0.3 ? '#f06aa0' : undefined, size: 0.6 + r() * 0.6 }); }
    if (o.flowers !== false) for (let i = 0; i < 25; i++) P(g, { type: 'flower', at: [(r() - 0.5) * 14, (r() - 0.5) * 14], color: ['#f06aa0', '#f7d64a', '#ffffff', '#8a6aff'][i % 4] });
    backdrop(g, r, { hill: '#4f8e3a', mountains: o.mountains });
    return { crowdArea: [[-5, -3], [5, 3]] };
  },
  field(g, o, r) {
    ground(g, 'grass', o.grass ?? '#7ab84a');
    for (let i = 0; i < 6; i++) P(g, { type: 'fence', at: [-20 + i * 8, -8], w: 8 });
    P(g, { type: 'house', at: [-14, -22], w: 7, d: 5, color: '#c0392b', color2: '#5a3a22', night: o.night });
    for (let i = 0; i < 10; i++) P(g, { type: 'tree', at: [-40 + i * 9 + r() * 4, -30 - r() * 10], seed: i });
    for (let i = 0; i < 6; i++) P(g, { type: 'bush', at: [(r() - 0.5) * 30, 8 + r() * 10] });
    backdrop(g, r, { hill: '#6fae4a' });
    return { crowdArea: [[-6, -4], [6, 4]] };
  },
  snow(g, o, r) {
    ground(g, 'snow', '#f2f6fb');
    for (let i = 0; i < 50; i++) { const a = r() * Math.PI * 2, R = 9 + r() * 30; P(g, { type: 'pine', at: [Math.cos(a) * R, Math.sin(a) * R], snow: true, seed: i, color: '#2f5e4a' }); }
    if (o.village !== false) for (let i = 0; i < 4; i++) P(g, { type: 'house', at: [-12 + i * 8, -16], w: 5, seed: i, color2: '#f4f8ff', night: o.night });
    backdrop(g, r, { mountains: true, snowcaps: true, mountainColor: '#9aa8b8' });
    return { crowdArea: [[-6, -4], [6, 4]] };
  },
  desert(g, o, r) {
    ground(g, 'sand', '#e8c88a');
    for (let i = 0; i < 12; i++) { const a = r() * Math.PI * 2, R = 10 + r() * 30; const c = makeProp({ type: 'box', w: 0.6, h: 2.4 + r() * 2, d: 0.6, color: '#4f8a3a' }); c.position.set(Math.cos(a) * R, 0, Math.sin(a) * R); g.add(c); }
    for (let i = 0; i < 3; i++) P(g, { type: 'mountain', at: [-30 + i * 28, -60 - i * 10], size: 22 + i * 6, color: '#d8b06a', snow: false });
    for (let i = 0; i < 8; i++) P(g, { type: 'rock', at: [(r() - 0.5) * 40, (r() - 0.5) * 40], color: '#b88a5a', size: 0.6 + r() });
    backdrop(g, r, { hill: '#d8b878', clouds: false });
    return { crowdArea: [[-6, -4], [6, 4]] };
  },
  giant(g, o, r) { return giantSet(g, o); },
  sky(g, o, r) { // islands in the clouds
    const isl = makeProp({ type: 'box', w: 16, h: 3, d: 16, color: '#6fae4a' }); isl.position.y = -3; g.add(isl);
    const dirt = makeProp({ type: 'box', w: 14, h: 4, d: 14, texture: 'dirt', color: '#8a6a44' }); dirt.position.y = -7; g.add(dirt);
    for (let i = 0; i < 30; i++) P(g, { type: 'cloud', at: [(r() - 0.5) * 200, (r() - 0.5) * 200], y_offset: -12 + r() * 6, size: 10 + r() * 10, seed: i });
    if (o.trees !== false) for (let i = 0; i < 4; i++) P(g, { type: 'tree', at: [-6 + i * 4, -5 + (i % 2) * 2], seed: i });
    return { crowdArea: [[-5, -3], [5, 3]] };
  },
};

const setCache = new Map();
// set option grey: true = the same place without its colours (materials and textures copied in black and white)
function greyOut(g) {
  const mats = new Map(), texs = new Map(), lum = (r, g2, b) => 0.3 * r + 0.59 * g2 + 0.11 * b;
  const tex = (t) => { if (!t || !t.image || !t.image.getContext) return t; if (texs.has(t)) return texs.get(t); const c = document.createElement('canvas'); c.width = t.image.width; c.height = t.image.height; const x = c.getContext('2d'); x.drawImage(t.image, 0, 0); const d = x.getImageData(0, 0, c.width, c.height), a = d.data; for (let i = 0; i < a.length; i += 4) a[i] = a[i + 1] = a[i + 2] = lum(a[i], a[i + 1], a[i + 2]); x.putImageData(d, 0, 0); const n = t.clone(); n.image = c; n.needsUpdate = true; texs.set(t, n); return n; };
  const mat = (m) => { if (mats.has(m)) return mats.get(m); const n = m.clone(); for (const k of ['color', 'emissive']) if (n[k]) { const v = lum(n[k].r, n[k].g, n[k].b); n[k].setRGB(v, v, v); } if (n.map) n.map = tex(n.map); if (n.emissiveMap) n.emissiveMap = tex(n.emissiveMap); mats.set(m, n); return n; };
  g.traverse((o) => { if (o.material && !o.isSprite) o.material = Array.isArray(o.material) ? o.material.map(mat) : mat(o.material); if (o.instanceColor) { const a = o.instanceColor.array; for (let i = 0; i < a.length; i += 3) a[i] = a[i + 1] = a[i + 2] = lum(a[i], a[i + 1], a[i + 2]); } });
}
export function buildSet(spec) {
  const s = typeof spec === 'string' ? { type: spec } : spec;
  const key = JSON.stringify(s);
  if (setCache.has(key)) return setCache.get(key);
  const g = new THREE.Group();
  const r = rng(hashStr(spec.town != null ? `town${spec.town}` : key)); // town: 'x' keeps the same houses from one shot to the next
  const info = (SETS[s.type] || SETS.studio)(g, s, r) || {};
  for (const p of s.pieces || []) P(g, p);
  if (s.night || s.stars) P(g, { type: 'stars' });
  if (s.grey) greyOut(g);
  const updaters = []; g.traverse((o) => { if (o.userData.update) updaters.push(o.userData.update); });
  const crowds = []; g.traverse((o) => { if (o.userData.crowd) crowds.push({ ...o.userData.crowd, pos: o.position.clone(), rotY: o.rotation.y }); });
  const res = { group: g, updaters, crowds, ...info, spec: s };
  setCache.set(key, res);
  return res;
}
