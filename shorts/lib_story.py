"""Shared helpers + recurring cast for the « Dans ce monde… » series."""
import json
DZ = -4.3
def door(x=0.3, z=DZ, **k): return dict(type="door", at=[x, z], **k)
def text(t, x=0.3, z=DZ + 0.12, y=1.55, w=1.3, h=0.42, color="#ff4a4a"): return dict(type="text", text=t, at=[x, z], y=y, w=w, h=h, color=color)
def A(who, at, **k): return dict(who=who, at=at, **k)
HOME = [dict(type="bed", at=[-3.8, -3.0]), dict(type="table", at=[3.2, -1.4]), dict(type="chair", at=[2.4, -0.8], rot=180), dict(type="shelf", at=[-2.3, -4.2], w=1.6), dict(type="rug", at=[0, 0.6]), dict(type="candle", at=[3.2, -1.4], y_offset=0.96)]
BAKERY = [dict(type="oven", at=[-3.6, -3.4]), dict(type="counter", at=[-1.6, -0.6], w=2.4), dict(type="shelf", at=[3.8, -4.2])] + [dict(type="bread", at=[-2.4 + i * 0.8, -0.6], y_offset=1.15) for i in range(3)]
HALL = [dict(type="banner", at=[-3, -4.3], y=4.2, color="#5a2a5a"), dict(type="banner", at=[3, -4.3], y=4.2, color="#5a2a5a")]
def room(style="home", pieces=(), **k):
    base = {"home": HOME, "bakery": BAKERY, "hall": HALL}.get(style)
    if base is None: return dict(type="room", style=style, pieces=list(pieces), **k)
    return dict(type="room", style=style, furnish=False, pieces=base + list(pieces), **k)
def letter(lines, color="#2a2a3a", paper="#f4ecd8", night=False, tilt=0.0):
    """A letter held up in front of the camera: (set, cam) for an insert shot."""
    n = len(lines); ph = 0.5 + 0.32 * n
    pieces = [dict(type="box", at=[0, -1.0], w=1.25, h=ph, d=0.03, y=1.75 - ph / 2, color=paper)]
    for i, t in enumerate(lines):
        pieces.append(dict(type="text", text=t, at=[0, -0.97], y=1.75 + ph / 2 - 0.3 - i * 0.32, w=1.05, h=0.26, color=color, stroke=paper))
    st = room("home", night=night, pieces=pieces)
    cam = {"from": [tilt, 1.45, 2.3], "to": [0, 1.45, -1.0], "fov": 40, "end": {"from": [tilt * 0.5, 1.45, 1.8], "to": [0, 1.45, -1.0], "fov": 40}}
    return st, cam
CAST = {
 "moi": {"skin": "#f2c79b", "shirt": "#2fa4a8", "shirt_detail": "hoodie", "pants": "#33415c", "hair": {"style": "spiky", "color": "#5a3820"}, "kid": True},
 "moi_grand": {"skin": "#f2c79b", "shirt": "#2fa4a8", "shirt_detail": "hoodie", "pants": "#33415c", "hair": {"style": "spiky", "color": "#5a3820"}, "beard": "#5a3820"},
 "lea": {"skin": "#f7d8b8", "shirt": "#e8508a", "shirt_detail": "collar", "pants": "#2b2b2b", "hair": {"style": "pigtails", "color": "#c8602a"}, "kid": True, "freckles": True, "hat": {"type": "bow", "color": "#ffd84a"}},
 "boulanger": {"skin": "#e0a878", "shirt": "#f4f0e6", "shirt_detail": "apron", "shirt2": "#ffffff", "pants": "#5a5a6a", "hair": {"style": "short", "color": "#2a1a10"}, "hat": {"type": "chef"}, "mustache": True},
 "mamie": {"skin": "#f7d8b8", "shirt": "#7a5aa8", "shirt_detail": "scarf", "shirt2": "#e8e4f0", "dress": "#7a5aa8", "hair": {"style": "bun", "color": "#e8e8ee"}, "glasses": True},
 "papi": {"skin": "#e0a878", "shirt": "#4a7a3a", "shirt_detail": "vest", "shirt2": "#5a3a22", "pants": "#4a4a4a", "hair": {"style": "bald"}, "beard": "#e8e4d8", "glasses": True},
 "maman": {"skin": "#f2c79b", "shirt": "#d8563a", "shirt_detail": "buttons", "shirt2": "#f4e0c0", "pants": "#3a3a5a", "hair": {"style": "long", "color": "#5a3820"}},
 "maire": {"skin": "#c68a5a", "shirt": "#2a2a3a", "shirt_detail": "tie", "shirt2": "#c8323a", "pants": "#2a2a3a", "hair": {"style": "side", "color": "#1a1a1a"}, "hat": {"type": "tophat", "color": "#1a1a22"}, "mustache": "#1a1a1a", "scarf": "#c8a83a"},
}
def save(title, shots, cast_names, highlight, music, path="story.json", end_hold=1.6):
    story = {"title": title, "fps": 30, "end_hold": end_hold, "actor_speed": True, "captions": {"style": "word", "highlight": highlight},
             "music": music, "vignette": 0.3, "cast": {k: CAST[k] for k in cast_names}, "shots": shots}
    json.dump(story, open(path, "w"), ensure_ascii=False, indent=1); print(len(shots), "shots")

# --- word finder: shot start by phrase instead of hard-coded index
import re as _re, unicodedata as _ud
def _norm(t):
    t = _ud.normalize("NFD", t.lower()); t = "".join(c for c in t if _ud.category(c) != "Mn")
    return _re.sub(r"[^a-z0-9']", "", t.replace("’", "'"))
_WORDS = None
def W(phrase, after=0, path="work/words.json"):
    """Index of the first word of `phrase` (at or after word `after`) in words.json."""
    global _WORDS
    if _WORDS is None: _WORDS = [_norm(x["w"]) for x in json.load(open(path))["words"]]
    p = [_norm(x) for x in phrase.split() if _norm(x)]
    for i in range(after, len(_WORDS) - len(p) + 1):
        if _WORDS[i:i + len(p)] == p: return i
    raise SystemExit(f"phrase not found after {after}: {phrase!r}")

# --- a picture / mirror / eye held close to the camera: the scene is seen through its frame (use PCAM as the camera)
def pframe(wood="#7a4a2a", mat="#f0e8d8", z=0.95, y=1.24, hw=0.165, hh=0.29):
    p = []
    for c, a, b, dz in ((mat, 0.0, 0.022, 0.0), (wood, 0.022, 0.9, 0.012)):
        t = b - a
        p += [dict(type="box", at=[sx * (hw + a + t / 2), z + dz], w=t, h=2 * (hh + b), d=0.02, y=y - hh - b, color=c) for sx in (-1, 1)]
        p += [dict(type="box", at=[0, z + dz], w=2 * (hw + a), h=t, d=0.02, y=yy, color=c) for yy in (y + hh + a, y - hh - b)]
    return p
PCAM = {"from": [0, 1.3, 2.0], "to": [0, 1.0, -3.0], "fov": 40, "end": {"from": [0, 1.295, 1.9], "to": [0, 1.0, -3.0], "fov": 40}}

# --- shorthands for the storyboards
S = []
def shot(w, set, look, actors=(), cam=None, fx=(), sfx=(), **k):
    S.append(dict(w=W(w) if isinstance(w, str) else w, set=set, look=look, actors=list(actors), cam=cam, fx=list(fx), sfx=list(sfx), **k))
def C(size, on, move="push_in", **k): return dict(size=size, on=on, move=move, **k)
def X(f, to, f2, to2=None, fov=42): return {"from": f, "to": to, "fov": fov, "end": {"from": f2, "to": to2 or to, "fov": fov}}
def T(text, w=None, y=0.13, size=140, **k): return dict(type="title", text=text, y=y, size=size, **({"t": 0} if w is None else {"w": W(w) if isinstance(w, str) else w}), **k)
def HOOK(text, size=140, y=0.13): return T(text, y=y, size=size, dur=2.4)
def F(kind, w=None, **k): return dict(type=kind, **({} if w is None else {"w": W(w) if isinstance(w, str) else w}), **k)
def N(kind, w=0, **k): return dict(kind=kind, w=W(w) if isinstance(w, str) else w, **k)
def E(w, **k): return dict(w=W(w) if isinstance(w, str) else w, **k)
def R(style="home", *p, night=False, bare=False, **k):
    """Room with extra pieces; bare=True: no furniture."""
    if bare: return dict(type="room", style=style, furnish=False, night=night, pieces=list(p), **k)
    return room(style, night=night, pieces=p, **k)
def SET(kind, *p, **k): return dict(type=kind, pieces=list(p), **k)
def B(x, z, w, h, d, y, c, **k): return dict(type="box", at=[x, z], w=w, h=h, d=d, y=y, color=c, **k)
def TXT(t, x, z, y, w=1.0, h=0.3, c="#ffffff", stroke=None): return dict(type="text", text=t, at=[x, z], y=y, w=w, h=h, color=c, **({"stroke": stroke} if stroke else {}))
def P(kind, x, z, **k): return dict(type=kind, at=[x, z], **k)
def CROWD(n=10, at=(0, -2), w=6, d=1.8, do=("idle",), face=("neutral",), **k): return dict(n=n, at=list(at), w=w, d=d, do=list(do), face=list(face), kids="mixed", **k)
def end(title, highlight): save(title, S, sorted({a["who"] for s in S for a in s["actors"]}), highlight, {"level": 0.3})
HORL = X([5.0, 6.2, -5.4], [9, 8.0, -13], [5.8, 6.8, -7.0], fov=44)  # the town clock, close: dict(type="square", hour=, minute=)
