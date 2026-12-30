#!/usr/bin/env python3
"""YouTube title, description and tags of a Short: cd shorts; python3 kit/tools/short_meta.py <slug> [...] -> JSON. Titles = shorts/shorts_titles.txt."""
import json, re, sys
T = dict([x.strip() for x in l.split('|', 1)] for l in open('shorts_titles.txt') if '|' in l)
def meta(n):
    t = ' '.join(open(f'{n}/script.txt').read().split()); S = re.split(r'(?<=[.?!])\s+(?=[A-Z"])', t); out, p1 = '', 'part two' in t.lower()
    for s in S:
        if out and len(out) + len(s) > 150: break
        out = (out + ' ' + s).strip()
    m = re.search(r'tell me[:,] (.+?\?)', t); title = T[n] + (' (Part 1)' if p1 else '')
    assert len(title) <= 100, n
    end = 'Subscribe for part two!' if p1 else (f'Tell me in the comments: {m[1][0].upper() + m[1][1:]}' if m else 'Subscribe for a new story every day!')
    return dict(slug=n, title=title, description=f'{out}\n\n{end}\n\n#inthistown #story #animation #shorts', tags=['in this town', 'story', 'animation', 'animated story', 'storytime', '3d animation', 'blocky', 'scary story' if p1 else 'short story', 'shorts'])
print(json.dumps([meta(n) for n in sys.argv[1:]], indent=1, ensure_ascii=False))
