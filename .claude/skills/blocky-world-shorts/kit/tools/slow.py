#!/usr/bin/env python3
"""slow.py <shorts/film-name> <chapters> : once ALL the voices of a film are ready, slows them (same factor everywhere) so that the film passes 8 minutes (mid-roll ads).
Real durations, so it is exact. Never below 0.80 (about 3.4 words/s, still lively). Skips rendered chapters. work/slow.ok = done (total factor)."""
import json, os, subprocess, sys
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
def apply(d, f):
    v, wj, t = d + '/voice.mp3', d + '/work/words.json', d + '/voice.tmp.mp3'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', v, '-af', f'atempo={f:.4f}', '-b:a', '256k', t], check=True)
    w = json.load(open(wj)); L = w['words'] if isinstance(w, dict) else w
    for x in L: x['s'] /= f; x['e'] /= f
    if isinstance(w, dict) and 'duration' in w: w['duration'] = dur(t)
    json.dump(w, open(wj + '.tmp', 'w')); os.replace(wj + '.tmp', wj); os.replace(t, v)
if len(sys.argv) == 2: apply(os.path.abspath(sys.argv[1]), .9049); sys.exit()
base, n, GOAL = os.path.abspath(sys.argv[1]), int(sys.argv[2]), 488
D = [f'{base}-{i}' for i in range(1, n + 1)]; T = {d: dur(d + '/voice.mp3') for d in D}
free = [d for d in D if not os.path.exists(d + '/work/video.ok')]; fixed = sum(T[d] for d in D if d not in free); tot = sum(T[d] for d in free)
if not free or os.path.exists(base + '-1/work/slow.film'): sys.exit()
f = max(.80, min(1, tot / max(1, GOAL - fixed)))
if f < .99:
    for d in free: apply(d, f)
open(base + '-1/work/slow.film', 'w').write(f'{f:.4f}\n'); print(f'film: {fixed + tot:.0f} s -> speed {f:.3f} -> {fixed + tot / f:.0f} s')
