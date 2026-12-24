import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
def radio(x, z, y, on=True, s=1.0): # vieille radio en bois
    b = lambda dx, dy, w, h, d, c, dz=0, **k: B(x + dx * s, z + dz * s, w * s, h * s, d * s, y + dy * s, c, **k)
    p = [b(0, 0, 1.0, 0.66, 0.4, "#8a4a26"), b(0, 0.66, 0.9, 0.08, 0.36, "#6a3418"), b(-0.2, 0.12, 0.5, 0.42, 0.03, "#d8b878", 0.2)]
    p += [b(-0.2, 0.17 + 0.09 * i, 0.44, 0.03, 0.02, "#6a4a2a", 0.22) for i in range(4)]
    p += [b(0.28, 0.4, 0.3, 0.14, 0.03, "#ffb03a" if on else "#3a3028", 0.2, **({"glow": 0.7} if on else {})), b(0.2, 0.14, 0.13, 0.13, 0.06, "#e8c547", 0.21), b(0.37, 0.14, 0.13, 0.13, 0.06, "#e8c547", 0.21), b(0.4, 0.74, 0.03, 0.6, 0.03, "#c8c8d0")]
    return p
TAB = [P("table", 0, -2.7, w=1.7, d=0.9)]
def sal(on=True, night=True, *p, **k): return R("home", *TAB, *radio(0, -2.7, 0.96, on), *p, night=night, **k)
RAD = X([0.5, 1.8, 0.4], [0, 1.35, -2.7], [0.25, 1.65, -0.5])
def gros(t, c="#ffb03a"): # la radio en très gros plan, la phrase affichée au-dessus
    return R("home", *TAB, *radio(0, -2.7, 0.96, True), night=True)
BUL = F("tint", color="rgba(255,170,60,0.10)")
def page(*l, c="#2a2a3a"): return letter(list(l), color=c, night=True)
ESC = [B(-2.4 + 0.5 * i, -4.0, 0.5, 0.34 * (i + 1), 0.9, 0, "#a8784a" if i % 2 else "#98683a") for i in range(9)]
MANT = [B(1.0 + 0.42 * i, -3.42, 0.38, 1.25, 0.2, 0.35, c) for i, c in enumerate(("#c8503a", "#3a5a8a", "#5a7a4a"))] + [B(1.42, -3.45, 1.5, 0.06, 0.06, 1.62, "#6b4226")]
PETITE = [B(1.42, -3.5, 1.0, 1.35, 0.08, 0, "#5a3420"), B(1.42, -3.45, 0.84, 1.22, 0.06, 0, "#8a5a34"), B(1.72, -3.4, 0.09, 0.09, 0.06, 0.6, "#e8c547"), B(1.42, -3.4, 0.9, 0.03, 0.2, 0, "#ffb03a", glow=0.8)]
def hall(*p): return R("home", *ESC, *p, night=True, bare=True, window_x=-4.4)
def micro(x, z, y, on=False): return [B(x, z, 0.3, 0.05, 0.3, y, "#2a2a32"), B(x, z, 0.05, 0.42, 0.05, y, "#8a909c"), B(x, z, 0.2, 0.3, 0.2, y + 0.42, "#c8ccd4"), B(x, z + 0.0, 0.22, 0.05, 0.22, y + 0.5, "#4a4a52"), B(x, z + 0.11, 0.1, 0.06, 0.03, y + 0.3, "#ff2a2a" if on else "#4a2020", **({"glow": 1.0} if on else {}))]
def studio(on=False, *p, feuilles=5): return R("cupboard", P("table", 0, -2.6, w=1.8, d=0.9), *micro(0.0, -2.7, 0.96, on), P("chair", 0, -3.4), *[B(-0.6 + 0.01 * (i % 2), -2.55, 0.36, 0.03, 0.46, 0.96 + 0.035 * i, "#f4ecd8") for i in range(feuilles)], B(0.65, -2.6, 0.16, 0.2, 0.16, 0.96, "#1a1a3a"), P("candle", -1.4, -3.6, y_offset=0.0), *p, night=True, bare=True, w=5, wall="#6a5040", wall_texture="planks")
shot(0, R("home", *TAB, *radio(0, -2.5, 0.96, True, 0.55), night=True), "DARK", [A("moi", [0, -3.25], y=0.15, face="shocked", events=[{"t": 1.3, "do": "scared"}])], X([0, 1.85, 0.5], [0, 1.4, -3.1], [0, 1.8, -0.1]), [HOOK("ELLE SAIT TOUT", 115)], [N("sting", gain=0.6)])
shot("Elle dit une seule", sal(), "INDOOR_WARM", [], RAD, [BUL], [N("click", "une seule phrase"), N("ding", "ça arrive")])
shot("Lundi elle a dit", sal(), "INDOOR_COOL", [], X([0.2, 1.7, 0.3], [0, 1.25, -2.7], [0.1, 1.6, 0.0]), [BUL, T("LUNDI", "Lundi", size=140)], [N("tick", "Lundi")])
shot("Il a glissé", SET("street", B(0.5, 0.35, 0.9, 0.16, 0.2, 0, "#d8904a")), "DAY_SUN", [A("boulanger", [0, 0], do="fall", face="shocked")], C("full", "boulanger", yaw=0), [F("shake", "Il a glissé", dur=0.3, amount=0.05)], [N("thud", "Il a glissé"), N("boing", "une baguette")])
shot("Mardi Mamie Rose", sal(), "INDOOR_COOL", [], X([0.2, 1.7, 0.3], [0, 1.25, -2.7], [0.1, 1.6, 0.0]), [BUL, T("MARDI", "Mardi", size=140)], [N("tick", "Mardi")])
CART = [B(-0.4 + 0.27 * i, -1.55, 0.2, 0.015, 0.28, 0.965, "#ffffff" if i % 2 else "#e84a4a") for i in range(4)]
shot("Elle jouait toute seule", R("home", P("table", 0, -1.6, w=1.7, d=0.9), *CART, wall="#d8c0e0"), "INDOOR_WARM", [A("mamie", [0, -2.4], do="cheer", face="laugh")], X([0.3, 1.9, 1.2], [0, 1.5, -2.2], [0.15, 1.85, 0.6]), [F("confetti")], [N("boing", W("toute seule", W("Elle jouait")))])
shot("Mercredi Léa va", sal(), "INDOOR_COOL", [], X([0.2, 1.7, 0.3], [0, 1.25, -2.7], [0.1, 1.6, 0.0]), [BUL, T("MERCREDI", "Mercredi", size=130)], [N("tick", "Mercredi")])
shot("Bon Ça c'était", SET("street"), "DAY_SUN", [A("lea", [0, 0], do="shrug", face="laugh")], C("medium", "lea", yaw=0), [], [N("boing", "c'était facile")])
shot("Une seule règle", sal(), "INDOOR_COOL", [A("papi", [0.85, -2.7], yaw=-25, do="point_up", face="worried", talk=True)], X([0.35, 1.9, 2.0], [0.35, 1.35, -2.7], [0.35, 1.85, 1.5]), [T("JAMAIS", "jamais", size=150)], [N("thud", "jamais")])
shot("Mais jeudi elle", sal(), "SPOOKY", [], X([0.2, 1.8, 0.4], [0, 1.25, -2.7], [0.1, 1.6, 0.0]), [BUL, T("SOUS L'ESCALIER…", "Sous l'escalier", size=95)], [N("heartbeat", "Sous l'escalier")])
shot("Et Maman l'a éteinte", sal(False), "DARK", [A("maman", [0.85, -2.6], yaw=-50, do="reach", face="scared")], X([-0.5, 1.9, 1.0], [0.3, 1.4, -2.7], [-0.3, 1.8, 0.5]), [F("shake", "D'un coup", dur=0.3, amount=0.04)], [N("click", "l'a éteinte"), N("sting", W("Avant la fin", W("D'un coup")), gain=0.7)])
shot("C'est rien mon", R("home", night=True), "INDOOR_COOL", [A("maman", [0, -1.9], do="shiver", face="embarrassed", talk=True)], C("medium", "maman", yaw=0), [], [N("heartbeat", "tremblait")])
shot("Cette nuit je suis", hall(*MANT), "NIGHT", [A("moi", [-0.9, -2.4], yaw=60, face="determined", holds="lamp_hand", do="hold")], X([0.1, 2.0, 3.0], [0.1, 1.1, -3.0], [0.15, 1.9, 2.3], fov=50), [], [N("creak", "je suis descendu")])
shot("Et sous l'escalier derrière", hall(*MANT), "NIGHT", [], X([1.3, 1.7, 0.6], [1.4, 1.0, -3.4], [1.4, 1.5, -0.6]), [], [N("tick", "les manteaux")])
shot("il y avait une petite", hall(*PETITE), "SPOOKY", [], X([1.0, 1.5, 0.4], [1.42, 0.8, -3.5], [1.3, 1.3, -0.8]), [], [N("creak", "une petite porte")])
shot("Dedans une chaise", studio(), "INDOOR_COOL", [], X([0.7, 2.2, 1.4], [0, 1.1, -2.7], [0.4, 2.0, 0.5], fov=46), [], [N("click", "Un micro"), N("pop", "une pile de feuilles")])
st, cm = page("LE BOULANGER", "VA GLISSER.")
shot("J'ai lu la première", st, "INDOOR_COOL", [], cm, [], [N("tick", W("Le boulanger va glisser", W("J'ai lu la première")))])
st, cm = page("MAMIE ROSE", "VA GAGNER.")
shot("J'ai lu la deuxième", st, "INDOOR_COOL", [], cm, [], [N("tick", "J'ai lu la deuxième")])
shot("C'était l'écriture", studio(), "DARK", [A("moi", [0, -1.4], do="hold", holds="letter", face="shocked")], C("close", "moi", yaw=0), [], [N("sting", "de Maman")])
shot("La radio ne devine", studio(), "INDOOR_COOL", [A("maman", [0, -3.3], do="hold", holds="letter", face="sad")], X([0.3, 1.9, 0.9], [0, 1.45, -3.0], [0.15, 1.8, 0.2]), [F("tint", color="rgba(120,140,255,0.15)")], [N("heartbeat", "qui l'écrit")])
shot("Il restait une feuille", studio(feuilles=1), "INDOOR_COOL", [], X([-0.3, 1.9, -0.6], [-0.5, 1.0, -2.6], [-0.4, 1.6, -1.4]), [F("sparkles")], [N("chime", "L'encre brillait")])
st, cm = page("MON FILS", "VA TOUT DÉCOUVRIR.", "ET CE SERA", "SON TOUR.", c="#8a1a20")
shot("Mon fils va tout", st, "DARK", [], cm, [], [N("sting", "son tour")])
shot("Son tour de quoi", studio(), "DARK", [A("moi", [0, -1.4], do="think", face="scared")], C("close", "moi", yaw=0))
shot("Derrière moi le micro", studio(True), "DARK", [A("moi", [-0.4, -1.4], face="shocked")], X([0.2, 1.8, 2.0], [0, 1.3, -2.4], [0.2, 1.7, 1.5]), [F("flash", "s'est allumé", dur=0.2)], [N("click", "s'est allumé")])
shot("Et une voix que", studio(True), "DARK", [], X([0.3, 1.7, -0.9], [0, 1.45, -2.7], [0.1, 1.55, -1.6]), [], [N("heartbeat", "je ne connaissais pas"), N("sting", "Bonsoir")])
shot("On t'écoute", studio(True), "DARK", [A("moi", [0, -1.4], do="scared", face="shocked")], C("extreme", "moi", yaw=0, angle="straight"), [], [N("thud", "On t'écoute")])
shot("Abonne-toi", studio(True), "DARK", [A("moi", [0, -1.4], do="scared", face="scared")], C("close", "moi", yaw=0), [T("PARTIE 2 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, la radio dit ce qui va arriver 📻 (Partie 1)", ["radio", "phrase", "glissé", "gagner", "bêtise", "jamais", "l'escalier", "éteinte", "porte", "micro", "écriture", "Maman", "l'écrit", "fils", "tour", "voix", "Bonsoir", "Abonne-toi"])
