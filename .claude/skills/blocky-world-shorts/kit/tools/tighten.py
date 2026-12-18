#!/usr/bin/env python3
"""Resserre le rythme de la voix (méthode yt-edit : couper les silences par le MILIEU).

Usage : python3 tighten.py voice.mp3 work/words.json [--max 0.38] [--min-total 90]
- Toute pause entre deux mots plus longue que --max est ramenée à --max (on coupe au milieu,
  pour garder une respiration de chaque côté).
- Garde l'original : voice_raw_untight.mp3 et work/words_untight.json.
- Réécrit voice.mp3 et work/words.json avec les nouveaux temps (pas besoin de réaligner).
- Si la voix resserrée ferait moins de --min-total secondes, s'arrête sans rien changer
  (allonge le script plutôt que de passer sous 1 min 30).
"""
import argparse, json, shutil, subprocess, sys, os

ap = argparse.ArgumentParser()
ap.add_argument('voice'); ap.add_argument('words')
ap.add_argument('--max', type=float, default=0.38)
ap.add_argument('--min-total', type=float, default=90.0)
a = ap.parse_args()

raw = json.load(open(a.words))
words = raw['words'] if isinstance(raw, dict) else raw
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', a.voice]).decode())

# segments à garder : [début, fin] dans la voix d'origine
keep, cut_total = [], 0.0
start = 0.0
for i in range(len(words) - 1):
    g0, g1 = words[i]['e'], words[i + 1]['s']
    gap = g1 - g0
    if gap > a.max:
        extra = gap - a.max
        mid = (g0 + g1) / 2
        keep.append((start, mid - extra / 2))
        start = mid + extra / 2
        cut_total += extra
keep.append((start, dur))
new_dur = dur - cut_total
print(f'voix {dur:.1f} s -> {new_dur:.1f} s ({cut_total:.1f} s de silence en moins, {len(keep) - 1} coupes)')
if new_dur < a.min_total:
    print(f'STOP : {new_dur:.1f} s < {a.min_total} s. Allonge le script (~{int((a.min_total - new_dur) * 2.6) + 5} mots de plus) puis recommence.')
    sys.exit(2)

def shift(t):
    """nouveau temps d'un instant t de la voix d'origine"""
    acc = 0.0
    for s, e in keep:
        if t < s: return acc
        if t <= e: return acc + (t - s)
        acc += e - s
    return acc

base, ext = os.path.splitext(a.words)
shutil.copy(a.words, base + '_untight' + ext)
vbase, vext = os.path.splitext(a.voice)
raw_copy = vbase + '_raw_untight' + vext
shutil.copy(a.voice, raw_copy)

for w in words:
    w['s'], w['e'] = round(shift(w['s']), 3), round(shift(w['e']), 3)
json.dump(raw, open(a.words, 'w'), ensure_ascii=False, indent=1)

# 8 ms de fondu à chaque coupe pour éviter les clics
parts = []
for k, (s, e) in enumerate(keep):
    parts.append(f'[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.008,afade=t=out:st={max(0, e - s - 0.008):.3f}:d=0.008[a{k}]')
fc = ';'.join(parts) + ';' + ''.join(f'[a{k}]' for k in range(len(keep))) + f'concat=n={len(keep)}:v=0:a=1[out]'
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', raw_copy, '-filter_complex', fc, '-map', '[out]', '-c:a', 'libmp3lame', '-q:a', '2', a.voice])
print('->', a.voice, '+', a.words)
