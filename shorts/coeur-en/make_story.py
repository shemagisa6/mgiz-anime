import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en; lib_en.new("coeur")
from lib_story import *
RO = "#ff3a4a"
def heart(x, z, y, s=1.0, c=RO, **k): # heart made of blocks
    q = lambda dx, dy, w, h: B(x + dx * s, z, w * s, h * s, 0.16 * s, y + dy * s, c, **k)
    return [q(-0.17, 0.26, 0.26, 0.22), q(0.17, 0.26, 0.26, 0.22), q(0, 0.12, 0.6, 0.2), q(0, 0.01, 0.4, 0.14), q(0, -0.09, 0.2, 0.12)]
def boum(x, z, y, n=2, s=1.0): return [TXT("BOOM", x + (-0.06 if i % 2 else 0.06) * s, z, y + 0.34 * i * s, 0.5 * s, 0.2 * s, RO, "#ffffff") for i in range(n)]
def rue(*p, **k): return dict(type="street", pieces=list(p), **k)
SAL = lambda *p, **k: R("home", *p, **k)
def up(who, h=0.4, d=1.2, **k): return C("medium", who, yaw=0, aim_y=h, dist=d, **k)
def GREN(*p, **k): return dict(type="room", style="cupboard", furnish=False, night=True, window_x=30, w=7, wall="#6a4c34", wall_texture="planks", floor="#5a3e28", floor_texture="planks", pieces=[P("crate", -2.4, -3.4), P("crate", 2.4, -3.6), P("barrel", -1.5, -4.0), B(2.3, -3.6, 0.7, 0.4, 0.5, 0.95, "#8a6a4a"), *p], **k)
def boite(o=0.0, z=-2.4, glow=0.6, s=1.0): # old box with a name on the lid
    p = [B(0, z, 1.2 * s, 0.62 * s, 0.8 * s, 0.3, "#7a4a2a", texture="planks"), *[B(sx * 0.48 * s, z + 0.41 * s, 0.1 * s, 0.64 * s, 0.03, 0.3, "#c8a040") for sx in (-1, 1)], P("crate", 0, z, scale=0.4) if False else B(0, z, 1.0, 0.3, 0.7, 0, "#4a3020")]
    return p + [B(0, z, 1.28 * s, 0.14 * s, 0.88 * s, 0.3 + 0.62 * s, "#8a5a34"), TXT("ME", 0, z + 0.46 * s, 0.3 + 0.34 * s, 0.6 * s, 0.34 * s, "#ffe27a", "#3a2010"), B(0, z + 0.43 * s, 1.1 * s, 0.025, 0.03, 0.3 + 0.6 * s, RO, glow=glow)]
HB = lambda w, n=2, d=1: [N("heartbeat", (W(w) if isinstance(w, str) else w) + d * i) for i in range(n)]
shot(0, rue(*heart(0, 0.6, 2.0, 0.95, glow=0.4)), "MORNING", [A("moi", [0, 0.6], face="shocked", events=[{"t": 1.4, "do": "scared"}]), A("maman", [-1.3, -0.9], face="worried", look=0.8), A("papi", [1.3, -0.9], face="worried", look=-0.8)], up("moi", 0.62, 1.5), [HOOK("THEY CAN HEAR IT", 112, 0.08)], [N("sting", gain=0.6)])
shot("Boom Boom And", rue(*boum(0.56, 0.1, 1.85), *heart(0, 0.36, 1.2, 0.55, glow=0.5)), "MORNING", [A("papi", [0, 0], face="surprised", events=[E("And when you lie", face="embarrassed", do="shrug")])], up("papi", 0.25, 1.2), [], [*HB("Boom Boom"), N("heartbeat", "it beats faster"), N("heartbeat", W("it beats faster") + 1), N("heartbeat", W("it beats faster") + 2)])
shot("This bread is fresh", R("bakery"), "INDOOR_WARM", [A("boulanger", [0.4, -2.0], do="hold", holds="bread", face="proud", talk=True)], C("medium", "boulanger", yaw=0, dist=1.15, aim_y=0.15), [], [N("pop", "fresh")])
shot("Boom boom boom boom", R("bakery", *boum(0.98, -1.8, 1.45, 4)), "INDOOR_WARM", [A("boulanger", [0.4, -2.0], face="embarrassed", do="shiver", holds="bread")], X([0.6, 1.8, 1.4], [0.65, 1.75, -2.0], [0.65, 1.8, 1.0], fov=46), [F("shake", "Boom boom boom boom", dur=0.8, amount=0.02)], HB("Boom boom boom boom", 4))
shot("It's from last", R("bakery"), "INDOOR_COOL", [A("boulanger", [0.4, -2.0], face="embarrassed", do="facepalm")], C("close", "boulanger", yaw=0, dist=1.2, aim_y=0.12), [], [N("boing", "last Tuesday")])
shot("Grandma Rose's heart", SAL(*boum(0.55, -1.8, 1.75, 3), wall="#d8c0e0"), "INDOOR_WARM", [A("mamie", [0, -1.9], do="dance", face="laugh")], up("mamie", 0.35, 1.3), [], HB("beats like", 3))
shot("The neighbors dance", rue(), "GOLDEN", [A("papi", [-0.9, -0.6], do="dance", face="laugh"), A("maire", [0.9, -0.8], do="dance", face="happy"), A("lea", [0, 0.1], do="dance", face="happy")], C("full", [0, -0.3], yaw=0, dist=1.35), [F("confetti")], [N("chime", "dance to it")], crowd=CROWD(6, (0, -2.4), 6, 1.2, ("dance",), ("happy", "laugh")))
shot("And Lily's gets", R("school", *boum(0.62, -1.9, 1.45, 3)), "INDOOR_WARM", [A("lea", [0.1, -2.0], face="embarrassed", look=-0.8)], up("lea", 0.4, 1.2), [F("hearts", on="lea")], HB("very loud", 2))
shot("She says it's", R("school"), "INDOOR_WARM", [A("lea", [0, -2.0], face="embarrassed", do="shrug", talk=True)], C("close", "lea", yaw=0), [], [N("boing", "the stairs")])
shot("There's one rule", rue(), "OVERCAST", [A("maire", [0, 0], do="point_up", face="determined", talk=True)], up("maire", 0.35, 1.25), [T("HANDS OFF", "never put", size=120, y=0.08)], [N("thud", "never put")])
shot("Me nobody can", rue(), "OVERCAST", [A("moi", [0, 0], face="sad")], C("medium", "moi", yaw=0), [], [N("tick", "hear mine")])
shot("Not a sound", rue(), "OVERCAST", [A("lea", [-0.65, 0], yaw=65, do="idle", face="confused"), A("moi", [0.4, 0], yaw=-20, face="worried")], C("medium", [-0.1, 0], yaw=0, dist=1.35), [T("...", "Not a sound", size=170)], [N("tick", "Nothing")])
shot("It's just shy", SAL(), "INDOOR_WARM", [A("maman", [0, -1.9], do="talk", face="smile", talk=True)], C("medium", "maman", yaw=0), [], [N("pop", "just shy")])
shot("And her heart beats", SAL(*boum(0.6, -1.8, 1.45, 4)), "INDOOR_COOL", [A("maman", [0, -1.9], face="embarrassed", look=0.8)], up("maman", 0.25, 1.2), [], HB("beats faster", 2) + [N("heartbeat", W("And her heart beats") + 2)])
shot("It's great for", dict(type="forest", pieces=[]), "DAY_SUN", [A("moi", [0.5, -1.4], y=-0.25, face="smug", do="wave"), A("lea", [-0.9, 0.2], yaw=-70, do="look_around", face="confused")], C("full", [-0.1, -0.5], yaw=0, dist=1.25), [], [N("ding", "always win")])
shot("Yesterday I was", GREN(), "INDOOR_COOL", [A("moi", [0, -2.4], y=-0.1, do="look_around", face="smug")], C("full", "moi", yaw=0, dist=1.2), [F("dust")], [N("creak", "the attic")])
shot("And up there in", GREN(), "DARK", [A("moi", [0, -1.8], face="surprised", look=0.8)], C("close", "moi", yaw=0), [F("dust")], HB("I heard a heart", 3))
shot("But I was all", GREN(), "DARK", [A("moi", [0, -2.2], yaw=20, face="scared", do="look_around")], C("wide", [0, -2.2], yaw=0, dist=0.72), [F("dust")], [N("sting", "all alone")])
BC = X([0.8, 1.9, 1.3], [0, 0.45, -2.4], [0.6, 1.7, 0.6], fov=46)
shot("It was coming from", GREN(*boite()), "DARK", [], BC, [F("dust")], HB("an old box", 2))
shot("On the lid", GREN(*boite(s=1.0)), "DARK", [], X([0.25, 1.1, 0.5], [0, 0.42, -2.4], [0.12, 1.0, 0.0]), [], [N("ding", "my name")])
shot("I took one step", GREN(*boite(glow=1.0), *boum(0.35, -2.4, 1.35, 2)), "DARK", [A("moi", [-1.0, -1.7], yaw=125, to=[-0.75, -1.95], speed=0.5, do="walk", face="worried")], X([0.2, 1.9, 2.0], [-0.3, 0.85, -2.2], [0.15, 1.8, 1.5], fov=50), [], HB("It beat faster", 3))
shot("I stopped It slowed", GREN(*boite(glow=0.3)), "DARK", [A("moi", [-0.75, -1.95], yaw=100, face="confused")], X([0.2, 1.9, 1.8], [-0.3, 0.85, -2.2], [0.15, 1.8, 1.4], fov=50), [], [N("heartbeat", "It slowed")])
shot("I held my breath", GREN(), "DARK", [A("moi", [0, -1.8], face="shocked")], C("extreme", "moi", yaw=0, angle="straight"), [], [N("tick", "my breath")])
shot("And the heart in", GREN(*boite(glow=0.0)), "DARK", [], X([0.5, 1.5, 0.6], [0, 0.42, -2.4], [0.3, 1.3, 0.0]), [], [N("thud", "stopped too")])
shot("It was mine", GREN(), "SPOOKY", [A("moi", [0, -1.8], face="shocked", do="scared")], C("close", "moi", yaw=0), [F("shake", "It was mine", dur=0.4, amount=0.03)], [N("sting", "It was mine")])
shot("Don't open it", GREN(P("lantern", 1.6, -2.6)), "DARK", [A("maman", [0.45, -2.9], yaw=-8, face="cry", talk=True), A("moi", [-0.45, -1.7], face="scared")], C("medium", [0, -2.1], yaw=0, dist=1.5, aim_y=0.1), [], [N("thud", "right behind me")])
shot("I had to take", GREN(P("lantern", 1.6, -2.6)), "DARK", [A("maman", [0, -2.2], do="sad", face="cry", talk=True)], C("close", "maman", yaw=0), [], HB("To save you", 2))
shot("So I put my", GREN(), "DARK", [A("moi", [0, -1.8], do="hold", face="worried")], C("medium", "moi", yaw=0, dist=0.95), [], [N("tick", "my chest")])
shot("I listened And", GREN(), "SPOOKY", [A("moi", [0, -1.8], do="hold", face="scared", look=0.0)], C("close", "moi", yaw=0), [], [N("heartbeat", "I heard it")])
HOR = [B(0, -1.0, 1.9, 1.9, 0.08, 0.6, "#c8a040"), B(0, -0.95, 1.7, 1.7, 0.05, 0.7, "#f8f2e0"), *[B(dx, -0.92, w, h, 0.02, y, "#2a2430") for dx, y, w, h in ((0, 2.18, 0.09, 0.2), (0, 0.74, 0.09, 0.2), (-0.74, 1.51, 0.2, 0.09), (0.74, 1.51, 0.2, 0.09))], B(0, -0.9, 0.08, 0.66, 0.03, 1.53, "#d8323c"), B(0.2, -0.9, 0.44, 0.08, 0.03, 1.51, "#2a2430"), B(0, -0.88, 0.16, 0.16, 0.04, 1.47, "#c8a040")]
shot("Tick Tock Tick", GREN(*[B(0, -1.8, 5, 3, 0.05, 0, "#2a2430")] , *HOR), "INDOOR_COOL", [], X([0.2, 1.6, 3.0], [0, 1.4, -1.0], [0.1, 1.55, 2.5], fov=46), [F("tint", color="rgba(255,60,80,0.10)")], [N("tick", W("Tick Tock") + i) for i in range(4)])
shot("How much time", GREN(), "DARK", [A("moi", [0, -1.8], face="scared", talk=True, do="talk")], C("medium", "moi", yaw=0), [], [N("heartbeat", "is left")])
shot("And Mom looked", GREN(P("lantern", 1.4, -2.8)), "SPOOKY", [A("maman", [0, -2.0], face="scared", look=0.9, head_yaw=30)], C("close", "maman", yaw=0), [], [N("sting", "the clock"), N("tick", W("the clock") + 1)])
shot("Subscribe", GREN(), "SPOOKY", [A("moi", [0, -1.8], do="scared", face="scared")], C("close", "moi", yaw=0), [T("PART 2?", "Subscribe", size=130)], [N("pop", "Subscribe"), N("tick", W("Subscribe") + 1), N("tick", W("Subscribe") + 2), N("tick", W("Subscribe") + 3)])
lib_en.done("Here, everyone can hear your heart ❤️ (Part 1)", ["heart", "Boom", "boom", "lie", "faster", "fresh", "Tuesday", "drum", "loud", "stairs", "never", "nobody", "Nothing", "shy", "win", "attic", "alone", "box", "name", "stopped", "mine", "save", "Tick", "Tock", "time", "clock", "Subscribe"])
