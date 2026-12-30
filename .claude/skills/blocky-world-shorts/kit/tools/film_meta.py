#!/usr/bin/env python3
"""YouTube title, description and tags of a long film, made from its lib_<film>.py.   cd shorts; python3 kit/tools/film_meta.py <film> [...]   -> JSON, one per film
The description = the first sentences of the story (no spoiler) + the question of the last line."""
import json, os, re, sys
HORROR = "truck hide sitter light missing knock fog watch midnight school door count tide market sign room statues houses".split()
FUNNY = "goose pets candy store crown laugh lava show costume monster flowers".split()
TITLES = {"secrets": "In this town, everybody has a number above their head 🔢 | Full Story", "count": "In this town, never count the people at your table 🍽️ | Full Story"}
TITLES["door"] = "In this town, a door appears in your house when you turn ten 🚪 | Full Story"
Q = dict(secrets="How many secrets would be floating above your head?", count="Would you dare to count the people at your table?", tide="What did you lose that you'd like to get back?", missing="What would you do if tomorrow's poster was yours?", asleep="What's the first thing you'd do in a town with no grown-ups?", market="Did you turn around?", train="What was your imaginary friend's name?", laugh="What's your worst joke?", sign="How many people live in your house? Are you sure?", houses="What would you feed your house?", flowers="What's the last little lie you told?", midnight="What time did you go to bed last night?", mirrors="Would you look in the mirror?", rain="Which day would you want to remember?", door="Would you open it?", dreams="What did you dream about last night?", statues="Would you go outside in the snow?", thread="Who do you think is at the other end of your thread?")
def meta(n):
    src = open(f"lib_{n}.py").read() if os.path.exists(f"lib_{n}.py") else ""
    m = re.findall(r'chapters\("%s", CH, "([^"]+)"' % n, src)
    d = lambda i: open(f"film-{n}-{i}/script.txt").read()
    ch = [i for i in range(1, 20) if os.path.exists(f"film-{n}-{i}/script.txt")]
    first, last = " ".join(d(1).split()), " ".join(d(ch[-1]).split())
    title = TITLES.get(n) or (m[-1].strip() if m else re.split(r"(?<=[.?!])\s", first)[0].rstrip(".") + " | Full Story")
    S = re.split(r'(?<=[.?!])\s+(?=[A-Z"])', first); out = ""
    for s in S:
        if len(out) + len(s) > 230: break
        out = (out + " " + s).strip()
    q = [s for s in re.split(r"(?<=[.?!])\s+", last) if s.endswith("?")]
    q = [Q.get(n) or re.sub(r"^And tell me[^:]*: ", "", q[-1])] if q or n in Q else []; q = [q[0][0].upper() + q[0][1:]] if q else []
    kind = ("scary", ["scary story", "scary stories", "scary animation", "creepy story", "horror for kids"]) if n in HORROR else ("funny", ["funny story", "funny animation", "comedy", "cartoon story"]) if n in FUNNY else ("mystery", ["mystery story", "story time", "touching story", "cartoon story"])
    desc = f"{out}\n\n" + (f"Tell me in the comments: {q[-1]}\n\n" if q else "") + f"A new full story every day, and new Shorts too. Subscribe so you don't miss the next one.\n\nOriginal {kind[0]} story, written and animated for this channel, in 3D blocks.\n\n#inthistown #story #animation"
    tags = ["in this town", "full story", "animated story", "animation", "story", "3d animation", "blocky", "storytime"] + kind[1]
    assert len(title) <= 100, (n, len(title), title)
    return dict(film=n, title=title, description=desc, tags=tags)
print(json.dumps([meta(n) for n in sys.argv[1:]], indent=1, ensure_ascii=False))
