"""New English Shorts (from 16/01): one hero per story, given in the story itself. star(hero, mom=...) then shot(...), then done(title, words)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib_en, lib_story as L
from lib_story import *
Y = {"kid": 2.05, "adult": 2.4, "chef": 2.95, "bun": 2.66, "hat": 3.02}
RO, VE, BL, JA, WH = "#ff4a4a", "#5af07a", "#6ac8ff", "#ffd84a", "#ffffff"
def star(hero, mom=("#5a3820", "long", "#3a8ab0"), **more):
    lib_en.new("lit"); h = dict(hero, kid=True); CAST["moi"] = h
    CAST["maman"] = {"skin": h["skin"], "shirt": mom[2], "shirt_detail": "open", "shirt2": "#f6ecd8", "pants": "#3a3a5a", "hair": {"style": mom[1], "color": mom[0]}}
    CAST["papa"] = {"skin": h["skin"], "shirt": "#4a7a5a", "shirt_detail": "buttons", "shirt2": "#f4ecd8", "pants": "#4a3a2a", "hair": {"style": "short", "color": h["hair"]["color"]}, "beard": h["hair"]["color"], "scale": 1.05}
    CAST["prof"] = {"skin": "#8a5634", "shirt": "#2a9a8a", "shirt_detail": "collar", "shirt2": "#f4f4f4", "pants": "#3a3a4a", "hair": {"style": "bun", "color": "#1a1210"}, "glasses": True}
    CAST.update(more)
def shot(w, *a, **k):  # phrases are searched after the shot before
    if isinstance(w, str): w = L.W(w, (L.S[-1]["w"] + 1) if L.S else 0)
    L.shot(w, *a, **k)
def done(title, words): lib_en.done(title, words)
def rue(*p, **k): return dict(type="street", pieces=list(p), **k)
def nrue(*p, **k): return dict(type="street", night=True, pieces=list(p), **k)
def place(*p, **k): return dict(type="square", pieces=list(p), **k)
def up(who, h=0.3, d=1.25, **k): return C("medium", who, yaw=0, aim_y=h, dist=d, **k)
def cl(who, d=1.05, **k): return C("close", who, yaw=0, dist=d, **k)
def two(z=0, d=1.5, h=0.25, x=0, **k): return C("medium", [x, z], yaw=0, dist=d, aim_y=h, **k)
SAL = lambda *p, **k: R("home", *p, **k)
NU = lambda *p, **k: R("home", *p, bare=True, **k)
NOIR = lambda *p, **k: R("home", *p, night=True, bare=True, wall="#6a6a90", window_x=30, **k)
LIT = lambda *p, **k: R("home", P("bed", 0, -2.9), *p, bare=True, night=True, wall="#6a86a8", window_x=-2.2, **k)
def hall(n=6, night=True): return dict(type="room", style="hall", furnish=False, wall="#6a6a80", wall_texture="plaster", floor="#4a4a56", night=night, window_x=30, pieces=[B(-1.6 + 0.62 * i, -2.6, 0.62, 0.3 * (i + 1), 1.8, 0, "#7a5a3a" if i % 2 else "#6a4a2a") for i in range(n)])
def end_card(set, look, actors, cam, text="PART 2?"): shot("Subscribe", set, look, actors, cam, [T(text, "Subscribe", size=130, y=0.08)], [N("pop", "Subscribe")])
