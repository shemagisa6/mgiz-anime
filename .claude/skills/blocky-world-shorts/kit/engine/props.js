// Props and set pieces. makeProp({type, ...opts}) -> THREE.Group (origin on the ground, front = +z).
// Animated pieces put a function in group.userData.update(g) (g = seconds).
import * as THREE from './lib/three.module.min.js';
import { surfaceTex, textTex, clockTex, bannerTex, shade, rng, hashStr, STYLE } from './textures.js';

const geoCache = new Map();
const bg = (w, h, d) => { const k = `${w},${h},${d}`; if (!geoCache.has(k)) geoCache.set(k, new THREE.BoxGeometry(w, h, d)); return geoCache.get(k); };
const mats = new Map();
export function M(color, o = {}) {
  const k = color + JSON.stringify(o, (key, v) => (v && v.isTexture ? v.uuid : v));
  if (!mats.has(k)) mats.set(k, new THREE.MeshLambertMaterial({ color, ...o }));
  return mats.get(k);
}
export function TM(kind, color, rep = [1, 1]) { return M('#ffffff', { map: surfaceTex(kind, color, rep) }); }
function B(g, w, h, d, m, x = 0, y = 0, z = 0, opt = {}) {
  const mesh = new THREE.Mesh(bg(w, h, d), typeof m === 'string' ? M(m) : m);
  mesh.position.set(x, y, z); mesh.castShadow = opt.cast !== false; mesh.receiveShadow = true;
  if (opt.ry) mesh.rotation.y = opt.ry; if (opt.rx) mesh.rotation.x = opt.rx; if (opt.rz) mesh.rotation.z = opt.rz;
  g.add(mesh); return mesh;
}
function prism(g, w, h, d, m, x, y, z) { // triangular roof along x, base width d, height h
  const shape = new THREE.Shape(); shape.moveTo(-d / 2, 0); shape.lineTo(d / 2, 0); shape.lineTo(0, h); shape.closePath();
  const geo = new THREE.ExtrudeGeometry(shape, { depth: w, bevelEnabled: false });
  geo.translate(0, 0, -w / 2); geo.rotateY(Math.PI / 2);
  const mesh = new THREE.Mesh(geo, m); mesh.position.set(x, y, z); mesh.castShadow = true; mesh.receiveShadow = true; g.add(mesh); return mesh;
}
function glowMat(color, intensity = 1) { return new THREE.MeshLambertMaterial({ color, emissive: color, emissiveIntensity: intensity }); }

const WALLS = ['#e9d8b4', '#d98f6a', '#a9c7d8', '#e7c35a', '#c9d89a', '#e4b7c4', '#f0ece0', '#b8a48c'];
const ROOFS = ['#9c3b2e', '#5a4a8c', '#2f6e5a', '#3a4c6e', '#8a5a2e'];

export const PROPS = {
  // ---------- buildings ----------
  house(g, o, r) {
    const w = o.w ?? 4 + Math.floor(r() * 2), d = o.d ?? 4, h = o.h ?? 3.2 + Math.floor(r() * 2) * 1.4;
    const wall = o.color ?? WALLS[Math.floor(r() * WALLS.length)], roof = o.color2 ?? ROOFS[Math.floor(r() * ROOFS.length)];
    B(g, w, h, d, TM(o.texture || (r() < 0.35 ? 'brick' : 'plaster'), wall, [w / 3, h / 3]), 0, h / 2, 0);
    B(g, w + 0.3, 0.3, d + 0.3, shade(wall, 0.7), 0, 0.15, 0);
    prism(g, w + 0.5, 1.6, d + 0.6, TM('roof', roof, [2, 1]), 0, h, 0);
    const night = o.night;
    const doorM = B(g, 1.0, 1.9, 0.12, M(o.door ?? shade('#7a4a28', 0.8 + r() * 0.4)), (r() - 0.5) * (w - 2.4), 0.95, d / 2 + 0.04);
    B(g, 0.12, 0.12, 0.1, '#e8c547', doorM.position.x + 0.32, 0.95, d / 2 + 0.12, { cast: false });
    const wm = night ? glowMat('#ffd27a', 0.9) : M('#8fc3e8');
    const rows = Math.max(1, Math.floor((h - 0.6) / 1.5));
    for (let row = 0; row < rows; row++) for (const sx of [-1, 1]) {
      if (row === 0 && Math.abs(sx * w * 0.28 - g.children[3].position.x) < 1) continue;
      B(g, 0.8, 0.8, 0.1, wm, sx * w * 0.28, 1.3 + row * 1.5 + (row === 0 ? 0.2 : 0), d / 2 + 0.03, { cast: false });
      B(g, 1.0, 0.1, 0.18, shade(wall, 0.6), sx * w * 0.28, 0.85 + row * 1.5 + (row === 0 ? 0.2 : 0), d / 2 + 0.06);
    }
    if (o.text) { const s = new THREE.Mesh(new THREE.PlaneGeometry(Math.min(w - 0.4, 2.8), 0.8), new THREE.MeshLambertMaterial({ map: textTex(o.text, { bg: o.sign_bg }) })); s.position.set(0, o.sign_y ?? 2.45, d / 2 + 0.08); g.add(s); }
    if (o.chimney !== false && r() < 0.6) B(g, 0.5, 1.4, 0.5, TM('brick', '#9c5a46'), w * 0.3, h + 1.0, -0.5);
  },
  shop(g, o, r) {
    PROPS.house(g, { ...o, sign_y: STYLE.plastic ? 3.0 : undefined, text: o.text ?? (STYLE.plastic ? 'SHOP' : 'BOUTIQUE') }, r);
    const w = o.w ?? 4, d = o.d ?? 4;
    const aw = new THREE.Group(); const c = o.awning ?? ['#d23c3c', '#2f8f6f', '#3d7be0'][Math.floor(r() * 3)];
    for (let i = 0; i < 6; i++) B(aw, w / 6, 0.08, 1.1, i % 2 ? '#f4f0e6' : c, -w / 2 + w / 12 + i * w / 6, 0, 0);
    aw.position.set(0, STYLE.plastic ? 2.5 : 2.0, d / 2 + 0.55); aw.rotation.x = 0.35; g.add(aw);
  },
  tower(g, o, r) {
    const w = o.w ?? 3, h = o.h ?? 9, c = o.color ?? '#b9b2a4';
    B(g, w, h, w, TM('stone', c, [w / 2, h / 2]), 0, h / 2, 0);
    for (let i = 0; i < 4; i++) for (const s of [-1, 1]) { B(g, 0.6, 0.6, 0.6, TM('stone', c), s * (w / 2 - 0.3), h + 0.3, -w / 2 + 0.3 + i * (w - 0.6) / 3); B(g, 0.6, 0.6, 0.6, TM('stone', c), -w / 2 + 0.3 + i * (w - 0.6) / 3, h + 0.3, s * (w / 2 - 0.3)); }
    B(g, 0.6, 1.0, 0.1, '#2a2226', 0, h * 0.65, w / 2 + 0.02, { cast: false });
    if (o.roof !== false) { const cone = new THREE.Mesh(new THREE.ConeGeometry(w * 0.78, w * 1.2, 4), M(o.color2 ?? '#3a4c6e')); cone.rotation.y = Math.PI / 4; cone.position.set(0, h + 0.6 + w * 0.6, 0); cone.castShadow = true; g.add(cone); }
  },
  clocktower(g, o, r) {
    const w = o.w ?? 2.6, h = o.h ?? 10, c = o.color ?? '#a8875e';
    B(g, w, h, w, TM('brick', c, [w / 2, h / 2]), 0, h / 2, 0);
    const face = new THREE.Mesh(new THREE.PlaneGeometry(w * 0.8, w * 0.8), new THREE.MeshLambertMaterial({ map: clockTex(o.hour ?? 10, o.minute ?? 10) }));
    face.position.set(0, h - w * 0.6, w / 2 + 0.02); g.add(face);
    const cone = new THREE.Mesh(new THREE.ConeGeometry(w * 0.82, w * 1.1, 4), M(o.color2 ?? '#5a3a22')); cone.rotation.y = Math.PI / 4; cone.position.set(0, h + w * 0.55, 0); cone.castShadow = true; g.add(cone);
    B(g, 1.0, 1.9, 0.1, '#6b4226', 0, 0.95, w / 2 + 0.03);
  },
  castle_wall(g, o, r) {
    const w = o.w ?? 10, h = o.h ?? 6, d = o.d ?? 1.6, c = o.color ?? '#8a6a5a';
    B(g, w, h, d, TM(o.texture || 'brick', c, [w / 2.5, h / 2.5]), 0, h / 2, 0);
    for (let x = -w / 2 + 0.4; x < w / 2; x += 1.2) B(g, 0.7, 0.7, d, TM(o.texture || 'brick', c), x, h + 0.35, 0);
  },
  gate(g, o, r) { // big castle gate with doors; o.open 0..1
    const w = o.w ?? 5, h = o.h ?? 5.5, c = o.color ?? '#8a6a5a';
    B(g, 1.4, h + 1.5, 1.8, TM('brick', c), -w / 2 - 0.7, (h + 1.5) / 2, 0);
    B(g, 1.4, h + 1.5, 1.8, TM('brick', c), w / 2 + 0.7, (h + 1.5) / 2, 0);
    B(g, w + 2.8, 1.5, 1.8, TM('brick', c), 0, h + 0.75, 0);
    B(g, w, h, 0.2, '#100c0c', 0, h / 2, -0.3, { cast: false });
    const open = o.open ?? 0;
    for (const s of [-1, 1]) {
      const pivot = new THREE.Group(); pivot.position.set(s * w / 2, 0, 0.2); g.add(pivot);
      const door = B(pivot, w / 2, h, 0.25, TM('planks', o.door ?? '#6b4226', [1, 2]), -s * w / 4, h / 2, 0);
      for (const y of [h * 0.25, h * 0.75]) B(pivot, w / 2, 0.2, 0.3, '#3a3a40', -s * w / 4, y, 0.04);
      pivot.rotation.y = s * open * 1.5;
      door.userData.s = s;
    }
    if (o.glow) { const l = B(g, w - 0.2, h - 0.2, 0.05, glowMat(o.glow, 1.4), 0, h / 2, -0.2, { cast: false }); }
  },
  wall(g, o, r) { const w = o.w ?? 6, h = o.h ?? 3, d = o.d ?? 0.4; B(g, w, h, d, TM(o.texture || 'brick', o.color ?? '#9c6b52', [w / 2.5, h / 2.5]), 0, h / 2, 0); },
  door(g, o, r) { // standalone framed door; o.open 0..1; o.glow color shows light inside
    const w = o.w ?? 1.1, h = o.h ?? 2.1, fc = o.color2 ?? '#5a3a22';
    B(g, w + 0.4, 0.2, 0.3, fc, 0, h + 0.1, 0); B(g, 0.2, h + 0.2, 0.3, fc, -w / 2 - 0.1, (h + 0.2) / 2, 0); B(g, 0.2, h + 0.2, 0.3, fc, w / 2 + 0.1, (h + 0.2) / 2, 0);
    B(g, w, h, 0.05, o.glow ? glowMat(o.glow, 1.2) : M('#120e10'), 0, h / 2, -0.1, { cast: false });
    const pivot = new THREE.Group(); pivot.position.set(-w / 2, 0, 0.02); g.add(pivot);
    B(pivot, w, h, 0.1, TM('planks', o.color ?? '#7a4a28', [0.6, 1.2]), w / 2, h / 2, 0);
    B(pivot, 0.12, 0.12, 0.12, o.knob ?? '#e8c547', w - 0.18, h * 0.47, 0.08);
    if (o.lock) B(pivot, 0.16, 0.22, 0.06, o.lock === true ? '#9aa3ad' : o.lock, w - 0.18, h * 0.38, 0.07);
    pivot.rotation.y = -(o.open ?? 0) * 1.6;
  },
  window(g, o, r) { const w = o.w ?? 1.2, h = o.h ?? 1.2; B(g, w + 0.2, h + 0.2, 0.1, o.color ?? '#5a3a22', 0, 0, 0); B(g, w, h, 0.12, o.glow ? glowMat(o.glow) : M(o.sky ?? '#9fd0f0'), 0, 0, 0.01, { cast: false }); B(g, 0.08, h, 0.14, o.color ?? '#5a3a22', 0, 0, 0.02); B(g, w, 0.08, 0.14, o.color ?? '#5a3a22', 0, 0, 0.02); },
  stall(g, o, r) {
    const c = o.color ?? '#d23c3c'; B(g, 3, 1, 1.2, TM('planks', '#9a6a3a'), 0, 0.5, 0);
    for (const x of [-1.4, 1.4]) for (const z of [-0.5, 0.5]) B(g, 0.12, 2.4, 0.12, '#6b4226', x, 1.2, z);
    for (let i = 0; i < 6; i++) B(g, 0.5, 0.08, 1.6, i % 2 ? '#f4f0e6' : c, -1.25 + i * 0.5, 2.45, 0);
    const goods = o.goods ?? ['#e8a33d', '#d23c3c', '#7ac043'];
    for (let i = 0; i < 9; i++) B(g, 0.22, 0.22, 0.22, goods[i % goods.length], -1.2 + (i % 5) * 0.55 + r() * 0.1, 1.11, -0.3 + Math.floor(i / 5) * 0.5);
    if (o.text) { const s = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 0.6), new THREE.MeshLambertMaterial({ map: textTex(o.text) })); s.position.set(0, 2.85, 0.6); g.add(s); }
  },
  // ---------- nature ----------
  tree(g, o, r) {
    const h = o.h ?? 2.2 + r() * 1.6, c = o.color ?? ['#4f9a3a', '#3f8a3a', '#62a845'][Math.floor(r() * 3)];
    B(g, 0.5, h, 0.5, TM('planks', '#7a5230', [0.3, 1]), 0, h / 2, 0);
    const s = o.size ?? 2.4 + r() * 0.8;
    B(g, s, s * 0.8, s, TM('grass', c), 0, h + s * 0.3, 0);
    B(g, s * 0.66, s * 0.5, s * 0.66, TM('grass', shade(c, 1.1)), 0, h + s * 0.85, 0);
  },
  pine(g, o, r) {
    const h = o.h ?? 1.2, c = o.color ?? '#2f6e4a';
    B(g, 0.45, h, 0.45, '#6b4a2e', 0, h / 2, 0);
    const n = 4; for (let i = 0; i < n; i++) { const s = 2.6 - i * 0.55; B(g, s, 0.9, s, M(i % 2 ? c : shade(c, 1.12)), 0, h + 0.45 + i * 0.8, 0); }
    if (o.snow) B(g, 0.9, 0.25, 0.9, '#f4f8ff', 0, h + 0.45 + n * 0.8 - 0.2, 0);
  },
  palm(g, o, r) {
    const h = o.h ?? 4.5; for (let i = 0; i < 6; i++) B(g, 0.4, h / 6 + 0.02, 0.4, i % 2 ? '#a77b4a' : '#8c6239', Math.sin(i * 0.4) * 0.25 * i * 0.3, h / 12 + i * h / 6, 0);
    for (let k = 0; k < 6; k++) { const leaf = B(g, 2.4, 0.1, 0.6, '#3f9a3a', 0, h, 0); leaf.geometry = bg(2.4, 0.1, 0.6); leaf.rotation.set(0, k * Math.PI / 3, -0.35); leaf.position.set(Math.cos(k * Math.PI / 3) * 1.0, h - 0.2, -Math.sin(k * Math.PI / 3) * 1.0); }
  },
  bush(g, o, r) { const c = o.color ?? '#4f9a3a', s = o.size ?? 1; B(g, 1.2 * s, 0.8 * s, 1.0 * s, TM('grass', c), 0, 0.4 * s, 0); B(g, 0.7 * s, 0.5 * s, 0.7 * s, TM('grass', shade(c, 1.1)), 0.3 * s, 0.85 * s, 0); if (o.flowers) for (let i = 0; i < 5; i++) B(g, 0.12, 0.12, 0.12, o.flowers === true ? '#f06aa0' : o.flowers, (r() - 0.5) * s, 0.5 * s + r() * 0.4 * s, 0.5 * s); },
  rock(g, o, r) { const s = o.size ?? 1, c = o.color ?? '#8a8a8a'; B(g, 1.2 * s, 0.7 * s, 1.0 * s, TM('stone', c), 0, 0.35 * s, 0, { ry: r() }); B(g, 0.7 * s, 0.4 * s, 0.6 * s, TM('stone', shade(c, 1.1)), 0.2 * s, 0.85 * s, 0.1 * s, { ry: r() }); },
  flower(g, o, r) { B(g, 0.06, 0.4, 0.06, '#3f8a3a', 0, 0.2, 0); B(g, 0.22, 0.22, 0.08, o.color ?? '#f06aa0', 0, 0.45, 0); B(g, 0.08, 0.08, 0.1, '#f7d64a', 0, 0.45, 0.02); },
  mountain(g, o, r) { const s = o.size ?? 30, c = o.color ?? '#7a8a9a'; const m = new THREE.Mesh(new THREE.ConeGeometry(s * 0.7, s, 4), M(c, { fog: true })); m.position.y = s / 2; m.rotation.y = r() * 1.5; g.add(m); if (o.snow !== false) { const cap = new THREE.Mesh(new THREE.ConeGeometry(s * 0.7 * 0.3, s * 0.3, 4), M('#f4f8ff')); cap.position.y = s * 0.85; cap.rotation.y = m.rotation.y; g.add(cap); } },
  hill(g, o, r) { const s = o.size ?? 20; B(g, s, s * 0.25, s * 0.8, M(o.color ?? '#6fae4a'), 0, s * 0.125, 0, { cast: false }); B(g, s * 0.6, s * 0.15, s * 0.5, M(shade(o.color ?? '#6fae4a', 1.08)), 0, s * 0.32, 0, { cast: false }); },
  cloud(g, o, r) { const s = o.size ?? 6; const m = new THREE.MeshBasicMaterial({ color: o.color ?? '#ffffff', fog: false, transparent: true, opacity: o.opacity ?? 0.95 }); for (let i = 0; i < 4; i++) { const b = new THREE.Mesh(bg(s * (0.5 + r() * 0.5), s * 0.3, s * 0.4), m); b.position.set((i - 1.5) * s * 0.35, r() * s * 0.15, r() * s * 0.2); g.add(b); } },
  water(g, o, r) { // animated flat water; o.w,o.d
    const w = o.w ?? 60, d = o.d ?? 40, c = o.color ?? '#2f8fd0';
    const mat = new THREE.MeshLambertMaterial({ color: c, transparent: true, opacity: o.opacity ?? 0.88 });
    const tiles = new THREE.Group(); const n = 12; const tw = w / n, td = d / n;
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const t = new THREE.Mesh(bg(tw, 0.2, td), (i + j) % 2 ? mat : new THREE.MeshLambertMaterial({ color: shade(c, 1.08), transparent: true, opacity: o.opacity ?? 0.88 })); t.position.set(-w / 2 + tw / 2 + i * tw, 0, -d / 2 + td / 2 + j * td); t.receiveShadow = true; tiles.add(t); }
    g.add(tiles);
    g.userData.update = (t) => { tiles.children.forEach((m, k) => { m.position.y = Math.sin(t * 1.6 + (k % n) * 0.7 + Math.floor(k / n) * 0.5) * 0.08; }); };
  },
  // ---------- town furniture ----------
  lamp(g, o, r) { const h = o.h ?? 3.2; B(g, 0.16, h, 0.16, '#2a2a33', 0, h / 2, 0); B(g, 0.5, 0.1, 0.5, '#2a2a33', 0, h + 0.05, 0); const lm = o.on === false ? M('#c9c2a0') : glowMat(o.color ?? '#ffd27a', o.night ? 1.6 : 0.6); B(g, 0.4, 0.5, 0.4, lm, 0, h + 0.35, 0, { cast: false }); B(g, 0.5, 0.1, 0.5, '#2a2a33', 0, h + 0.65, 0); },
  lantern(g, o, r) { const lm = glowMat(o.color ?? '#ffb347', 1.4); const s = o.size ?? 0.5; B(g, s, s * 1.2, s, lm, 0, (o.y ?? 2.5), 0, { cast: false }); B(g, s * 1.1, s * 0.15, s * 1.1, '#5a3a22', 0, (o.y ?? 2.5) + s * 0.65, 0); g.userData.update = (t) => { g.position.y = (g.userData.baseY ?? 0) + Math.sin(t * 1.3 + (o.seed || 0)) * 0.12; g.rotation.y = Math.sin(t * 0.7) * 0.2; }; },
  fence(g, o, r) { const w = o.w ?? 4, c = o.color ?? '#a8784a'; for (let x = -w / 2; x <= w / 2 + 0.01; x += 0.8) B(g, 0.14, 1.1, 0.14, c, x, 0.55, 0); B(g, w, 0.12, 0.08, c, 0, 0.8, 0); B(g, w, 0.12, 0.08, c, 0, 0.4, 0); },
  bench(g, o, r) { const c = o.color ?? '#9a6a3a'; B(g, 2.0, 0.12, 0.6, c, 0, 0.5, 0); B(g, 2.0, 0.5, 0.1, c, 0, 0.85, -0.26); for (const x of [-0.85, 0.85]) B(g, 0.12, 0.5, 0.5, '#3a3a40', x, 0.25, 0); },
  fountain(g, o, r) { B(g, 4, 0.7, 4, TM('stone', '#b9b2a4'), 0, 0.35, 0); B(g, 3.4, 0.1, 3.4, M('#5fb0e8', { emissive: '#1a4a6a' }), 0, 0.68, 0, { cast: false }); B(g, 0.6, 1.6, 0.6, TM('stone', '#b9b2a4'), 0, 1.3, 0); B(g, 1.4, 0.3, 1.4, TM('stone', '#b9b2a4'), 0, 2.1, 0); const jet = B(g, 0.2, 0.8, 0.2, M('#a8dcff', { transparent: true, opacity: 0.8 }), 0, 2.6, 0, { cast: false }); g.userData.update = (t) => { jet.scale.y = 1 + Math.sin(t * 8) * 0.15; }; },
  well(g, o, r) { B(g, 1.8, 0.9, 1.8, TM('stone', '#9a958a'), 0, 0.45, 0); B(g, 1.3, 0.1, 1.3, '#1a2430', 0, 0.86, 0, { cast: false }); for (const x of [-0.8, 0.8]) B(g, 0.15, 1.6, 0.15, '#6b4226', x, 1.6, 0); prism(g, 2.2, 0.7, 1.4, TM('roof', '#9c3b2e'), 0, 2.4, 0); },
  cart(g, o, r) { B(g, 2.2, 0.6, 1.2, TM('planks', o.color ?? '#9a6a3a'), 0, 0.9, 0); for (const x of [-0.7, 0.7]) for (const z of [-0.65, 0.65]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(0.4, 0.4, 0.12, 8), M('#5a3a22')); w.rotation.x = Math.PI / 2; w.position.set(x, 0.4, z); w.castShadow = true; g.add(w); } B(g, 1.6, 0.08, 0.08, '#5a3a22', 1.8, 0.8, 0.3); B(g, 1.6, 0.08, 0.08, '#5a3a22', 1.8, 0.8, -0.3); if (o.goods) for (let i = 0; i < 6; i++) B(g, 0.35, 0.35, 0.35, o.goods, -0.7 + (i % 3) * 0.6, 1.35, -0.3 + Math.floor(i / 3) * 0.6); },
  sign(g, o, r) { B(g, 0.15, 2.0, 0.15, '#6b4226', 0, 1.0, 0); const w = o.w ?? 1.8; const s = new THREE.Mesh(bg(w, w * 0.32, 0.1), [M('#5a3a22'), M('#5a3a22'), M('#5a3a22'), M('#5a3a22'), new THREE.MeshLambertMaterial({ map: textTex(o.text ?? '', { bg: o.color ?? '#5a3a22', fg: o.fg }) }), M('#5a3a22')]); s.position.set(0, 2.0, 0.1); s.castShadow = true; g.add(s); },
  banner(g, o, r) { const w = o.w ?? 1.2, h = o.h ?? 2.6; const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h, 1, 6), new THREE.MeshLambertMaterial({ map: bannerTex(o.color ?? '#b8323f', o.color2 ?? '#e8c547'), transparent: true, alphaTest: 0.5, side: THREE.DoubleSide })); m.position.y = -h / 2; const grp = new THREE.Group(); grp.add(m); grp.position.y = o.y ?? 5; g.add(grp); B(g, w + 0.3, 0.12, 0.12, '#5a3a22', 0, (o.y ?? 5) + 0.05, 0); const pos = m.geometry.attributes.position; const base = pos.array.slice(); g.userData.update = (t) => { for (let i = 0; i < pos.count; i++) { const y = base[i * 3 + 1]; const k = (h / 2 - y) / h; pos.array[i * 3 + 2] = Math.sin(t * 2.5 + y * 1.5 + (o.seed || 0)) * 0.12 * k; } pos.needsUpdate = true; }; },
  carpet(g, o, r) { const w = o.w ?? 2.2, d = o.d ?? 12; const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), new THREE.MeshLambertMaterial({ map: surfaceTex('carpet', o.color ?? '#b8323f', [1, d / 2]) })); m.rotation.x = -Math.PI / 2; m.position.y = 0.03; m.receiveShadow = true; g.add(m); },
  line(g, o, r) { const w = o.w ?? 0.4, d = o.d ?? 30; const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), glowMat(o.color ?? '#2f8fff', o.glow ?? 0.6)); m.rotation.x = -Math.PI / 2; m.rotation.z = (o.angle ?? 90) * Math.PI / 180; m.position.y = 0.04; m.receiveShadow = true; g.add(m); },
  // ---------- interior ----------
  table(g, o, r) { const w = o.w ?? 2, d = o.d ?? 1.2, c = o.color ?? '#9a6a3a'; B(g, w, 0.12, d, TM('planks', c), 0, 0.9, 0); for (const x of [-w / 2 + 0.12, w / 2 - 0.12]) for (const z of [-d / 2 + 0.12, d / 2 - 0.12]) B(g, 0.12, 0.85, 0.12, shade(c, 0.8), x, 0.42, z); },
  chair(g, o, r) { const c = o.color ?? '#9a6a3a'; B(g, 0.6, 0.1, 0.6, c, 0, 0.45, 0); B(g, 0.6, 0.7, 0.1, c, 0, 0.85, -0.25); for (const x of [-0.25, 0.25]) for (const z of [-0.25, 0.25]) B(g, 0.08, 0.45, 0.08, shade(c, 0.8), x, 0.22, z); },
  bed(g, o, r) { B(g, 1.4, 0.5, 2.4, TM('planks', '#8a5a2e'), 0, 0.25, 0); B(g, 1.3, 0.2, 2.2, '#f4f0e6', 0, 0.6, 0); B(g, 1.32, 0.22, 1.5, o.color ?? '#3d7be0', 0, 0.62, 0.35); B(g, 0.8, 0.18, 0.4, '#ffffff', 0, 0.78, -0.85); B(g, 1.4, 1.0, 0.15, TM('planks', '#8a5a2e'), 0, 0.5, -1.2); },
  shelf(g, o, r) { const w = o.w ?? 2, h = o.h ?? 2.4; B(g, w, h, 0.5, TM('planks', '#7a4a28'), 0, h / 2, -0.05); const cols = ['#b8323f', '#3d7be0', '#2f8f6f', '#e8c547', '#7a4a9c']; for (let row = 0; row < 3; row++) { let x = -w / 2 + 0.15; while (x < w / 2 - 0.2) { const bw = 0.1 + r() * 0.08, bh = 0.4 + r() * 0.2; B(g, bw, bh, 0.36, cols[Math.floor(r() * 5)], x + bw / 2, 0.35 + row * 0.75 + bh / 2, 0.1); x += bw + 0.02; } } },
  counter(g, o, r) { const w = o.w ?? 3; B(g, w, 1.0, 0.9, TM('planks', o.color ?? '#8a5a2e'), 0, 0.5, 0); B(g, w + 0.1, 0.1, 1.0, '#d8c8a8', 0, 1.05, 0); },
  oven(g, o, r) { B(g, 2, 2, 1.6, TM('brick', '#a65a3a'), 0, 1, 0); B(g, 1.0, 0.7, 0.1, glowMat('#ff7a2a', 1.2), 0, 0.8, 0.8, { cast: false }); B(g, 0.5, 1.4, 0.5, TM('brick', '#8a4a32'), 0, 2.7, -0.3); },
  cupboard(g, o, r) { const w = o.w ?? 1.4, h = o.h ?? 2.3; B(g, w, h, 0.9, TM('planks', o.color ?? '#6b4226'), 0, h / 2, 0); const pivot = new THREE.Group(); pivot.position.set(-w / 2 + 0.05, 0, 0.46); g.add(pivot); B(pivot, w - 0.1, h - 0.1, 0.08, TM('planks', shade(o.color ?? '#6b4226', 1.15)), (w - 0.1) / 2, h / 2, 0); B(pivot, 0.1, 0.1, 0.1, '#e8c547', w - 0.25, h / 2, 0.06); pivot.rotation.y = -(o.open ?? 0) * 1.7; if (o.glow) B(g, w - 0.2, h - 0.2, 0.05, glowMat(o.glow, 1.3), 0, h / 2, 0.42, { cast: false }); },
  chest(g, o, r) { const c = o.color ?? '#8a5a2e'; B(g, 1.0, 0.6, 0.7, TM('planks', c), 0, 0.3, 0); const lid = new THREE.Group(); lid.position.set(0, 0.6, -0.35); g.add(lid); B(lid, 1.02, 0.2, 0.72, TM('planks', shade(c, 1.1)), 0, 0.1, 0.35); lid.rotation.x = -(o.open ?? 0) * 1.4; B(g, 0.18, 0.22, 0.06, '#e8c547', 0, 0.5, 0.37); if (o.open && o.glow !== false) B(g, 0.9, 0.12, 0.6, glowMat(o.glow ?? '#ffd84a', 1.4), 0, 0.6, 0, { cast: false }); },
  crate(g, o, r) { const s = o.size ?? 0.9; B(g, s, s, s, TM('planks', o.color ?? '#a8784a', [0.6, 0.6]), 0, s / 2, 0, { ry: r() * 0.3 }); },
  barrel(g, o, r) { const m = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.45, 1.1, 8), TM('planks', o.color ?? '#8a5a2e', [2, 1])); m.position.y = 0.55; m.castShadow = true; m.receiveShadow = true; g.add(m); for (const y of [0.2, 0.9]) { const h = new THREE.Mesh(new THREE.CylinderGeometry(0.47, 0.47, 0.08, 8), M('#3a3a40')); h.position.y = y; g.add(h); } },
  rug(g, o, r) { const m = new THREE.Mesh(new THREE.PlaneGeometry(o.w ?? 3, o.d ?? 2), new THREE.MeshLambertMaterial({ map: surfaceTex('carpet', o.color ?? '#7a3a8c') })); m.rotation.x = -Math.PI / 2; m.position.y = 0.02; m.receiveShadow = true; g.add(m); },
  candle(g, o, r) { B(g, 0.1, 0.3, 0.1, '#f4f0e6', 0, 0.15, 0); const f = B(g, 0.06, 0.12, 0.06, glowMat('#ffb347', 2), 0, 0.36, 0, { cast: false }); g.userData.update = (t) => { f.scale.y = 1 + Math.sin(t * 20 + (o.seed || 0)) * 0.2; }; },
  fire(g, o, r) { for (let i = 0; i < 5; i++) B(g, 0.8, 0.14, 0.14, '#6b4226', 0, 0.07, 0, { ry: i * 0.6 }); const fl = []; for (let i = 0; i < 4; i++) fl.push(B(g, 0.3, 0.5, 0.3, glowMat(i % 2 ? '#ff7a2a' : '#ffd84a', 1.8), (r() - 0.5) * 0.3, 0.35, (r() - 0.5) * 0.3, { cast: false })); g.userData.update = (t) => fl.forEach((f, i) => { f.scale.y = 1 + Math.sin(t * 12 + i * 2) * 0.35; f.rotation.y = t * (1 + i); }); },
  tv(g, o, r) { // big retro TV; screen: colour of the lit screen (omit = off), text on it
    const w = o.w ?? 2.6, h = o.h ?? 2.0, y = o.y ?? 0.7, c = o.color ?? '#8a5a2e';
    B(g, w + 0.5, h + 0.45, 0.7, TM('planks', c), 0, y + h / 2, -0.36); B(g, w + 0.16, h + 0.16, 0.08, '#2a2a33', 0, y + h / 2, 0.0);
    B(g, w, h, 0.06, o.screen ? glowMat(o.screen, o.glow ?? 0.7) : M('#0c0d12'), 0, y + h / 2, 0.04, { cast: false });
    for (const s of [-1, 1]) { B(g, 0.14, y, 0.14, '#5a3a22', s * w * 0.38, y / 2 - 0.1, -0.3); B(g, 0.05, 0.9, 0.05, '#c9ced6', s * 0.3, y + h + 0.55, -0.3, { rz: -s * 0.5 }); }
    if (o.text) { const s = new THREE.Mesh(new THREE.PlaneGeometry(w * 0.9, h * 0.4), new THREE.MeshBasicMaterial({ map: textTex(o.text, { bg: 'transparent', fg: o.text_color ?? '#ffffff', stroke: '#1c1c22', w: 1024, h: Math.round(1024 * h * 0.4 / (w * 0.9)) }), transparent: true, fog: false })); s.position.set(0, y + h / 2, 0.09); g.add(s); }
  },
  portal(g, o, r) { const c = o.color ?? '#8a4aff'; for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; B(g, 0.5, 0.5, 0.4, TM('stone', '#5a5a6a'), Math.cos(a) * 1.5, 1.8 + Math.sin(a) * 1.5, 0); } const core = new THREE.Mesh(new THREE.CircleGeometry(1.3, 16), glowMat(c, 1.6)); core.position.set(0, 1.8, 0); g.add(core); g.userData.update = (t) => { core.rotation.z = t; core.scale.setScalar(1 + Math.sin(t * 3) * 0.04); }; },
  statue(g, o, r) { B(g, 1.6, 1.2, 1.6, TM('stone', '#b9b2a4'), 0, 0.6, 0); B(g, 0.6, 2, 0.4, TM('stone', o.color ?? '#a8a8a0'), 0, 2.2, 0); B(g, 0.5, 0.5, 0.5, TM('stone', o.color ?? '#a8a8a0'), 0, 3.45, 0); B(g, 0.2, 1.0, 0.2, TM('stone', o.color ?? '#a8a8a0'), 0.4, 3.2, 0, { rz: 0.6 }); },
  boat(g, o, r) { B(g, 1.4, 0.5, 3.2, TM('planks', o.color ?? '#9a6a3a'), 0, 0.25, 0); B(g, 1.6, 0.2, 0.2, '#6b4226', 0, 0.55, 1.5); B(g, 0.12, 3, 0.12, '#6b4226', 0, 1.8, 0); B(g, 0.05, 2, 1.4, '#f4f0e6', 0, 2.2, -0.5); },
  mailbox(g, o, r) { B(g, 0.15, 1.1, 0.15, '#5a3a22', 0, 0.55, 0); B(g, 0.45, 0.4, 0.7, o.color ?? '#3d7be0', 0, 1.25, 0); },
  box(g, o, r) { const w = o.w ?? 1, h = o.h ?? 1, d = o.d ?? 1; B(g, w, h, d, o.glow ? glowMat(o.color ?? '#ffffff', o.glow) : (o.texture ? TM(o.texture, o.color ?? '#aaaaaa', [Math.max(1, w / 2), Math.max(1, h / 2)]) : M(o.color ?? '#aaaaaa')), 0, (o.y ?? 0) + h / 2, 0, { rz: o.rz ? o.rz * Math.PI / 180 : 0, cast: o.cast }); },
  text(g, o, r) { const w = o.w ?? 3, h = o.h ?? 1; const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: textTex(o.text ?? '', { bg: o.bg ?? 'transparent', fg: o.color ?? '#ffffff', stroke: o.stroke ?? '#1c1c22', w: 1024, h: Math.round(1024 * h / w) }), transparent: true, fog: false })); m.position.y = o.y ?? 2; g.add(m); },
  stars(g, o, r) { const m = new THREE.MeshBasicMaterial({ color: '#ffffff', fog: false }); for (let i = 0; i < 160; i++) { const a = r() * Math.PI * 2, el = 0.15 + r() * 1.2, R = 180; const s = new THREE.Mesh(bg(0.6, 0.6, 0.6), m); s.position.set(Math.cos(a) * Math.cos(el) * R, Math.sin(el) * R, Math.sin(a) * Math.cos(el) * R); g.add(s); } },
  moon(g, o, r) { const m = new THREE.Mesh(bg(10, 10, 10), new THREE.MeshBasicMaterial({ color: o.color ?? '#f4f0d0', fog: false })); m.position.set(0, 0, 0); g.add(m); },
  sun(g, o, r) { const m = new THREE.Mesh(bg(12, 12, 1), new THREE.MeshBasicMaterial({ color: o.color ?? '#fff1b0', fog: false })); g.add(m); },
  crowd(g, o, r) { g.userData.crowd = { n: o.n ?? 10, w: o.w ?? 8, d: o.d ?? 3, seed: o.seed ?? 7, clip: o.do ?? 'idle', face: o.face ?? 'smile', kids: o.kids }; },

  hen(g, o) { const w = M(o.color ?? '#ffffff'); B(g, 0.42, 0.4, 0.6, w, 0, 0.42, 0); B(g, 0.26, 0.36, 0.26, w, 0, 0.76, 0.26); B(g, 0.08, 0.14, 0.2, '#e03030', 0, 0.99, 0.26); B(g, 0.1, 0.08, 0.14, '#f0a020', 0, 0.76, 0.45); B(g, 0.3, 0.26, 0.12, w, 0, 0.62, -0.34); for (const s of [-1, 1]) { B(g, 0.05, 0.24, 0.05, '#f0a020', s * 0.1, 0.12, 0); B(g, 0.05, 0.05, 0.02, '#1c1c22', s * 0.08, 0.82, 0.395); B(g, 0.08, 0.26, 0.42, shade(o.color ?? '#ffffff', 0.92), s * 0.24, 0.44, -0.02); } },
  pancake(g, o) { const m = new THREE.Mesh(new THREE.CylinderGeometry(0.26, 0.26, 0.07, 18), M('#e8a94a')); m.castShadow = true; g.add(m); const t = new THREE.Mesh(new THREE.CylinderGeometry(0.21, 0.21, 0.075, 18), M('#b8702a')); t.position.y = 0.004; g.add(t); },
  plate(g, o) { const m = new THREE.Mesh(new THREE.CylinderGeometry(0.24, 0.16, 0.06, 20), M(o.color ?? '#ffffff')); m.castShadow = true; g.add(m); },
  cannon(g, o) { // points at +z
    const c = new THREE.Group(); c.position.y = 1.15; c.rotation.x = -(o.tilt ?? 0.18); g.add(c); const br = M(o.color ?? '#c8873a'), dk = M('#8a5a24');
    const cyl = (a, b, h, m, z) => { const x = new THREE.Mesh(new THREE.CylinderGeometry(a, b, h, 24), m); x.rotation.x = Math.PI / 2; x.position.z = z; x.castShadow = x.receiveShadow = true; c.add(x); };
    cyl(0.56, 0.78, 3.4, br, 0.6); cyl(0.7, 0.7, 0.36, dk, 2.3); cyl(0.84, 0.84, 0.3, dk, -0.9); cyl(0.42, 0.42, 0.05, M('#0a0808'), 2.49); cyl(0.2, 0.2, 0.5, dk, -1.35);
    for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(0.85, 0.85, 0.26, 20), M('#7a4a28')); w.rotation.z = Math.PI / 2; w.position.set(s * 1.0, 0.85, -0.2); w.castShadow = true; g.add(w); const h = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.22, 0.34, 12), dk); h.rotation.z = Math.PI / 2; h.position.set(s * 1.0, 0.85, -0.2); g.add(h); }
    B(g, 1.6, 0.35, 2.4, '#7a4a28', 0, 0.75, -0.9);
  },
  mural(g, o) { // the scary giant the mayor shows to everybody
    B(g, 8.4, 6.4, 0.3, '#6b4226', 0, 3.7, -0.1); B(g, 7.9, 5.9, 0.1, '#e8d4a4', 0, 3.7, 0.08); for (const s of [-1, 1]) B(g, 0.4, 1.2, 0.4, '#5a3a22', s * 3.4, 0.4, -0.1);
    const k = '#4a3f4a', z = 0.17; B(g, 4.4, 2.2, 0.08, k, 0, 2.0, z); B(g, 3.0, 2.6, 0.1, '#5a4c5a', 0, 4.4, z); for (const s of [-1, 1]) { B(g, 1.0, 2.6, 0.08, k, s * 2.7, 2.6, z, { rz: s * 0.35 }); B(g, 0.8, 0.42, 0.06, '#ff3020', s * 0.72, 4.85, z + 0.07, { rz: s * 0.35 }); B(g, 0.5, 0.9, 0.06, '#5a4c5a', s * 1.2, 5.95, z, { rz: -s * 0.3 }); }
    B(g, 2.2, 0.8, 0.06, '#1a1014', 0, 3.75, z + 0.07); for (let i = 0; i < 6; i++) { const t = i % 2; B(g, 0.24, 0.3, 0.05, '#fff6e0', -0.85 + i * 0.34, t ? 3.52 : 3.98, z + 0.12); }
    for (let i = 0; i < 3; i++) { B(g, 0.6, 0.5, 0.06, '#f4e8c8', -1 + i, 1.5, z + 0.09); B(g, 0.7, 0.2, 0.06, ['#d8483a', '#3f9a5a', '#7a52b8'][i], -1 + i, 1.85, z + 0.09); }
  },
  // ---------- small hand props (sized for a hand; also placeable) ----------
  key(g, o) { const c = o.color ?? '#e8c547'; const m = o.glow ? glowMat(c, 0.6) : M(c); B(g, 0.06, 0.3, 0.04, m, 0, -0.12, 0); B(g, 0.16, 0.16, 0.04, m, 0, 0.08, 0); B(g, 0.08, 0.05, 0.04, m, 0.05, -0.22, 0); B(g, 0.06, 0.05, 0.04, m, 0.04, -0.15, 0); },
  bread(g, o) { B(g, 0.4, 0.16, 0.2, '#d49a4a', 0, 0, 0.05); B(g, 0.3, 0.06, 0.16, '#e8b46a', 0, 0.09, 0.05); },
  broom(g, o) { B(g, 0.05, 1.5, 0.05, '#8a5a2e', 0, -0.2, 0.05); B(g, 0.3, 0.35, 0.1, '#d8b45a', 0, -1.05, 0.05); },
  mop(g, o) { B(g, 0.05, 1.5, 0.05, '#8a5a2e', 0, -0.2, 0.05); B(g, 0.32, 0.28, 0.22, '#e8e4d8', 0, -1.05, 0.05); },
  bucket(g, o) { const m = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.17, 0.35, 8), M(o.color ?? '#9aa3ad')); m.position.y = o.held ? -0.25 : 0.18; m.castShadow = true; g.add(m); },
  book(g, o) { B(g, 0.3, 0.38, 0.08, o.color ?? '#b8323f', 0, 0, 0.06); B(g, 0.28, 0.36, 0.07, '#f4f0e6', 0.015, 0, 0.06); },
  lamp_hand(g, o) { B(g, 0.2, 0.26, 0.2, glowMat('#ffd27a', 1.6), 0, -0.15, 0.08, { cast: false }); B(g, 0.24, 0.05, 0.24, '#2a2a33', 0, 0.0, 0.08); },
  coin(g, o) { const m = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.1, 0.03, 10), glowMat('#e8c547', 0.3)); m.rotation.x = Math.PI / 2; m.position.z = 0.06; g.add(m); },
  ball(g, o) { B(g, 0.3, 0.3, 0.3, o.color ?? '#d23c3c', 0, o.held ? -0.1 : 0.15, 0.1); },
  flag(g, o) { B(g, 0.05, 1.4, 0.05, '#5a3a22', 0, 0.3, 0.05); B(g, 0.5, 0.35, 0.03, o.color ?? '#d23c3c', 0.27, 0.8, 0.05); },
  sword(g, o) { B(g, 0.06, 0.9, 0.03, '#c9d2dc', 0, 0.35, 0.08); B(g, 0.28, 0.06, 0.06, '#8a5a2e', 0, -0.12, 0.08); B(g, 0.06, 0.2, 0.06, '#5a3a22', 0, -0.25, 0.08); },
  cup(g, o) { B(g, 0.14, 0.18, 0.14, o.color ?? '#f4f0e6', 0, -0.05, 0.1); },
  gift(g, o) { const s = o.held ? 1 : 1.6, y = o.held ? 0 : 0.27; B(g, 0.34 * s, 0.28 * s, 0.34 * s, o.color ?? '#5a8af0', 0, y, 0.14 * s); B(g, 0.36 * s, 0.29 * s, 0.07 * s, '#ffd84a', 0, y, 0.14 * s); B(g, 0.07 * s, 0.29 * s, 0.36 * s, '#ffd84a', 0, y, 0.14 * s); B(g, 0.16 * s, 0.08 * s, 0.08 * s, '#ffd84a', 0, y + 0.18 * s, 0.14 * s); },
  knife(g, o) { B(g, 0.05, 0.34, 0.02, '#d8dee8', 0, 0.2, 0.08); B(g, 0.06, 0.16, 0.05, '#5a3a22', 0, -0.04, 0.08); },
  hammer(g, o) { B(g, 0.06, 0.6, 0.06, '#8a5a2e', 0, 0.12, 0.08); B(g, 0.34, 0.16, 0.16, '#6a7078', 0, 0.44, 0.08); },
  shades(g, o) { for (const k of [-1, 1]) B(g, 0.15, 0.11, 0.03, '#121218', k * 0.1, 0, 0.1); B(g, 0.1, 0.03, 0.03, '#121218', 0, 0.02, 0.1); },
  bag(g, o) { B(g, 0.36, 0.42, 0.2, o.color ?? '#3a6ab8', 0, -0.18, 0.08); B(g, 0.26, 0.18, 0.06, '#2a4a8a', 0, -0.26, 0.2); B(g, 0.14, 0.05, 0.05, '#22303f', 0, 0.05, 0.08); },
  letter(g, o) { B(g, 0.34, 0.24, 0.02, '#f4ead0', 0, 0, 0.1); B(g, 0.08, 0.08, 0.025, '#b8323f', 0, 0, 0.11); },
  map(g, o) { B(g, 0.5, 0.36, 0.02, '#e8d8a8', 0, 0, 0.12); },
  phone(g, o) { B(g, 0.14, 0.26, 0.03, '#1c1c22', 0, 0, 0.1); B(g, 0.12, 0.22, 0.01, glowMat('#6cc7ff', 0.8), 0, 0, 0.12, { cast: false }); },
  cake(g, o) { const s = o.held ? 0.6 : 1; B(g, 0.6 * s, 0.3 * s, 0.6 * s, '#f4d0e0', 0, 0.15 * s, 0); B(g, 0.62 * s, 0.06 * s, 0.62 * s, '#e8508a', 0, 0.3 * s, 0); },
  wand(g, o) { B(g, 0.04, 0.5, 0.04, '#3a2a1a', 0, 0.15, 0.08); B(g, 0.08, 0.08, 0.08, glowMat(o.color ?? '#ffd84a', 2), 0, 0.42, 0.08, { cast: false }); },
  gem(g, o) { const m = new THREE.Mesh(new THREE.OctahedronGeometry(o.held ? 0.12 : 0.4), glowMat(o.color ?? '#4ad8ff', 0.8)); m.position.y = o.held ? 0 : 0.6; g.add(m); g.userData.update = (t) => { m.rotation.y = t * 1.5; }; },
  shovel(g, o) { B(g, 0.05, 1.3, 0.05, '#8a5a2e', 0, -0.2, 0.05); B(g, 0.26, 0.32, 0.04, '#9aa3ad', 0, -0.95, 0.05); },
};

export function makeProp(o) {
  const g = new THREE.Group(); g.name = o.type;
  const r = rng(hashStr(JSON.stringify(o)) + (o.seed || 0));
  const fn = PROPS[o.type];
  if (!fn) { console.warn('unknown prop', o.type); PROPS.box(g, { color: '#ff00ff' }, r); }
  else fn(g, o, r);
  if (o.at) g.position.set(o.at[0], o.y_offset ?? 0, o.at[1]);
  if (o.rot) g.rotation.y = o.rot * Math.PI / 180;
  if (o.flip) g.rotation.z = Math.PI; // hangs from the ceiling (y_offset = ceiling height)
  if (o.scale) g.scale.setScalar(o.scale);
  g.userData.baseY = g.position.y;
  return g;
}
