"""The « count » film: Nora, Sam, Theo, Mom, Dad, Mister Finch, the Counting Man."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_film import *
import lib_en
hero("lit")
RC = {"type": "cap", "color": "#e02a34", "color2": "#f4f4f4"}
CAST["nora"] = {"skin": "#c08a5c", "shirt": "#2f9e6a", "shirt_detail": "number", "shirt2": "#fff4d8", "pants": "#3a3a5a", "shoes": "#f4f4f4", "hair": {"style": "pigtails", "color": "#2a1810", "color2": "#442818"}, "glasses": True, "kid": True, "scale": 0.8}
CAST["nora_p"] = dict(CAST["nora"], scale=0.66, shirt="#f0b83a")
CAST["theo"] = {"skin": "#d8a274", "shirt": "#f0c030", "shirt_detail": "stripes", "shirt2": "#3a6ab8", "pants": "#3a6ab8", "shoes": "#d8323c", "hair": {"style": "messy", "color": "#6a4020", "color2": "#8a5a30"}, "hat": RC, "kid": True, "scale": 0.58, "freckles": True}
CAST["sam"] = {"skin": "#c08a5c", "shirt": "#4a5568", "shirt_detail": "hoodie", "pants": "#22242c", "shoes": "#f4f4f4", "hair": {"style": "swoop", "color": "#2a1810", "color2": "#442818"}, "scale": 0.95}
CAST["sam_cap"] = dict(CAST["sam"], hat=RC, scale=0.8, shirt="#3a8ad0", shirt_detail="stripes", shirt2="#f4f4f4")   # the boy in the photo
CAST["mom"] = {"skin": "#c08a5c", "shirt": "#e0703a", "shirt_detail": "open", "shirt2": "#f6ecd8", "pants": "#3a3a5a", "hair": {"style": "curly", "color": "#2a1810"}}
CAST["dad"] = {"skin": "#a86a40", "shirt": "#3a6a9a", "shirt_detail": "buttons", "shirt2": "#f4ecd8", "pants": "#4a3a2a", "hair": {"style": "short", "color": "#1c120c"}, "beard": "#1c120c", "scale": 1.05}
CAST["finch"] = {"skin": "#f0d0b0", "shirt": "#8a7a5a", "shirt_detail": "vest", "shirt2": "#5a4a3a", "pants": "#4a4a4a", "hair": {"style": "bald"}, "mustache": "#e8e4dc", "glasses": True, "scale": 0.94}
CAST["finchb"] = {"skin": "#f0d0b0", "shirt": "#7ac0b0", "shirt_detail": "collar", "shirt2": "#f4f4f4", "pants": "#6a5a4a", "shoes": "#7a3a2a", "hair": {"style": "side", "color": "#d8b060"}, "kid": True, "scale": 0.6}
CAST["prof"] = {"skin": "#8a5634", "shirt": "#2a9a8a", "shirt_detail": "collar", "shirt2": "#f4f4f4", "pants": "#3a3a4a", "hair": {"style": "bun", "color": "#1a1210"}, "glasses": True}
CAST["man"] = {"skin": "#f8f6ee", "hands": "#f8f6ee", "shirt": "#16161c", "shirt_detail": "tie", "shirt2": "#0c0c10", "pants": "#16161c", "shoes": "#0c0c10", "hair": {"style": "bald"}, "hat": {"type": "tophat", "color": "#121218", "color2": "#8a1a22"}, "faceless": True, "stretch": [0.86, 1.5, 0.86], "scale": 1.25}
FAM = ("mom", "dad", "nora", "theo", "sam")
WAL = "#c8b48a"
# the kitchen: a table seen from the front, chairs behind and at the ends
def din(*p, n=4, night=False, plates=True, **k):
    ch = [(-2.0, -2.0, 90), (2.0, -2.0, -90), (-0.75, -2.9, 0), (0.75, -2.9, 0)][:n]
    return R("home", P("table", 0, -2.0, w=2.8, d=1.2), *[P("chair", x, z, rot=r) for x, z, r in ch], *([q for x, z in ((-1.1, -2.0), (1.1, -2.0), (-0.5, -2.35), (0.5, -2.35)) for q in plate(x, z)] if plates else []), P("cupboard", 3.6, -4.0), *p, bare=True, night=night, wall=WAL, window_x=-3.0, **k)
def seated(**k):
    """The family at dinner; k: who=dict(...) of changes"""
    base = dict(mom=dict(at=[-2.0, -2.0], yaw=90, do="sit", face="happy"), dad=dict(at=[2.0, -2.0], yaw=-90, do="sit", face="smile"), nora=dict(at=[-0.75, -2.9], do="sit", face="smile"), theo=dict(at=[0.75, -2.9], do="sit", face="happy"), sam=dict(at=[1.55, -3.3], yaw=-10, do="hold", holds="plate", face="neutral"))
    out = []
    for w, d in base.items():
        if w in k and k[w] is None: continue
        d = dict(d, **k.get(w, {})); out.append(dict(who=w, **d))
    return out
TBL = X([0, 2.1, 2.9], [0, 1.25, -2.4], [0, 2.0, 2.3], fov=44)
HAL = lambda *p, **k: R("home", *p, bare=True, wall="#a89a8a", **k)
BED = lambda *p, **k: R("home", P("bed", 0, -2.9), P("shelf", 2.6, -4.2), *p, bare=True, night=True, wall="#6a86a8", window_x=-2.4, **k)
FIN = lambda *p, **k: R("home", P("table", 0, -2.2, w=1.2, d=0.8), P("chair", -1.0, -2.2, rot=90), *p, bare=True, wall="#8a8a72", **k)
def nrue(*p, **k): return dict(type="street", night=True, pieces=list(p), **k)
def shoes(x, z, y=0.0, s=1.0): return [B(x + sx * 0.13 * s, z, 0.17 * s, 0.12 * s, 0.34 * s, y, "#7a3a2a") for sx in (-1, 1)] + [B(x + sx * 0.13 * s, z - 0.09 * s, 0.17 * s, 0.1 * s, 0.16 * s, y + 0.12 * s, "#7a3a2a") for sx in (-1, 1)]
def bat(x, z, y=0.0): return [B(x, z, 0.12, 0.7, 0.12, y + 0.35, "#c89050"), B(x, z, 0.08, 0.35, 0.08, y, "#a87038")]
def photo(who=("mom", "dad", "nora_p", "sam_cap")):
    """The beach photo: a frame close to the camera, the family inside. -> (set, actors, cam)"""
    X0 = {"mom": -0.95, "dad": -0.3, "nora_p": 0.4, "sam_cap": 1.02}
    st = dict(type="beach", pieces=[B(0, 1.2, 3.3, 0.16, 0.05, 0.02, "#fbf8f0"), B(0, 1.2, 3.3, 0.16, 0.05, 2.36, "#fbf8f0"), *[B(sx * 1.72, 1.2, 0.18, 2.5, 0.05, 0.02, "#fbf8f0") for sx in (-1, 1)]])
    return st, [A(w, [X0[w], 0], face="happy", do="idle") for w in who], X([0, 1.35, 4.9], [0, 1.25, 0], [0, 1.35, 4.4], fov=36)
def book(lines, wet=None):
    """The black book, open: names on a page."""
    p = [B(0, -1.05, 2.5, 2.7, 0.06, 0.2, "#16161c"), B(0, -1.0, 2.2, 2.4, 0.04, 0.35, "#f6f0e0")] + [TXT(t, 0, -0.95, 2.3 - 0.42 * i, 1.3, 0.34, "#22222c", "#f6f0e0") for i, t in enumerate(lines)]
    if wet is not None: p += [TXT("SAM", 0, -0.95, 2.3 - 0.42 * wet, 0.9, 0.3, "#b8c0d0", "#f6f0e0"), *[B(-0.35 + 0.22 * j, -0.94, 0.05, 0.24 + 0.08 * (j % 2), 0.01, 2.0 - 0.42 * wet, "#a8b8d0") for j in range(4)]]
    return R("home", *p, bare=True, night=True, wall="#3a3a4a")
BKC = X([0.3, 1.6, 2.5], [0, 1.5, -1.0], [0.2, 1.6, 1.8], fov=44)
