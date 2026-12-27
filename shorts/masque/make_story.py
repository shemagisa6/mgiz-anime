import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CR = "#fbf3e4"
CAST["boul_m"] = dict(CAST["boulanger"], mask="#fff0c8")
CAST["mamie_m"] = dict(CAST["mamie"], mask="#f0b8b0")
CAST["lea_m"] = dict(CAST["lea"], mask="#f4b060", hat={"type": "cat", "color": "#f08a30"})
CAST["maire_m"] = dict(CAST["maire"], mask="#d8d8e8")
CAST["maman_m"] = dict(CAST["maman"], mask=CR)
CAST["moi_m"] = dict(CAST["moi"], mask="#d8ecff")
CAST["disparue"] = dict(CAST["maman"], freckles=True)
CAST["disp_photo"] = dict(CAST["disparue"], shirt="#4a8a6a")
SAL, SALN = R("home"), R("home", night=True)
def masque(x, y, z, c=CR, kind="smile", s=1.0): # un masque posé debout, visage peint
    d = lambda dx, dy, w, h, col, dz=0.03: B(x + dx * s, z + dz * s, w * s, h * s, 0.025 * s, y + dy * s, col)
    p = [d(0, 0, 0.5, 0.48, c, 0), d(-0.12, 0.24, 0.08, 0.1, "#1a1a22"), d(0.12, 0.24, 0.08, 0.1, "#1a1a22")]
    if kind == "smile": p += [d(0, 0.1, 0.2, 0.03, "#1a1a22"), d(-0.11, 0.12, 0.03, 0.05, "#1a1a22"), d(0.11, 0.12, 0.03, 0.05, "#1a1a22")]
    elif kind == "sad": p += [d(0, 0.13, 0.2, 0.03, "#1a1a22"), d(-0.11, 0.09, 0.03, 0.05, "#1a1a22"), d(0.11, 0.09, 0.03, 0.05, "#1a1a22")]
    elif kind == "angry": p += [d(0, 0.1, 0.24, 0.06, "#1a1a22"), d(-0.12, 0.38, 0.14, 0.03, "#1a1a22"), d(0.12, 0.38, 0.14, 0.03, "#1a1a22")]
    else: p += [d(0, 0.08, 0.1, 0.1, "#1a1a22")]
    return p
KI, CO = ["smile", "angry", "sad", "oh"], ["#fff0c8", "#f0b8b0", "#c8e0f8", "#f4b060", "#d8c8f0", "#c8f0d0"]
MURM = [q for r in range(4) for i in range(5) for q in masque(-1.8 + 0.9 * i, 0.35 + 0.78 * r, -4.3, CO[(i + 2 * r) % 6], KI[(i * 3 + r) % 4], 1.2)]
MAG = R("shop", *MURM, bare=True, wall="#7a5a8a")
def rue(*p, **k): return dict(type="street", pieces=list(p), **k)
AFF = [B(0, -1.6, 1.5, 2.0, 0.1, 0.7, "#6b4226"), B(0, -1.53, 1.3, 1.8, 0.03, 0.8, "#f0e4c4"), B(0, -1.6, 0.12, 0.8, 0.12, 0, "#6b4226"), TXT("DISPARUE", 0, -1.48, 2.4, 1.15, 0.26, "#c8202c", "#f0e4c4"), B(0, -1.5, 0.62, 0.78, 0.02, 1.25, "#8ab8c8"), B(0, -1.48, 0.42, 0.38, 0.02, 1.56, "#b8c0d8"), B(0, -1.46, 0.32, 0.32, 0.02, 1.52, "#f4dcc8"), B(0, -1.46, 0.42, 0.26, 0.02, 1.26, "#4a8a6a"), *[B(sx * 0.1 + k, -1.445, 0.014, 0.014, 0.01, y, "#c89878") for sx in (-1, 1) for k in (-0.018, 0.018) for y in (1.6, 1.625)], *[B(sx * 0.08, -1.445, 0.045, 0.06, 0.01, 1.66, "#1a1a22") for sx in (-1, 1)], B(0, -1.445, 0.12, 0.02, 0.01, 1.57, "#1a1a22"), TXT("IL Y A 10 ANS", 0, -1.48, 1.02, 1.0, 0.17, "#2a2a3a", "#f0e4c4")]
TABM = R("home", P("table", 0, -1.2, w=1.5, d=0.8), *masque(0, 0.98, -1.2, "#d8ecff", "smile", 1.5))
CAR = "#a8c8d0"
LAV = [B(0, -4.0, 1.4, 0.24, 0.8, 0.86, "#f4f8fa"), B(0, -4.0, 0.4, 0.86, 0.4, 0, "#dfe8ec"), B(0, -3.95, 1.0, 0.03, 0.5, 1.09, "#a8c0c8"), B(0, -4.28, 0.1, 0.3, 0.1, 1.1, "#c8ccd4"), B(0, -4.42, 1.6, 1.7, 0.06, 1.4, "#c8ccd4"), B(0, -4.38, 1.44, 1.54, 0.03, 1.48, "#bfe4f4", glow=0.35)]
SDB = lambda *p, **k: R("shop", *LAV, *p, bare=True, night=True, wall=CAR, window_x=30, **k)
MIR = dict(type="room", style="shop", furnish=False, night=True, wall=CAR, window_x=30, pieces=pframe(wood="#c8ccd4", mat="#eef6fa"))
COUL = lambda o: R("home", door(0, open=o, color="#8a5a3a", glow="#ffe0a0"), bare=True, night=True, wall="#5a6a9a")
shot(0, MAG, "INDOOR_WARM", [A("moi", [0, -1.6], face="shocked", do="look_around")], C("medium", "moi", dist=1.45, yaw=0), [HOOK("CHOISIS TON VISAGE", 98)], [N("sting", gain=0.6)])
shot("Et tu le gardes", MAG, "INDOOR_COOL", [], X([-1.2, 1.9, -1.2], [-1.0, 1.7, -4.3], [1.0, 1.9, -1.4], [0.9, 1.7, -4.3]), [], [N("thud", "toute ta vie")])
shot("Le boulanger a choisi", R("bakery"), "INDOOR_WARM", [A("boul_m", [0, -1.7], do="hands_hips", face="laugh")], C("medium", "boul_m", yaw=0), [], [N("ding", "un sourire")])
shot("Même quand il s'est", R("bakery"), "INDOOR_COOL", [A("boul_m", [0.3, -1.7], do="hop", face="laugh")], C("full", "boul_m", yaw=0), [T("AÏE !", "cassé le pied", size=150)], [N("thud", "cassé le pied"), N("boing", "il souriait")])
shot("Mamie Rose a choisi", rue(), "DAY_SUN", [A("mamie_m", [0, 0], do="cross_arms", face="angry")], C("close", "mamie_m", yaw=0), [], [N("sting", "la colère", gain=0.6)])
shot("Depuis personne", rue(P("bench", 0, -0.8)), "DAY_SUN", [A("mamie_m", [0, -0.72], y=0.12, do="sit", face="angry"), A("boul_m", [-1.5, -0.6], yaw=60, face="laugh", do="shiver"), A("lea_m", [1.4, -0.5], yaw=-60, face="surprised")], X([0.2, 1.7, 3.6], [0, 1.05, -0.7], [0.1, 1.6, 3.0], fov=48), [], [N("boing", "dans le bus")])
shot("Et Léa a choisi", rue(), "DAY_SUN", [A("lea_m", [0, 0], face="smug", do="idle")], C("medium", "lea_m", yaw=0, dist=0.95, aim_y=0.3), [], [N("pop", "un chat")])
shot("Au moins on me", R("school", P("table", 0, -1.4, w=1.2, d=0.7), bare=True), "INDOOR_WARM", [A("lea_m", [0, -2.1], face="happy", do="cross_arms")], X([0.2, 1.7, 1.2], [0, 1.25, -1.9], [0.1, 1.65, 0.7], fov=46), [T("ZZZ…", "dormir", size=140)], [N("boing", "dormir")])
shot("Une seule règle", R("hall"), "INDOOR_COOL", [A("maire_m", [0, -1.8], do="point_up", face="neutral")], C("medium", "maire_m", yaw=0), [T("JAMAIS !", "ne montre jamais", size=150)], [N("thud", "ne montre jamais")])
shot("Dans notre rue", rue(*AFF), "OVERCAST", [], X([0.9, 1.7, 2.2], [0, 1.6, -1.5], [0.5, 1.7, 1.2], fov=46), [], [N("heartbeat", "une vieille affiche")])
shot("Une dame a disparu", rue(*AFF), "OVERCAST", [], X([0.2, 1.7, 0.6], [0, 1.65, -1.5], [0.08, 1.68, -0.1], fov=46), [], [N("tick", "il y a dix ans"), N("sting", "jamais retrouvée", gain=0.6)])
shot("Moi j'ai dix", SAL, "INDOOR_WARM", [A("moi", [0, -1.6], face="worried", do="idle")], C("medium", "moi", yaw=0), [], [N("tick", "demain")])
shot("Maman a déjà", TABM, "INDOOR_WARM", [A("maman_m", [0.75, -2.1], yaw=-15, face="smile")], X([0.1, 1.8, 1.8], [0.2, 1.45, -1.6], [0.05, 1.75, 1.3], fov=48), [], [N("pop", "mon masque")])
shot("Un garçon sage", SAL, "INDOOR_COOL", [A("moi_m", [0, -1.6], face="smile")], C("close", "moi_m", yaw=0), [], [N("tick", "sage")])
shot("Et toi Maman", SAL, "INDOOR_COOL", [A("moi", [-0.5, -1.6], yaw=35, do="talk", face="confused", talk=True), A("maman_m", [0.55, -1.9], yaw=-15, face="smile")], C("medium", [0, -1.8], yaw=0, dist=1.35))
shot(W("Jamais", W("Et toi Maman")), SAL, "DARK", [A("maman_m", [0, -1.8], face="smile")], C("close", "maman_m", yaw=0), [], [N("thud", W("Jamais", W("Et toi Maman")))])
shot("Mais cette nuit", COUL(0.12), "DARK", [A("moi", [0.55, -1.6], yaw=190, do="idle")], X([-0.4, 1.8, 2.2], [0.2, 1.2, -3.6], [-0.2, 1.7, 1.4], fov=50), [], [N("tick", "de la lumière")])
shot("J'ai poussé la", COUL(0.4), "DARK", [A("moi", [-0.4, -3.0], yaw=150, do="reach", face="worried")], X([0.9, 1.6, -0.6], [-0.1, 1.2, -3.8], [0.7, 1.5, -1.2], fov=48), [], [N("creak", "la porte")])
shot("Maman était de dos", SDB(), "INDOOR_COOL", [A("maman_m", [0, -3.0], yaw=180, do="reach")], X([0.9, 1.8, 0.6], [0, 1.4, -3.8], [0.6, 1.75, -0.2], fov=48), [], [N("heartbeat", "enlevé son masque")])
shot("Et elle l'a posé", SDB(*masque(0.0, 1.12, -3.82, CR, "smile", 0.95)), "INDOOR_COOL", [], X([0.4, 1.7, -2.2], [0, 1.3, -3.9], [0.2, 1.6, -2.7], fov=46), [], [N("click", "sur le lavabo")])
shot("Puis elle a levé", SDB(), "DARK", [A("disparue", [0, -3.0], yaw=180, do="idle")], X([0.3, 1.9, -0.6], [0, 1.75, -4.2], [0.15, 1.9, -1.4], fov=46), [], [N("heartbeat", "le miroir")])
shot("Ce visage je le", COUL(0.4), "DARK", [A("moi", [0, -1.6], face="shocked")], C("close", "moi", yaw=0), [], [N("tick", "je le connaissais")])
shot("Je le vois tous", rue(*AFF), "MORNING", [A("moi", [-1.7, -0.3], to=[-0.75, -0.3], speed=0.7, face="neutral")], X([0.4, 1.7, 2.8], [-0.2, 1.45, -1.2], [0.2, 1.7, 2.2], fov=50), [], [N("sting", "à l'école", gain=0.6)])
shot("C'était la dame", MIR, "INDOOR_COOL", [A("disparue", [0, -1.9], face="sad")], PCAM, [], [N("sting", "de l'affiche")])
shot("Le plancher a craqué", COUL(0.4), "DARK", [A("moi", [0, -1.6], do="scared", face="scared")], C("medium", "moi", yaw=0), [F("shake", "a craqué", dur=0.3, amount=0.04)], [N("creak", "a craqué")])
shot("Elle s'est retournée", SDB(), "INDOOR_COOL", [A("disparue", [0, -2.6], face="shocked")], C("medium", "disparue", yaw=0), [], [N("thud", "retournée")])
shot("Maintenant que tu", SDB(), "DARK", [A("disparue", [0, -2.4], do="talk", face="scared", talk=True)], C("close", "disparue", yaw=0), [], [N("heartbeat", "toi aussi")])
shot("Et en bas quelqu'un", R("home", door(0, color="#a83a3a"), bare=True, night=True, wall="#5a6a9a"), "INDOOR_COOL", [], X([0.6, 1.8, 1.4], [0, 1.3, -4.2], [0.3, 1.6, -0.6]), [F("shake", "a sonné", dur=0.3, amount=0.03)], [N("bell", "a sonné")])
shot("Abonne-toi", SALN, "SPOOKY", [A("moi", [0, -1.5], do="scared", face="scared")], C("close", "moi", yaw=0), [T("PARTIE 2 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, on cache son vrai visage 🎭 (Partie 1)", ["masque", "vie", "sourire", "souriait", "colère", "chat", "règle", "visage", "affiche", "disparu", "Jamais", "lumière", "lavabo", "miroir", "dame", "craqué", "chercher", "sonné", "Abonne-toi"])
