#!/usr/bin/env python3
"""Free, offline, expressive French voiceover with Chatterbox Multilingual V3 (Resemble AI, MIT).

  python3 tts_chatterbox.py script.txt voice.mp3 [--ref voice_ref.wav] [--exaggeration 0.5]
                            [--cfg 0.5] [--seed 7] [--gap 0.28]

Much more natural than Piper (real intonation, emotion), no credits, no limit, but slower:
about 4x real time on a 4-core CPU (a 1:40 voice takes ~7-8 min). Uses a GPU if there is one.
It clones the voice of a 10-20 s reference clip (--ref). Default: voices/narrateur_ref.wav, the
series narrator since 2026-12-19 (young, energetic, fast TikTok storyteller; a NEW voice designed
in the user's ElevenLabs account, « Dans ce monde - Narrateur »). voices/tom_ref.wav = the old Tom.
The reference must be French, otherwise the accent leaks in.

Install once: bash setup_chatterbox.sh (venv in ~/chatterbox-venv; this script re-launches
itself inside it). Weights come from huggingface.co (ResembleAI/chatterbox, ~3 GB).

Same tags as the ElevenLabs / Piper scripts; a tag lasts until the end of its line:
  [whispers]      calmer + quieter          [dramatically]  more emotion, slower
  [nervous] [excited]  more emotion          [sad]  calmer, slower
  [mischievously] [warmly]  a bit more emotion
  [sighs] [chuckles] [short pause]  short pause   [pause] [long pause]  long pause
Each sentence is generated on its own (fewer hallucinations), then Whisper re-listens to it:
if it does not match the text (slurred, skipped or repeated words) it is regenerated with
another seed (up to --tries), and the best take is kept. Sentences still below 0.85 are
listed at the end: rewrite them with simpler words and redo.
Every Chatterbox file carries Resemble's inaudible Perth watermark.
"""
import os, sys

os.environ.setdefault("HF_HUB_DISABLE_XET", "1")      # Xet CDN is often blocked; plain HTTPS works
os.environ.setdefault("TQDM_DISABLE", "1")
VENV = os.path.expanduser(os.environ.get("CHATTERBOX_VENV", "~/chatterbox-venv"))
try:
    import chatterbox  # noqa: F401
except ImportError:
    py = os.path.join(VENV, "bin", "python")
    if os.path.exists(py) and os.path.realpath(sys.prefix) != os.path.realpath(VENV):
        os.execv(py, [py] + sys.argv)
    sys.exit(f"chatterbox not installed: run  bash {os.path.dirname(os.path.abspath(__file__))}/setup_chatterbox.sh")

import argparse, re, subprocess, tempfile, wave, warnings, logging
warnings.filterwarnings("ignore")
logging.disable(logging.WARNING)
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("script"); ap.add_argument("out")
ap.add_argument("--ref", default=os.path.join(HERE, "..", "voices", "narrateur_ref.wav"),
                help="10-20 s clean French clip of the voice to clone ('none' = Chatterbox's built-in voice)")
ap.add_argument("--exaggeration", type=float, default=0.5, help="emotion 0.25-1.0 (0.5 = neutral narrator)")
ap.add_argument("--cfg", type=float, default=0.5, help="pace/guidance 0.2-0.8 (lower = slower, more deliberate)")
ap.add_argument("--temperature", type=float, default=0.5, help="0.5 = clearest French (0.8 = Chatterbox default, more slurred words)")
ap.add_argument("--check", default="small", help="Whisper model that re-listens to every sentence ('none' = no check)")
ap.add_argument("--tries", type=int, default=4, help="max generations per sentence when the check fails")
ap.add_argument("--seed", type=int, default=7)
ap.add_argument("--gap", type=float, default=0.28, help="silence between sentences (s)")
ap.add_argument("--model", default="v3", help="multilingual T3 checkpoint: v3 (default) or v2")
a = ap.parse_args()

import torch
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

dev = "cuda" if torch.cuda.is_available() else ("mps" if torch.backends.mps.is_available() else "cpu")
if dev == "cpu": torch.set_num_threads(os.cpu_count() or 4)
model = ChatterboxMultilingualTTS.from_pretrained(device=dev, t3_model=a.model)
sr = model.sr
ref = None if a.ref.lower() == "none" else os.path.abspath(a.ref)
if ref and not os.path.exists(ref): sys.exit(f"reference clip not found: {ref}")

# tag -> (exaggeration, cfg, volume) ; None = keep current
STYLE = {"whispers": (0.3, 0.5, 0.6), "whispering": (0.3, 0.5, 0.6), "dramatically": (0.75, 0.3, 1.0),
         "nervous": (0.8, 0.4, 1.0), "nervously": (0.8, 0.4, 1.0), "excited": (0.85, 0.4, 1.0),
         "sad": (0.4, 0.35, 0.9), "mischievously": (0.65, 0.45, 1.0), "warmly": (0.6, 0.45, 1.0)}
PAUSE = {"short pause": 0.45, "pause": 0.8, "long pause": 1.2, "sighs": 0.45, "chuckles": 0.35, "laughs": 0.4}

def silence(s): return np.zeros(int(sr * s), np.float32)

def gen(text, exa, cfg, seed):
    torch.manual_seed(seed)
    with torch.inference_mode():
        w = model.generate(text, language_id="fr", audio_prompt_path=ref, exaggeration=exa,
                           cfg_weight=cfg, temperature=a.temperature)
    x = w.squeeze().cpu().numpy().astype(np.float32)
    nz = np.where(np.abs(x) > 0.006)[0]
    if len(nz): x = x[max(0, nz[0] - int(0.05 * sr)): nz[-1] + int(0.08 * sr)]
    return x

asr = None
if a.check.lower() != "none":
    try:
        import whisper, librosa
        asr = whisper.load_model(a.check, device="cpu")
    except ImportError:
        print("no whisper in the venv: sentence check off (pip install openai-whisper in it)")

NUM = "zéro un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix-sept dix-huit dix-neuf vingt".split()
def norm(t):
    t = re.sub(r"\b(\d{1,2})\b", lambda m: NUM[int(m.group(1))] if int(m.group(1)) <= 20 else m.group(1), t)
    t = re.sub(r"[^a-zàâäçéèêëîïôöûùüÿœæ]", "", t.lower().replace("œ", "oe"))
    return t

def heard(x):
    """0-1 similarity between the text and what Whisper hears (letters only, so 'l'averse' = 'la verse')."""
    y = librosa.resample(x, orig_sr=sr, target_sr=16000).astype(np.float32)
    r = asr.transcribe(y, language="fr", fp16=False, temperature=0, condition_on_previous_text=False)
    return r["text"].strip()

def expected(text):  # French narration ~14 characters per second
    return len(re.sub(r"\s+", " ", text)) / 14.0

from difflib import SequenceMatcher
scores = []
def synth(text, exa, cfg, vol):
    want, best, bscore = expected(text), None, -1
    for k in range(a.tries):
        x = gen(text, exa, cfg, a.seed + 1000 * k + len(text))
        d = len(x) / sr
        ok_len = 0.55 * want - 0.3 <= d <= 1.6 * want + 0.6
        score = 1.0 if ok_len else 0.5
        if asr is not None:
            h = heard(x)
            score = SequenceMatcher(None, norm(text), norm(h)).ratio() - (0 if ok_len else 0.3)
        if score > bscore: best, bscore = x, score
        if score >= 0.9: break
        print(f"  retry {k + 1} (score {score:.2f}, {d:.1f}s): heard « {h if asr else ''} »", flush=True)
    scores.append((bscore, text))
    return best * vol

SPLIT = r"[^.!?…]+(?:[.!?]+|…)?"
def chunks(text):
    """Sentences, with very short ones (< 4 words: « Tout. », « Sauf moi. ») glued to a neighbour:
    Chatterbox garbles one- or two-word inputs."""
    sents = [t.strip() for t in re.findall(SPLIT, text) if re.search(r"\w", t)]
    res, carry = [], ""
    for t in sents:
        t = (carry + " " + t).strip(); carry = ""
        if len(re.findall(r"\w+", t)) < 4: carry = t
        else: res.append(t)
    if carry:
        if res: res[-1] = res[-1] + " " + carry
        else: res.append(carry)
    return res

def clean(tok):
    return tok.replace("«", "").replace("»", "").replace('"', "").replace("’", "'").strip()

lines = [l.strip() for l in open(a.script, encoding="utf-8") if l.strip()]
total = sum(len(chunks(clean(t))) for l in lines for t in re.split(r"\[[^\]]+\]", l))
out, n = [], 0
for li, line in enumerate(lines):
    exa, cfg, vol = a.exaggeration, a.cfg, 1.0
    for tok in re.split(r"(\[[^\]]+\])", line):
        if not tok.strip(): continue
        if tok.startswith("["):
            tag = tok[1:-1].strip().lower()
            if tag in PAUSE: out.append(silence(PAUSE[tag]))
            if tag in STYLE: exa, cfg, vol = STYLE[tag]
            continue
        for sent in chunks(clean(tok)):
            n += 1
            print(f"[{n}/{total}] {sent[:70]}", flush=True)
            out.append(synth(sent, exa, cfg, vol))
            out.append(silence(0.5 if sent.endswith("…") else a.gap))
    out.append(silence(0.15 if li < len(lines) - 1 else 0.3))

x = np.concatenate(out)
x = x / max(1e-6, np.abs(x).max()) * 0.89
tmp = tempfile.mktemp(suffix=".wav")
with wave.open(tmp, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32767).astype(np.int16).tobytes())
af = ["highpass=f=70", "acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120", "aresample=44100"]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", ",".join(af), "-ac", "1", "-c:a", "libmp3lame", "-b:a", "192k", a.out], check=True)
os.remove(tmp)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.out], capture_output=True, text=True).stdout)
print(f"{a.out}: {dur:.1f} s (chatterbox {a.model}, ref {os.path.basename(ref) if ref else 'built-in'}, exaggeration {a.exaggeration}, cfg {a.cfg})")
if asr is not None:
    bad = [(sc, t) for sc, t in scores if sc < 0.85]
    print(f"check: {len(scores) - len(bad)}/{len(scores)} sentences heard right (mean {np.mean([sc for sc, _ in scores]):.2f})")
    for sc, t in bad: print(f"  CHECK {sc:.2f}: {t}  -> rewrite this sentence (simpler words) and redo")
if dur < 90: print("WARNING: under 1 min 30 - lengthen the script or lower --cfg to 0.4")
