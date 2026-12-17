#!/usr/bin/env python3
"""Word timing for the voiceover.

  python3 align.py voice.mp3 --script script.txt --lang fr --out work/

Writes work/words.json ([{"w": word, "s": start, "e": end}], the spelling comes from the script
when given) and work/words.txt (numbered list with times, one sentence per line) to plan shots.
ElevenLabs audio tags in the script ([whispers], [laughs] ...) are ignored.
"""
import argparse, json, os, re, sys, difflib, unicodedata


def norm(w):
    w = unicodedata.normalize('NFKD', w.lower())
    w = ''.join(c for c in w if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", '', w)


def refine_starts(audio_path, words):
    """Whisper often starts a word early after a pause. Snap each start to where the voice actually begins."""
    import subprocess
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', audio_path, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.float32)
    hop = 160  # 10 ms
    n = len(x) // hop
    rms = np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, axis=1))
    voiced = rms[rms > rms.max() * 0.02]
    thr = (np.median(voiced) if len(voiced) else rms.max()) * 0.18
    for i, w in enumerate(words):
        a = int(w['s'] * 100); b = int(min(w['e'], w['s'] + 0.7) * 100)
        if a >= n: continue
        quiet = rms[max(0, a - 2):a + 3].mean() < thr
        if not quiet: continue
        k = a
        while k < min(b, n - 1) and rms[k] < thr: k += 1
        if k < b:
            ns = round(max(w['s'], k / 100 - 0.03), 3)
            if i > 0: ns = max(ns, words[i - 1]['s'] + 0.05)
            w['s'] = min(ns, w['e'] - 0.05) if w['e'] - ns > 0.05 else ns
    return words


def script_words(text):
    text = re.sub(r"\[[^\]]*\]", ' ', text)          # ElevenLabs audio tags
    text = text.replace('’', "'")
    return [w for w in re.split(r"\s+", text.strip()) if norm(w)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('audio'); ap.add_argument('--script'); ap.add_argument('--lang', default='fr')
    ap.add_argument('--model', default='small'); ap.add_argument('--out', default='work')
    ap.add_argument('--el', help='ElevenLabs words JSON ([{text,start,end}] from the speech result): exact timing, no Whisper')
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    script = open(a.script, encoding='utf-8').read() if a.script else None
    hw = []
    if a.el:
        data = json.load(open(a.el, encoding='utf-8'))
        if isinstance(data, dict): data = data.get('words', data.get('media', [{}])[0].get('words', []))
        res = {}
        for w in data:
            t = (w.get('text') or w.get('word') or '').strip()
            if not t or t.startswith('[') or t.endswith(']') or w.get('type', 'word') != 'word' or not norm(t):
                continue
            hw.append({'w': t, 's': round(float(w['start']), 3), 'e': round(float(w['end']), 3)})
    else:
        import whisper
        model = whisper.load_model(a.model)
        # no initial_prompt: it makes Whisper skip the words that match it
        res = model.transcribe(a.audio, language=a.lang, word_timestamps=True)
        for seg in res['segments']:
            for w in seg.get('words', []):
                t = w['word'].strip()
                if norm(t):
                    hw.append({'w': t, 's': round(w['start'], 3), 'e': round(w['end'], 3)})
        hw = refine_starts(a.audio, hw)
    if not hw:
        sys.exit('no words recognised')
    words = hw
    if script:
        sw = script_words(script)
        A = [norm(x) for x in sw]; B = [norm(x['w']) for x in hw]
        sm = difflib.SequenceMatcher(a=A, b=B, autojunk=False)
        times = [None] * len(sw)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == 'equal':
                for k in range(i2 - i1): times[i1 + k] = (hw[j1 + k]['s'], hw[j1 + k]['e'])
            elif tag == 'replace' and j2 > j1:
                s0, e0 = hw[j1]['s'], hw[j2 - 1]['e']; n = i2 - i1
                for k in range(n): times[i1 + k] = (s0 + (e0 - s0) * k / n, s0 + (e0 - s0) * (k + 1) / n)
        # fill gaps by interpolation
        i = 0
        while i < len(sw):
            if times[i] is not None:
                i += 1; continue
            j = i
            while j < len(sw) and times[j] is None: j += 1
            p = times[i - 1][1] if i > 0 else 0.0
            nx = times[j][0] if j < len(sw) else p + 0.35 * (j - i)
            step = max(0.08, (nx - p) / (j - i))
            for k in range(i, j): times[k] = (p + step * (k - i), p + step * (k - i + 1))
            i = j
        words = [{'w': w, 's': round(t[0], 3), 'e': round(t[1], 3)} for w, t in zip(sw, times)]
        matched = sum(1 for tag, i1, i2, *_ in sm.get_opcodes() if tag == 'equal' for _ in range(i2 - i1))
        print(f'script words {len(sw)}, heard {len(hw)}, matched {matched} ({100 * matched / max(1, len(sw)):.0f}%)')
    json.dump({'words': words, 'duration': res.get('duration') or words[-1]['e']}, open(os.path.join(a.out, 'words.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    lines, cur = [], []
    for i, w in enumerate(words):
        cur.append(f"{i}:{w['w']}")
        if re.search(r"[.!?…]$", w['w']) or i == len(words) - 1:
            lines.append(f"[{words[i - len(cur) + 1]['s']:6.2f}s] " + ' '.join(cur)); cur = []
    open(os.path.join(a.out, 'words.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print(f"{len(words)} words, voice ends at {words[-1]['e']:.2f}s -> {a.out}/words.json, words.txt")


if __name__ == '__main__':
    main()
