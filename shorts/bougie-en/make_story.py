import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_new import *
H = {"skin": "#f0c8a0", "shirt": "#6a8a3a", "shirt_detail": "plaid", "shirt2": "#e8d8a0", "pants": "#4a3a2a", "shoes": "#3a2a1a", "hair": {"style": "curly", "color": "#8a3a1a"}, "freckles": True}
star(H, ("#8a3a1a", "long", "#8a5ac8"), froid=dict(H, kid=True, skin="#b8c8e0", hands="#b8c8e0", shirt="#8a94a8", shirt_detail="stripes", shirt2="#a8b2c4", pants="#6a7488", shoes="#b8c8e0", hair={"style": "curly", "color": "#5a4a58"}))
def bou(x, z, h="kid", l=0.4, c="#f4ecd8", feu=True, bas=False, s=1.0, glow=2.2):  # a candle floating above a head
    y = (Y[h] if isinstance(h, str) else h) - 0.12; o = [B(x, z, 0.15 * s, l * s, 0.15 * s, y, c), B(x, z, 0.24 * s, 0.03, 0.24 * s, y - 0.03, "#c8a040")]
    fl = lambda yy, k=1: [dict(type="box", at=[x, z], w=0.11 * s, h=0.17 * s, d=0.11 * s, y=yy, color="#ffb030", glow=glow), dict(type="box", at=[x, z + 0.02], w=0.06 * s, h=0.1 * s, d=0.1 * s, y=yy + 0.02 * s, color="#fff2b0", glow=glow + 1)]
    if feu: o += fl(y + l * s + 0.02)
    if bas: o = o[:1] + (fl(y + l * s + 0.02) if feu else []) + fl(y - 0.19 * s)
    return o
FU = lambda x, z, y: [B(x + 0.05 * (i % 2), z, 0.1 + 0.04 * i, 0.1, 0.06, y + 0.17 * i, "#b8b8c4") for i in range(4)]
shot(0, rue(*bou(0, 0.4, "kid", 0.45, "#e02a34", bas=True), *bou(-1.2, -0.9, "adult", 0.35), *bou(1.2, -0.9, "adult", 0.08)), "SUNSET", [A("moi", [0, 0.4], face="worried", look=0.3), A("maman", [-1.2, -0.9], face="smile"), A("papi", [1.2, -0.9], face="smile")], X([0.2, 1.5, 4.6], [0, 1.55, 0], [0.1, 1.6, 3.8]), [HOOK("DON'T BLOW", 135, 0.05)], [N("magic", 0), N("sting", gain=0.5)])
CAST["bebe"] = dict(CAST["lea"], scale=0.45)
shot("It lights up when", NU(P("rug", 0, -1.8), *bou(0, -1.8, 1.0, 0.7), wall="#f0c8d8"), "INDOOR_WARM", [A("bebe", [0, -1.8], do="wave", face="happy")], X([0.3, 1.4, 1.4], [0, 0.9, -1.8], [0.2, 1.3, 0.8]), [F("sparkles")], [N("magic", "you're born")])
shot("It gets shorter when", SAL(*bou(0, -1.9, "adult", 0.25)), "INDOOR_WARM", [A("papa", [0, -1.9], do="shrug", face="smile")], up("papa", 0.45, 1.35), [], [N("tick", "get older")])
shot("And you never ever", SAL(*bou(0, -1.9, "adult", 0.3)), "DARK", [A("maman", [0, -1.9], do="headshake", talk=True, face="determined")], up("maman", 0.45, 1.3), [], [N("thud", "blow on it")])
shot("Kids have big candles", rue(*bou(-0.55, 0, "kid", 0.6), *bou(0.7, -0.1, "adult", 0.05)), "GOLDEN", [A("lea", [-0.55, 0], face="happy"), A("papi", [0.7, -0.1], face="smile")], two(0, 1.75, 0.45), [], [N("ding", "a button")])
shot("He walks very slowly", rue(*bou(0, 0, "adult", 0.05)), "OVERCAST", [A("papi", [0, 0], do="tiptoe", face="worried")], C("full", "papi", yaw=0, dist=1.3), [F("leaves")], [N("tick", "very slowly"), N("boing", "the wind")])
shot("Mine is strange It's", rue(*bou(0, 0, "kid", 0.5, "#e02a34", bas=True, s=1.25)), "SUNSET", [A("moi", [0, 0], face="confused")], up("moi", 0.62, 1.35), [], [N("ding", "is strange"), N("sting", "both ends")])
CAST["doc"] = {"skin": "#d8a274", "shirt": "#f8f8f8", "shirt_detail": "open", "shirt2": "#6ab0d8", "pants": "#4a5a7a", "hair": {"style": "side", "color": "#5a5a62"}, "glasses": True}
shot("The doctor looked at", NU(*bou(0, -1.8, "adult", 0.2), wall="#c8e0e8"), "INDOOR_COOL", [A("doc", [0, -1.8], do="think", talk=True, face="confused")], up("doc", 0.4, 1.3), [], [N("boing", "he said")])
shot("I don't like it", NU(*bou(0, -1.8, "kid", 0.5, "#e02a34", bas=True), wall="#c8e0e8"), "INDOOR_COOL", [A("moi", [0, -1.8], face="worried")], up("moi", 0.5, 1.3), [], [N("tick", "say huh")])
shot("But something else is", nrue(), "SPOOKY", [], X([-2.0, 2.0, 5], [0, 2.0, -8], [1.0, 1.9, 4.2], [0.6, 2.0, -8]), [], [N("heartbeat", "this town"), N("sting", "goes out")])
WIN = [B(0, -3.9, 1.8, 1.6, 0.05, 1.0, "#1a2a4a"), B(0, -3.86, 0.08, 1.6, 0.06, 1.0, "#7a4a2a"), B(0, -3.86, 1.9, 0.08, 0.06, 1.8, "#7a4a2a")]
shot("There's no wind The", NOIR(*WIN), "DARK", [], X([0.6, 1.7, -0.4], [0, 1.7, -3.9], [0.4, 1.7, -1.0]), [], [N("tick", "are closed")])
shot("But in the morning", LIT(*FU(0, -3.6, 1.5)), "MORNING", [A("boulanger", [0, -2.8], y=0.55, do="lie", face="sleepy")], X([0.9, 2.1, 0.4], [0, 1.2, -3.0], [0.7, 2.0, -0.2]), [], [N("heartbeat", "little smoke"), N("sting", "wake up")])
GP = lambda *p, f=True: LIT(*bou(-0.35, -3.5, 1.25, 0.05, feu=f), *p)
shot("So tonight I stayed", GP(*bou(0.9, -2.4, "kid", 0.5, "#e02a34", bas=True)), "DARK", [A("papi", [0, -2.8], y=0.55, do="lie", face="sleepy"), A("moi", [0.9, -2.4], yaw=-60, face="determined")], X([-0.7, 1.9, 1.0], [0.2, 1.3, -3.0], [-0.5, 1.8, 0.4]), [], [N("tick", "my grandpa")])
shot("I put my hands", GP(), "INDOOR_WARM", [A("moi", [0.5, -2.7], yaw=-110, do="reach", face="worried")], X([-0.6, 1.8, -1.4], [-0.1, 1.35, -3.3], [-0.5, 1.7, -1.9]), [], [N("heartbeat", "little flame")])
shot("At two in the", NOIR(door(0.3, open=0.7, glow="#5a6a9a")), "SPOOKY", [], X([0.9, 1.6, -0.2], [0.3, 1.3, -4.3], [0.6, 1.5, -1.0]), [], [N("bell", "At two"), N("creak", "the door opened")])
shot("It was a boy", NOIR(door(0.3, open=0.7, glow="#5a6a9a")), "DARK", [A("froid", [0.2, -3.2], face="neutral", do="shiver")], X([0.5, 1.5, -0.2], [0.2, 1.0, -3.2], [0.4, 1.4, -0.8]), [], [N("tick", "was barefoot"), N("sting", "at all")])
shot("He walked to the", GP(), "DARK", [A("papi", [0, -2.8], y=0.55, do="lie", face="sleepy"), A("froid", [0.75, -2.7], yaw=-90, do="reach", face="sad")], X([-0.6, 1.9, 0.9], [0.2, 1.15, -3.0], [-0.4, 1.8, 0.4]), [], [N("thud", "to the bed"), N("creak", "deep breath")])
shot("Stop I said Why", NOIR(*bou(0, -1.8, "kid", 0.5, "#e02a34", bas=True)), "DARK", [A("moi", [0, -1.8], do="hold_up", talk=True, face="angry")], up("moi", 0.45, 1.3), [F("shake", dur=0.3, amount=0.04)], [N("thud", "Stop")])
shot("He looked at me", NOIR(), "INDOOR_COOL", [A("froid", [0, -1.8], do="shiver", face="scared")], cl("froid", 1.1), [], [N("heartbeat", "was shaking"), N("tick", "were blue")])
shot("I'm not blowing them", NOIR(), "INDOOR_COOL", [A("froid", [0, -1.8], do="shiver", talk=True, face="sad")], cl("froid", 1.0), [], [N("tick", "he said"), N("sting", "get warm")])
shot("And he came closer", NOIR(*bou(-0.5, -1.7, "kid", 0.5, "#e02a34", bas=True)), "DARK", [A("moi", [-0.5, -1.7], yaw=40, face="scared"), A("froid", [0.45, -1.8], yaw=-40, face="sad")], two(-1.75, 1.45, 0.4), [], [N("tick", "came closer")])
shot("And his face was", NOIR(), "INDOOR_WARM", [A("froid", [0, -1.7], face="neutral")], cl("froid", 0.95), [], [N("heartbeat", "my candle")])
shot("And I knew that", NOIR(), "DARK", [A("moi", [0, -1.7], face="shocked")], C("extreme", "moi", yaw=0, angle="straight"), [], [N("thud", "that face")])
shot("It was my face", NOIR(), "INDOOR_WARM", [A("froid", [0, -1.7], face="smile")], C("extreme", "froid", yaw=0, angle="straight"), [F("flash", dur=0.2)], [N("sting", "my face")])
shot("You have two flames", NOIR(*bou(0, -1.8, "kid", 0.5, "#e02a34", bas=True, s=1.25)), "DARK", [A("moi", [0, -1.8], face="shocked")], up("moi", 0.62, 1.3), [], [N("heartbeat", "two flames"), N("sting", "is mine")])
end_card(NOIR(*bou(-0.5, -1.7, "kid", 0.5, "#e02a34", bas=True)), "SPOOKY", [A("moi", [-0.5, -1.7], yaw=30, face="scared"), A("froid", [0.45, -1.8], yaw=-30, face="smile")], two(-1.75, 1.4, 0.35))
done("Here, everyone has a candle above their head 🕯️ (Part 1)", ["candle", "born", "shorter", "never", "blow", "button", "wind", "red", "both", "ends", "huh", "out", "smoke", "wake", "flame", "boy", "barefoot", "no", "Stop", "warm", "face", "two", "mine", "Subscribe"])
