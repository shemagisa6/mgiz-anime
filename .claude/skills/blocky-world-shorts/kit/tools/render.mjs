#!/usr/bin/env node
// Blocky World renderer (Playwright + headless Chromium + ffmpeg).
//   node render.mjs cast   <story.json> <outdir>                      cast lineup + face sheets
//   node render.mjs stills <story.json> <words.json> <outdir>         one labelled still per shot + contact sheets
//   node render.mjs frames <story.json> <words.json> <outdir> "0,45,90-95" [--clean]   (--clean: no label, to patch frames into a video)
//   node render.mjs blender        <story.json> <words.json> <out.mp4> [--fps 24] [--size 720x1280] [--samples 3] [--full]   FINAL silent video, rendered in Blender
//   node render.mjs blender-stills <story.json> <words.json> <outdir>   storyboard rendered in Blender (one image per shot + sheets)
//   node render.mjs video  <story.json> <words.json> <out.mp4> [--workers N]   fast three.js preview video
import { readFileSync, writeFileSync, mkdirSync, existsSync, rmSync, statSync, createWriteStream } from 'node:fs';
import { join, dirname, resolve, extname } from 'node:path';
import { spawn, execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import os from 'node:os';
import { createHash } from 'node:crypto';
import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';

// Playwright: local install, else the global npm one (the skill folder may be read-only).
let chromium;
try { ({ chromium } = await import('playwright')); } catch {
  const root = execSync('npm root -g').toString().trim();
  ({ chromium } = createRequire(join(root, 'x.js'))('playwright'));
}

const ENGINE = resolve(dirname(fileURLToPath(import.meta.url)), '..', 'engine');
const [mode, ...args] = process.argv.slice(2);
const flag = (name, def) => { const i = args.indexOf(name); return i >= 0 ? args[i + 1] : def; };
const MIME = { '.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2', '.json': 'application/json' };

const WIDE = (() => { try { return !!JSON.parse(readFileSync(args[0], 'utf8')).wide; } catch { return false; } })();   // story.wide: long video, 1920x1080
async function openPage(browser) {
  const page = await browser.newPage({ viewport: WIDE ? { width: 1920, height: 1080 } : { width: 1080, height: 1920 } });
  page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') console.error('[page]', m.text()); });
  page.on('pageerror', (e) => console.error('[page error]', e.message));
  await page.route('http://kit.local/**', (route) => {
    const p = join(ENGINE, decodeURIComponent(new URL(route.request().url()).pathname));
    if (!existsSync(p)) return route.fulfill({ status: 404, body: 'nf' });
    route.fulfill({ status: 200, contentType: MIME[extname(p)] || 'application/octet-stream', body: readFileSync(p) });
  });
  await page.goto('http://kit.local/index.html' + (WIDE ? '?wide' : ''));
  await page.waitForFunction(() => window.ready === true, null, { timeout: 60000 });
  return page;
}
function launch() {
  const gpu = process.env.BLOCKY_GPU === '1';
  return chromium.launch({ args: gpu ? ['--ignore-gpu-blocklist'] : ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
}
const readJSON = (p) => JSON.parse(readFileSync(p, 'utf8'));
const b64 = (d) => Buffer.from(d.split(',')[1], 'base64');
function parseFrames(s) { const out = []; for (const part of s.split(',')) { const [a, b] = part.split('-').map(Number); if (b == null || isNaN(b)) out.push(a); else for (let i = a; i <= b; i++) out.push(i); } return out; }
const [TW, TH] = WIDE ? [480, 270] : [270, 480];
function sheet(files, outPath, cols = 4) {
  const rows = Math.ceil(files.length / cols);
  const inputs = files.flatMap((f) => ['-i', f]);
  const scaled = files.map((_, i) => `[${i}:v]scale=${TW}:${TH}[s${i}]`).join(';');
  const padN = cols * rows - files.length;
  let chain = scaled; let labels = files.map((_, i) => `[s${i}]`).join('');
  if (padN) { for (let i = 0; i < padN; i++) chain += `;color=c=black:s=${TW}x${TH}:d=1[p${i}]`; labels += Array.from({ length: padN }, (_, i) => `[p${i}]`).join(''); }
  const layout = Array.from({ length: cols * rows }, (_, i) => `${(i % cols) * TW}_${Math.floor(i / cols) * TH}`).join('|');
  execFileSync('ffmpeg', ['-v', 'error', '-y', ...inputs, '-filter_complex', `${chain};${labels}xstack=inputs=${cols * rows}:layout=${layout}`, '-frames:v', '1', '-q:v', '3', outPath]);
}

async function main() {
  if (mode === 'cast') {
    const [storyP, outDir] = args; mkdirSync(outDir, { recursive: true });
    const story = readJSON(storyP);
    const names = Object.keys(story.cast);
    const n = names.length, spacing = 1.25;
    const lineup = { fps: 30, captions: { style: 'off' }, cast: story.cast, duration: 2, shots: [{ set: { type: 'studio' }, look: 'DAY_SUN', actors: names.map((w, i) => ({ who: w, at: [(i - (n - 1) / 2) * spacing, 0], do: 'idle', face: 'smile' })), cam: { size: 'wide', on: names, move: 'static', angle: 'straight' } }] };
    const browser = await launch(); const page = await openPage(browser);
    await page.evaluate(([s]) => window.loadStory(s, []), [lineup]);
    writeFileSync(join(outDir, 'cast_lineup.jpg'), b64(await page.evaluate(() => window.renderFrame(10, { label: 'Cast' }))));
    for (const w of names) writeFileSync(join(outDir, `faces_${w}.jpg`), b64(await page.evaluate((x) => window.faceSheet(x), w)));
    // per-character portraits
    const files = [];
    for (const w of names) {
      const s2 = { ...lineup, shots: [{ set: { type: 'studio' }, look: 'DAY_SUN', actors: [{ who: w, at: [0, 0], do: 'idle', face: 'smile' }], cam: { size: 'full', on: w, move: 'static' } }] };
      await page.evaluate(([s]) => window.loadStory(s, []), [s2]);
      const f = join(outDir, `portrait_${w}.jpg`); writeFileSync(f, b64(await page.evaluate((lbl) => window.renderFrame(10, { label: lbl }), w))); files.push(f);
    }
    sheet(files, join(outDir, 'cast_sheet.jpg'), Math.min(4, files.length));
    await browser.close(); console.log('cast ->', outDir); return;
  }
  const [storyP, wordsP, outP] = args;
  const story = readJSON(storyP); const words = existsSync(wordsP) ? readJSON(wordsP) : [];
  const browser = await launch();
  if (mode === 'stills' || mode === 'frames') {
    mkdirSync(outP, { recursive: true });
    const page = await openPage(browser);
    const info = await page.evaluate(([s, w]) => window.loadStory(s, w), [story, words]);
    console.log(`duration ${info.duration.toFixed(2)}s, ${info.frames} frames, ${info.shots.length} shots`);
    let list;
    if (mode === 'stills') list = info.shots.map((s) => ({ f: Math.round((s.f0 + s.f1) / 2), label: `#${s.i + 1}  ${(s.t0).toFixed(1)}s` }));
    else list = parseFrames(args[3]).map((f) => ({ f, label: args.includes('--clean') ? null : `f${f}` }));
    const files = [];
    const t0 = Date.now();
    for (const it of list) {
      const d = await page.evaluate(([f, l]) => window.renderFrame(f, { label: l }), [it.f, it.label]);
      const fp = join(outP, `${mode === 'stills' ? 'shot' : 'f'}_${String(mode === 'stills' ? files.length + 1 : it.f).padStart(4, '0')}.jpg`);
      writeFileSync(fp, b64(d)); files.push(fp);
    }
    console.log(`${files.length} images in ${((Date.now() - t0) / 1000).toFixed(1)}s`);
    if (mode === 'stills') for (let k = 0; k * 12 < files.length; k++) { const sp = join(outP, `sheet_${k + 1}.jpg`); sheet(files.slice(k * 12, k * 12 + 12), sp, 4); console.log('sheet ->', sp); }
    await browser.close(); return;
  }
  if (mode === 'video') {
    const workers = Number(flag('--workers', Math.max(1, Math.min(4, Math.floor(os.cpus().length / 2)))));
    const tmp = outP + '.parts'; mkdirSync(tmp, { recursive: true });
    const probe = await openPage(browser);
    const info = await probe.evaluate(([s, w]) => window.loadStory(s, w), [story, words]);
    await probe.close();
    const N = info.frames, per = Math.ceil(N / workers);
    console.log(`rendering ${N} frames (${info.duration.toFixed(1)}s) with ${workers} workers`);
    let done = 0; const t0 = Date.now();
    const tick = setInterval(() => { const el = (Date.now() - t0) / 1000; const fps = done / el; console.log(`progress ${done}/${N} frames  ${fps.toFixed(2)} f/s  eta ${fps ? ((N - done) / fps / 60).toFixed(1) : '?'} min`); }, 20000);
    const jobs = [];
    for (let w = 0; w < workers; w++) {
      const a = w * per, b = Math.min(N, a + per); if (a >= b) continue;
      const seg = join(tmp, `seg_${w}.mp4`), mark = seg + '.done';
      if (existsSync(mark)) { done += b - a; continue; }
      jobs.push((async () => {
        const page = await openPage(browser);
        await page.evaluate(([s, ww]) => window.loadStory(s, ww), [story, words]);
        const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(story.fps || 30), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', seg], { stdio: ['pipe', 'inherit', 'inherit'] });
        for (let f = a; f < b; f++) {
          const d = await page.evaluate((x) => window.renderFrame(x, { quality: 0.94 }), f);
          if (!ff.stdin.write(b64(d))) await new Promise((r) => ff.stdin.once('drain', r));
          done++;
        }
        ff.stdin.end(); await new Promise((r, j) => ff.on('close', (c) => (c === 0 ? r() : j(new Error('ffmpeg ' + c)))));
        writeFileSync(mark, 'ok'); await page.close();
      })());
    }
    await Promise.all(jobs); clearInterval(tick);
    const list = join(tmp, 'list.txt');
    writeFileSync(list, Array.from({ length: workers }, (_, w) => join(tmp, `seg_${w}.mp4`)).filter((p) => existsSync(p)).map((p) => `file '${resolve(p)}'`).join('\n'));
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', outP]);
    console.log(`video -> ${outP} in ${((Date.now() - t0) / 60000).toFixed(1)} min`);
    if (!process.env.KEEP_PARTS) rmSync(tmp, { recursive: true, force: true });
    await browser.close(); return;
  }
  if (mode === 'blender' || mode === 'blender-stills') {
    // 1) the engine poses every frame and exports the scene  2) Blender renders it  3) the engine puts captions/titles on top
    const stills = mode === 'blender-stills';
    const fps = Number(flag('--fps', 24)), size = flag('--size', WIDE ? '1280x720' : '720x1280'), samples = flag('--samples', '3'), tween = !stills && !args.includes('--full');   // --full: every image in Blender, no in-betweens
    const py = process.env.BLENDER_PY || '/opt/blender-py/bin/python';
    if (!existsSync(py)) { console.error(`Blender not found (${py}): run  bash kit/tools/setup_blender.sh`); process.exit(1); }
    const tmp = stills ? join(outP, 'blender') : outP + '.blender'; mkdirSync(tmp, { recursive: true });
    const page = await openPage(browser);
    await page.evaluate(([s, w]) => window.loadStory(s, w), [story, words]);
    const info = await page.evaluate((n) => window.setFps(n), fps);
    const only = flag('--shot', ''); const one = only && info.shots[Number(only) - 1];   // --shot 23: that shot alone, to put back into a finished video with patch_shot.sh
    if (one) console.log(`shot ${only}: frames ${one.f0}-${one.f1} of ${info.frames}`, JSON.stringify(one));
    const list = stills ? (one ? [one] : info.shots).map((s) => Math.round((s.f0 + s.f1) / 2)) : one ? Array.from({ length: one.f1 - one.f0 + 1 }, (_, i) => one.f0 + i) : Array.from({ length: info.frames }, (_, i) => i);
    // a changed story or engine must not reuse old pictures
    const key = createHash('sha1').update(JSON.stringify([story, words, fps, size, samples, stills, ...(only ? [only] : [])])).update(['engine.js', 'giant.js', 'chars.js', 'props.js', 'sets.js', 'textures.js'].map((f) => readFileSync(join(ENGINE, f))).join('')).update(['blender_render.py', 'tween.py'].map((f) => readFileSync(join(ENGINE, '..', 'tools', f))).join('')).digest('hex');
    const kf = join(tmp, 'key'); if (!existsSync(kf) || readFileSync(kf, 'utf8') !== key) { rmSync(tmp, { recursive: true, force: true }); mkdirSync(tmp, { recursive: true }); writeFileSync(kf, key); }
    const sp = join(tmp, 'scene.jsonl');
    const t0 = Date.now(); const ws = createWriteStream(sp);
    for (const f of list) { const s = await page.evaluate((x) => JSON.stringify(window.exportFrame(x)), f); if (!ws.write(s + '\n')) await new Promise((r) => ws.once('drain', r)); }
    await new Promise((r) => ws.end(r));
    console.log(`scene exported: ${list.length} frames, ${(statSync(sp).size / 1e6).toFixed(0)} MB, ${((Date.now() - t0) / 1000).toFixed(0)} s`);
    await new Promise((r, j) => spawn(py, [join(ENGINE, '..', 'tools', 'blender_render.py'), sp, join(tmp, 'img'), '--size', size, '--samples', samples, ...(tween ? ['--tween'] : [])], { stdio: ['ignore', 'inherit', 'inherit'] }).on('close', (c) => (c === 0 ? r() : j(new Error('blender ' + c)))));
    const compose = (f, o) => page.evaluate(([x, b, oo]) => window.composeFrame(x, b, oo), [f, readFileSync(join(tmp, 'img', `f_${String(f).padStart(5, '0')}.jpg`)).toString('base64'), o]);
    if (stills) {
      const files = [];
      for (const [i, f] of list.entries()) { const fp = join(outP, `shot_${String(i + 1).padStart(4, '0')}.jpg`); writeFileSync(fp, b64(await compose(f, { label: `#${i + 1}  ${(f / fps).toFixed(1)}s` }))); files.push(fp); }
      for (let k = 0; k * 12 < files.length; k++) { const sh = join(outP, `sheet_${k + 1}.jpg`); sheet(files.slice(k * 12, k * 12 + 12), sh, 4); console.log('sheet ->', sh); }
    } else {
      const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-', '-vf', 'hqdn3d=0:0:3:3', '-c:v', 'libx264', '-preset', 'medium', '-crf', story.wide ? '19' : '17', '-pix_fmt', 'yuv420p', outP], { stdio: ['pipe', 'inherit', 'inherit'] });
      for (const f of list) if (!ff.stdin.write(b64(await compose(f, { quality: 0.95 })))) await new Promise((r) => ff.stdin.once('drain', r));
      ff.stdin.end(); await new Promise((r, j) => ff.on('close', (c) => (c === 0 ? r() : j(new Error('ffmpeg ' + c)))));
      if (!process.env.KEEP_PARTS) rmSync(tmp, { recursive: true, force: true });
    }
    console.log(`${outP} in ${((Date.now() - t0) / 60000).toFixed(1)} min`);
    await browser.close(); return;
  }
  console.error('usage: render.mjs cast|stills|frames|video|blender|blender-stills ...'); process.exit(1);
}
main().catch((e) => { console.error(e); process.exit(1); });
