import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_new import *
H = {"skin": "#8a5634", "shirt": "#f0b820", "shirt_detail": "open", "shirt2": "#f4f4f4", "pants": "#2a3a5a", "shoes": "#d83a2a", "hair": {"style": "fade", "color": "#17110e"}}
star(H, ("#17110e", "bun", "#c84a8a"), lucy={"skin": "#8a5634", "shirt": "#f07aa0", "shirt_detail": "star", "shirt2": "#fff4d8", "pants": "#7a3ad0", "shoes": "#f4f4f4", "hair": {"style": "pigtails", "color": "#17110e"}, "kid": True, "scale": 0.62})
def st(x, z, s=0.82, c="#f4f4ff", n=4, cut=False):  # the strings of one person
    out = [dict(type="box", at=[x + dx * s, z + 0.02], w=0.022, h=9, d=0.022, y=y * s, color=c, glow=0.35) for dx, y in ((-0.43, 0.95), (0.43, 0.95), (-0.16, 0.12), (0.16, 0.12))[:n]]
    return out
shot(0, rue(*st(0, 0.5), *st(-1.25, -0.9, 1), *st(1.25, -0.9, 1)), "DAY_SUN", [A("moi", [0, 0.5], do="wave", face="worried"), A("maman", [-1.25, -0.9], face="smile"), A("papi", [1.25, -0.9], face="smile")], X([0.2, 1.3, 5.2], [0, 1.7, 0], [0.1, 1.4, 4.4]), [HOOK("STRINGS", 150, 0.08)], [N("sting", gain=0.6)])
shot("One on each wrist", rue(*st(0, 0)), "DAY_SUN", [A("moi", [0, 0], face="neutral", events=[E("One on each foot", face="worried")])], C("full", "moi", yaw=0, dist=1.05), [], [N("tick", "each wrist"), N("tick", "each foot")])
shot("They go straight up", rue(*st(0, 0), P("cloud", 0, -3, y_offset=9)), "DAY_SUN", [A("moi", [0, 0], face="worried")], X([0.2, 0.7, 2.6], [0, 1.8, 0], [0.2, 0.5, 2.8], [0, 5.5, -1.5]), [], [N("magic", "the clouds")])
shot("Nobody knows who's", dict(type="sky", trees=False, pieces=[P("cloud", -1, -4), P("cloud", 1.6, -6), *st(-0.6, -2, 1), *st(1.0, -3, 1)]), "DREAM", [], X([0, 2.6, 5], [0, 3.6, -3], [0, 3.4, 3.6], [0, 5, -3]), [T("WHO?", "holding them", y=0.12)], [N("heartbeat", "holding them")])
shot("And there's only one", place(*st(0, 0, 1)), "OVERCAST", [A("maire", [0, 0], do="point", talk=True, face="determined")], up("maire", 0.5, 1.45), [], [N("thud", "one rule")])
shot("Never look up", place(P("sign", 0, -0.6, text="DON'T LOOK UP")), "SPOOKY", [], X([0.3, 1.6, 3.2], [0, 1.85, -0.6], [0.1, 1.7, 2.4]), [T("NEVER LOOK UP", y=0.12, size=115)], [N("sting", "look up")])
shot("The strings do everything", LIT(*st(0, -1.6)), "MORNING", [A("moi", [0, -1.6], do="cheer", face="sleepy")], C("full", "moi", yaw=0, dist=1.05), [], [N("boing", "everything"), N("pop", "wake you up")])
shot("They brush your teeth", NU(*st(0, -1.8), wall="#a8d8e8"), "INDOOR_WARM", [A("moi", [0, -1.8], do="eat", face="bored")], up("moi", 0.25, 1.15), [], [N("tick", "your teeth")])
shot("They make you wave", rue(*st(-0.6, 0), *st(0.7, -0.2, 1)), "DAY_SUN", [A("moi", [-0.6, 0], yaw=30, do="wave", face="smile"), A("papi", [0.7, -0.2], yaw=-30, do="wave", face="smile")], two(0, 1.5, 0.2), [], [N("pop", "your neighbor")])
shot("Even when you hate", rue(*st(-0.6, 0), *st(0.7, -0.2, 1)), "DAY_SUN", [A("moi", [-0.6, 0], yaw=30, do="wave", face="angry"), A("papi", [0.7, -0.2], yaw=-30, do="wave", face="angry")], two(0, 1.35, 0.25), [], [N("boing", "hate your neighbor")])
shot("My little sister Lucy", rue(*st(0, 0, 0.62)), "DAY_SUN", [A("lucy", [0, 0], do="hop", face="happy")], C("full", "lucy", yaw=0, dist=1.15), [], [N("pop", "is six")])
shot("She asks too many", rue(*st(0, 0, 0.62)), "DAY_SUN", [A("lucy", [0, 0], do="talk", talk=True, face="confused")], cl("lucy", 1.2), [T("WHY?", y=0.14)], [N("pop", "too many")])
shot("This morning I heard", NOIR(door(0.3, open=0.2, glow="#ffd884")), "INDOOR_COOL", [A("moi", [0, -2.6], yaw=180, face="worried")], X([1.0, 1.7, 0.8], [0.1, 1.2, -3.4], [0.8, 1.6, 0.0]), [], [N("tick", "in her bedroom")])
shot("Snip", NU(P("rug", 0, -1.6)), "INDOOR_COOL", [A("lucy", [0, -2.0], do="hold_up", face="surprised")], cl("lucy", 1.2), [F("flash", dur=0.2)], [N("click", "Snip"), N("sting", "Snip")])
FL = [dict(type="box", at=[-0.7 + 0.45 * i, -1.0 + 0.16 * (i % 2)], w=0.03, h=0.03, d=1.0, y=0.02, color="#f4f4ff", glow=0.35, rot=30 * i) for i in range(4)]
SC = lambda x, y, z: [B(x - 0.05, z, 0.04, 0.34, 0.03, y, "#d0d4e0"), B(x + 0.05, z, 0.04, 0.34, 0.03, y, "#d0d4e0"), B(x - 0.09, z, 0.12, 0.12, 0.04, y - 0.1, "#e02a34"), B(x + 0.09, z, 0.12, 0.12, 0.04, y - 0.1, "#e02a34")]
shot("Her strings were on", NU(P("rug", 0, -1.6), *FL), "INDOOR_COOL", [A("lucy", [0, -2.0], face="surprised")], X([0.4, 2.3, 1.2], [0, 0.4, -1.4], [0.2, 2.0, 0.6]), [], [N("heartbeat", "All four")])
shot("And she had scissors", NU(P("rug", 0, -1.6), *SC(0.28, 1.0, -1.72)), "INDOOR_COOL", [A("lucy", [0, -2.0], do="hold", face="smug")], up("lucy", 0.1, 1.1), [], [N("sting", "scissors")])
shot("I waited for her", NOIR(*st(0, -1.8)), "DARK", [A("moi", [0, -1.8], face="scared")], cl("moi"), [], [N("heartbeat", "to fall")])
shot("That's what happens when", place(), "SPOOKY", [A("papi", [0, 0], do="fall", face="scared")], C("full", "papi", yaw=0, dist=1.3), [], [N("thud", "no strings"), N("tick", "told us")])
shot("But she didn't fall", NU(P("rug", 0, -1.6)), "MORNING", [A("lucy", [0, -2.0], face="amazed")], C("full", "lucy", yaw=0, dist=1.15), [], [N("chime", "didn't fall")])
shot("She took one step", NU(P("rug", 0, -1.6)), "MORNING", [A("lucy", [-0.5, -2.0], yaw=90, to=[0.6, -2.0], do="walk", speed=0.6, face="happy")], C("full", [0, -2.0], yaw=0, dist=1.1), [], [N("pop", "one step"), N("pop", "another one")])
shot("And she started dancing", rue(), "GOLDEN", [A("lucy", [0, 0], do="dance", face="laugh")], C("full", "lucy", yaw=0, dist=1.15), [F("sparkles", on="lucy")], [N("chime", "started dancing"), N("magic", "making her dance")])
shot("Try it she said", NU(*st(-0.55, -1.8), *SC(0.12, 1.0, -1.7)), "INDOOR_WARM", [A("moi", [-0.55, -1.8], yaw=40, face="worried"), A("lucy", [0.5, -1.9], yaw=-40, do="give", talk=True, face="smile")], two(-1.8, 1.4, 0.05), [], [N("tick", "the scissors")])
shot("But my hand closed", NOIR(*st(0, -1.8)), "DARK", [A("moi", [0, -1.8], do="hold_up", face="shocked")], cl("moi", 1.15), [F("shake", dur=0.3, amount=0.03)], [N("thud", "All by itself")])
WIN = [B(0, -3.9, 1.6, 1.6, 0.05, 1.0, "#9ad4f4"), B(0, -3.86, 0.08, 1.6, 0.06, 1.0, "#7a4a2a"), B(0, -3.86, 1.7, 0.08, 0.06, 1.8, "#7a4a2a")]
shot("My strings pulled me", NOIR(*WIN, *st(0, -2.9)), "DARK", [A("moi", [0, -2.9], yaw=180, do="reach", face="scared")], X([1.0, 1.7, 0.2], [0, 1.3, -3.4], [0.8, 1.6, -0.4]), [], [N("creak", "to the window"), N("click", "They locked it")])
shot("Then they locked the", NOIR(door(0.3, color="#5a3a2a", lock=True), *st(0, -3.2)), "DARK", [A("moi", [0, -3.2], yaw=180, do="turn_key")], X([1.0, 1.6, -0.6], [0.2, 1.2, -4.0], [0.8, 1.5, -1.1]), [], [N("click", "the door")])
shot("And they turned me", NOIR(*st(0, -1.9)), "SPOOKY", [A("moi", [0, -1.9], yaw=180, face="scared", events=[E("turned me around", face_to="camera")])], up("moi", 0.2, 1.15), [], [N("creak", "turned me"), N("sting", "Toward Lucy")])
shot("I'm not doing this", NOIR(*st(0, -1.9)), "DARK", [A("moi", [0, -1.9], do="reach", talk=True, face="scared")], cl("moi", 1.1), [], [N("heartbeat", "not doing this"), N("thud", "Run")])
shot("She didn't run", NOIR(), "INDOOR_COOL", [A("lucy", [0, -1.9], face="determined")], up("lucy", 0.1, 1.15), [], [N("tick", "never do")])
shot("She looked up", NOIR(), "DREAM", [A("lucy", [0, -1.9], do="point_up", face="amazed", events=[E("She smiled", face="happy")])], X([0.3, 0.5, -0.2], [0, 1.2, -1.9], [0.2, 0.4, -0.5]), [F("sparkles")], [N("sting", "looked up"), N("chime", "She smiled")])
shot("And she said Oh", NOIR(), "DREAM", [A("lucy", [0, -1.9], talk=True, face="smile")], cl("lucy", 1.05), [], [N("heartbeat", "It's you")])
end_card(NOIR(*st(0, -1.9)), "SPOOKY", [A("moi", [0, -1.9], do="hold_up", face="shocked")], up("moi", 0.4, 1.3))
done("Here, everyone has strings. Never look up ✂️ (Part 1)", ["strings", "wrist", "foot", "clouds", "Never", "look", "up", "hate", "Snip", "scissors", "fall", "dancing", "locked", "Lucy", "Run", "looked", "smiled", "you", "Subscribe"])
