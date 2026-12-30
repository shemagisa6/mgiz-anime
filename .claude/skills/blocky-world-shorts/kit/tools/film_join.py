#!/usr/bin/env python3
"""Joins the chapters of a long video: film_join.py <shorts/film-name> <chapters> <out.mp4>. One picture track, one voice, one storyboard, then finish.py for the sound."""
import json, os, subprocess, sys, wave
import numpy as np
base, n, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]; SR = 48000
T = os.path.join(base + '-1', 'work', 'film'); os.makedirs(T, exist_ok=True); os.makedirs(os.path.dirname(out), exist_ok=True)
words, shots, voice, lst, t, story, marks = [], [], [], [], 0.0, None, []
for i in range(1, n + 1):
    d = f'{base}-{i}'; s = json.load(open(d + '/story.json')); w = json.load(open(d + '/work/words.json')); w = w['words'] if isinstance(w, dict) else w
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=duration', '-of', 'csv=p=0', d + '/work/video.mp4'], capture_output=True, text=True).stdout.strip().strip(','))
    k = len(words); words += [dict(x, s=x['s'] + t, e=x['e'] + t) for x in w]
    for sh in s['shots']: shots.append(dict(w=sh['w'] + k, sfx=[dict(e, **({'w': e['w'] + k} if 'w' in e else {'t': e.get('t', 0) + t})) for e in sh.get('sfx', [])]))
    v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', d + '/voice.mp3', '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.int16)
    m = round((t + dur) * SR) - round(t * SR); voice.append(np.pad(v[:m], (0, max(0, m - len(v))))); marks.append(t); t += dur
    lst.append(f"file '{os.path.abspath(d)}/work/video.mp4'"); story = story or s
open(T + '/list.txt', 'w').write('\n'.join(lst)); json.dump(dict(story, wide=True, shots=shots), open(T + '/story.json', 'w')); json.dump({'words': words}, open(T + '/words.json', 'w'))
with wave.open(T + '/voice.wav', 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes(np.concatenate(voice).tobytes())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', T + '/list.txt', '-c', 'copy', T + '/tmp_picture.mp4'], check=True)  # exact copy of the chapters, only needed until the sound is added
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'finish.py'), T + '/story.json', T + '/words.json', T + '/tmp_picture.mp4', T + '/voice.wav', out + '.tmp.mp4'], check=True)
os.replace(out + '.tmp.mp4', out); os.remove(T + '/tmp_picture.mp4'); print('chapters at', ' '.join(f'{int(m // 60)}:{int(m % 60):02d}' for m in marks))
