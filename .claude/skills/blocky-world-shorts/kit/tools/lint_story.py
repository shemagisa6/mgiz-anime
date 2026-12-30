#!/usr/bin/env python3
"""lint_story.py <make_story.py> [...] : gestures, faces, objects, lights and cast names that the engine does not know (before the voice exists)."""
import os, re, sys
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); rd = lambda f: open(os.path.join(K, "engine", f)).read()
c, t, p, e, s = rd("chars.js"), rd("textures.js"), rd("props.js"), rd("engine.js"), rd("sets.js")
clips = set(re.findall(r"^  (\w+)\(t, g, r", c, re.M)) | set(re.findall(r"CLIPS\.(\w+)", c + e))
faces = set(re.findall(r"^  (\w+): \{ eyes", t, re.M)); props = set(re.findall(r"^  '?(\w+)'?(?:\(|:)", p, re.M)) | {"text", "box"}
looks = set(re.findall(r"^  ([A-Z_]+): \{", e + s, re.M)); fx = set(re.findall(r"'(\w+)'", e)) | set(re.findall(r"(\w+):", e))
bad = 0
for f in sys.argv[1:]:
    x = open(f).read(); libs = "".join(open(q).read() for q in __import__("glob").glob(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(f))), "lib_*.py")))
    for kind, rx, ok in (("do", r'\b(?:do|then)="(\w+)"', clips), ("face", r'\bface="(\w+)"', faces), ("holds", r'\bholds="(\w+)"', props), ("prop", r'\bP\("(\w+)"', props), ("look", r'"([A-Z][A-Z]+_?[A-Z]*)", \[', looks), ("fx", r'\bF\("(\w+)"', fx)):
        for w in sorted(set(re.findall(rx, x)) - ok):
            if looks or kind != "look": bad += 1; print(f"{os.path.basename(os.path.dirname(os.path.abspath(f)))}: {kind} '{w}' unknown")
    for w in sorted(set(re.findall(r'\bA\("(\w+)"', x))):
        if f'"{w}"' not in x.replace(f'A("{w}"', "") and f'"{w}"' not in libs and f'{w}' not in libs and not w.endswith("_m") : bad += 1; print(f"{f}: cast '{w}' unknown")
print("lint:", "ok" if not bad else f"{bad} to fix")
