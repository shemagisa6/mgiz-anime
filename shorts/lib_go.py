"""Compact storyboards: one line = the words said + what is seen. The narration (script.txt) is made from the lines.
    from lib_go import *
    star(HERO, ("#5a3820", "long", "#3a8ab0"), ana={...})
    go('''TEXT | SET/LOOK | ACTORS | CAMERA | EXTRAS''', "Title", film=False)
TEXT    ^word = yellow caption. An empty line = a new paragraph.
SET     a set made by a function or a dict (LIT, rue, nrue, SAL(*x)...), "=" same as the line before, /LOOK (DARK, SUNSET...) optional.
ACTORS  name@x,z face do * (* = talks) r30 (turn) y.4 (height) >x,z (walks to) h=phone ; next one...   "sad", "laugh", "scared": face first, then gesture.
CAMERA  bed (somebody lying, from above) | cl | up | full | two | extreme  [:name] [distance]   or   at x,y,z d   (slowly closer to that point)   or X(...). Empty: chosen alone.
EXTRAS  sting@words ; shake@words ; hearts ; "BIG TEXT"@words ; hook "BIG TEXT"   (without @: when the shot starts)
python3 make_story.py script  -> writes only script.txt (no voice needed)."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib_en, lib_story as L, lib_new
from lib_new import *
K_ = os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", ".claude", "skills", "blocky-world-shorts", "kit", "engine")
_c, _t, _p = (open(os.path.join(K_, f)).read() for f in ("chars.js", "textures.js", "props.js"))
CLIPS = set(re.findall(r"^  (\w+)\(t, g, r", _c, re.M)); FACES = set(re.findall(r"^  (\w+): \{ eyes", _t, re.M)) | {"faceless"}
SFX = {"tick", "thud", "sting", "heartbeat", "chime", "pop", "ding", "boing", "creak", "bell", "click", "magic"}
FX = {"sparkles", "shake", "hearts", "flash", "dust", "confetti", "snow", "tint", "fireflies", "leaves", "rain", "bubbles"}
LOOK = {"LIT": "DARK", "LITH": "DARK", "NOIR": "DARK", "rue": "DAY_SUN", "place": "DAY_SUN", "nrue": "NIGHT", "nplace": "NIGHT", "champ": "DAY_SUN", "foret": "SPOOKY"}
Z0 = {"LIT": -1.7, "LITH": -1.6, "rue": 0.0, "nrue": 0.0, "place": 0.0, "nplace": 0.0, "champ": 0.0, "foret": 0.0, "ECO": -2.6}
def nplace(*p, **k): return dict(type="square", night=True, pieces=list(p), **k)
def champ(*p, **k): return dict(type="field", pieces=list(p), **k)
def foret(*p, **k): return dict(type="forest", pieces=list(p), **k)
KI = lambda *p, **k: R("home", P("table", 0, -2.0, w=2.0, d=0.9), P("cupboard", 3.4, -4.0), *p, bare=True, wall="#f0d8a0", window_x=-3.0, **k)   # kitchen, people stand behind the table (z -2.8)
KIN = lambda *p, **k: KI(*p, night=True, **k)
ECO = lambda *p, **k: R("school", *p, **k)
SHOP = lambda *p, **k: R("bakery", *p, **k)
VIDE = lambda *p, **k: dict(type="room", style="hall", furnish=False, wall="#4a4a5a", wall_texture="plaster", floor="#3a3a44", night=True, window_x=30, pieces=list(p), **k)   # a plain dark room
LOOK["CL"] = "INDOOR_COOL"; Z0.update(KI=-2.8, KIN=-2.8, SHOP=-1.7)
HAL = lambda *p, **k: R("home", *p, bare=True, wall="#c8b8a0", window_x=-3.0, **k); LOOK["HAL"] = "INDOOR_WARM"; Z0["HAL"] = -1.8   # a plain hall
CL = lambda *p, **k: dict(type="room", style="hall", furnish=False, night=True, wall="#3a3a52", floor="#3a3a44", window_x=30, pieces=list(p), **k)   # a plain wall for a thing seen close (camera: at 0,1.3,-1 2.6)
def wall(color, *p, night=False, **k): return R("home", *p, bare=True, night=night, wall=color, window_x=-3.2, **k)
def paper(lines, w=1.7, ink="#2a2a3a", c="#f8f4e0", size=0.24, bg="#5a6a8a", first=None):
    """A sheet of paper that fills the picture (camera: at 0,1.45,-1 2.6). lines: texts from the top; first: colour of the first line."""
    n = len(lines); st = 0.34 if n < 4 else 0.3; h = 0.5 + st * n; top = (1.45 if n < 4 else 1.56) + h / 2
    return R("home", B(0, -1.0, w, h, 0.04, top - h, c), *[TXT(t, 0, -0.96, top - 0.42 + (0.34 - st) - st * i, w * 0.86, size, first if first and i == 0 else ink) for i, t in enumerate(lines) if t], bare=True, wall=bg)
def glow(x, z, w, h, d, y, c, g=0.8): return dict(type="box", at=[x, z], w=w, h=h, d=d, y=y, color=c, glow=g)
def eyes(x, z, y, c="#ffe040", s=1.0): return [glow(x + k * 0.17 * s, z, 0.13 * s, 0.09 * s, 0.04, y, c, 1.4) for k in (-1, 1)]
def cake(x, z, y=0.92, s=1.0, n=5): return [B(x, z, 0.8 * s, 0.24 * s, 0.6 * s, y, "#f4a8c8"), B(x, z, 0.82 * s, 0.05 * s, 0.62 * s, y + 0.22 * s, "#ffffff"), B(x, z, 0.52 * s, 0.2 * s, 0.4 * s, y + 0.27 * s, "#8a5232")] + sum([[B(x + (i - (n - 1) / 2) * 0.1 * s, z + 0.05, 0.03 * s, 0.14 * s, 0.03 * s, y + 0.47 * s, "#8ad0f0"), glow(x + (i - (n - 1) / 2) * 0.1 * s, z + 0.05, 0.035 * s, 0.05 * s, 0.03, y + 0.61 * s, "#ffc040", 1.2)] for i in range(n)], [])
def cat(x, z, y=0, s=1.0, c="#e8923a", c2="#f4ecd8", hat=None, sleep=False):   # Biscuit, Grandma Rose's cat (sitting, looks at the camera)
    b = lambda dx, dz, w, h, d, yy, col: B(x + dx * s, z + dz * s, w * s, h * s, d * s, y + yy * s, col)
    return [b(0, 0, 0.44, 0.4, 0.5, 0, c), b(0, 0.26, 0.2, 0.26, 0.02, 0.05, c2), b(0, 0.2, 0.42, 0.36, 0.34, 0.36, c), b(-0.14, 0.2, 0.12, 0.13, 0.1, 0.71, c), b(0.14, 0.2, 0.12, 0.13, 0.1, 0.71, c), b(0, 0.375, 0.2, 0.12, 0.03, 0.38, c2), b(0, 0.395, 0.06, 0.04, 0.02, 0.47, "#e86a7a"),
            b(-0.1, 0.375, 0.07, 0.02 if sleep else 0.1, 0.02, 0.56, "#1a1a1a"), b(0.1, 0.375, 0.07, 0.02 if sleep else 0.1, 0.02, 0.56, "#1a1a1a"), b(-0.13, 0.28, 0.13, 0.1, 0.16, 0, c2), b(0.13, 0.28, 0.13, 0.1, 0.16, 0, c2), b(0.3, -0.14, 0.12, 0.5, 0.12, 0.02, c)] + ([b(0, 0.2, 0.36, 0.1, 0.3, 0.72, hat)] + [b(k * 0.13, 0.33, 0.07, 0.1, 0.04, 0.82, hat) for k in (-1, 0, 1)] if hat else [])
fs = lambda w: CAST[w].get("fscale", CAST[w].get("scale", 1))   # size used to frame somebody (a tiny kid: scale .62 -> fscale .75)
_flat = lambda t: t.replace("^", "")
def go(story, title, film=False, music=None, env=None):
    lines, par = [], [[]]
    for raw in story.strip("\n").split("\n"):
        if raw.strip().startswith("#"): continue
        if not raw.strip(): par.append([]); continue
        c = [x.strip() for x in raw.split("|")] + [""] * 5; lines.append(c[:5]); par[-1].append(_flat(c[0]))
    script = "\n\n".join(" ".join(p) for p in par if p) + "\n"
    old = open("script.txt").read() if os.path.exists("script.txt") else ""
    if "script" in sys.argv[1:]: open("script.txt", "w").write(script); open("lang", "w").write("en\n"); (film and open("long", "w").close()); print(len(script.split()), "words,", len(lines), "shots"); return
    if script.split() != old.split(): raise SystemExit("script.txt is not the text of the storyboard (python3 make_story.py script, then a new voice)")
    env = dict(globals(), **(env or sys._getframe(1).f_globals)); L.W("", 0) if L._WORDS is None else None
    words = L._WORDS; n, prev, bad, hl = 0, (None, None, ""), [], []
    raw = script.split()
    assert len(words) == len(raw), (len(words), len(raw))
    for ln, (txt, st, act, cam, ext) in enumerate(lines, 1):
        k = len(_flat(txt).split()); a, b = n, n + k; n = b
        hl += [x[1:] for x in txt.split() if x.startswith("^")]
        def find(p):
            q = [L._norm(x) for x in p.split() if L._norm(x)]
            for i in range(a, b - len(q) + 1):
                if words[i:i + len(q)] == q: return i
            bad.append(f"line {ln}: '{p}' is not in '{txt[:60]}'"); return a
        m = re.match(r"^(.*?)(?:/([A-Z_]+))?$", st); sname, look = m.group(1).strip(), m.group(2)
        if sname in ("", "="): sd, dl, base = prev
        else:
            base = re.match(r"\w+", sname).group(0); sd = eval(sname, env); sd = sd() if callable(sd) else sd; dl = LOOK.get(base, "INDOOR_WARM")
            if base in env.get("LOOKS", {}): dl = env["LOOKS"][base]
        look = look or dl; prev = (sd, look, base)
        z0 = env.get("ZS", {}).get(base, Z0.get(base, -2.0)); A_, specs = [], [x.strip() for x in act.split(";") if x.strip()]; N_ = len(specs)
        for i, s in enumerate(specs):
            tk = s.split(); who, _, pos = tk[0].partition("@"); x = 0 if N_ == 1 else (-0.55 + 1.1 * i if N_ == 2 else (i - (N_ - 1) / 2) * 0.85); z = z0; yaw = 0 if N_ == 1 else round(-x * 40 if N_ == 2 else -x * 18)
            if not pos and N_ == 2 and '@' in specs[1 - i].split()[0]: ox = float(specs[1 - i].split()[0].split('@')[1].split(',')[0]); x = -0.5 if ox > 0 else 0.5; yaw = round(-x * 30)
            if pos: q = pos.split(","); x = float(q[0]); z = float(q[1]) if len(q) > 1 else z0
            if pos and N_ > 1: yaw = round(max(-30, min(30, -x * 30)))
            if who not in CAST: bad.append(f"line {ln}: who is '{who}'?")
            o = dict(who=who, at=[x, z])
            if yaw: o["yaw"] = yaw
            for t in tk[1:]:
                if t == "*": o["talk"] = True
                elif re.match(r"^r-?\d", t): o["yaw"] = float(t[1:])
                elif re.match(r"^y-?[\d.]", t): o["y"] = float(t[1:])
                elif t[0] == ">": o["to"] = [float(v) for v in t[1:].split(",")]; o.setdefault("do", "walk"); o["speed"] = 1.6 if o["do"] == "run" else 0.9
                elif t[:2] == "h=": o["holds"] = t[2:]; o.setdefault("do", "hold")
                elif t in FACES and "face" not in o: o["face"] = t
                elif t in CLIPS: o["do"] = t; (o.update(speed=1.6) if t == "run" and "to" in o else None)
                else: bad.append(f"line {ln}: '{t}' unknown")
            A_.append(o)
        E_ = lambda o: (1.62 if CAST[o["who"]].get("kid") else 1.72) * fs(o["who"]) + o.get("y", 0) + {"float": 0.5, "sit": -0.3 * fs(o["who"])}.get(o.get("do"), 0)
        if isinstance(env.get(cam), str): cam = env[cam]
        c = cam.split() if cam and not cam.startswith("X(") and not isinstance(env.get(cam), dict) else []
        if cam.startswith("X(") or isinstance(env.get(cam), dict): cm = eval(cam, env)
        elif c and c[0] == "bed":  # somebody lying down, seen from above the feet
            o = A_[0]; ex, ez = o["at"]; y = o.get("y", 0); d = float(c[1]) if len(c) > 1 else (1.0 if film else 1.3); cm = X([ex + 0.9 * d, y + 1.7 * d, ez + 0.9 * d], [ex, y + 0.15, ez - 0.45], [ex + 0.6 * d, y + 1.35 * d, ez + 0.55 * d])
        elif c and c[0] == "at":
            px, py, pz = (float(v) for v in c[1].split(",")); d = float(c[2]) if len(c) > 2 else 2.4
            cm = X([px + 0.16 * d, py + 0.12 * d, pz + d], [px, py, pz], [px + 0.08 * d, py + 0.07 * d, pz + 0.74 * d])
        elif not A_: bad.append(f"line {ln}: nobody and no camera"); cm = None
        else:
            kind, _, tgt = (c[0] if c else ("two" if N_ > 1 else ("cl" if ln % 2 else "up"))).partition(":"); d = float(c[1]) if len(c) > 1 else None; o = next((q for q in A_ if q["who"] == tgt), A_[0])
            sc = fs(o["who"]); ex, ez = o["at"]
            if "to" in o: cm = C("full" if kind == "full" else "medium", o["who"], yaw=0, dist=d or (1.35 if kind != "full" else 1.0), aim_y=0.2)
            elif kind == "two": cx, cz = sum(q["at"][0] for q in A_) / N_, sum(q["at"][1] for q in A_) / N_; w = max(q["at"][0] for q in A_) - min(q["at"][0] for q in A_); cm = C("medium", [cx, cz], yaw=0, dist=d or round(max(1.15, (1.0 if film else 1.05) + (0.18 if film else 0.42) * w), 2), aim_y=0.15 + (o.get("y", 0)))
            elif kind in ("cl", "up", "full", "extreme"):
                h, aim = {"extreme": (0.8, 0.0), "cl": (1.4, -0.08), "up": (2.25, -0.35), "full": (3.3, -0.62)}[kind]; e = E_(o); h *= sc * (d or 1); dist = h / 0.768
                cm = X([ex + 0.14 * dist, e + aim * sc + 0.06 * dist, ez + dist], [ex, e + aim * sc, ez], [ex + 0.05 * dist, e + aim * sc + 0.03 * dist, ez + dist * 0.84])
            else: bad.append(f"line {ln}: camera '{cam}'"); cm = None
        fx, sf = [], []
        for e in [x.strip() for x in re.split(r";(?=(?:[^\"]*\"[^\"]*\")*[^\"]*$)", ext) if x.strip()]:
            q = re.match(r'^(hook )?"(.+?)"(?:@(.+))?$', e)
            if q: size = min(150, int(1650 / max(6, len(q.group(2))))) if not film else min(150, int(1900 / max(8, len(q.group(2))))); fx.append(dict(HOOK(q.group(2), size, 0.08)) if q.group(1) else T(q.group(2), find(q.group(3)) if q.group(3) else a, y=0.09, size=size)); continue
            kd, _, at = e.partition("@"); kd = kd.strip(); i = find(at) if at else a
            if kd in SFX: sf.append(N(kd, i))
            elif kd == "shake": fx.append(F("shake", i, dur=0.45, amount=0.05))
            elif kd == "flash": fx.append(F("flash", i, dur=0.25))
            elif kd in FX: fx.append(F(kd, i) if at else F(kd))
            else: bad.append(f"line {ln}: extra '{e}' unknown")
        if not sf: sf.append(N("tick", b - 1))
        L.shot(a, sd, look, A_, cm, fx, sf)
    if bad: raise SystemExit("\n".join(bad))
    hl += ["Subscribe"]; lib_en.done(title, [re.sub(r"[^\w'-]", "", x) for x in hl])
    if film:
        d = json.load(open("story.json")); d["wide"] = True; d["end_hold"] = 0.5
        d["captions"].update(style="chunk", chunk=4, size=76, y=0.885); json.dump(d, open("story.json", "w"), ensure_ascii=False, indent=1)
def chapters(name, CH, title, env=None):
    """A long film in ONE file (lib_<name>.py: CH = ["chapter 1 lines", ...]). `python3 lib_<name>.py` makes the folders film-<name>-1..N; each make_story.py calls run()."""
    env = env or sys._getframe(1).f_globals
    if env.get("__name__") == "__main__":
        root = os.path.dirname(os.path.abspath(__file__))
        for i in range(1, len(CH) + 1):
            d = os.path.join(root, f"film-{name}-{i}"); os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "make_story.py"), "w").write(f"import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))\nimport lib_{name}\nlib_{name}.run({i})\n")
            os.system(f"cd {d} && python3 make_story.py script")
    return lambda i: go(CH[i - 1], title, film=True, env=env)
