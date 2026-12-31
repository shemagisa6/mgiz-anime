// Blocky characters: build, pose, face. Character height ~2 units (adult), forward = +z.
import * as THREE from './lib/three.module.min.js';
import { faceTex, shirtTex, shade, hashStr, STYLE } from './textures.js';
import { makeProp } from './props.js';

const geoCache = new Map();
function boxGeo(w, h, d) { const k = `${w},${h},${d}`; if (!geoCache.has(k)) geoCache.set(k, new THREE.BoxGeometry(w, h, d)); return geoCache.get(k); }
const matCache = new Map();
export function mat(color, extra = {}) {
  const k = color + JSON.stringify(extra);
  if (!matCache.has(k)) matCache.set(k, new THREE.MeshLambertMaterial({ color, ...extra }));
  return matCache.get(k);
}
// r = corner radius used by the Blender render (tools/blender_render.py rounds every box; the three.js preview stays square)
function box(w, h, d, material, x = 0, y = 0, z = 0, r) {
  const m = new THREE.Mesh(boxGeo(w, h, d), material);
  if (r) m.userData.r = r;
  m.position.set(x, y, z); m.castShadow = true; m.receiveShadow = true; return m;
}

export const DEFAULT_LOOK = { skin: '#f2c79b', shirt: '#3d7be0', pants: '#33415c', shoes: '#2b2b2b', hair: { style: 'short', color: '#5a3820' } };

// spec: {skin, hands (other hand color: gloves, flour, paint), shirt, shirt2, shirt_detail, pants, shoes, sleeves:'short'|'long', hair:{style,color}, hat:{type,color}, beard, mustache, glasses, freckles, dress, cape, backpack, kid:true|scale}
export function makeCharacter(spec = {}, name = 'x') {
  const s = { ...DEFAULT_LOOK, ...spec };
  if (STYLE.plastic) return makePlastic(s, name);
  const root = new THREE.Group(); root.name = name;
  const body = new THREE.Group(); root.add(body);
  const skinM = mat(s.skin), handM = mat(s.hands || s.skin), shirtM = mat(s.shirt), pantsM = mat(s.pants), shoeM = mat(s.shoes || '#2b2b2b');

  // Jointed body: hips -> knees, waist (upper) -> shoulders -> elbows -> hands, neck -> head -> hanging hair.
  const legs = [], knees = [];
  for (const side of [-1, 1]) {
    const hip = new THREE.Group(); hip.position.set(side * 0.13, 0.8, 0);
    hip.add(box(0.24, 0.44, 0.26, pantsM, 0, -0.19, 0, 0.09));
    const knee = new THREE.Group(); knee.position.set(0, -0.38, 0); hip.add(knee);
    knee.add(box(0.225, 0.36, 0.245, pantsM, 0, -0.13, 0, 0.08));
    knee.add(box(0.25, 0.15, 0.36, shoeM, 0, -0.345, 0.045, 0.07));
    if (!s.legless) body.add(hip); legs.push(hip); knees.push(knee);
  }
  body.add(box(0.47, 0.2, 0.275, pantsM, 0, 0.83, 0, 0.08));
  if (s.dress) body.add(box(0.6, 0.5, 0.38, mat(s.dress === true ? (s.shirt2 || s.shirt) : s.dress), 0, 0.62, 0, 0.1));
  const upper = new THREE.Group(); upper.position.set(0, 0.84, 0); body.add(upper);
  const up = (m) => { m.position.y -= 0.84; upper.add(m); return m; };
  // torso with painted front
  const torsoMats = [shirtM, shirtM, shirtM, shirtM, new THREE.MeshLambertMaterial({ map: shirtTex(s.shirt, s.shirt_detail || 'plain', s.shirt2, s.skin) }), shirtM];
  const torso = up(box(0.52, 0.72, 0.3, torsoMats, 0, 1.16, 0, 0.1));
  // arms: shoulder pivot, elbow pivot, hand with a thumb (hand = anchor for held props)
  const arms = [], elbows = [], hands = [];
  const sleeveLong = s.sleeves !== 'short';
  for (const side of [-1, 1]) {
    const sh = new THREE.Group(); sh.position.set(side * 0.355, 1.45, 0);
    sh.add(box(0.21, 0.38, 0.23, shirtM, 0, -0.13, 0, 0.09));
    const el = new THREE.Group(); el.position.set(0, -0.3, 0); sh.add(el);
    el.add(box(0.185, 0.32, 0.2, sleeveLong ? shirtM : skinM, 0, -0.12, 0, 0.075));
    if (sleeveLong) el.add(box(0.205, 0.07, 0.22, mat(shade(s.shirt, 0.85)), 0, -0.25, 0, 0.03));
    const wrist = new THREE.Group(); wrist.position.set(0, -0.28, 0); el.add(wrist);
    wrist.add(box(0.175, 0.17, 0.2, handM, 0, -0.07, 0.005, 0.075));
    wrist.add(box(0.06, 0.11, 0.075, handM, -side * 0.095, -0.045, 0.07, 0.029));
    const hand = new THREE.Group(); hand.position.set(0, -0.1, 0.04); wrist.add(hand);
    if (s.ring && side > 0) wrist.add(box(0.076, 0.03, 0.09, mat('#e8c547'), -0.095, -0.05, 0.07, 0.013), box(0.055, 0.055, 0.04, mat(s.ring, { emissive: s.ring, emissiveIntensity: 0.4 }), -0.095, -0.05, 0.122, 0.017)); // ring on the thumb
    sh.userData.hand = hand;
    if (s.no_arm && side > 0) { sh.visible = false; up(box(0.1, 0.16, 0.16, mat('#f4f0e6'), 0.27, 1.38, 0, 0.05)); } // lost arm, stuffing showing
    up(sh); arms.push(sh); elbows.push(el); hands.push(wrist);
  }
  // head (a little bigger than life: reads better on a phone)
  const neck = new THREE.Group(); neck.position.set(0, 1.5, 0); neck.scale.setScalar(1.14); up(neck);
  up(box(0.18, 0.14, 0.18, skinM, 0, 1.52, 0, 0.05));
  const faceMat = new THREE.MeshLambertMaterial({ map: null });
  const head = box(0.46, 0.44, 0.42, [skinM, skinM, skinM, skinM, s.mask ? skinM : faceMat, skinM], 0, 0.22, 0, 0.075); neck.add(head);
  if (s.mask) { // painted plate worn over the face: never blinks, never moves its mouth
    const mm = mat(s.mask); neck.add(box(0.54, 0.5, 0.05, [mm, mm, mm, mm, faceMat, mm], 0, 0.215, 0.255, 0.02));
    neck.add(box(0.05, 0.05, 0.05, mat(shade(s.mask, 0.9)), 0, 0.186, 0.29, 0.022)); neck.add(box(0.53, 0.05, 0.46, mat('#2a2a30'), 0, 0.27, 0));
  }
  neck.add(box(0.05, 0.05, 0.05, mat(shade(s.skin, 0.94)), 0, 0.186, 0.215, 0.022));
  for (const side of [-1, 1]) neck.add(box(0.05, 0.11, 0.09, skinM, side * 0.243, 0.2, 0.01, 0.024));
  const dangle = new THREE.Group(); dangle.position.set(0, 0.36, 0); neck.add(dangle);
  addHair(neck, s.hair, s, dangle);
  if (s.hat) addHat(neck, s.hat);
  if (s.beard) { const bm = mat(s.beard === true ? (s.hair?.color || '#ddd') : s.beard); neck.add(box(0.48, 0.13, 0.1, bm, 0, 0.02, 0.2, 0.045)); neck.add(box(0.3, 0.1, 0.1, bm, 0, -0.06, 0.2, 0.04)); neck.add(box(0.06, 0.2, 0.36, bm, -0.24, 0.12, 0.02)); neck.add(box(0.06, 0.2, 0.36, bm, 0.24, 0.12, 0.02)); }
  let cape = null;
  if (s.cape) { cape = new THREE.Group(); cape.position.set(0, 1.5, -0.17); cape.add(box(0.52, 1.0, 0.04, mat(s.cape), 0, -0.5, 0)); up(cape); }
  if (s.backpack) up(box(0.4, 0.46, 0.2, mat(s.backpack), 0, 1.16, -0.24, 0.08));
  if (s.scarf) up(box(0.52, 0.12, 0.34, mat(s.scarf), 0, 1.5, 0, 0.05));

  const scale = s.scale ?? (s.kid ? 0.82 : 1);
  root.scale.setScalar(scale);
  root.userData = { spec: s, body, upper, legs, knees, arms, elbows, hands, dangle, cape, neck, head, faceMat, scale, seed: hashStr(name), faceKey: '' };
  return root;
}

// ---------- style "plastic": game-avatar look (story.style = 'plastic') ----------
// Square torso, arms and legs of the same width, hands and feet inside the blocks, round barrel head with a flat drawn face.
function smooth(g) { g.userData.smooth = true; return g; }
function lathe(pts, seg = 40) { return smooth(new THREE.LatheGeometry(pts.map(([x, y]) => new THREE.Vector2(x, y)), seg)); }
function barrel(rad, h, b) { // cylinder with rounded edges, base at y=0
  const p = [[0, 0]]; for (let i = 0; i <= 6; i++) { const a = i / 6 * Math.PI / 2; p.push([rad - b + Math.sin(a) * b, b - Math.cos(a) * b]); }
  for (let i = 0; i <= 6; i++) { const a = i / 6 * Math.PI / 2; p.push([rad - b + Math.cos(a) * b, h - b + Math.sin(a) * b]); } p.push([0, h]); return lathe(p);
}
const PG = {};
const pg = (k, f) => PG[k] || (PG[k] = f());
const mesh = (g, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; return o; };
function makePlastic(s, name) {
  const root = new THREE.Group(); root.name = name; const body = new THREE.Group(); root.add(body);
  const skinM = mat(s.skin), handM = mat(s.hands || s.skin), shirtM = mat(s.shirt), pantsM = mat(s.pants), shoeM = mat(s.shoes || '#2b2b2b'), sleeveM = mat(s.sleeve || s.shirt), R = 0.022;
  const legs = [], knees = [];
  for (const side of [-1, 1]) {
    const hip = new THREE.Group(); hip.position.set(side * 0.156, 0.8, 0); hip.add(box(0.302, 0.42, 0.3, pantsM, 0, -0.2, 0, R));
    const knee = new THREE.Group(); knee.position.set(0, -0.4, 0); hip.add(knee);
    knee.add(box(0.3, 0.3, 0.298, s.shorts ? skinM : pantsM, 0, -0.13, 0, R), box(0.308, 0.13, 0.31, shoeM, 0, -0.335, 0.003, R), box(0.312, 0.035, 0.316, mat(s.sole || '#f4f4f4'), 0, -0.383, 0.003, 0.01));
    if (!s.legless) body.add(hip); legs.push(hip); knees.push(knee);
  }
  if (s.dress) body.add(box(0.66, 0.5, 0.36, mat(s.dress === true ? (s.shirt2 || s.shirt) : s.dress), 0, 0.6, 0, 0.04));
  const upper = new THREE.Group(); upper.position.set(0, 0.84, 0); body.add(upper);
  const up = (m) => { m.position.y -= 0.84; upper.add(m); return m; };
  up(box(0.62, 0.75, 0.31, [shirtM, shirtM, shirtM, shirtM, new THREE.MeshLambertMaterial({ map: shirtTex(s.shirt, s.shirt_detail || 'plain', s.shirt2, s.skin) }), shirtM], 0, 1.17, 0, R));
  const arms = [], elbows = [], hands = [], long = s.sleeves !== 'short';
  for (const side of [-1, 1]) {
    const sh = new THREE.Group(); sh.position.set(side * 0.458, 1.43, 0); sh.add(box(0.282, 0.4, 0.3, sleeveM, 0, -0.085, 0, R));
    const el = new THREE.Group(); el.position.set(0, -0.27, 0); sh.add(el); el.add(box(0.28, 0.3, 0.298, long ? sleeveM : skinM, 0, -0.09, 0, R));
    const wrist = new THREE.Group(); wrist.position.set(0, -0.22, 0); el.add(wrist); wrist.add(box(0.274, 0.15, 0.292, handM, 0, -0.065, 0, R));
    const hand = new THREE.Group(); hand.position.set(0, -0.11, 0.05); wrist.add(hand);
    if (s.ring && side > 0) { // ring: a gold band round the block hand, with a big glowing stone in front and on the outer side
      const gem = mat(s.ring, { emissive: s.ring, emissiveIntensity: 0.4 }), gold = mat('#e8c547');
      wrist.add(box(0.29, 0.034, 0.308, gold, 0, -0.08, 0, 0.008));
      for (const [x, z, w, d] of [[0, 0.158, 0.085, 0.045], [0.149, 0, 0.045, 0.085], [-0.149, 0, 0.045, 0.085]]) wrist.add(box(w, 0.075, d, gem, x, -0.08, z, 0.018));
    }
    sh.userData.hand = hand;
    if (s.no_arm && side > 0) { sh.visible = false; up(box(0.1, 0.16, 0.16, mat('#f4f0e6'), 0.34, 1.38, 0, 0.05)); }
    up(sh); arms.push(sh); elbows.push(el); hands.push(wrist);
  }
  const neck = new THREE.Group(); neck.position.set(0, 1.54, 0); neck.scale.setScalar(1.1); up(neck);
  const faceMat = new THREE.MeshLambertMaterial({ map: null });
  const head = mesh(pg('head', () => barrel(0.25, 0.46, 0.055)), skinM); neck.add(head);
  neck.add(mesh(pg('face', () => smooth(new THREE.CylinderGeometry(0.2503, 0.2503, 0.334, 24, 1, true, -0.72, 1.44).translate(0, 0.23, 0))), s.mask ? skinM : faceMat, 0, 0, 0)); // same origin as the head: Blender drops the shear of a squashed body, a shifted origin sank the face into the head
  if (s.mask) { const mm = mat(s.mask); neck.add(box(0.5, 0.48, 0.05, [mm, mm, mm, mm, faceMat, mm], 0, 0.225, 0.265, 0.02)); neck.add(mesh(pg('strap', () => smooth(new THREE.CylinderGeometry(0.256, 0.256, 0.05, 32, 1, true))), mat('#2a2a30'), 0, 0.27, 0)); }
  const dangle = new THREE.Group(); dangle.position.set(0, 0.36, 0); neck.add(dangle);
  const hats = (Array.isArray(s.hat) ? s.hat : [s.hat]).filter(Boolean).map((h) => typeof h === 'string' ? { type: h } : h);
  plasticHair(neck, dangle, s.hair, hats.some((h) => ['cap', 'cap_back', 'beanie', 'tophat', 'chef', 'straw', 'helmet', 'hood'].includes(h.type)));
  for (const h of hats) plasticHat(neck, h, s.hair?.style);
  if (s.beard) { const bm = mat(s.beard === true ? (s.hair?.color || '#ddd') : s.beard); neck.add(mesh(pg('beard', () => smooth(new THREE.CylinderGeometry(0.272, 0.25, 0.13, 28, 1, false, -1.45, 2.9))), bm, 0, 0.045, 0), box(0.26, 0.12, 0.09, bm, 0, -0.03, 0.215, 0.04)); }
  let cape = null;
  if (s.cape) { cape = new THREE.Group(); cape.position.set(0, 1.5, -0.18); cape.add(box(0.62, 1.0, 0.04, mat(s.cape), 0, -0.5, 0, 0.015)); up(cape); }
  if (s.backpack) up(box(0.46, 0.5, 0.2, mat(s.backpack), 0, 1.18, -0.25, 0.05));
  if (s.scarf) up(box(0.5, 0.1, 0.36, mat(s.scarf), 0, 1.56, 0, 0.045));
  const scale = s.scale ?? (s.kid ? 0.82 : 1); root.scale.setScalar(scale);
  root.userData = { spec: s, body, upper, legs, knees, arms, elbows, hands, dangle, cape, neck, head, faceMat, scale, seed: hashStr(name), faceKey: '' };
  return root;
}
const domeG = (rad, h, y0 = 0) => pg(`dome${rad},${h},${y0}`, () => { const p = []; for (let i = 0; i <= 12; i++) { const a = i / 12 * Math.PI / 2; p.push([Math.cos(a) * rad, Math.sin(a) * h]); } return lathe([[rad, -y0], ...p]); });
function plasticHair(neck, dangle, hair, hat) { // hat: only what shows under a hat
  if (!hair || hair.style === 'bald') return;
  const m = mat(hair.color || '#4a3020'), m2 = mat(hair.color2 || shade(hair.color || '#4a3020', 1.18)), st = hair.style;
  const lock = (w, h, d, x, y, z, rx = 0, ry = 0, rz = 0, mm = m, to = neck) => { const b = box(w, h, d, mm, x, y, z, Math.min(w, h, d) * 0.42); b.rotation.set(rx, ry, rz); to.add(b); return b; };
  const ring = (n, a0, a1, f) => { for (let i = 0; i < n; i++) f(a0 + (a1 - a0) * i / (n - 1), i); };
  if (!hat && !['mohawk', 'afro', 'fade'].includes(st)) neck.add(mesh(domeG(0.272, 0.17, 0.05), m, 0, 0.4, 0));
  const back = (h, d = 0.08) => ring(9, 1.35, 2 * Math.PI - 1.35, (a, i) => lock(0.17, h, d, Math.sin(a) * 0.262, 0.44 - h / 2, Math.cos(a) * 0.262, 0, a, 0, i % 2 ? m2 : m)); // sides and back of the head
  switch (st) {
    case 'fade': neck.add(mesh(domeG(0.258, 0.08, 0.09), m, 0, 0.45, 0)); break;
    case 'afro': if (!hat) neck.add(mesh(pg('afro', () => smooth(new THREE.SphereGeometry(0.36, 28, 20))), m, 0, 0.5, -0.07)); back(0.26, 0.14); break;
    case 'mohawk': neck.add(mesh(domeG(0.257, 0.075, 0.1), mat(shade(hair.color || '#333', 0.7)), 0, 0.41, 0)); if (!hat) for (let i = 0; i < 6; i++) lock(0.1, 0.24, 0.12, 0, 0.55 - Math.abs(i - 2) * 0.02, 0.2 - i * 0.09, -0.35 + i * 0.17, 0, 0, i % 2 ? m2 : m); break;
    case 'locs': ring(13, 1.0, 2 * Math.PI - 1.0, (a, i) => lock(0.075, 0.42, 0.075, Math.sin(a) * 0.275, 0.21 - (i % 3) * 0.02, Math.cos(a) * 0.275, 0, a, 0, i % 2 ? m2 : m)); if (!hat) ring(5, -0.75, 0.75, (a, i) => lock(0.08, 0.17, 0.08, Math.sin(a) * 0.26, 0.42, Math.cos(a) * 0.26, -0.15, a, a * 0.3, i % 2 ? m2 : m)); break;
    case 'messy': case 'spiky': back(0.24); if (!hat) { ring(7, -1.15, 1.15, (a, i) => lock(0.13, 0.19, 0.09, Math.sin(a) * 0.255, 0.43 + (i % 2) * 0.02, Math.cos(a) * 0.255, -0.2, a, (i % 2 ? 0.35 : -0.25), i % 2 ? m2 : m)); for (const [x, z, rz, rx] of [[-0.14, 0.05, 0.5, 0.2], [0.02, 0.1, -0.15, 0.4], [0.15, 0.02, -0.55, 0.1], [-0.05, -0.12, 0.25, -0.4], [0.12, -0.14, -0.3, -0.5]]) lock(0.13, 0.22, 0.13, x, 0.58, z, rx, 0, rz, x > 0 ? m2 : m); } break;
    case 'anime': back(0.3); if (!hat) { ring(6, -1.1, 1.1, (a, i) => lock(0.12, 0.21, 0.07, Math.sin(a) * 0.262, 0.435, Math.cos(a) * 0.262, -0.1, a, i % 2 ? 0.2 : -0.2, i % 2 ? m2 : m)); ring(8, 0.6, 2 * Math.PI - 0.6, (a, i) => lock(0.13, 0.32, 0.1, Math.sin(a) * 0.24, 0.55, Math.cos(a) * 0.24, Math.cos(a) * 0.8, 0, -Math.sin(a) * 0.8, i % 2 ? m2 : m)); } break;
    case 'waves': back(0.3, 0.1); if (!hat) for (const [x, w, h, rz, k] of [[-0.19, 0.12, 0.22, 0.25, 0], [-0.09, 0.12, 0.17, 0.12, 1], [0.01, 0.12, 0.14, -0.1, 0], [0.11, 0.12, 0.18, -0.2, 1], [0.2, 0.11, 0.24, -0.3, 0]]) { lock(w, h, 0.09, x, 0.42, 0.255 - Math.abs(x) * 0.42, -0.15, x * 1.6, rz, k ? m2 : m); lock(w, 0.09, 0.42, x * 1.05, 0.575 - Math.abs(x) * 0.25, 0.02, 0, 0, -x * 1.3, k ? m2 : m); } break;
    case 'side': case 'swoop': back(0.24); if (!hat) { lock(0.46, 0.17, 0.46, 0.01, 0.52, 0, 0.04, 0, -0.08); lock(0.42, 0.16, 0.16, 0.05, 0.475, 0.19, 0.15, 0, -0.16, m2); lock(0.17, 0.15, 0.12, -0.18, 0.43, 0.165, 0, -0.7, 0.3); } break;
    case 'curly': back(0.26, 0.12); if (!hat) { ring(7, -1.2, 1.2, (a, i) => lock(0.14, 0.14, 0.14, Math.sin(a) * 0.24, 0.46 + (i % 2) * 0.03, Math.cos(a) * 0.24, 0, a, 0, i % 2 ? m2 : m)); for (let i = 0; i < 9; i++) lock(0.15, 0.13, 0.15, ((i % 3) - 1) * 0.15, 0.575, (Math.floor(i / 3) - 1) * 0.15, 0, i, 0, i % 2 ? m : m2); } break;
    case 'long': back(0.66, 0.09); if (!hat) { lock(0.26, 0.11, 0.09, -0.12, 0.45, 0.225, 0, -0.5, 0.2, m2); lock(0.26, 0.11, 0.09, 0.12, 0.45, 0.225, 0, 0.5, -0.2); } break;
    case 'bob': back(0.42, 0.09); if (!hat) ring(5, -0.8, 0.8, (a, i) => lock(0.13, 0.13, 0.07, Math.sin(a) * 0.262, 0.42, Math.cos(a) * 0.262, 0, a, 0, i % 2 ? m2 : m)); break;
    case 'ponytail': back(0.26); if (!hat) lock(0.4, 0.1, 0.1, 0.02, 0.46, 0.22, 0, 0, -0.12, m2); lock(0.15, 0.46, 0.15, 0, -0.2, -0.33, 0.12, 0, 0, m2, dangle); break;
    case 'pigtails': back(0.26); if (!hat) { lock(0.24, 0.1, 0.09, -0.11, 0.45, 0.225, 0, -0.45, 0.2, m2); lock(0.24, 0.1, 0.09, 0.11, 0.45, 0.225, 0, 0.45, -0.2); } for (const x of [-1, 1]) { lock(0.15, 0.4, 0.15, x * 0.35, -0.18, -0.04, 0, 0, x * 0.22, m2, dangle); lock(0.1, 0.08, 0.1, x * 0.31, 0.0, -0.04, 0, 0, 0, mat('#ffd84a'), dangle); } break;
    case 'bun': back(0.26); if (!hat) { lock(0.44, 0.1, 0.12, 0, 0.46, 0.19, 0, 0, 0, m2); neck.add(mesh(pg('bun', () => smooth(new THREE.SphereGeometry(0.13, 20, 14))), m2, 0, 0.64, -0.08)); } break;
    default: back(0.22); if (!hat) lock(0.42, 0.11, 0.1, 0, 0.45, 0.2, 0, 0, 0, m2);
  }
}
function plasticHat(neck, t, hairStyle) {
  const c = t.color;
  switch (t.type) {
    case 'cap': case 'cap_back': { const k = t.type === 'cap' ? 1 : -1, m = mat(c || '#d23c3c'); neck.add(mesh(domeG(0.285, 0.21, 0.07), m, 0, 0.4, 0), Object.assign(box(0.4, 0.035, 0.26, mat(t.color2 || shade(c || '#d23c3c', 0.8)), 0, 0.35, k * 0.34, 0.015), { castShadow: k < 0 }), box(0.07, 0.03, 0.07, mat(t.color2 || shade(c || '#d23c3c', 0.8)), 0, 0.612, 0, 0.012)); if (k > 0 && t.color2) neck.add(box(0.15, 0.1, 0.03, mat(t.color2), 0, 0.465, 0.268, 0.01)); break; }
    case 'beanie': neck.add(mesh(domeG(0.288, 0.25, 0.05), mat(c || '#2f8f6f'), 0, 0.4, 0), mesh(pg('band', () => barrel(0.3, 0.1, 0.03)), mat(t.color2 || shade(c || '#2f8f6f', 0.78)), 0, 0.33, 0)); break;
    case 'headphones': { const m = mat(c || '#22222a'), m2 = mat(t.color2 || '#3fd0ff'); for (const x of [-1, 1]) { const a = mesh(pg('ear', () => smooth(new THREE.CylinderGeometry(0.115, 0.115, 0.09, 24))), m, x * 0.3, 0.23, 0); a.rotation.z = Math.PI / 2; const b = mesh(pg('ear2', () => smooth(new THREE.CylinderGeometry(0.075, 0.075, 0.1, 24))), m2, x * 0.305, 0.23, 0); b.rotation.z = Math.PI / 2; neck.add(a, b, box(0.05, 0.14, 0.07, m, x * 0.312, 0.36, 0, 0.02)); } const tor = mesh(pg('hoop', () => smooth(new THREE.TorusGeometry(0.31, 0.032, 10, 28, Math.PI))), m, 0, 0.4, 0); tor.scale.y = 0.62; neck.add(tor); break; }
    case 'flower': { // five round petals on a stem, big enough to read on a phone; in front of the hair, further out on an afro
      const afro = hairStyle === 'afro', m = mat(c || '#f06aa0'), g = new THREE.Group(); g.scale.setScalar(0.8); g.position.set(0.14, afro ? 0.37 : 0.42, afro ? 0.33 : 0.24); g.rotation.set(-0.15, 0.1, -0.18);
      g.add(box(0.045, 0.2, 0.045, mat('#4aa84a'), 0, 0.06, 0, 0.018), box(0.13, 0.05, 0.05, mat('#5cc05c'), 0.07, 0.06, 0, 0.02));
      for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2; const b = box(0.15, 0.15, 0.08, m, Math.sin(a) * 0.115, 0.27 + Math.cos(a) * 0.115, 0, 0.035); b.rotation.z = -a; g.add(b); }
      g.add(box(0.12, 0.12, 0.11, mat('#f7d64a'), 0, 0.27, 0.01, 0.045)); neck.add(g); break; }
    case 'flowers': { // a head covered in flowers (lies), rows from the forehead to the back; t.black: a big black one in front
      const cols = ['#f06aa0', '#e8323c', '#9a5ad8', '#ffb030', '#f7a8c8', '#5ab0f0', '#ffffff'], G5 = (x, y, z, rx, ry, k, col, mid) => { const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.set(rx, ry, 0, 'YXZ'); g.scale.setScalar(k); const m = mat(col); for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2, b = box(0.15, 0.15, 0.08, m, Math.sin(a) * 0.115, Math.cos(a) * 0.115, 0, 0.035); b.rotation.z = -a; g.add(b); } g.add(box(0.12, 0.12, 0.11, mat(mid), 0, 0, 0.01, 0.045)); neck.add(g); };
      let n = 0; for (const [y, r, num, rx, k] of [[0.42, 0.31, 9, -0.1, 0.62], [0.58, 0.27, 7, -0.55, 0.66], [0.7, 0.13, 4, -1.0, 0.66]]) for (let i = 0; i < num; i++) { const a = (i + (num === 7 ? 0.5 : 0)) / num * Math.PI * 2; G5(Math.sin(a) * r, y, Math.cos(a) * r, rx, a, k, cols[(n++ * 3) % 7], '#f7d64a'); }
      if (t.black) G5(0.05, 0.62, 0.36, -0.2, 0.05, 1.05, '#0a0a0c', '#3a3a44');
      break; }
    case 'star': { const g = new THREE.Group(), m = mat(c || '#ffd030'); g.position.set(0.2, 0.36, 0.27); for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2, b = box(0.075, 0.14, 0.05, m, Math.sin(a) * 0.07, Math.cos(a) * 0.07, 0, 0.02); b.rotation.z = -a; g.add(b); } g.add(box(0.1, 0.1, 0.06, m, 0, 0, 0, 0.02)); neck.add(g); break; }
    case 'crown': { // worn on top of the real hair, never on a bare skull
      const g = new THREE.Group(), bare = !hairStyle || hairStyle === 'bald'; g.scale.setScalar(bare ? 1 : 1.12); g.position.y = bare ? 0 : hairStyle === 'afro' ? 0.28 : ['swoop', 'side', 'messy', 'spiky', 'anime', 'curly', 'waves'].includes(hairStyle) ? 0.07 : 0;
      addHat(g, t); neck.add(g); break; }
    case 'horns': for (const x of [-1, 1]) { const m = mat(c || '#f4e8c0'), lo = box(0.11, 0.16, 0.11, m, x * 0.19, 0.6, 0.04, 0.04), up = box(0.075, 0.14, 0.075, m, x * 0.235, 0.71, 0.04, 0.035); lo.rotation.z = -x * 0.25; up.rotation.z = x * 0.2; neck.add(lo, up); } break;
    default: addHat(neck, t);
  }
}

function addHair(neck, hair, s, dangle) {
  if (!hair || hair.style === 'bald') return;
  const m = mat(hair.color || '#4a3020');
  const top = 0.44;
  const add = (w, h, d, x, y, z) => neck.add(box(w, h, d, m, x, y, z, Math.min(w, h, d) * 0.42));
  const hang = (w, h, d, x, y, z) => dangle.add(box(w, h, d, m, x, y - 0.36, z, Math.min(w, h, d) * 0.45)); // swings with the head
  switch (hair.style) {
    case 'short': add(0.5, 0.12, 0.46, 0, top + 0.04, 0); add(0.5, 0.26, 0.08, 0, 0.32, -0.2); add(0.06, 0.14, 0.4, -0.24, 0.36, 0); add(0.06, 0.14, 0.4, 0.24, 0.36, 0); break;
    case 'spiky': add(0.5, 0.1, 0.46, 0, top + 0.03, 0); for (let i = -1; i <= 1; i++) for (let j = -1; j <= 0; j++) { const b = box(0.13, 0.17, 0.13, m, i * 0.15, top + 0.12, j * 0.15 + 0.06, 0.05); b.rotation.z = i * 0.3; neck.add(b); } add(0.5, 0.26, 0.08, 0, 0.32, -0.2); break;
    case 'long': add(0.5, 0.12, 0.46, 0, top + 0.04, 0); add(0.52, 0.6, 0.1, 0, 0.16, -0.21); add(0.07, 0.5, 0.42, -0.25, 0.2, -0.01); add(0.07, 0.5, 0.42, 0.25, 0.2, -0.01); add(0.48, 0.08, 0.06, 0, top - 0.02, 0.2); break;
    case 'bob': add(0.52, 0.12, 0.48, 0, top + 0.04, 0); add(0.54, 0.36, 0.1, 0, 0.28, -0.21); add(0.08, 0.34, 0.44, -0.26, 0.28, 0); add(0.08, 0.34, 0.44, 0.26, 0.28, 0); add(0.5, 0.1, 0.06, 0, top - 0.03, 0.21); break;
    case 'ponytail': add(0.5, 0.12, 0.46, 0, top + 0.04, 0); add(0.5, 0.3, 0.08, 0, 0.3, -0.2); hang(0.14, 0.4, 0.14, 0, 0.2, -0.3); break;
    case 'pigtails': add(0.5, 0.12, 0.46, 0, top + 0.04, 0); add(0.5, 0.3, 0.08, 0, 0.3, -0.2); hang(0.14, 0.34, 0.14, -0.32, 0.2, -0.06); hang(0.14, 0.34, 0.14, 0.32, 0.2, -0.06); break;
    case 'bun': add(0.5, 0.12, 0.46, 0, top + 0.04, 0); add(0.5, 0.3, 0.08, 0, 0.3, -0.2); add(0.2, 0.18, 0.2, 0, top + 0.18, -0.06); break;
    case 'curly': add(0.52, 0.14, 0.48, 0, top + 0.05, 0); for (let i = -2; i <= 2; i++) add(0.12, 0.12, 0.12, i * 0.11, top + 0.15, (i % 2) * 0.08); add(0.52, 0.3, 0.1, 0, 0.3, -0.2); break;
    case 'mohawk': add(0.12, 0.2, 0.46, 0, top + 0.1, 0); break;
    case 'side': add(0.5, 0.12, 0.46, 0, top + 0.04, 0); add(0.5, 0.26, 0.08, 0, 0.32, -0.2); add(0.3, 0.12, 0.08, -0.1, top - 0.04, 0.2); break;
    default: add(0.5, 0.12, 0.46, 0, top + 0.04, 0);
  }
}

function addHat(neck, hat) {
  const t = typeof hat === 'string' ? { type: hat } : hat;
  const c = t.color;
  const add = (w, h, d, col, x, y, z) => { const b = box(w, h, d, mat(col), x, y, z); neck.add(b); return b; };
  const top = 0.44;
  switch (t.type) {
    case 'cap': add(0.52, 0.14, 0.48, c || '#d23c3c', 0, top + 0.06, 0); add(0.46, 0.04, 0.2, c || '#d23c3c', 0, top + 0.0, 0.3); break;
    case 'tophat': add(0.6, 0.04, 0.56, c || '#222', 0, top + 0.02, 0); add(0.4, 0.38, 0.38, c || '#222', 0, top + 0.22, 0); add(0.41, 0.06, 0.39, t.band || '#b8323f', 0, top + 0.07, 0); break;
    case 'crown': for (const [x, z] of [[-0.18, 0], [0.18, 0], [0, 0.18], [0, -0.18]]) add(x ? 0.06 : 0.42, 0.14, z ? 0.06 : 0.42, c || '#e8c547', x, top + 0.07, z); for (const x of [-0.18, 0, 0.18]) add(0.06, 0.1, 0.06, c || '#e8c547', x, top + 0.18, 0.18); break;
    case 'beanie': add(0.52, 0.2, 0.48, c || '#2f8f6f', 0, top + 0.06, 0); add(0.54, 0.06, 0.5, shade(c || '#2f8f6f', 0.8), 0, top - 0.04, 0); break;
    case 'wizard': { add(0.62, 0.04, 0.58, c || '#4b3a9c', 0, top + 0.02, 0); const cone = new THREE.Mesh(new THREE.ConeGeometry(0.28, 0.6, 4), mat(c || '#4b3a9c')); cone.rotation.y = Math.PI / 4; cone.position.set(0, top + 0.32, 0); cone.castShadow = true; neck.add(cone); break; }
    case 'helmet': add(0.52, 0.24, 0.48, c || '#9aa3ad', 0, top - 0.0, 0); add(0.08, 0.3, 0.08, '#b8323f', 0, top + 0.2, 0); break;
    case 'chef': add(0.55, 0.13, 0.51, '#fff', 0, top + 0.03, 0); add(0.44, 0.3, 0.42, '#fff', 0, top + 0.22, 0); break;
    case 'hood': add(0.54, 0.16, 0.5, c || '#5a3a7a', 0, top + 0.06, 0); add(0.54, 0.5, 0.1, c || '#5a3a7a', 0, 0.22, -0.23); add(0.08, 0.5, 0.46, c || '#5a3a7a', -0.27, 0.22, 0); add(0.08, 0.5, 0.46, c || '#5a3a7a', 0.27, 0.22, 0); break;
    case 'bow': add(0.1, 0.1, 0.06, c || '#e8508a', 0.12, top + 0.04, 0.16); add(0.12, 0.14, 0.04, c || '#e8508a', 0.02, top + 0.04, 0.16); add(0.12, 0.14, 0.04, c || '#e8508a', 0.22, top + 0.04, 0.16); break;
    case 'flower': add(0.16, 0.16, 0.08, c || '#f06aa0', 0.16, top + 0.1, 0.14); add(0.06, 0.06, 0.1, '#f7d64a', 0.16, top + 0.1, 0.17); break;
    case 'flowers': { // head covered in flowers (lies); t.black adds one black flower in front
      const cols = ['#f06aa0', '#e8323c', '#9a5ad8', '#ff9ad0', '#f7a8c8', '#d84a8a'];
      let i = 0;
      for (const x of [-0.2, 0, 0.2]) for (const z of [-0.2, 0, 0.2]) { add(0.18, 0.16, 0.18, cols[i++ % 6], x, top + 0.16 + ((i * 7) % 3) * 0.03, z); add(0.06, 0.06, 0.06, '#f7d64a', x, top + 0.26, z); }
      for (const x of [-0.27, 0.27]) for (const z of [-0.15, 0.1]) add(0.06, 0.12, 0.12, cols[i++ % 6], x, top - 0.08, z);
      if (t.black) { add(0.22, 0.2, 0.1, '#121014', 0.05, top + 0.1, 0.27); add(0.07, 0.07, 0.04, '#8a1a1a', 0.05, top + 0.1, 0.33); }
      break; }
    case 'bear': for (const x of [-0.19, 0.19]) { if (t.torn && x > 0) { add(0.14, 0.06, 0.1, c || '#a8743c', x, top + 0.02, 0); add(0.09, 0.07, 0.07, '#f4f0e6', x, top + 0.07, 0); continue; } add(0.18, 0.18, 0.1, c || '#a8743c', x, top + 0.07, 0); add(0.1, 0.1, 0.03, t.color2 || '#e8c08a', x, top + 0.07, 0.055); } add(0.24, 0.18, 0.06, t.color2 || '#e8c08a', 0, 0.15, 0.235); add(0.09, 0.06, 0.04, '#1a1210', 0, 0.2, 0.275); break; // teddy: ears, muzzle, nose (torn: one ear ripped)
    case 'bunny': for (const x of [-0.13, 0.13]) { add(0.13, 0.42, 0.08, c || '#f0eef4', x, top + 0.2, 0); add(0.07, 0.3, 0.03, t.color2 || '#f0a8c0', x, top + 0.2, 0.045); } break;
    case 'cat': for (const x of [-0.17, 0.17]) { add(0.16, 0.12, 0.08, c || '#f08a30', x, top + 0.04, 0.2); add(0.08, 0.1, 0.08, c || '#f08a30', x, top + 0.14, 0.2); } for (const sx of [-1, 1]) for (const y of [0.1, 0.16]) add(0.2, 0.018, 0.02, '#2a1a10', sx * 0.27, y, 0.3); break; // ears and whiskers, over a mask
    case 'headband': add(0.48, 0.06, 0.44, c || '#d23c3c', 0, top - 0.06, 0); break;
    case 'straw': add(0.8, 0.04, 0.76, c || '#d8b45a', 0, top + 0.03, 0); add(0.44, 0.16, 0.42, c || '#d8b45a', 0, top + 0.12, 0); break;
    case 'party': { const cone = new THREE.Mesh(new THREE.ConeGeometry(0.16, 0.4, 4), mat(c || '#3fb6e0')); cone.rotation.y = Math.PI / 4; cone.position.set(0, top + 0.22, 0); neck.add(cone); break; }
  }
}

// ---------- props held ----------
export function setHeld(ch, propName) {
  const ud = ch.userData;
  if (ud.heldName === propName) return;
  const hand = ud.arms[1].userData.hand;
  hand.clear();
  ud.heldName = propName;
  if (!propName) return;
  const p = makeProp(typeof propName === 'string' ? { type: propName, held: true } : { ...propName, held: true });
  hand.add(p);
}

// ---------- face ----------
export function setFace(ch, expr, blink, talk, look = 0) {
  const ud = ch.userData, s = ud.spec;
  const opts = { skin: s.mask || s.skin, expr, blink: !!blink && !s.mask, talk: !!talk && !s.mask, glasses: !!s.glasses, mustache: s.mustache ? (s.mustache === true ? (s.hair?.color || '#3a2a1a') : s.mustache) : 0, freckles: !!s.freckles, look, ...(s.iris ? { iris: s.iris } : {}), ...(s.shades ? { shades: true } : {}) };
  if (s.faceless) Object.assign(opts, { expr: expr === 'smile' ? 'slowsmile' : 'none', blink: false, talk: false }); // a blank page instead of a face
  const key = JSON.stringify(opts);
  if (key === ud.faceKey) return;
  ud.faceKey = key;
  ud.faceMat.map = faceTex(opts); ud.faceMat.needsUpdate = true;
}

// ---------- motion ----------
const D = Math.PI / 180;
const ease = (x) => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x);
const backOut = (x) => { x = Math.min(1, Math.max(0, x)); const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };

// Clips. t = seconds since clip started, g = global time. Returns pose.
// Pose: {legs:[xL,xR], arms:[[x,z],[x,z]] (L,R), head:[pitch,yaw,roll], bob, lean, roll, sit, lie}
export const CLIPS = {
  idle(t, g, r) { const b = Math.sin(g * 2.2 + r * 6); return { arms: [[b * 3 * D, 4 * D], [-b * 3 * D, -4 * D]], head: [Math.sin(g * 0.9 + r) * 3 * D, Math.sin(g * 0.5 + r * 3) * 10 * D, 0], bob: b * 0.008, elbows: [(-14 - b * 3) * D, (-14 + b * 3) * D], twist: Math.sin(g * 0.7 + r * 5) * 3 * D, breath: b, roll: Math.sin(g * 0.8 + r * 9) * 1.2 * D }; },
  talk(t, g, r) { const p = CLIPS.idle(t, g, r); const gest = Math.max(0, Math.sin(g * 1.7 + r * 4)); p.arms[1] = [-(20 + 35 * gest) * D, -8 * D]; p.arms[0] = [-(10 + 20 * Math.max(0, Math.sin(g * 1.3 + 2))) * D, 6 * D]; p.head[0] += Math.sin(g * 7) * 4 * D; p.talk = true; Object.assign(p, { elbows: [-(35 + 30 * Math.max(0, Math.sin(g * 1.3 + 1.7))) * D, -(45 + 40 * Math.max(0, Math.sin(g * 1.7 + r * 4 - 0.35))) * D], twist: Math.sin(g * 1.1 + r) * 6 * D }); return p; },
  walk(t, g, r, sp = 1) { // stance foot stays on the ground: the body drops as the legs spread; the swing knee folds
    const ph = g * 7 * sp, s = Math.sin(ph), k = Math.cos(ph), A = 30 * D;
    return { legs: [s * A - 4 * D, -s * A - 4 * D], knees: [8 * D + Math.max(0, -k) * 52 * D, 8 * D + Math.max(0, k) * 52 * D], arms: [[-s * 28 * D, 5 * D], [s * 28 * D, -5 * D]], elbows: [-(22 - s * 12) * D, -(22 + s * 12) * D],
      bob: -0.8 * (1 - Math.cos(s * A)) + 0.012, twist: s * 9 * D, lean: 4 * D, roll: k * 1.8 * D, head: [Math.abs(k) * 2 * D, -s * 6 * D, 0] }; },
  run(t, g, r) {
    const ph = g * 11.5, s = Math.sin(ph), k = Math.cos(ph);
    return { legs: [(s * 50 - 12) * D, (-s * 50 - 12) * D], knees: [(18 + Math.max(0, -k) * 85) * D, (18 + Math.max(0, k) * 85) * D], arms: [[-s * 48 * D, 8 * D], [s * 48 * D, -8 * D]], elbows: [-85 * D, -85 * D],
      bob: Math.abs(k) * 0.09 - 0.05, lean: 16 * D, twist: s * 14 * D, head: [-10 * D, -s * 8 * D, 0], squash: (1 - Math.abs(k)) * 0.04 }; },
  wave(t, g, r) { const p = CLIPS.idle(t, g, r); const up = backOut(t / 0.35); p.arms[1] = [-12 * D * up, (-138 * up + Math.sin(g * 10) * 8 * up) * D]; p.head[2] = 6 * D * up; Object.assign(p, { elbows: [-14 * D, 0], elbowsZ: [0, Math.sin(g * 10 - 0.5) * 24 * D * up], twist: -5 * D * up, roll: 3 * D * up }); return p; },
  point(t, g, r) { const p = CLIPS.idle(t, g, r); const up = backOut(t / 0.3); p.arms[1] = [-88 * up * D, -4 * D]; p.lean = 4 * D * up; Object.assign(p, { elbows: [-20 * D, -8 * D * up], twist: 12 * D * up }); return p; },
  point_up(t, g, r) { const p = CLIPS.idle(t, g, r); const up = backOut(t / 0.3); p.arms[1] = [-170 * up * D, -6 * D]; p.head[0] = -15 * D * up; Object.assign(p, { elbows: [-20 * D, -8 * D] }); return p; },
  cheer(t, g, r) { const s = Math.sin(g * 9); return { arms: [[0, (150 + s * 15) * D], [0, -(150 + s * 15) * D]], bob: Math.max(0, Math.sin(g * 9)) * 0.12, head: [-10 * D, 0, s * 5 * D], face: 'happy', elbowsZ: [(-15 + s * 18) * D, (15 - s * 18) * D], knees: [Math.max(0, -s) * 28 * D, Math.max(0, -s) * 28 * D], legs: [-Math.max(0, -s) * 14 * D, -Math.max(0, -s) * 14 * D], squash: Math.max(0, -s) * 0.05 - Math.max(0, s) * 0.03, twist: Math.sin(g * 4.5) * 8 * D }; },
  jump(t, g, r) { // crouch, take off, tuck, land
    const ph = (t % 1.0), cr = ph < 0.22 ? Math.sin(ph / 0.22 * Math.PI) : ph > 0.8 ? Math.sin((ph - 0.8) / 0.2 * Math.PI) * 0.8 : 0, a = Math.min(1, Math.max(0, (ph - 0.2) / 0.6)), h = 4 * a * (1 - a);
    return { legs: [(-cr * 32 - h * 34) * D, (-cr * 32 - h * 12) * D], knees: [(cr * 64 + h * 70) * D, (cr * 64 + h * 40) * D], arms: [[cr * 30 * D, h * 125 * D], [cr * 30 * D, -h * 125 * D]], elbows: [-20 * D, -20 * D], bob: h * 0.55 - cr * 0.12, squash: cr * 0.06 - h * 0.05, lean: cr * 14 * D, head: [-h * 10 * D, 0, 0] }; },
  hop(t, g, r) { const h = Math.max(0, Math.sin(Math.min(1, t / 0.6) * Math.PI)); return { arms: [[0, h * 100 * D], [0, -h * 100 * D]], bob: h * 0.5, legs: [-h * 25 * D, -h * 25 * D], knees: [h * 50 * D, h * 50 * D], squash: -h * 0.05 }; },
  shrug(t, g, r) { const k = ease(t / 0.25) * (1 - ease((t - 1.2) / 0.3)); return { arms: [[-30 * k * D, 45 * k * D], [-30 * k * D, -45 * k * D]], head: [0, 0, 12 * k * D], bob: 0.03 * k, elbows: [-75 * k * D - 14 * D, -75 * k * D - 14 * D], elbowsZ: [35 * k * D, -35 * k * D] }; },
  laugh(t, g, r) { const s = Math.sin(g * 18); return { arms: [[-35 * D, 18 * D], [-35 * D, -18 * D]], head: [(-16 + s * 6) * D, 0, s * 4 * D], bob: Math.abs(s) * 0.03, lean: -6 * D, face: 'laugh', elbows: [-70 * D, -70 * D], twist: Math.sin(g * 3) * 6 * D, squash: Math.abs(s) * 0.02 }; },
  sad(t, g, r) { const b = Math.sin(g * 1.2); return { arms: [[4 * D, 2 * D], [4 * D, -2 * D]], head: [22 * D, 0, b * 2 * D], lean: 8 * D, bob: -0.04, face: 'sad', elbows: [-8 * D, -8 * D], knees: [10 * D, 10 * D], legs: [-6 * D, -6 * D] }; },
  scared(t, g, r) { const s = Math.sin(g * 40) * 1.5 * D; return { arms: [[-48 * D, 24 * D], [-48 * D, -24 * D]], head: [8 * D, s * 2, s], lean: -6 * D, roll: s, face: 'scared', elbows: [-105 * D, -105 * D], knees: [16 * D, 16 * D], legs: [-10 * D, -10 * D], bob: -0.03 + Math.sin(g * 40) * 0.004 }; },
  think(t, g, r) { const p = CLIPS.idle(t, g, r); p.arms[1] = [-62 * D, 22 * D]; p.arms[0] = [-42 * D, -26 * D]; p.head = [-6 * D, 8 * D, 10 * D]; Object.assign(p, { elbows: [-75 * D, (-122 + Math.sin(g * 3) * 5) * D] }); return p; },
  nod(t, g, r) { const p = CLIPS.idle(t, g, r); p.head[0] = Math.sin(t * 9) * 14 * D * (t < 1.4 ? 1 : 0); return p; },
  headshake(t, g, r) { const p = CLIPS.idle(t, g, r); p.head[1] = Math.sin(t * 11) * 22 * D * (t < 1.4 ? 1 : 0); return p; },
  look_around(t, g, r) { const p = CLIPS.idle(t, g, r); p.head[1] = Math.sin(t * 1.8) * 45 * D; return p; },
  hold(t, g, r) { const p = CLIPS.idle(t, g, r); p.arms[1] = [-55 * D, -4 * D]; Object.assign(p, { elbows: [-14 * D, -38 * D] }); return p; },
  hold_up(t, g, r) { const p = CLIPS.idle(t, g, r); const up = backOut(t / 0.4); p.arms[1] = [-160 * up * D, -4 * D]; p.head[0] = -12 * up * D; Object.assign(p, { elbows: [-14 * D, -12 * D] }); return p; },
  give(t, g, r) { const p = CLIPS.idle(t, g, r); const up = ease(t / 0.5); p.arms[1] = [-68 * up * D, -4 * D]; p.arms[0] = [-50 * up * D, 4 * D]; p.lean = 6 * D * up; Object.assign(p, { elbows: [-34 * D, -22 * D], twist: 6 * up * D }); return p; },
  turn_key(t, g, r) { const p = CLIPS.idle(t, g, r); const up = ease(t / 0.3); p.arms[1] = [-85 * up * D, -4 * D]; p.handRoll = ease((t - 0.5) / 0.4) * 90 * D; p.lean = 5 * D; Object.assign(p, { elbows: [-14 * D, -18 * D] }); return p; },
  knock(t, g, r) { const p = CLIPS.idle(t, g, r); p.arms[1] = [-72 * D, -4 * D]; Object.assign(p, { elbows: [-14 * D, (-62 + Math.max(0, Math.sin(t * 14)) * 38) * D] }); return p; },
  dance(t, g, r) { const s = Math.sin(g * 8), c = Math.cos(g * 4); return { arms: [[0, (60 + s * 50) * D], [0, -(60 - s * 50) * D]], legs: [s * 18 * D, -s * 18 * D], head: [0, c * 15 * D, s * 10 * D], bob: Math.abs(s) * 0.08, roll: c * 5 * D, elbows: [-60 * D, -60 * D], elbowsZ: [s * 25 * D, s * 25 * D], knees: [Math.max(0, s) * 45 * D + 8 * D, Math.max(0, -s) * 45 * D + 8 * D], twist: c * 16 * D }; },
  sit(t, g, r) { const b = Math.sin(g * 2); return { legs: [-90 * D, -90 * D], arms: [[-30 * D, 4 * D], [-30 * D, -4 * D]], sit: 0.42, head: [b * 2 * D, Math.sin(g * 0.6 + r) * 10 * D, 0], knees: [88 * D, 88 * D], elbows: [-32 * D, -32 * D], breath: b }; },
  sleep(t, g, r) { return { lie: 1, head: [0, 0, 0], arms: [[0, 6 * D], [0, -6 * D]], face: 'sleepy', bob: Math.sin(g * 1.5) * 0.01, breath: Math.sin(g * 1.5) * 1.6, elbows: [-10 * D, -10 * D] }; },
  phone(t, g, r) { const p = CLIPS.idle(t, g, r); p.arms[1] = [-38 * D, -30 * D]; Object.assign(p, { elbows: [-14 * D, -128 * D] }); p.head = [2 * D, 6 * D, -7 * D + Math.sin(g * 2) * 2 * D]; return p; },
  tiptoe(t, g, r) { const p = CLIPS.walk(t, g * 0.45, r); p.lean = 12 * D; p.arms = [[-34 * D, 12 * D], [-34 * D, -12 * D]]; p.elbows = [-70 * D, -70 * D]; return p; },
  tpose(t, g, r) { return { arms: [[0, 88 * D], [0, -88 * D]], head: [8 * D, 0, 6 * D], roll: Math.sin(g * 1.1) * 1.2 * D }; },
  lie(t, g, r) { return { lie: 1, arms: [[0, 30 * D], [0, -30 * D]] }; },
  fall(t, g, r) { const k = ease(t / 0.5); return { lie: k, arms: [[0, 60 * k * D], [0, -60 * k * D]], face: 'shocked', knees: [40 * Math.sin(k * 3.14) * D + 12 * k * D, 25 * k * D], elbows: [-30 * k * D, -30 * k * D] }; },
  facepalm(t, g, r) { const p = CLIPS.idle(t, g, r); p.arms[1] = [-82 * D, 26 * D]; p.head = [18 * D, 0, 0]; p.face = 'bored'; Object.assign(p, { elbows: [-14 * D, -118 * D] }); return p; },
  hands_hips(t, g, r) { const p = CLIPS.idle(t, g, r); p.arms = [[14 * D, 48 * D], [14 * D, -48 * D]]; Object.assign(p, { elbows: [-20 * D, -20 * D], elbowsZ: [-82 * D, 82 * D] }); return p; },
  cross_arms(t, g, r) { const p = CLIPS.idle(t, g, r); p.arms = [[-38 * D, 8 * D], [-46 * D, -8 * D]]; p.head[0] = -4 * D; Object.assign(p, { elbows: [-62 * D, -62 * D], elbowsZ: [-62 * D, 62 * D] }); return p; },
  bow(t, g, r) { const k = Math.sin(Math.min(1, t / 1.2) * Math.PI); return { lean: 40 * k * D, arms: [[0, 0], [0, 0]] }; },
  reach(t, g, r) { const p = CLIPS.idle(t, g, r); const up = ease(t / 0.4); p.arms = [[-100 * up * D, 2 * D], [-100 * up * D, -2 * D]]; p.lean = 10 * up * D; Object.assign(p, { elbows: [-14 * D, -14 * D] }); return p; },
  shiver(t, g, r) { const s = Math.sin(g * 50) * 2 * D; return { arms: [[-40 * D, -10 * D], [-40 * D, 10 * D]], roll: s, head: [10 * D, 0, s], face: 'worried', elbows: [-88 * D, -88 * D], elbowsZ: [-40 * D, 40 * D], knees: [14 * D, 14 * D], legs: [-8 * D, -8 * D] }; },
  stomp(t, g, r) { const s = Math.max(0, Math.sin(g * 10)); return { legs: [-s * 30 * D, 0], arms: [[10 * D, 20 * D], [10 * D, -20 * D]], face: 'angry', head: [10 * D, 0, 0], knees: [s * 60 * D, 0], elbows: [-40 * D, -40 * D] }; },
  sweep(t, g, r) { const s = Math.sin(g * 5); return { arms: [[-50 * D, -20 * D + s * 10 * D], [-55 * D, 20 * D + s * 10 * D]], lean: 14 * D, head: [16 * D, 0, 0], roll: s * 3 * D, elbows: [-30 * D, -40 * D], twist: s * 14 * D }; },
  eat(t, g, r) { const p = CLIPS.idle(t, g, r); p.arms[1] = [-58 * D, 14 * D]; p.talk = Math.sin(g * 14) > 0; Object.assign(p, { elbows: [-30 * D, (-118 + Math.max(0, Math.sin(g * 6)) * 45) * D] }); return p; },
  climb(t, g, r) { const s = Math.sin(g * 7), c = Math.cos(g * 7); return { arms: [[(-150 + s * 24) * D, 6 * D], [(-150 - s * 24) * D, -6 * D]], elbows: [(-30 - s * 26) * D, (-30 + s * 26) * D], legs: [(-34 - s * 28) * D, (-34 + s * 28) * D], knees: [(58 + s * 30) * D, (58 - s * 30) * D], head: [-22 * D, 0, 0], bob: Math.abs(c) * 0.06, roll: s * 5 * D }; },
  dangle(t, g, r) { const s = Math.sin(g * 5); return { arms: [[-172 * D, 8 * D], [-172 * D, -8 * D]], elbows: [-4 * D, -4 * D], legs: [(-10 + s * 26) * D, (-10 - s * 26) * D], knees: [(24 - s * 20) * D, (24 + s * 20) * D], head: [-18 * D, 0, 0], roll: s * 6 * D, face: 'scared' }; },
  hug(t, g, r) { const b = Math.sin(g * 1.6); return { arms: [[-86 * D, 34 * D], [-86 * D, -34 * D]], elbows: [-26 * D, -26 * D], elbowsZ: [-34 * D, 34 * D], head: [6 * D, 16 * D, 6 * D], lean: 7 * D, bob: b * 0.01 }; },
  float(t, g, r) { const s = Math.sin(g * 2); return { bob: 0.4 + s * 0.15, arms: [[0, 40 * D], [0, -40 * D]], legs: [10 * D, -5 * D], head: [-5 * D, 0, s * 4 * D], knees: [(25 + s * 10) * D, (35 - s * 10) * D], elbows: [-20 * D, -20 * D] }; },
};

const F2 = [0, 0];
function full(p) { // every field present, so two poses can be mixed
  return { legs: p.legs || F2, knees: p.knees || F2, armX: [p.arms?.[0]?.[0] ?? 0, p.arms?.[1]?.[0] ?? 0], armZ: [p.arms?.[0]?.[1] ?? 0, p.arms?.[1]?.[1] ?? 0],
    elbows: p.elbows || [-12 * D, -12 * D], elbowsZ: p.elbowsZ || F2, head: p.head || [0, 0, 0],
    one: [p.bob || 0, p.sit || 0, p.lie || 0, p.lean || 0, p.roll || 0, p.twist || 0, p.squash || 0, p.breath || 0, p.handRoll || 0] };
}
function mix(a, b, k) { const o = {}; for (const f in a) o[f] = a[f].map((x, i) => x + (b[f][i] - x) * k); return o; }
const clampA = (x, m) => Math.max(-m, Math.min(m, x));

// Apply a pose to a character at time g with clip state.
// extra.prev = {clip, t} and extra.blend (0-1): crossfade from the previous clip, so gestures flow instead of snapping.
export function pose(ch, clipName, t, g, extra = {}) {
  const ud = ch.userData, r = (ud.seed % 1000) / 1000;
  const raw = (dt) => {
    const p = (CLIPS[clipName] || CLIPS.idle)(Math.max(0, t - dt), g - dt, r, extra.speed || 1);
    let q = full(p);
    if (extra.prev && extra.blend < 1) q = mix(full((CLIPS[extra.prev.clip] || CLIPS.idle)(Math.max(0, extra.prev.t - dt), g - dt, r, 1)), q, ease(extra.blend));
    return [p, q];
  };
  const [p, q] = raw(0), [, late] = raw(0.09); // late = where the body was a moment ago: wrists, hair and cape drag behind
  const [bob, sit, lie, lean, roll, twist, squash, breath, handRoll] = q.one;
  for (const i of [0, 1]) {
    ud.legs[i].rotation.set(q.legs[i], 0, i ? 0.025 : -0.025); ud.knees[i].rotation.x = q.knees[i];
    ud.arms[i].rotation.set(q.armX[i], 0, -q.armZ[i]); // clips: left + / right - = away from the body
    ud.elbows[i].rotation.set(q.elbows[i], 0, -q.elbowsZ[i]);
    const dx = (late.armX[i] + late.elbows[i]) - (q.armX[i] + q.elbows[i]), dz = (late.armZ[i] + late.elbowsZ[i]) - (q.armZ[i] + q.elbowsZ[i]);
    ud.hands[i].rotation.set(clampA(dx * 0.8, 0.5), 0, clampA(-dz * 0.8, 0.5));
  }
  ud.arms[1].userData.hand.rotation.y = handRoll;
  ud.upper.rotation.set(lie ? 0 : lean * 1.15, twist, 0);
  const br = 1 + breath * 0.008; ud.upper.scale.set(br, 1, 1 + breath * 0.02);
  const hx = q.head[0] + (extra.headPitch || 0) - (lie ? 0 : lean * 0.35), hy = q.head[1] + (extra.headYaw || 0) - twist * 0.7;
  ud.neck.rotation.set(hx, hy, q.head[2]);
  ud.dangle.rotation.set(clampA((late.head[0] - q.head[0]) * 1.5 - (late.one[0] - bob) * 3, 0.6) - hx * 0.6, 0, clampA((late.head[1] - q.head[1]) * 1.5, 0.6) - q.head[2] * 0.7);
  if (ud.cape) ud.cape.rotation.x = 0.06 + lean * 0.9 + clampA((bob - late.one[0]) * -2, 0.3) + Math.sin(g * 2.4) * 0.03;
  ud.body.position.y = bob - sit;
  const st = ud.spec.stretch || [1, 1, 1]; ud.body.scale.set((1 + squash * 0.6) * st[0], (1 - squash) * st[1], (1 + squash * 0.6) * st[2]);
  ud.body.rotation.set(0, 0, roll);
  if (lie) { ud.body.rotation.x = -Math.PI / 2 * lie; ud.body.position.y = 0.22 * lie + bob; ud.body.position.z = 0.9 * lie; } else ud.body.position.z = 0;
  return p;
}
