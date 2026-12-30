import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_new import *
H = {"skin": "#d8a070", "shirt": "#c82a3a", "shirt_detail": "hoodie", "pants": "#2a3a5a", "shoes": "#5a3a22", "hair": {"style": "short", "color": "#1a1210"}, "hat": {"type": "beanie", "color": "#2a6ac8"}}
star(H, ("#1a1210", "bob", "#6a5ac8"), daisy={"skin": "#d8a070", "shirt": "#f07aa0", "shirt_detail": "dots", "shirt2": "#ffffff", "pants": "#7a4ac8", "hair": {"style": "pigtails", "color": "#1a1210"}, "kid": True, "scale": 0.66})
CAST["daisy_f"] = dict(CAST["daisy"], skin="#b8d0e8")
def sm(x, z, s=1.0, what=None, turn=0, cry=False):  # snowman, optional item, turn = head turned (sideways face)
    W_ = "#f8fbff"; o = [B(x, z, 0.8 * s, 0.62 * s, 0.7 * s, 0, W_), B(x, z, 0.6 * s, 0.5 * s, 0.54 * s, 0.58 * s, W_), B(x, z, 0.46 * s, 0.42 * s, 0.44 * s, 1.04 * s, W_)]
    fz = z + 0.225 * s; o += [B(x + dx * s, fz, 0.06 * s, 0.07 * s, 0.02, 1.28 * s, "#101018") for dx in (-0.1, 0.1)] + [B(x, fz + 0.06 * s, 0.06 * s, 0.06 * s, 0.16 * s, 1.18 * s, "#f08020")]
    o += [B(x, z + 0.275 * s, 0.05 * s, 0.05 * s, 0.02, (0.68 + 0.14 * i) * s, "#101018") for i in range(3)] + [B(x + k * 0.46 * s, z, 0.4 * s, 0.045 * s, 0.045 * s, 0.86 * s, "#5a3a22") for k in (-1, 1)]
    if what == "hat": o += [B(x, z, 0.5 * s, 0.2 * s, 0.48 * s, 1.44 * s, "#ffd030"), B(x, z, 0.3 * s, 0.14 * s, 0.3 * s, 1.62 * s, "#ffd030"), B(x, z, 0.1 * s, 0.1 * s, 0.1 * s, 1.76 * s, "#ffffff"), B(x + 0.2 * s, z + 0.2 * s, 0.08 * s, 0.09 * s, 0.08 * s, 1.36 * s, "#e8a010")]
    if what == "scarf": o += [B(x, z, 0.54 * s, 0.12 * s, 0.52 * s, 1.0 * s, "#d8202c"), B(x + 0.16 * s, z + 0.29 * s, 0.13 * s, 0.4 * s, 0.05 * s, 0.64 * s, "#d8202c")]
    if what == "glasses": o += [B(x + dx * s, fz + 0.012, 0.15 * s, 0.13 * s, 0.015, 1.25 * s, "#1a1a2a") for dx in (-0.1, 0.1)] + [B(x + dx * s, fz + 0.02, 0.1 * s, 0.08 * s, 0.015, 1.275 * s, "#a8d8f0") for dx in (-0.1, 0.1)]
    if what == "pipe": o += [B(x + 0.13 * s, fz + 0.08 * s, 0.05 * s, 0.04 * s, 0.18 * s, 1.1 * s, "#4a2a18"), B(x + 0.13 * s, fz + 0.17 * s, 0.1 * s, 0.13 * s, 0.09 * s, 1.1 * s, "#4a2a18")]
    if cry: o += [dict(type="box", at=[x + dx * s, fz + 0.01], w=0.045 * s, h=0.16 * s, d=0.02, y=1.12 * s, color="#4ab0ff", glow=0.3) for dx in (-0.1, 0.1)]
    return o
SNOW = lambda *p, **k: dict(type="snow", pieces=list(p), **k)
IT = ["pipe", "scarf", "glasses", None]
def crowd(n, last=None): return [q for i in range(n) for q in sm(-3.2 + 1.07 * (i % 7), -1.2 - 1.5 * (i // 7), 0.9, IT[i % 4])]
CR = X([0.4, 1.8, 4.6], [0, 1.0, -1.6], [0.2, 1.6, 3.6])
shot(0, SNOW(*crowd(12)), "SPOOKY", [], X([0.5, 1.6, 4.2], [0, 1.0, -1.6], [0.2, 1.3, 2.4]), [HOOK("WE NEVER BUILD THEM", 92, 0.06), F("snow")], [N("sting", gain=0.6)])
shot("But every winter they", rue(*sm(-0.9, -0.6, 1, "scarf"), *sm(0.9, -0.8, 1, "pipe")), "OVERCAST", [], X([0.3, 1.4, 4.0], [0, 1.0, -0.6], [0.2, 1.3, 3.2]), [F("snow")], [N("creak", "come back")])
shot("Nobody sees who makes", SNOW(*crowd(12), night=True), "NIGHT", [], X([-1.6, 1.6, 4.0], [-0.6, 1.0, -1.6], [1.0, 1.5, 3.6]), [F("snow")], [N("tick", "makes them"), N("thud", "there they are")])
shot("Looking at the houses", SNOW(*sm(0, 0, 1.2, "glasses")), "SPOOKY", [], X([0.3, 1.5, 2.2], [0, 1.4, 0], [0.1, 1.45, 1.3]), [F("snow")], [N("heartbeat", "the houses")])
shot("Last year there were", SNOW(*crowd(12)), "OVERCAST", [], CR, [T("12", "were twelve", y=0.1, size=180)], [N("tick", "were twelve")])
shot("This year there are", SNOW(*crowd(13)), "SPOOKY", [], CR, [T("13", "are thirteen", y=0.1, size=180)], [N("sting", "are thirteen")])
shot("They all have something", SNOW(*sm(-1.0, 0, 1, "pipe"), *sm(0, 0, 1, "scarf"), *sm(1.0, 0, 1, "glasses")), "OVERCAST", [], X([-1.2, 1.5, 2.2], [-0.8, 1.1, 0], [1.1, 1.5, 2.1], [0.9, 1.1, 0]), [], [N("pop", "A pipe"), N("pop", "red scarf"), N("pop", "of glasses")])
shot("And the old people", SNOW(*sm(0.8, -0.4, 1, "scarf"), *sm(-1.9, -1.2, 1, "glasses")), "OVERCAST", [A("mamie", [-0.4, 0], yaw=40, do="wave", face="sad")], two(-0.2, 1.7, 0.1, x=0.15), [F("snow")], [N("chime", "by name")])
shot("That's my brother's pipe", SNOW(*sm(0.75, -0.2, 1, "pipe")), "OVERCAST", [A("papi", [-0.45, 0], yaw=40, do="point", talk=True, face="sad")], two(-0.1, 1.6, 0.2, x=0.15), [F("snow")], [N("sting", "brother's pipe")])
shot("He went out to", SNOW(*sm(0, 0, 1.1, "pipe")), "SPOOKY", [], X([0.4, 1.5, 1.9], [0, 1.25, 0], [0.2, 1.4, 1.2]), [F("snow"), T("60 YEARS AGO", "Sixty years", y=0.1, size=110)], [N("heartbeat", "Sixty years")])
WIN = [B(0, -3.9, 1.8, 1.6, 0.05, 1.0, "#cfe4f8"), B(0, -3.86, 0.08, 1.6, 0.06, 1.0, "#7a4a2a"), B(0, -3.86, 1.9, 0.08, 0.06, 1.8, "#7a4a2a"), B(0, -3.86, 1.9, 0.1, 0.12, 0.95, "#7a4a2a")]
shot("So here when it", NU(*WIN, wall="#b89a7a"), "INDOOR_COOL", [A("moi", [-0.4, -3.1], yaw=170, face="sad"), A("daisy", [0.5, -3.0], yaw=190)], X([0.6, 1.7, 0.2], [0, 1.2, -3.4], [0.4, 1.6, -0.4]), [], [N("tick", "stay inside"), N("thud", "Always")])
shot("This morning I counted", SNOW(*crowd(13)), "MORNING", [A("moi", [0.4, 1.2], yaw=170, do="point")], X([1.6, 1.8, 4.4], [0, 1.0, -0.8], [1.3, 1.7, 3.8]), [], [N("tick", "counted them")])
shot("Fourteen", SNOW(*crowd(13), *sm(0, 0.5, 0.55, "hat")), "SPOOKY", [], X([0.3, 1.2, 3.2], [0, 0.7, 0], [0.1, 1.0, 2.4]), [T("14", y=0.1, size=200), F("shake", dur=0.3, amount=0.03)], [N("sting", "Fourteen")])
shot("The new one was", SNOW(*sm(0, 0, 0.55, "hat"), *sm(-1.1, -0.6, 1, "scarf"), *sm(1.1, -0.6, 1, "pipe")), "OVERCAST", [], X([0.3, 1.0, 2.6], [0, 0.7, 0], [0.2, 0.9, 1.9]), [F("snow")], [N("tick", "very small")])
shot("It had a yellow", SNOW(*sm(0, 0, 0.7, "hat")), "SPOOKY", [], X([0.3, 1.2, 1.3], [0, 1.05, 0], [0.15, 1.15, 0.9]), [], [N("ding", "yellow hat"), N("chime", "little bell")])
shot("I know that hat", SNOW(), "OVERCAST", [A("moi", [0, 0], face="shocked")], cl("moi", 1.0), [F("snow")], [N("heartbeat", "that hat"), N("tick", "Grandma made it")])
CAST["daisy_h"] = dict(CAST["daisy"], hat={"type": "beanie", "color": "#ffd030"})
shot("It's my sister Daisy's", rue(), "DREAM", [A("daisy_h", [0, 0], do="dance", face="happy")], up("daisy_h", 0.2, 1.25), [F("sparkles")], [N("sting", "Daisy's hat")])
shot("I ran home I", rue(), "OVERCAST", [A("moi", [-1.8, 0], to=[1.6, 0], do="run", speed=2.8, talk=True, face="scared")], C("full", "moi", yaw=0, dist=1.2), [F("snow")], [N("thud", "I ran"), N("creak", "opened the door")])
KIT = lambda *p, **k: R("home", P("table", 0, -1.6, w=1.4, d=0.8), P("cup", 0.1, -1.5, y_offset=0.96), *p, bare=True, wall="#e8c890", **k)
KC = X([0.2, 1.5, 0.8], [0, 1.15, -2.2], [0.1, 1.4, 0.2])
shot("And Daisy was in", KIT(), "INDOOR_WARM", [A("daisy", [0, -2.4], y=0.35, do="eat", face="happy", events=[E("What she said", do="shrug", face="confused", talk=True)])], KC, [], [N("chime", "in the kitchen"), N("boing", "she said")])
shot("I hugged her I", SAL(), "INDOOR_WARM", [A("moi", [-0.32, -1.8], yaw=55, do="reach", face="laugh"), A("daisy", [0.35, -1.8], yaw=-50, face="smile")], two(-1.8, 1.2, 0.0), [F("hearts")], [N("chime", "I laughed"), N("tick", "almost cried")])
shot("But she was cold", SAL(), "INDOOR_COOL", [A("daisy_f", [0, -1.8], face="neutral")], cl("daisy_f", 1.15), [], [N("heartbeat", "was cold"), N("sting", "Really cold")])
shot("And there was water", KIT(*[B(x, z, w, 0.025, d, 0.0, "#5ab8f0") for x, z, w, d in ((0, -2.2, 1.7, 1.0), (0.5, -1.5, 0.9, 0.7), (-0.6, -1.6, 0.7, 0.5))]), "INDOOR_COOL", [A("daisy_f", [0, -2.5], y=0.35, do="sit", face="neutral")], X([0.7, 1.5, 0.9], [0, 0.4, -1.9], [0.5, 1.2, 0.3]), [], [N("tick", "the floor"), N("sting", "her chair")])
shot("I looked out the", NU(*WIN, wall="#8a7a6a"), "INDOOR_COOL", [A("moi", [0, -3.0], yaw=180, face="scared")], X([0.9, 1.7, -0.4], [0, 1.4, -3.6], [0.6, 1.65, -1.0]), [], [N("tick", "the window")])
shot("In the field the", SNOW(*sm(0, 0, 0.7, "hat"), *sm(-1.2, -1.0, 1, "scarf"), *sm(1.2, -1.0, 1, "pipe")), "SPOOKY", [], X([-0.9, 1.1, 2.2], [0, 0.9, 0], [0.0, 1.05, 1.5]), [F("snow")], [N("creak", "turned its head")])
shot("And it was crying", SNOW(*sm(0, 0, 0.7, "hat", cry=True)), "SPOOKY", [], X([0.1, 1.1, 1.1], [0, 0.98, 0], [0.02, 1.05, 0.75]), [F("snow")], [N("sting", "was crying")])
end_card(KIT(), "SPOOKY", [A("daisy_f", [0, -2.4], y=0.35, face="smile")], KC)
done("Here, we never build snowmen ⛄ (Part 1)", ["snowmen", "back", "twelve", "thirteen", "name", "brother's", "Sixty", "inside", "Fourteen", "small", "hat", "Daisy's", "cold", "water", "turned", "crying", "Subscribe"])
