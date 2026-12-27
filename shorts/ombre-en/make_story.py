import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en; lib_en.new("ombre")
from lib_story import *
NO = "#08070c"
def noir(who, **k): # the living shadow of somebody: same figure, all black
    c = CAST[who]; d = {k2: v for k2, v in c.items() if k2 in ("kid", "dress", "beard", "scarf")}
    d.update(skin=NO, shirt=NO, pants=NO, shoes=NO, sole=NO, hands=NO, hair=dict(c["hair"], color=NO, color2=NO), **({x: NO for x in ("dress", "beard", "scarf") if x in d}))
    if c.get("hat"): d["hat"] = {"type": "tophat" if c["hat"]["type"] == "chef" else c["hat"]["type"], "color": NO, "color2": NO, "band": NO}
    return dict(d, **k)
for w_, sc in (("moi", 1.14), ("boulanger", 1.05), ("lea", 1.12), ("mamie", 1.12), ("papi", 1.15), ("maire", 1.08)): CAST["o_" + w_] = noir(w_, scale=sc)
CAST["o_autre"] = dict(noir("moi", scale=1.14), hair={"style": "spiky", "color": NO, "color2": NO})
def O(who, x, z=-3.95, do="idle", yaw=180, **k): return A("o_" + who, [x, z], do=do, yaw=yaw, face="sleepy", **k)
W0 = "#e8d8b8";
def mur(*p, wall=W0, **k): return R("home", *p, bare=True, wall=wall, window_x=30, **k)
FAC = [B(0, -3.0, 9.0, 5.0, 0.3, 0, "#e8c890", texture="plaster"), B(0, -2.9, 9.0, 0.3, 0.3, 0, "#a87a5a")] # a sunny wall outside
def dehors(*p, **k): return dict(type="street", pieces=[*FAC, *p], **k)
ZF = -2.5
shot(0, dehors(), "SUNSET", [O("moi", 0.75, ZF, "run", 100), A("moi", [-0.45, -1.2], face="shocked", events=[{"t": 1.3, "do": "scared"}])], X([0.2, 1.5, 2.8], [0.15, 1.35, -2.2], [0.2, 1.45, 2.2], fov=50), [HOOK("IT MOVED FIRST", 118)], [N("sting", gain=0.6)])
shot("Ten seconds before", dehors(), "DAY_SUN", [O("papi", 0.75, ZF, "point_up"), A("papi", [-0.5, -1.4], face="smile", events=[E("Always", do="point_up")])], X([0.1, 1.7, 3.0], [0.1, 1.4, -2.2], [0.1, 1.65, 2.4], fov=50), [T("10 SECONDS", "Ten seconds", size=120)], [N("tick", "Ten seconds")])
shot("The baker's shadow", mur(P("counter", 0, -1.6, w=2.6)), "INDOOR_WARM", [O("boulanger", 0.8, do="scared"), A("boulanger", [-0.6, -2.6], face="worried", look=0.8)], X([0.2, 1.8, 1.6], [0.15, 1.5, -3.4], [0.2, 1.75, 1.0], fov=54), [], [N("thud", "a loaf of bread")])
shot("So he gets ready", mur(P("counter", 0, -1.6, w=2.6)), "INDOOR_WARM", [O("boulanger", 1.0, do="hands_hips"), A("boulanger", [-0.35, -2.4], do="reach", holds="bread", face="proud")], X([0.1, 1.8, 1.3], [0.1, 1.6, -2.8], [0.1, 1.75, 0.8], fov=50), [], [N("ding", "he catches it")])
shot("Lily's shadow", mur(wall="#b8d8e0"), "INDOOR_WARM", [O("lea", 0.7, do="facepalm", yaw=120), A("lea", [-0.45, -2.6], face="smug", events=[E("She already has", do="hold", holds="letter", face="proud")])], X([0.1, 1.5, 1.0], [0.1, 1.2, -3.4], [0.1, 1.45, 0.4], fov=50), [T("ACHOO", "sneezes", size=130, dur=1.0), F("shake", "sneezes", dur=0.3, amount=0.03)], [N("boing", "sneezes"), N("pop", "a tissue")])
CART = [B(-0.4 + 0.27 * i, -1.9, 0.2, 0.015, 0.28, 0.965, "#ffffff" if i % 2 else "#e84a4a") for i in range(4)]
shot("And Grandma Rose", mur(P("table", 0, -2.0, w=1.7, d=0.9), *CART, wall="#d8c0e0"), "INDOOR_WARM", [O("mamie", 0.75, do="cheer"), A("mamie", [-0.45, -2.8], face="determined", events=[E("She loses", face="angry", do="facepalm")])], X([0.15, 1.9, 1.2], [0.1, 1.5, -3.2], [0.15, 1.85, 0.7], fov=52), [], [N("tick", "plays cards"), N("boing", "every time")])
shot("There's one rule", dehors(), "OVERCAST", [O("maire", 0.9, ZF, "run", 100), A("maire", [-0.45, -1.2], do="point_up", face="determined", talk=True)], X([0.2, 1.8, 3.2], [0.1, 1.6, -2.0], [0.2, 1.75, 2.7], fov=50), [T("RUN", "you run", size=170, y=0.08)], [N("thud", "you run")])
shot("Me my shadow", dehors(), "DAY_SUN", [O("moi", 0.75, ZF), A("moi", [-0.45, -1.3], do="dance", face="happy")], X([0.15, 1.5, 2.6], [0.15, 1.2, -2.2], [0.15, 1.45, 2.1], fov=50), [], [N("tick", "never moves")])
shot("It just stands", dehors(), "OVERCAST", [O("moi", 0, ZF)], X([0.3, 1.5, 1.2], [0, 1.2, -2.5], [0.2, 1.45, 0.5], fov=52), [], [N("heartbeat", "behind me")])
shot("It's lazy says", R("home"), "INDOOR_WARM", [A("maman", [0, -1.9], do="talk", face="embarrassed", talk=True)], C("medium", "maman", yaw=0), [], [N("pop", "lazy")])
shot("But she never lets", R("home"), "INDOOR_COOL", [A("maman", [0, -1.9], do="headshake", face="worried", look=0.8)], C("close", "maman", yaw=0), [], [N("tick", "in the sun")])
RID = lambda o: [B(-2.0, -4.38, 1.5, 1.6, 0.04, 0.9, "#ffe9a8" if o else "#3a4a78", **({"glow": 0.8} if o else {})), B(-2.0, -4.3, 2.3, 0.08, 0.1, 2.75, "#8a5a34")] + [B(-2.0 + sx * (0.45 if not o else 0.92), -4.28, 0.92 if not o else 0.42, 2.0, 0.08, 0.72, "#a83a4a") for sx in (-1, 1)]
def salon(o, *p, **k): return mur(*RID(o), P("cupboard", 2.75, -3.9), *p, wall="#c8b8a0", **k)
shot("And at home the", salon(False), "INDOOR_COOL", [], X([-0.9, 1.7, -0.4], [-2.0, 1.6, -4.3], [-1.2, 1.7, -1.0], fov=48), [], [N("thud", "always closed")])
shot("Yesterday I opened", salon(True), "GOLDEN", [A("moi", [-0.9, -3.4], yaw=230, do="reach", face="determined")], X([0.2, 1.7, 0.4], [-1.4, 1.35, -4.0], [-0.1, 1.65, -0.2], fov=50), [F("sparkles")], [N("creak", "opened them")])
shot("And my shadow raised", salon(True), "GOLDEN", [O("moi", 0.7, events=[E("raised its arm", do="point_up")]), A("moi", [-0.5, -2.7], yaw=130, face="shocked")], X([0.2, 1.6, 1.0], [0.15, 1.35, -3.6], [0.25, 1.5, 0.5], fov=52), [], [N("sting", "raised its arm")])
shot("It was pointing", salon(True), "GOLDEN", [O("moi", 0.75, do="point", yaw=90), A("moi", [-0.3, -2.4], yaw=110, face="scared")], X([1.0, 1.7, 1.8], [1.15, 1.25, -3.9], [1.1, 1.6, 1.2], fov=58), [], [N("creak", "the closet")])
shot(W("Ten seconds I counted"), salon(True), "INDOOR_COOL", [A("moi", [0, -1.7], face="worried", do="idle")], C("medium", "moi", yaw=0, dist=1.05), [T("10...", W("Ten seconds I counted"), size=150)], [N("tick", W("Ten seconds I counted")), N("tick", W("Ten seconds I counted") + 1), N("tick", W("Ten seconds I counted") + 2)])
shot("Because it wasn't", salon(True), "DARK", [O("moi", 0, do="point", yaw=90)], X([0.4, 1.5, 0.0], [0.2, 1.3, -4.0], [0.3, 1.45, -0.7], fov=50), [], [N("heartbeat", "going to do")])
shot("It was talking", salon(True), "DARK", [A("moi", [0, -1.7], face="shocked")], C("extreme", "moi", yaw=0, angle="straight"), [], [N("sting", "talking to me")])
PLAC = [B(0, -4.3, 1.7, 2.5, 0.2, 0, "#17130f"), *[B(sx * 0.9, -3.95, 0.08, 2.5, 0.8, 0, "#7a4a2a") for sx in (-1, 1)], B(0, -4.2, 1.9, 0.1, 0.4, 2.5, "#7a4a2a"), *[B(-0.6 + 0.4 * i, -4.05, 0.34, 1.35, 0.2, 0.75, c) for i, c in enumerate(("#3a5a8a", "#a83a4a", "#5a7a4a", "#c8903a"))]]
shot("So I opened the", mur(*PLAC, wall="#c8b8a0"), "INDOOR_COOL", [A("moi", [-0.5, -2.7], yaw=165, face="determined", do="reach")], X([0.9, 1.7, 1.1], [0, 1.25, -3.8], [0.7, 1.65, 0.5], fov=50), [], [N("creak", "opened the closet")])
MANT = [B(sx * 1.05 + dx, -3.2, 0.42, 1.5, 0.24, 0.5, c) for sx, dx, c in ((-1, -0.22, "#3a5a8a"), (-1, 0.24, "#a83a4a"), (1, -0.24, "#5a7a4a"), (1, 0.22, "#c8903a"))] + [B(0, -3.2, 3.0, 0.06, 0.06, 2.0, "#6b4226")]
def bon(x, c, f=1): return [B(x, -3.88, 0.34, 0.34, 0.02, 1.35, c), B(x, -3.88, 0.08, 0.5, 0.02, 0.85, c), B(x - 0.1, -3.88, 0.08, 0.34, 0.02, 0.55, c), B(x + 0.1, -3.88, 0.08, 0.34, 0.02, 0.55, c), B(x + f * 0.2, -3.88, 0.4, 0.08, 0.02, 1.12, c), B(x - f * 0.16, -3.88, 0.32, 0.08, 0.02, 1.12, c)]
shot("Behind the coats", R("cupboard", *MANT, B(0, -3.95, 5, 3, 0.06, 0, "#d8c8a8"), *bon(-0.38, "#d8323c"), *bon(0.38, "#2a5ad0", -1), bare=True, night=True), "INDOOR_COOL", [], X([0.3, 1.5, -0.2], [0, 1.15, -3.9], [0.15, 1.35, -1.1], fov=48), [], [N("chime", "a drawing"), N("ding", "Two kids")])
shot("I turned back", salon(True), "DARK", [A("moi", [0, -1.7], yaw=160, face="worried", events=[E("And this time", yaw=0, face="shocked")])], C("medium", "moi", yaw=0, angle="straight"), [], [N("heartbeat", "this time")])
DEUX = lambda do="idle", yaw=180, x=0.2: [O("moi", x - 0.62, do=do, yaw=yaw), O("autre", x + 0.62, do=do, yaw=yaw)]
shot("there were two of", salon(True), "INDOOR_COOL", DEUX(), X([0.3, 1.6, 1.0], [0.2, 1.2, -4.0], [0.25, 1.5, 0.3], fov=52), [F("flash", "two of them", dur=0.2)], [N("sting", "two of them")])
shot("Two shadows side", salon(True), "INDOOR_COOL", [*DEUX(x=0.45), A("moi", [-0.6, -2.0], yaw=165, face="scared")], X([0.3, 1.8, 2.2], [0.2, 1.25, -3.6], [0.3, 1.75, 1.6], fov=54), [], [N("heartbeat", "only me")])
shot("Mom Who is that", R("home", night=True), "DARK", [A("moi", [-0.55, -1.6], yaw=30, do="point", face="scared", talk=True), A("maman", [0.6, -2.0], yaw=-20, face="shocked", events=[E("She dropped", do="scared")])], C("medium", [0, -1.8], yaw=0, dist=1.5), [], [N("thud", "her plate")])
shot("He found us", R("home", night=True), "DARK", [A("maman", [0, -1.9], face="scared", talk=True)], C("close", "maman", yaw=0), [], [N("sting", "found us")])
PO = lambda *p: mur(door(2.1, color="#4a2a3a", glow="#ff5a3a"), *p, wall="#c8c0dc", night=True)
shot("And on the wall", PO(), "INDOOR_COOL", DEUX("point", 90, 0.1), X([0.7, 1.7, 2.4], [0.75, 1.3, -4.0], [0.8, 1.6, 1.8], fov=56), [], [N("creak", "the front door")])
shot("And they started", PO(), "INDOOR_COOL", [*DEUX("run", -80, -0.3), A("moi", [0.9, -1.6], yaw=190, face="scared")], X([0.1, 1.8, 2.6], [0.1, 1.25, -4.0], [0.0, 1.7, 2.0], fov=56), [F("shake", "to run", dur=0.4, amount=0.04)], [N("sting", "to run")])
shot("Subscribe", PO(), "SPOOKY", [A("moi", [0, -1.6], do="scared", face="scared")], C("close", "moi", yaw=0), [T("PART 2?", "Subscribe", size=130)], [N("pop", "Subscribe")])
lib_en.done("Here, your shadow moves before you do 👤 (Part 1)", ["shadow", "before", "Ten", "seconds", "bread", "sneezes", "cards", "loses", "run", "never", "lazy", "sun", "closed", "arm", "closet", "talking", "drawing", "Two", "two", "found", "shadows", "door", "Subscribe"])
