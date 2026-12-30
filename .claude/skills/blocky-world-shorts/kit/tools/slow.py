#!/usr/bin/env python3
"""slow.py <shorts/film-name-i> : slows the voice of one chapter so that the WHOLE film passes 8 minutes (mid-roll ads). Same factor for every chapter of a film, computed from the scripts.
Run once, after breathe.py (work/slow.ok = done). Voice: about 4 words/s; never below 0.84 (= 3.4 words/s, still lively)."""
import glob, json, os, re, subprocess, sys
d = os.path.abspath(sys.argv[1]); base = re.sub(r'-\d+$', '', d); GOAL = 492
if os.path.exists(d + '/work/slow.ok'): sys.exit()
W = S = 0
for f in glob.glob(base + '-[0-9]*/script.txt'):
    if re.sub(r'-\d+$', '', os.path.dirname(f)) != base: continue
    t = open(f).read(); W += len(t.split()); S += len(re.findall(r'[.?!]["”]?(?:\s|$)', t))
est = W / 4.0 + S * .31; f = max(.84, min(1, est / GOAL))
if f < .985:
    v, wj = d + '/voice.mp3', d + '/work/words.json'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', v, '-af', f'atempo={f:.4f}', '-b:a', '256k', v + '.tmp.mp3'], check=True)
    w = json.load(open(wj)); L = w['words'] if isinstance(w, dict) else w
    for x in L: x['s'] /= f; x['e'] /= f
    if isinstance(w, dict) and 'duration' in w: w['duration'] = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v + '.tmp.mp3'], capture_output=True, text=True).stdout)
    json.dump(w, open(wj + '.tmp', 'w')); os.replace(wj + '.tmp', wj); os.replace(v + '.tmp.mp3', v)
open(d + '/work/slow.ok', 'w').write(f'{f:.4f}\n'); print(f'film: about {est:.0f} s -> speed {f:.3f}')
