#!/usr/bin/env python3
"""Puts chosen silences into a finished voice: pauses.py voice.mp3 work/words.json pauses.json   ([["last words of the sentence", seconds to add], ...], in order).
Run once, after voices.sh (keeps voice_before_pauses.mp3 / words_before_pauses.json and always starts from them)."""
import json, os, re, shutil, subprocess, sys
import numpy as np
v, wp, pp = sys.argv[1:4]; SR = 44100; v0, w0 = "voice_before_pauses.mp3", "work/words_before_pauses.json"
if not os.path.exists(v0): shutil.copy(v, v0); shutil.copy(wp, w0)
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", v0, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], check=True, capture_output=True).stdout, "float32").copy()
raw = json.load(open(w0)); W = raw["words"]; n = lambda t: re.sub(r"[^a-z0-9']", "", t.lower().replace("’", "'")); N = [n(w["w"]) for w in W]
at, cur = {}, 0
for ph, d in json.load(open(pp)):
    p = [n(q) for q in ph.split()]; i = next((i for i in range(cur, len(N)) if N[i:i + len(p)] == p), None)
    if i is None: sys.exit(f"not found: {ph}")
    cur = i + len(p); at[cur - 1] = d
out, pos, sh, f = [], 0, 0.0, int(.012 * SR); r = np.linspace(1, 0, f, dtype="float32")
for i, w in enumerate(W):
    e = w["e"]; nx = W[i + 1]["s"] if i + 1 < len(W) else e; w["s"], w["e"] = round(w["s"] + sh, 3), round(e + sh, 3)
    if i in at:
        a, b = int(e * SR), max(int(nx * SR), int(e * SR) + 1); k = int(.03 * SR); q = [np.sqrt((x[j:j + k] ** 2).mean()) for j in range(a, max(a + 1, b - k), k // 3)]; c = a + int(np.argmin(q)) * (k // 3) + k // 2 if b - a > k else (a + b) // 2  # quietest place between the two words
        s = x[pos:c].copy(); s[-f:] *= r; out += [s, np.zeros(int(at[i] * SR), "float32")]; x[c:c + f] *= r[::-1]; pos = c; sh += at[i]
out.append(x[pos:]); y = np.concatenate(out)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-i", "-", "-c:a", "libmp3lame", "-b:a", "192k", v + ".tmp.mp3"], input=y.tobytes(), check=True); os.replace(v + ".tmp.mp3", v)
json.dump(raw, open(wp, "w"), ensure_ascii=False); print(f"voice {len(x) / SR:.1f} -> {len(y) / SR:.1f} s")
