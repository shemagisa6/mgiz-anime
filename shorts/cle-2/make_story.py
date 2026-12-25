import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
G = "#ffc83a"
def key(x, z, y, s=1.0, c=G): # une grosse clé en blocs, tête en haut
    b = lambda dx, dy, w_, h_: dict(type="box", at=[x + dx * s, z], w=w_ * s, h=h_ * s, d=0.08 * s, y=y + dy * s, color=c)
    return [b(-0.13, 0.5, 0.09, 0.35), b(0.13, 0.5, 0.09, 0.35), b(0, 0.76, 0.35, 0.09), b(0, 0.5, 0.35, 0.09), b(0, 0, 0.1, 0.5), b(0.11, 0.02, 0.14, 0.08), b(0.11, 0.16, 0.12, 0.08)]
K = {"type": "key", "color": G, "glow": 0.5}
CAVE = lambda *p: dict(type="room", style="cave", furnish=False, night=True, pieces=list(p))
RED = lambda o=0.0: door(0, z=-4.2, open=o, color="#c8232c", lock=(o == 0))
MUR = [p for r in range(3) for i in range(5) for p in key(-1.9 + i * 0.95, -4.35, 0.75 + r * 1.05, 0.62)] + [dict(type="text", text="MOI", at=[-1.9 + i * 0.95, -4.3], y=0.62 + r * 1.05, w=0.4, h=0.16, color="#ffffff") for r in range(3) for i in range(5)]
AS = [dict(type="box", at=[0, -3.2], w=0.55, h=0.05, d=0.55, y=0.02, color="#f4f4f4"), dict(type="bread", at=[0, -3.2], y_offset=0.08)]
CAST["moi_3"] = dict(CAST["moi"], shirt="#6a7080", pants="#3a3a42", hair={"style": "curly", "color": "#5a3820"})
CAST["moi_7"] = dict(CAST["moi"], shirt="#a8643a", hat={"type": "cap", "color": "#5a7a3a"})
CAST["moi_5"] = dict(CAST["moi"], shirt="#7a5a9a", hair={"style": "mohawk", "color": "#5a3820"})
CAST["moi_9"] = dict(CAST["moi"], shirt="#5a8a5a", scarf="#c8504a")
CAST["moi_1"] = dict(CAST["moi"], shirt="#8a8a80", hair={"style": "long", "color": "#5a3820"})
def bande(ws, z=-2.6, dx=0.95, face="neutral", do="idle", **k): return [A(w, [(i - (len(ws) - 1) / 2) * dx, z - 0.25 * (i % 2)], face=face, do=do, **k) for i, w in enumerate(ws)]
_c = ["#c85a5a", "#d8a83a", "#4a6ab8", "#3a8a7a", "#b86a9a", "#7a9a3a", "#d87a3a", "#5a4a8a", "#8ab8c8", "#a83a4a"]
for _i, _c1 in enumerate(_c): CAST["moi_x%d" % _i] = dict(CAST["moi"], shirt=_c1, hair={"style": ("short", "spiky", "side", "curly", "bald")[_i % 5], "color": "#5a3820"})
def seize(**k): # les seize garçons, quatre rangs de quatre
    r = (["moi_5", "moi_1", "moi", "moi_9"], ["moi_3", "moi_x0", "moi_x1", "moi_7"], ["moi_x2", "moi_x3", "moi_x4", "moi_x5"], ["moi_x6", "moi_x7", "moi_x8", "moi_x9"])
    return [a for i, w in enumerate(r) for a in bande(w, -1.3 - 0.85 * i, 0.62 + 0.13 * i, **k)]
TOUS = ["moi_3", "moi_7", "moi_5", "moi_9", "moi_1"]
BOU = P("candle", 1.7, -3.6), P("candle", -1.8, -3.4)
CARTES = [P("crate", 0, -1.6, s=1), *[B(-0.24 + 0.16 * i, -1.5, 0.12, 0.012, 0.17, 0.82, c) for i, c in enumerate(("#ffffff", "#f4d8d8", "#ffffff", "#d8e0f8"))]]
FERM = lambda *p: CAVE(door(0, z=-4.2, open=0, color="#c8232c"), *p)
def lit(*p, **k): return R("home", P("bed", 0, -2.8), P("shelf", -2.6, -4.2), P("rug", 0, -0.6, w=3, d=1.8), B(1.4, -1.6, 0.34, 0.34, 0.34, 0, "#d23c3c"), B(1.75, -1.3, 0.26, 0.26, 0.26, 0, "#3d7be0"), *p, bare=True, **k)
shot(0, CAVE(*BOU), "DARK", [A("moi", [-0.45, -1.4], yaw=60, face="shocked", do="scared"), A("moi_3", [0.5, -1.7], yaw=-50, face="bored")], C("medium", [0, -1.55], yaw=0, dist=1.42, angle="straight"), [HOOK("C'EST… MOI ?!", 130)], [N("sting", gain=0.6)])
shot("Et derrière la porte", CAVE(door(0, z=-4.2, open=0.7, color="#c8232c", glow="#ffd84a")), "DARK", [A("moi", [0.55, -2.6], yaw=190, do="idle")], X([-0.6, 1.8, 0.8], [0.1, 1.3, -3.8], [-0.4, 1.7, 0.0], fov=50), [], [N("creak", "la mienne")])
shot("Avec mon visage", CAVE(*BOU), "INDOOR_COOL", [A("moi_3", [0, -1.7], face="bored")], C("close", "moi_3", yaw=0), [], [N("heartbeat", "mon visage")])
shot("Moi je suis", CAVE(*BOU), "INDOOR_COOL", [A("moi_3", [0, -1.7], face="smug", do="hands_hips", talk=True)], C("medium", "moi_3", yaw=0), [T("N° 3", "le numéro trois", size=170)], [N("pop", "numéro trois")])
shot("Derrière lui il", CAVE(*BOU), "INDOOR_COOL", bande(["moi_7", "moi_5", "moi_9"], -2.2, face="neutral"), C("medium", [0, -2.3], yaw=0, dist=1.95), [], [N("tick", "un autre"), N("tick", "Puis un autre")])
shot("Ils jouaient aux", CAVE(*CARTES, *BOU), "INDOOR_WARM", [A("moi_5", [-0.75, -2.1], yaw=40, face="smug"), A("moi_7", [0.75, -2.1], yaw=-40, face="confused"), A("moi_1", [0, -2.5], face="laugh")], X([0.2, 2.0, 1.5], [0, 1.2, -2.1], [0.1, 1.9, 1.0], fov=50), [], [N("pop", "aux cartes"), N("sting", "ma tête", gain=0.5)])
shot("Mais qui êtes-vous", CAVE(*BOU), "DARK", [A("moi", [0, -1.6], do="talk", face="scared", talk=True)], C("close", "moi", yaw=0))
shot("On est toi", CAVE(*BOU), "DARK", [A("moi_3", [0, -1.7], do="talk", face="neutral", talk=True)], C("close", "moi_3", yaw=0), [], [N("thud", "On est toi")])
shot("Chaque fois que", FERM(*BOU), "DARK", [], X([0.5, 1.8, -0.4], [0, 1.3, -4.2], [0.2, 1.6, -1.6], fov=48), [F("shake", "elle se referme", dur=0.3, amount=0.04)], [N("thud", "elle se referme")])
shot("Et là-haut un", lit(), "MORNING", [A("moi", [0, -2.9], y=0.62, do="sit", face="smile")], X([0.6, 2.0, 1.2], [0, 1.2, -2.9], [0.4, 1.9, 0.5], fov=48), [F("sparkles")], [N("chime", "dans ton lit")])
shot("Avec tes jouets", R("home"), "GOLDEN", [A("maman", [0.42, -1.8], yaw=-35, face="love", do="idle"), A("moi", [-0.42, -1.5], yaw=35, face="happy")], C("medium", [0, -1.65], yaw=0, dist=1.3), [F("hearts")], [N("tick", "Ta maman"), N("heartbeat", "aucun souvenir")])
shot("J'ai couru vers", FERM(), "DARK", [A("moi", [0.3, -0.6], to=[0.3, -3.0], speed=2.6, do="run", yaw=180)], X([-0.7, 1.9, 1.6], [0.1, 1.1, -3.2], [-0.5, 1.8, 0.8], fov=50), [], [N("thud", "Fermée")])
shot("Et de ce côté", FERM(), "INDOOR_COOL", [A("moi", [-0.55, -3.2], yaw=150, do="reach", face="scared")], X([0.7, 1.6, -1.2], [0, 1.2, -4.0], [0.5, 1.5, -1.9], fov=46), [], [N("sting", "pas de serrure", gain=0.6)])
BIS = {"type": "box", "w": 0.26, "h": 0.07, "d": 0.26, "color": "#c8904a"}
shot("Le numéro sept", CAVE(*BOU), "INDOOR_WARM", [A("moi_7", [0, -1.7], do="give", holds=BIS, face="smile", talk=True)], C("medium", "moi_7", yaw=0), [], [N("pop", "un biscuit"), N("boing", "On s'habitue")])
shot("Et Maman Elle", CAVE(*BOU), "DARK", [A("moi", [0, -1.6], do="talk", face="cry", talk=True)], C("close", "moi", yaw=0), [], [N("heartbeat", "Elle sait")])
shot("Elle nous apporte", CAVE(RED(), *AS, *BOU), "DARK", [A("maman", [0.72, -2.8], face_to=[0, -3.4], do="bow", face="sad")], X([-1.4, 1.8, -0.2], [0.3, 1.0, -3.3], [-1.0, 1.75, -0.7], fov=50), [], [N("tick", "toutes les nuits")])
shot("Elle a la même", CAVE(*key(0, -1.2, 0.85, 1.4)), "INDOOR_COOL", [], X([0.3, 1.5, 1.8], [0, 1.45, -1.2], [0.1, 1.5, 1.2], fov=44), [F("sparkles"), T("1 SEULE FOIS", "qu'une seule fois", size=115)], [N("ding", "la même clé"), N("thud", "qu'une seule fois")])
shot("Une fois pour", CAVE(*BOU), "DARK", [A("moi", [0, -1.6], face="confused", talk=True, do="talk")], C("medium", "moi", yaw=0))
shot("Personne n'a répondu", CAVE(*BOU), "DARK", bande(["moi_3", "moi_7", "moi_9"], -2.0, face="worried"), C("medium", [0, -2.1], yaw=0, dist=1.95), [], [N("heartbeat", "Personne")])
shot("Parce que derrière", FERM(*BOU), "SPOOKY", [], X([0.6, 1.7, 0.4], [0, 1.3, -4.2], [0.3, 1.6, -1.2], fov=48), [F("shake", "des pas", dur=0.4, amount=0.03)], [N("thud", "entendu"), N("thud", "des pas")])
OUVE = lambda *p: CAVE(door(0, z=-4.2, open=0.9, color="#c8232c", glow="#ffe8b0"), *p)
shot("La clé a tourné", FERM(), "DARK", [], X([0.2, 1.5, -2.0], [0.1, 1.2, -4.2], [0.15, 1.4, -2.6], fov=44), [F("flash", "s'est ouverte", dur=0.3)], [N("click", "a tourné"), N("creak", "s'est ouverte")])
shot("Maman était là", OUVE(), "GOLDEN", [A("maman", [0, -2.8], do="shiver", face="cry", holds=K)], C("medium", "maman", yaw=0), [], [N("heartbeat", "Elle tremblait")])
shot("Elle a regardé", CAVE(*BOU), "INDOOR_COOL", seize(face="worried"), X([0.2, 2.9, 2.9], [0, 0.95, -2.2], [0.1, 2.8, 2.4], fov=52), [T("16", "seize visages", size=200)], [N("tick", "seize visages")])
shot("Je ne peux en", OUVE(), "DARK", [A("maman", [0, -2.4], do="talk", face="cry", talk=True)], C("close", "maman", yaw=0), [], [N("sting", "le vrai")])
shot("Il y a eu", CAVE(*BOU), "DARK", [A("moi", [0, -1.6], face="shocked")], C("close", "moi", yaw=0, dist=0.72), [], [N("heartbeat", "grand silence")])
shot("Et on a tous", CAVE(*BOU), "INDOOR_WARM", seize(face="determined", do="hold_up", talk=True), X([0.2, 2.9, 3.0], [0, 1.05, -2.2], [0.1, 2.8, 2.5], fov=52), [], [N("sting", "levé la main"), N("thud", W("Moi", W("levé la main")))])
shot("Abonne-toi", CAVE(*BOU), "SPOOKY", [A("moi", [0, -1.5], do="scared", face="scared")], C("close", "moi", yaw=0), [T("PARTIE 3 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, tout le monde naît avec une clé 🔑 (Partie 2)", ["clé", "porte", "visage", "trois", "autre", "tête", "toi", "referme", "lit", "souvenir", "Fermée", "serrure", "sept", "biscuit", "Maman", "fois", "pas", "tourné", "seize", "vrai", "silence", "Moi", "Abonne-toi"])
