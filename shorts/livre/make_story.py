import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
TQ = "#1f9aa0"
LIV = {"type": "book", "color": TQ}
def etag(x, z, w=2.2, h=3.4, seed=0): return P("shelf", x, z, w=w, h=2.4, seed=seed)
def rayon(x, z, n=3): # hautes étagères de bibliothèque : deux niveaux empilés
    return [P("shelf", x + i * 2.1, z, w=2.05, seed=i + 1) for i in range(n)] + [P("shelf", x + i * 2.1, z, w=2.05, seed=i + 11, y_offset=2.4) for i in range(n)]
def bib(*p, night=False, bare=False, **k): return R("shop", *([] if bare else rayon(-4.2, -4.2, 5)), *p, night=night, bare=True, wall="#8a6a4a", floor="#7a4a2e", h=5.4, window_x=30, **k)
BIB, BIBN = bib(), bib(night=True)
TB = [P("table", 0, -2.6, w=1.7, d=0.9, color="#6a4a2e")]
def gros(x, z, y, c, w=0.9, h=1.2): return [B(x, z, w, h, 0.18, y, c), B(x + 0.03, z, w - 0.03, h - 0.08, 0.13, y + 0.04, "#f4ecd8"), B(x, z + 0.1, w * 0.7, 0.06, 0.01, y + h * 0.72, "#e8c547"), B(x, z + 0.1, w * 0.7, 0.06, 0.01, y + h * 0.18, "#e8c547")]
def page(*l, c="#2a2a3a"): return letter(list(l), color=c, night=True)
shot(0, BIBN, "NIGHT", [A("moi", [0, -1.8], do="hold", holds=LIV, face="shocked", events=[{"t": 1.4, "face": "scared"}])], C("medium", "moi", dist=1.4, yaw=0, angle="straight"), [HOOK("NE LIS PAS LA FIN", 105)], [N("sting", gain=0.6)])
shot("Et tous les livres", BIB, "INDOOR_WARM", [], X([2.6, 1.6, 3.2], [0, 2.4, -4.2], [-0.6, 2.2, 2.0], fov=52), [F("dust")], [N("chime", "la bibliothèque")])
shot("Celui du boulanger", bib(*TB, *gros(0.55, -2.6, 0.96, "#c88a4a", 0.6, 0.8), P("bread", 0.0, -2.5, y_offset=1.05)), "INDOOR_WARM", [A("boulanger", [-0.2, -3.4], do="idle", face="love")], X([0.3, 1.9, 1.5], [0.1, 1.5, -3.0], [0.2, 1.8, 0.9]), [F("hearts", on="boulanger")], [N("ding", "pain chaud")])
PILE = [B(0.85 + 0.03 * (i % 3), -2.5, 0.62, 0.15, 0.46, 0.0 + i * 0.16, ["#7a4a9c", "#b8323f", "#e8c547", "#2f8f6f"][i % 4]) for i in range(12)]
shot("Celui de Mamie Rose", bib(*PILE), "INDOOR_WARM", [A("mamie", [-0.3, -2.5], do="hands_hips", face="proud")], C("full", [0.2, -2.5], yaw=0, dist=1.05), [T("12 TOMES", "douze tomes", size=130)], [N("pop", "douze tomes")])
shot("Et elle n'a pas", BIB, "INDOOR_WARM", [A("mamie", [0, -2.0], do="talk", holds={"type": "book", "color": "#7a4a9c"}, face="laugh", talk=True)], C("close", "mamie", yaw=0), [], [N("boing", "pas fini")])
shot("Et celui de Léa", BIB, "INDOOR_WARM", [A("lea", [0, -1.9], do="hold", holds={"type": "book", "color": "#e8508a"}, face="smug", events=[E("Elle en est très", do="hold_up", face="proud")])], C("medium", "lea", yaw=0), [F("sparkles", on="lea")], [N("pop", "bêtises")])
st, cm = page("", "FIN ?", "")
shot("Une seule règle", st, "INDOOR_COOL", [], cm, [T("JAMAIS", "jamais")], [N("thud", "la dernière page")])
shot("Moi je n'ai pas", BIB, "INDOOR_COOL", [A("moi", [0, -1.8], do="shrug", face="sad")], C("medium", "moi", yaw=0), [], [N("boing", "pas de livre")])
shot("Il s'est perdu", BIB, "INDOOR_COOL", [A("maire", [0, -1.8], do="talk", face="smile", talk=True, events=[E("Et il change", face="worried", look=0.9)])], C("medium", "maire", yaw=0), [], [N("tick", "de sujet")])
shot("Alors hier soir", bib(P("candle", 1.6, -2.4), P("crate", 1.6, -2.4), night=True), "NIGHT", [A("moi", [-1.6, -2.4], to=[1.0, -2.4], speed=1.0, face="determined", holds="lamp_hand")], C("full", [0, -2.4], yaw=0, dist=1.15))
FOND = [P("shelf", -1.3, -3.2, w=1.6, seed=3), P("shelf", 1.5, -3.2, w=1.6, seed=5)]
shot("Tout au fond", bib(*FOND, *gros(0.1, -4.2, 0.55, TQ, 0.5, 0.66), B(0.1, -4.3, 0.9, 0.5, 0.5, 0, "#5a3a22"), night=True, bare=True), "NIGHT", [], X([0.6, 1.9, 0.6], [0.1, 0.9, -4.2], [0.3, 1.6, -1.4]), [F("sparkles")], [N("creak", "la dernière étagère"), N("chime", "turquoise")])
GP = [*gros(0, -1.2, 0.95, TQ, 0.95, 1.25), TXT("MOI", 0, -1.07, 1.6, 0.6, 0.26, "#ffe9a0")]
shot("Avec mon nom dessus", R("shop", *GP, night=True, bare=True, wall="#5a4634"), "INDOOR_COOL", [], X([0.15, 1.65, 1.5], [0, 1.5, -1.2], [0.05, 1.6, 0.9]), [], [N("sting", "mon nom")])
shot("Je l'ai ouvert", BIBN, "NIGHT", [A("moi", [0, -1.8], do="hold", holds=LIV, face="confused")], C("close", "moi", yaw=0), [], [N("click", "ouvert")])
st, cm = page("IL OUVRE", "LE LIVRE.", "IL A PEUR.")
shot("Il ouvre le livre", st, "INDOOR_COOL", [], cm, [], [N("tick", "Il ouvre le livre"), N("heartbeat", "Il a peur")])
shot("C'était vrai", BIBN, "DARK", [A("moi", [0, -1.8], do="shiver", face="scared")], C("close", "moi", yaw=0), [], [N("thud", "C'était vrai")])
st, cm = page("IL ENTEND", "UN BRUIT", "DERRIÈRE LUI.", c="#8a1a20")
shot("Il entend un bruit", st, "DARK", [], cm, [F("shake", "Et j'ai entendu", dur=0.4, amount=0.04)], [N("creak", "Et j'ai entendu")])
shot("Je me suis retourné", BIBN, "SPOOKY", [A("moi", [0, -1.2], yaw=150, face="scared")], X([1.0, 1.9, 1.8], [0, 1.4, -3.6], [0.7, 1.8, 1.2], fov=48), [], [N("heartbeat", "Personne")])
ENCRE = [B(dx, -0.955, w, h, 0.012, 0.92 + dy, "#15152a") for dx, dy, w, h in ((-0.2, 0.2, 0.2, 0.16), (-0.12, 0.08, 0.06, 0.14), (0.15, 0.3, 0.12, 0.1), (0.05, 0.12, 0.05, 0.05))]
st, cm = page("IL TOUCHE", "LA PAGE.", "", "")
shot("Alors j'ai touché", dict(st, pieces=st["pieces"] + ENCRE), "INDOOR_COOL", [], cm, [], [N("sting", "encore mouillée")])
MB = [B(0.0, -1.28, 0.26, 0.26, 0.24, 1.1, CAST["moi"]["skin"]), *[B(dx, -1.17, 0.05, 0.15, 0.06, 1.33, "#15152a") for dx in (-0.08, 0, 0.08)]]
shot("Tous les livres s'écrivent", BIB, "INDOOR_WARM", [], X([-1.0, 2.2, 0.6], [0.6, 2.2, -4.2], [0.8, 2.0, -0.6]), [F("sparkles")], [N("magic", "tout seuls")])
PLUME = [B(0, -1.0, 1.25, 1.1, 0.03, 0.9, "#f4ecd8"), *[B(-0.05 - 0.03 * i, -0.95, 0.9 - 0.2 * (i % 2), 0.035, 0.012, 1.75 - 0.16 * i, "#2a2a3a") for i in range(4)], *[B(0.42 + 0.05 * i, -0.86, 0.09, 0.14, 0.05, 1.16 + 0.12 * i, "#ffffff" if i else "#e8c547") for i in range(5)]]
shot("Pas le mien", R("shop", *PLUME, night=True, bare=True, wall="#5a4634"), "DARK", [], X([0.3, 1.6, 1.4], [0, 1.45, -1.0], [0.15, 1.55, 0.7]), [], [N("sting", "à la main")])
TACHES = [B(-0.7 + 0.45 * (i % 2) + 0.12 * i, 0.6 - 0.75 * i, 0.26 - 0.02 * (i % 3), 0.012, 0.22, 0.005, "#15152a") for i in range(7)]
shot("Par terre il y avait", bib(*TACHES, night=True), "NIGHT", [A("moi", [0.6, 0.0], yaw=180, face="worried")], X([0.4, 2.9, 2.8], [0, 0.4, -2.0], [0.2, 2.6, 2.0], fov=48), [], [N("tick", "taches d'encre")])
PT = lambda *p: bib(door(0, z=-4.2, w=1.0, h=1.9, color="#6a3a2a"), B(0, -4.0, 1.0, 0.03, 0.4, 0.0, "#ffd24a", glow=0.8), *[P("shelf", x, -4.2, w=2.0, seed=int(x + 5)) for x in (-2.3, 2.3)], *p, night=True, bare=True)
shot("Jusqu'à une petite porte", PT(*TACHES[4:]), "DARK", [], X([0.8, 1.6, 1.2], [0, 0.9, -4.2], [0.4, 1.3, -0.6]), [], [N("creak", "une petite porte"), N("chime", "de la lumière")])
shot("J'ai baissé les yeux", PT(), "DARK", [A("moi", [0, -2.4], do="hold", holds=LIV, face="shocked")], C("medium", "moi", yaw=0), [], [N("heartbeat", "Une nouvelle phrase")])
st, cm = page("IL OUVRE LA PORTE,", "ET IL RENCONTRE", "CELUI QUI", "L'A INVENTÉ.", c="#8a1a20")
shot("Il ouvre la porte", st, "DARK", [], cm, [], [N("sting", "l'a inventé")])
shot("Ma main était déjà", PT(), "DARK", [A("moi", [0.5, -3.3], face_to=[0, -4.2], do="reach", face="shocked")], X([-1.3, 1.6, -1.2], [0.1, 1.0, -4.0], [-0.9, 1.5, -1.9]), [], [N("click", "la poignée")])
shot("Abonne-toi", PT(), "DARK", [A("moi", [0, -2.4], do="scared", face="scared")], C("close", "moi", yaw=0), [T("PARTIE 2 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, un livre écrit ta vie tout seul 📖 (Partie 1)", ["livre", "livres", "vie", "jamais", "page", "nom", "turquoise", "peur", "vrai", "bruit", "encre", "L'encre", "main", "porte", "inventé", "Abonne-toi"])
