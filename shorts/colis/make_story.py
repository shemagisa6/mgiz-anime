import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CT, CF = "#c89a62", "#a87c48"
CAST["autre"] = dict(CAST["moi"], skin="#e8cdb0", shirt="#7a8a94", shirt_detail="stripes", shirt2="#a8b4bc")
CAST["mamie_c"] = dict(CAST["mamie"], hat={"type": "straw", "color": "#ffffff"})
def carton(x, z, w=1.0, h=0.8, d=0.8, nom=None, y=0, trous=False, lid=0.0, etiq=None):
    p = [B(x, z, w, h, d, y, CT), B(x, z, w * 0.14, h + 0.01, d + 0.02, y, "#e0c088"), B(x, z, w + 0.04, 0.05, d + 0.04, y + h + lid, CF)]
    if nom: p += [B(x, z + d / 2 + 0.015, w * 0.66, h * 0.2, 0.02, y + h * 0.6, "#f4ecd8"), TXT(nom, x, z + d / 2 + 0.05, y + h * 0.7, w * 0.58, h * 0.13, "#2a2a3a", "#f4ecd8")]
    if trous: p += [B(x - 0.26 + 0.26 * i, z + d / 2 + 0.012, 0.1, 0.1, 0.02, y + h * 0.36 + 0.16 * j, "#1a120a") for i in range(3) for j in range(2)]
    return p
PORTE = lambda *p, **k: dict(type="street", pieces=[B(0, -4.4, 7.0, 4.6, 2.0, 0, "#d8a878", texture="brick"), B(0, -4.4, 7.4, 0.3, 2.4, 4.6, "#7a3a2a"), P("door", 0, -3.36, color="#3a6a8a"), B(0, -2.95, 1.8, 0.12, 0.9, 0, "#a8a8a8"), *[B(x, -3.38, 1.1, 1.1, 0.06, 1.3, "#ffe0a0" if k.get("night") else "#9ad0f0") for x in (-2.2, 2.2)], *p], **k)
SAL, SALN = R("home"), R("home", night=True)
GROS = dict(w=1.6, h=1.95, d=1.3)
GC = lambda z=-2.4, **k: carton(0, z, **{**GROS, **k})
SOIR = R("home", P("rug", 0, -1.6), *GC(nom="MAMAN"), P("candle", -2.4, -3.2, y_offset=0), bare=True, night=True, wall="#8a7a9a")
TROU = R("home", P("rug", 0, -1.6), *GC(trous=True), bare=True, night=True, wall="#5a5a7a")
CLE = [B(0, -1.1, 0.5, 0.04, 0.4, 0.97, "#f4f0e6"), B(-0.12, -1.1, 0.16, 0.05, 0.16, 1.01, "#e8c547"), B(0.08, -1.1, 0.3, 0.05, 0.06, 1.01, "#e8c547"), B(0.18, -1.05, 0.05, 0.05, 0.1, 1.01, "#e8c547")]
CH = ["#e02028", "#3a7ad8", "#e8c547", "#3aa05a", "#e86aa8", "#7a4a9c", "#f08030", "#f4f4f4"]
def chaus(x, z, c, y=0): return [B(x, z, 0.14, 0.3, 0.12, y + 0.08, c), B(x, z + 0.08, 0.14, 0.12, 0.28, y, c), B(x, z, 0.15, 0.06, 0.13, y + 0.3, "#ffffff")]
import random; random.seed(3)
CHAUS = [q for i in range(24) for q in chaus(round(-1.9 + (i % 8) * 0.54 + random.uniform(-.08, .08), 2), round(-2.9 + (i // 8) * 0.62, 2), CH[(i * 5) % 8])]
shot(0, PORTE(*carton(0.5, -1.9, 1.5, 1.5, 1.1, "MAMAN")), "DAY_SUN", [A("moi", [-0.62, -1.0], face="shocked", events=[{"t": 1.5, "do": "point"}], yaw=15)], X([0.2, 1.5, 3.0], [0.05, 1.15, -1.4], [0.1, 1.4, 2.3], fov=50), [HOOK("N'OUVRE PAS", 130)], [N("sting", gain=0.6)])
shot("Dans un carton", PORTE(*carton(-0.1, -2.1, nom="POUR TOI")), "DAY_SUN", [], X([1.4, 1.6, 1.6], [0, 0.7, -2.4], [0.8, 1.3, 0.4]), [], [N("thud", "devant ta porte")])
shot("Le boulanger a reçu", R("bakery"), "INDOOR_WARM", [A("boulanger", [0, -1.7], do="hold_up", holds={"type": "key", "color": "#e8c547"}, face="laugh")], C("medium", "boulanger", yaw=0), [], [N("ding", "ses clés")])
shot("Il les cherchait", dict(type="street", pieces=[P("shop", 0, -4.2, text="FERMÉ"), P("tree", 3.2, -2.6)]), "OVERCAST", [A("boulanger", [0, -1.6], yaw=180, do="knock")], X([1.2, 1.7, 2.6], [0, 1.5, -3.0], [0.8, 1.6, 1.8], fov=50), [T("6 ANS", "six ans", size=140)], [N("boing", "six ans")])
shot("Léa a reçu", R("home", *CHAUS, bare=True, wall="#f0c8d8"), "INDOOR_WARM", [A("lea", [0, -2.2], do="shrug", face="shocked")], X([0.4, 2.5, 2.2], [0, 0.8, -2.2], [0.2, 2.2, 1.5], fov=48), [T("40 !", "quarante", size=150)], [N("pop", "quarante"), N("boing", "Toutes différentes")])
shot("Et Mamie Rose a reçu", R("home", wall="#d8c0e0"), "INDOOR_WARM", [A("mamie_c", [0, -1.8], do="hands_hips", face="love")], C("medium", "mamie_c", yaw=0), [F("sparkles", on="mamie_c")], [N("chime", "de mariage")])
shot("Elle ne l'a plus", R("home", P("bed", 0, -2.6), bare=True, night=True, wall="#8a7aa8"), "NIGHT", [A("mamie_c", [0, -2.6], y=0.55, do="sleep", face="smile")], X([1.4, 2.4, 0.6], [0, 0.8, -2.8], [1.1, 2.2, 0.0]), [], [N("boing", "jamais enlevé")])
shot("Une seule règle", PORTE(*carton(0, -2.0, nom="LÉA")), "INDOOR_COOL", [A("maire", [-1.1, -1.5], do="headshake", face="determined", yaw=20)], X([0.4, 1.6, 2.2], [-0.4, 1.0, -1.8], [0.2, 1.5, 1.6], fov=50), [T("PAS À TOI !", "pas à toi", size=115)], [N("thud", "ne l'ouvres jamais")])
shot("Moi je n'ai jamais", PORTE(), "OVERCAST", [A("moi", [0, -1.8], do="shrug", face="bored")], C("medium", "moi", yaw=0), [], [N("tick", "jamais rien")])
shot("Mais ce matin", PORTE(*GC(-2.0)), "MORNING", [A("moi", [1.5, -1.2], face_to=[0, -2.0], face="amazed")], X([0.8, 1.4, 3.2], [0.65, 1.15, -1.8], [0.7, 1.3, 2.7], fov=56), [], [N("thud", "Énorme")])
shot("Plus grand que moi", PORTE(*GC(-2.0)), "MORNING", [A("moi", [1.25, -1.9], face_to=[0, -2.0], face="shocked", do="point_up")], X([0.7, 1.0, 2.2], [0.62, 1.2, -2.0], [0.7, 0.9, 1.8], fov=58), [], [N("boing", "Plus grand")])
shot("Et dessus il y avait", PORTE(*GC(-2.0, nom="MAMAN")), "MORNING", [], X([0.3, 1.6, 1.4], [0, 1.25, -1.4], [0.15, 1.5, 0.4]), [], [N("sting", "de Maman")])
shot("Quand elle l'a vu", PORTE(), "OVERCAST", [A("maman", [0, -1.6], face="shocked", do="scared")], C("close", "maman", yaw=0), [], [N("heartbeat", "toute pâle")])
shot("On ne le garde", PORTE(*GC(-0.9, nom="MAMAN")), "OVERCAST", [A("maman", [1.2, -1.5], face_to=[0, -0.9], do="reach", face="angry", talk=True)], X([0.4, 1.8, 3.2], [0.3, 1.1, -1.0], [0.3, 1.7, 2.6], fov=54), [F("rain")], [N("thud", "poussé dehors")])
shot("Le soir le carton", SOIR, "NIGHT", [A("moi", [1.35, -1.2], face_to=[0, -2.4], face="shocked")], X([0.6, 1.8, 2.6], [0.3, 1.0, -2.0], [0.4, 1.7, 1.9], fov=52), [], [N("sting", "était revenu")])
shot("Maman qu'est-ce que", SALN, "INDOOR_WARM", [A("moi", [-0.5, -1.6], face_to="maman", do="talk", face="worried", talk=True), A("maman", [0.55, -1.9], yaw=30, face="sad")], C("medium", [0, -1.8], yaw=0, dist=1.35))
shot("Rien Va te coucher", SALN, "DARK", [A("maman", [0, -1.8], do="cross_arms", face="angry", talk=True)], C("close", "maman", yaw=0), [], [N("thud", "Rien Va te")])
shot("Cette nuit je suis", SOIR, "NIGHT", [A("moi", [1.7, -0.6], to=[1.2, -1.5], speed=0.8, holds="lamp_hand", face="determined")], X([-0.6, 1.9, 2.5], [0.5, 1.0, -2.0], [-0.3, 1.8, 1.9], fov=52), [], [N("creak", "je suis descendu")])
shot("Sur le côté du carton", TROU, "NIGHT", [], X([0.5, 1.4, 0.8], [0, 0.85, -1.8], [0.25, 1.15, -0.5]), [], [N("tick", "des petits trous"), N("heartbeat", "pour respirer")])
shot("J'ai posé mon oreille", TROU, "NIGHT", [A("moi", [-1.0, -1.75], yaw=85, do="reach", face="worried")], X([-0.9, 1.5, 1.2], [-0.5, 1.2, -1.9], [-0.8, 1.4, 0.7]), [F("shake", "a frappé", dur=0.9, amount=0.03)], [N("thud", "a frappé"), N("thud", W("a frappé") + 1), N("thud", W("a frappé") + 2)])
shot("J'ai reculé", SALN, "DARK", [A("moi", [0, -1.6], do="scared", face="shocked")], C("close", "moi", yaw=0), [], [N("sting", "J'ai reculé")])
ETI = [B(0, -1.0, 2.6, 2.4, 0.1, 0.3, CT), B(0, -0.93, 1.3, 1.35, 0.03, 0.8, "#f4ecd8"), B(0, -0.9, 0.12, 0.12, 0.03, 2.0, "#c8323a"), *[TXT(t, 0, -0.9, y, w, h, c, "#f4ecd8") for t, y, w, h, c in (("PERDU", 1.86, 0.8, 0.24, "#c8323a"), ("IL Y A 10 ANS", 1.54, 1.1, 0.2, "#2a2a3a"), ("CONTENU :", 1.24, 0.8, 0.17, "#2a2a3a"), ("1 GARÇON", 0.98, 1.0, 0.24, "#c8323a"))]]
shot("Et là j'ai lu", R("home", *ETI, bare=True, night=True), "INDOOR_COOL", [], X([0.2, 1.5, 1.6], [0, 1.45, -1.0], [0.05, 1.42, 1.0]), [], [N("thud", "Perdu il y a"), N("sting", "un garçon")])
shot("Dix ans C'est mon", SALN, "DARK", [A("moi", [0, -1.5], face="shocked")], C("extreme", "moi", yaw=0, angle="straight"), [], [N("heartbeat", "C'est mon âge")])
OUV = R("home", P("rug", 0, -1.6), *carton(0, -2.4, 1.6, 1.3, 1.3, trous=True)[:2], B(0.0, -2.95, 1.64, 0.05, 1.3, 2.35, CF), *[B(-0.26 + 0.26 * i, -1.74, 0.1, 0.1, 0.02, 0.5 + 0.16 * j, "#1a120a") for i in range(3) for j in range(2)], bare=True, night=True, wall="#5a5a7a")
shot("Le couvercle s'est", OUV, "NIGHT", [A("autre", [0, -2.35], y=0.62, face="scared", talk=True)], X([0.3, 1.7, 1.2], [0, 1.7, -2.3], [0.15, 1.7, 0.4], fov=46), [], [N("creak", "s'est soulevé")])
shot("C'est qui le garçon", OUV, "SPOOKY", [A("autre", [0, -2.35], y=0.62, do="point", face="confused", talk=True)], X([0.15, 1.75, 0.2], [0, 1.85, -2.3], [0.1, 1.8, -0.4], fov=46), [], [N("sting", "dans ma maison")])
shot("Abonne-toi", SALN, "SPOOKY", [A("moi", [0, -1.6], do="scared", face="shocked")], C("close", "moi", yaw=0), [T("PARTIE 2 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, tout ce que tu perds revient 📦 (Partie 1)", ["perds", "revient", "carton", "clés", "quarante", "chaussettes", "chapeau", "jamais", "Énorme", "Maman", "Rien", "trous", "respirer", "frappé", "Perdu", "garçon", "Dix", "Abonne-toi"])
