import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["jeune"] = {k: v for k, v in dict(CAST["boulanger"], kid=True).items() if k != "mustache"}
CAST["mamie12"] = dict(CAST["mamie"])
CAST["vendeur"] = {"skin": "#a86a42", "shirt": "#6a3a8a", "shirt_detail": "vest", "shirt2": "#c8a83a", "pants": "#2a2a3a", "hair": {"style": "short", "color": "#1a1a1a"}, "hat": {"type": "cap", "color": "#c8a83a"}, "beard": "#1a1a1a"}
CAST["jumeau"] = dict(CAST["moi"])
MARCHE = dict(type="square", fountain=False, clocktower=False, stall=False, pieces=[P("stall", 0, -2.6, text="ANNÉES"), P("stall", -4.4, -4.4, text="FRUITS"), P("crate", 1.9, -2.2), P("barrel", -1.9, -2.2)])
SAB = [B(0, -1.15, 0.7, 0.07, 0.5, 0.96, "#6b4226"), B(0, -1.15, 0.7, 0.07, 0.5, 1.72, "#6b4226"), *[B(sx * 0.3, -1.15, 0.05, 0.7, 0.05, 1.03, "#c8a83a") for sx in (-1, 1)], B(0, -1.15, 0.44, 0.28, 0.32, 1.03, "#e8c98a"), B(0, -1.15, 0.12, 0.12, 0.12, 1.31, "#e8c98a"), B(0, -1.15, 0.4, 0.2, 0.3, 1.5, "#bcd8e8"), B(0, -1.15, 0.24, 0.1, 0.2, 1.42, "#e8c98a")]
def prix(t, *p): return R("bakery", P("table", 0, -1.2, w=1.8, d=0.9), *p, B(0, -1.62, 1.15, 0.42, 0.04, 1.9, "#f4ecd8"), B(0, -1.65, 0.07, 1.0, 0.05, 0.95, "#8a5a32"), TXT(t, 0, -1.58, 2.11, 1.02, 0.27, "#c8323a", "#f4ecd8"), bare=True, wall="#d8b080")
PX = X([0.4, 1.9, 1.5], [0, 1.42, -1.3], [0.25, 1.8, 1.0], fov=46)
CRO = [B(-0.24, -1.2, 0.2, 0.18, 0.3, 1.0, "#c8803a"), B(0, -1.16, 0.3, 0.26, 0.36, 1.0, "#d8904a"), B(0.24, -1.2, 0.2, 0.18, 0.3, 1.0, "#c8803a")]
def roue(x): return [B(x, -1.2, 0.42, 0.1, 0.05, y, "#22222a") for y in (0.98, 1.36)] + [B(x + sx * 0.19, -1.2, 0.09, 0.4, 0.05, 1.02, "#22222a") for sx in (-1, 1)]
VELO = roue(-0.42) + roue(0.42) + [B(0, -1.2, 0.8, 0.06, 0.05, 1.42, "#e02028"), B(-0.2, -1.2, 0.05, 0.3, 0.05, 1.4, "#e02028"), B(-0.2, -1.2, 0.22, 0.05, 0.1, 1.68, "#22222a"), B(0.36, -1.2, 0.05, 0.4, 0.05, 1.35, "#e02028"), B(0.36, -1.2, 0.05, 0.05, 0.4, 1.73, "#22222a")]
SAL, SALN = R("home"), R("home", night=True)
BUR = [P("table", 0, -2.6, w=1.8, d=0.9, color="#6a4a2e"), B(0, -2.1, 0.8, 0.22, 0.06, 0.66, "#8a5a32"), B(0, -2.05, 0.12, 0.05, 0.04, 0.75, "#e8c547")]
CH = lambda *p, **k: R("home", P("bed", -1.6, -3.2), P("table", 1.4, -3.4, w=0.9, d=0.7), P("candle", 1.6, -3.4, y_offset=0.96), *p, bare=True, night=True, wall="#7a86a8", **k)
LITM = lambda *p: R("home", P("bed", 0, -2.6), *p, bare=True, night=True, wall="#7a86a8")
CADRE = [B(1.2, -3.2, 0.34, 0.4, 0.04, 0.98, "#7a4a2a"), B(1.2, -3.17, 0.28, 0.34, 0.02, 1.01, "#e8d8b0"), *[B(1.2 + dx, -3.15, 0.09, 0.12, 0.02, 1.05, CAST["moi"]["shirt"]) for dx in (-0.06, 0.06)], *[B(1.2 + dx, -3.15, 0.09, 0.09, 0.02, 1.18, CAST["moi"]["skin"]) for dx in (-0.06, 0.06)]]
def ph(*p, **k): return dict(type="snow", village=False, pieces=pframe() + list(p), **k)
CHATEAU = dict(type="castle", carpet_color="#7a5aa8")
shot(0, MARCHE, "DAY_SUN", [A("moi", [0, 0.2], do="shrug", face="shocked", events=[{"t": 1.6, "face": "worried"}])], C("medium", "moi", yaw=0, angle="straight", dist=1.35), [HOOK("TU PAIES EN ANNÉES", 100)], [N("sting", gain=0.6)])
shot("On paie avec", R("home", P("table", 0, -1.15, w=1.6, d=0.9), *SAB, bare=True, night=True, wall="#5a4a6a"), "INDOOR_WARM", [], X([0.4, 1.7, 1.2], [0, 1.35, -1.15], [0.25, 1.6, 0.6]), [F("sparkles")], [N("tick", "ses années")])
shot("Un croissant", prix("1 HEURE", *CRO), "INDOOR_WARM", [], PX, [], [N("ding", "une heure")])
shot("Un vélo", prix("1 SEMAINE", *VELO), "INDOOR_WARM", [], PX, [], [N("ding", "une semaine")])
shot("Tu signes et tu", MARCHE, "DAY_SUN", [A("vendeur", [0, -1.2], do="give", holds="letter", face="smug")], C("medium", "vendeur", yaw=0), [F("flash", "vieillis d'un coup", dur=0.25)], [N("thud", "vieillis d'un coup")])
shot("Le boulanger a acheté", R("bakery"), "MORNING", [A("jeune", [0, -1.7], do="cheer", face="happy")], C("medium", "jeune", yaw=0), [T("LUNDI, 8 H", "un lundi matin", size=110)], [N("chime", "un lundi matin")])
shot("À midi il avait", R("bakery"), "INDOOR_WARM", [A("boulanger", [0, -1.7], do="idle", face="shocked", events=[E("une moustache", face="confused", do="shrug")])], C("medium", "boulanger", yaw=0), [F("flash", dur=0.25), T("MIDI", "À midi", size=130)], [N("boing", "une moustache")])
shot("Et Mamie Rose a voulu", CHATEAU, "DAY_SUN", [A("mamie", [0, -2.2], do="hands_hips", face="proud")], X([1.6, 1.7, 4.4], [0, 2.6, -5.0], [1.1, 1.6, 3.4], fov=56), [], [N("magic", "un château")])
shot("Elle a signé", CHATEAU, "DAY_SUN", [A("mamie", [0, -1.0], do="hold", holds="letter", face="smile", events=[E("sans lire", face="surprised")])], C("medium", "mamie", yaw=0), [], [N("tick", "sans lire")])
shot("En vrai Mamie", CHATEAU, "DAY_SUN", [A("mamie12", [0, -1.0], do="hop", face="laugh")], C("full", "mamie12", yaw=0), [T("12 ANS", "douze ans", size=150)], [N("boing", "douze ans")])
shot("Moi je n'ai jamais", SAL, "INDOOR_WARM", [A("moi", [-0.5, -1.6], face_to="maman", face="bored"), A("maman", [0.55, -1.8], face_to="moi", do="headshake", face="determined")], C("medium", [0, -1.7], yaw=0, dist=1.4), [], [N("thud", "me l'interdit")])
shot("Mais hier au marché", MARCHE, "GOLDEN", [A("vendeur", [0.72, -0.9], face_to="moi", do="give", face="smile", events=[E("Et il a arrêté", face="shocked")]), A("moi", [-0.6, -0.6], yaw=40, do="give", face="surprised")], C("medium", [0, -0.7], yaw=0, dist=1.4), [], [N("heartbeat", "arrêté de sourire")])
shot("Toi quelqu'un a déjà", MARCHE, "SPOOKY", [A("vendeur", [0, -0.8], do="talk", face="worried", talk=True)], C("close", "vendeur", yaw=0), [T("DÉJÀ PAYÉ", "déjà payé", size=120)], [N("sting", "payé très cher")])
shot("Qui", MARCHE, "SPOOKY", [A("moi", [0, -0.4], face="shocked")], C("close", "moi", yaw=0, angle="straight"))
shot("J'ai fouillé", R("home", *BUR, P("candle", 0.7, -2.7, y_offset=0.96), bare=True, night=True), "NIGHT", [A("moi", [0, -3.4], do="hold", holds="lamp_hand", face="determined")], X([0.6, 1.9, 0.8], [0, 1.1, -2.9], [0.4, 1.75, 0.2]), [], [N("creak", "du tiroir")])
st, cm = letter(["60 ANS", "POUR SAUVER", "UN ENFANT", "MALADE"], color="#8a1a20", night=True)
shot("Soixante ans Pour", st, "INDOOR_COOL", [], cm, [], [N("sting", "Soixante ans")])
shot("L'hiver dernier j'ai", LITM(), "NIGHT", [A("moi", [0, -2.6], y=0.55, do="sleep", face="sad")], X([1.6, 2.2, 0.4], [0, 0.8, -2.8], [1.3, 2.0, -0.2]), [F("tint", color="rgba(80,120,255,0.18)")], [N("heartbeat", "très malade")])
shot("Et un matin", R("home", P("bed", 0, -3.4), bare=True), "MORNING", [A("moi", [0, -1.7], do="cheer", face="happy")], C("medium", "moi", yaw=0), [F("sparkles", on="moi")], [N("chime", "j'étais guéri")])
shot("Personne ne m'a", SAL, "INDOOR_COOL", [A("moi", [0, -1.6], do="think", face="confused")], C("close", "moi", yaw=0))
SIG = [B(0, -1.0, 1.25, 1.2, 0.03, 0.85, "#f4ecd8"), *[B(-0.1 * (i % 2), -0.97, 0.8, 0.03, 0.012, 1.9 - 0.14 * i, "#2a2a3a") for i in range(2)], B(0, -0.97, 0.95, 0.02, 0.012, 1.1, "#6a6a7a")]
MOI = [(-0.36, 1.2, 0.04, 0.26), (-0.28, 1.34, 0.04, 0.12), (-0.2, 1.2, 0.04, 0.26), (-0.05, 1.18, 0.16, 0.04), (-0.05, 1.32, 0.16, 0.04), (-0.12, 1.18, 0.04, 0.18), (0.02, 1.2, 0.04, 0.16), (0.16, 1.16, 0.04, 0.24), (0.16, 1.46, 0.05, 0.05), (0.3, 1.2, 0.2, 0.04), (0.36, 1.28, 0.16, 0.04)]
ME = [(-0.22, 1.2, 0.04, 0.26), (-0.14, 1.34, 0.04, 0.12), (-0.06, 1.2, 0.04, 0.26), (0.14, 1.18, 0.2, 0.04), (0.14, 1.27, 0.2, 0.04), (0.14, 1.36, 0.2, 0.04), (0.06, 1.18, 0.04, 0.22), (0.22, 1.27, 0.04, 0.13)]
for i, (dx, dy, w, h) in enumerate(ME if os.getcwd().endswith("-en") else MOI): SIG.append(B(dx, -0.96, w, h, 0.014, dy, "#2a5ad8"))
shot("En bas du papier", R("home", *SIG, bare=True, night=True), "INDOOR_COOL", [], X([0.15, 1.5, 1.7], [0, 1.4, -1.0], [0.05, 1.4, 1.0]), [], [N("tick", "Une écriture d'enfant")])
shot("Et là j'ai pensé", SALN, "NIGHT", [A("moi", [0, -1.6], face="worried", events=[E("Papi qui est arrivé", face="shocked")])], C("close", "moi", yaw=0), [], [N("heartbeat", "pensé à Papi")])
shot("Papi qui est arrivé", dict(type="snow", pieces=[]), "OVERCAST", [A("papi", [0, 0], do="wave", face="smile")], C("medium", "papi", yaw=0), [F("snow")], [N("tick", "l'hiver dernier")])
shot("Papi qui a peur", CH(), "DARK", [A("papi", [0, -1.7], do="hold", face="scared", holds="lamp_hand")], C("medium", "papi", yaw=0), [], [N("tick", "peur du noir")])
shot("Papi qui veut toujours", R("home", P("table", 0, -1.1, w=1.4, d=0.8), B(0, -1.0, 0.36, 0.3, 0.26, 0.96, "#d23c3c"), B(0.02, -1.0, 0.05, 0.34, 0.05, 1.14, "#ffd24a")), "INDOOR_WARM", [A("papi", [0.4, -1.95], do="reach", face="determined"), A("moi", [-0.5, -1.95], do="reach", face="angry")], X([0, 1.7, 1.6], [0, 1.4, -1.7], [0, 1.6, 1.1], fov=48), [], [N("boing", "la dernière frite")])
shot("J'ai poussé la porte", CH(*CADRE), "DARK", [A("moi", [0.4, -1.6], yaw=180, do="idle")], X([-0.5, 2.0, 1.3], [0.7, 1.0, -3.4], [-0.3, 1.9, 0.6]), [], [N("creak", "poussé la porte")])
shot("Sur sa table", CH(*CADRE), "NIGHT", [], X([0.9, 1.6, -1.3], [1.2, 1.12, -3.2], [1.05, 1.4, -2.2]), [], [N("ding", "une photo")])
DUO = [A("moi", [-0.25, -2.3], face="happy"), A("jumeau", [0.25, -2.3], face="happy")]
shot("Deux garçons Le même", ph(), "GOLDEN", DUO, PCAM, [F("tint", color="rgba(255,200,120,0.14)")], [N("sting", "Le même visage")])
st, cm = letter(["MOI", "ET MON FRÈRE", "JUMEAU"], color="#2a5ad8", paper="#e8d8b0", night=True)
shot("Et derrière la photo", st, "DARK", [], cm, [], [N("thud", "mon frère jumeau")])
shot("Dans le noir Papi", CH(), "DARK", [A("papi", [-0.9, -2.3], face="sad", do="idle", talk=True)], C("close", "papi", yaw=0), [], [N("heartbeat", "Tu ne devais")])
shot("Abonne-toi", CH(), "SPOOKY", [A("moi", [0, -1.7], do="scared", face="shocked")], C("close", "moi", yaw=0), [T("PARTIE 2 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, on paie avec ses années ⌛ (Partie 1)", ["années", "croissant", "vélo", "vieillis", "moustache", "château", "douze", "interdit", "payé", "Soixante", "malade", "signature", "Papi", "frite", "photo", "visage", "jumeau", "Abonne-toi"])
