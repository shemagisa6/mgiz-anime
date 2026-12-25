#!/usr/bin/env python3
"""cut_words.py <i-j> [i-j ...] : run in shorts/<slug>. Removes word ranges (inclusive, 0-based) from voice.mp3 and work/words.json,
to bring a voice that is a little too long under the limit without making it again. Cut whole sentences, and remove them from script.txt too."""
import json, subprocess, sys
D = json.load(open('work/words.json')); w = D['words']
cuts = sorted(tuple(int(v) for v in a.split('-')) for a in sys.argv[1:])
spans = [(w[i]['s'] - 0.03, w[j + 1]['s'] - 0.03) for i, j in cuts]
drop = {k for i, j in cuts for k in range(i, j + 1)}
print('cut:', [' '.join(x['w'] for x in w[i:j + 1]) for i, j in cuts])
keep, a = [], 0.0
for s, e in spans: keep.append((a, s)); a = e
keep.append((a, None))
f = ''.join(f"[0:a]atrim=start={s:.3f}{'' if e is None else f':end={e:.3f}'},asetpts=PTS-STARTPTS{'' if n == 0 else ',afade=t=in:d=0.012'}[a{n}];" for n, (s, e) in enumerate(keep))
f += ''.join(f'[a{n}]' for n in range(len(keep))) + f'concat=n={len(keep)}:v=0:a=1[o]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'voice.mp3', '-filter_complex', f, '-map', '[o]', '-b:a', '192k', 'voice_cut.mp3'], check=True)
subprocess.run(['mv', 'voice_cut.mp3', 'voice.mp3'], check=True)
out = []
for k, x in enumerate(w):
    if k in drop: continue
    d = sum(e - s for s, e in spans if x['s'] >= e - 0.001)
    out.append({**x, 's': round(x['s'] - d, 3), 'e': round(x['e'] - d, 3)})
D['words'] = out; json.dump(D, open('work/words.json', 'w'), ensure_ascii=False, indent=1)
