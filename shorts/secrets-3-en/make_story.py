import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en; lib_en.new("secrets")
from lib_story import *
Y = {"kid": 2.0, "adult": 2.36, "chef": 2.75, "bun": 2.62, "hat": 2.85}
def num(n, x, z, h="adult", color="#ffd84a", s=1.0): return TXT(str(n), x, z, Y[h], 0.5 * s, 0.5 * s, color)
M = CAST["moi"]
CAST["moi_f"] = dict(M, skin="#d8d0d8", shirt="#b8d8a0", hands="#d8d0d8", pants="#b0a8c0", hair=dict(M["hair"], color="#8a8a98", color2="#a8a8b8")) # fading away
CAST["bebe"] = dict({k: v for k, v in CAST["lea"].items()}, scale=0.5)
RED, WH = "#ff5a5a", "#ffffff"
def rue(*p, **k): return dict(type="street", pieces=list(p), **k)
CHB = lambda *p, **k: R("home", P("bed", 0, -2.8), *p, bare=True, night=True, wall="#7a8ac0", window_x=-3.2, **k)
MAI = lambda *p, **k: R("hall", *p, **k)
SAL = lambda *p, **k: R("home", *p, bare=True, wall="#f0c8d8", **k)
LV = [P("table", 0, -1.4, w=1.7, d=1.0), B(0, -1.4, 1.3, 0.12, 0.8, 0.96, "#7a2a2a"), *[B(sx * 0.32, -1.4, 0.6, 0.06, 0.72, 1.07, "#f4ecd8") for sx in (-1, 1)], *[B(sx * 0.32, -1.66 + 0.1 * i, 0.44, 0.012, 0.03, 1.13, "#5a5a6a") for sx in (-1, 1) for i in range(6)]]
def page(last): # the big book, with the last line
    p = [B(0, -1.0, 1.9, 2.0, 0.05, 0.45, "#f4ecd8"), B(0, -0.97, 0.03, 2.0, 0.03, 0.45, "#c8b890"), *[TXT(t, x, -0.95, y, 0.6, 0.18, "#2a2a3a", "#f4ecd8") for t, x, y in (("LILY", -0.36, 2.1), ("THOMAS", 0.36, 2.1), ("EMMA", -0.36, 1.76), ("LUCAS", 0.36, 1.76), ("ZOE", -0.36, 1.42), ("ADAM", 0.36, 1.42), ("JADE", -0.36, 1.08))]]
    return R("hall", *p, *([TXT("ME", 0.36, -0.94, 1.08, 0.5, 0.26, "#d8323c", "#f4ecd8")] if last else [B(0.36, -0.955, 0.6, 0.03, 0.01, 1.0, "#c8202c")]), bare=True)
PC = X([0.3, 1.6, 2.6], [0, 1.45, -1.0], [0.15, 1.45, 2.0], fov=44)
def up(who, h=0.4, d=1.15, **k): return C("medium", who, yaw=0, aim_y=h, dist=d, **k)
shot(0, rue(num(1, -1.25, -0.9), num(1, 1.25, -0.9, "bun")), "MORNING", [A("moi_f", [0, 0.6], do="scared", face="scared"), A("papi", [-1.25, -0.9], face="worried", look=0.8), A("mamie", [1.25, -0.9], face="worried", look=-0.8)], C("medium", "moi_f", yaw=0, angle="straight", dist=1.15, aim_y=0.15), [HOOK("I'M FADING", 135)], [N("sting", gain=0.6)])
shot("And the mayor", MAI(num(1, 0, -2.4, "hat")), "SPOOKY", [A("moi_f", [0, -1.3], face="shocked"), A("maire", [0, -2.4], to=[0, 0.3], speed=1.6, face="neutral")], X([1.9, 1.6, 0.6], [0, 1.2, -1.3], [1.6, 1.5, 0.3], fov=52), [F("flash", "right through", dur=0.3), F("sparkles", on="moi_f")], [N("sting", "right through")])
shot("My hands were", MAI(), "INDOOR_COOL", [A("moi_f", [0, -1.4], do="hold", face="shocked")], C("close", "moi_f", yaw=0, angle="high"), [F("sparkles", on="moi_f")], [N("heartbeat", "turning clear")])
shot("I could see", MAI(P("carpet", 0, 0)) if False else MAI(), "INDOOR_COOL", [A("moi_f", [0, -1.4], do="shiver", face="scared")], C("full", "moi_f", yaw=0, dist=0.95), [F("sparkles", on="moi_f")], [N("tick", "the floor")])
shot("Somebody stopped believing", MAI(num(0, 0, -1.8, "adult", WH)), "DARK", [A("maman", [0, -1.8], do="talk", face="scared", talk=True)], up("maman"), [], [N("thud", "stopped believing")])
VILLE = [("papi", -1.9, -1.0, 5, "adult"), ("boulanger", -0.65, -1.4, 4, "chef"), ("mamie", 0.65, -1.3, 1, "bun"), ("lea", 1.9, -1.0, 1, "kid")]
shot("So we checked", dict(type="square", pieces=[num(n, x, z, h) for w_, x, z, n, h in VILLE]), "OVERCAST", [A(w_, [x, z], face="worried") for w_, x, z, n, h in VILLE], X([0, 2.0, 5.6], [0, 1.7, -1.1], [0, 2.0, 4.8], fov=46), [], [N("tick", "whole town")])
shot("The baker still", R("bakery", num(4, 0.4, -2.0, "chef", s=1.2)), "INDOOR_WARM", [A("boulanger", [0.4, -2.0], face="worried", do="hold", holds="bread")], X([0.4, 1.75, 2.3], [0.4, 1.7, -2.0], [0.4, 1.75, 1.9]), [], [N("ding", "had four")])
shot("Grandma Rose still", R("home", num(1, 0, -2.2, "bun", s=1.2), wall="#d8c0e0"), "INDOOR_WARM", [A("mamie", [0, -2.2], face="sad", do="headshake")], up("mamie", 0.45, 1.25), [], [N("ding", "had one")])
shot("They were all", rue(), "OVERCAST", [A("moi_f", [0, 0.8], do="wave", face="worried")], C("wide", [0, -0.6], yaw=0, dist=0.8), [], [N("pop", "the secret"), N("heartbeat", "see me anymore")], crowd=CROWD(9, (0, -2.2), 6, 1.4, ("idle", "talk"), ("neutral", "smile"), yaw=180))
shot("Nobody except Lily", rue(num(1, 0, 0, "kid")), "GOLDEN", [A("lea", [0, 0], face="shocked")], up("lea", 0.38, 1.12), [], [N("chime", "except Lily")])
shot("It's not them", rue(num(1, 0, 0, "kid")), "GOLDEN", [A("lea", [0, 0], do="headshake", face="sad", talk=True, events=[E("It's you", do="point", face="worried")])], up("lea", 0.3, 1.0), [], [N("sting", "It's you")])
shot("And then I remembered", rue(), "OVERCAST", [A("moi_f", [0, 0], do="think", face="worried")], C("close", "moi_f", yaw=0), [], [N("heartbeat", "I remembered")])
CL = [P("table", x, -0.8, w=1.2, d=0.7) for x in (-1.0, 1.0)]
PHO = [B(0, -1.0, 1.25, 1.5, 0.04, 0.75, "#ffffff"), B(0, -0.98, 1.05, 1.0, 0.02, 1.15, "#ffd8a8")]
shot("That week at school", R("home", *PHO, TXT("BABY LILY", 0, -0.96, 0.86, 0.9, 0.2, "#e8508a", "#ffffff"), bare=True, wall="#8ab0a0"), "INDOOR_WARM", [A("bebe", [0, -0.75], y=1.17, do="wave", face="happy")], X([0.2, 1.6, 2.3], [0, 1.5, -1.0], [0.1, 1.55, 1.8]), [F("hearts")], [N("pop", "baby picture")])
shot("I looked everywhere", R("home", P("chest", 0.75, -2.0, open=0.9), B(-1.0, -1.5, 0.5, 0.12, 0.4, 0, "#c8a878"), B(-0.8, -1.1, 0.4, 0.1, 0.5, 0, "#8a5a3a"), night=True), "INDOOR_COOL", [A("moi", [0, -1.6], yaw=30, do="look_around", face="worried")], C("full", "moi", yaw=0, dist=1.05), [], [N("tick", "looked everywhere")])
shot("I didn't have one", R("home", *PHO[:1], B(0, -0.98, 1.05, 1.0, 0.02, 1.15, "#3a3a48"), TXT("?", 0, -0.94, 1.65, 0.6, 0.7, "#ffffff"), bare=True, wall="#5a6a80"), "DARK", [], X([0.2, 1.6, 2.3], [0, 1.5, -1.0], [0.1, 1.55, 1.6]), [], [N("thud", "didn't have one")])
shot("And that night in", CHB(), "NIGHT", [A("moi", [0, -2.8], y=0.55, do="lie", face="sad")], X([0.7, 2.4, -0.1], [0, 0.8, -3.1], [0.45, 2.1, -0.9]), [], [N("tick", "in my bed")])
shot("maybe I'm not", CHB(), "DARK", [A("moi", [0, -1.4], face="sad", do="sad")], C("close", "moi", yaw=0), [], [N("sting", "not real")])
shot("It was me", rue(), "SPOOKY", [A("moi_f", [0, 0], face="shocked")], C("extreme", "moi_f", yaw=0, angle="straight"), [F("shake", "It was me", dur=0.4, amount=0.03)], [N("thud", "It was me")])
shot("I was the one", rue(), "SPOOKY", [A("moi_f", [0, 0], do="sad", face="cry")], C("medium", "moi_f", yaw=0), [F("sparkles", on="moi_f")], [N("heartbeat", "stopped believing")])
FOG = lambda h: [B(0, 0.5 - 0.02 * i, 2.6 - 0.2 * i, h / 3, 0.04, h / 3 * i, "#cfd4e4") for i in range(3)]
shot("My feet were gone", rue(), "SPOOKY", [A("moi_f", [0, 0], y=-0.32, face="scared", do="shiver")], X([0.6, 1.3, 3.2], [0, 0.7, 0], [0.4, 1.2, 2.6]), [F("sparkles", on="moi_f"), F("dust", on="moi_f")], [N("thud", "feet were gone")])
shot("Then my legs", rue(num(1, 0.6, -0.1, "kid")), "SPOOKY", [A("moi_f", [-0.5, 0], y=-0.7, yaw=30, do="reach", face="scared"), A("lea", [0.6, -0.1], yaw=-50, face="scared", do="reach")], X([0.1, 1.5, 4.4], [0.05, 1.05, 0], [0.1, 1.4, 3.8]), [F("sparkles", on="moi_f")], [N("sting", "went right through")])
shot("What's your favorite", rue(num(1, 0, 0, "kid")), "SPOOKY", [A("lea", [0, 0], do="talk", face="cry", talk=True)], C("close", "lea", yaw=0), [], [N("tick", "favorite food")])
shot(W("Fries"), rue(), "SPOOKY", [A("moi_f", [0, 0], y=-0.7, face="sad", do="talk", talk=True)], X([0.2, 1.1, 2.2], [0, 0.75, 0], [0.1, 1.05, 1.8]), [T("FRIES", "Fries", size=130)], [N("pop", "Fries")])
shot("What are you scared", rue(num(1, 0, 0, "kid")), "SPOOKY", [A("lea", [0, 0], do="talk", face="determined", talk=True)], C("medium", "lea", yaw=0, aim_y=0.2), [], [N("tick", "scared of")])
shot("The dark And", rue(), "SPOOKY", [A("moi_f", [0, 0], y=-0.7, face="scared", do="talk", talk=True)], X([0.2, 1.05, 1.9], [0, 0.8, 0], [0.1, 1.0, 1.5]), [T("THE DARK", "The dark", size=130)], [N("pop", "The dark")])
shot("And who do you", rue(num(1, 0, 0, "kid")), "SUNSET", [A("lea", [0, 0], face="worried", talk=True, do="talk")], C("close", "lea", yaw=0), [], [N("heartbeat", "you love")])
shot("I didn't answer", rue(), "SUNSET", [A("moi", [0, 0], face="embarrassed", look=0.8)], C("close", "moi", yaw=0), [F("hearts", "completely red", on="moi")], [N("chime", "completely red")])
shot("You see she", rue(num(1, 0, 0, "kid")), "SUNSET", [A("lea", [0, 0], do="point_up", face="smug", talk=True)], up("lea", 0.3, 1.05), [], [N("ding", "hide anything")])
shot("And right then", rue(), "GOLDEN", [A("moi", [0, 0], face="amazed", do="idle")], up("moi", 0.45, 1.2), [F("flash", "lit up", dur=0.4), F("sparkles")], [N("magic", "lit up")])
shot("A one", rue(num(1, 0, 0, "kid", s=1.6)), "GOLDEN", [A("moi", [0, 0], face="amazed", do="point_up")], up("moi", 0.5, 1.25), [F("sparkles")], [N("ding", "A one")])
shot("My very first", rue(num(1, 0, 0, "kid", s=1.4)), "GOLDEN", [A("moi", [0, 0], face="happy", do="hands_hips")], up("moi", 0.45, 1.1), [F("confetti")], [N("chime", "first secret")])
shot("Mom hugged me", rue(num(1, -0.28, 0.1, "kid"), num(0, 0.3, -0.12, "adult", WH)), "GOLDEN", [A("moi", [-0.28, 0.1], yaw=50, do="reach", face="love"), A("maman", [0.32, -0.12], yaw=-50, do="reach", face="cry")], C("medium", [0, 0], yaw=0, dist=1.3, aim_y=0.2), [F("hearts")], [N("chime", "so hard")])
shot("And the mayor said", rue(num(0, 0, 0, "hat", WH)), "GOLDEN", [A("maire", [0, 0], do="wave", face="surprised", talk=True)], up("maire", 0.5, 1.35), [], [N("boing", "Hi kid")])
shot("That night the", MAI(*LV, night=True), "INDOOR_WARM", [A("mamie", [-1.0, -2.5], face="smile"), A("boulanger", [1.0, -2.5], face="happy"), A("maman", [0, -2.6], face="love", do="reach")], X([0.3, 2.2, 1.9], [0, 1.4, -2.0], [0.2, 2.1, 1.3], fov=50), [], [N("thud", "the big book")])
shot("And on the last", page(True), "GOLDEN", [], PC, [F("sparkles")], [N("magic", "my name")])
shot("And my secret", rue(num(1, 0, 0, "kid"), night=True), "NIGHT", [A("moi", [0, 0], face="smug", do="cross_arms", events=[E("I'm not telling", do="headshake", face="wink")])], up("moi", 0.35, 1.1), [F("fireflies")], [N("tick", "not telling")])
shot("But I think", rue(num(1, 0.55, 0, "kid"), num(1, -0.5, 0.1, "kid"), night=True), "NIGHT", [A("moi", [-0.5, 0.1], yaw=25, face="embarrassed"), A("lea", [0.55, 0], yaw=-25, face="love")], C("medium", [0, 0], yaw=0, dist=1.35, aim_y=0.25), [F("hearts"), F("fireflies")], [N("chime", "already knows")])
shot("Subscribe", rue(num(1, 0, 0, "kid"), night=True), "NIGHT", [A("moi", [0, 0], do="wave", face="happy")], up("moi", 0.4, 1.2), [T("THE END", "Subscribe", size=130, y=0.09), F("confetti")], [N("pop", "Subscribe")])
lib_en.done("Here, your secrets show on your head 🔢 (Part 3)", ["secrets", "number", "through", "clear", "believing", "Lily", "you", "baby", "real", "me", "gone", "Fries", "dark", "love", "red", "hide", "one", "first", "Mom", "name", "Subscribe"])
