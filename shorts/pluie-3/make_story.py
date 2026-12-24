import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
import random
CAST["gris"] = {"skin": "#d8b898", "shirt": "#6a6a72", "shirt_detail": "buttons", "shirt2": "#4a4a52", "pants": "#3a3a42", "hair": {"style": "short", "color": "#5a3820"}, "hat": {"type": "tophat", "color": "#4a4a52"}}
CAST["papa"] = {k: v for k, v in CAST["gris"].items() if k != "hat"}
CAST["papa_bleu"] = dict(CAST["papa"], shirt="#6a6a72")
RAIN = F("rain")
BL = "#2a6aff"
def jar(x, z, y, full=True): return [B(x, z, 0.3, 0.4, 0.3, y, BL if full else "#c8d8e0", **({"glow": 0.7} if full else {})), B(x, z, 0.24, 0.07, 0.24, y + 0.4, "#8a6a4a")]
random.seed(7)
def etag(x, tilt=False):
    p = []
    for y in (0.5, 1.3, 2.1, 2.9):
        p.append(B(x, -4.1, 2.2, 0.08, 0.6, y, "#5a3a22"))
        for j in range(5):
            if random.random() < 0.85: p.append(B(round(x - 0.85 + j * 0.42, 2), -4.05, 0.24, 0.32, 0.24, y + 0.08, BL, glow=0.7))
    return p
CAVE = R("hall", *[q for x in (-3.6, -1.2, 1.2, 3.6) for q in etag(x)], night=True)
VIDE = R("hall", *jar(0, -1.2, 1.0, False), B(0, -1.03, 0.0 + 0.28, 0.13, 0.01, 1.12, "#f2ead0"), TXT("MOI", 0, -1.02, 1.185, 0.24, 0.09, "#2a2a3a", stroke="#f2ead0"), night=True)
def tombees(n): # étagères renversées : planches au sol, éclats bleus
    p = []
    for i in range(n):
        x = -2.8 + i * 1.8
        p += [B(x, -2.6 + 0.25 * (i % 2), 1.6, 0.1, 2.6, 0.12 + 0.14 * (i % 2), "#5a3a22"), B(x - 0.75, -2.6 + 0.25 * (i % 2), 0.1, 0.45, 2.6, 0.0, "#4a2e1a"), B(x + 0.75, -2.6 + 0.25 * (i % 2), 0.1, 0.45, 2.6, 0.0, "#4a2e1a")]
        p += [B(x - 0.5 + 0.33 * j, -1.2 + 0.18 * (j % 2), 0.16, 0.12, 0.16, 0.0, "#c8d8e0") for j in range(4)]
    return p
def lum(n, x0, x1, y0, y1, z0, z1, seed=3):
    r = random.Random(seed); return [B(round(r.uniform(x0, x1), 2), round(r.uniform(z0, z1), 2), s, s, s, round(r.uniform(y0, y1), 2), "#4a9aff", glow=0.7) for s in [r.choice((0.07, 0.1, 0.13)) for _ in range(n)]]
MONTE = lambda s: R("hall", *tombees(4), *lum(46, -3.4, 3.4, 0.5, 4.2, -4.0, -0.6, s), night=True)
VILLE = SET("street", *lum(50, -5, 5, 0.8, 6.5, -8, 0.5, 5))
shot(0, CAVE, "SPOOKY", [A("moi", [0, -1.4], face="shocked"), A("gris", [0.2, -2.3], do="idle", face="neutral")], X([0, 1.6, 1.3], [0.05, 1.45, -2.0], [0, 1.55, 0.7]), [HOOK("ILS M'EFFACENT", 120)], [N("sting", gain=0.6)])
shot("Et ce soir Maman", R("home", night=True), "INDOOR_COOL", [A("maman", [0, -1.9], do="shrug", face="confused")], C("medium", "maman", yaw=0), [], [N("heartbeat", "m'a oublié")])
shot("L'homme gris a posé", SET("street"), "NIGHT", [A("moi", [-0.2, 0.2], face="determined"), A("gris", [0.35, -0.5], yaw=-10, do="reach", face="neutral")], C("medium", [0, -0.1], yaw=0, dist=1.3), [RAIN], [N("thud", "sur mon épaule")])
shot("Je voulais qu'il", SET("street"), "NIGHT", [A("moi", [0, 0], face="smug")], C("close", "moi", yaw=0), [RAIN], [N("ding", "à la cave")])
shot("En bas le maire", CAVE, "INDOOR_COOL", [A("maire", [0, -2.2], do="hold", holds={"type": "box", "w": 0.26, "h": 0.36, "d": 0.26, "color": "#c8d8e0"}, face="evil")], C("full", "maire", yaw=0), [], [N("creak", "En bas")])
shot("Il y avait mon nom", VIDE, "INDOOR_COOL", [], X([0.15, 1.5, 0.2], [0, 1.2, -1.2], [0.05, 1.4, -0.3]), [], [N("sting", "mon nom")])
shot("C'est dangereux", CAVE, "SPOOKY", [A("maire", [0, -2.0], do="talk", face="evil", talk=True)], C("close", "maire", yaw=0, angle="low"))
shot("Alors j'ai crié", CAVE, "INDOOR_COOL", [A("moi", [0, -1.8], do="point_up", face="determined", talk=True)], C("medium", "moi", yaw=0), [], [N("ding", "Maintenant Léa")])
shot("Léa était cachée", CAVE, "INDOOR_COOL", [A("lea", [0, -2.8], do="reach", face="determined")], C("full", "lea", yaw=0), [], [N("pop", "Léa était cachée")])
shot("Une étagère est tombée", R("hall", *tombees(1), *lum(10, -3.4, -1.8, 0.4, 2.2, -3.4, -1.2), *[q for x in (1.2, 3.6) for q in etag(x)], night=True), "INDOOR_COOL", [], X([0.8, 2.4, 2.4], [-1.7, 0.7, -2.6], [0.5, 2.2, 1.8], fov=52), [F("shake", dur=0.4, amount=0.06), F("dust")], [N("thud", "est tombée")])
shot("Puis deux", R("hall", *tombees(2), *lum(20, -3.4, 0, 0.4, 3.0, -3.4, -1.2), *etag(3.6), night=True), "INDOOR_COOL", [], X([1.8, 2.3, 2.2], [-0.4, 1.0, -2.8], [1.5, 2.2, 1.8], fov=50), [F("shake", dur=0.4, amount=0.07), F("dust")], [N("thud", "Puis deux")])
shot("Puis toutes", MONTE(3), "INDOOR_COOL", [A("maire", [0.9, -3.6], do="scared", face="shocked")], X([0.4, 2.4, 3.0], [0, 1.4, -2.8], [0.2, 2.3, 2.4], fov=50), [F("shake", dur=0.6, amount=0.08), F("dust")], [N("thud", "Puis toutes"), N("sting", W("Puis toutes") + 1, gain=0.7)])
shot("Et des milliers", VILLE, "NIGHT", [], C("establishing", [0, -5], move="crane_up"), [RAIN, F("sparkles")], [N("magic", "petites lumières bleues")])
shot("Mamie Rose a crié", SET("street", *lum(12, -1.6, 1.6, 1.2, 3.0, -1.5, 0.2, 8)), "NIGHT", [A("mamie", [0, 0], do="cheer", face="happy", talk=True)], C("medium", "mamie", yaw=0), [RAIN], [N("chime", "son chat")])
shot("Le boulanger a pleuré", R("bakery", *lum(10, -1.6, 1.6, 1.4, 3.0, -3.4, -1.2, 9)), "INDOOR_WARM", [A("boulanger", [0, -1.6], do="hold", holds="bread", face="cry")], C("medium", "boulanger", yaw=0), [], [N("ding", "son pain")])
shot("Et tout le monde", SET("square", fountain=False), "NIGHT", [A("maire", [0, -0.4], do="scared", face="embarrassed")], C("wide", [0, -0.9], yaw=0, dist=0.8), [F("shake", "personne n'avait", dur=0.3, amount=0.03)], [N("sting", "choisi ce maire")], crowd=CROWD(12, (0, -2.2), 6, 2.0, ("point", "cross_arms"), ("angry", "smug"), face_to="maire"))
G1 = [B(0.42, -1.35, 0.13, 0.13, 0.13, 2.45, "#4a9aff", glow=0.9)]
shot("Mais une petite lumière", R("hall", *G1, night=True), "DARK", [A("gris", [0, -1.9], do="idle", face="confused", look=0.6)], C("medium", "gris", yaw=0, dist=1.15), [F("sparkles", on="gris")], [N("chime", "autour de l'homme")])
shot("Il a enlevé", R("hall", B(0, -1.35, 0.11, 0.11, 0.11, 1.85, "#4a9aff", glow=0.9), night=True), "DARK", [A("papa", [0, -1.9], do="idle", face="surprised")], C("close", "papa", yaw=0), [F("flash", "Et elle est entrée", dur=0.3)], [N("magic", "dans ses yeux")])
shot("Il m'a regardé", R("hall", night=True), "GOLDEN", [A("papa", [0, -1.9], face="cry", events=[E("Comme tu as", face="love", talk=True)])], C("close", "papa", yaw=0), [], [N("heartbeat", "Comme tu as grandi")])
shot("Papa a disparu", SET("street"), "OVERCAST", [A("papa", [0, 0.4], to=[0, -5.0], speed=0.9, do="walk")], C("full", [0, -1.4], yaw=0, dist=1.2), [RAIN, F("tint", color="rgba(120,150,190,0.25)")], [N("heartbeat", "un jour de pluie")])
shot("Tout le monde l'avait", R("hall", night=True), "GOLDEN", [A("moi", [-0.5, -1.9], yaw=30, face="cry"), A("papa", [0.5, -2.0], yaw=-30, face="smile", do="reach")], C("medium", [0, -1.95], yaw=0, dist=1.35), [F("sparkles")], [N("ding", "Sauf moi")])
shot("On est rentrés", SET("street"), "NIGHT", [A("moi", [-2.8, 0.6], to=[1.5, 0.6], speed=3.6, do="run", face="happy"), A("papa", [-3.7, 0.1], to=[0.6, 0.1], speed=3.6, do="run", face="happy")], C("wide", [-0.3, 0.3], yaw=0, move="pan_right", dist=0.8), [RAIN])
shot("Maman était devant", SET("street"), "NIGHT", [A("maman", [0, -0.4], do="idle", face="cry")], C("full", "maman", yaw=0), [RAIN], [N("tick", "Sans parapluie")])
shot("Elle a ouvert", SET("street"), "GOLDEN", [A("maman", [0.0, -0.5], do="cheer", face="love"), A("moi", [-0.55, 0.0], yaw=15, face="happy"), A("papa", [0.75, -0.3], yaw=-15, face="happy")], C("medium", [0.05, -0.3], yaw=0, dist=1.5), [RAIN, F("hearts")], [N("chime", "les bras")])
shot("Depuis quand il", SET("street"), "DAY_SUN", [A("mamie", [-0.8, 0], do="dance", face="happy"), A("boulanger", [0.7, -0.2], do="dance", face="laugh")], C("full", [0, -0.1], yaw=0, dist=1.2), [RAIN], [N("ding", "se cache")])
shot("On sort et on danse", SET("street"), "DREAM", [A("moi", [0, 0.6], do="dance", face="laugh"), A("lea", [-1.1, 0.3], do="dance", face="laugh"), A("maman", [1.1, 0.1], do="dance", face="happy"), A("papa", [0.1, -0.7], do="dance", face="happy")], C("wide", [0, 0], yaw=0, dist=0.8), [RAIN, F("confetti")], [N("magic", "on danse")], crowd=CROWD(8, (0, -2.6), 6, 1.4, ("dance", "cheer"), ("happy", "laugh")))
shot("Abonne-toi", SET("street"), "GOLDEN", [A("moi", [-0.45, 0], do="wave", face="happy"), A("lea", [0.45, 0], do="wave", face="happy")], C("medium", [0, 0], yaw=0, dist=1.2), [T("FIN", "Abonne-toi", size=150)], [N("pop", "Abonne-toi")])
end("Ici, quand il pleut, tout le monde oublie ☔ (Partie 3)", ["pleut", "oublie", "oublié", "maire", "cave", "Léa", "lumières", "lumière", "bleues", "souvenu", "Papa", "grandi", "danse", "Abonne-toi"])
