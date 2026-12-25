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
    return [TXT(l, dx, -15.0, 9.4, 2.2, 3.4, FN if i >= n else "#4a4a66") for i, (l, dx) in enumerate((("M", -2.3), ("O", 0), ("I", 2.0)))]

def mix(c, t, bg=(120, 150, 215)):
    r = [int(c[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(a * (1 - t) + b * t) for a, b in zip(r, bg))
def pale(t):
    m = CAST["moi"]
    return dict(m, skin=mix(m["skin"], t), shirt=mix(m["shirt"], t), pants=mix(m["pants"], t), hair=dict(m["hair"], color=mix(m["hair"]["color"], t)))
CAST["moi1"], CAST["moi2"], CAST["moi3"] = pale(0.35), pale(0.6), pale(0.85)
FAMILLE = [A("maman", [-1.25, -0.7], yaw=25, face="scared"), A("lea", [1.25, -0.5], yaw=-25, face="scared")]
def bells(n, w): return N("bell", w)
SKY = X([0, 1.2, 3.4], [0, 7.4, -14], [0, 1.4, 2.4], fov=58)
def lettres_c(n, c=FN): return lettres(n)
BA = [TXT("BONNE", 0, -15, 11.0, 9.4, 3.0, FN), TXT("ANNÉE", 0, -15, 7.4, 9.4, 3.0, FN)]
shot(0, place(*FEUX), "NIGHT", [A("moi1", [0, 0.4], face="shocked", events=[{"t": 1.5, "do": "scared"}])], C("medium", "moi1", yaw=0, angle="straight"), [HOOK("10 ANS PILE", 130)], [N("sting", gain=0.6)])
shot("Mais un vœu ne dure", place(TXT("10 ANS", 0, -15, 9.0, 9.0, 3.4, FN)), "NIGHT", [], CIEL, [], [N("thud", "dix ans")], crowd=FOULE)
shot("Et le vœu de Maman", place(), "NIGHT", [A("maman", [0, 0], face="cry", do="idle")], C("close", "maman", yaw=0), [], [N("heartbeat", "c'était moi")])
shot("Premier coup de minuit", dict(type="square", night=True, fountain=False, hour=12, minute=0, pieces=[]), "NIGHT", [], C("establishing", [9, -13]), [], [N("bell", "Premier coup")])
shot("Dans le ciel mon", place(*lettres(1)), "NIGHT", [], SKY, [], [N("tick", "s'éteignait")])
shot("J'ai regardé mes mains", place(), "NIGHT", [A("moi1", [0, 0], do="hold", face="scared")], X([0.25, 1.75, 1.35], [0, 1.0, 0.1], [0.15, 1.65, 1.0]), [F("sparkles", on="moi1")], [N("magic", "à disparaître")])
shot("Fais un vœu a crié", place(), "NIGHT", [A("lea", [0, 0], do="point_up", face="scared", talk=True)], C("medium", "lea", yaw=0), [], [N("pop", "Demande à rester")])
shot("J'ai ouvert la bouche", place(), "NIGHT", [A("moi1", [0, 0], face="surprised")], C("close", "moi1", yaw=0), [], [N("tick", "la bouche")])
shot("Papi l'a couverte", place(), "NIGHT", [A("moi1", [-0.32, 0], face="shocked", yaw=10), A("papi", [0.42, -0.28], yaw=-35, do="reach", face="scared", talk=True)], C("medium", [0.05, -0.1], yaw=0, dist=1.15), [], [N("thud", "Surtout pas")])
shot("Un vœu ne peut pas", place(), "NIGHT", [A("papi", [0, 0], do="talk", face="worried", talk=True)], C("close", "papi", yaw=0), [], [N("sting", "tout de suite")])
shot("Voilà pourquoi le ciel", place(*lettres(1), TXT("NE DEMANDE RIEN.", 0, -15, 6.4, 11.4, 1.7, "#ff7a6a")), "NIGHT", [], X([0, 1.2, 3.4], [0, 6.6, -14], [0, 1.4, 1.6], fov=58), [], [N("chime", "Ne demande rien")])
shot("Quatrième coup", place(*lettres(2)), "NIGHT", [], SKY, [T("4", "Quatrième coup", dur=0.8, size=190), T("5", "Cinquième coup", size=190), F("shake", "Cinquième coup", dur=0.4, amount=0.03)], [N("bell", "Quatrième coup"), N("bell", "Cinquième coup")])
shot("Et toi Papi", place(), "NIGHT", [A("moi2", [-0.5, 0], face_to="papi", do="talk", face="sad", talk=True), A("papi", [0.5, -0.1], face_to="moi2", face="sad")], C("medium", [0, 0], yaw=0, dist=1.35), [], [N("tick", "c'était ton tour")])
shot("Il a souri", place(), "NIGHT", [A("papi", [0, 0], face="smile", talk=True)], C("close", "papi", yaw=0), [F("sparkles", on="papi")], [N("chime", "Pour ce soir")])
shot("Il savait", place(), "NIGHT", [A("moi2", [0, 0], face="amazed", events=[E("Depuis dix ans", face="cry")])], C("close", "moi2", yaw=0), [], [N("heartbeat", "Depuis dix ans")])
shot("Huitième coup", place(), "NIGHT", [A("papi", [0, 0], do="point_up", face="determined", talk=True)], X([0.5, 0.9, 2.6], [0, 1.7, 0], [0.4, 0.85, 2.1], fov=48), [T("8", "Huitième coup", dur=0.9, size=190)], [N("bell", "Huitième coup"), N("magic", "qu'il reste")])
shot("Attends a crié", place(), "NIGHT", [A("maman", [0, 0], do="scared", face="scared", talk=True)], C("medium", "maman", yaw=0), [], [N("sting", "tout va recommencer")])
shot("Dixième coup", place(*lettres(3)), "NIGHT", [A("papi", [0, 0], do="think", face="worried")], C("medium", "papi", yaw=0), [T("10", "Dixième coup", dur=0.9, size=190)], [N("bell", "Dixième coup"), N("ding", "changé son vœu")])
shot("Je voudrais qu'il soit", place(), "NIGHT", [A("papi", [0.5, -0.2], do="talk", face="smile", talk=True, yaw=-20), A("moi3", [-0.5, 0], yaw=15, face="amazed")], C("medium", [0, -0.1], yaw=0, dist=1.3), [F("sparkles")], [N("chime", "comme les autres")])
shot("Qu'il ait des caries", R("home"), "INDOOR_WARM", [A("moi", [0, -1.6], face="cry", do="facepalm")], C("medium", "moi", yaw=0), [], [N("boing", "des caries")])
BUS = [B(3.6, -3.6, 4.6, 2.0, 1.8, 0.4, "#e8b83a"), *[B(2.0 + 1.05 * i, -2.68, 0.8, 0.7, 0.04, 1.4, "#9ad0f0") for i in range(4)], *[B(x, -2.72, 0.7, 0.7, 0.2, 0.0, "#22222a") for x in (2.2, 5.0)]]
shot("Qu'il rate son bus", dict(type="street", pieces=BUS), "MORNING", [A("moi", [-2.4, -1.4], to=[0.6, -1.6], run=True, face="shocked")], X([-0.4, 1.7, 4.6], [0.8, 1.2, -2.4], [0.0, 1.6, 4.0], fov=54), [F("dust")], [N("boing", "son bus")])
CAST["moivieux"] = dict(CAST["moi"], kid=False, beard="#e8e4d8", glasses=True, hair={"style": "spiky", "color": "#e8e8ee"})
shot("Et qu'il devienne", R("home"), "GOLDEN", [A("moivieux", [0, -1.6], do="laugh", face="laugh")], C("medium", "moivieux", yaw=0), [T("90 ANS", "très vieux", size=140)] if False else [], [N("ding", "Comme moi")])
shot("Onzième coup", place(), "NIGHT", [], SKY, [T("11", "Onzième coup", dur=0.8, size=190), T("12", "Douzième coup", dur=1.0, size=190)], [N("bell", "Onzième coup"), N("bell", "Douzième coup", gain=1.3)], crowd=FOULE)
shot("Plus personne ne", place(), "NIGHT", FAMILLE + [A("papi", [0, -0.9], face="worried")], C("medium", [0, -0.7], yaw=0, dist=1.6), [], [N("heartbeat", "ne respirait")])
shot("Et puis une étincelle", place(B(0, -15, 0.7, 0.7, 0.3, 9.0, FN, glow=1.0)), "NIGHT", [], SKY, [], [N("ding", "une étincelle")])
shot("Et le ciel a écrit", place(*BA, *FEUX), "NIGHT", [], X([0, 1.2, 4.6], [0, 7.4, -14], [0, 1.2, 3.8], fov=62), [F("confetti"), F("flash", dur=0.25)], [N("magic", "Bonne année"), N("thud", "a écrit")], crowd=FOULE)
shot(W("J'ai regardé mes mains", W("Et le ciel a écrit")), place(*FEUX), "NIGHT", [A("moi", [0, 0], do="hold", face="amazed")], X([0.25, 1.75, 1.6], [0, 1.2, 0.1], [0.15, 1.65, 1.25]), [F("sparkles", on="moi")], [N("chime", "Elles étaient là")])
shot("J'avais froid", place(), "NIGHT", [A("moi", [0, 0], do="shiver", face="happy")], C("close", "moi", yaw=0), [F("snow")], [N("pop", "J'avais faim")])
shot("J'étais vrai", place(*FEUX), "NIGHT", [A("moi", [0, 0.15], do="cheer", face="laugh"), A("maman", [-0.85, -0.3], yaw=25, face="cry", do="reach"), A("papi", [0.9, -0.3], yaw=-25, face="laugh"), A("lea", [0.05, -1.0], do="hop", face="happy")], C("medium", [0, -0.2], yaw=0, dist=1.55), [F("confetti"), F("hearts", on="moi")], [N("magic", "J'étais vrai")])
shot("Abonne-toi", place(*BA, *FEUX), "NIGHT", [A("moi", [-0.4, 0.9], do="wave", face="happy"), A("lea", [0.45, 0.9], do="wave", face="happy")], X([0, 1.0, 4.4], [0, 3.4, -4], [0, 1.0, 3.9], fov=62), [F("confetti"), T("FIN", "Abonne-toi", size=150)], [N("pop", "Abonne-toi")])
end("Ici, le feu d'artifice écrit ton nom 🎆 (Partie 2)", ["feu", "d'artifice", "vœu", "dix", "minuit", "s'éteignait", "disparaître", "rester", "rien", "Papi", "savait", "Dixième", "Douzième", "caries", "bus", "vieux", "étincelle", "Bonne", "année", "vrai", "Abonne-toi"])
