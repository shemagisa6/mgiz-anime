#!/usr/bin/env python3
"""Free, offline French voiceover with Piper (no credits, no limit).

  python3 tts_local.py script.txt voice.mp3 [--voice ~/piper-voices/fr_FR-tom-medium.onnx]
                       [--speaker pierre] [--speed 1.0] [--pitch 0]

The script uses the same tags as the ElevenLabs version; Piper cannot act them,
so they become delivery changes and pauses:
  [whispers]      quieter + a little slower      [dramatically]  slower
  [nervous]       a little faster                 [mischievously], [warmly]  normal
  [sighs] [chuckles] [short pause]  short pause   [pause]  long pause
A tag lasts until the end of its line. « … » adds a suspense pause.
Voices (download once, see SKILL.md): fr_FR-tom-medium (male, default), fr_FR-upmc-medium
(speakers pierre / jessica), fr_FR-gilles-low, fr_FR-siwis-medium (female).
"""
import argparse, os, re, subprocess, sys, tempfile, wave
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("script"); ap.add_argument("out")
ap.add_argument("--voice", default=os.path.expanduser("~/piper-voices/fr_FR-tom-medium.onnx"))
ap.add_argument("--speaker", default=None, help="speaker name for multi-speaker voices (upmc: pierre, jessica)")
ap.add_argument("--speed", type=float, default=1.0, help=">1 slower (Piper length_scale)")
ap.add_argument("--pitch", type=float, default=0.0, help="semitones up (e.g. 1.5 for a younger narrator)")
ap.add_argument("--gap", type=float, default=0.28, help="silence between sentences (s)")
a = ap.parse_args()

import warnings; warnings.filterwarnings("ignore")
from piper import PiperVoice, SynthesisConfig

voice = PiperVoice.load(a.voice)
sr = voice.config.sample_rate
spk = None
if a.speaker is not None:
    m = voice.config.speaker_id_map or {}
    if a.speaker not in m: sys.exit(f"speaker {a.speaker!r} not in {list(m)}")
    spk = m[a.speaker]

STYLE = {"whispers": (0.55, 1.08), "whispering": (0.55, 1.08), "dramatically": (1.0, 1.12), "nervous": (1.0, 0.95),
         "nervously": (1.0, 0.95), "excited": (1.0, 0.93), "sad": (0.9, 1.1), "sighs": None, "chuckles": None}
PAUSE = {"short pause": 0.45, "pause": 0.8, "long pause": 1.2, "sighs": 0.45, "chuckles": 0.35, "laughs": 0.4}

def silence(s): return np.zeros(int(sr * s), np.float32)

def synth(text, vol, length):
    cfg = SynthesisConfig(speaker_id=spk, length_scale=a.speed * length, volume=1.0)
    parts = [np.frombuffer(c.audio_int16_bytes, np.int16).astype(np.float32) / 32768 for c in voice.synthesize(text, syn_config=cfg)]
    x = np.concatenate(parts) if parts else silence(0.1)
    # trim edge silence so our own gaps control the rhythm
    nz = np.where(np.abs(x) > 0.01)[0]
    if len(nz): x = x[max(0, nz[0] - int(0.02 * sr)): nz[-1] + int(0.06 * sr)]
    return x * vol

out = []
lines = [l.strip() for l in open(a.script, encoding="utf-8") if l.strip()]
for li, line in enumerate(lines):
    vol, length = 1.0, 1.0
    for tok in re.split(r"(\[[^\]]+\])", line):
        if not tok.strip(): continue
        if tok.startswith("["):
            tag = tok[1:-1].strip().lower()
            if tag in PAUSE: out.append(silence(PAUSE[tag]))
            st = STYLE.get(tag)
            if st: vol, length = st
            continue
        text = tok.replace("«", "").replace("»", "").replace('"', "").strip()
        # split into sentences; "…" gets a suspense pause
        for sent in re.findall(r"[^.!?…]+(?:[.!?]+|…)?", text):
            sent = sent.strip()
            if not re.search(r"\w", sent): continue
            susp = sent.endswith("…")
            out.append(synth(sent.rstrip("…") + ("." if susp else ""), vol, length))
            out.append(silence(0.5 if susp else a.gap))
    out.append(silence(0.15 if li < len(lines) - 1 else 0.3))

x = np.concatenate(out)
x = x / max(1e-6, np.abs(x).max()) * 0.89
tmp = tempfile.mktemp(suffix=".wav")
with wave.open(tmp, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32767).astype(np.int16).tobytes())
af = ["highpass=f=70", "acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120", "aresample=44100"]
if a.pitch:
    k = 2 ** (a.pitch / 12)
    af = [f"asetrate={sr}*{k:.5f}", f"atempo={1 / k:.5f}"] + af
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", ",".join(af), "-ac", "1", "-c:a", "libmp3lame", "-b:a", "192k", a.out], check=True)
os.remove(tmp)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.out], capture_output=True, text=True).stdout)
print(f"{a.out}: {dur:.1f} s ({os.path.basename(a.voice)}{' / ' + a.speaker if a.speaker else ''}, speed {a.speed}, pitch {a.pitch})")
if dur < 90: print("WARNING: under 1 min 30 - lengthen the script or use --speed 1.05")
