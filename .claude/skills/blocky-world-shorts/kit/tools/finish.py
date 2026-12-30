#!/usr/bin/env python3
"""Sound + final MP4.

  python3 finish.py story.json work/words.json work/video.mp4 voice.mp3 out/final.mp4

- Music: ALWAYS the user's own track, kit/audio/fond.mp3 (77.7 s), under the voice for the whole video.
  A Short must never be longer than 77 s (user's rule: 1 min 17 max); finish.py refuses otherwise. Long videos (story.wide): the track loops.
  Only if story.music.synth is true: synthesized bed in the mood of story.music.mood (whimsical, mystery, emotional, upbeat,
  spooky, epic, calm), level = story.music.level x voice level (gated RMS, default 0.5 = -6 dB).
  "stop_at_word": N makes the music stop on a word (twist sting) and a low drone carry on.
- SFX: every {"sfx": [{"w": word, "kind": ...}]} in the shots. Kinds: pop whoosh ding chime thud click
  creak magic boing sting bell splash crash swoosh_up tick heartbeat.
  whoosh, swoosh_up, splash and crash are silent: the user wants no "shhh" and no fan-like sound in the videos.
- The voice is never edited or re-timed. Soft peak limit, then a one linear gain to -14 LUFS, then a -3 dBFS limiter so decoded AAC peaks stay under -1 dB.
"""
import json, subprocess, sys, os, tempfile, wave
import numpy as np

SR = 48000
rng = np.random.default_rng(7)


def load_audio(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)


def write_wav(path, x):
    x = np.clip(x, -1, 1)
    st = np.stack([x, x], 1) if x.ndim == 1 else x
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())


def env(n, a=0.005, d=0.1, s=0.6, r=0.2, length=None):
    t = np.arange(n) / SR; L = length or n / SR
    e = np.where(t < a, t / max(a, 1e-6), np.where(t < a + d, 1 - (1 - s) * (t - a) / max(d, 1e-6), s))
    rel = np.clip((L - t) / max(r, 1e-6), 0, 1)
    return e * np.minimum(1, rel)


def midi(m): return 440.0 * 2 ** ((m - 69) / 12)


def tone(f, dur, kind='pluck', vel=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    if kind == 'pluck':
        x = sum(np.sin(2 * np.pi * f * k * t) * (0.6 ** (k - 1)) for k in range(1, 5)) * np.exp(-t * 7)
    elif kind == 'bell':
        x = (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 3) + 0.25 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 6)) * np.exp(-t * 2.2)
    elif kind == 'pad':
        x = sum(np.sin(2 * np.pi * f * k * t + rng.random() * 6) / k for k in range(1, 6)) * 0.35
        x *= env(n, a=min(0.6, dur * 0.3), d=0.2, s=0.85, r=min(0.8, dur * 0.4))
        x *= 1 + 0.15 * np.sin(2 * np.pi * 0.3 * t)
    elif kind == 'bass':
        x = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 2 * t)) * env(n, 0.01, 0.15, 0.5, 0.1)
    elif kind == 'piano':
        x = sum(np.sin(2 * np.pi * f * k * t) * (0.5 ** (k - 1)) * np.exp(-t * (2 + k)) for k in range(1, 6))
    else:
        x = np.sin(2 * np.pi * f * t)
    return x * vel


def add(buf, x, at):
    i = int(at * SR)
    if i >= len(buf): return
    j = min(len(buf), i + len(x)); buf[i:j] += x[:j - i]


def reverb(x, size=1.6, mix=0.25):
    n = int(size * SR); t = np.arange(n) / SR
    ir = rng.standard_normal(n) * np.exp(-t * 6 / size); ir /= np.sqrt((ir ** 2).sum())
    L = len(x) + n; F = 1 << int(np.ceil(np.log2(L)))
    wet = np.fft.irfft(np.fft.rfft(x, F) * np.fft.rfft(ir, F), F)[:len(x)]
    return x * (1 - mix) + wet * mix


MOODS = {  # bpm, root midi, mode intervals, chord degrees, instruments
    'whimsical': dict(bpm=104, root=60, scale=[0, 2, 4, 5, 7, 9, 11], prog=[0, 5, 3, 4], arp='pluck', lead='bell', pad=True, perc=True),
    'mystery': dict(bpm=76, root=57, scale=[0, 2, 3, 5, 7, 8, 10], prog=[0, 5, 3, 6], arp='bell', lead='bell', pad=True, perc=False),
    'emotional': dict(bpm=70, root=60, scale=[0, 2, 4, 5, 7, 9, 11], prog=[5, 3, 0, 4], arp='piano', lead='piano', pad=True, perc=False),
    'upbeat': dict(bpm=118, root=62, scale=[0, 2, 4, 5, 7, 9, 11], prog=[0, 4, 5, 3], arp='pluck', lead='pluck', pad=False, perc=True),
    'spooky': dict(bpm=66, root=50, scale=[0, 1, 3, 5, 6, 8, 10], prog=[0, 1, 5, 0], arp='bell', lead='bell', pad=True, perc=False),
    'epic': dict(bpm=92, root=55, scale=[0, 2, 3, 5, 7, 8, 10], prog=[0, 5, 2, 6], arp='pluck', lead='bell', pad=True, perc=True),
    'calm': dict(bpm=80, root=64, scale=[0, 2, 4, 7, 9], prog=[0, 3, 4, 3], arp='piano', lead='bell', pad=True, perc=False),
}


def chord(root, scale, deg):
    s = scale + [x + 12 for x in scale] + [x + 24 for x in scale]
    return [root + s[deg], root + s[deg + 2], root + s[deg + 4]]


def music(dur, mood='whimsical', stop_at=None):
    m = MOODS.get(mood, MOODS['whimsical']); beat = 60 / m['bpm']; bar = beat * 4
    buf = np.zeros(int((dur + 3) * SR))
    end = stop_at if stop_at else dur
    t, b = 0.0, 0
    r = np.random.default_rng(3)
    while t < end:
        c = chord(m['root'], m['scale'], m['prog'][b % len(m['prog'])])
        if m['pad']: [add(buf, tone(midi(n - 12), bar + 0.4, 'pad', 0.10), t) for n in c]
        add(buf, tone(midi(c[0] - 24), bar * 0.9, 'bass', 0.22), t)
        steps = 8 if m['bpm'] > 90 else 4
        for k in range(steps):
            tt = t + k * bar / steps
            if tt >= end: break
            n = c[[0, 1, 2, 1][k % 4]] + (12 if k >= steps // 2 and m['arp'] != 'piano' else 0)
            add(buf, tone(midi(n), 0.6, m['arp'], 0.16 if m['arp'] != 'piano' else 0.12), tt)
            if m['perc'] and k % 2 == 1:
                hn = int(0.04 * SR); add(buf, r.standard_normal(hn) * np.exp(-np.arange(hn) / SR * 90) * 0.05, tt)
            if m['perc'] and k % (steps // 2) == 0:
                kn = int(0.18 * SR); kt = np.arange(kn) / SR; add(buf, np.sin(2 * np.pi * (50 + 80 * np.exp(-kt * 30)) * kt) * np.exp(-kt * 18) * 0.25, tt)
        if b % 2 == 1:  # little melody every other bar
            for k in range(3):
                tt = t + k * beat * (1.5 if k else 1)
                if tt < end: add(buf, tone(midi(c[r.integers(0, 3)] + 12), 1.2, m['lead'], 0.09), tt)
        t += bar; b += 1
    if stop_at:  # tail: fade the last notes, then a low drone
        i = int(stop_at * SR); fade = int(0.08 * SR)
        buf[i:i + fade] *= np.linspace(1, 0, fade); buf[i + fade:] = 0
        dn = len(buf) - i; dt = np.arange(dn) / SR
        drone = (np.sin(2 * np.pi * midi(m['root'] - 24) * dt) + 0.4 * np.sin(2 * np.pi * midi(m['root'] - 17) * dt)) * np.minimum(1, dt / 1.5) * 0.12
        buf[i:] += drone
    buf = reverb(buf, 1.8, 0.3)[:int(dur * SR)]
    fo = int(1.2 * SR); buf[-fo:] *= np.linspace(1, 0, fo)
    return buf


def place(x, off_s, total_s):
    L = int(total_s * SR); o = int(off_s * SR); y = np.zeros(L)
    n = max(0, min(len(x), L - o)); y[o:o + n] = x[:n]; return y


def sfx(kind):
    n = lambda d: np.arange(int(d * SR)) / SR
    if kind == 'pop': t = n(0.12); return np.sin(2 * np.pi * (400 + 900 * t / 0.12) * t) * np.exp(-t * 40)
    if kind in ('whoosh', 'swoosh_up', 'splash', 'crash'): return np.zeros(10)  # noise effects: silent (user's rule, 2026-12-23)
    if kind == 'ding': return tone(midi(84), 1.2, 'bell', 0.8)
    if kind == 'chime': return sum(place(tone(midi(m), 1.0, 'bell', 0.5), i * 0.08, 1.4) for i, m in enumerate([79, 83, 86, 91]))
    if kind == 'thud': t = n(0.35); return np.sin(2 * np.pi * (60 + 60 * np.exp(-t * 20)) * t) * np.exp(-t * 12) + rng.standard_normal(len(t)) * np.exp(-t * 40) * 0.2
    if kind == 'click': t = n(0.12); x = np.zeros(len(t)); x[:200] = rng.standard_normal(200) * np.exp(-np.arange(200) / 30); x[2400:2600] += rng.standard_normal(200) * np.exp(-np.arange(200) / 30) * 0.8; return x
    if kind == 'creak': t = n(0.9); return np.sign(np.sin(2 * np.pi * (180 + 60 * np.sin(t * 9)) * t)) * 0.15 * np.sin(np.pi * t / 0.9)
    if kind == 'magic': return sum(place(tone(midi(m), 0.6, 'bell', 0.35), i * 0.05, 1.2) for i, m in enumerate([84, 88, 91, 96, 100, 103]))
    if kind == 'boing': t = n(0.5); return np.sin(2 * np.pi * (200 + 120 * np.sin(t * 40) * np.exp(-t * 4)) * t) * np.exp(-t * 6)
    if kind == 'sting': return sum(tone(midi(m), 1.6, 'piano', 0.5) for m in [57, 64, 68])  # no low hum
    if kind == 'bell': return tone(midi(55), 3.0, 'bell', 1.0)
    if kind == 'tick': t = n(0.05); return np.sin(2 * np.pi * 2000 * t) * np.exp(-t * 120)
    if kind == 'heartbeat': b = np.sin(2 * np.pi * 55 * n(0.15)) * np.exp(-n(0.15) * 25); return place(b, 0, 0.9) + place(b, 0.25, 0.9) * 0.7
    if kind == 'boom': t = n(1.6); return 1.5 * np.sin(2 * np.pi * (38 * t + 2.2 * (1 - np.exp(-t * 14)))) * np.exp(-t * 3.2) + 0.5 * np.sin(2 * np.pi * 95 * t) * np.exp(-t * 16)  # something huge lands
    if kind == 'rumble': t = n(2.6); return (np.sin(2 * np.pi * 47 * t + 3 * np.sin(2 * np.pi * 5.3 * t)) + 0.6 * np.sin(2 * np.pi * 71 * t + 2 * np.sin(2 * np.pi * 7.1 * t))) * 0.5 * np.sin(np.pi * t / 2.6) ** 1.5  # stone grinding, no hiss
    if kind == 'plates': return sum(place(np.sin(2 * np.pi * f * n(0.5)) * np.exp(-n(0.5) * 16) * 0.45, d, 1.1) for f, d in [(2350, 0), (3120, 0.07), (2710, 0.13), (3480, 0.24), (2050, 0.3), (2930, 0.42)])
    if kind == 'drip': t = n(0.22); return np.sin(2 * np.pi * (620 * t + 1500 * t * t)) * np.exp(-t * 22) * 0.9
    return np.zeros(10)


def gated_rms(x, thresh_db=-40):
    win = int(0.05 * SR); n = len(x) // win
    if n == 0: return np.sqrt(np.mean(x ** 2)) + 1e-9
    r = np.sqrt(np.mean(x[:n * win].reshape(n, win) ** 2, axis=1))
    peak = r.max(); g = r[r > peak * 10 ** (thresh_db / 20)]
    return np.sqrt(np.mean(g ** 2)) + 1e-9


def main():
    storyP, wordsP, videoP, voiceP, outP = sys.argv[1:6]
    story = json.load(open(storyP, encoding='utf-8'))
    wd = json.load(open(wordsP, encoding='utf-8')); words = wd['words'] if isinstance(wd, dict) else wd
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', videoP], capture_output=True, text=True).stdout.strip())
    if dur > 77.0 and not story.get('wide'): sys.exit(f'STOP: video is {dur:.1f} s, the limit is 77 s (1 min 17). Shorten the script and redo the voice.')
    voice = load_audio(voiceP)
    total = int(dur * SR)
    v = np.zeros(total); v[:min(total, len(voice))] = voice[:total]
    mus_cfg = story.get('music', {})
    mood = mus_cfg.get('mood', 'whimsical')
    stop_w = mus_cfg.get('stop_at_word')
    stop_t = words[stop_w]['s'] - 0.05 if stop_w is not None and stop_w < len(words) else None
    if mus_cfg.get('synth'):
        mbed = music(dur, mood, stop_t) if mood != 'none' else np.zeros(total)
    else:
        mbed = load_audio(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'audio', 'fond.mp3')).copy()
        if total > len(mbed):  # long video: the same track again and again, joined by a 2 s crossfade
            x = 2 * SR; one = mbed[:len(mbed) - SR // 2]; r = np.linspace(0, 1, x); loop = one.copy()
            while len(loop) < total: loop = np.concatenate([loop[:-x], loop[-x:] * np.sqrt(1 - r) + one[:x] * np.sqrt(r), one[x:]])
            mbed = loop
        mbed = mbed[:total]
        fo = min(int(0.8 * SR), len(mbed)); mbed[-fo:] *= np.linspace(1, 0, fo)
    mbed = np.pad(mbed, (0, max(0, total - len(mbed))))[:total]
    for t0, t1, g in mus_cfg.get('duck', []):  # a held breath: the background almost stops between t0 and t1 (seconds)
        tt = np.arange(total) / SR; mbed *= 1 - (1 - g) * np.clip(np.minimum((tt - t0) / 0.12, (t1 - tt) / 0.12 + 1), 0, 1)
    fx = np.zeros(total)
    for shot in story['shots']:
        for e in shot.get('sfx', []):
            at = words[e['w']]['s'] if 'w' in e and e['w'] < len(words) else e.get('t', 0)
            add(fx, sfx(e['kind']) * e.get('gain', 1.0), max(0, at + e.get('offset', 0)))
    vr = gated_rms(v)
    f = voice[:len(voice) // 960 * 960].reshape(-1, 960); r = 20 * np.log10(np.sqrt((f ** 2).mean(1)) + 1e-9); r = r[r > -100]
    if np.percentile(r, 5) - np.percentile(r, 90) > -35: sys.exit('STOP: there is hiss behind the voice. Run: deep-filter -D -o clean <voice 48 kHz wav>, then use the clean file.')
    level = mus_cfg.get('level', 0.3 if not mus_cfg.get('synth') else 0.5)
    if np.abs(mbed).max() > 0: mbed *= level * vr / gated_rms(mbed, -30)
    if np.abs(fx).max() > 0:
        fx *= min(level * vr / gated_rms(fx, -30), 0.7 * np.abs(v).max() / np.abs(fx).max())
    mix = v + mbed + fx
    # one linear gain to ~-14 LUFS (approx via gated RMS of the mix), then soft peak limit at -1 dBFS
    target = 10 ** (-14 / 20) * 0.72
    mix *= target / gated_rms(mix)
    ceil = 10 ** (-2 / 20)
    over = np.abs(mix) > ceil * 0.8
    mix = np.where(over, np.sign(mix) * (ceil * 0.8 + (ceil * 0.2) * np.tanh((np.abs(mix) - ceil * 0.8) / (ceil * 0.2))), mix)
    print(f"voice gated RMS {20*np.log10(vr):.1f} dBFS | music {20*np.log10(gated_rms(mbed,-30)/vr) if mbed.any() else -99:.1f} dB vs voice | sfx events {sum(len(s.get('sfx',[])) for s in story['shots'])}")
    tmp = tempfile.mkdtemp(); wav = os.path.join(tmp, 'mix.wav'); write_wav(wav, mix)
    # measure loudness (EBU R128), then one linear gain to -14 LUFS and a -3 dBFS peak limiter
    # (headroom for AAC overshoot: decoded peaks stay under about -1 dBFS)
    import json as _json, re as _re
    m = subprocess.run(['ffmpeg', '-hide_banner', '-i', wav, '-af', 'lowpass=f=15500,loudnorm=I=-14:TP=-2.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    j = _json.loads(_re.findall(r'\{[^{}]*\}', m)[-1])
    gain = -14.0 - float(j['input_i'])
    ln = f"lowpass=f=15500,volume={gain:.2f}dB,alimiter=limit=0.708:attack=2:release=80:level=0,aresample=48000"
    os.makedirs(os.path.dirname(os.path.abspath(outP)), exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', videoP, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', ln, '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-shortest', outP], check=True)
    print(f"loudness in {j['input_i']} LUFS, true peak {j['input_tp']} dBTP -> gain {gain:+.2f} dB to -14 LUFS, limiter -3 dBFS")
    print('final ->', outP)


if __name__ == '__main__':
    main()
