// Canvas-painted textures: ground/wall materials, faces, shirts, signs.
import * as THREE from './lib/three.module.min.js';

export function rng(seed) {
  let a = (seed >>> 0) || 1;
  return () => {
    a |= 0; a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
export function hashStr(s) { let h = 2166136261; for (const c of String(s)) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; }

function shade(hex, k) { // k<1 darker, k>1 lighter
  const c = new THREE.Color(hex); c.multiplyScalar(k);
  c.r = Math.min(1, c.r); c.g = Math.min(1, c.g); c.b = Math.min(1, c.b);
  return '#' + c.getHexString();
}
export { shade };
export const STYLE = { plastic: false }; // set by loadStory from story.style

function canvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
function toTex(c, repeat) {
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
  return t;
}

// ---------- surface painters (flat, blocky, slight noise) ----------
const painters = {
  cobble(g, s, r, col) {
    g.fillStyle = shade(col, 0.7); g.fillRect(0, 0, s, s);
    const n = 6, cs = s / n;
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
      const off = (y % 2) * cs / 2;
      g.fillStyle = shade(col, 0.85 + r() * 0.3);
      g.fillRect(x * cs + off + 3, y * cs + 3, cs - 6, cs - 6);
      if (x === 0 && off) g.fillRect(off - cs + 3, y * cs + 3, cs - 6, cs - 6);
    }
  },
  brick(g, s, r, col) {
    g.fillStyle = shade(col, 0.55); g.fillRect(0, 0, s, s);
    const rows = 8, bh = s / rows, bw = s / 4;
    for (let y = 0; y < rows; y++) for (let x = -1; x < 5; x++) {
      const off = (y % 2) * bw / 2;
      g.fillStyle = shade(col, 0.8 + r() * 0.35);
      g.fillRect(x * bw + off + 2, y * bh + 2, bw - 4, bh - 4);
    }
  },
  stone(g, s, r, col) {
    g.fillStyle = shade(col, 0.6); g.fillRect(0, 0, s, s);
    const rows = 4, bh = s / rows;
    for (let y = 0; y < rows; y++) { let x = -r() * 40; while (x < s) { const w = 50 + r() * 60; g.fillStyle = shade(col, 0.85 + r() * 0.25); g.fillRect(x + 3, y * bh + 3, w - 6, bh - 6); x += w; } }
  },
  planks(g, s, r, col) {
    const n = 5, ph = s / n;
    for (let y = 0; y < n; y++) {
      g.fillStyle = shade(col, 0.85 + r() * 0.25); g.fillRect(0, y * ph, s, ph);
      g.fillStyle = shade(col, 0.6); g.fillRect(0, y * ph, s, 3);
      const cut = r() * s; g.fillRect(cut, y * ph, 3, ph);
      g.fillStyle = shade(col, 0.75);
      for (let k = 0; k < 4; k++) g.fillRect(r() * s, y * ph + 8 + r() * (ph - 16), 20 + r() * 40, 2);
    }
  },
  grass(g, s, r, col) {
    g.fillStyle = col; g.fillRect(0, 0, s, s);
    for (let i = 0; i < 260; i++) { g.fillStyle = shade(col, 0.82 + r() * 0.35); const w = 6 + r() * 14; g.fillRect(r() * s, r() * s, w, w); }
  },
  sand(g, s, r, col) {
    g.fillStyle = col; g.fillRect(0, 0, s, s);
    for (let i = 0; i < 400; i++) { g.fillStyle = shade(col, 0.9 + r() * 0.18); g.fillRect(r() * s, r() * s, 4 + r() * 6, 4 + r() * 6); }
  },
  plaster(g, s, r, col) {
    g.fillStyle = col; g.fillRect(0, 0, s, s);
    for (let i = 0; i < 90; i++) { g.fillStyle = shade(col, 0.93 + r() * 0.12); g.fillRect(r() * s, r() * s, 10 + r() * 30, 10 + r() * 30); }
  },
  tiles(g, s, r, col) {
    const n = 4, ts = s / n;
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { g.fillStyle = (x + y) % 2 ? col : shade(col, 0.82); g.fillRect(x * ts, y * ts, ts, ts); }
    g.fillStyle = shade(col, 0.6); for (let i = 0; i <= n; i++) { g.fillRect(i * ts - 1, 0, 2, s); g.fillRect(0, i * ts - 1, s, 2); }
  },
  roof(g, s, r, col) {
    const rows = 6, rh = s / rows;
    for (let y = 0; y < rows; y++) { const off = (y % 2) * 16; for (let x = -1; x < 9; x++) { g.fillStyle = shade(col, 0.82 + r() * 0.3); g.fillRect(x * 32 + off + 1, y * rh + 1, 30, rh - 2); } g.fillStyle = shade(col, 0.55); g.fillRect(0, y * rh + rh - 4, s, 4); }
  },
  snow(g, s, r, col) { g.fillStyle = col; g.fillRect(0, 0, s, s); for (let i = 0; i < 200; i++) { g.fillStyle = shade(col, 0.94 + r() * 0.08); g.fillRect(r() * s, r() * s, 8 + r() * 16, 8 + r() * 16); } },
  dirt(g, s, r, col) { g.fillStyle = col; g.fillRect(0, 0, s, s); for (let i = 0; i < 300; i++) { g.fillStyle = shade(col, 0.8 + r() * 0.35); g.fillRect(r() * s, r() * s, 5 + r() * 10, 5 + r() * 10); } },
  carpet(g, s, r, col) { g.fillStyle = col; g.fillRect(0, 0, s, s); g.fillStyle = shade(col, 0.7); for (let y = 0; y < s; y += 32) { g.fillRect(0, y, s, 4); } g.fillStyle = '#d8a93a'; g.fillRect(0, 0, 14, s); g.fillRect(s - 14, 0, 14, s); },
  metal(g, s, r, col) { g.fillStyle = col; g.fillRect(0, 0, s, s); g.fillStyle = shade(col, 0.75); for (let i = 0; i < 4; i++) g.fillRect(0, i * s / 4, s, 3); g.fillStyle = shade(col, 1.25); for (let i = 0; i < 8; i++) g.fillRect(r() * s, r() * s, 6, 6); },
};

const texCache = new Map();
export function surfaceTex(kind, color, repeat = [1, 1], seed = 1) {
  const key = kind + color + repeat.join('x') + seed;
  if (texCache.has(key)) return texCache.get(key);
  const s = 256, c = canvas(s, s), g = c.getContext('2d');
  if (STYLE.plastic && ['grass', 'snow', 'sand', 'dirt'].includes(kind)) { // toy baseplate: flat plastic with studs
    g.fillStyle = color; g.fillRect(0, 0, s, s); const n = 6, k = s / n;
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const cx = (x + .5) * k, cy = (y + .5) * k; g.fillStyle = shade(color, 0.72); g.beginPath(); g.arc(cx + 2, cy + 3, k * .3, 0, 7); g.fill(); g.fillStyle = shade(color, 1.16); g.beginPath(); g.arc(cx - 1, cy - 1, k * .3, 0, 7); g.fill(); g.fillStyle = shade(color, 1.05); g.beginPath(); g.arc(cx, cy, k * .27, 0, 7); g.fill(); }
  } else (painters[kind] || painters.plaster)(g, s, rng(hashStr(key)), color);
  const t = toTex(c, repeat);
  texCache.set(key, t);
  return t;
}

// ---------- faces ----------
// Expressions are combos of eyes / brows / mouth. Add new ones here.
export const EXPRESSIONS = {
  neutral: { eyes: 'open', brows: 'neutral', mouth: 'small' },
  smile: { eyes: 'open', brows: 'neutral', mouth: 'smile' },
  happy: { eyes: 'happy', brows: 'raised', mouth: 'grin' },
  laugh: { eyes: 'happy', brows: 'raised', mouth: 'laugh', blush: true },
  sad: { eyes: 'open', brows: 'sad', mouth: 'frown' },
  cry: { eyes: 'closed', brows: 'sad', mouth: 'wavy', tears: true },
  angry: { eyes: 'open', brows: 'angry', mouth: 'teeth' },
  surprised: { eyes: 'wide', brows: 'raised', mouth: 'o' },
  shocked: { eyes: 'tiny', brows: 'raised', mouth: 'bigo' },
  scared: { eyes: 'tiny', brows: 'worried', mouth: 'wavy' },
  worried: { eyes: 'open', brows: 'worried', mouth: 'flat' },
  smug: { eyes: 'half', brows: 'oneup', mouth: 'smirk' },
  determined: { eyes: 'open', brows: 'angry', mouth: 'flat' },
  sleepy: { eyes: 'closed', brows: 'neutral', mouth: 'small' },
  wink: { eyes: 'wink', brows: 'raised', mouth: 'grin' },
  confused: { eyes: 'open', brows: 'oneup', mouth: 'wavy' },
  love: { eyes: 'heart', brows: 'raised', mouth: 'smile', blush: true },
  evil: { eyes: 'half', brows: 'angry', mouth: 'evil' },
  bored: { eyes: 'half', brows: 'neutral', mouth: 'flat' },
  proud: { eyes: 'happy', brows: 'neutral', mouth: 'smirk' },
  embarrassed: { eyes: 'open', brows: 'worried', mouth: 'wavy', blush: true },
  amazed: { eyes: 'wide', brows: 'raised', mouth: 'grin' },
};

function drawEyes(g, kind, cx, cy, side, look) {
  const lx = look * 8;
  g.fillStyle = '#1c1c22'; g.strokeStyle = '#1c1c22'; g.lineCap = 'round';
  if (g._iris && !['happy', 'closed', 'heart'].includes(kind) && !(kind === 'wink' && side > 0)) { // coloured, shining eyes
    g.fillStyle = '#fff'; g.beginPath(); g.ellipse(cx, cy, 22, 27, 0, 0, 7); g.fill(); g.lineWidth = 4; g.stroke();
    g.fillStyle = g._iris; g.beginPath(); g.arc(cx + lx, cy + 1, 15, 0, 7); g.fill(); g.fillStyle = '#1c1c22'; g.beginPath(); g.arc(cx + lx, cy + 1, 6.5, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(cx + lx - 5, cy - 5, 4, 0, 7); g.fill(); return;
  }
  if (kind === 'wink' && side > 0) kind = 'happy';
  else if (kind === 'wink') kind = 'open';
  switch (kind) {
    case 'open': case 'half': {
      g.beginPath(); g.ellipse(cx + lx, cy, 15, 22, 0, 0, 7); g.fill();
      g.fillStyle = '#fff'; g.beginPath(); g.arc(cx + lx - 5, cy - 9, 5.5, 0, 7); g.fill();
      if (kind === 'half') { g.fillStyle = g._skin; g.fillRect(cx - 24, cy - 30, 48, 26); g.fillStyle = '#1c1c22'; g.fillRect(cx - 18, cy - 6, 36, 5); }
      break;
    }
    case 'wide': {
      g.fillStyle = '#fff'; g.beginPath(); g.ellipse(cx, cy, 21, 26, 0, 0, 7); g.fill();
      g.lineWidth = 4; g.stroke();
      g.fillStyle = '#1c1c22'; g.beginPath(); g.ellipse(cx + lx, cy + 2, 11, 14, 0, 0, 7); g.fill();
      g.fillStyle = '#fff'; g.beginPath(); g.arc(cx + lx - 4, cy - 4, 4, 0, 7); g.fill();
      break;
    }
    case 'tiny': {
      g.fillStyle = '#fff'; g.beginPath(); g.ellipse(cx, cy, 21, 25, 0, 0, 7); g.fill();
      g.lineWidth = 4; g.stroke();
      g.fillStyle = '#1c1c22'; g.beginPath(); g.arc(cx + lx, cy, 5, 0, 7); g.fill();
      break;
    }
    case 'happy': {
      g.lineWidth = 9; g.beginPath(); g.arc(cx, cy + 10, 16, Math.PI * 1.1, Math.PI * 1.9); g.stroke();
      break;
    }
    case 'closed': {
      g.lineWidth = 8; g.beginPath(); g.arc(cx, cy - 6, 16, Math.PI * 0.15, Math.PI * 0.85); g.stroke();
      break;
    }
    case 'heart': {
      g.fillStyle = '#e8384f'; g.beginPath();
      g.moveTo(cx, cy + 16); g.bezierCurveTo(cx - 30, cy - 4, cx - 12, cy - 26, cx, cy - 10);
      g.bezierCurveTo(cx + 12, cy - 26, cx + 30, cy - 4, cx, cy + 16); g.fill();
      break;
    }
  }
}
function drawBrows(g, kind, cx, cy, side) {
  g.strokeStyle = '#1c1c22'; g.lineWidth = 7; g.lineCap = 'round';
  const y = cy - 36; let a = 0, dy = 0;
  switch (kind) {
    case 'none': return;
    case 'neutral': a = 0; break;
    case 'raised': dy = -8; a = -0.1 * side; break;
    case 'angry': a = -0.35 * side; dy = 4; break;
    case 'sad': case 'worried': a = 0.35 * side; dy = kind === 'sad' ? 2 : -2; break;
    case 'oneup': if (side > 0) { dy = -10; a = -0.15; } break;
  }
  g.save(); g.translate(cx, y + dy); g.rotate(a); g.beginPath(); g.moveTo(-17, 0); g.lineTo(17, 0); g.stroke(); g.restore();
}
function drawMouth(g, kind, cx, cy) {
  g.strokeStyle = '#1c1c22'; g.fillStyle = '#1c1c22'; g.lineWidth = 7; g.lineCap = 'round'; g.lineJoin = 'round';
  const red = '#b8323f';
  switch (kind) {
    case 'small': g.beginPath(); g.arc(cx, cy - 14, 18, Math.PI * 0.3, Math.PI * 0.7); g.stroke(); break;
    case 'smile': g.beginPath(); g.arc(cx, cy - 22, 30, Math.PI * 0.2, Math.PI * 0.8); g.stroke(); break;
    case 'grin': case 'laugh': {
      const h = kind === 'laugh' ? 34 : 24;
      g.beginPath(); g.moveTo(cx - 32, cy - 6); g.quadraticCurveTo(cx, cy + h * 1.6, cx + 32, cy - 6); g.closePath(); g.fill();
      g.fillStyle = '#fff'; g.fillRect(cx - 24, cy - 6, 48, 7);
      if (kind === 'laugh') { g.fillStyle = red; g.beginPath(); g.ellipse(cx, cy + h * 0.55, 12, 7, 0, 0, 7); g.fill(); }
      break;
    }
    case 'open': g.beginPath(); g.ellipse(cx, cy, 14, 12, 0, 0, 7); g.fill(); break;
    case 'frown': g.beginPath(); g.arc(cx, cy + 22, 24, Math.PI * 1.2, Math.PI * 1.8); g.stroke(); break;
    case 'flat': g.beginPath(); g.moveTo(cx - 16, cy); g.lineTo(cx + 16, cy); g.stroke(); break;
    case 'o': g.beginPath(); g.ellipse(cx, cy + 2, 10, 13, 0, 0, 7); g.fill(); break;
    case 'bigo': g.beginPath(); g.ellipse(cx, cy + 4, 15, 20, 0, 0, 7); g.fill(); break;
    case 'smirk': g.beginPath(); g.moveTo(cx - 18, cy + 2); g.quadraticCurveTo(cx + 8, cy + 8, cx + 22, cy - 8); g.stroke(); break;
    case 'wavy': g.beginPath(); g.moveTo(cx - 22, cy); for (let i = 1; i <= 4; i++) g.lineTo(cx - 22 + i * 11, cy + (i % 2 ? -6 : 6)); g.stroke(); break;
    case 'teeth': g.fillStyle = '#fff'; g.fillRect(cx - 24, cy - 9, 48, 18); g.lineWidth = 5; g.strokeRect(cx - 24, cy - 9, 48, 18); g.beginPath(); g.moveTo(cx - 24, cy); g.lineTo(cx + 24, cy); for (let i = -12; i <= 12; i += 12) { g.moveTo(cx + i, cy - 9); g.lineTo(cx + i, cy + 9); } g.stroke(); break;
    case 'evil': g.beginPath(); g.moveTo(cx - 30, cy - 10); g.quadraticCurveTo(cx, cy + 24, cx + 30, cy - 10); g.quadraticCurveTo(cx, cy + 4, cx - 30, cy - 10); g.fill(); break;
  }
}

const faceCache = new Map();
// opts: {skin, expr, blink, talk, glasses, mustache, freckles, look}
export function faceTex(opts) {
  const key = JSON.stringify(opts);
  if (faceCache.has(key)) return faceCache.get(key);
  const s = 256, c = canvas(s * 3, s * 3), g = c.getContext('2d'); g.scale(3, 3);
  g._skin = opts.skin; g._iris = opts.iris;
  g.fillStyle = opts.skin; g.fillRect(0, 0, s, s);
  if (opts.expr === 'none' || opts.expr === 'slowsmile') { // smooth skin instead of a face
    for (const x of [82, 174]) { const r = g.createRadialGradient(x, 108, 4, x, 108, 40); r.addColorStop(0, 'rgba(0,0,0,0.34)'); r.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = r; g.fillRect(x - 40, 68, 80, 80); } // two soft hollows where the eyes should be
    if (opts.expr === 'slowsmile') { g.strokeStyle = '#1a1a22'; g.lineWidth = 8; g.lineCap = 'round'; g.beginPath(); g.moveTo(66, 158); g.quadraticCurveTo(130, 214, 196, 150); g.stroke(); }
    const t = toTex(c); faceCache.set(key, t); return t;
  }
  const e = { ...(EXPRESSIONS[opts.expr] || EXPRESSIONS.neutral) };
  let eyes = e.eyes; if (opts.blink && !['happy', 'closed', 'heart'].includes(eyes)) eyes = 'closed';
  let mouth = e.mouth; if (opts.talk) mouth = (['grin', 'laugh', 'bigo', 'teeth'].includes(mouth) ? mouth : 'open');
  const P = STYLE.plastic, ey = P ? 104 : 112, ex = P ? 50 : 58; if (P && ['neutral', 'smile'].includes(opts.expr)) e.brows = 'none'; if (P && opts.expr === 'neutral' && !opts.talk) mouth = 'smile';
  if (e.blush) { g.fillStyle = 'rgba(240,90,110,0.45)'; g.beginPath(); g.ellipse(128 - 78, 158, 22, 12, 0, 0, 7); g.ellipse(128 + 78, 158, 22, 12, 0, 0, 7); g.fill(); }
  if (opts.freckles) { g.fillStyle = shade(opts.skin, 0.72); for (const sx of [-1, 1]) for (let i = 0; i < 4; i++) g.fillRect(128 + sx * (62 + (i % 2) * 14) - 3, 148 + Math.floor(i / 2) * 10, 6, 6); }
  // eyes, brows and mouth are drawn bigger than life so the emotion reads on a phone
  const big = (k, cx, cy, fn) => { g.save(); g.translate(cx, cy); g.scale(k, k); g.translate(-cx, -cy); fn(); g.restore(); };
  for (const side of [-1, 1]) { const cx = 128 + side * ex; big(1.34, cx, ey, () => drawEyes(g, eyes, cx, ey, side, opts.look || 0)); big(1.3, cx, ey, () => drawBrows(g, e.brows, cx, ey, side)); }
  if (e.tears) { g.fillStyle = '#6cc7ff'; g.fillRect(128 - ex - 6, ey + 6, 10, 40); g.fillRect(128 + ex - 4, ey + 6, 10, 40); }
  if (opts.shades) { g.fillStyle = '#121218'; for (const side of [-1, 1]) { g.beginPath(); g.roundRect(128 + side * ex - 40, ey - 34, 80, 66, 16); g.fill(); g.fillStyle = 'rgba(255,255,255,0.22)'; g.fillRect(128 + side * ex - 26, ey - 24, 22, 8); g.fillStyle = '#121218'; } g.fillRect(128 - ex + 30, ey - 22, ex * 2 - 60, 12); }
  if (opts.glasses) { g.strokeStyle = '#2a2a33'; g.lineWidth = 6; for (const side of [-1, 1]) { g.strokeRect(128 + side * ex - 36, ey - 36, 72, 70); } g.beginPath(); g.moveTo(128 - ex + 36, ey - 6); g.lineTo(128 + ex - 36, ey - 6); g.stroke(); }
  if (opts.mustache) { g.fillStyle = opts.mustache; g.fillRect(128 - 36, 170, 72, 14); }
  big(1.28, 128, 194, () => drawMouth(g, mouth, 128, 194));
  const t = toTex(c); faceCache.set(key, t); return t;
}

// ---------- shirts ----------
const shirtCache = new Map();
export function shirtTex(color, detail, color2, skin) {
  const key = [color, detail, color2, skin].join('|');
  if (shirtCache.has(key)) return shirtCache.get(key);
  const w = 200, h = 288, c = canvas(w * 2, h * 2), g = c.getContext('2d'); g.scale(2, 2);
  g.fillStyle = color; g.fillRect(0, 0, w, h);
  const c2 = color2 || shade(color, 0.7);
  switch (detail) {
    case 'stripes': g.fillStyle = c2; for (let y = 20; y < h; y += 48) g.fillRect(0, y, w, 22); break;
    case 'buttons': g.fillStyle = shade(color, 0.8); g.fillRect(w / 2 - 3, 0, 6, h); g.fillStyle = c2; for (let y = 40; y < h; y += 56) { g.beginPath(); g.arc(w / 2, y, 8, 0, 7); g.fill(); } break;
    case 'vest': g.fillStyle = c2; g.fillRect(0, 0, 62, h); g.fillRect(w - 62, 0, 62, h); g.fillStyle = '#e8c547'; for (let y = 60; y < h; y += 60) g.fillRect(52, y, 8, 8); break;
    case 'overalls': g.fillStyle = c2; g.fillRect(40, 110, w - 80, h - 110); g.fillRect(40, 0, 26, 120); g.fillRect(w - 66, 0, 26, 120); g.fillStyle = '#e8c547'; g.fillRect(46, 110, 14, 14); g.fillRect(w - 60, 110, 14, 14); break;
    case 'apron': g.fillStyle = c2 || '#f4f4f0'; g.fillRect(36, 60, w - 72, h - 60); g.fillRect(70, 0, 10, 60); g.fillRect(w - 80, 0, 10, 60); break;
    case 'tie': g.fillStyle = '#fff'; g.beginPath(); g.moveTo(60, 0); g.lineTo(100, 50); g.lineTo(140, 0); g.fill(); g.fillStyle = c2; g.beginPath(); g.moveTo(88, 30); g.lineTo(112, 30); g.lineTo(118, 200); g.lineTo(100, 230); g.lineTo(82, 200); g.fill(); break;
    case 'belt': g.fillStyle = c2; g.fillRect(0, h - 46, w, 26); g.fillStyle = '#e8c547'; g.fillRect(w / 2 - 16, h - 50, 32, 34); break;
    case 'emblem': g.fillStyle = c2; g.beginPath(); g.arc(w / 2, 110, 46, 0, 7); g.fill(); g.fillStyle = color; g.beginPath(); g.arc(w / 2, 110, 22, 0, 7); g.fill(); break;
    case 'star': g.fillStyle = c2; g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 22 : 52; g.lineTo(w / 2 + Math.cos(a) * r, 120 + Math.sin(a) * r); } g.fill(); break;
    case 'armor': g.fillStyle = '#9aa3ad'; g.fillRect(16, 0, w - 32, h); g.fillStyle = '#7b848e'; for (let y = 60; y < h; y += 60) g.fillRect(16, y, w - 32, 8); g.fillStyle = c2; g.fillRect(w / 2 - 14, 30, 28, 110); g.fillRect(w / 2 - 44, 60, 88, 26); break;
    case 'robe': g.fillStyle = c2; g.fillRect(w / 2 - 10, 0, 20, h); g.fillStyle = '#e8c547'; g.fillRect(0, h - 40, w, 14); break;
    case 'open': g.fillStyle = c2; g.fillRect(w / 2 - 38, 0, 76, h); g.fillStyle = shade(color, 0.7); g.fillRect(w / 2 - 42, 0, 7, h); g.fillRect(w / 2 + 35, 0, 7, h); break; // open jacket over a t-shirt
    case 'bolt': g.fillStyle = c2; g.beginPath(); [[112, 40], [62, 150], [96, 150], [82, 240], [142, 118], [106, 118], [130, 40]].forEach(([x, y]) => g.lineTo(x, y)); g.fill(); break;
    case 'number': g.fillStyle = c2; g.font = '150px Cap, sans-serif'; g.textAlign = 'center'; g.fillText('7', w / 2, 200); g.fillRect(0, 0, w, 14); break;
    case 'moons': g.fillStyle = c2; for (const [x, y] of [[50, 50], [140, 90], [60, 150], [150, 200], [70, 245]]) { g.beginPath(); g.arc(x, y, 17, 0, 7); g.fill(); g.fillStyle = color; g.beginPath(); g.arc(x + 9, y - 5, 14, 0, 7); g.fill(); g.fillStyle = c2; } break;
    case 'half': g.fillStyle = c2; g.fillRect(0, h * 0.5, w, h * 0.5); g.fillStyle = '#fff'; g.fillRect(0, h * 0.5 - 8, w, 14); break;
    case 'jacket': g.fillStyle = c2; g.beginPath(); g.moveTo(w / 2 - 30, 0); g.lineTo(w / 2, 120); g.lineTo(w / 2 + 30, 0); g.fill(); g.fillStyle = shade(color, 0.75); g.fillRect(w / 2 - 3, 120, 6, h); break;
    case 'hoodie': g.fillStyle = shade(color, 0.8); g.fillRect(40, h - 120, w - 80, 70); g.strokeStyle = '#eee'; g.lineWidth = 5; g.beginPath(); g.moveTo(80, 0); g.lineTo(80, 70); g.moveTo(120, 0); g.lineTo(120, 70); g.stroke(); break;
    case 'collar': g.fillStyle = '#fff'; g.beginPath(); g.moveTo(50, 0); g.lineTo(100, 40); g.lineTo(150, 0); g.fill(); break;
    case 'scarf': g.fillStyle = c2; g.fillRect(0, 0, w, 40); g.fillRect(120, 30, 34, 120); break;
  }
  g.fillStyle = 'rgba(0,0,0,0.12)'; g.fillRect(0, h - 10, w, 10);
  const t = toTex(c); shirtCache.set(key, t); return t;
}

// ---------- sign / label text ----------
export function textTex(text, opts = {}) {
  const bg = opts.bg ?? '#5a3a22', fg = opts.fg ?? '#fff7e0', w = opts.w ?? 512, h = opts.h ?? 160;
  const c = canvas(w, h), g = c.getContext('2d');
  if (bg !== 'transparent') { g.fillStyle = bg; g.fillRect(0, 0, w, h); g.strokeStyle = shade(bg, 0.6); g.lineWidth = 12; g.strokeRect(6, 6, w - 12, h - 12); }
  let size = h * 0.55; g.font = `${size}px Cap, sans-serif`;
  while (g.measureText(text).width > w * 0.88 && size > 10) { size -= 4; g.font = `${size}px Cap, sans-serif`; }
  g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle';
  const dark = /^#[0-9a-f]{6}$/i.test(fg) && parseInt(fg.slice(1, 3), 16) * 0.3 + parseInt(fg.slice(3, 5), 16) * 0.59 + parseInt(fg.slice(5, 7), 16) * 0.11 < 75;
  if (opts.stroke && !dark) { // dark ink needs no dark outline: it would fill the letters
    g.lineWidth = size * 0.14; g.strokeStyle = opts.stroke; g.strokeText(text, w / 2, h / 2 + 4); }
  g.fillText(text, w / 2, h / 2 + 4);
  return toTex(c);
}

export function clockTex(hour = 10, minute = 10) {
  const s = 256, c = canvas(s, s), g = c.getContext('2d');
  g.fillStyle = '#5a3a22'; g.fillRect(0, 0, s, s);
  g.fillStyle = '#f6efd8'; g.beginPath(); g.arc(128, 128, 112, 0, 7); g.fill();
  g.fillStyle = '#2a2a33'; for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; g.fillRect(128 + Math.sin(a) * 92 - 5, 128 - Math.cos(a) * 92 - 5, 10, 10); }
  g.strokeStyle = '#2a2a33'; g.lineCap = 'round';
  const ha = (hour % 12 + minute / 60) * Math.PI / 6, ma = minute * Math.PI / 30;
  g.lineWidth = 12; g.beginPath(); g.moveTo(128, 128); g.lineTo(128 + Math.sin(ha) * 55, 128 - Math.cos(ha) * 55); g.stroke();
  g.lineWidth = 8; g.beginPath(); g.moveTo(128, 128); g.lineTo(128 + Math.sin(ma) * 85, 128 - Math.cos(ma) * 85); g.stroke();
  return toTex(c);
}

export function bannerTex(color, emblem = '#e8c547') {
  const w = 128, h = 256, c = canvas(w, h), g = c.getContext('2d');
  g.fillStyle = color; g.fillRect(0, 0, w, h);
  g.fillStyle = shade(color, 0.7); g.fillRect(0, 0, w, 14);
  g.strokeStyle = emblem; g.lineWidth = 10; g.beginPath(); g.arc(w / 2, 100, 30, 0, 7); g.stroke();
  g.fillStyle = emblem; g.fillRect(w / 2 - 5, 70, 10, 60);
  g.fillStyle = 'rgba(0,0,0,0)'; g.clearRect(0, h - 40, w / 2 - 20, 40);
  g.beginPath(); g.moveTo(0, h - 40); g.lineTo(w / 2, h); g.lineTo(w, h - 40); g.lineTo(w, h); g.lineTo(0, h); g.closePath();
  g.save(); g.globalCompositeOperation = 'destination-out'; g.fill(); g.restore();
  return toTex(c);
}
