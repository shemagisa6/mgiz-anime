"""The « door » film: Leo, Zoe, Ben the baker, Mom, Dad, Grandma, the mayor; <name>_m = the mirrored twin (everything on the other side)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_film import *
hero("lit")
CAST["leo"] = {"skin": "#f0c8a0", "shirt": "#f0802a", "shirt_detail": "number", "shirt2": "#fff4d8", "pants": "#2a4a7a", "shoes": "#f4f4f4", "hair": {"style": "swoop", "color": "#5a3418", "color2": "#7a4a24"}, "freckles": True, "kid": True, "scale": 0.8}
CAST["leo_p"] = dict(CAST["leo"], shirt="#6aa8e0", shirt_detail="stripes", shirt2="#ffffff", pants="#6aa8e0", shoes="#e04a4a")  # pajamas
CAST["zoe"] = {"skin": "#8a5634", "shirt": "#8a4ac8", "shirt_detail": "star", "shirt2": "#ffe060", "pants": "#3a3a4a", "shoes": "#f0b030", "hair": {"style": "bob", "color": "#17110e"}, "hat": {"type": "star", "color": "#ffd030"}, "kid": True, "scale": 0.8}
CAST["zoe_n"] = {k: v for k, v in CAST["zoe"].items() if k != "hat"}
CAST["ben"] = dict(CAST["boulanger"])
CAST["mom"] = {"skin": "#f0c8a0", "shirt": "#3aa08a", "shirt_detail": "open", "shirt2": "#f6ecd8", "pants": "#4a3a5a", "hair": {"style": "ponytail", "color": "#7a4a24"}}
CAST["dad"] = {"skin": "#e8b88c", "shirt": "#7a4a8a", "shirt_detail": "buttons", "shirt2": "#f4ecd8", "pants": "#3a3a4a", "hair": {"style": "short", "color": "#3a2414"}, "beard": "#3a2414", "scale": 1.05}
CAST["prof"] = {"skin": "#8a5634", "shirt": "#2a9a8a", "shirt_detail": "collar", "shirt2": "#f4f4f4", "pants": "#3a3a4a", "hair": {"style": "bun", "color": "#1a1210"}, "glasses": True}
CAST["gran"] = dict(CAST["mamie"]); CAST["ice"] = dict(CAST["papi"], shirt="#6a8ab0", shirt2="#e8f0f8")
for w in ("leo", "leo_p", "zoe", "ben", "mom", "dad", "prof", "gran", "maire", "ice"): CAST[w + "_m"] = dict(CAST[w], stretch=[-1, 1, 1])
CAST["gran_m"]["shirt"] = "#c83a4a"; CAST["zoe_mn"] = dict(CAST["zoe_n"], stretch=[-1, 1, 1])
BLU, GRE, RED_ = "#2a6ac8", "#2f9e4a", "#c8323a"
def dr(name, x=0, z=-4.35, c=BLU, h=2.35, w=1.25, open=0, s=1.0, locks=0, chains=0, handle=True, mirror=True):
    """A name door. open: 0 shut .. 1 wide open (black behind). The name is drawn backward."""
    w, h = w * s, h * s; t = name[::-1] if mirror else name
    p = [B(x + k * (w / 2 + 0.07), z, 0.14, h + 0.14, 0.2, 0, "#f4f0e4") for k in (-1, 1)] + [B(x, z, w + 0.28, 0.14, 0.2, h, "#f4f0e4")]
    if open: p += [B(x, z - 0.05, w, h, 0.04, 0, "#050508"), B(x - w / 2 - 0.02, z + w * 0.45 * open + 0.05, 0.08, h, w * 0.9 * open, 0, c)]
    else:
        p += [B(x, z, w, h, 0.1, 0, c), *[B(x + k * w * 0.23, z + 0.055, w * 0.34, h * 0.3, 0.02, h * 0.1, shade(c)) for k in (-1, 1)], TXT(t, x, z + 0.09, h * 0.8, w * 0.86, 0.42 * s, "#ffffff")]
        if handle: p += [B(x + w * 0.38, z + 0.12, 0.13 * s, 0.13 * s, 0.13 * s, h * 0.46, "#ffc828")]
    p += [q for i in range(locks) for q in (B(x - w * 0.36, z + 0.1, 0.17, 0.13, 0.07, 0.12 + 0.2 * i, "#c8a040"), B(x - w * 0.36, z + 0.1, 0.1, 0.06, 0.05, 0.25 + 0.2 * i, "#8a8a92"))]
    p += [B(x, z + 0.13, w + 0.5, 0.07, 0.07, 0.2 + i * (h - 0.4) / max(1, chains - 1), "#8a8a96", rot=0) for i in range(chains)]
    return p
def shade(c): return "#" + "".join(f"{int(int(c[i:i + 2], 16) * .82):02x}" for i in (1, 3, 5))
ROOM = lambda *p, **k: R("home", *p, bare=True, night=True, wall="#7a8ab8", window_x=-3.4, **k)
DAY = lambda *p, **k: R("home", *p, bare=True, wall="#a8b8d8", window_x=-3.4, **k)
CAVE = lambda *p, **k: dict(type="room", style="hall", furnish=False, wall="#5a5a66", wall_texture="plaster", floor="#4a4a52", night=True, window_x=30, pieces=list(p), **k)
KI = lambda *p, **k: R("home", P("table", 0, -2.0, w=2.0, d=0.9), P("cupboard", 3.4, -4.0), *p, bare=True, wall="#f0d8a0", window_x=-3.0, **k)
BAKE = lambda *p, **k: R("bakery", *p, **k)
def nrue(*p, **k): return dict(type="street", night=True, pieces=list(p), **k)
def full(who, d=1.15, **k): return C("full", who, yaw=0, dist=d, **k)
def cl(who, d=1.1, **k): return C("close", who, yaw=0, dist=d, **k)
def knock(w="Knock Knock Knock"):  # three knocks, the picture shakes a little
    i = W(w, (L.S[-1]["w"] + 1) if L.S else 0)
    return i, [F("shake", i + k, dur=0.22, amount=0.04) for k in range(3)], [N("thud", i + k) for k in range(3)]
DC = X([0.5, 1.6, -0.3], [0, 1.35, -4.3], [0.25, 1.5, -1.1], fov=44)   # looking at the door
def sign(t, y=1.9, w=3.4, z=-1.0, c="#f4e8c8", ink="#3a2a1a"): return [B(0, z - 0.05, w + 0.4, 1.0, 0.1, y - 0.5, c), TXT(t, 0, z + 0.03, y, w, 0.62, ink), *[B(k * (w / 2 - 0.1), z - 0.1, 0.16, y - 0.4, 0.12, 0, "#7a5a3a") for k in (-1, 1)]]
def lake(ice=True): return [B(0, -6.0, 16, 0.05, 8, 0.01, "#bfe4f8" if ice else "#2a78b8")]
