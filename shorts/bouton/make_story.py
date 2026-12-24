import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["voisin"] = {"skin": "#c68a5a", "shirt": "#5a8ab0", "shirt_detail": "collar", "pants": "#4a4a3a", "hair": {"style": "curly", "color": "#3a2a1a"}, "mustache": True}
RG = "#d81a20"
def btn(x, z, y=1.0, s=1.0, dust=False):
    p = [B(x, z, 0.62 * s, 0.62 * s, 0.1, y, "#d8d4c8"), B(x, z + 0.06, 0.44 * s, 0.44 * s, 0.06, y + 0.09 * s, "#3a3a42"), B(x, z + 0.14, 0.34 * s, 0.34 * s, 0.14, y + 0.14 * s, "#8a4a48" if dust else RG, **({} if dust else {"glow": 0.35}))]
    if dust: p += [B(x + dx * s, z + 0.215, 0.09 * s, 0.05 * s, 0.01, y + dy * s, "#b8b0a0") for dx, dy in ((-0.1, 0.2), (0.05, 0.3), (0.1, 0.18), (-0.04, 0.38))]
    return p
FAR = lambda x, z, y, s=1.0: [B(x, z + 0.215, 0.24 * s, 0.24 * s, 0.01, y + 0.19 * s, "#f4f0e6")]
LIT = [P("bed", 1.1, -3.1), P("shelf", -3.2, -4.2), P("rug", 0, -0.6), P("clocktower", 40, 40)][:3]
def ch(*p, night=False, **k): return R("home", *LIT, *btn(-0.35, -4.42, 1.05), *p, night=night, bare=True, wall="#b8c8d8", window_x=3.6, **k)
CH, CHN = ch(), ch(night=True)
CARNET = B(0, -1.0, 1.0, 1.35, 0.05, 0.85, "#f4ecd8")
def page(lines, c="#2a2a3a"): return letter(lines, color=c, night=True)
def horloge(h, m): return R("home", dict(type="clocktower", at=[0, -60]), night=True)
def clock(txt): return [B(0, -4.4, 1.9, 0.95, 0.12, 1.75, "#2a2a32"), B(0, -4.33, 1.7, 0.75, 0.04, 1.85, "#101014"), TXT(txt, 0, -4.29, 2.22, 1.4, 0.5, "#ff5a4a")]
shot(0, CHN, "NIGHT", [A("moi", [-0.35, -2.9], do="scared", face="shocked")], X([-0.35, 1.45, 0.0], [-0.35, 1.25, -3.0], [-0.35, 1.45, -0.6], fov=46), [HOOK("N'APPUIE PAS", 130)], [N("sting", gain=0.6)])
shot("Et personne n'a", R("home", *btn(0, -4.42, 1.2, 1.7), bare=True), "INDOOR_WARM", [], X([0.5, 1.9, -1.4], [0, 1.72, -4.3], [0.2, 1.8, -2.3]), [T("INTERDIT", "le droit", size=130)], [N("thud", "d'appuyer dessus")])
shot("Le boulanger a caché", R("bakery", *btn(0.9, -4.42, 1.3)), "INDOOR_WARM", [A("boulanger", [0.1, -3.2], face_to=[0.9, -4.3], do="hold", holds="bread", face="embarrassed", events=[E("derrière les croissants", face_to="camera")])], X([1.5, 2.0, 0.8], [0.4, 1.5, -3.8], [1.2, 1.9, 0.0]), [], [N("pop", "croissants")])
shot("Mamie Rose a posé", R("home", P("counter", 0.6, -3.7, w=1.6), *[dict(q, at=[0.6, q["at"][1] + 0.72]) for q in btn(0.6, -4.42, 0.45)][:0], B(0.6, -3.7, 0.4, 0.12, 0.4, 1.1, RG, glow=0.35), B(0.6, -3.7, 0.46, 0.32, 0.46, 1.23, "#c8703a"), P("bush", 0.6, -3.7, size=0.5, y_offset=1.5, flowers="#f06aa0"), wall="#d8c0e0"), "INDOOR_WARM", [A("mamie", [-0.5, -3.0], face_to=[0.6, -3.4], do="hands_hips", face="smug")], C("full", [0.05, -3.2], yaw=0), [], [N("boing", "une plante")])
shot("Et Léa a collé", R("home", *btn(0.5, -4.42, 0.8), B(0.5, -4.15, 0.95, 0.6, 0.02, 1.45, "#fff4a0"), TXT("NON.", 0.5, -4.13, 1.88, 0.8, 0.24, "#c8232c"), TXT("MÊME PAS UN PEU.", 0.5, -4.13, 1.62, 0.85, 0.12, "#2a2a3a"), bare=True, wall="#e8b8c8"), "INDOOR_WARM", [A("lea", [-0.55, -3.4], do="cross_arms", face="smug")], X([0.2, 1.6, 0.0], [0.05, 1.3, -4.0], [0.15, 1.55, -0.6]), [], [N("click", "un papier"), N("thud", "Non")])
shot("Une seule personne", R("home", *btn(0.5, -4.42, 1.2), night=True, bare=True, wall="#7a8a6a"), "NIGHT", [A("voisin", [-0.2, -3.6], face_to=[0.5, -4.3], do="reach", face="smug")], X([1.7, 1.9, -0.8], [0.1, 1.45, -3.9], [1.4, 1.85, -1.4]), [], [N("click", "a déjà appuyé")])
CHAUSS = [B(x, -1.4, 0.2, 0.16, 0.42, 0, "#4a3020") for x in (-0.16, 0.16)]
shot("Notre voisin", R("home", *btn(0.5, -4.42, 1.2), bare=True, wall="#7a8a6a"), "OVERCAST", [], C("wide", [0, -3.0], yaw=0), [], [N("heartbeat", "sa maison était là")])
shot("Ses chaussures aussi", R("home", *CHAUSS, bare=True, wall="#7a8a6a"), "INDOOR_COOL", [], X([0.5, 1.0, 1.0], [0, 0.2, -1.4], [0.3, 0.8, 0.3]), [], [N("sting", "Mais pas lui")])
shot("Chez nous le bouton", CH, "MORNING", [A("moi", [0.3, -2.2], yaw=-160, face="worried")], X([0.9, 2.1, 1.3], [0.2, 1.1, -3.7], [0.6, 2.0, 0.5], fov=48), [], [N("ding", "juste à côté")])
shot("Et hier j'ai remarqué", CH, "INDOOR_COOL", [A("moi", [0, -2.2], do="think", face="confused")], C("close", "moi", yaw=0))
shot("Tous les boutons", R("home", *btn(-0.45, -4.42, 1.3, dust=True), *btn(0.45, -4.42, 1.3, dust=True), *btn(-0.45, -4.42, 0.5, dust=True), *btn(0.45, -4.42, 0.5, dust=True), bare=True), "OVERCAST", [], X([0, 1.45, -1.2], [0, 1.2, -4.4], [0, 1.4, -1.8]), [F("dust")], [N("tick", "poussière")])
shot("Le mien est propre", CH, "INDOOR_COOL", [], X([-0.2, 1.5, -2.4], [-0.35, 1.3, -4.4], [-0.3, 1.4, -3.1]), [F("sparkles")], [N("sting", "propre")])
shot("Quelqu'un appuie", CHN, "DARK", [A("moi", [0, -2.0], face="scared", do="look_around")], C("close", "moi", yaw=0), [], [N("heartbeat", "Souvent")])
shot("Alors j'ai mis", CHN, "NIGHT", [A("moi", [0.45, -3.4], face_to=[-0.35, -4.3], do="reach", face="determined")], X([-1.6, 1.8, -1.4], [0.0, 1.2, -4.0], [-1.3, 1.7, -1.9]), [F("dust")], [N("pop", "de la farine")])
shot("Et j'ai dormi", CHN, "NIGHT", [A("moi", [1.1, -3.1], y=0.6, do="sleep", face="sleepy")], X([-0.6, 2.4, -0.2], [0.8, 0.8, -3.3], [-0.4, 2.2, -0.7]))
shot("Ce matin il y avait", ch(*FAR(-0.35, -4.42, 1.05), B(-0.35, -4.2, 0.07, 0.1, 0.012, 1.31, "#5a1a1c")), "MORNING", [], X([-0.1, 1.45, -2.6], [-0.35, 1.32, -4.4], [-0.3, 1.38, -3.4]), [], [N("sting", "trace de doigt")])
shot("J'ai regardé les mains", R("home"), "INDOOR_COOL", [A("maman", [0, -1.9], do="hold_up", face="confused")], C("medium", "maman", yaw=0), [], [N("click", "Maman Rien")])
shot("Les mains de Papi", R("home"), "INDOOR_COOL", [A("papi", [0, -1.9], do="hold_up", face="confused")], C("medium", "papi", yaw=0), [], [N("click", "Papi Rien")])
CAST["moi_blanc"] = dict(CAST["moi"])
MB = [B(sx * 0.24, -1.28, 0.24, 0.24, 0.24, 0.98, "#ffffff") for sx in (-1, 1)]
shot("Puis j'ai regardé", R("home", *MB, *[B(sx * 0.24 + dx, -1.17, 0.05, 0.12, 0.05, 1.2, "#ffffff") for sx in (-1, 1) for dx in (-0.08, 0, 0.08)]), "INDOOR_COOL", [A("moi", [0, -1.9], do="idle", face="shocked")], X([0, 1.7, 0.9], [0, 1.2, -1.7], [0, 1.6, 0.4]), [F("dust")], [N("sting", "Elles étaient blanches")])
shot("C'est moi Chaque nuit", CHN, "DARK", [A("moi", [0.2, -3.6], face_to=[-0.35, -4.3], do="reach", face="sleepy")], X([-1.7, 1.7, -1.6], [0.0, 1.2, -4.0], [-1.4, 1.6, -2.0]), [F("tint", color="rgba(80,120,255,0.18)"), T("CHAQUE NUIT", "Chaque nuit", size=110)], [N("click", "j'appuie")])
shot("Sous mon lit", CH, "INDOOR_COOL", [A("moi", [0, -1.8], do="hold", holds={"type": "book", "color": "#2a2a3a"}, face="shocked")], C("medium", "moi", yaw=0), [], [N("creak", "un carnet")])
st, cm = page(["N'OUBLIE PAS", "N'OUBLIE PAS", "N'OUBLIE PAS", "N'OUBLIE PAS"])
shot("Mon écriture", st, "INDOOR_COOL", [], cm, [], [N("tick", "la même phrase")])
st, cm = page(["APPUIE", "AVANT MINUIT.", "SINON,", "ILS DISPARAISSENT."], "#c8232c")
shot("N'oublie pas d'appuyer", st, "DARK", [], cm, [], [N("heartbeat", "avant minuit"), N("sting", "ils disparaissent")])
shot("J'ai lu toutes les pages", CHN, "NIGHT", [A("moi", [0, -1.9], do="hold", holds={"type": "book", "color": "#2a2a3a"}, face="scared")], C("close", "moi", yaw=0))
shot("Et quand j'ai levé", R("home", *clock("00:07"), night=True, bare=True), "DARK", [A("moi", [0, -2.4], yaw=180)], X([0.5, 1.9, 1.4], [0, 1.9, -4.3], [0.3, 1.9, 0.4]), [], [N("bell", "minuit passé")])
shot("J'ai appelé Maman", R("home", night=True), "DARK", [A("moi", [0, -1.7], do="talk", face="scared", talk=True)], C("medium", "moi", yaw=0))
shot("Dans la maison", R("home", *[B(x, -2.6, 0.2, 0.16, 0.42, 0, c) for x, c in ((-0.95, "#8a3a2a"), (-0.65, "#8a3a2a"), (0.65, "#3a2a1a"), (0.95, "#3a2a1a"))], night=True), "DARK", [A("moi", [0, -1.0], yaw=180)], X([0.6, 2.3, 2.6], [0, 0.6, -2.6], [0.3, 1.9, 1.6]), [], [N("heartbeat", "un seul bruit")])
shot("Abonne-toi", R("home", night=True), "DARK", [A("moi", [0, -1.7], do="scared", face="shocked")], C("close", "moi", yaw=0), [T("PARTIE 2 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, chaque maison a un bouton rouge 🔴 (Partie 1)", ["bouton", "rouge", "boutons", "voisin", "propre", "farine", "doigt", "miennes", "blanches", "carnet", "minuit", "disparaissent", "appuyer", "Abonne-toi"])
