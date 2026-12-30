#!/usr/bin/env python3
"""thumb.py <film> [film…] : the 16:9 thumbnail of a long film -> shorts/thumbs/<film>.jpg (1280x720, < 2 MB).
One line per film in shorts/thumbs.txt (same syntax as a storyboard line, in the set of lib_<film>.py):
  film | SET/LOOK | ACTORS | CAMERA | TEXT / SECOND LINE | l or r (side of the text), t = top, b = bottom | #color of the big text
The picture is rendered in Blender (32 samples), the text is put on top by Chromium with the font of the videos."""
import base64, json, os, re, subprocess, sys
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = os.path.abspath(os.path.join(K, "../../../../shorts")); W = "/tmp/bws-thumb"
spec = {}
for l in open(os.path.join(S, "thumbs.txt")):
    if l.strip() and l[0] != "#": c = [x.strip() for x in l.rstrip("\n").split("|")] + [""] * 7; spec[c[0]] = c
font = base64.b64encode(open(os.path.join(K, "engine/fonts/lilita-one.woff2"), "rb").read()).decode()
DR = "-d" in sys.argv   # -d: quick draft, to check the framing -> /tmp/bws-thumb/<film>/draft.jpg
for n in [a for a in sys.argv[1:] if a != "-d"]:
    _, st, act, cam, txt, side, col = spec[n][:7]; d = f"{W}/{n}"; os.makedirs(d + "/work", exist_ok=True)
    imp = f"import lib_{n}\nfrom lib_go import *\nE = vars(lib_{n})" if os.path.exists(f"{S}/lib_{n}.py") else "import lib_film\nfrom lib_go import *\nlib_film.secrets_cast()\nE = dict(globals(), **vars(lib_film))"
    line = f"Look at this. | {st} | {act} | {cam} |"
    open(d + "/make_story.py", "w").write(f"import sys\nsys.path.insert(0, {S!r})\n{imp}\ngo({line!r}, 'x', film=True, env=E)\n")
    open(d + "/lang", "w").write("en\n"); open(d + "/long", "w").close(); open(d + "/script.txt", "w").write("Look at this.\n")
    json.dump({"words": [{"w": w, "s": .04 + .4 * i, "e": .4 + .4 * i} for i, w in enumerate("Look at this.".split())]}, open(d + "/work/words.json", "w"))
    r = subprocess.run(["python3", "make_story.py"], cwd=d, capture_output=True, text=True)
    if r.returncode: print(n, "STORY FAILED", (r.stderr or r.stdout)[-400:]); continue
    r = subprocess.run(["nice", "node", K + "/tools/render.mjs", "blender-stills", "story.json", "work/words.json", "work/st", "--size", "640x360" if DR else "1280x720", "--samples", "3" if DR else "32"], cwd=d, capture_output=True, text=True)
    im = sorted(os.listdir(d + "/work/st/blender/img")) if os.path.isdir(d + "/work/st/blender/img") else []
    if not im: print(n, "RENDER FAILED", (r.stderr or r.stdout)[-400:]); continue
    pic = base64.b64encode(open(f"{d}/work/st/blender/img/{[x for x in im if x.endswith('.jpg')][0]}", "rb").read()).decode()
    L = [x.strip() for x in txt.split("/")]; lg = max(map(len, L)); size = min(210, int(1180 / max(5, lg)), int(560 / len(L)))
    v = "top:34px" if "t" in side else "bottom:40px" if "b" in side else "top:0;bottom:0;display:flex;flex-direction:column;justify-content:center"
    h = "left:44px;text-align:left" if "l" in side else "right:44px;text-align:right" if "r" in side else "left:0;right:0;text-align:center"
    g = "to right" if "l" in side else "to left" if "r" in side else "to bottom" if "t" in side else "to top"
    rows = "".join(f'<div style="color:{(col or "#ffe03a") if i == len(L) - 1 else "#fff"}">{x}</div>' for i, x in enumerate(L))
    open(d + "/t.html", "w").write(f"""<meta charset=utf-8><style>@font-face{{font-family:L;src:url(data:font/woff2;base64,{font})}}body{{margin:0;width:1280px;height:720px;overflow:hidden;position:relative;background:#000}}
img{{width:1280px;height:720px;filter:saturate(1.25) contrast(1.08) brightness(1.06)}}.g{{position:absolute;inset:0;background:linear-gradient({g},rgba(0,0,0,.55),rgba(0,0,0,0) 55%)}}
.t{{position:absolute;{v};{h};font:{size}px/0.98 L;-webkit-text-stroke:{max(12, size // 8)}px #000;paint-order:stroke fill;filter:drop-shadow(0 8px 0 rgba(0,0,0,.55));transform:rotate(-2deg)}}</style>
<img src="data:image/jpeg;base64,{pic}"><div class=g></div><div class=t>{rows}</div>""")
    os.makedirs(S + "/thumbs", exist_ok=True); out = f"{d}/draft.jpg" if DR else f"{S}/thumbs/{n}.jpg"
    js = f"const{{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1280,height:720}}}});await p.goto('file://{d}/t.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({{path:'{out}',type:'jpeg',quality:92}});await b.close()}})()"
    r = subprocess.run(["node", "-e", js], capture_output=True, text=True, env=dict(os.environ, NODE_PATH=subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()))
    print(n, "ok", os.path.getsize(out) // 1024, "KB" if not r.returncode else r.stderr[-300:])
