import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
import random
PK, GR = ["#f6a8c8", "#f8c0d8", "#ee8ab4"], ["#5aa040", "#4a9036", "#6ab04e"]
def arbre(x, z, h=1.7, s=1.0, cols=PK, seed=1, tronc="#7a5230", nu=False, feuilles=16):
    r = random.Random(seed); w = 0.34 * s
    p = [B(x, z, w, h, w, 0, tronc, texture="planks"), B(x - 0.3 * s, z, 0.5 * s, 0.13 * s, 0.13 * s, h * 0.72, tronc), B(x + 0.3 * s, z, 0.5 * s, 0.13 * s, 0.13 * s, h * 0.85, tronc), B(x - 0.5 * s, z, 0.13 * s, 0.4 * s, 0.13 * s, h * 0.72, tronc), B(x + 0.5 * s, z, 0.13 * s, 0.45 * s, 0.13 * s, h * 0.85, tronc)]
    if nu: return p
    for i in range(feuilles):
        k = r.uniform(0.38, 0.62) * s; p.append(B(round(x + r.uniform(-0.75, 0.75) * s, 2), round(z + r.uniform(-0.5, 0.5) * s, 2), k, k, k, round(h * 0.85 + r.uniform(0, 1.05) * s, 2), r.choice(cols)))
    return p
def sol(x, z, n, cols, seed=2):
    r = random.Random(seed); return [B(round(x + r.uniform(-1.3, 1.3), 2), round(z + r.uniform(-0.8, 1.0), 2), 0.14, 0.03, 0.14, 0.01, r.choice(cols)) for _ in range(n)]
def jard(*p, **k): return dict(type="field", pieces=list(p), **k)
MIEN = arbre(0.6, -1.9, 1.35, 0.85, seed=4)
JM = jard(*MIEN)
NOIR = "#5c5068"
def geant(chaines=True, nom=1.75):
    p = [B(0, -5.2, 2.2, 6.2, 1.8, 0, NOIR, texture="planks"), B(-1.7, -5.2, 2.4, 0.5, 0.5, 3.6, NOIR), B(1.8, -5.2, 2.6, 0.55, 0.5, 4.3, NOIR), B(-2.8, -5.2, 0.45, 1.9, 0.45, 3.6, NOIR), B(3.0, -5.2, 0.45, 1.8, 0.45, 4.3, NOIR), B(-3.4, -5.2, 1.2, 0.3, 0.3, 5.0, NOIR), B(3.5, -5.2, 1.2, 0.3, 0.3, 5.5, NOIR), B(0.6, -5.2, 0.5, 2.0, 0.5, 6.0, NOIR)]
    p += [B(sx * 1.35, -4.4 + 0.3 * i, 1.1, 0.3, 0.4, 0, NOIR) for sx in (-1, 1) for i in range(2)] + [B(sx * 0.6, -3.9, 0.36, 0.22, 1.2, 0, NOIR) for sx in (-1, 1)]
    if chaines:
        for k, y in enumerate((0.75, 2.55)):
            p += [B(-1.08 + 0.24 * i, -4.24, 0.2, 0.14 if i % 2 else 0.2, 0.1 if i % 2 else 0.06, y + (0.03 if i % 2 else 0) + 0.02 * i, "#9aa0ac") for i in range(10)]
        p += [B(0, -4.2, 0.4, 0.42, 0.14, 0.62, "#c8a83a"), B(0, -4.12, 0.1, 0.16, 0.02, 0.76, "#1a1a1a")]
    for i in range(9): p.append(B(-1.0 + 0.25 * i, -4.32, 0.07 + 0.03 * (i % 3), [1.3, 2.2, 0.9, 1.0, 0.55, 1.0, 1.7, 0.8, 1.9][i], 0.12, [0.2, 0.1, 2.3, 0.15, 2.6, 2.4, 0.1, 0.3, 0.2][i], "#1c1822"))  # stries d'écorce
    return p + [TXT("MOI", 0, -4.27, nom, 1.3, 0.6, "#e8dcc0")]
def bois(*p): return dict(type="forest", pine=True, grass="#3f5a3a", night=True, pieces=list(p))
FG, FG0 = bois(*geant()), bois(*geant(False))
shot(0, bois(*geant(nom=2.16)), "SPOOKY", [A("moi", [0, -1.9], do="idle", face="shocked", events=[{"t": 1.3, "do": "scared"}])], X([0, 1.7, 1.2], [0, 1.75, -3.0], [0, 1.65, 0.6], fov=48), [HOOK("C'EST LE MIEN", 120, 0.09)], [N("sting", gain=0.6)])
shot("Quand tu es heureux", jard(*arbre(0.75, -1.0, 1.4, 0.9, seed=6)), "DAY_SUN", [A("lea", [-0.6, -0.5], do="cheer", face="happy")], C("full", [0.05, -0.7], yaw=0, dist=1.25), [F("confetti")], [N("chime", "il fleurit")])
shot("Quand tu es triste", jard(*arbre(0.75, -1.0, 1.4, 0.9, seed=6, feuilles=3), *sol(0.75, -0.6, 22, PK)), "OVERCAST", [A("lea", [-0.6, -0.5], do="sad", face="sad")], C("full", [0.05, -0.7], yaw=0, dist=1.25), [F("leaves")], [N("thud", "il perd")])
shot("L'arbre du boulanger", jard(*arbre(0.8, -1.2, 1.5, 0.9, ["#d89a4a", "#e8b46a", "#c8843a"], seed=7)), "GOLDEN", [A("boulanger", [-0.5, -0.6], yaw=30, do="idle", face="love")], C("full", [0.1, -0.8], yaw=0, dist=1.25), [F("hearts", on="boulanger")], [N("ding", "la brioche")])
shot("Celui de Mamie Rose", dict(type="square", fountain=False, pieces=arbre(0, -4.0, 4.6, 2.6, GR, seed=8, feuilles=26)), "DAY_SUN", [A("mamie", [0, 0.4], do="hands_hips", face="proud")], X([0.8, 1.2, 5.2], [0, 2.9, -3.0], [0.4, 1.3, 4.4], fov=52), [], [N("pop", "le plus grand")])
shot("Elle dit que c'est", SET("square", fountain=False), "DAY_SUN", [A("mamie", [0, 0], do="talk", face="laugh", talk=True)], C("close", "mamie", yaw=0), [], [N("boing", "potins")])
shot("Et celui de Léa", jard(*arbre(0.75, -1.0, 1.4, 0.9, ["#e8a03a", "#d8782a"], seed=9, feuilles=5), *sol(0.75, -0.6, 26, ["#e8a03a", "#d8782a"])), "OVERCAST", [A("lea", [-0.6, -0.4], do="idle", face="bored")], C("full", [0.05, -0.7], yaw=0, dist=1.25), [F("leaves"), T("LUNDI", "tous les lundis", size=140)], [N("tick", "lundis")])
shot("Le mien est derrière", JM, "MORNING", [A("moi", [-0.6, -1.2], do="wave", face="smile")], C("full", [0.0, -1.4], yaw=0, dist=1.25), [F("sparkles")], [N("chime", "en fleurs")])
shot("Et hier ça", JM, "INDOOR_COOL", [A("moi", [0, -0.6], do="think", face="confused")], C("close", "moi", yaw=0))
shot("Parce que je suis tombé", SET("street"), "OVERCAST", [A("moi", [0, 0], do="sit", face="cry")], C("full", "moi", yaw=0, dist=0.9), [], [N("thud", "tombé")])
shot("Et mon arbre n'a pas", JM, "OVERCAST", [], X([1.0, 1.6, 1.6], [0.6, 1.5, -1.9], [0.8, 1.6, 0.8]), [], [N("sting", "une seule fleur")])
shot("Alors j'ai touché", JM, "OVERCAST", [A("moi", [-0.15, -1.6], face_to=[0.6, -1.9], do="reach", face="worried")], X([-1.4, 1.5, 0.9], [0.3, 1.0, -1.8], [-1.0, 1.4, 0.2]), [], [N("click", "J'ai gratté")])
GRAT = [B(0, -1.6, 1.3, 3.2, 0.9, 0, "#7a5230", texture="planks"), B(-0.1, -1.14, 0.42, 0.5, 0.02, 1.2, "#f4f0e6"), *[B(-0.2 + 0.13 * i, -1.12, 0.05, 0.42 - 0.08 * (i % 2), 0.02, 1.22, "#c8d0d8") for i in range(3)], *[B(-0.3 + 0.2 * i, -1.0, 0.09, 0.04, 0.05, 1.0 - 0.12 * i, "#8a6238") for i in range(4)]]
shot("C'était de la peinture", jard(*GRAT), "OVERCAST", [], X([0.3, 1.6, 1.1], [0, 1.4, -1.2], [0.1, 1.5, 0.4]), [], [N("sting", "la peinture")])
shot("Mon arbre est un faux", JM, "INDOOR_COOL", [A("moi", [0, -0.6], do="idle", face="shocked")], C("close", "moi", yaw=0), [T("FAUX", "un faux", size=160)], [N("thud", "un faux")])
shot("Maman il est où", R("home"), "INDOOR_COOL", [A("maman", [0.45, -2.0], yaw=-20, face="worried", events=[E("Elle n'a pas répondu", face="sad", look=0.9)]), A("moi", [-0.6, -1.8], yaw=45, do="talk", face="determined", talk=True)], C("medium", [0, -1.9], yaw=0, dist=1.4), [], [N("heartbeat", "Elle n'a pas répondu")])
shot("Mais Papi a regardé", R("home"), "INDOOR_COOL", [A("papi", [0, -1.9], yaw=35, face="sad", look=0.9)], C("medium", "papi", yaw=0), [], [N("tick", "la forêt")])
shot("J'ai couru entre", dict(type="forest", pine=True, grass="#3f5a3a"), "NIGHT", [A("moi", [-2.4, 0.4], to=[2.6, 0.4], speed=3.4, do="run", face="determined")], C("full", "moi", move="creep", dist=1.15), [F("leaves")])
shot("Et au milieu", FG0, "SPOOKY", [A("moi", [0, 0.6], yaw=180)], X([1.4, 1.0, 4.6], [0, 2.4, -4.6], [0.9, 1.1, 3.6], fov=56), [], [N("sting", "je l'ai vu")])
shot("Il était immense", FG0, "SPOOKY", [], X([-2.4, 0.9, 1.8], [0, 2.7, -5.2], [-1.6, 1.0, 1.0], fov=62), [], [N("thud", "Tout noir")])
shot("Et sur le tronc", FG0, "SPOOKY", [], X([0.5, 1.7, 0.0], [0, 1.75, -4.3], [0.15, 1.75, -1.1]), [], [N("heartbeat", "mon nom")])
shot("Autour quelqu'un", FG, "SPOOKY", [], X([-1.6, 1.6, 0.2], [0, 1.5, -4.4], [1.0, 1.7, -0.2], fov=48), [], [N("click", "mis des chaînes"), N("click", "Beaucoup de chaînes")])
shot("Pas pour le protéger", FG, "DARK", [A("moi", [0, -1.4], face="scared")], C("close", "moi", yaw=0), [], [N("sting", "Pour le retenir")])
shot("J'ai posé ma main", FG, "SPOOKY", [A("moi", [0.55, -3.3], yaw=200, do="reach", face="scared")], X([-1.8, 1.6, -0.9], [0.3, 1.2, -4.0], [-1.4, 1.5, -1.5]), [], [N("pop", "chaude", gain=0.7)])
COEUR = [B(0, -3.3, 2.4, 0.03, 1.4, 0.01, "#c01828", glow=0.6), *[B(-0.9 + 0.6 * i, -3.0, 0.14, 0.06, 1.6, 0.03, NOIR) for i in range(4)]]
shot("Et sous mes pieds", bois(*geant(), *COEUR), "SPOOKY", [A("moi", [0, -2.2], do="look_around", face="shocked")], X([0.7, 2.3, 1.4], [0, 0.7, -2.8], [0.4, 2.0, 0.7], fov=48), [F("shake", "un cœur", dur=0.3, amount=0.04), F("shake", "à battre", dur=0.4, amount=0.06)], [N("heartbeat", "un cœur"), N("heartbeat", "à battre", gain=1.3)])
shot("Abonne-toi", bois(*geant(), *COEUR), "SPOOKY", [A("moi", [0, -1.4], do="scared", face="shocked")], C("close", "moi", yaw=0), [T("PARTIE 2 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, un arbre pousse quand tu nais 🌳 (Partie 1)", ["arbre", "naissance", "fleurit", "feuilles", "fleurs", "peinture", "faux", "forêt", "immense", "noir", "nom", "chaînes", "retenir", "cœur", "battre", "Abonne-toi"])
