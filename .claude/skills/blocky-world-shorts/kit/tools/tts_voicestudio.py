#!/usr/bin/env python3
"""French voiceover with VoiceStudio (VoxCPM2): free, no credits. THE voice of the series: « Conteur ».

  python3 tts_voicestudio.py script.txt voice.mp3 [--seed 7] [--gap 0.25] [--tries 4]

Always speaks with voices/conteur_ref.wav, the voice the user chose on 2026-12-23 (designed from a
description, not a real person). Install once: bash setup_voicestudio.sh. About 3-4 s of CPU per second of voice.

Tags in the script only make pauses, or a softer volume for [whispers]; write the emotion into the words.
Whisper re-listens to each passage; a bad take is regenerated with another seed and the best one is kept.
Passages still under 0.85 are listed as CHECK: rewrite them with simpler words and redo.
The audio carries VoiceStudio's inaudible AudioSeal AI watermark.
"""
import os, sys
PY = "/opt/voicestudio/app/.venv/bin/python"
HERE = os.path.dirname(os.path.abspath(__file__))
if not os.path.exists(PY) or not __import__("shutil").which("deep-filter"): sys.exit(f"VoiceStudio not installed: run  bash {HERE}/setup_voicestudio.sh")
if os.path.realpath(sys.prefix) != os.path.realpath("/opt/voicestudio/app/.venv"): os.execv(PY, [PY] + sys.argv)

import argparse, io, json, re, shutil, subprocess, tempfile, urllib.request
from difflib import SequenceMatcher
import numpy as np, soundfile as sf

ap = argparse.ArgumentParser()
ap.add_argument("script"); ap.add_argument("out")
ap.add_argument("--seed", type=int, default=7)
ap.add_argument("--gap", type=float, default=0.25, help="silence between passages (s)")
ap.add_argument("--tries", type=int, default=4)
ap.add_argument("--lang", default="fr", choices=["fr", "en"], help="language spoken (same Conteur voice)")
a = ap.parse_args()

API = "http://127.0.0.1:3900"
NAME = "Conteur (net)"  # reference cleaned on 2026-12-23: no fan noise
REF = os.path.join(HERE, "..", "voices", "conteur_ref.wav")
REF_TEXT = ("Dans ce monde, chaque maison a une porte interdite. Personne ne sait ce qu'il y a derrière. "
            "Hier soir, la mienne s'est ouverte toute seule. Et de l'autre côté, quelqu'un m'attendait.")
subprocess.run(["voicestudio", "up"], check=True, stdout=subprocess.DEVNULL)

if a.lang == "en":  # English narrator (user, 2026-12-25: a real US voice, not Conteur's French accent); designed from a description, not a real person
    NAME, REF = "Narrator US", os.path.join(HERE, "..", "voices", "narrator_us_ref.wav")
    REF_TEXT = open(REF[:-4] + ".txt", encoding="utf-8").read().strip()

def profile():
    r = json.load(urllib.request.urlopen(API + "/profiles"))
    for p in (r if isinstance(r, list) else r.get("profiles", [])):
        if p["name"] == NAME: return p["id"]
    r = subprocess.run(["curl", "-fsS", API + "/profiles", "--form-string", "name=" + NAME, "-F", f"ref_audio=@{REF}",
                        "--form-string", "language=" + a.lang, "--form-string", "ref_text=" + REF_TEXT],
                       check=True, capture_output=True, text=True)
    return json.loads(r.stdout)["id"]
VOICE = profile()

def gen(text, seed):
    body = {"model": "voxcpm2", "voice": VOICE, "language": a.lang, "input": text, "response_format": "wav", "seed": seed}
    q = urllib.request.Request(API + "/v1/audio/speech", json.dumps(body).encode(), {"content-type": "application/json"})
    x, sr = sf.read(io.BytesIO(urllib.request.urlopen(q, timeout=1800).read()), dtype="float32")
    if x.ndim > 1: x = x.mean(1)
    nz = np.where(np.abs(x) > 0.006)[0]
    if len(nz): x = x[max(0, nz[0] - int(.05 * sr)): nz[-1] + int(.08 * sr)]
    return x, sr

from faster_whisper import WhisperModel
asr = WhisperModel("/opt/voicestudio/models/whisper-small", device="cpu", compute_type="int8")
NUM = ("zéro un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix-sept dix-huit dix-neuf vingt" if a.lang == "fr" else
       "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty").split()
TENS = "twenty thirty forty fifty sixty seventy eighty ninety".split()
def spell(n):  # English number in words (Whisper writes « 99 », the script says « ninety-nine »)
    if n <= 20: return NUM[n]
    if n < 100: return TENS[n // 10 - 2] + (NUM[n % 10] if n % 10 else "")
    if n < 1000: return NUM[n // 100] + "hundred" + (spell(n % 100) if n % 100 else "")
    return spell(n // 1000) + "thousand" + (spell(n % 1000) if n % 1000 else "")
def norm(t, clock=False):  # clock: read « 1159 » as a time or a year, « eleven fifty-nine »
    if a.lang == "en":
        if clock: t = re.sub(r"\b(\d{1,2})(\d{2})\b", r"\1 \2", t)
        t = re.sub(r"(\d),(\d{3})\b", r"\1\2", t).replace("%", " percent")
        t = re.sub(r"\$(\d+)", r"\1 dollars", t)
        t = re.sub(r"\d{1,6}", lambda m: spell(int(m[0])), t)
    if a.lang == "fr": t = re.sub(r"\b(\d{1,2}) ?h\b", r"\1 heures", t)      # Whisper writes « 7h »
    t = re.sub(r"\b(\d{1,2})\b", lambda m: NUM[int(m[1])] if int(m[1]) <= 20 else m[1], t.lower())
    return re.sub(r"[^a-zàâäçéèêëîïôöûùüÿœæ]", "", t.replace("œ", "oe"))

PAUSE = {"short pause": .4, "pause": .7, "long pause": 1.1, "sighs": .4, "chuckles": .3, "laughs": .3}
scores, SR = [], 48000
def synth(text):
    global SR
    want, best, bs = len(text) / 15.0, None, -1
    for k in range(a.tries):
        x, SR = gen(text, a.seed + 1000 * k)
        tmp = tempfile.mktemp(suffix=".wav"); sf.write(tmp, x, SR)
        h = " ".join(s.text for s in asr.transcribe(tmp, language=a.lang, condition_on_previous_text=False)[0]); os.remove(tmp)
        s = max(SequenceMatcher(None, norm(text), norm(h, c), autojunk=False).ratio() for c in (False, True))
        if not .5 * want - .3 <= len(x) / SR <= 1.7 * want + .8: s -= .3
        if s > bs: best, bs = x, s
        if s >= .92: break
        print(f"  retry {k + 1} (score {s:.2f}): heard « {h.strip()} »", flush=True)
    scores.append((bs, text))
    r = np.sqrt(np.mean(best ** 2))                       # same loudness for every passage
    return best * min(.08 / max(r, 1e-6), .95 / np.abs(best).max())

def passages(text, limit=170):
    """Group sentences: natural flow, but short enough to check."""
    out = []
    for s in (t.strip() for t in re.findall(r"[^.!?…]+(?:[.!?…]+|$)", text) if re.search(r"\w", t)):
        if out and len(out[-1]) + len(s) < limit: out[-1] += " " + s
        else: out.append(s)
    return out

clean = lambda t: re.sub(r"\s+", " ", re.sub(r'[«»"]', "", t).replace("’", "'")).strip()
jobs = []
for line in filter(str.strip, open(a.script, encoding="utf-8")):
    vol = 1.0
    for tok in re.split(r"(\[[^\]]+\])", line):
        if tok.startswith("["):
            tag = tok[1:-1].strip().lower()
            if tag in PAUSE: jobs.append(PAUSE[tag])
            elif tag.startswith("whisper"): vol = .65
            else: vol = 1.0
        else: jobs += [(p, vol) for p in passages(clean(tok))]
total, n, out = sum(isinstance(j, tuple) for j in jobs), 0, []
for j in jobs:
    if isinstance(j, tuple):
        n += 1; print(f"[{n}/{total}] {j[0][:70]}", flush=True)
        out += [synth(j[0]) * j[1], np.zeros(int(SR * a.gap), "float32")]
    else: out.append(np.zeros(int(SR * j), "float32"))
x = np.concatenate(out); x = x / np.abs(x).max() * .89
# clean the voice: the user wants no hiss / fan noise behind it
d = tempfile.mkdtemp(); tmp = os.path.join(d, "voice.wav"); sf.write(tmp, x, SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-ar", "48000", os.path.join(d, "v48.wav")], check=True)
subprocess.run(["deep-filter", "-D", "-o", os.path.join(d, "clean"), os.path.join(d, "v48.wav")], check=True, stdout=subprocess.DEVNULL)
tmp = os.path.join(d, "clean", "v48.wav"); y, ys = sf.read(tmp, dtype="float32")
fr = y[: len(y) // 960 * 960].reshape(-1, 960); rms = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
noise = np.percentile(rms[rms > -100], 5) - np.percentile(rms, 90) if (rms > -100).any() else -99
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "highpass=f=70,acompressor=threshold=-20dB:ratio=2:attack=8:release=120,aresample=44100",
                "-ac", "1", "-c:a", "libmp3lame", "-b:a", "192k", a.out], check=True)
shutil.rmtree(d)
dur = len(x) / SR
print(f"{a.out}: {dur:.1f} s (VoiceStudio, {NAME}); {sum(s >= .85 for s, _ in scores)}/{len(scores)} passages heard right, mean {np.mean([s for s, _ in scores]):.2f}")
print(f"background noise: {noise:.0f} dB under the voice")
if noise > -35: print("WARNING: hiss behind the voice - do not use this file")
for s, t in scores:
    if s < .85: print(f"  CHECK {s:.2f}: {t}  -> rewrite with simpler words and redo")
# French: tighten.py then removes about 14 % of silence. English (faster voice, 3.75 words/s): almost nothing to cut, breathe.py adds pauses up to 61 s
k, lo, hi = (.86, 71, 86) if a.lang == "fr" else (.95, 50, 79)
if dur < lo: print(f"WARNING: probably too short (~{dur * k:.0f} s once tightened, aim for 61-74 s): lengthen the script")
if dur > hi: print(f"WARNING: probably too long (~{dur * k:.0f} s once tightened; the video must stay under 77 s): shorten the script")
