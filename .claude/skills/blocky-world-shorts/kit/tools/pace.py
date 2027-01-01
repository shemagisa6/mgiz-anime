#!/usr/bin/env python3
"""pace.py voice.mp3 work/words.json : slows the voice of a Short with few words (never below 0.86) so that it lasts about 1 minute once breathe.py has added its silences.
Does nothing to a voice that is long enough. Same method as slow.py (films)."""
import json, os, subprocess, sys
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
v, wj = sys.argv[1:3]; raw = json.load(open(wj)); W = raw['words'] if isinstance(raw, dict) else raw; d = dur(v)
ends = sum(W[i]['w'].rstrip('"”»')[-1:] in tuple('.?!…:') for i in range(len(W) - 1))
f = max(.86, min(1, d / max(1, 61 - .28 * ends)))
if f > .985: print(f'pace: {d:.1f} s, nothing to do'); sys.exit()
t = v + '.pace.mp3'; subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', v, '-af', f'atempo={f:.4f}', '-b:a', '256k', t], check=True)
for x in W: x['s'] = round(x['s'] / f, 3); x['e'] = round(x['e'] / f, 3)
if isinstance(raw, dict) and 'duration' in raw: raw['duration'] = dur(t)
json.dump(raw, open(wj + '.tmp', 'w'), ensure_ascii=False); os.replace(wj + '.tmp', wj); os.replace(t, v); print(f'pace: {d:.1f} s x {f:.3f} -> {d / f:.1f} s')
