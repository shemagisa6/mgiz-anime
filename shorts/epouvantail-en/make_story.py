import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_new import *
H = {"skin": "#f4d0a8", "shirt": "#c8323a", "shirt_detail": "open", "shirt2": "#f4f4f4", "pants": "#4a6a9a", "shoes": "#5a3a22", "hair": {"style": "messy", "color": "#a8501c", "color2": "#c86a2c"}, "freckles": True}
star(H, ("#a8501c", "ponytail", "#4a8a5a"), epou={"skin": "#d8b878", "hands": "#e8c860", "shirt": "#7a5a3a", "shirt_detail": "vest", "shirt2": "#5a3a22", "pants": "#4a5a7a", "shoes": "#3a2a1a", "hair": {"style": "bald"}, "hat": {"type": "straw", "color": "#d8b050"}, "scale": 1.12})
def corn(z0=-3.4, rows=3, w=9, gap=0.0, h=1.9):
    out = []
    for r in range(rows):
        for i in range(int(w / 0.62)):
            x = -w / 2 + 0.62 * i + 0.3 * (r % 2)
            if abs(x) < gap: continue
            out += [B(x, z0 - 0.75 * r, 0.09, h + 0.13 * ((i * 7 + r) % 4), 0.09, 0, "#5a8a2a"), B(x + 0.12, z0 - 0.75 * r + 0.02, 0.34, 0.07, 0.1, 0.7 + 0.12 * (i % 3), "#6aa030"), B(x - 0.02, z0 - 0.75 * r + 0.07, 0.15, 0.34, 0.14, h * 0.62, "#f0c030")]
    return out
FI = lambda *p, **k: dict(type="field", pieces=list(p), **k)
def ep(x, z, **k): return A("epou", [x, z], do="tpose", **k)
POL = lambda x, z: [B(x, z - 0.24, 0.12, 2.1, 0.12, 0, "#6a4a2a")]
HO = lambda x=0, **k: P("house", x, -5.5, w=4.4, d=3, h=3.4, color=k.get("c", "#e8d8b8"), color2="#8a3a2a")
shot(0, FI(*corn(-2.2, 4), *POL(0, 0)), "SPOOKY", [ep(0, 0, yaw=180)], X([0.4, 1.4, 4.6], [0, 1.4, 0], [0.2, 1.4, 3.4]), [HOOK("HE MOVES", 150, 0.08)], [N("creak", 0), N("sting", "every night")])
shot("On Monday he was", FI(*corn(-2.2, 4), *POL(0, -1.6)), "SUNSET", [ep(0, -1.6, yaw=180)], X([0.4, 1.8, 6.4], [0, 1.4, -1.6], [0.3, 1.7, 5.6]), [T("MONDAY", y=0.12, size=120)], [N("thud", "On Monday")])
shot("On Tuesday he was", dict(type="street", grass=True, pieces=[*POL(0, -0.8)]), "SUNSET", [ep(0, -0.8, yaw=180)], X([0.4, 1.7, 4.8], [0, 1.4, -0.8], [0.3, 1.6, 4.1]), [T("TUESDAY", y=0.12, size=120)], [N("thud", "On Tuesday")])
FEN = [B(x, 0.9, 0.12, 0.9, 0.08, 0, "#f4f0e4") for x in (-2.1, -1.7, -1.3, -0.9, 0.9, 1.3, 1.7, 2.1)] + [B(sx * 1.5, 0.88, 1.5, 0.09, 0.05, 0.55, "#f4f0e4") for sx in (-1, 1)]
shot("On Wednesday he was", rue(HO(), *FEN, *POL(0, 0)), "SUNSET", [ep(0, 0, yaw=180)], X([0.3, 1.6, 4.0], [0, 1.4, 0], [0.2, 1.5, 3.2]), [T("WEDNESDAY", y=0.12, size=110)], [N("thud", "On Wednesday"), N("sting", "our gate")])
shot("Nobody ever sees him", LIT(), "MORNING", [A("moi", [0, -1.7], do="look_around", face="worried")], up("moi", 0.25), [], [N("tick", "sees him walk")])
shot("You just wake up", LIT(B(-2.2, -4.36, 0.5, 0.7, 0.05, 1.5, "#2a2018"), B(-2.2, -4.34, 0.85, 0.09, 0.05, 1.98, "#2a2018")), "MORNING", [A("moi", [-1.0, -2.6], yaw=-140, face="shocked")], X([0.6, 1.7, -0.2], [-1.8, 1.6, -4.0], [0.2, 1.7, -0.9]), [], [N("sting", "he's closer")])
shot("Dad says he's coming", SAL(), "INDOOR_WARM", [A("papa", [0, -1.9], do="point", talk=True, face="angry")], up("papa"), [], [N("thud", "for us")])
shot("The mayor says he's", place(), "OVERCAST", [A("maire", [0, 0], do="talk", talk=True, face="scared")], up("maire", 0.4, 1.4), [], [N("thud", "whole town")])
CUR = [B(sx * 0.5, -3.8, 0.98, 1.9, 0.08, 0.8, "#8a2a3a") for sx in (-1, 1)] + [B(0, -3.78, 2.4, 0.08, 0.1, 2.7, "#8a5a34")]
shot("So every house has", NOIR(*CUR), "DARK", [A("maman", [0.6, -3.0], yaw=195, do="reach", face="scared")], X([-0.4, 1.7, 0.6], [0.1, 1.5, -3.6], [-0.3, 1.6, 0.0]), [], [N("creak", "your curtains")])
shot("And don't look at", FI(*corn(-2.2, 4), *POL(0, 0)), "SPOOKY", [ep(0, 0, yaw=180)], X([0.2, 1.8, 2.0], [0, 1.9, 0], [0.1, 1.85, 1.3]), [], [N("sting", "his face")])
shot("But I have never", rue(HO()), "OVERCAST", [A("moi", [0, 0], do="think", face="confused")], up("moi", 0.25), [], [N("tick", "Nobody has")])
shot("Because he always has", rue(HO(), *POL(0, 0)), "OVERCAST", [ep(0, 0, yaw=180)], X([0.5, 1.6, 3.2], [0, 1.6, 0], [0.2, 1.75, 1.8]), [], [N("heartbeat", "back to us")])
HOLE = lambda x=0, z=0: [B(x + a, z + 0.17, w, h, 0.03, y, "#1a120c") for a, y, w, h in ((-0.16, 1.28, 0.16, 0.13), (0.12, 1.08, 0.2, 0.16), (-0.08, 0.92, 0.12, 0.1))]
shot("On Thursday he was", rue(HO(), P("bush", -1.8, -1.6), P("flower", 1.3, -0.6), *POL(0, 0)), "SUNSET", [ep(0, 0, yaw=180)], X([0.5, 1.5, 4.2], [0, 1.4, 0], [0.4, 1.4, 3.4]), [T("THURSDAY", y=0.12, size=120)], [N("thud", "On Thursday")])
shot("With his arms wide", rue(HO(), *POL(0, 0)), "SUNSET", [ep(0, 0, yaw=180), A("moi", [0, 1.1], yaw=180)], X([1.1, 1.3, 3.6], [0, 1.4, 0], [0.8, 1.3, 2.9]), [], [N("heartbeat", "wide open")])
shot("And there was mud", rue(HO(), *HOLE()), "OVERCAST", [ep(0, 0, yaw=180)], X([0.4, 1.4, 1.6], [0, 1.2, 0], [0.2, 1.3, 1.1]), [], [N("tick", "his coat"), N("tick", "big holes"), N("sting", "Like bites")])
TO = lambda x, z: [B(x, z, 0.08, 0.7, 0.08, 1.0, "#6a4a2a"), P("fire", x, z, y_offset=1.65, scale=0.35)]
shot("On Friday the whole", dict(type="square", night=True, pieces=[*TO(-1.7, 0.2), *TO(-0.45, 0.4), *TO(0.95, 0.4), *TO(1.85, 0.0)]), "NIGHT", [A("papa", [-1.35, 0], do="cheer", face="happy"), A("maire", [0, 0], do="cheer", face="happy"), A("boulanger", [1.35, 0], do="cheer", face="happy")], X([0.2, 1.6, 5.4], [0, 1.5, 0], [0.1, 1.6, 4.6]), [T("FRIDAY", y=0.1, size=130)], [N("thud", "On Friday"), N("ding", "so happy")])
FIRE = [P("fire", x, 0.25, scale=s) for x, s in ((-0.45, 1.0), (0, 1.5), (0.45, 1.1))]
shot("They burned him", FI(*FIRE, *POL(0, 0), night=True), "NIGHT", [ep(0, 0, yaw=180)], X([0.4, 1.3, 4.2], [0, 1.3, 0], [0.3, 1.2, 3.3]), [F("dust")], [N("thud", "burned him")])
shot("Even the hat", FI(*FIRE, B(0, 0.4, 0.7, 0.06, 0.7, 0.35, "#d8b050"), B(0, 0.4, 0.36, 0.22, 0.36, 0.4, "#d8b050"), night=True), "NIGHT", [], X([0.3, 1.3, 2.4], [0, 0.6, 0.3], [0.2, 1.1, 1.8]), [], [N("tick", "the hat")])
shot("And for the first", dict(type="street", night=True, pieces=[]), "NIGHT", [], X([-2.4, 2.2, 5], [0, 2.2, -8], [1.8, 2.2, 4.4], [1.0, 2.2, -8]), [], [N("chime", "curtains open")])
ASH = [B(0.3 * a, 0.3 * b, 0.34, 0.08, 0.3, 0, c) for a, b, c in ((-1.2, 0, "#3a3a40"), (0, 0.6, "#2a2a30"), (1.1, 0.2, "#44444a"), (0.4, -0.8, "#303036"), (-0.6, 1.2, "#3a3a40"))]
shot("But I found something", FI(*ASH, B(0, 0.1, 0.9, 0.1, 0.4, 0.06, "#8a6a44")), "MORNING", [A("moi", [0, -0.9], do="bow", face="surprised")], X([0.4, 1.8, 2.4], [0, 0.5, -0.2], [0.2, 1.6, 1.8]), [], [N("ding", "in the ashes")])
WOOD = lambda *l: NU(B(0, -1.0, 1.5, 1.5, 0.08, 0.8, "#a8804e"), *[B(0, -0.95, 1.5, 0.02, 0.02, 0.8 + 0.37 * i, "#7a5a34") for i in range(1, 4)], *[TXT(t, 0, -0.92, 2.0 - 0.36 * i, 1.3, 0.28, "#2a1a10") for i, t in enumerate(l)], wall="#4a4a3a")
WC = X([0.15, 1.6, 2.3], [0, 1.5, -1.0], [0.05, 1.55, 1.7])
shot("Somebody had written on", WOOD("..."), "INDOOR_COOL", [], WC, [], [N("tick", "long time ago")])
shot("He's not walking toward", WOOD("HE'S NOT", "WALKING", "TOWARD YOU"), "INDOOR_COOL", [], WC, [], [N("heartbeat", "toward you")])
shot("He's walking backward", WOOD("HE'S", "WALKING", "BACKWARD"), "SPOOKY", [], X([0.1, 1.6, 1.9], [0, 1.5, -1.0], [0, 1.52, 1.3]), [], [N("sting", "walking backward")])
shot("And that's when I", FI(), "OVERCAST", [A("moi", [0, 0], face="shocked")], C("extreme", "moi", yaw=0, angle="straight"), [], [N("thud", "I understood")])
shot("He wasn't looking at", FI(*corn(-3.0, 4), *POL(0, 0.6)), "SPOOKY", [ep(0, 0.6, yaw=180)], X([0.9, 2.2, 4.8], [0, 1.4, -1.0], [0.5, 2.3, 3.8]), [], [N("sting", "at the corn")])
shot("And tonight the corn", FI(*corn(-1.4, 5), night=True), "SPOOKY", [], X([0.5, 1.5, 3.6], [0, 1.2, -1.6], [0.1, 1.3, 1.2]), [F("shake", "is moving", dur=0.8, amount=0.03), F("leaves")], [N("heartbeat", "is moving"), N("creak", "is moving")])
end_card(FI(*corn(-1.6, 5), *[dict(type="box", at=[x, -1.5], w=0.13, h=0.13, d=0.05, y=1.45, color="#ffe040", glow=1.2) for x in (-0.2, 0.2)], night=True), "SPOOKY", [], X([0, 1.5, 2.2], [0, 1.5, -1.6], [0, 1.5, 0.9]))
done("Here, the scarecrow gets closer every night 🌽 (Part 1)", ["scarecrow", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "closer", "face", "back", "bites", "burned", "backward", "corn", "moving", "Subscribe"])
