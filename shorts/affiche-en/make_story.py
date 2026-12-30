import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_new import *
H = {"skin": "#a86a40", "shirt": "#3a7a4a", "shirt_detail": "vest", "shirt2": "#f0e0c0", "pants": "#4a4a5a", "shoes": "#c83a2a", "hair": {"style": "afro", "color": "#17110e"}}
star(H, ("#17110e", "long", "#d8a030"))
CAST["maman"]["skin"] = CAST["papa"]["skin"] = CAST["mamie"]["skin"] = "#a86a40"
SCARF = [B(0, 0, 0.62, 0.16, 0.42, 1.36, "#d8202c"), B(0.16, 0.22, 0.16, 0.5, 0.06, 0.92, "#d8202c")]
def aff(who, day="FRIDAY", wall="street", scarf=False):  # a poster with the real character framed in it
    k = CAST[who].get("kid"); s = 0.62 if k else 0.54; top = 2.36; z = -1.0
    pcs = [B(0, z - 0.3, 1.7, 2.3, 0.04, 0.45, "#f4ecd4"), B(0, z - 0.26, 1.1, 1.06, 0.03, 1.0, "#a8c0c8"), TXT("MISSING", 0, z - 0.24, top, 1.5, 0.3, "#d8202c"), B(0, z + 0.26, 1.7, 0.56, 0.05, 0.44, "#f4ecd4"), TXT("SINCE " + day, 0, z + 0.3, 0.7, 1.45, 0.22, "#1a1a2a")]
    y = 1.0 - (0.62 if k else 0.78) * s * 1.2
    if scarf: pcs += [dict(q, at=[q["at"][0] * s, z + q["at"][1] * s], w=q["w"] * s, h=q["h"] * s, d=q["d"] * s, y=y + q["y"] * s * 0.98) for q in SCARF]
    CAST[who + "_p"] = dict(CAST[who], scale=(CAST[who].get("scale", 1)) * s)
    base = NU(*pcs, wall="#8a5a4a") if wall == "street" else NU(*pcs, wall="#3a3a4a", night=True)
    return base, [A(who + "_p", [0, z], y=y, face="sad")]
AC = X([0.15, 1.6, 2.0], [0, 1.45, -1.0], [0.05, 1.5, 1.5])
def aff_shot(w, look, a, cam, fx=(), sfx=()): shot(w, a[0], look, a[1], cam, list(fx), list(sfx))
aff_shot(0, "OVERCAST", aff("moi", "FRIDAY"), X([0.3, 1.6, 2.6], [0, 1.5, -1.0], [0.05, 1.5, 1.5]), [HOOK("NOT MISSING YET", 105, 0.05)], [N("sting", gain=0.6)])
shot("Nobody knows who prints", rue(P("sign", 0, -0.8, text="MISSING", scale=1.3)), "OVERCAST", [], X([0.4, 1.5, 3.2], [0, 1.4, -0.8], [0.2, 1.4, 2.4]), [], [N("tick", "prints them")])
aff_shot("You just find your", "OVERCAST", aff("lea", "MONDAY"), AC, [], [N("thud", "on a wall"), N("heartbeat", "With a date")])
aff_shot("The baker's poster said", "OVERCAST", aff("boulanger", "TUESDAY"), AC, [], [N("thud", "said Tuesday")])
shot("We watched him all", dict(type="square", night=True, pieces=[]), "NIGHT", [A("boulanger", [0, -0.6], face="scared"), A("papi", [-1.1, 0.1], yaw=130), A("lea", [1.1, 0.2], yaw=-130), A("prof", [-1.5, -1.0], yaw=70), A("maire", [1.6, -1.0], yaw=-70)], X([0.2, 2.0, 4.6], [0, 1.4, -0.4], [0.1, 1.9, 3.8]), [], [N("tick", "all day"), N("tick", "around him")])
shot("At midnight somebody sneezed", dict(type="square", night=True, hour=12, minute=0, pieces=[]), "NIGHT", [A("maire", [0, 0], do="bow", face="sleepy")], cl("maire", 1.3), [], [N("bell", "At midnight"), N("boing", "somebody sneezed")])
shot("And he was gone", dict(type="square", night=True, pieces=[B(0, -0.6, 0.62, 0.2, 0.62, 0, "#ffffff"), B(0, -0.6, 0.78, 0.34, 0.74, 0.2, "#ffffff")]), "SPOOKY", [A("papi", [-1.1, 0.1], yaw=130), A("lea", [1.1, 0.2], yaw=-130), A("prof", [-1.5, -1.0], yaw=70, face="shocked"), A("maire", [1.6, -1.0], yaw=-70, face="shocked")], X([0.2, 2.0, 4.4], [0, 1.0, -0.4], [0.1, 1.8, 3.4]), [F("flash", dur=0.2)], [N("sting", "was gone")])
shot("This morning I walked", rue(), "MORNING", [A("moi", [-1.2, 0], to=[1.0, 0], do="walk", speed=1.2, face="smile")], C("full", "moi", yaw=0, dist=1.15), [], [N("tick", "to school")])
aff_shot("And I saw my", "SPOOKY", aff("moi", "FRIDAY", scarf=True), X([0.2, 1.7, 1.9], [0, 1.5, -1.0], [0.0, 1.55, 1.1]), [F("flash", dur=0.2)], [N("sting", "my face")])
aff_shot("Missing since Friday Today", "OVERCAST", aff("moi", "FRIDAY", scarf=True), X([0.1, 1.2, 1.4], [0, 0.95, -1.0], [0.0, 1.1, 0.9]), [], [N("thud", "since Friday"), N("heartbeat", "is Thursday")])
aff_shot("In the picture I", "OVERCAST", aff("moi", "FRIDAY", scarf=True), X([0.1, 1.6, 1.0], [0, 1.5, -1.0], [0.0, 1.5, 0.6]), [], [N("ding", "red scarf")])
shot("But I don't have", rue(), "DAY_SUN", [A("moi", [0, 0], do="shrug", face="smile")], up("moi", 0.2), [], [N("pop", "a little better")])
shot("Then Grandma came for", SAL(door(0.3, open=0.6)), "INDOOR_WARM", [A("mamie", [0.2, -2.6], do="give", holds="gift", talk=True, face="happy")], up("mamie", 0.2, 1.35), [], [N("chime", "came for dinner"), N("tick", "made you something")])
shot("It was red", SAL(P("table", 0, -1.4, w=1.4, d=0.8), B(0, -1.35, 0.9, 0.12, 0.5, 0.96, "#d8202c"), B(0.3, -1.05, 0.3, 0.5, 0.06, 0.52, "#d8202c")), "SPOOKY", [A("moi", [0, -2.4], face="shocked")], X([0.2, 1.7, 0.6], [0, 1.25, -1.7], [0.1, 1.6, 0.0]), [F("shake", dur=0.3, amount=0.03)], [N("sting", "was red")])
shot("I threw it in", NOIR(P("fire", 0, -2.2, scale=1.4), B(0, -2.0, 0.8, 0.1, 0.4, 0.3, "#d8202c")), "DARK", [A("moi", [-0.95, -1.7], yaw=60, face="determined")], X([0.4, 1.6, 1.4], [-0.3, 0.9, -2.0], [0.3, 1.5, 0.8]), [], [N("thud", "in the fire")])
shot("I locked my door", NOIR(door(0.3, lock=True)), "DARK", [A("moi", [-0.1, -3.1], face_to=[0.6, -4.3], do="turn_key")], X([1.2, 1.7, -0.6], [0.2, 1.2, -4.0], [1.0, 1.6, -1.1]), [], [N("click", "my door"), N("click", "the window")])
shot("And I sat on", LIT(), "DARK", [A("moi", [0, -2.3], y=0.42, do="sit", holds="lamp_hand", face="scared")], X([0.4, 1.6, 0.8], [0, 1.2, -2.4], [0.3, 1.5, 0.3]), [], [N("heartbeat", "a flashlight")])
CLK = lambda t: NU(B(0, -1.0, 1.9, 0.8, 0.1, 1.1, "#1a1a22"), TXT(t, 0, -0.93, 1.72, 1.6, 0.5, "#ff4a4a"), wall="#2a2a3a", night=True)
KC = X([0.1, 1.5, 2.0], [0, 1.48, -1.0], [0.05, 1.5, 1.6])
shot("Eleven fifty-eight", CLK("11:58"), "DARK", [], KC, [], [N("tick", "Eleven fifty-eight")])
shot("Eleven fifty-nine", CLK("11:59"), "DARK", [], X([0.1, 1.5, 1.7], [0, 1.48, -1.0], [0.05, 1.5, 1.2]), [], [N("tick", "Eleven fifty-nine")])
shot("I heard paper", LIT(), "DARK", [A("moi", [0, -2.0], face="shocked")], cl("moi", 1.0), [], [N("sting", "heard paper")])
shot("Somebody was sliding something", NOIR(door(0.3, lock=True), B(0.3, -3.85, 0.7, 0.03, 0.9, 0.0, "#f4ecd4")), "SPOOKY", [], X([0.9, 1.4, -1.6], [0.3, 0.2, -4.0], [0.6, 1.0, -2.3]), [], [N("creak", "under my door")])
shot("It was a new", NOIR(B(0, -1.8, 0.9, 0.03, 1.2, 0.0, "#f4ecd4"), B(0.3, -1.5, 0.16, 0.035, 0.2, 0.0, "#ffffff")), "DARK", [A("moi", [0, -2.8], do="bow", face="worried")], X([0.2, 2.2, 0.0], [0, 0.6, -2.2], [0.1, 1.9, -0.5]), [], [N("tick", "still wet")])
aff_shot("It wasn't my face", "SPOOKY", aff("maman", "FRIDAY", "night"), X([0.2, 1.6, 2.0], [0, 1.5, -1.0], [0.05, 1.55, 1.2]), [F("flash", "my mom's", dur=0.2)], [N("sting", "my mom's")])
aff_shot("Missing since Friday", "SPOOKY", aff("maman", "FRIDAY", "night"), X([0.1, 1.3, 1.4], [0, 1.1, -1.0], [0.0, 1.2, 0.9]), [], [N("thud", "since Friday")])
shot("And downstairs the front", PO := NOIR(door(0.3)), "DARK", [], X([0.9, 1.7, 0.4], [0.3, 1.3, -4.3], [0.7, 1.6, -0.6]), [F("shake", "door closed", dur=0.35, amount=0.05)], [N("thud", "door closed")])
shot("I ran to the", hall(), "DARK", [A("moi", [1.2, -2.5], y=1.5, yaw=-90, do="run", speed=0.4, face="scared")], X([0.6, 2.3, 1.2], [0.9, 1.9, -2.5], [0.4, 2.2, 0.6]), [], [N("thud", "the stairs")])
shot("Her coat was still", NOIR(door(0.9), B(-0.7, -4.3, 0.7, 1.2, 0.18, 0.7, "#d8a030"), B(-0.7, -4.36, 0.9, 0.08, 0.08, 1.95, "#5a3a22"), B(-0.86, -3.75, 0.2, 0.2, 0.42, 0, "#8a2a3a"), B(-0.56, -3.75, 0.2, 0.2, 0.42, 0, "#8a2a3a")), "DARK", [], X([0.5, 1.7, -1.0], [-0.4, 1.0, -4.2], [0.3, 1.5, -1.6]), [], [N("heartbeat", "her coat"), N("heartbeat", "Her shoes")])
POT = [B(0, -1.35, 0.46, 0.42, 0.42, 0.96, "#e8e8f0"), B(0, -1.13, 0.3, 0.18, 0.02, 1.06, "#d8202c"), B(0, -1.35, 0.38, 0.03, 0.34, 1.38, "#fffce8"), B(0.1, -1.35, 0.07, 0.6, 0.07, 1.2, "#8a5a34"), B(-0.5, -1.3, 0.6, 0.05, 0.5, 0.96, "#f4ecd4")]
shot("And on the kitchen", NOIR(P("table", 0, -1.4, w=1.7, d=0.9), *POT), "SPOOKY", [], X([0.5, 1.9, 1.2], [0, 1.1, -1.4], [0.2, 1.6, 0.2]), [], [N("sting", "pot of glue")])
end_card(NOIR(P("table", 0, -1.4, w=1.7, d=0.9), *POT), "SPOOKY", [A("moi", [0, -2.4], face="shocked")], X([0.1, 1.8, 0.9], [0, 1.4, -2.0], [0.05, 1.7, 0.4]))
done("Here, the missing posters go up before you vanish 📌 (Part 1)", ["missing", "before", "face", "date", "Tuesday", "gone", "Friday", "Thursday", "scarf", "red", "fire", "Eleven", "paper", "wet", "mom's", "coat", "shoes", "glue", "Subscribe"])
