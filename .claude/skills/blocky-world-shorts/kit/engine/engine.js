// Blocky World engine: story.json + words.json -> frames. Everything is a pure function of the frame number.
import * as THREE from './lib/three.module.min.js';
import { makeCharacter, setFace, setHeld, pose, CLIPS } from './chars.js';
import { buildSet } from './sets.js';
import { floatY } from './giant.js';
import { faceTex, EXPRESSIONS, rng, hashStr, STYLE } from './textures.js';

const WIDE = new URLSearchParams(location.search).has('wide'); // long videos: 1920x1080 (story.wide)
const W = WIDE ? 1920 : 1080, H = WIDE ? 1080 : 1920;
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
const out = document.getElementById('out'); out.width = W; out.height = H; const ctx = out.getContext('2d');

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(40, W / H, 0.1, 3000);
const hemi = new THREE.HemisphereLight('#cfe6ff', '#6a5a40', 1.2); scene.add(hemi);
const sun = new THREE.DirectionalLight('#fff4dc', 2.6); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0005; sun.shadow.normalBias = 0.02;
Object.assign(sun.shadow.camera, { left: -22, right: 22, top: 22, bottom: -22, near: 1, far: 140 });
scene.add(sun); scene.add(sun.target);
const amb = new THREE.AmbientLight('#ffffff', 0.25); scene.add(amb);
const fill = new THREE.PointLight('#ffd9a0', 0, 18, 1.5); scene.add(fill);

// sky dome
const skyMat = new THREE.ShaderMaterial({
  side: THREE.BackSide, depthWrite: false, fog: false,
  uniforms: { top: { value: new THREE.Color('#5aa0f0') }, bottom: { value: new THREE.Color('#cfe6ff') } },
  vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.0); }',
  fragmentShader: 'uniform vec3 top; uniform vec3 bottom; varying vec3 vP;\nvoid main(){ float k = smoothstep(-0.05, 0.55, vP.y); gl_FragColor = vec4(mix(bottom, top, k), 1.0);\n#include <colorspace_fragment>\n}',
});
const sky = new THREE.Mesh(new THREE.SphereGeometry(400, 24, 12), skyMat); scene.add(sky);

// ---------- looks ----------
export const LOOKS = {
  DAY_SUN: { top: '#4f97ee', bottom: '#cfe6ff', fog: ['#cfe6ff', 50, 220], hemi: ['#d6ebff', '#7a6a4a', 1.25], sun: ['#fff4dc', 2.7], el: 52, az: 35, amb: 0.25, exp: 1.05 },
  MORNING: { top: '#7fb4f0', bottom: '#ffe2c4', fog: ['#ffe2c4', 45, 200], hemi: ['#ffe8d0', '#6a5a40', 1.15], sun: ['#ffe0b0', 2.4], el: 25, az: -60, amb: 0.25, exp: 1.05 },
  GOLDEN: { top: '#e89a5a', bottom: '#ffd59a', fog: ['#ffc98a', 40, 180], hemi: ['#ffd6a8', '#5a4030', 1.0], sun: ['#ffb060', 2.8], el: 14, az: 70, amb: 0.2, exp: 1.08 },
  SUNSET: { top: '#5a4a9a', bottom: '#ff9a6a', fog: ['#ff9a7a', 35, 160], hemi: ['#ffb0a0', '#3a2a40', 0.9], sun: ['#ff8a50', 2.4], el: 8, az: 80, amb: 0.22, exp: 1.08 },
  OVERCAST: { top: '#9aa6b4', bottom: '#d4dbe2', fog: ['#c8d0d8', 30, 150], hemi: ['#e0e6ee', '#5a5a5a', 1.6], sun: ['#ffffff', 0.9], el: 60, az: 20, amb: 0.35, exp: 1.0 },
  FOG: { top: '#bcc6ce', bottom: '#ccd4da', fog: ['#c4ccd4', 3.0, 9.0], hemi: ['#dfe6ee', '#6a6a6e', 1.35], sun: ['#ffffff', 0.7], el: 65, az: 20, amb: 0.3, exp: 1.0 },
  NIGHT: { top: '#0a1230', bottom: '#24305a', fog: ['#1a2448', 25, 130], hemi: ['#5a70b0', '#1a1420', 0.7], sun: ['#9ab4ff', 0.9], el: 45, az: -30, amb: 0.15, exp: 1.15, night: true, fill: ['#ffc070', 6] },
  SPOOKY: { top: '#1a1030', bottom: '#4a3a5a', fog: ['#3a2a4a', 12, 70], hemi: ['#8a70b0', '#1a1020', 0.7], sun: ['#b0a0ff', 0.6], el: 35, az: -50, amb: 0.12, exp: 1.1, night: true },
  INDOOR_WARM: { top: '#3a2a1e', bottom: '#3a2a1e', fog: ['#3a2a1e', 30, 90], hemi: ['#fff0d8', '#5a4030', 1.3], sun: ['#ffe0b0', 1.6], el: 60, az: 25, amb: 0.35, exp: 1.05, fill: ['#ffd090', 10] },
  INDOOR_COOL: { top: '#2a3040', bottom: '#2a3040', fog: ['#2a3040', 30, 90], hemi: ['#e0ecff', '#4a4a5a', 1.4], sun: ['#e8f0ff', 1.5], el: 60, az: -25, amb: 0.35, exp: 1.0, fill: ['#d0e0ff', 6] },
  DARK: { top: '#08080c', bottom: '#14141c', fog: ['#0c0c12', 8, 45], hemi: ['#7a7ab0', '#181818', 0.7], sun: ['#a0a8ff', 0.5], el: 70, az: 10, amb: 0.16, exp: 1.2, fill: ['#ffd090', 9] },
  DREAM: { top: '#b49aff', bottom: '#ffd0f0', fog: ['#f0d0ff', 30, 160], hemi: ['#ffe0ff', '#7a6aa0', 1.4], sun: ['#fff0ff', 2.0], el: 50, az: 30, amb: 0.35, exp: 1.05 },
};
// shot.look_mix: [other look, t0, t1] (seconds): the light changes during the shot
function lookAt(name, mx, t) {
  const A = LOOKS[name] || LOOKS.DAY_SUN; if (!mx) return A; const B = LOOKS[mx[0]], k = smooth((t - mx[1]) / (mx[2] - mx[1]));
  if (k <= 0) return A; if (k >= 1) return B;
  const m = (a, b) => (typeof a === 'number' ? a + ((b ?? a) - a) * k : typeof a === 'string' ? '#' + new THREE.Color(a).lerp(new THREE.Color(b), k).getHexString() : Array.isArray(a) ? a.map((x, i) => m(x, (b || a)[i])) : a);
  const o = {}; for (const f in A) o[f] = m(A[f], B[f]); return o;
}
function applyLook(L, center, indoor) {
  skyMat.uniforms.top.value.set(L.top); skyMat.uniforms.bottom.value.set(L.bottom);
  scene.fog = new THREE.Fog(L.fog[0], L.fog[1], L.fog[2]);
  hemi.color.set(L.hemi[0]); hemi.groundColor.set(L.hemi[1]); hemi.intensity = L.hemi[2];
  sun.color.set(L.sun[0]); sun.intensity = L.sun[1]; amb.intensity = L.amb;
  renderer.toneMappingExposure = L.exp;
  const el = L.el * Math.PI / 180, az = L.az * Math.PI / 180, R = 60;
  sun.position.set(center.x + Math.sin(az) * Math.cos(el) * R, Math.sin(el) * R, center.z + Math.cos(az) * Math.cos(el) * R);
  sun.target.position.copy(center);
  if (L.fill) { fill.color.set(L.fill[0]); fill.intensity = L.fill[1]; fill.position.set(center.x + 1.0, indoor ? 2.4 : 4, center.z + (indoor ? 1.2 : 3)); } else fill.intensity = 0;
  return L;
}

// ---------- story state ----------
let STORY = null, WORDS = [], SHOTS = [], FPS = 30, DURATION = 0;
const cast = new Map();
const extras = []; // crowd characters pool
let current = { shot: -1, set: null };

function wordTime(w) { if (w == null) return 0; if (w <= 0) return 0; if (w >= WORDS.length) return DURATION; return WORDS[w].s; }
function evTime(ev, shot) { if (ev.t != null) return shot.t0 + ev.t; if (ev.w != null) return Math.max(shot.t0, wordTime(ev.w) - 0.05); if (ev.at_end) return shot.t1 - (ev.before ?? 0.5); return shot.t0; }

window.loadStory = (story, words) => {
  STYLE.plastic = story.style === 'plastic';
  Object.assign(LOOKS, story.looks || {});
  STORY = story; WORDS = (words && words.words) || words || []; FPS = story.fps || 30;
  const voiceEnd = WORDS.length ? WORDS[WORDS.length - 1].e : 5;
  DURATION = story.duration || (voiceEnd + (story.end_hold ?? 0.8));
  SHOTS = story.shots.map((s, i) => ({ ...s, i }));
  for (let i = 0; i < SHOTS.length; i++) {
    const s = SHOTS[i];
    s.t0 = i === 0 ? 0 : (s.t != null ? s.t : Math.max(0, wordTime(s.w ?? s.start) - 0.08));
  }
  for (let i = 0; i < SHOTS.length; i++) SHOTS[i].t1 = i + 1 < SHOTS.length ? SHOTS[i + 1].t0 : DURATION;
  for (const ch of cast.values()) scene.remove(ch);
  cast.clear();
  for (const [name, spec] of Object.entries(story.cast || {})) cast.set(name, makeCharacter(spec, name));
  return { frames: Math.round(DURATION * FPS), duration: DURATION, shots: SHOTS.map((s) => ({ i: s.i, t0: s.t0, t1: s.t1, f0: Math.round(s.t0 * FPS), f1: Math.round(s.t1 * FPS) - 1 })) };
};

// ---------- actors ----------
function actorState(a, shot, t) {
  const st = { pos: [...(a.at || [0, 0])], yaw: a.yaw ?? 0, faceTo: a.face_to, clip: a.do || 'idle', clipT0: shot.t0, face: a.face || 'neutral', faceT: shot.t0, holds: a.holds, talk: a.talk, look: a.look ?? 0, y: a.y ?? 0, hidden: !!a.hidden, speed: 1, prev: null };
  const setClip = (c, t0) => { if (c !== st.clip) st.prev = { clip: st.clip, t0: st.clipT0, at: t0 }; st.clip = c; st.clipT0 = t0; };
  const evs = (a.events || []).map((e) => ({ ...e, _t: evTime(e, shot) })).sort((x, y) => x._t - y._t);
  let move = null;
  if (a.to) evs.unshift({ to: a.to, speed: STORY.actor_speed ? a.speed : undefined, _t: shot.t0 + (a.move_delay ?? 0), run: a.do === 'run', then: a.then });
  const finishMove = (until) => {
    if (!move) return;
    const dx = move.to[0] - move.from[0], dz = move.to[1] - move.from[1], dist = Math.hypot(dx, dz) || 0.001;
    const dur = dist / move.v, k = Math.min(1, (until - move.t0) / dur);
    st.pos = [move.from[0] + dx * k, move.from[1] + dz * k];
    st.yaw = Math.atan2(dx, dz) * 180 / Math.PI;
    if (k >= 1) { setClip(move.then || 'idle', move.t0 + dur); move = null; if (st.endFaceTo !== undefined) st.faceTo = st.endFaceTo; return false; }
    { const w = move.run ? 'run' : 'walk'; if (st.clip !== w) setClip(w, move.t0); } return true;
  };
  for (const e of evs) {
    if (e._t > t) break;
    finishMove(e._t);
    if (e.do) { if (e.do === st.clip) st.clipT0 = e._t; else setClip(e.do, e._t); }
    if (e.face) { st.face = e.face; st.faceT = e._t; }
    if (e.holds !== undefined) st.holds = e.holds;
    if (e.talk !== undefined) st.talk = e.talk;
    if (e.yaw !== undefined) { st.yaw = e.yaw; st.faceTo = undefined; }
    if (e.face_to !== undefined) st.faceTo = e.face_to;
    if (e.hide !== undefined) st.hidden = e.hide;
    if (e.show) st.hidden = false;
    if (e.y !== undefined) st.y = e.y;
    if (e.at) st.pos = [...e.at];
    if (e.to) { move = { from: [...st.pos], to: e.to, t0: e._t, v: e.speed ?? (e.run || e.do === 'run' ? 4.2 : 1.7), run: e.run || e.do === 'run', then: e.then }; st.endFaceTo = e.face_to; st.faceTo = undefined; }
  }
  const moving = finishMove(t);
  if (moving) st.faceTo = undefined;
  return st;
}
function pathAt(K, t, lin) { // [[t, x, y, z], ...] eased between points
  if (t <= K[0][0]) return K[0].slice(1); for (let i = 0; i + 1 < K.length; i++) if (t < K[i + 1][0]) { const k0 = (t - K[i][0]) / (K[i + 1][0] - K[i][0]), k = lin ? k0 : smooth(k0); return K[i].slice(1).map((v, j) => v + (K[i + 1][j + 1] - v) * k); }
  return K[K.length - 1].slice(1);
}
function resolveYaw(st, selfPos) {
  if (st.faceTo == null) return st.yaw * Math.PI / 180;
  let target = null;
  if (st.faceTo === 'camera') target = [camera.position.x, camera.position.z];
  else if (Array.isArray(st.faceTo)) target = st.faceTo;
  else if (current.actorPos[st.faceTo]) target = current.actorPos[st.faceTo];
  if (!target) return st.yaw * Math.PI / 180;
  return Math.atan2(target[0] - selfPos[0], target[1] - selfPos[1]);
}

function getExtra(i, seed, kids) {
  while (extras.length <= i) {
    const r = rng(9000 + extras.length * 31 + seed);
    const pick = (a) => a[Math.floor(r() * a.length)];
    const spec = {
      skin: pick(['#f2c79b', '#e0a878', '#c68a5a', '#8d5a3a', '#f7d8b8', '#a86a42']),
      shirt: pick(STORY.crowd_shirts || ['#d23c3c', '#3d7be0', '#2f8f6f', '#e8a33d', '#7a4a9c', '#e8508a', '#4ab8c8', '#f4f0e6', '#5a5a6a']),
      pants: pick(['#33415c', '#5a3a22', '#2b2b2b', '#4a5a3a', '#6a6a7a']),
      shirt_detail: pick(['plain', 'plain', 'stripes', 'buttons', 'vest', 'belt', 'collar']),
      shirt2: pick(['#f4f0e6', '#2b2b2b', '#e8c547', '#b8323f']),
      hair: { style: pick(['short', 'long', 'bob', 'spiky', 'ponytail', 'curly', 'bald', 'side', 'bun']), color: pick(['#2a1a10', '#5a3820', '#c8a050', '#8a3a1a', '#1a1a1a', '#d8d0c0']) },
      hat: r() < 0.2 ? { type: pick(['cap', 'beanie', 'straw', 'tophat']), color: pick(['#d23c3c', '#3d7be0', '#2f8f6f', '#222']) } : undefined,
      kid: kids === true ? true : kids === 'mixed' ? r() < 0.5 : false,
    };
    extras.push(makeCharacter(spec, 'extra' + extras.length));
  }
  return extras[i];
}

// ---------- camera ----------
const D2R = Math.PI / 180;
const smooth = (x) => { x = Math.min(1, Math.max(0, x)); return x * x * x * (x * (x * 6 - 15) + 10); };
const lerp = (a, b, k) => a + (b - a) * k;
const SIZES = { extreme: { h: 0.75, aim: 1.76 }, close: { h: 1.3, aim: 1.62 }, medium: { h: 2.2, aim: 1.3 }, full: { h: 3.3, aim: 1.05 }, wide: { h: 5.2, aim: 1.1 }, establishing: { h: 14, aim: 2.5 } };

function subjectsOf(on) {
  if (on == null) return { pts: [[0, 0]], yaw: 0, scale: 1 };
  const list = Array.isArray(on) && typeof on[0] === 'number' ? [on] : (Array.isArray(on) ? on : [on]);
  const pts = [], yaws = []; let scale = 1;
  for (const n of list) {
    if (Array.isArray(n)) { pts.push(n); continue; }
    if (current.actorPos[n]) { pts.push(current.actorPos[n]); yaws.push(current.actorYaw[n]); scale = Math.min(scale, cast.get(n)?.userData.scale ?? 1); }
  }
  if (!pts.length) pts.push([0, 0]);
  let yaw = 0; if (yaws.length === 1) yaw = yaws[0];
  return { pts, yaw, scale, single: list.length === 1 && yaws.length === 1 };
}

function cameraAt(spec, shot, t) {
  const u = (t - shot.t0) / Math.max(0.001, shot.t1 - shot.t0), k = smooth(u);
  const fovV = spec.fov ?? 40;
  if (spec.path) { // [[t (absolute s), [x,y,z], [target], fov], ...]: one smooth flight through every point
    const K = spec.path, n = K.length, val = (i) => [...K[i][1], ...K[i][2], K[i][3] ?? fovV];
    let i = 0; while (i < n - 2 && t >= K[i + 1][0]) i++;
    const h = K[i + 1][0] - K[i][0], x = Math.min(1, Math.max(0, (t - K[i][0]) / h)), a = val(i), b = val(i + 1);
    const slope = (j, c) => { if (j === 0 || j === n - 1) return spec.moving ? (j ? (val(j)[c] - val(j - 1)[c]) / (K[j][0] - K[j - 1][0]) : (val(1)[c] - val(0)[c]) / (K[1][0] - K[0][0])) * spec.moving : 0; const p = (val(j)[c] - val(j - 1)[c]) / (K[j][0] - K[j - 1][0]), q = (val(j + 1)[c] - val(j)[c]) / (K[j + 1][0] - K[j][0]); return p * q <= 0 ? 0 : 2 * p * q / (p + q); };
    const x2 = x * x, x3 = x2 * x, o = a.map((v, c) => (2 * x3 - 3 * x2 + 1) * v + (x3 - 2 * x2 + x) * h * slope(i, c) + (3 * x2 - 2 * x3) * b[c] + (x3 - x2) * h * slope(i + 1, c));
    camera.fov = o[6]; camera.position.set(o[0], o[1], o[2]); camera.updateProjectionMatrix(); camera.lookAt(o[3], o[4], o[5]); if (spec.roll) camera.rotateZ(spec.roll * D2R); return;
  }
  if (spec.from) {
    const f0 = spec.from, f1 = spec.end?.from || spec.from, l0 = spec.to || [0, 1.2, 0], l1 = spec.end?.to || l0;
    camera.fov = lerp(fovV, spec.end?.fov ?? fovV, k);
    camera.position.set(lerp(f0[0], f1[0], k), lerp(f0[1], f1[1], k), lerp(f0[2], f1[2], k));
    camera.updateProjectionMatrix();
    camera.lookAt(lerp(l0[0], l1[0], k), lerp(l0[1], l1[1], k), lerp(l0[2], l1[2], k));
    return;
  }
  const size = SIZES[spec.size || 'medium'] || SIZES.medium;
  const sub = subjectsOf(spec.on);
  let cx = 0, cz = 0, minx = 1e9, maxx = -1e9; for (const p of sub.pts) { cx += p[0]; cz += p[1]; minx = Math.min(minx, p[0]); maxx = Math.max(maxx, p[0]); }
  cx /= sub.pts.length; cz /= sub.pts.length;
  const spread = Math.max(...sub.pts.map((p) => Math.hypot(p[0] - cx, p[1] - cz)), 0);
  const vt = Math.tan(fovV * D2R / 2), ht = vt * (W / H);
  let d = (size.h * sub.scale / 2) / vt;
  if (spec.size === 'establishing') d = Math.max(d, 18);
  d *= spec.dist ?? 1;
  let az = (spec.yaw != null ? spec.yaw * D2R : (sub.single ? sub.yaw : 0));
  let el = 4 * D2R;
  const ang = spec.angle || 'front';
  const angAz = { front: 14, front_left: 35, front_right: -35, left: 55, right: -55, side_left: 85, side_right: -85, back: 180, back_left: 150, back_right: -150, straight: 0 };
  if (angAz[ang] != null) az += angAz[ang] * D2R;
  if (ang === 'high') { el = 32 * D2R; az += 14 * D2R; }
  if (ang === 'low') { el = -8 * D2R; az += 14 * D2R; }
  if (ang === 'top') el = 75 * D2R;
  if (spec.size === 'establishing') el = Math.max(el, 20 * D2R);
  if (spec.el != null) el = spec.el * D2R;
  if (sub.pts.length > 1 || spec.size === 'wide') {
    const rx = Math.cos(az), rz = -Math.sin(az); // camera right vector
    const lat = Math.max(...sub.pts.map((p) => Math.abs((p[0] - cx) * rx + (p[1] - cz) * rz)), 0);
    d = Math.max(d, (lat + 0.45) / ht);
  }
  let aimY = size.aim * sub.scale + (spec.aim_y ?? 0);
  if (spec.size === 'close' || spec.size === 'medium') aimY -= size.h * 0.08;
  let tx = cx, tz = cz;
  const amt = spec.amount ?? 1;
  const mv = spec.move || 'creep';
  switch (mv) {
    case 'push_in': d *= lerp(1.22, 0.88, k * amt + (1 - amt) * 0.5); break;
    case 'pull_out': d *= lerp(0.85, 1.25, k * amt + (1 - amt) * 0.5); break;
    case 'orbit_left': az += lerp(-14, 14, k) * amt * D2R; break;
    case 'orbit_right': az += lerp(14, -14, k) * amt * D2R; break;
    case 'rise': el += lerp(-4, 16, k) * amt * D2R; aimY += lerp(-0.2, 0.3, k) * amt; break;
    case 'drop': el += lerp(16, -2, k) * amt * D2R; break;
    case 'crane_up': el += lerp(0, 40, k) * amt * D2R; d *= lerp(1, 1.6, k * amt); break;
    case 'pan_left': case 'pan_right': { const s = mv === 'pan_left' ? 1 : -1; const lat = lerp(-1, 1, k) * s * amt * (d * 0.12); tx += Math.cos(az) * lat; tz -= Math.sin(az) * lat; break; }
    case 'whip': az += (1 - smooth(Math.min(1, (t - shot.t0) / 0.35))) * 50 * amt * D2R; break;
    case 'zoom_in': camera.fov = fovV * lerp(1.15, 0.85, k); break;
    case 'static': break;
    default: d *= lerp(1.06, 0.97, k); az += lerp(-2, 2, k) * D2R; // creep: never fully static
  }
  let px = tx + Math.sin(az) * Math.cos(el) * d, py = aimY + Math.sin(el) * d, pz = tz + Math.cos(az) * Math.cos(el) * d;
  if (spec.ots && current.actorPos[spec.ots]) { // over-the-shoulder from actor
    const p = current.actorPos[spec.ots], yv = current.actorYaw[spec.ots];
    const bx = -Math.sin(yv), bz = -Math.cos(yv), sx = Math.cos(yv), sz = -Math.sin(yv);
    px = p[0] + bx * 2.1 + sx * 0.95; pz = p[1] + bz * 2.1 + sz * 0.95; py = 1.95 * (cast.get(spec.ots)?.userData.scale ?? 1);
  }
  const b = current.set?.bounds;
  if (b) { px = Math.min(b.x[1], Math.max(b.x[0], px)); pz = Math.min(b.z[1], Math.max(b.z[0], pz)); py = Math.min(b.y[1], Math.max(b.y[0], py)); }
  py = Math.max(0.3, py);
  if (mv !== 'zoom_in') camera.fov = fovV;
  camera.updateProjectionMatrix();
  camera.position.set(px, py, pz);
  camera.lookAt(tx, aimY, tz);
  if (spec.roll) camera.rotateZ(spec.roll * D2R * (spec.roll_move ? k : 1));
}

// ---------- particles ----------
const partGeo = new THREE.BoxGeometry(1, 1, 1);
const partMeshes = {};
function particles(kind, n, color, emissive) {
  if (!partMeshes[kind]) { const m = new THREE.InstancedMesh(partGeo, new THREE.MeshBasicMaterial({ color, fog: false, transparent: true, opacity: 0.9 }), n); m.frustumCulled = false; scene.add(m); partMeshes[kind] = m; }
  return partMeshes[kind];
}
const tmpM = new THREE.Matrix4(), tmpQ = new THREE.Quaternion(), tmpE = new THREE.Euler(), tmpV = new THREE.Vector3(), tmpS = new THREE.Vector3();
const headCloud = new THREE.Group();
{ const m = new THREE.MeshLambertMaterial({ color: '#8f99a8' }), m2 = new THREE.MeshLambertMaterial({ color: '#a9b2bf' });
  for (const [x, y, z, w, h, dd, mm] of [[0, 0, 0, 1.1, 0.4, 0.8, m], [-0.45, 0.08, 0.05, 0.6, 0.38, 0.6, m2], [0.42, 0.12, -0.05, 0.62, 0.42, 0.62, m2], [0.05, 0.26, 0, 0.6, 0.3, 0.55, m]]) { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, dd), mm); b.position.set(x, y, z); headCloud.add(b); } }
headCloud.visible = false; scene.add(headCloud);
function cloudY(who) { return 2.65 * (cast.get(who)?.userData.scale ?? 1) + 0.3; }
function runParticles(fxList, t, shot) {
  for (const k in partMeshes) partMeshes[k].visible = false;
  headCloud.visible = false;
  for (const fx of fxList) {
    const kinds = { snow: ['#ffffff', 400], blizzard: ['#ffffff', 520], rain: ['#9ab8ff', 500], sparkles: ['#ffe066', 45], confetti: ['#ffffff', 220], leaves: ['#e8a33d', 120], fireflies: ['#ffe680', 90], dust: ['#d8c8a8', 120], bubbles: ['#bfe8ff', 80], hearts: ['#ff5a7a', 40] };
    const kd = kinds[fx.type]; if (!kd) continue;
    const m = particles(fx.type, kd[1], kd[0]); m.visible = true;
    const r = rng(hashStr(fx.type) + 7);
    const c = fx.on && current.actorPos[fx.on] ? current.actorPos[fx.on] : [camera.position.x, camera.position.z];
    const cy = fx.on ? 1.2 : camera.position.y;
    const top = fx.on ? cloudY(fx.on) : 0;
    if (fx.on && (fx.type === 'snow' || fx.type === 'blizzard') && fx.cloud !== false) { headCloud.visible = true; headCloud.position.set(c[0] + Math.sin(t * 1.3) * 0.05, top + Math.sin(t * 2) * 0.04, c[1]); headCloud.scale.setScalar(fx.type === 'blizzard' ? 1.35 : 1); }
    const colorSet = ['#ff5a5a', '#5ab4ff', '#ffd84a', '#7ae04a', '#ff6ad0'];
    for (let i = 0; i < kd[1]; i++) {
      const rx = r(), ry = r(), rz = r(), sp = 0.5 + r();
      let x, y, z, s = 0.05;
      const span = fx.on ? 1.6 : 14;
      switch (fx.type) {
        case 'snow': if (fx.on) { const a = rz * 6.283, rr = 0.34 + rx * 0.4; x = Math.cos(a) * rr; z = Math.sin(a) * rr; y = top - 0.15 - ((t * sp * 1.1 + ry * (top - 0.15)) % (top - 0.15)); s = i < 130 ? 0.06 : 0; } else { x = (rx - 0.5) * span * 2; z = (rz - 0.5) * span * 2; y = 12 - ((t * sp * 1.2 + ry * 12) % 12); s = 0.08; } break;
        case 'blizzard': if (fx.on) { const a = rz * 6.283 + t * 1.6 * sp, rr = 0.36 + rx * 0.6; x = Math.cos(a) * rr; z = Math.sin(a) * rr; y = top - 0.15 - ((t * sp * 2.5 + ry * (top - 0.15)) % (top - 0.15)); s = i < 260 ? 0.06 : 0; } else { x = (rx - 0.5) * 8 + Math.sin(t * 3 + i) * 0.4; z = (rz - 0.5) * 8; y = 6 - ((t * sp * 2.5 + ry * 6) % 6); s = 0.07; } break;
        case 'rain': x = (rx - 0.5) * span * 2; z = (rz - 0.5) * span * 2; y = 12 - ((t * sp * 14 + ry * 12) % 12); s = 0.03; tmpS.set(0.03, 0.4, 0.03); break;
        case 'sparkles': case 'fireflies': case 'hearts': case 'bubbles': { const a = rx * 6.28 + t * (fx.type === 'fireflies' ? 0.3 : 1.2) * sp; const rr = (fx.on ? 0.6 : 6) * (0.4 + rz); x = Math.cos(a) * rr; z = Math.sin(a) * rr; y = (fx.on ? 0.2 : -cy + 0.3) + ((t * sp * (fx.type === 'fireflies' ? 0.3 : 0.8) + ry * 2.5) % 2.5) + Math.sin(t * 3 + i) * 0.1; s = fx.type === 'hearts' ? 0.12 : (Math.sin(t * 8 + i) * 0.5 + 0.5) * 0.045 + 0.015; break; }
        case 'confetti': x = (rx - 0.5) * (fx.on ? 4 : 12); z = (rz - 0.5) * (fx.on ? 4 : 12); y = 6 - ((t * sp * 2 + ry * 7) % 7); s = 0.09; m.setColorAt(i, new THREE.Color(colorSet[i % 5])); break;
        case 'leaves': x = (rx - 0.5) * 16 + Math.sin(t + i) * 1; z = (rz - 0.5) * 16; y = 8 - ((t * sp * 0.8 + ry * 8) % 8); s = 0.12; break;
        case 'dust': x = (rx - 0.5) * 6; z = (rz - 0.5) * 6; y = 0.2 + ((t * 0.1 * sp + ry * 3) % 3); s = 0.03; break;
      }
      tmpE.set(t * sp + i, t * 0.7 * sp, 0); tmpQ.setFromEuler(tmpE);
      if (fx.type !== 'rain') tmpS.set(s, s, fx.type === 'confetti' || fx.type === 'leaves' ? s * 0.2 : s);
      tmpV.set(c[0] + x, (fx.on ? 0 : cy) + y, c[1] + z);
      tmpM.compose(tmpV, tmpQ, tmpS); m.setMatrixAt(i, tmpM);
    }
    m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true;
  }
}

// ---------- captions ----------
function captionAt(t) {
  const cap = STORY.captions ?? {}; if (cap.style === 'off' || !WORDS.length) return null;
  let i = -1; for (let k = 0; k < WORDS.length; k++) { if (WORDS[k].s <= t + 0.02) i = k; else break; }
  if (i < 0) return null;
  const w = WORDS[i]; const next = WORDS[i + 1];
  const endHold = next ? Math.min(next.s, w.e + 0.6) : w.e + 0.6;
  if (t > endHold) return null;
  if (cap.style === 'chunk') { // 2-3 words
    const n = cap.chunk ?? 3; let a = 0, b = 0; // groups never run across the end of a sentence, nor a comma once they have 2 words
    for (let k = 0; k <= i; k++) { if (k === b) { a = k; b = k + 1; while (b < WORDS.length && b - a < n && !/[.!?…][»"”']?$/.test(WORDS[b - 1].w) && !(b - a > 1 && /[,:;]$/.test(WORDS[b - 1].w))) b++; } }
    return { text: WORDS.slice(a, b).map((x) => x.w).join(' '), hi: WORDS[i].w, since: t - WORDS[a].s, idx: i };
  }
  return { text: w.w, since: t - w.s, idx: i };
}
function drawCaption(c) {
  const cap = STORY.captions ?? {};
  let text = c.text.replace(/^[«"“'(\[]+|[»"”')\].,!?;:…]+$/g, '');
  if (cap.upper) text = text.toUpperCase();
  const pop = c.since < 0.12 ? 0.82 + (c.since / 0.12) * 0.3 : (c.since < 0.2 ? 1.12 - (c.since - 0.12) / 0.08 * 0.12 : 1);
  let size = cap.size ?? 118;
  ctx.save(); ctx.font = `${size}px Cap, sans-serif`;
  while (ctx.measureText(text).width > W * 0.86 && size > 40) { size -= 6; ctx.font = `${size}px Cap, sans-serif`; }
  ctx.translate(W / 2, H * (cap.y ?? 0.7)); ctx.scale(pop, pop);
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  const hiWords = (cap.highlight || []).map((x) => x.toLowerCase());
  const plain = text.toLowerCase().replace(/[^\p{L}\p{N}' -]/gu, '');
  const hi = hiWords.includes(plain) || hiWords.some((h) => plain.startsWith(h) && h.length > 2);
  ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 18; ctx.shadowOffsetY = 8;
  ctx.lineWidth = size * 0.2; ctx.strokeStyle = '#141018'; ctx.strokeText(text, 0, 0);
  ctx.shadowColor = 'transparent';
  ctx.fillStyle = hi ? (cap.highlight_color ?? '#ffd84a') : (cap.color ?? '#ffffff'); ctx.fillText(text, 0, 0);
  ctx.restore();
}

// ---------- frame ----------
let lastShotKey = null;
function setupFrame(f) { // pose the whole world for frame f (shared by the three.js preview and the Blender export)
  const t = f / FPS;
  let si = SHOTS.findIndex((s) => t >= s.t0 && t < s.t1); if (si < 0) si = SHOTS.length - 1;
  const shot = SHOTS[si];
  const setSpec = typeof shot.set === 'string' ? { type: shot.set } : (shot.set || { type: 'studio' });
  const look = shot.look || setSpec.look || 'DAY_SUN';
  const L = lookAt(look, shot.look_mix, t);
  const fullSet = { ...setSpec, night: setSpec.night ?? !!(LOOKS[look] || {}).night };
  delete fullSet.look;
  const set = buildSet(fullSet);
  if (current.set !== set) { if (current.set) scene.remove(current.set.group); scene.add(set.group); current.set = set; }
  // actors
  current.actorPos = {}; current.actorYaw = {};
  const used = new Set();
  const states = [];
  for (const a of shot.actors || []) {
    const ch = cast.get(a.who); if (!ch) { console.warn('unknown actor', a.who); continue; }
    const st = actorState(a, shot, t);
    if (a.path) { const q = pathAt(a.path, t, a.path_linear); st.pos = [q[0], q[2]]; st.y = q[1]; }
    if (a.float) st.y += floatY(t, a.float[0], a.float[1]) * (a.float[2] ?? 1.2);
    states.push([a, ch, st]); current.actorPos[a.who] = st.pos; used.add(ch);
  }
  // pre-pass yaw so face_to between actors works
  for (const [a, ch, st] of states) current.actorYaw[a.who] = resolveYaw({ ...st, faceTo: st.faceTo === 'camera' ? undefined : st.faceTo }, st.pos);
  // camera first pass (needed for face_to camera), then pose
  cameraAt(shot.cam || {}, shot, t);
  for (const [a, ch, st] of states) {
    if (ch.parent !== scene) scene.add(ch);
    ch.visible = !st.hidden;
    ch.position.set(st.pos[0], st.y, st.pos[1]);
    const yaw = resolveYaw(st, st.pos); ch.rotation.y = yaw; ch.rotation.z = a.flip ? Math.PI : (a.roll || 0) * D2R; ch.rotation.x = (a.pitch || 0) * D2R;
    if (a.float) { const k = floatY(t, a.float[0], a.float[1]); ch.rotation.z += Math.sin(t * 1.1 + st.pos[0]) * 0.28 * k; ch.rotation.x = Math.sin(t * 0.9 + st.pos[1]) * 0.3 * k; } else ch.rotation.order = 'YXZ'; current.actorYaw[a.who] = yaw;
    const p = pose(ch, st.clip, t - st.clipT0, t, { speed: st.speed, headYaw: a.head_yaw ? a.head_yaw * D2R : 0,
      prev: st.prev && { clip: st.prev.clip, t: t - st.prev.t0 }, blend: st.prev ? (t - st.prev.at) / 0.28 : 1 });
    let expr = st.face; if (p.face && st.clipT0 >= st.faceT && !(st.clip === 'sleep' && a.face)) expr = p.face; // lying down with an explicit face: awake in bed
    const seed = ch.userData.seed % 97;
    const blink = ((t + seed * 0.13) % 3.6) < 0.11;
    const talk = (st.talk || p.talk) && Math.sin(t * 15 + seed) > -0.1;
    setFace(ch, expr, blink, talk, st.look);
    setHeld(ch, st.holds);
  }
  // crowds
  let ei = 0;
  const crowdList = [...set.crowds, ...(shot.crowd ? [shot.crowd] : [])];
  for (const c of crowdList) {
    const r = rng(c.seed ?? 3);
    const n = c.n ?? 10, cw = c.w ?? 8, cd = c.d ?? 3, base = c.pos ? [c.pos.x, c.pos.z] : (c.at || [0, -4]);
    for (let i = 0; i < n; i++) {
      const ch = getExtra(ei++, c.seed ?? 0, c.kids);
      if (ch.parent !== scene) scene.add(ch);
      ch.visible = true; used.add(ch);
      const x = base[0] + (r() - 0.5) * cw, z = base[1] + (r() - 0.5) * cd;
      const fl = c.float ? floatY(t, c.float[0], c.float[1]) : 0; ch.position.set(x, (c.y || 0) + fl * (0.8 + r() * 1.1), z);
      const look = c.face_to && current.actorPos[c.face_to] ? current.actorPos[c.face_to] : (c.face_to === 'camera' ? [camera.position.x, camera.position.z] : null);
      ch.rotation.y = look ? Math.atan2(look[0] - x, look[1] - z) : (c.yaw ?? 0) * D2R + (r() - 0.5) * 0.6; ch.rotation.z = Math.sin(t * 1.2 + i) * 0.35 * fl; ch.rotation.x = Math.cos(t + i * 2) * 0.35 * fl;
      const clip = fl > 0.02 ? 'float' : Array.isArray(c.do) ? c.do[i % c.do.length] : (c.do ?? 'idle');
      pose(ch, clip, t - shot.t0 + r() * 2, t + r() * 10);
      const ex = Array.isArray(c.face) ? c.face[i % c.face.length] : (c.face ?? 'smile');
      setFace(ch, ex, ((t + i * 0.7) % 4.1) < 0.1, false);
    }
  }
  for (const ch of [...cast.values(), ...extras]) if (!used.has(ch) && ch.parent === scene) scene.remove(ch);
  // light follows action
  const cen = new THREE.Vector3(); const pts = Object.values(current.actorPos); if (pts.length) { for (const p of pts) { cen.x += p[0]; cen.z += p[1]; } cen.x /= pts.length; cen.z /= pts.length; }
  applyLook(L, cen, set.indoor);
  sky.position.copy(camera.position);
  for (const u of set.updaters) u(t);
  // shot props (per-shot extra pieces) are part of set via pieces; fx
  const fx = shot.fx || [];
  const active = fx.filter((e) => { const t0 = evTime(e, shot); const t1 = e.dur != null ? t0 + e.dur : shot.t1; return t >= t0 && t <= t1; });
  // camera shake
  for (const e of active.filter((e) => e.type === 'shake')) { const t0 = evTime(e, shot); const kk = Math.max(0, 1 - (t - t0) / (e.dur ?? 0.4)); const a = (e.amount ?? 0.06) * kk; camera.position.x += Math.sin(t * 90) * a; camera.position.y += Math.cos(t * 77) * a; }
  runParticles(active, t, shot);
  scene.updateMatrixWorld(); camera.updateMatrixWorld();
  return { t, si, shot, active, look, L, set };
}
window.renderFrame = (f, opts = {}) => {
  const { t, shot, active } = setupFrame(f);
  ctx.imageSmoothingEnabled = true; ctx.imageSmoothingQuality = 'high';
  if (opts.bg) ctx.drawImage(opts.bg, 0, 0, W, H); // picture already rendered by Blender
  else { renderer.render(scene, camera); ctx.drawImage(renderer.domElement, 0, 0, W, H); }
  // vignette
  const vg = ctx.createRadialGradient(W / 2, H / 2, H * 0.3, W / 2, H / 2, H * 0.75); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, `rgba(0,0,0,${STORY.vignette ?? 0.28})`); ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H);
  for (const e of active) {
    const t0 = evTime(e, shot);
    if (e.type === 'flash') { const a = Math.max(0, 1 - (t - t0) / (e.dur ?? 0.35)); ctx.fillStyle = `rgba(255,255,255,${a * (e.amount ?? 0.9)})`; ctx.fillRect(0, 0, W, H); }
    if (e.type === 'fade_in') { const a = Math.max(0, 1 - (t - t0) / (e.dur ?? 0.6)); ctx.fillStyle = `rgba(0,0,0,${a})`; ctx.fillRect(0, 0, W, H); }
    if (e.type === 'fade_out') { const d = e.dur ?? 0.6; const a = Math.min(1, Math.max(0, (t - (shot.t1 - d)) / d)); ctx.fillStyle = `rgba(0,0,0,${a})`; ctx.fillRect(0, 0, W, H); }
    if (e.type === 'tint') { ctx.fillStyle = e.color ?? 'rgba(255,0,0,0.15)'; ctx.fillRect(0, 0, W, H); }
    if (e.type === 'title') { ctx.save(); ctx.font = `${e.size ?? 96}px Cap, sans-serif`; ctx.textAlign = 'center'; ctx.lineJoin = 'round'; ctx.lineWidth = 18; ctx.strokeStyle = '#141018'; const y = H * (e.y ?? 0.2); ctx.strokeText(e.text, W / 2, y); ctx.fillStyle = e.color ?? '#ffd84a'; ctx.fillText(e.text, W / 2, y); ctx.restore(); }
  }
  if (!opts.noCaptions) { const c = captionAt(t); if (c) drawCaption(c); }
  if (opts.label) { ctx.save(); ctx.font = '64px Cap, sans-serif'; ctx.fillStyle = 'rgba(0,0,0,0.6)'; ctx.fillRect(0, 0, W, 110); ctx.fillStyle = '#fff'; ctx.textAlign = 'left'; ctx.fillText(opts.label, 30, 80); ctx.restore(); }
  return out.toDataURL('image/jpeg', opts.quality ?? 0.9);
};

// Same frame, picture from Blender (base64 JPEG) + captions, titles, flashes.
window.composeFrame = async (f, b64, opts = {}) => {
  const bg = await createImageBitmap(await (await fetch('data:image/jpeg;base64,' + b64)).blob());
  return window.renderFrame(f, { ...opts, bg });
};

// ---------- Blender export ----------
// exportFrame(f) -> what changed since the last call. Geometry, materials and textures are sent once, by key.
const X = { ids: new Map(), last: new Map(), geos: new Map(), mats: new Map(), texs: new Map(), n: 0 };
const r4 = (x) => Math.round(x * 1e4) / 1e4;
window.exportReset = () => { X.last.clear(); };
window.setFps = (n) => { STORY.fps = n; FPS = n; for (const s of SHOTS) { s.f0 = Math.round(s.t0 * n); s.f1 = Math.round(s.t1 * n) - 1; } return { frames: Math.round(DURATION * n), shots: SHOTS.map((s) => ({ i: s.i, f0: s.f0, f1: s.f1 })) }; };
window.exportFrame = (f) => {
  const { si, active, L, set } = setupFrame(f);
  const out = { f, shot: si, cam: camera.matrixWorld.elements.map(r4), fov: r4(camera.fov), look: L, indoor: !!set.indoor, sun: sun.position.clone().sub(sun.target.position).normalize().toArray().map(r4), fill: fill.intensity ? { c: '#' + fill.color.getHexString(), i: fill.intensity, p: fill.position.toArray() } : null, set: {}, gone: [], inst: {}, geos: {}, mats: {}, texs: {} };
  const texKey = (tx) => { if (!tx) return null; const k = tx.uuid; if (!X.texs.has(k)) { X.texs.set(k, 1); out.texs[k] = tx.image.toDataURL('image/png'); } return k; };
  const matKey = (m) => {
    const d = { c: '#' + m.color.getHexString(), e: m.emissive ? '#' + m.emissive.getHexString() : null, ei: m.emissive ? r4(m.emissiveIntensity) : 0, o: m.transparent ? r4(m.opacity) : 1, tr: !!m.transparent, basic: !!m.isMeshBasicMaterial, fog: m.fog !== false, map: texKey(m.map), rep: m.map ? [m.map.repeat.x, m.map.repeat.y] : null };
    const k = JSON.stringify(d); if (!X.mats.has(k)) { X.mats.set(k, 'm' + X.mats.size); out.mats[X.mats.get(k)] = d; } return X.mats.get(k);
  };
  const geoKey = (g, r) => {
    const k = g.uuid + (r || ''); if (X.geos.has(k)) return X.geos.get(k);
    const id = 'g' + X.geos.size; X.geos.set(k, id);
    if (g.type === 'BoxGeometry') { const p = g.parameters; out.geos[id] = { box: [p.width, p.height, p.depth], r: r || 0 }; }
    else out.geos[id] = { p: Array.from(g.attributes.position.array, r4), uv: g.attributes.uv ? Array.from(g.attributes.uv.array, r4) : null, i: g.index ? Array.from(g.index.array) : null, t: g.type, s: g.userData.smooth ? 1 : 0 };
    return id;
  };
  const seen = new Set();
  scene.traverseVisible((o) => {
    if (!o.isMesh || o === sky) return;
    if (o.isInstancedMesh) { const m = o.material; out.inst[o.uuid] = { c: '#' + m.color.getHexString(), m: Array.from(o.instanceMatrix.array, r4), col: o.instanceColor ? Array.from(o.instanceColor.array, r4) : null }; return; }
    if (!X.ids.has(o.uuid)) X.ids.set(o.uuid, X.n++);
    const id = X.ids.get(o.uuid); seen.add(id);
    const mk = Array.isArray(o.material) ? o.material.map(matKey) : [matKey(o.material)];
    const e = o.matrixWorld.elements, key = e.map(r4).join() + '|' + mk.join();
    if (X.last.get(id) === key) return;
    X.last.set(id, key);
    out.set[id] = [geoKey(o.geometry, o.userData.r), mk, e.map(r4), o.castShadow ? 1 : 0];
  });
  for (const id of [...X.last.keys()]) if (!seen.has(id)) { X.last.delete(id); out.gone.push(id); }
  return out;
};

// Face sheet: every expression for one cast member (fast, 2D only).
window.faceSheet = (name) => {
  const ch = cast.get(name); const s = ch.userData.spec;
  const names = Object.keys(EXPRESSIONS); const cols = 5, cell = 200, rows = Math.ceil(names.length / cols);
  const c = document.createElement('canvas'); c.width = cols * cell; c.height = rows * (cell + 40) + 80; const g = c.getContext('2d');
  g.fillStyle = '#1e2430'; g.fillRect(0, 0, c.width, c.height); g.fillStyle = '#fff'; g.font = '56px Cap, sans-serif'; g.fillText(name, 20, 60);
  names.forEach((n, i) => { const tex = faceTex({ skin: s.skin, expr: n, glasses: !!s.glasses, mustache: s.mustache ? (s.mustache === true ? (s.hair?.color || '#3a2a1a') : s.mustache) : 0, freckles: !!s.freckles, look: 0, blink: false, talk: false }); const x = (i % cols) * cell, y = 80 + Math.floor(i / cols) * (cell + 40); g.drawImage(tex.image, x + 10, y, cell - 20, cell - 20); g.font = '30px Cap, sans-serif'; g.fillText(n, x + 14, y + cell + 14); });
  return c.toDataURL('image/jpeg', 0.9);
};
window.engineInfo = () => ({ clips: Object.keys(CLIPS), expressions: Object.keys(EXPRESSIONS), looks: Object.keys(LOOKS) });
await document.fonts.load('100px Cap', 'Aéœ');
window.ready = true;
