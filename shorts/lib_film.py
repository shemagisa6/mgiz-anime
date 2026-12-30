"""Long videos (16:9), story told in chapters: shorts/film-<name>-<n>/, one voice and one storyboard per chapter,
put together by kit/tools/film.sh. A chapter's make_story.py does: from lib_film import *; hero("secrets"); shot(...); fin(title, [...])."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib_en, lib_story as L
from lib_story import *
def hero(slug): lib_en.new(slug)
def shot(w, *a, **k):  # phrases are searched after the shot before, so a sentence may come twice in a chapter
    if isinstance(w, str): w = L.W(w, (L.S[-1]["w"] + 1) if L.S else 0)
    L.shot(w, *a, **k)
def fin(title, highlight):
    lib_en.done(title, highlight)
    d = json.load(open("story.json")); d["wide"] = True; d["end_hold"] = 0.5
    d["captions"].update(style="chunk", chunk=4, size=76, y=0.885); json.dump(d, open("story.json", "w"), ensure_ascii=False, indent=1)

# ---- the « secrets » film ----
Y = {"kid": 2.0, "adult": 2.36, "chef": 2.75, "bun": 2.62, "hat": 2.85}
RED, WH = "#ff5a5a", "#ffffff"
def num(n, x, z, h="adult", color="#ffd84a", s=1.0): return TXT(str(n), x, z, Y[h] if isinstance(h, str) else h, 0.5 * s, 0.5 * s, color)
def secrets_cast():
    hero("secrets"); M = CAST["moi"]
    CAST["moi_f"] = dict(M, skin="#d8d0d8", shirt="#b8d8a0", hands="#d8d0d8", pants="#b0a8c0", hair=dict(M["hair"], color="#8a8a98", color2="#a8a8b8"))  # fading away
    CAST["bebe"] = dict(CAST["lea"], scale=0.5)
    CAST["babyb"] = dict(CAST["boulanger"], scale=0.45, mustache="#17100c")
    CAST["prof"] = {"skin": "#8a5634", "shirt": "#2a9a8a", "shirt_detail": "collar", "shirt2": "#f4f4f4", "pants": "#3a3a4a", "hair": {"style": "bun", "color": "#1a1210"}, "glasses": True}
    CAST["pyj"] = dict(CAST["boulanger"], shirt="#8ab0e8", shirt_detail="stripes", shirt2="#ffffff", pants="#8ab0e8")
def rue(*p, **k): return dict(type="street", pieces=list(p), **k)
def place(*p, **k): return dict(type="square", pieces=list(p), **k)
KIT = lambda *p, **k: R("home", P("table", 0, -2.0), *p, **k)
ROSE = lambda *p, **k: R("home", *p, wall="#d8c0e0", **k)
CHL = lambda *p, **k: R("home", *p, bare=True, wall="#f0c8d8", **k)
CHB = lambda *p, **k: R("home", P("bed", 0, -2.8), *p, bare=True, night=True, wall="#7a8ac0", window_x=-3.2, **k)
MAI = lambda *p, **k: R("hall", *p, **k)
ECO = lambda *p, **k: R("school", *p, **k)
def up(who, h=0.4, d=1.15, **k): return C("medium", who, yaw=0, aim_y=h, dist=d, **k)
def two(z=-2, d=1.35, h=0.35, x=0, **k): return C("medium", [x, z], yaw=0, dist=d, aim_y=h, **k)
def BOOK(z=-1.4): return [P("table", 0, z, w=1.7, d=1.0), B(0, z, 1.3, 0.12, 0.8, 0.96, "#7a2a2a"), *[B(sx * 0.32, z, 0.6, 0.06, 0.72, 1.07, "#f4ecd8") for sx in (-1, 1)], *[B(sx * 0.32, z - 0.26 + 0.1 * i, 0.44, 0.012, 0.03, 1.13, "#5a5a6a") for sx in (-1, 1) for i in range(6)]]
def page(names, last=None, blank=True):
    """The open book filling the picture: two pages of names. last: text on the empty line."""
    p = [*[B(sx * 1.02, -1.0, 2.0, 2.3, 0.05, 0.35, "#f4ecd8") for sx in (-1, 1)], B(0, -0.98, 0.05, 2.3, 0.05, 0.35, "#c8b890"), B(0, -1.05, 4.3, 2.5, 0.05, 0.25, "#7a2a2a")]
    pos = [(-1.02, 2.2), (-1.02, 1.78), (-1.02, 1.36), (1.02, 2.2), (1.02, 1.78), (1.02, 1.36)]
    p += [TXT(t, x, -0.95, y, 1.3, 0.3, "#2a2a3a", "#f4ecd8") for t, (x, y) in zip(names, pos)]
    if blank: p += [B(1.02, -0.955, 1.3, 0.03, 0.01, 1.2, "#c8202c")]
    if last: p += [TXT(last, 1.02, -0.94, 1.42, 1.0, 0.34, "#d8323c", "#f4ecd8")]
    return R("hall", *p, bare=True)
PC = X([0.3, 1.6, 2.4], [0, 1.5, -1.0], [0.25, 1.55, 1.9], fov=44)
def doll(c, x, skirt=None, n=None):  # child's drawing of a character
    s, h, t, p = c["skin"], c["hair"]["color"], c["shirt"], c["pants"]
    out = [B(x, -0.97, 0.36, 0.36, 0.02, 1.72, s), B(x, -0.965, 0.42, 0.13, 0.03, 2.02, h), *[B(x + sx * 0.08, -0.95, 0.05, 0.06, 0.01, 1.88, "#1a1a22") for sx in (-1, 1)], B(x, -0.95, 0.14, 0.025, 0.01, 1.79, "#1a1a22"),
           B(x, -0.97, 0.46, 0.52, 0.02, 1.19, skirt or t), *[B(x + sx * 0.12, -0.97, 0.17, 0.42, 0.02, 0.76, p) for sx in (-1, 1)], *[B(x + sx * 0.31, -0.97, 0.12, 0.44, 0.02, 1.25, skirt or t) for sx in (-1, 1)]]
    if skirt: out += [B(x, -0.965, 0.6, 0.22, 0.02, 1.02, skirt), *[B(x + sx * 0.24, -0.96, 0.1, 0.42, 0.03, 1.66, h) for sx in (-1, 1)]]
    if n: out += [TXT(n, x, -0.94, 2.36, 0.26, 0.3, RED)]
    return out
def paper(*p, w=1.9): return [B(0, -1.0, w, 2.3, 0.04, 0.45, "#fbf6e8"), *p]
def mirror(x=0.4, z=-4.42, w=1.5, h=2.3, sheet=False):
    if sheet: return [B(x, z + 0.06, w + 0.35, h + 0.35, 0.16, 0.05, "#e8e4ee"), *[B(x + (i - 2) * 0.36, z + 0.17, 0.08, h + 0.2, 0.05, 0.05, "#cfcadb") for i in range(5)]]
    return [B(x, z, w + 0.25, h + 0.25, 0.08, 0.25, "#8a5a3a"), dict(type="box", at=[x, z + 0.05], w=w, h=h, d=0.03, y=0.37, color="#d8f0ff", glow=0.5)]
def glass(x=0, z=-0.2):  # seen from inside the mirror: a wooden frame around the picture
    return [B(x + sx * 1.62, z, 0.22, 3.6, 0.06, 0, "#8a5a3a") for sx in (-1, 1)] + [B(x, z, 3.4, 0.2, 0.06, 2.62, "#8a5a3a")]
def plate(x, z, cereal=True): return [B(x, z, 0.46, 0.04, 0.46, 0.96, "#f4f4f8"), *([B(x, z, 0.26, 0.05, 0.26, 1.0, "#e8b050")] if cereal else [])]
def fish(): return [P("table", 0, -1.4, w=1.3, d=0.8), dict(type="box", at=[0, -1.4], w=0.9, h=0.7, d=0.5, y=0.96, color="#9ad4f4", glow=0.25), B(0.02, -1.12, 0.3, 0.18, 0.04, 1.2, "#ff8a2a"), B(-0.19, -1.12, 0.1, 0.24, 0.04, 1.17, "#ff6a1a"), B(0.1, -1.09, 0.04, 0.04, 0.02, 1.31, "#1a1a22")]
def news(x, z, y=1.25): return [B(x, z, 0.95, 0.62, 0.03, y, "#ece8dc"), B(x, z + 0.02, 0.8, 0.02, 0.01, y + 0.42, "#6a6a72"), B(x, z + 0.02, 0.8, 0.02, 0.01, y + 0.34, "#6a6a72")]
