import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_new import *
H = {"skin": "#8a5634", "shirt": "#f4f4f4", "shirt_detail": "star", "shirt2": "#f0a020", "pants": "#3a5a8a", "shoes": "#f0a020", "hair": {"style": "bun", "color": "#17110e"}}
star(H, ("#17110e", "curly", "#3a9a8a"), sis={"skin": "#8a5634", "shirt": "#e85a9a", "shirt_detail": "heart", "shirt2": "#ffffff", "pants": "#3a3a5a", "hair": {"style": "long", "color": "#17110e"}}, gray={"skin": "#e0d0c0", "shirt": "#8a8a92", "shirt_detail": "vest", "shirt2": "#5a5a62", "pants": "#4a4a52", "hair": {"style": "bald"}, "mustache": "#b8b8bc", "glasses": True}, elle={"skin": "#e8e4f0", "shirt": "#14141c", "dress": "#14141c", "pants": "#14141c", "shoes": "#0a0a0e", "hair": {"style": "long", "color": "#0c0c12"}, "faceless": True, "stretch": [0.9, 1.45, 0.9]})
CAST["gray_p"] = dict(CAST["gray"], shirt="#a8b8d8", shirt_detail="stripes", shirt2="#ffffff", pants="#a8b8d8")
def halo(x, z, h="kid", c="#ffe27a", k=1.0):  # a ring of light and little rays around a person
    top = Y[h] if isinstance(h, str) else h; o = []
    for i in range(12):
        a = math.pi * 2 * i / 12; rx, ry = 0.75 * k, top * 0.46 * k
        o.append(dict(type="box", at=[x + math.cos(a) * (rx + 0.12), z - 0.45], w=0.07 * k + (0.16 * k if i % 2 else 0.05) * abs(math.cos(a)), h=0.07 * k + (0.16 * k if i % 2 else 0.05) * abs(math.sin(a)), d=0.04, y=max(0.03, top * 0.46 + math.sin(a) * (ry + 0.12)), color=c, glow=1.8))
    for w, h, y in ((0.75, 1.06, 0.03), (1.05, 0.92, 0.08), (1.25, 0.7, 0.18), (1.4, 0.42, 0.32)): o.append(dict(type="box", at=[x, z - 0.5], w=w * k, h=top * h, d=0.03, y=top * y, color=c, glow=0.9))
    return o
import math
HS = lambda *p, light=None, **k: dict(type="street", night=True, pieces=[P("house", 0, -4.5, w=4.6, d=3, h=3.6, color="#8a8a96", color2="#3a3a44"), *([dict(type="box", at=[x, -2.94], w=0.85, h=0.95, d=0.06, y=1.35, color="#fff2a8", glow=light) for x in (-1.3, 1.3)] if light else []), *p], **k)
shot(0, nrue(*halo(0, 0.4)), "NIGHT", [A("moi", [0, 0.4], do="look_around", face="amazed")], X([0.2, 1.4, 3.4], [0, 1.15, 0.2], [0.1, 1.4, 2.7]), [HOOK("WHY AM I GLOWING?", 100, 0.06), F("sparkles")], [N("magic", 0), N("sting", gain=0.5)])
shot("Just a little for", nrue(*halo(-0.6, 0, k=0.8), *halo(0.75, 0, "adult", k=1.05)), "NIGHT", [A("lea", [-0.6, 0], face="smile"), A("maman", [0.75, 0], face="love")], two(0, 1.7, 0.25), [], [N("ding", "a friend"), N("chime", "your mom")])
shot("And when you fall", LIT(*halo(0, -2.2, "adult", "#ff9ac8", 1.1)), "DARK", [A("sis", [0, -2.2], face="sleepy", do="sad")], up("sis", 0.1, 1.5), [F("hearts")], [N("boing", "can't sleep"), N("magic", "your room")])
shot("My sister glows every", SAL(*halo(0, -2.0, "adult", "#ff9ac8", 1.1), night=True), "DARK", [A("sis", [0, -2.0], face="embarrassed", do="shrug")], up("sis", 0.1, 1.5), [], [N("bell", "at nine")])
shot("We all know it's", R("bakery"), "INDOOR_WARM", [A("boulanger", [0, -1.7], face="love", do="think")], up("boulanger", 0.35), [F("hearts")], [N("boing", "baker's son"), N("tick", "say nothing")])
shot("Me I glow in", LIT(*halo(0, -1.8, k=0.9)), "MORNING", [A("moi", [0, -1.8], face="happy", do="cheer")], up("moi", 0.1, 1.45), [], [N("magic", "in the morning")])
shot("That's Grandma She thinks", SAL(), "MORNING", [A("mamie", [0, -1.9], do="hold", holds="cup", face="smile")], up("mamie", 0.2), [F("hearts")], [N("chime", "first coffee")])
shot("But my neighbor Mister", HS(), "NIGHT", [A("gray", [1.0, -1.2], face="neutral")], X([1.2, 1.5, 3.0], [1.15, 1.4, -1.2], [1.1, 1.5, 2.0]), [], [N("thud", "never glows"), N("tick", "his birthday")])
shot("He lives alone He", HS(), "NIGHT", [], X([1.6, 1.7, 1.6], [1.25, 1.75, -3], [1.45, 1.75, 0.2]), [], [N("tick", "lives alone"), N("creak", "his curtains")])
shot("And every kid in", rue(), "OVERCAST", [A("lea", [-0.55, 0], yaw=20, talk=True, do="headshake", face="scared"), A("moi", [0.55, 0], yaw=-25, face="confused")], two(0, 1.5, 0.15), [], [N("heartbeat", "sorry for him")])
shot("I felt sorry for", LIT(), "DARK", [A("moi", [0, -1.8], face="sad")], cl("moi", 1.15), [], [N("tick", "last night I")])
shot("I sat at my", NOIR(B(0, -3.9, 1.8, 1.6, 0.05, 1.0, "#1a2a4a"), B(0, -3.86, 0.08, 1.6, 0.06, 1.0, "#7a4a2a"), B(0, -3.86, 1.9, 0.08, 0.06, 1.8, "#7a4a2a")), "DARK", [A("moi", [0, -2.8], yaw=170, face="determined")], X([0.9, 1.7, 0.0], [0, 1.4, -3.6], [0.7, 1.6, -0.6]), [], [N("heartbeat", "as I could")])
shot("And his window lit", HS(light=0.7), "NIGHT", [], X([1.6, 1.7, 1.6], [1.25, 1.75, -3], [1.45, 1.75, 0.4]), [F("sparkles")], [N("magic", "lit up"), N("chime", "so proud")])
shot("Then it got brighter", HS(light=1.6), "NIGHT", [], X([1.4, 1.75, 0.4], [1.28, 1.8, -3], [1.3, 1.8, -0.9]), [], [N("creak", "got brighter"), N("sting", "didn't stop")])
shot("It was as bright", HS(light=4), "NIGHT", [A("moi", [0.7, -0.4], yaw=180, do="scared")], X([1.3, 1.5, 3.2], [1.0, 1.55, -3], [1.2, 1.5, 2.4]), [F("flash", "the sun", dur=0.25)], [N("magic", "a car"), N("sting", "the sun")])
shot("The whole street woke", nrue(), "SUNSET", [A("papi", [-1.0, -0.3], face="shocked"), A("maman", [0, -0.5], face="shocked"), A("boulanger", [1.0, -0.3], face="shocked")], X([0.1, 1.6, 5.2], [0, 1.4, -0.4], [0.1, 1.6, 4.4]), [], [N("thud", "woke up")])
shot("And Mister Gray ran", HS(*halo(0, 0, "adult", k=1.25), light=4), "NIGHT", [A("gray_p", [0, 0], do="scared", talk=True, face="shocked")], X([0.2, 1.5, 3.4], [0, 1.3, 0], [0.1, 1.5, 2.6]), [F("shake", dur=0.5, amount=0.04)], [N("thud", "ran outside"), N("sting", "was screaming")])
shot("Turn it off Turn", nrue(*halo(0, 0, "adult", k=1.25)), "NIGHT", [A("gray_p", [0, 0], do="hold_up", talk=True, face="scared")], cl("gray_p", 1.15), [], [N("heartbeat", "Turn it off"), N("sting", "can see me")])
shot("And that's when I", nrue(), "NIGHT", [A("moi", [0, 0], face="shocked")], C("extreme", "moi", yaw=0, angle="straight"), [], [N("thud", "understood something")])
shot("Nobody thinks that hard", nrue(*halo(0, 0, "adult", "#ff5a4a", 1.25)), "SPOOKY", [A("gray_p", [0, 0], face="scared", do="shiver")], up("gray_p", 0.1, 1.5), [], [N("heartbeat", "that hard"), N("sting", "they love")])
shot("And at the end", nrue(), "SPOOKY", [A("elle", [0, -4.5])], X([0.4, 1.4, 2.4], [0, 1.6, -4.5], [0.2, 1.4, 0.8]), [], [N("heartbeat", "very tall"), N("sting", "the corner")])
end_card(nrue(), "SPOOKY", [A("elle", [0, -1.2])], X([0.2, 1.7, 1.8], [0, 2.0, -1.2], [0.1, 1.8, 1.2]))
done("Here, you glow when somebody thinks about you ✨ (Part 1)", ["glow", "friend", "mom", "love", "nine", "nothing", "Grandma", "never", "alone", "sorry", "lit", "brighter", "car", "sun", "off", "see", "Nobody", "tall", "Subscribe"])
