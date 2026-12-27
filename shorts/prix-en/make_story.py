import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en; lib_en.new("prix")
from lib_story import *
Y = {"kid": 2.08, "adult": 2.42, "chef": 2.98, "bun": 2.68, "hat": 3.05}
def tag(t, x, z, h="adult", c="#2fae5a", s=1.0): # price tag floating above a head
    y = Y[h] if isinstance(h, str) else h; w = (0.32 + 0.15 * len(t)) * s
    return [B(x, z, w + 0.08 * s, 0.42 * s, 0.07, y - 0.21 * s, "#f4ecd8"), B(x, z + 0.03, w, 0.34 * s, 0.05, y - 0.17 * s, c), TXT(t, x, z + 0.1, y, w - 0.08 * s, 0.26 * s, "#ffffff", "#1c2a22")]
ROU = "#d8323c"; OR = "#d89a20"
CAST["blanc"] = {"skin": "#e8d0b8", "shirt": "#f8f8fa", "shirt_detail": "tie", "shirt2": "#d8323c", "pants": "#f4f4f6", "shoes": "#ffffff", "hair": {"style": "side", "color": "#f0f0f4"}, "hat": {"type": "tophat", "color": "#ffffff", "band": "#d8323c"}, "glasses": True}
CAST["moi_c"] = dict(CAST["moi"], hat={"type": "hood", "color": "#5a6474"})
def rue(*p, **k): return dict(type="street", pieces=list(p), **k)
def up(who, h=0.5, d=1.28, **k): return C("medium", who, yaw=0, aim_y=h, dist=d, **k)
def zeros(x, z, y0, n, s=1.0): return [TXT("0", x, z, y0 + i * 0.52 * s, 0.42 * s, 0.5 * s, "#ffd84a") for i in range(n)] # the number goes up into the sky
SAL = lambda *p, **k: R("home", *p, **k)
NOIR = lambda *p, **k: R("home", *p, night=True, bare=True, wall="#5a5a78", window_x=-3.0, **k)
shot(0, rue(*tag("$0", 0, 0.6, "kid", ROU), *tag("$520", -1.35, -0.9, "adult"), *tag("$310", 1.35, -0.9, "bun")), "MORNING", [A("moi", [0, 0.6], face="shocked", events=[{"t": 1.4, "face": "sad"}]), A("maman", [-1.35, -0.9], face="worried", look=0.8), A("mamie", [1.35, -0.9], face="worried", look=-0.8)], up("moi", 0.62, 1.5), [HOOK("I'M WORTH $0", 130, 0.08)], [N("sting", gain=0.6)])
VIL = [("papi", -1.7, -1.0, "$180", "adult"), ("maire", -0.6, -1.4, "$900", "hat"), ("maman", 0.6, -1.1, "$520", "adult"), ("lea", 1.7, -0.9, "$40", "kid")]
shot("It's how much", dict(type="square", pieces=[q for w_, x, z, t, h in VIL for q in tag(t, x, z, h)]), "DAY_SUN", [A(w_, [x, z], face=f) for (w_, x, z, t, h), f in zip(VIL, ("smile", "proud", "smile", "angry"))], X([0, 2.0, 5.8], [0, 1.75, -1.1], [0, 2.0, 5.0], fov=48), [], [N("ding", "worth"), N("pop", "see it")])
shot("The baker is worth", R("bakery", *tag("$200", 0.4, -2.0, "chef")), "INDOOR_WARM", [A("boulanger", [0.4, -2.0], face="proud", do="hands_hips")], up("boulanger", 0.72, 1.55), [], [N("ding", "two hundred")])
shot("Three hundred when", R("bakery", *tag("$300", 0.4, -2.0, "chef", OR, 1.1)), "GOLDEN", [A("boulanger", [0.4, -2.0], face="love", do="hold_up", holds="bread")], up("boulanger", 0.75, 1.55), [F("sparkles", on="boulanger")], [N("magic", "Three hundred")])
shot("Lily is worth", R("school", *tag("$40", 0, -2.0, "kid")), "INDOOR_WARM", [A("lea", [0, -2.0], face="angry", do="cross_arms", events=[E("She says", do="headshake")])], up("lea", 0.55, 1.3), [], [N("boing", "a mistake")])
st, cm = letter(["DEAR MAYOR,", "I AM NOT $40.", "I AM $4000.", "LILY"], color="#8a2ab0")
shot("She already wrote", st, "INDOOR_WARM", [], cm, [], [N("pop", "to complain")])
shot("And above Grandma", SAL(*tag("NOT FOR SALE", 0, -2.0, "bun", "#7a3ab0", 0.72), wall="#d8c0e0"), "INDOOR_WARM", [A("mamie", [0, -2.0], face="smug", do="hands_hips")], up("mamie", 0.6, 1.35), [F("sparkles", "Not for sale", on="mamie")], [N("ding", "Not for sale")])
shot("There's one rule", rue(*tag("$900", 0, 0, "hat")), "OVERCAST", [A("maire", [0, 0], do="point_up", face="angry", talk=True)], up("maire", 0.66, 1.5), [], [N("thud", "never laugh")])
shot("Me I'm worth", rue(*tag("$0", 0, 0, "kid", ROU, 1.25)), "OVERCAST", [A("moi", [0, 0], face="sad", do="sad")], up("moi", 0.52, 1.25), [], [N("thud", "worth zero")])
shot("Since the day", SAL(P("bed", 0, -3.0), *tag("$0", 0, -2.3, 2.3, ROU)), "INDOOR_COOL", [A("moi", [0, -2.3], y=0.5, do="sit", face="sad")], X([0.4, 1.8, 1.9], [0, 1.65, -2.4], [0.3, 1.75, 1.4]), [], [N("heartbeat", "I was born")])
shot("It's broken says", SAL(*tag("$520", 0, -1.9)), "INDOOR_COOL", [A("maman", [0, -1.9], do="talk", face="embarrassed", talk=True)], up("maman"), [], [N("tick", "broken")])
shot("But she always says", SAL(), "INDOOR_COOL", [A("maman", [0, -1.9], face="worried", do="sad")], C("close", "maman", yaw=0), [], [N("heartbeat", "the floor")])
shot("And she makes", rue(), "OVERCAST", [A("moi_c", [0, 0], face="bored")], C("medium", "moi_c", yaw=0, aim_y=0.2), [], [N("pop", "a hood")])
shot("Yesterday a man", rue(), "DAY_SUN", [A("blanc", [0, -3.0], to=[0, -0.4], speed=1.1, do="walk", face="neutral")], C("full", [0, -0.8], yaw=0, dist=1.15, aim_y=0.2), [F("dust")], [N("bell", "white suit")])
shot("He was reading", rue(*tag("$180", -1.0, -1.0), *tag("$520", 0.35, -1.2), *tag("$40", 1.4, -0.9, "kid")), "DAY_SUN", [A("papi", [-1.0, -1.0], face="worried"), A("maman", [0.35, -1.2], face="scared"), A("lea", [1.4, -0.9], face="confused"), A("blanc", [-1.8, 0.5], to=[1.6, 0.5], speed=1.2, do="walk", face="determined")], X([0.2, 1.9, 5.2], [0.1, 1.6, -0.6], [0.3, 1.9, 4.6], fov=48), [], [N("tick", "one by one")])
shot("He stopped in", rue(*tag("$0", -0.6, 0.1, "kid", ROU)), "OVERCAST", [A("moi", [-0.6, 0.1], face_to="blanc", face="scared"), A("blanc", [0.65, -0.1], face_to="moi", face="surprised")], C("medium", [0, 0], yaw=0, dist=1.75, aim_y=0.4), [], [N("thud", "in front of me")])
shot("And his hands", rue(), "OVERCAST", [A("blanc", [0, 0], do="shiver", face="shocked")], C("close", "blanc", yaw=0, dist=1.15, aim_y=0.1), [F("shake", "to shake", dur=0.5, amount=0.03)], [N("heartbeat", "to shake")])
shot("That's not a zero", rue(), "SPOOKY", [A("blanc", [0, 0], do="talk", face="amazed", talk=True, events=[E("He took a step", to=[0, -0.8], face="scared")])], C("medium", "blanc", yaw=0, dist=1.2, aim_y=0.25), [], [N("sting", "not a zero")])
shot("That's the end", rue(*tag("$0", 0, 0, "kid", ROU, 1.3)), "SPOOKY", [A("moi", [0, 0], face="shocked")], up("moi", 0.5, 1.2), [], [N("sting", "the number")])
shot("So I looked up", rue(*zeros(0, 0, 2.2, 14)), "SUNSET", [A("moi", [0, 0], face="amazed", do="idle")], X([0.3, 1.0, 2.4], [0, 1.9, 0], [0.25, 0.8, 2.1], [0, 2.6, 0], fov=50), [], [N("tick", "looked up")])
shot("Above my zero", rue(*zeros(0, 0, 2.2, 22)), "SUNSET", [A("moi", [0, 0], face="amazed")], X([0.3, 0.7, 2.2], [0, 2.8, 0], [0.3, 0.6, 2.0], [0, 6.0, -0.4], fov=58), [], [N("ding", "another zero"), N("ding", W("And another one")), N("ding", W("And another one", W("And another one") + 1))])
shot("They went all the", rue(*zeros(0, -1.0, 2.2, 40), *[P("cloud", x, z, y_offset=yy, size=3.4) for x, z, yy in ((-2.6, -3, 14), (2.4, -4, 16), (-0.4, -5, 20))]), "SUNSET", [A("moi", [0, -1.0], face="amazed")], X([1.6, 1.0, 4.6], [0, 6.0, -1.0], [1.4, 0.8, 4.2], [0, 11.0, -1.4], fov=64), [], [N("magic", "the clouds")])
shot("In ten years", rue(*zeros(0, 0, 2.2, 16)), "SUNSET", [A("moi", [0, 0], face="shocked")], X([0.2, 1.6, 2.5], [0, 1.65, 0], [0.1, 1.55, 2.0], fov=46), [], [N("heartbeat", "looked up")])
shot("I ran home", rue(), "NIGHT", [A("moi", [-2.4, 0.3], to=[2.8, 0.3], speed=4.2, do="run", face="scared")], C("full", "moi", yaw=0, dist=1.1), [F("dust", on="moi")], [N("tick", "ran home")])
shot("Mom had already", NOIR(), "DARK", [A("maman", [0, -1.8], face="scared", do="look_around")], C("medium", "maman", yaw=0), [], [N("click", "all the lights")])
shot("She was pushing", NOIR(door(0.3, color="#5a3a2a"), P("table", 0.3, -3.5, w=1.6, d=0.8)), "DARK", [A("maman", [0.2, -2.5], yaw=180, do="reach", face="scared")], X([-1.6, 1.9, 0.9], [0.3, 1.0, -3.4], [-1.3, 1.8, 0.3], fov=48), [F("shake", "against the door", dur=0.4, amount=0.03)], [N("thud", "against the door")])
shot("They're going to", NOIR(*tag("$520", 0, -1.8)), "DARK", [A("maman", [0, -1.8], do="talk", face="cry", talk=True)], up("maman", 0.45, 1.2), [], [N("sting", "come for you")])
shot("Who Everybody", NOIR(), "DARK", [A("moi", [0, -1.7], face="scared")], C("close", "moi", yaw=0), [T("EVERYBODY", "Everybody", size=120)], [N("thud", "Everybody")])
FOULE = [("boulanger", -1.5, -1.6), ("papi", -0.5, -1.2), ("maire", 0.6, -1.5), ("mamie", 1.5, -1.2), ("lea", 0.1, -0.5)]
shot("And outside in", rue(P("lantern", -2.2, -0.5), P("lantern", 2.2, -0.5)), "NIGHT", [A(w_, [x, z], face="neutral") for w_, x, z in FOULE], X([0, 1.9, 5.4], [0, 1.4, -1.0], [0, 1.8, 4.6], fov=48), [F("fireflies")], [N("creak", "standing there"), N("heartbeat", "In silence")], crowd=CROWD(9, (0, -3.2), 7, 1.6, ("idle",), ("neutral",)))
shot("And they were all", rue(), "SPOOKY", [A(w_, [x, z], face="amazed", head_yaw=0) for w_, x, z in FOULE], X([0, 4.6, 2.6], [0, 1.2, -1.2], [0, 5.2, 2.2], fov=50), [], [N("sting", "looking up")], crowd=CROWD(9, (0, -3.2), 7, 1.6, ("idle",), ("amazed",)))
shot("Subscribe", NOIR(*tag("$0", 0, -1.7, "kid", ROU)), "SPOOKY", [A("moi", [0, -1.7], do="scared", face="scared")], up("moi", 0.62, 1.4), [T("PART 2?", "Subscribe", size=130, y=0.08)], [N("pop", "Subscribe")])
lib_en.done("Here, everyone has a price above their head 💰 (Part 1)", ["price", "worth", "hundred", "warm", "forty", "mistake", "sale", "never", "zero", "Zero", "broken", "floor", "white", "stopped", "shake", "end", "up", "another", "clouds", "door", "Everybody", "silence", "Subscribe"])
