// « The Giant's Stairs »: a town (origin, ground y=0, people 2 units tall) held in the hands of a stone giant about 290 units tall.
// buildSet({type:'giant', ...}). All times are absolute seconds (written by make_story.py). Tracks: [[t, v], ...] or [[t, x, y, z], ...], eased.
// The town never moves: when the giant steps down, the stairs and the valley move up instead, so actors keep normal coordinates.
import * as THREE from './lib/three.module.min.js';
import { makeProp, M, TM } from './props.js';
import { surfaceTex, rng, shade } from './textures.js';

const RISE = 78, TREAD = 110, V = (x, y, z) => new THREE.Vector3(x, y, z);
const D = Math.PI / 180;
const ease = (x) => { x = Math.min(1, Math.max(0, x)); return x * x * x * (x * (x * 6 - 15) + 10); };
export function track(tr, t, dflt = 0) {
  if (tr == null) return dflt; if (!Array.isArray(tr)) return tr;
  const val = (k) => (k.length === 2 ? k[1] : k.slice(1));
  if (t <= tr[0][0]) return val(tr[0]);
  for (let i = 0; i + 1 < tr.length; i++) if (t < tr[i + 1][0]) {
    const k = ease((t - tr[i][0]) / (tr[i + 1][0] - tr[i][0])), a = val(tr[i]), b = val(tr[i + 1]);
    return Array.isArray(a) ? a.map((x, j) => x + (b[j] - x) * k) : a + (b - a) * k;
  }
  return val(tr[tr.length - 1]);
}
const boxes = new Map();
function box(g, w, h, d, m, x = 0, y = 0, z = 0, r = 0, rot) {
  const k = `${w},${h},${d}`; if (!boxes.has(k)) boxes.set(k, new THREE.BoxGeometry(w, h, d));
  const o = new THREE.Mesh(boxes.get(k), m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; if (r) o.userData.r = r; if (rot) o.rotation.set(...rot); g.add(o); return o;
}
const glow = (c, i, o = {}) => new THREE.MeshLambertMaterial({ color: shade(c, 0.3), emissive: c, emissiveIntensity: i * 0.6, ...o });
const P = (g, o) => { const p = makeProp(o); g.add(p); return p; };

// ---------- the town: a round village on a disc of earth ----------
export function town(g, o = {}) {
  const r = rng(o.seed ?? 5), R = 27, n = o.houses ?? 15;
  const disc = new THREE.Mesh(new THREE.CylinderGeometry(R, R - 1, 1.2, 40), TM('grass', '#6fb84a', [10, 10])); disc.position.y = -0.62; disc.receiveShadow = disc.castShadow = true; g.add(disc);
  const earth = new THREE.Mesh(new THREE.CylinderGeometry(R - 0.6, R - 6, 6, 24), TM('dirt', '#8a6444', [14, 2])); earth.position.y = -4.2; earth.castShadow = earth.receiveShadow = true; g.add(earth);
  const sq = new THREE.Mesh(new THREE.CylinderGeometry(15.5, 15.5, 0.1, 40), TM('cobble', '#c2b6a2', [9, 9])); sq.position.y = 0; sq.receiveShadow = true; g.add(sq);
  const path = new THREE.Mesh(new THREE.BoxGeometry(6, 0.1, 13), TM('cobble', '#c2b6a2', [2, 4])); path.position.set(0, 0, 19.5); path.receiveShadow = true; g.add(path);
  const roofs = ['#d8483a', '#3f9a5a', '#7a52b8', '#e08a2a', '#2f7ac0'], walls = ['#f2e2bc', '#f0b890', '#bcd8e8', '#f4d878', '#d4e4a8', '#f0c4d0'];
  for (let i = 0; i < n; i++) { // open towards +z
    const a = (-140 + 280 * i / (n - 1)) * D, x = Math.sin(a) * 19.6, z = -Math.cos(a) * 19.6;
    P(g, { type: i % 5 === 2 ? 'shop' : 'house', at: [x, z], rot: -a / D, w: 5, d: 4.6, h: 3.2 + (i % 3) * 1.4, color: walls[i % 6], color2: roofs[i % 5], seed: i + 3, night: o.night, text: i % 5 === 2 ? ['BAKERY', 'TOYS', 'BOOKS'][Math.floor(i / 5) % 3] : undefined });
  }
  P(g, { type: 'clocktower', at: [0, -11.6], h: 12.5, w: 3, color: '#d09a6a', color2: '#d8483a', hour: o.hour ?? 12, minute: o.minute ?? 0 });
  for (const [x, z] of [[-9.5, -5], [9.5, -5], [-10, 7], [10, 7], ...(o.front_lamps === false ? [] : [[-4, 21], [4, 21]])]) P(g, { type: 'lamp', at: [x, z], night: o.night });
  for (const [x, z, s] of [[-14.2, 13.5, 1], [14.6, 13, 1], [-23.6, 4, 0.8], [23.8, 6, 0.8]]) P(g, { type: 'tree', at: [x, z], seed: Math.round(x), size: 2.6 * s, h: 2.4 });
  const wm = TM('stone', '#c8c0b0', [2, 1]); // low wall round the edge
  for (let i = 0; i < 46; i++) { const a = i / 46 * Math.PI * 2; box(g, 3.62, 1.05, 0.8, i % 2 ? wm : TM('stone', '#bab2a2', [2, 1]), Math.sin(a) * 26.3, 0.5, Math.cos(a) * 26.3, 0, [0, a, 0]); }
}

// ---------- the giant ----------
const STONE = '#9aa3a6', STONE2 = '#8a9498', MOSS = '#6a9e48', CHAR = '#221c1d';
function basis(o, a, b, fwd) { // put a limb built along +y (length = distance) from a to b, its +z side towards fwd
  const y = b.clone().sub(a).normalize(), x = new THREE.Vector3().crossVectors(y, fwd).normalize(), z = new THREE.Vector3().crossVectors(x, y);
  o.position.copy(a); o.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, z));
}
function ik(a, b, l1, l2, pole) {
  const d = b.clone().sub(a), L = Math.min(d.length(), (l1 + l2) * 0.999); d.normalize();
  const c = (l1 * l1 + L * L - l2 * l2) / (2 * l1 * L), s = Math.sqrt(Math.max(0, 1 - c * c));
  const p = pole.clone().addScaledVector(d, -pole.dot(d)).normalize();
  return a.clone().addScaledVector(d, l1 * c).addScaledVector(p, l1 * s);
}
export function makeGiant(o = {}) {
  const G = new THREE.Group(), st = M(STONE), st2 = M(STONE2), st3 = M('#a9b2b4'), ms = M(MOSS), ms2 = M('#7db356'), ch = M(CHAR), r = rng(11);
  const ember = glow('#ff4206', 0.95), ember2 = glow('#ff9a1c', 0.95);
  const cracks = (g, w, h, z, n, x0 = 0, y0 = 0) => { // glowing cracks on the burnt side
    for (let i = 0; i < n; i++) { let x = x0 + (r() - 0.5) * w * 0.85, y = y0 + (r() - 0.5) * h * 0.85; for (let k = 0; k < 4; k++) { const L = h * (0.05 + r() * 0.07), a = (r() - 0.5) * 1.7; box(g, 1.5, L, 0.8, i % 3 ? ember : ember2, x, y, z, 0, [0, 0, a]); x += -Math.sin(a) * L * 0.92; y += Math.cos(a) * L * 0.92; if (Math.abs(x - x0) > w * 0.47 || Math.abs(y - y0) > h * 0.47) break; } }
  };
  // body: origin = the hips
  const body = new THREE.Group(); G.add(body);
  box(body, 108, 100, 58, st, 0, 66, 0, 7); box(body, 84, 34, 50, st2, 0, 4, 0, 6);
  for (const s of [-1, 1]) { box(body, 46, 34, 8, st2, s * 25, 88, 27, 4); box(body, 34, 9, 40, ms, s * 38, 118, 2, 4); box(body, 26, 6, 26, ms, s * 44, 122, 4, 3); box(body, 9, 26, 4, ms, s * 46, 104, 29, 2); }
  box(body, 58, 20, 6, st2, 0, 52, 27.5, 3); box(body, 40, 14, 6, st2, 4, 30, 27.5, 3);
  box(body, 106, 98, 3, ch, 0, 66, -28.6, 1.4); box(body, 82, 32, 3, ch, 0, 4, -24.8, 1.2); for (let i = 0; i < 26; i++) box(body, 9 + r() * 20, 8 + r() * 16, 2, M(['#2e2627', '#171314', '#3a2d2a'][i % 3]), (r() - 0.5) * 84, 24 + r() * 84, -30, 1.6); cracks(body, 104, 96, -31.2, 20, 0, 66); cracks(body, 80, 30, -26.6, 4, 0, 4);
  for (const [x, s, k] of [[-46, 5.2, 0], [-38, 3.2, 2]]) { const p = makeProp({ type: 'pine', at: [x, k === 2 ? 10 : 2], seed: k, color: '#3f8a4e' }); p.scale.setScalar(s); p.position.y = 124; body.add(p); }
  for (let i = 0; i < 22; i++) { const w = 9 + r() * 16, h = 7 + r() * 11; box(body, w, h, 3, i % 3 ? st2 : st3, (r() - 0.5) * 90, 24 + r() * 84, 28.2, 2.2); }
  for (let i = 0; i < 9; i++) box(body, 6 + r() * 10, 5 + r() * 14, 4, i % 2 ? ms : ms2, (r() < 0.5 ? -1 : 1) * (22 + r() * 28), 22 + r() * 96, 28.6, 2);
  // head
  const head = new THREE.Group(); head.position.set(0, 114, 2); body.add(head);
  box(head, 34, 14, 34, st2, 0, 2, -2, 4); box(head, 68, 58, 58, st, 0, 36, 0, 9);
  box(head, 64, 8, 7, st2, 0, 55, 28, 3); box(head, 13, 13, 9, st2, 0, 27, 31, 4); box(head, 50, 13, 6, st2, 0, 12, 27.5, 4);
  for (let i = 0; i < 7; i++) box(head, 6 + r() * 9, 5 + r() * 6, 3, i % 2 ? st3 : st2, (r() < 0.5 ? -1 : 1) * (12 + r() * 16), 10 + r() * 12, 28.6, 1.8);
  for (const s of [-1, 1]) {
    box(head, 9, 22, 18, st2, s * 37, 34, 0, 3.4);
    box(head, 21, 19, 3, M('#23201f'), s * 17, 37, 28.2, 3.4); // eye socket
  }
  const eyes = [], pup = [];
  for (const s of [-1, 1]) { const e = new THREE.Group(); e.position.set(s * 17, 36.5, 29.4); head.add(e); box(e, 15, 14, 3, glow('#ffb52e', 0.75), 0, 0, 0, 4.5); const p = new THREE.Group(); e.add(p); box(p, 6.4, 7.6, 1.6, M('#3a2208'), 0, 0, 1.5, 2.6); box(p, 2.4, 2.4, 1, glow('#ffffff', 0.9), 1.5, 2, 2.3, 1); eyes.push(e); pup.push(p); }
  const lids = []; for (const s of [-1, 1]) lids.push(box(head, 25, 8, 8, st2, s * 17.5, 47.5, 30.4, 3, [0, 0, -s * 0.26]));
  box(head, 60, 7, 52, ms, 0, 66.5, 0, 3); box(head, 30, 6, 30, ms, -8, 71, -4, 2.6); box(head, 10, 16, 5, ms, -26, 58, 28.5, 2); box(head, 5, 24, 16, ms, 34.5, 54, -6, 2);
  { const p = makeProp({ type: 'tree', at: [12, -4], seed: 4, color: '#5aa63e' }); p.scale.setScalar(4.4); p.position.y = 69; head.add(p); }
  box(head, 66, 56, 3, ch, 0, 36, -28.6, 1.4); cracks(head, 64, 54, -30.4, 6, 0, 36);
  const tear = box(head, 8, 10.5, 6, new THREE.MeshLambertMaterial({ color: '#7fd0ff', emissive: '#4aa0e0', emissiveIntensity: 0.5 }), 16.5, 28, 32, 2.9); tear.visible = false;
  // limbs, built along +y
  const limb = (w, L, d, mm, back) => { const g = new THREE.Group(); box(g, w, L + w * 0.5, d, mm, 0, L / 2, 0, 5); if (back) { box(g, w - 2, L + w * 0.4, 2.4, ch, 0, L / 2, -d / 2, 1); cracks(g, w, L, -d / 2 - 1.4, 3, 0, L / 2); } G.add(g); return g; };
  const LA = 66, LB = 66, LT = 54, LS = 48, arms = [], legs = [];
  for (const s of [-1, 1]) {
    const up = limb(32, LA, 32, st, true), fo = limb(29, LB, 29, st2); box(fo, 20, 34, 3.5, ms, 2, 26, 14.6, 1.6); box(up, 26, 24, 3, ms, 0, 16, 15.6, 1.4);
    const hand = new THREE.Group(); G.add(hand); // origin = wrist; fingers along +z, palm up
    box(hand, 30, 12, 52, st, -s * 7, -1.5, 27, 5);
    // fingers follow the round edge of the town: [x from the wrist, z of the knuckle]
    for (const [fx, fz] of [[-18.5, 52.5], [-10, 50.5], [-1.5, 46], [7, 38]]) { box(hand, 7.6, 9.5, 16, st2, s * fx, -1.5, fz + 1, 3); box(hand, 7.4, 24, 8.4, st, s * fx, 6.5, fz + 9.5, 3.2); }
    box(hand, 12, 11, 22, st2, s * 9, 0, 28, 3.6); box(hand, 9.6, 32, 12, st, s * 14, 12, 31, 3.8); // thumb, outer side
    arms.push({ s, up, fo, hand });
    const th = limb(37, LT, 38, st, true), sh = limb(35, LS, 36, st2, true), foot = new THREE.Group(); box(foot, 44, 18, 62, st, 0, 9, 10, 5); box(foot, 30, 5, 34, ms, 0, 19, 18, 2); box(foot, 42, 16, 2.4, ch, 0, 9, -21.4, 1); G.add(foot);
    legs.push({ s, th, sh, foot });
  }
  const FWD = V(0, 0, 1);
  // pose: {hips:[x,y,z], lean, headYaw, headPitch, hand:[[x,y,z,pitch],[...]], foot:[[x,y,z],[...]], blink 0-1, tear 0-1}
  G.userData.pose = (p) => {
    body.position.set(...p.hips); body.rotation.set((p.lean || 0) * D, 0, 0); body.updateMatrix();
    head.rotation.set((p.headPitch || 0) * D, (p.headYaw || 0) * D, (p.headRoll || 0) * D);
    for (const e of eyes) e.scale.y = Math.max(0.06, 1 - (p.blink || 0)); for (const l of lids) l.position.y = 47.5 - (p.blink || 0) * 5; for (const q of pup) q.position.set((p.look?.[0] || 0) * 4, (p.look?.[1] ?? -0.55) * 3.4, 0);
    tear.visible = p.tear > 0; if (p.tear > 0) { const k = Math.min(1, p.tear); tear.position.y = 29 - k * k * (o.tear_fall ?? 104); tear.position.z = 32 + k * 9; const q = Math.min(1, k * 4); tear.scale.setScalar(q); }
    arms.forEach((a, i) => {
      const sh = V(a.s * 66, 97, 2).applyMatrix4(body.matrix), h = p.hand[i], w = V(h[0], h[1], h[2]);
      a.hand.position.copy(w); a.hand.rotation.set((h[3] || 0) * D, 0, 0);
      const el = ik(sh, w, LA, LB, V(a.s * (p.elbowOut ?? 1), -0.55, -0.35)); basis(a.up, sh, el, FWD); basis(a.fo, el, w, V(0, 1, 0.4)); a.joints = { sh, el, w };
    });
    legs.forEach((l, i) => {
      const hp = V(l.s * 27, 0, 0).applyMatrix4(body.matrix), f = p.foot[i], an = V(f[0], f[1] + 20, f[2]);
      l.foot.position.set(f[0], f[1], f[2]); l.foot.rotation.x = (f[3] || 0) * D;
      const kn = ik(hp, an, LT, LS, V(l.s * 0.12, 0.1, 1)); basis(l.th, hp, kn, FWD); basis(l.sh, kn, an, FWD);
    });
    G.userData.joints = arms.map((a) => Object.fromEntries(Object.entries(a.joints).map(([k, v]) => [k, v.toArray().map(Math.round)])));
  };
  return G;
}
const HIPS = [0, -46, -92], HAND = [[-24, -12.5, -31, 0], [24, -12.5, -31, 0]], FOOT = [[-30, -150, -92], [30, -150, -92]];

// ---------- stairs, fire, valley ----------
function flames(g, list, seed = 3) { // list: [x, y, z, height, width]
  const r = rng(seed), mats = [glow('#ff3206', 0.9, { fog: false }), glow('#ff6608', 0.95, { fog: false }), glow('#ffb818', 0.98, { fog: false })], fl = [];
  for (const [x, y, z, h, w] of list) for (let i = 0; i < 5; i++) { const k = 1 - i * 0.17, m = box(g, w * k * 0.8, h * (0.45 + r() * 0.55) * (i ? 0.8 : 1), w * k * 0.7, mats[i < 2 ? 0 : i < 4 ? 1 : 2], x + (r() - 0.5) * w, y, z + (i - 1) * w * 0.28, w * 0.12); m.castShadow = false; m.userData.h = m.geometry.parameters.height; fl.push([m, r() * 9, x, y]); }
  g.userData.update = (t) => { for (const [m, s, x, y] of fl) { const k = 0.8 + Math.sin(t * 7 + s * 3) * 0.16 + Math.sin(t * 12.3 + s) * 0.1; m.scale.y = k; m.position.y = y + m.userData.h * k / 2; m.rotation.z = Math.sin(t * 4 + s) * 0.09; } };
}
function puff(g, x, y, z, s, c, seed, op) { P(g, { type: 'cloud', at: [x, z], y_offset: y, size: s, color: c, seed, opacity: op }); }

export function giantSet(g, o) {
  const an = o.anim || {}, r = rng(21), upd = [];
  // ----- stairs (step 0 = under the giant's feet, positive = up and back)
  const S = new THREE.Group(); g.add(S);
  const lo = o.valley ? (o.stairs_from ?? 1) : (o.bottom ?? -1), hi = o.top ?? 12, sc = ['#b9aa98', '#ab9d8d', '#b2a393'];
  const stepY = (k) => -150 + RISE * k, stepZ = (k) => -37 - TREAD * k; // top of the step, its front edge
  for (let k = lo; k <= hi; k++) {
    const burnt = k >= hi - 4, c = burnt ? ['#6a5450', '#5a4644', '#4c3c3c'][Math.max(0, Math.min(2, k - hi + 4))] : sc[((k % 3) + 3) % 3];
    box(S, 420, RISE + 60, TREAD + 40, M(c), 0, stepY(k) - (RISE + 60) / 2, stepZ(k) - (TREAD + 40) / 2, 3);
    if (!burnt && o.moss !== false) for (let i = 0; i < 4; i++) box(S, 26 + r() * 50, 5, 14 + r() * 18, M('#7aa458'), (r() - 0.5) * 380, stepY(k) - 0.5, stepZ(k) - 14 - r() * 60, 2);
    for (let i = 0; i < 9; i++) box(S, 22 + r() * 46, 14 + r() * 20, 5, M(shade(c, i % 2 ? 1.07 : 0.9)), (r() - 0.5) * 380, stepY(k) - 14 - r() * 50, stepZ(k) - 1.6, 3);
    box(S, 424, 9, 12, M(shade(c, 1.12)), 0, stepY(k) - 3.4, stepZ(k) - 4, 3);
    for (const s of [-1, 1]) for (let i = 0; i < 2; i++) { const h = 150 + r() * 130; box(S, 130 + r() * 60, h + 120, TREAD + 30, M(burnt ? ['#54443f', '#493b39', '#5e4a42'][i + (k & 1)] : ['#a08f86', '#8f8088', '#ab9a90'][i + (k & 1)]), s * (275 + i * 130 + r() * 20), stepY(k) + 20 + i * 70 + r() * 40 - (h + 120) / 2 + h * 0.35, stepZ(k) - TREAD / 2, 5); }
  }
  if (o.fire !== 'none') {
    const F = new THREE.Group(); S.add(F); const L = [];
    if (o.fire === 'near') { for (let i = 0; i < 26; i++) L.push([(r() - 0.5) * 420, stepY(2 + (i % 3)) - 6, stepZ(2 + (i % 3)) - 18 - r() * 60, 90 + r() * 130, 42 + r() * 30]); for (let i = 0; i < 10; i++) L.push([(i - 4.5) * 44, stepY(1) - 4, stepZ(1) - 70, 60 + r() * 60, 36]); }
    for (let i = 0; i < (o.fire_n ?? 34); i++) { const k = hi - (i % 4); L.push([(r() - 0.5) * (k === hi ? 620 : 420), stepY(k) - 8, stepZ(k) - 20 - r() * 70, (k === hi ? 150 : 80) + r() * 120, 50 + r() * 45]); }
    flames(F, L);
    for (let i = 0; i < 16; i++) puff(S, (r() - 0.5) * 900, stepY(hi) + 190 + r() * 200, stepZ(hi) - 60 - r() * 160, 120 + r() * 110, ['#5a4650', '#7a5650', '#3e333c'][i % 3], i);
  }
  for (const [k, x] of o.towns || []) { const T = new THREE.Group(); town(T, { seed: 40 + k, houses: 11, night: true }); T.position.set(x, stepY(k) + 7, stepZ(k) - 46); T.scale.setScalar(1.55); S.add(T); }
  // ----- bottom: darkness, or the green valley
  const dark = new THREE.Group(); S.add(dark);
  if (!o.valley && o.dark !== false) { const bm = new THREE.MeshBasicMaterial({ color: '#04040a', fog: false }); box(dark, 2600, 4, 1500, bm, 0, stepY(lo) - 26, stepZ(lo) + 752); }
  let val = null;
  if (o.valley) {
    val = new THREE.Group(); g.add(val);
    const gr = new THREE.Mesh(new THREE.PlaneGeometry(3000, 3000), new THREE.MeshLambertMaterial({ map: surfaceTex('grass', '#7cc650', [o.studs ?? 420, o.studs ?? 420]) })); gr.rotation.x = -Math.PI / 2; gr.receiveShadow = true; val.add(gr);
    const clear = (x, z) => Math.hypot(x, z) < 46 || (Math.abs(x) < 120 && z < 0 && z > -420) || (o.lane && Math.abs(x) < o.lane && z > 0 && z < 160);
    for (let i = 0; i < 260; i++) { const a = r() * 6.283, R = 44 + r() * r() * 420, x = Math.cos(a) * R, z = Math.sin(a) * R + 30; if (clear(x, z) || z < -140) continue; P(val, { type: r() < 0.3 ? 'pine' : 'tree', at: [x, z], seed: i }); }
    for (let i = 0; i < 190; i++) { const a = r() * 6.283, R = 30 + r() * 110, x = Math.cos(a) * R, z = Math.sin(a) * R; if (Math.hypot(x, z) < 31) continue; P(val, { type: r() < 0.75 ? 'flower' : 'bush', at: [x, z], seed: i, color: r() < 0.75 ? ['#f06aa0', '#ffd84a', '#ffffff', '#9a7aff'][i % 4] : undefined }); }
    for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283, R = 420 + r() * 160; if (Math.sin(a) < -0.3) continue; P(val, { type: 'hill', at: [Math.cos(a) * R, Math.sin(a) * R], size: 150 + r() * 110, color: ['#74bc4c', '#82c656', '#68ae48'][i % 3] }); }
  }
  // ----- clouds
  for (const [x, y, z, s, c] of o.clouds || []) puff(g, x, y, z, s, c || '#ffffff', Math.round(x + z), 0.95);
  // ----- town and giant
  if (o.town !== false) { const T = new THREE.Group(); town(T, { hour: o.hour, minute: o.minute, front_lamps: o.front_lamps }); g.add(T); if (o.town_at) T.position.set(...o.town_at); }
  if (o.giant !== false) {
    const GG = makeGiant(o); g.add(GG); GG.position.set(...(o.giant_at || [0, 0, 0])); GG.rotation.y = (o.giant_yaw || 0) * D;
    upd.push((t) => {
      const p = { hips: [...HIPS], hand: HAND.map((h) => [...h]), foot: FOOT.map((f) => [...f]), headYaw: track(an.headYaw, t), headPitch: track(an.headPitch, t, o.headPitch ?? 6), lean: track(an.lean, t), tear: an.tear ? (t - an.tear[0]) / (an.tear[1] - an.tear[0]) : 0 };
      const bl = (t + 2.3) % 4.3; p.blink = Math.max(track(an.blink, t), bl < 0.3 ? Math.sin(bl / 0.3 * Math.PI) : 0);
      p.hips[1] += Math.sin(t * 1.1) * 0.7; p.look = track(an.look, t, o.eyes); p.headRoll = track(an.headRoll, t);
      let sy = track(an.stairsY, t, o.stairs_y ?? 0), sz = o.stairs_z ?? 0;
      if (an.step) { // one step down: left foot, then right foot; the stairs come up
        const [t0, t1] = an.step, u = Math.min(1, Math.max(0, (t - t0) / (t1 - t0))), s = ease((u - 0.12) / 0.88);
        const f = [ease(u / 0.6), ease((u - 0.42) / 0.58)]; sy += RISE * s; sz -= TREAD * s;
        for (const i of [0, 1]) { p.foot[i][1] += RISE * s - RISE * f[i] + Math.sin(f[i] * Math.PI) * 16; p.foot[i][2] += -TREAD * s + TREAD * f[i]; }
        p.lean += Math.sin(u * Math.PI) * 5; p.hips[1] += Math.sin(u * Math.PI) * 3;
      }
      if (an.kneel) { // the ground comes up to the town, he goes down on his knees
        const k = track(an.kneel, t), gy = -150 + (150 - 3.4) * k; val.position.y = gy; sy = gy + 150; sz = -70;
        p.hips[1] += 74 * k; p.lean += 12 * k; for (const i of [0, 1]) { p.foot[i][1] = gy; p.foot[i][2] -= 26 * k; } p.headPitch += 8 * k;
        const op = track(an.open, t); for (const i of [0, 1]) { p.hand[i][0] += (i ? 1 : -1) * 24 * op; p.hand[i][1] += 3 * k; }
      } else if (val) val.position.y = o.valley_y ?? 0;
      if (an.walk) { // climbs n steps with empty hands: [t0, t1, first step, last step]
        const [t0, t1, a, b] = an.walk, q = a + (b - a) * Math.min(1, Math.max(0, (t - t0) / (t1 - t0))), n = Math.floor(q), u = q - n, lead = ((n % 2) + 2) % 2;
        const bs = n + ease(u); p.hips[1] += RISE * bs + 2 + Math.sin(u * Math.PI) * 4; p.hips[2] += TREAD * bs; p.lean += 9;
        for (const i of [0, 1]) { const f = i === lead ? n + ease(u / 0.62) * 1 : Math.max(n - 0, n) + ease((u - 0.4) / 0.6); p.foot[i][1] += RISE * f + Math.sin((f - n) * Math.PI) * 20; p.foot[i][2] += TREAD * f; }
        for (const i of [0, 1]) p.hand[i] = [(i ? 1 : -1) * 86, -46 + RISE * bs, -92 + TREAD * bs + 20 + Math.sin(q * Math.PI + (i ? 0 : Math.PI)) * 16, 78]; p.elbowOut = 0.6;
      }
      if (an.wave) { const k = track(an.wave, t); p.hand[1][1] += 60 * k; }
      GG.userData.pose(p); S.position.set(0, sy, sz);
    });
  } else { S.position.set(0, o.stairs_y ?? 0, o.stairs_z ?? 0); if (val) val.position.y = o.valley_y ?? 0; }
  // ----- floating things: {type:'...', at:[x,z], y, up, t0, t1 (landing), spin}
  for (const f of o.floats || []) { const p = makeProp({ ...f.item, at: [f.at[0], f.at[1]] }), y0 = f.y ?? 0; g.add(p); const ph = f.at[0] * 3 + f.at[1];
    upd.push((t) => { const h = floatY(t, f.t0, f.t1) * (f.up ?? 1.6), k = floatY(t, f.t0, f.t1); p.position.y = y0 + h + (k > 0.5 ? Math.sin(t * 2.2 + ph) * 0.12 : 0); p.rotation.set(k * Math.sin(t * 1.3 + ph) * 0.35, (f.item.rot || 0) * D + k * Math.sin(t * 0.8 + ph) * 0.5, k * Math.cos(t * 1.1 + ph) * 0.35 + (f.flip ? k * (t - f.t0) * f.flip : 0)); }); }
  g.userData.update = (t) => upd.forEach((u) => u(t));
  return {};
}
// height of what floats while the town falls (0-1): lifts gently, hangs, then drops at the landing
export function floatY(t, t0, t1) { if (t <= t0 || t >= t1) return 0; const u = ease((t - t0) / 1.1), v = Math.max(0, (t - (t1 - 0.22)) / 0.22); return u * (1 - v * v); }
