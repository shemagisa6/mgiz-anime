import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
import random
FN = "#ffc83a"
def ciel(t, w=11.0, h=3.6, y=9.4, z=-15.0, c="#ffd84a"): return TXT(t, 0, z, y, w, h, c)
def feu(x, y, z=-16.0, c="#ff5a8a", r=2.2, n=12): # une fleur de feu d'artifice en blocs
    import math
    p = []
    for k in (0.45, 0.75, 1.0):
        for i in range(n):
            a = i / n * math.tau + k; s = 0.13 + 0.13 * k
            p.append(B(round(x + math.cos(a) * r * k, 2), z, s, s, s, round(y + math.sin(a) * r * k, 2), c, glow=0.7))
    return p
FEUX = feu(-4.2, 7.0, c="#e0307a") + feu(4.4, 7.6, c="#2a8ae0") + feu(-2.8, 11.6, c="#e8a020", r=1.7) + feu(3.4, 11.9, c="#30b060", r=1.6)
def place(*p, h=11, m=59): return dict(type="square", fountain=False, clocktower=False, night=True, grass="#e8eef4", pieces=list(p))
CIEL = X([0, 1.2, 4.6], [0, 6.2, -14], [0, 1.2, 3.8], fov=60)
FOULE = CROWD(14, (0, -2.2), 8, 2.4, ("cheer", "point_up", "idle"), ("amazed", "happy"), yaw=180)
def lettres(n): # MOI qui s'éteint lettre par lettre
    return [TXT(l, dx, -15.0, 9.4, 3.4, 3.6, FN if i >= n else "#4a4a66") for i, (l, dx) in enumerate((("M", -2.5), ("O", 0.1), ("I", 2.1)))]
PH = "NE DEMANDE RIEN."
shot(0, place(*lettres(0), *FEUX), "NIGHT", [A("moi", [0, 0.6], face="amazed", events=[{"t": 1.3, "face": "shocked"}])], X([0, 1.0, 4.4], [0, 3.4, -4], [0, 1.0, 3.8], fov=62), [HOOK("1 SEUL VŒU", 130)], [N("sting", gain=0.6)])
shot("le feu d'artifice écrit", place(ciel("LÉA"), *FEUX), "NIGHT", [], CIEL, [F("sparkles")], [N("magic", "un nom dans le ciel")], crowd=FOULE)
shot("Et cette personne", place(), "NIGHT", [A("lea", [0, 0], do="cheer", face="happy")], C("medium", "lea", yaw=0), [F("confetti"), T("UN SEUL", "Un seul", size=140)], [N("ding", "Un seul")])
FOUR = [B(0, -4.6, 6.4, 5.6, 3.0, 0, "#a65a3a", texture="brick"), B(0, -3.06, 3.0, 2.2, 0.1, 1.0, "#ff7a2a", glow=0.8), B(0, -4.6, 1.4, 2.4, 1.4, 5.6, "#8a4a32", texture="brick"), B(0, -3.04, 3.5, 0.3, 0.3, 0.7, "#5a3a2a")]
shot("Le boulanger a demandé", SET("field", *FOUR), "DAY_SUN", [A("boulanger", [0, -0.4], do="hands_hips", face="proud", events=[E("Il n'a plus de maison", do="shrug", face="embarrassed")])], X([1.0, 1.8, 6.4], [0, 2.4, -3.0], [0.6, 1.7, 5.2], fov=52), [], [N("thud", "un four géant"), N("boing", "il a un four")])
def chat(x, z, c, y=0, s=1.0, r=0): return [B(x, z, 0.26 * s, 0.22 * s, 0.42 * s, y + 0.1, c), B(x, z + 0.27 * s, 0.26 * s, 0.24 * s, 0.22 * s, y + 0.24, c), *[B(x + k * 0.08 * s, z + 0.27 * s, 0.07 * s, 0.09 * s, 0.06 * s, y + 0.24 + 0.23 * s, c) for k in (-1, 1)], *[B(x + k * 0.06 * s, z + 0.39 * s, 0.04, 0.06, 0.02, y + 0.34, "#1a1a1a") for k in (-1, 1)], B(x + 0.05, z - 0.26 * s, 0.06 * s, 0.32 * s, 0.06 * s, y + 0.24, c)]
random.seed(5); CC = ["#e8913a", "#4a4a52", "#f0ece4", "#a8784a", "#c8c4bc"]
CHATS = [q for i in range(26) for q in chat(round(-2.4 + (i % 7) * 0.8 + random.uniform(-0.12, 0.12), 2), round(-3.4 + (i // 7) * 0.85, 2) + 0.0, CC[i % 5])]
shot("Mamie Rose a demandé", R("home", *CHATS, bare=True, wall="#d8c0e0"), "INDOOR_WARM", [A("mamie", [0, -2.0], do="shrug", face="surprised")], X([0.5, 2.7, 2.6], [0, 0.95, -2.0], [0.3, 2.4, 2.0], fov=46), [T("40 CHATS", "quarante", size=130)], [N("ding", "un chat"), N("boing", "quarante")])
BRO = [B(0.45, -1.1, 0.15, 0.32, 0.15, 0.92, "#8ac06a"), *[B(0.45 + dx * 0.55, -1.1 + dz * 0.55, 0.23, 0.2, 0.23, y, "#3a8a3a") for dx, dz, y in ((-0.32, 0, 1.18), (0.32, 0, 1.18), (0, 0.12, 1.25), (-0.16, -0.1, 1.35), (0.18, 0.02, 1.35))]]
shot("Et Léa a demandé", R("home", P("table", 0, -1.2, w=1.6, d=0.9), *BRO), "INDOOR_WARM", [A("lea", [-0.15, -2.1], do="cross_arms", face="angry")], X([0.2, 1.8, 2.2], [0.05, 1.3, -1.4], [0.1, 1.7, 1.6]), [], [N("pop", "plus jamais")])
shot("Depuis plus personne", R("home", P("table", 0, -1.2, w=1.6, d=0.9), TXT("?", 0.5, -1.1, 1.3, 0.6, 0.6, "#8ae06a")), "INDOOR_WARM", [A("lea", [-0.15, -2.1], do="shrug", face="confused")], X([0.2, 1.8, 2.2], [0.05, 1.3, -1.4], [0.1, 1.7, 1.6]), [], [N("boing", "ce que c'est")])
shot("L'année dernière", place(ciel("PAPI"), *FEUX), "NIGHT", [A("papi", [0, 0.8], yaw=180)], X([0.5, 1.4, 4.6], [0, 5.2, -14], [0.3, 1.3, 4.0], fov=60), [], [N("chime", "c'était Papi")])
shot("Il n'a rien demandé", place(), "NIGHT", [A("papi", [0, 0], face="sad", events=[E("et il a pleuré", face="cry")])], C("close", "papi", yaw=0), [], [N("heartbeat", "et il a pleuré")])
shot("Ce soir toute la ville", place(), "NIGHT", [A("moi", [0, 0.6], do="look_around", face="happy")], C("wide", [0, 0], yaw=0, dist=0.75), [T("3", "Trois", dur=0.5, size=200), T("2", "Deux", dur=0.5, size=200), T("1", W("Deux") + 1, dur=0.6, size=200)], [N("tick", "Trois"), N("tick", "Deux"), N("tick", W("Deux") + 1)], crowd=CROWD(14, (0, -1.4), 7, 2.4, ("cheer", "point_up", "hop"), ("happy", "amazed")))
shot("Le ciel a explosé", place(*FEUX), "NIGHT", [], CIEL, [F("flash", dur=0.3), F("shake", dur=0.4, amount=0.04)], [N("thud", "a explosé", gain=1.3)], crowd=FOULE)
shot("Et les étincelles", place(*lettres(0), *FEUX), "NIGHT", [], CIEL, [F("sparkles")], [N("magic", "mon nom")], crowd=FOULE)
shot("Tout le monde a applaudi", place(), "NIGHT", [A("moi", [0, 0.4], do="cheer", face="amazed")], C("medium", "moi", yaw=0, dist=1.15), [F("confetti")], [N("chime", "a applaudi")], crowd=CROWD(8, (0, -1.4), 5, 1.2, ("cheer", "hop"), ("happy", "laugh")))
shot("Mais les étincelles", place(*lettres(0), TXT(PH, 0, -15, 6.4, 11.4, 1.7, "#ff7a6a")), "NIGHT", [], X([0, 1.2, 3.4], [0, 6.6, -14], [0, 1.4, 1.6], fov=58), [], [N("tick", "ont continué"), N("sting", "Ne demande rien")], crowd=CROWD(8, (0, -2.0), 6, 1.4, ("idle",), ("worried",), yaw=180))
shot("Papi m'a pris", place(), "NIGHT", [A("papi", [0.45, -0.2], yaw=-25, do="talk", face="sad", talk=True), A("moi", [-0.5, 0], yaw=30, face="confused")], C("medium", [0, -0.1], yaw=0, dist=1.4), [], [N("heartbeat", "il m'a écrit ça")])
shot("Mais pourquoi", place(), "NIGHT", [A("moi", [0, 0], do="talk", face="worried", talk=True)], C("close", "moi", yaw=0))
shot("Il a regardé Maman", place(), "NIGHT", [A("maman", [0, 0], face="sad", do="idle")], C("medium", "maman", yaw=0), [], [N("thud", "ne souriait plus")])
shot("Parce qu'il y a dix", place(ciel("MAMAN"), *FEUX), "GOLDEN" if False else "NIGHT", [A("maman", [0, 0.8], yaw=180)], X([0.5, 1.4, 4.6], [0, 5.2, -14], [0.3, 1.3, 4.0], fov=60), [F("tint", color="rgba(255,190,90,0.16)"), T("IL Y A 10 ANS", "y a dix ans", y=0.45, size=90)], [N("chime", "son nom à elle")])
BEBE = [B(0.0, -0.35, 0.34, 0.3, 0.3, 1.05, "#f2c79b"), B(0.0, -0.37, 0.36, 0.1, 0.3, 1.31, "#5a3820"), B(0.0, -0.33, 0.46, 0.34, 0.36, 0.74, "#2fa4a8")]
shot("Et son vœu", place(), "NIGHT", [A("maman", [0, 0], face="cry")], C("close", "maman", yaw=0), [], [N("heartbeat", "Et son vœu")])
shot("c'était toi", place(), "NIGHT", [A("moi", [0, 0], face="shocked", do="scared")], C("extreme", "moi", yaw=0, angle="straight"), [], [N("sting", "c'était toi")])
shot("La grande horloge", dict(type="square", night=True, fountain=False, hour=12, minute=0, pieces=[]), "NIGHT", [], C("establishing", [9, -13]), [], [N("bell", "premier coup")])
shot("Un vœu ça dure", place(), "NIGHT", [A("papi", [0, 0], do="talk", face="sad", talk=True)], C("close", "papi", yaw=0), [T("10 ANS", "dix ans", size=150)] if False else [T("10 ANS", W("Un vœu ça dure") + 3, size=150)], [N("thud", W("Un vœu ça dure") + 3)])
shot("Et dans le ciel mon", place(*lettres(1)), "NIGHT", [], X([0, 1.2, 3.4], [0, 7.4, -14], [0, 1.4, 2.4], fov=58), [], [N("tick", "s'éteindre")])
shot("Lettre par lettre", place(*lettres(2)), "NIGHT", [A("moi", [0, 1.4], yaw=180, face="scared")], X([0.4, 1.4, 4.6], [0, 6.0, -14], [0.3, 1.3, 4.1], fov=60), [], [N("heartbeat", "Lettre par lettre")])
shot("Abonne-toi", place(), "SPOOKY", [A("moi", [0, 0], face="scared", do="scared")], C("close", "moi", yaw=0), [T("PARTIE 2 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, le feu d'artifice écrit ton nom 🎆 (Partie 1)", ["feu", "d'artifice", "nom", "ciel", "vœu", "seul", "four", "quarante", "brocolis", "Papi", "rien", "Maman", "toi", "minuit", "dix", "s'éteindre", "Abonne-toi"])
