import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en; lib_en.new("batterie")
from lib_story import *
Y = {"kid": 2.02, "adult": 2.36, "chef": 2.9, "bun": 2.62, "hat": 2.98}
def bat(n, x, z, h="adult", s=1.0): # battery floating above a head, with its charge
    y = Y[h] if isinstance(h, str) else h; c = "#2fd05a" if n > 50 else "#ffc02a" if n > 15 else "#ff3a3a"; w = max(0.05, 0.72 * n / 100) * s
    p = [B(x, z, 0.84 * s, 0.4 * s, 0.1, y - 0.2 * s, "#20222c"), B(x + 0.46 * s, z, 0.08 * s, 0.16 * s, 0.1, y - 0.08 * s, "#20222c"), B(x, z + 0.052, 0.74 * s, 0.3 * s, 0.01, y - 0.15 * s, "#4a4e5c")]
    if n: p.append(B(x - 0.36 * s + w / 2, z + 0.062, w, 0.28 * s, 0.02, y - 0.14 * s, c, glow=0.45))
    return p + [TXT(f"{n}%", x, z + 0.14, y, 0.6 * s, 0.24 * s, "#ffffff", "#15151c")]
def cable(*pts, y=0.03, c="#15151c", t=0.06): # cable made of straight pieces, on the floor
    return [B((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, abs(a[0] - b[0]) + t, t, abs(a[1] - b[1]) + t, y, c) for a, b in zip(pts, pts[1:])]
def arc(x1, x2, z, y1, y2, dip=0.5, c="#ffd24a", n=14): # cable hanging between two batteries
    pt = lambda i: (x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n - dip * 4 * (i / n) * (1 - i / n))
    return [B((pt(i)[0] + pt(i + 1)[0]) / 2, z, abs(pt(i + 1)[0] - pt(i)[0]) + 0.05, abs(pt(i + 1)[1] - pt(i)[1]) + 0.05, 0.05, min(pt(i)[1], pt(i + 1)[1]) - 0.02, c, glow=0.3) for i in range(n)]
def gros(n): return dict(type="room", style="lab", furnish=False, wall="#1c1e2a", night=True, window_x=30, pieces=bat(n, 0, -1.0, 1.55, 1.5)) # close picture of one battery
GC = X([0.15, 1.6, 2.3], [0, 1.55, -1.0], [0.05, 1.57, 1.9])
CH = lambda *p, **k: R("home", P("rug", 0, -1.0), *p, bare=True, night=True, wall="#7a8ac0", window_x=-3.2, **k)
SAL = lambda *p, **k: R("home", *p, **k)
def up(who, h=0.42, d=1.22, **k): return C("medium", who, yaw=0, aim_y=h, dist=d, **k)
shot(0, SET("street", *bat(1, 0, 0.6, "kid"), *bat(64, -1.35, -0.9), *bat(38, 1.35, -0.9, "bun")), "MORNING", [A("moi", [0, 0.6], do="scared", face="shocked"), A("maman", [-1.35, -0.9], face_to="moi", face="worried"), A("mamie", [1.35, -0.9], face_to="moi", face="worried")], up("moi", 0.62, 1.5), [HOOK("DON'T HIT ZERO", 125, 0.08)], [N("sting", gain=0.6)])
shot("When it hits zero", SET("street", P("bench", 1.6, -1.6)), "DAY_SUN", [A("papi", [0, -0.4], face="sleepy", events=[E("you fall asleep", do="fall"), E("Right where you", do="sleep")])], C("full", "papi", yaw=0, dist=1.1), [T("0%", "zero", size=170, color="#ff4a4a")], [N("thud", "you fall asleep")])
PATE = [B(-1.6, -0.75, 1.0, 0.34, 0.7, 1.0, "#f4e4c0"), B(-1.6, -0.75, 0.7, 0.2, 0.5, 1.3, "#f8ecd0")]
shot("The baker hit zero", R("bakery", *PATE, *bat(0, -1.6, -1.35, 2.55)), "INDOOR_WARM", [A("boulanger", [-1.6, -1.45], y=-0.25, do="bow", face="sleepy")], X([-1.1, 1.9, 2.6], [-1.6, 1.65, -1.2], [-1.25, 1.85, 2.0], fov=46), [], [N("boing", "In his own dough")])
shot("Grandma Rose charges", SAL(*bat(20, 0, -1.9, "bun"), wall="#d8c0e0"), "INDOOR_WARM", [A("mamie", [0, -1.9], do="eat", holds="cup", face="smile")], up("mamie", 0.5, 1.3), [], [N("tick", "soup")])
shot("It works pretty well", SAL(*bat(85, 0, -1.9, "bun"), wall="#d8c0e0"), "INDOOR_WARM", [A("mamie", [0, -1.9], do="hands_hips", face="proud")], up("mamie", 0.5, 1.3), [F("sparkles", on="mamie")], [N("ding", "pretty well")])
shot("And Lily is", R("school", *bat(3, 0, -2.0, "kid")), "INDOOR_COOL", [A("lea", [0, -2.0], face="sleepy", do="idle")], up("lea", 0.6, 1.35), [T("MONDAY", "Monday", size=120, y=0.07)], [N("thud", "three percent")])
shot("Every single Monday", R("school", *bat(3, 0, -2.0, "kid")), "INDOOR_COOL", [A("lea", [0, -2.0], face="bored", do="facepalm")], up("lea", 0.42, 1.2), [], [N("boing", "single")])
shot("There's one rule", SET("street", *bat(71, 0, 0, "hat")), "OVERCAST", [A("maire", [0, 0], do="point_up", face="determined", talk=True)], up("maire", 0.62, 1.45), [], [N("thud", "never touch")])
shot("Me I'm weird", SAL(*bat(100, 0, -1.7, "kid")), "MORNING", [A("moi", [0, -1.7], do="hands_hips", face="smile")], up("moi"), [], [N("ding", "one hundred")])
shot("I run all day", SET("street"), "DAY_SUN", [A("moi", [-2.6, 0.3], to=[2.8, 0.3], speed=4.2, do="run", face="happy")], C("full", "moi", yaw=0, dist=1.1), [T("100%", W("One hundred", W("I run")), size=170, color="#5af07a")], [N("ding", W("One hundred", W("I run")))])
shot("I stay up", CH(P("bed", 0, -3.4), *bat(100, 0, -1.6, "kid")), "NIGHT", [A("moi", [0, -1.6], do="dance", face="laugh")], up("moi", 0.35, 1.45), [], [N("ding", W("One hundred", W("I stay up")))])
CAST["docteur"] = {"skin": "#c68a5a", "shirt": "#f4f8fa", "shirt_detail": "open", "shirt2": "#5aa0c8", "pants": "#4a5a6a", "hair": {"style": "side", "color": "#3a3a40"}, "glasses": True}
shot("The doctor says", R("lab", *bat(100, -0.55, -1.7, "kid"), *bat(52, 0.6, -2.0)), "INDOOR_COOL", [A("moi", [-0.55, -1.7], yaw=20, face="smile"), A("docteur", [0.6, -2.0], yaw=-25, do="shrug", face="amazed", talk=True)], C("medium", [0, -1.9], yaw=0, aim_y=0.4, dist=1.85), [], [N("pop", "lucky")])
shot("Mom never says", SAL(), "INDOOR_COOL", [A("maman", [0, -1.9], face="worried", look=0.8, do="cross_arms")], C("close", "maman", yaw=0), [], [N("heartbeat", "never says")])
shot("But her battery", SAL(*bat(10, 0, -1.9)), "INDOOR_COOL", [A("maman", [0, -1.9], face="sleepy")], up("maman"), [], [N("thud", "Ten percent")])
shot(W("Eight", W("Ten percent")), SAL(*bat(8, 0, -1.9)), "INDOOR_COOL", [A("maman", [0, -1.9], face="sad")], up("maman", 0.42, 1.12), [], [N("tick", W("Eight", W("Ten percent")))])
shot(W("Five", W("Ten percent")), SAL(*bat(5, 0, -1.9)), "INDOOR_COOL", [A("maman", [0, -1.9], face="embarrassed", do="talk", talk=True)], up("maman", 0.42, 1.05), [], [N("tick", W("Five", W("Ten percent")))])
shot("So last night", CH(P("bed", 0, -2.8)), "NIGHT", [A("moi", [0, -2.8], y=0.55, do="sleep", face="wink", events=[E("and I waited", face="determined")])], X([0.9, 2.3, 0.2], [0, 0.8, -2.9], [0.7, 2.1, -0.3]), [], [N("tick", "I waited")])
shot("At midnight my door", CH(door(0, open=0.8, color="#5a3a2a", glow="#ffd884"), *bat(5, 0, -3.4)), "DARK", [A("maman", [0, -3.4], to=[0, -2.0], speed=0.6, do="walk", face="worried")], X([0.5, 1.7, 1.6], [0, 1.6, -3.4], [0.4, 1.7, 1.1], fov=48), [], [N("creak", "my door opened"), N("tick", "tiptoes")])
ROUL = [q for i in range(3) for q in (B(0.0, -1.25 + 0.05 * i, 0.44 - 0.06 * i, 0.05, 0.05, 1.0, "#ffd24a", glow=0.2), B(0.0, -1.25 + 0.05 * i, 0.44 - 0.06 * i, 0.05, 0.05, 1.32, "#ffd24a", glow=0.2), B(-0.2 + 0.03 * i, -1.25 + 0.05 * i, 0.05, 0.36, 0.05, 1.0, "#ffd24a", glow=0.2), B(0.2 - 0.03 * i, -1.25 + 0.05 * i, 0.05, 0.36, 0.05, 1.0, "#ffd24a", glow=0.2))] + [B(0.2, -1.2, 0.05, 1.0, 0.05, 0.03, "#ffd24a")]
shot("She was holding", CH(*ROUL), "DARK", [A("maman", [0, -1.7], do="hold", face="sad")], X([0.35, 1.6, 1.0], [0, 1.35, -1.6], [0.2, 1.5, 0.6]), [], [N("sting", "a long cable")])
DUO = lambda a, b, c=True: CH(P("bed", -0.75, -2.6), *bat(a, 0.85, -1.9, 2.3), *bat(b, -0.75, -1.9, 2.0), *(arc(-0.32, 0.46, -1.9, 1.98, 2.28, 0.35) if c else []))
def DA(f="sad", m="sleepy", **k): return [A("moi", [-0.75, -2.1], y=0.5, do="sit", face=m), A("maman", [0.85, -2.0], yaw=-20, face=f, **k)]
DC = X([0.05, 1.8, 3.4], [0.08, 1.6, -2.0], [0.05, 1.75, 2.9], fov=48)
shot("She plugged one end", CH(*bat(5, 0, -1.9), *arc(0.45, 1.3, -1.9, 2.36, 1.0, 0.3)), "DARK", [A("maman", [0, -1.9], do="hold_up", face="determined")], up("maman", 0.42, 1.2), [], [N("click", "her battery")])
shot("And the other end", DUO(5, 97), "DARK", DA(), DC, [], [N("click", "into mine")])
shot("Her number went", DUO(4, 98), "DARK", DA("sleepy"), X([0.5, 1.9, 1.3], [0.7, 1.85, -1.9], [0.6, 1.9, 0.8], fov=46), [], [N("tick", "Four"), N("tick", "Three")])
shot(W("Two", W("Four Three")), DUO(2, 99), "DARK", DA("sleepy"), X([0.6, 1.9, 0.9], [0.8, 1.9, -1.9], [0.65, 1.9, 0.7], fov=44), [], [N("thud", W("Two", W("Four Three")))])
shot("And mine went back", DUO(2, 100), "DARK", DA("sleepy", "shocked"), X([-0.4, 1.7, 1.2], [-0.65, 1.55, -2.0], [-0.5, 1.7, 0.8], fov=46), [F("sparkles")], [N("ding", W("one hundred", W("And mine went")))])
shot("Mom Stop She jumped", DUO(2, 100), "DARK", DA("shocked", "scared"), DC, [F("shake", "Stop", dur=0.4, amount=0.04)], [N("sting", "Stop")])
shot("If I stop you", CH(*bat(2, 0, -1.9)), "DARK", [A("maman", [0, -1.9], do="talk", face="cry", talk=True)], up("maman", 0.4, 1.1), [], [N("heartbeat", "you turn off")])
shot("You never had", CH(), "DARK", [A("moi", [0, -1.8], face="shocked")], C("close", "moi", yaw=0), [], [N("heartbeat", "of your own")])
shot("I pulled the cable", CH(*bat(100, 0, -1.8, "kid"), *cable((0.5, -1.5), (1.6, -1.5), (1.6, -0.8), y=0.05, c="#ffd24a")), "DARK", [A("moi", [0, -1.8], do="stomp", face="determined")], up("moi", 0.35, 1.3), [F("flash", "out", dur=0.2)], [N("click", "cable out")])
shot("And for the first", gros(100), "INDOOR_COOL", [], GC, [], [N("tick", "my number")])
i9 = W("Ninety-nine Ninety-eight")
shot(i9, gros(99), "INDOOR_COOL", [], GC, [], [N("thud", i9)])
shot(i9 + 1, gros(98), "INDOOR_COOL", [], X([0.1, 1.58, 2.0], [0, 1.55, -1.0], [0.05, 1.57, 1.7]), [], [N("thud", i9 + 1)])
shot(i9 + 2, gros(97), "INDOOR_COOL", [], X([0.1, 1.58, 1.7], [0, 1.55, -1.0], [0.05, 1.57, 1.4]), [], [N("thud", i9 + 2)])
shot("It was going way", CH(*bat(91, 0, -1.8, "kid")), "DARK", [A("moi", [0, -1.8], do="scared", face="scared")], up("moi", 0.4, 1.15), [F("shake", "way too fast", dur=0.4, amount=0.03)], [N("heartbeat", "too fast")])
shot("Mom had fallen", CH(*bat(0, 0, -2.0, 1.05), *cable((0.9, -1.4), (2.4, -1.4), y=0.05, c="#ffd24a")), "DARK", [A("maman", [0, -2.0], y=0.05, yaw=90, do="sleep", face="sleepy")], X([-0.1, 2.3, 1.9], [-0.35, 0.45, -2.0], [-0.2, 2.1, 1.4], fov=52), [], [N("thud", "At zero")])
shot("And that's when", CH(*bat(84, 0, -1.8, "kid")), "SPOOKY", [A("moi", [0, -1.8], face="shocked", events=[E("I saw it", do="point")])], up("moi", 0.45, 1.25), [], [N("sting", "I saw it")])
FIN = lambda *p: R("home", door(0, z=-4.3, color="#5a2a2a"), B(0, -4.18, 1.3, 0.05, 0.1, 0, "#ff5a3a", glow=1.0), *cable((-1.6, 0.6), (-1.6, -1.6), (0.0, -1.6), (0.0, -4.4), y=0.04, c="#ffd24a", t=0.07), *cable((0.0, -1.6), (1.7, -1.6), y=0.04, c="#ffd24a", t=0.07), *p, night=True, bare=True, window_x=-3.6)
shot("The cable had a third", FIN(B(0, -1.6, 0.3, 0.14, 0.3, 0.02, "#e8c547")), "SPOOKY", [], X([0.7, 1.5, 0.6], [0, 0.0, -1.7], [0.5, 1.3, 0.2]), [], [N("thud", "a third end")])
shot("And it was going", FIN(), "SPOOKY", [A("moi", [0.9, -1.0], yaw=165, face="scared")], X([0.0, 1.6, 2.4], [0.1, 0.7, -3.4], [0.0, 1.3, 1.5], fov=50), [], [N("creak", "under the front door")])
shot("Subscribe", FIN(*bat(71, 0, -1.4, "kid")), "SPOOKY", [A("moi", [0, -1.4], do="scared", face="scared")], up("moi", 0.62, 1.4), [T("PART 2?", "Subscribe", size=130, y=0.08)], [N("pop", "Subscribe")])
lib_en.done("Here, everyone has a battery above their head 🔋 (Part 1)", ["battery", "zero", "asleep", "dough", "soup", "three", "Monday", "never", "hundred", "Mom", "Five", "midnight", "cable", "mine", "Stop", "charge", "Ninety-nine", "Ninety-eight", "Ninety-seven", "third", "door", "Subscribe"])
