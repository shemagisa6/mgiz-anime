import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["moi_p"] = dict(CAST["moi"], scale=0.45)
CAST["moi_mp"] = dict(CAST["moi"], scale=0.72)
CAST["boul_p"] = dict(CAST["boulanger"], scale=0.62)
CAST["lea_p"] = dict(CAST["lea"], scale=0.34)
CAST["mamie_g"] = dict(CAST["mamie"], scale=1.75)
CAST["papa_p"] = {"skin": "#f2c79b", "shirt": "#5a7a9a", "shirt_detail": "buttons", "shirt2": "#d8e0e8", "pants": "#4a3a2a", "hair": {"style": "short", "color": "#5a3820"}, "beard": "#5a3820", "scale": 0.3}
CAST["papa_z"] = dict(CAST["papa_p"], scale=1.0)
CAST["papa_pp"] = dict(CAST["papa_p"], scale=0.2)
SAL = lambda *p, **k: R("home", *p, **k)
def rue(*p, **k): return dict(type="street", pieces=list(p), **k)
W1, W2 = "#f0a8b8", "#8a4a6a"
def maison(x=0, z=-1.4, y=0.0, s=1.0, toit=True, lum=True): # la maison de poupée
    b = lambda dx, dz, w, h, d, dy, c, **k: B(x + dx * s, z + dz * s, w * s, h * s, d * s, y + dy * s, c, **k)
    g = dict(glow=1.0) if lum else {}
    p = [b(0, 0, 1.6, 1.1, 1.0, 0, W1), b(0, 0.51, 0.34, 0.6, 0.03, 0.02, "#6a3a2a"), b(0.1, 0.53, 0.05, 0.05, 0.02, 0.3, "#ffd84a")]
    for sx in (-1, 1): p += [b(sx * 0.5, 0.51, 0.36, 0.36, 0.02, 0.48, "#ffffff"), b(sx * 0.5, 0.52, 0.28, 0.28, 0.02, 0.52, "#ffd880" if lum else "#3a4a6a", **g), b(sx * 0.5, 0.535, 0.03, 0.3, 0.02, 0.51, "#ffffff")]
    if toit: p += [b(0, 0, 1.8 - 0.36 * i, 0.17, 1.2 - 0.08 * i, 1.1 + 0.17 * i, W2) for i in range(5)] + [b(0.45, 0, 0.18, 0.45, 0.18, 1.35, "#a85a4a")]
    return p
def cham(*p, **k): return R("home", P("table", 0, -1.8, w=2.4, d=1.4), *p, bare=True, night=True, **k)
# l'intérieur, à l'échelle d'une vraie pièce (vu de la fenêtre)
CADRE = [B(sx * 0.46, 0.6, 0.12, 1.5, 0.06, 0.9, "#ffffff") for sx in (-1, 1)] + [B(0, 0.6, 1.04, 0.1, 0.06, yy, "#ffffff") for yy in (0.86, 2.24)]
PHOTO = [B(0.6, -4.32, 1.0, 1.2, 0.05, 1.5, "#c8a04a"), B(0.6, -4.28, 0.84, 1.04, 0.02, 1.58, "#bfe0f0"), B(0.6, -4.27, 0.58, 0.42, 0.02, 1.98, "#d8c070"), B(0.6, -4.26, 0.46, 0.44, 0.02, 1.92, "#f2cca4"), B(0.6, -4.25, 0.6, 0.16, 0.04, 2.3, "#26262e"), B(0.6, -4.23, 0.44, 0.05, 0.06, 2.27, "#ffd02a"), *[B(0.6 + s * 0.1, -4.24, 0.06, 0.08, 0.01, 2.1, "#1a1a22") for s in (-1, 1)], B(0.6, -4.24, 0.18, 0.03, 0.01, 2.0, "#1a1a22"), B(0.6, -4.26, 0.6, 0.32, 0.02, 1.6, "#26262e"), B(0.57, -4.25, 0.07, 0.12, 0.02, 1.74, "#ffd02a"), B(0.63, -4.25, 0.07, 0.12, 0.02, 1.65, "#ffd02a")]
TASSE = [P("table", -0.6, -2.2, w=1.0, d=0.8), B(-0.6, -2.1, 0.24, 0.24, 0.24, 0.96, "#e8f0f4"), B(-0.44, -2.1, 0.08, 0.12, 0.06, 1.02, "#e8f0f4"), B(-0.6, -2.1, 0.18, 0.02, 0.18, 1.19, "#5a3420"), *[B(-0.6 + dx, -2.1, 0.03, 0.14, 0.03, 1.28 + dy, "#ffffff", glow=0.4) for dx, dy in ((-0.05, 0), (0.03, 0.12), (-0.02, 0.26))]]
INT = lambda *p: R("home", P("bed", 1.6, -3.0), *TASSE, *PHOTO, *p, bare=True, wall="#e8a8b8", window_x=30)
OUV = lambda *p, **k: R("home", P("table", 0, -1.8, w=2.6, d=1.6), B(0, -2.3, 1.9, 0.9, 0.06, 0.96, W1), *[B(sx * 0.95, -1.8, 0.06, 0.9, 1.05, 0.96, W1) for sx in (-1, 1)], B(0, -1.8, 1.9, 0.02, 1.0, 0.95, "#c8905a"), B(-0.6, -2.05, 0.4, 0.1, 0.5, 0.97, "#5a7ac8"), B(-0.6, -2.22, 0.34, 0.06, 0.14, 1.07, "#ffffff"), *p, bare=True, night=True, **k)
shot(0, rue(B(0.75, -0.6, 0.5, 1.9, 0.5, 0, "#d23c3c")), "MORNING", [A("moi_p", [0, 0.6], do="scared", face="shocked")], X([0.1, 0.55, 2.4], [0.05, 0.62, 0.3], [0.05, 0.55, 2.0], fov=44), [HOOK("J'AI RÉTRÉCI !", 125)], [N("sting", gain=0.6)])
shot("Un petit mensonge", rue(), "DAY_SUN", [A("moi_mp", [0, 0], do="shrug", face="embarrassed")], X([0.2, 1.4, 3.0], [0, 0.85, 0], [0.1, 1.35, 2.5], fov=44), [T("- 1 CM", "un centimètre", size=130)], [N("boing", "un centimètre"), N("boing", "c'est dix")])
shot("Le boulanger a mis", R("bakery", P("table", 0, -1.2, w=1.5, d=0.8), *[B(-0.36, -1.1, 0.7 - 0.18 * i, 0.22, 0.6 - 0.12 * i, 0.96 + 0.22 * i, "#fff4f6") for i in range(3)], B(-0.36, -1.1, 0.12, 0.18, 0.08, 1.62, "#d23c3c"), TXT("SEL", 0.5, -0.78, 1.1, 0.24, 0.12, "#2a2a3a", "#ffffff"), B(0.5, -0.95, 0.26, 0.36, 0.26, 0.96, "#ffffff")), "INDOOR_WARM", [A("boulanger", [0.3, -2.1], do="facepalm", face="shocked")], X([0.2, 2.0, 1.7], [0, 1.45, -1.8], [0.1, 1.95, 1.2], fov=48), [], [N("thud", "de mariage")])
shot("Depuis il travaille", R("bakery", P("chair", 0, -2.4, rot=0), P("table", 0, -1.2, w=1.5, d=0.8), P("bread", 0.3, -1.1, y_offset=0.96)), "INDOOR_WARM", [A("boul_p", [0, -2.2], y=0.5, do="wave", face="embarrassed")], X([0.4, 1.7, 1.5], [0, 1.15, -1.9], [0.3, 1.65, 1.0], fov=48), [], [N("boing", "sur une chaise")])
shot("Léa a pété", R("school"), "INDOOR_COOL", [A("lea", [0, -1.8], do="scared", face="embarrassed")], C("medium", "lea", yaw=0), [T("PROUT", "a pété", size=170), F("shake", "a pété", dur=0.3, amount=0.03)], [N("boing", "a pété")])
CART = [B(0, -1.0, 1.0, 0.75, 0.45, 0.02, "#3d7be0"), B(0, -0.76, 0.8, 0.34, 0.06, 0.12, "#2a5ab8"), B(0, -0.72, 0.12, 0.1, 0.04, 0.34, "#ffd84a"), *[B(sx * 0.42, -1.0, 0.12, 0.95, 0.12, 0.02, "#2a5ab8") for sx in (-1, 1)]]
shot("Elle est rentrée", rue(*CART), "GOLDEN", [A("lea_p", [0, -1.05], y=0.52, do="wave", face="embarrassed")], X([0.4, 0.95, 1.6], [0, 0.72, -1.0], [0.3, 0.92, 1.1], fov=44), [], [N("pop", "son cartable")])
shot("Et Mamie Rose est", rue(), "DAY_SUN", [A("mamie_g", [0.35, -1.6], do="hands_hips", face="proud"), A("boul_p", [-0.95, -0.6], face="amazed", yaw=30)], X([0.2, 0.7, 4.4], [0.05, 1.75, -1.4], [0.15, 0.7, 3.8], fov=52), [], [N("ding", "la plus grande"), N("pop", "honte de rien")])
shot("Une seule règle", R("hall"), "INDOOR_COOL", [A("maire", [0, -1.8], do="point_up", face="determined", talk=True)], C("medium", "maire", yaw=0), [T("LA VÉRITÉ", "dire la vérité", size=130)], [N("thud", "la vérité")])
shot("Chez moi on", SAL(), "INDOOR_WARM", [A("maman", [0.42, -1.9], yaw=-12, face="smile"), A("moi", [-0.42, -1.5], yaw=12, face="smile")], C("medium", [0, -1.7], yaw=0, dist=1.35), [], [N("tick", "Maman et moi")])
shot("Papa est parti", SAL(P("chair", 0, -2.2)), "INDOOR_COOL", [A("maman", [0, -1.4], face="worried", do="idle")], C("close", "maman", yaw=0), [], [N("heartbeat", "dix ans")])
shot("Mais depuis une", cham(*maison(0, -1.8, 0.96, 0.95)), "DARK", [], X([0.9, 1.9, 1.9], [0, 1.6, -1.7], [0.5, 1.8, 1.0], fov=48), [], [N("sting", "maison de poupée", gain=0.6)])
shot("Alors hier soir", cham(*maison(0.35, -1.8, 0.96, 0.95)), "DARK", [A("moi", [-0.55, -0.85], yaw=125, do="hold", face="worried")], X([-0.2, 1.75, 2.0], [-0.1, 1.45, -1.4], [-0.15, 1.7, 1.5], fov=52), [], [N("heartbeat", "la petite fenêtre")])
shot("Il y avait un", INT(*CADRE), "INDOOR_WARM", [], X([0.0, 1.6, 2.2], [0.1, 1.45, -3.0], [0.1, 1.6, 1.5], fov=50), [], [N("tick", "un petit lit")])
shot("Une petite tasse", INT(), "INDOOR_WARM", [], X([-0.2, 1.7, -0.6], [-0.6, 1.15, -2.1], [-0.35, 1.6, -1.0], fov=44), [], [N("tick", "encore chaude")])
shot("Et au mur", INT(), "INDOOR_WARM", [], X([0.5, 1.9, -1.8], [0.6, 2.05, -4.3], [0.6, 2.0, -2.5], fov=46), [], [N("sting", "De moi")])
shot("J'ai soulevé", OUV(), "DARK", [A("moi", [0, -3.0], y=0.75, do="hold_up", face="amazed", holds={"type": "box", "w": 1.5, "h": 0.14, "d": 0.7, "color": W2})], X([0.3, 2.1, 2.2], [0, 1.85, -2.6], [0.2, 2.05, 1.6], fov=52), [], [N("creak", "le toit")])
shot("Dans un coin", OUV(), "INDOOR_COOL", [A("papa_p", [0.55, -1.95], y=0.97, do="scared", face="scared")], X([0.3, 2.1, 0.6], [0.4, 1.2, -1.95], [0.45, 1.8, -0.3], fov=46), [], [N("heartbeat", "mon pouce")])
shot(W("Papa", W("mon pouce")), SAL(night=True), "DARK", [A("moi", [0, -1.6], face="shocked", talk=True)], C("close", "moi", yaw=0, dist=0.72), [], [N("sting", W("Papa", W("mon pouce")))])
shot("Ne me regarde", INT(), "DARK", [A("papa_z", [0, -1.6], do="facepalm", face="cry", talk=True)], C("medium", "papa_z", yaw=0), [], [N("heartbeat", "S'il te plaît")])
shot("Dis-moi la vérité", SAL(night=True), "INDOOR_COOL", [A("moi", [0, -1.6], do="talk", face="cry", talk=True)], C("close", "moi", yaw=0, angle="high"), [], [N("chime", "redeviendras grand")])
shot("Il a secoué", INT(), "DARK", [A("papa_z", [0, -1.6], do="headshake", face="sad")], C("close", "papa_z", yaw=0), [], [N("tick", "la tête")])
shot("Et il a encore", OUV(), "INDOOR_COOL", [A("papa_pp", [0.2, -1.75], y=0.97, do="sad", face="cry")], X([0.2, 1.9, 0.5], [0.2, 1.15, -1.75], [0.2, 1.65, -0.4], fov=46), [T("- 5 CM", "encore rétréci", size=130)], [N("boing", "encore rétréci")])
shot("Je ne peux pas", INT(), "DARK", [A("papa_z", [0, -1.6], do="talk", face="cry", talk=True)], C("close", "papa_z", yaw=0), [], [N("thud", "mon secret")])
shot("Il a regardé", R("home", door(0.6, open=0.6, color="#6a4a3a", glow="#ffd890"), bare=True, night=True, wall="#5a4a6a"), "DARK", [A("moi", [-0.35, -1.0], face="shocked"), A("maman", [0.6, -3.3], face="neutral")], X([0.1, 1.7, 1.7], [0.1, 1.35, -2.0], [0.12, 1.65, 1.1], fov=50), [], [N("creak", "derrière moi")])
shot("Si je parle", INT(), "SPOOKY", [A("papa_z", [0, -1.6], do="point", face="scared", talk=True)], C("medium", "papa_z", yaw=0), [], [N("sting", "va disparaître")])
shot("Abonne-toi", SAL(night=True), "SPOOKY", [A("moi", [0, -1.5], do="scared", face="scared")], C("close", "moi", yaw=0), [T("PARTIE 2 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, la honte te fait rétrécir 📏 (Partie 1)", ["honte", "rétrécis", "centimètre", "dix", "sel", "chaise", "pété", "cartable", "grande", "règle", "vérité", "Papa", "voyage", "poupée", "lit", "tasse", "photo", "moi", "homme", "pouce", "grand", "rétréci", "secret", "disparaître", "Abonne-toi"])
