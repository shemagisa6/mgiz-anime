import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["lea_rouge"] = dict(CAST["lea"], skin="#f08a80")
CAST["maman_nuit"] = dict(CAST["maman"], shirt="#3a4a7a", shirt2="#5a6aa0")
OR, ROU = "#e8c547", "#8a5236"
def cloche(x, z, y, s=1.0, c=OR, mot=None, bras=True): # une cloche en blocs ; y = bas de la cloche
    d = lambda dx, dy, w, h, dd, col, dz=0, **k: B(x + dx * s, z + dz * s, w * s, h * s, dd * s, y + dy * s, col, **k)
    k = {"glow": 0.12} if c == OR else {}
    p = [d(0, 0, 0.74, 0.09, 0.74, c, **k), d(0, 0.08, 0.6, 0.1, 0.6, c, **k), d(0, 0.17, 0.5, 0.36, 0.5, c, **k), d(0, 0.52, 0.38, 0.1, 0.38, c, **k), d(0, 0.61, 0.1, 0.1, 0.1, "#5a4a3a"), d(0, -0.06, 0.07, 0.08, 0.07, "#4a3a2a"), d(0, -0.18, 0.18, 0.14, 0.18, "#4a3a2a"), d(0, 0.13, 0.62, 0.025, 0.62, "#c89a2a" if c == OR else "#6a3a22"), d(0, 0.45, 0.52, 0.025, 0.52, "#c89a2a" if c == OR else "#6a3a22")]
    if bras: p += [d(0, 0.7, 0.9, 0.1, 0.12, "#5a3a22"), d(-0.42, 0.7, 0.1, 0.1, 0.8, "#5a3a22", -0.36), d(0.42, 0.7, 0.1, 0.1, 0.8, "#5a3a22", -0.36)]
    if mot: p.append(TXT(mot, x, z + 0.27 * s, y + 0.31 * s, 0.44 * s, 0.17 * s, "#ffe9a0", "#3a1a10"))
    return p
def mur(*p, c=OR, night=False, wall="#e0c890", mot=None): return R("home", *cloche(0, -1.2, 1.1, 1.0, c, mot), *p, bare=True, night=night, wall=wall)
GC = X([0.35, 1.3, 1.25], [0, 1.4, -1.2], [0.18, 1.25, 0.8], fov=42)
def ding(w, a=0.03): return F("shake", w, dur=0.35, amount=a)
CLN = cloche(1.05, -4.1, 1.75, 0.75)
CH = R("home", P("bed", 0, -2.8), P("shelf", -2.8, -4.2), *CLN, bare=True, night=True, wall="#7a8ac0")
SAL = R("home", *cloche(0.95, -4.1, 1.9, 0.7))
def jardin(*p): return dict(type="field", night=True, pieces=[B(-2.6, -5.0, 2.0, 0.5, 0.4, 0, "#5a7a3a"), *p])
TAS = [B(0, -1.5, 1.2, 0.16, 0.9, 0, "#5a3a22"), B(0.1, -1.55, 0.8, 0.14, 0.6, 0.14, "#6a4628"), B(-0.2, -1.4, 0.4, 0.1, 0.3, 0.24, "#7a5230")]
PELLE = [B(0.85, -1.9, 0.07, 1.1, 0.07, 0.25, "#8a5a34"), B(0.85, -1.9, 0.3, 0.36, 0.05, 0, "#a8acb8"), B(0.85, -1.9, 0.26, 0.07, 0.07, 1.32, "#8a5a34")]
TROU = [B(0, -1.5, 1.7, 0.03, 1.3, 0.005, "#1a0e08"), *[B(x, z, w, 0.22, d, 0, "#5a3a22") for x, z, w, d in ((-0.95, -1.5, 0.3, 1.5), (0.95, -1.5, 0.3, 1.5), (0, -2.2, 2.1, 0.25), (0, -0.82, 1.6, 0.16))]]
def fenetre(lum=True, qui=()): # la façade vue du jardin, une fenêtre éclairée
    m = "#6a7ab0"; z = -2.0
    p = [B(-1.7, z, 2.2, 4.2, 0.3, 0, m), B(1.7, z, 2.2, 4.2, 0.3, 0, m), B(0, z, 1.2, 1.5, 0.3, 0, m), B(0, z, 1.2, 1.2, 0.3, 3.0, m), B(0, z - 1.6, 3.0, 4, 0.1, 0, "#ffcf80", glow=0.55), B(0, z + 0.12, 1.4, 0.12, 0.3, 1.42, "#e8e4d8"), B(0, z + 0.12, 1.4, 0.1, 0.2, 2.98, "#e8e4d8"), *[B(sx * 0.63, z + 0.12, 0.1, 1.6, 0.2, 1.45, "#e8e4d8") for sx in (-1, 1)], B(0, z, 6.0, 0.4, 0.8, 4.2, "#4a2e3c")]
    return dict(type="field", night=True, pieces=p)
shot(0, mur(), "INDOOR_WARM", [], GC, [HOOK("QUI PENSE À TOI ?", 105), ding(1), ding(4)], [N("bell", gain=0.7)])
shot("Et elle sonne quand", SAL, "INDOOR_WARM", [A("moi", [0, -1.7], do="look_around", face="amazed", events=[E("pense à toi", face="happy")])], C("medium", [0.25, -1.7], yaw=0, dist=1.15), [F("sparkles")], [N("bell", "elle sonne", gain=0.6)])
shot("Celle du boulanger", R("bakery", *cloche(0.95, -4.1, 1.9, 0.75)), "MORNING", [A("boulanger", [0, -1.9], do="hands_hips", face="proud")], C("medium", [0.2, -1.9], yaw=0, dist=1.1), [], [N("bell", "tous les matins", gain=0.6)])
shot("À l'heure du petit", R("home", P("table", 0, -1.2, w=1.8, d=0.8), *[q for x in (-0.45, 0.45) for q in (B(x, -1.1, 0.36, 0.04, 0.3, 0.96, "#f4f4f8"), B(x, -1.1, 0.22, 0.12, 0.14, 1.0, "#d8904a"))]), "MORNING", [A("moi", [-0.5, -2.0], do="eat", face="love"), A("lea", [0.5, -2.0], do="eat", face="love")], C("medium", [0, -1.9], yaw=0, dist=1.25), [F("hearts")], [N("pop", "petit déjeuner")])
CLA = R("school", *cloche(0.9, -4.0, 1.9, 0.75))
shot("Celle de Léa", CLA, "INDOOR_WARM", [A("lea", [0, -1.9], face="surprised", do="idle")], C("medium", [0.2, -1.9], yaw=0, dist=1.1), [], [N("bell", "cours de maths", gain=0.6)])
shot("Elle ne veut pas", CLA, "INDOOR_WARM", [A("lea", [0, -1.9], do="cross_arms", face="embarrassed", talk=True)], C("medium", "lea", yaw=0))
shot("Mais elle est toute", CLA, "INDOOR_WARM", [A("lea_rouge", [0, -1.9], do="idle", face="embarrassed")], C("close", "lea_rouge", yaw=0), [F("hearts", on="lea_rouge")], [N("boing", "toute rouge")])
MAM = R("home", *cloche(0.95, -4.1, 1.9, 0.75), wall="#c8b8d0")
shot("Et celle de Mamie", MAM, "INDOOR_COOL", [A("mamie", [0, -1.9], do="sad", face="sad")], C("medium", [0.2, -1.9], yaw=0, dist=1.1), [], [N("heartbeat", "plus jamais")])
shot("Alors avec Léa", dict(type="street"), "GOLDEN", [A("moi", [-0.42, 0], do="think", face="smile"), A("lea", [0.42, 0], do="think", face="smile")], C("medium", [0, 0], yaw=0, dist=1.25), [F("hearts")], [N("tick", "on pense à elle")])
shot("tous les dimanches", MAM, "GOLDEN", [A("mamie", [0, -1.9], do="cheer", face="happy")], C("medium", [0.2, -1.9], yaw=0, dist=1.25, aim_y=0.45), [F("sparkles")], [N("bell", "tous les dimanches", gain=0.7)])
shot("Une seule règle", R("hall", *cloche(0.95, -4.1, 1.9, 0.75)), "INDOOR_COOL", [A("maire", [0, -1.9], do="point_up", face="determined", talk=True)], C("medium", "maire", yaw=0), [T("NE TOUCHE PAS", "ne la touche", size=110)], [N("thud", "ne la touche")])
shot("La mienne sonne", CH, "NIGHT", [A("moi", [0, -2.8], y=0.55, do="sleep", face="worried")], X([0.9, 2.4, 1.6], [0.2, 1.25, -3.0], [0.7, 2.2, 0.8], fov=48), [T("3:00", "À trois heures", size=170)], [N("bell", "Un seul coup", gain=0.8)])
shot("C'est sûrement Papi", SAL, "INDOOR_WARM", [A("maman", [0, -1.8], do="talk", face="smile", talk=True)], C("medium", "maman", yaw=0))
shot("Mais Papi à trois", R("home", P("bed", 0, -2.8), bare=True, night=True, wall="#8aa07a"), "NIGHT", [A("papi", [0, -2.8], y=0.55, do="sleep", face="sleepy", talk=True)], X([0.2, 2.5, -1.0], [0, 0.85, -3.1], [0.1, 2.3, -1.4], fov=42), [T("ZZZ…", "il ronfle", size=150)], [N("boing", "il ronfle")])
MA = R("home", *cloche(0.42, -2.1, 1.15, 0.8), bare=True, night=True, wall="#7a8ac0")
shot("Alors cette nuit", MA, "NIGHT", [A("moi", [-0.35, -1.75], yaw=50, do="reach", face="determined")], X([0.3, 1.6, 1.0], [0.05, 1.3, -1.9], [0.2, 1.55, 0.5], fov=46), [], [N("bell", "sur la cloche", gain=0.7)])
shot("Et j'ai entendu", MA, "DARK", [A("moi", [-0.35, -1.75], yaw=12, do="idle", face="shocked")], C("close", "moi", yaw=0), [], [N("heartbeat", "Une voix d'homme")])
shot("Elle a dit", mur(night=True, wall="#5a6a9a"), "DARK", [], X([0.2, 1.3, 1.0], [0, 1.4, -1.2], [0.1, 1.3, 0.6], fov=42), [T("« PARDON. »", "Pardon", size=120), ding("Pardon")], [N("sting", "Pardon")])
shot("Quand j'ai raconté", SAL, "INDOOR_COOL", [A("moi", [-0.5, -1.6], face_to="maman", do="talk", face="worried", talk=True), A("maman", [0.55, -1.9], face_to="moi", face="shocked")], C("medium", [0, -1.8], yaw=0, dist=1.35), [], [N("thud", "elle a décroché")])
shot("Et elle l'a enterrée", jardin(*TAS, *PELLE), "NIGHT", [A("maman_nuit", [-0.5, -2.3], yaw=20, do="hands_hips", face="angry")], X([0.8, 2.0, 2.4], [0.1, 0.9, -1.9], [0.6, 1.8, 1.7], fov=48), [F("dust")], [N("thud", "enterrée")])
shot("La nuit suivante", jardin(*TAS), "NIGHT", [], X([0.8, 1.8, 2.0], [0, 0.3, -1.5], [0.4, 1.3, 0.6], fov=46), [T("3:00", "à trois heures", size=150), ding("elle a sonné", 0.04)], [N("bell", "elle a sonné", gain=0.6), N("sting", "Sous la terre")])
shot("Alors j'ai creusé", jardin(*TAS), "NIGHT", [A("moi", [0, -2.2], do="sweep", face="determined")], X([0.5, 1.8, 1.4], [0, 0.8, -1.9], [0.3, 1.6, 0.8], fov=46), [F("dust")], [N("thud", "Avec mes mains")])
shot("Et sous ma cloche", jardin(*TROU, *cloche(-0.42, -1.6, 0.12, 0.8, bras=False), *cloche(0.4, -1.4, 0.12, 0.85, ROU, bras=False)), "INDOOR_COOL", [], X([0.7, 2.2, 0.7], [0.05, 0.35, -1.5], [0.4, 1.7, 0.0], fov=44), [], [N("sting", "une autre"), N("tick", "Toute rouillée")])
shot("Avec un seul mot", jardin(*cloche(0, -1.2, 1.0, 1.0, ROU, "PAPA", bras=False), B(0, -1.2, 1.2, 0.95, 1.0, 0, "#5a3a22")), "INDOOR_COOL", [], X([0.2, 1.6, 0.8], [0, 1.28, -1.2], [0.08, 1.45, 0.15], fov=42), [], [N("heartbeat", "Papa")])
shot("Maman m'a toujours", SAL, "GOLDEN", [A("maman", [0.5, -1.9], face_to="moi", do="talk", face="sad", talk=True), A("moi", [-0.5, -1.6], face_to="maman", face="sad")], C("medium", [0, -1.8], yaw=0, dist=1.35), [], [N("thud", "pas de papa")])
shot("J'ai pensé à lui", jardin(*cloche(0, -0.62, 0.72, 0.5, ROU, bras=False)), "NIGHT", [A("moi", [0, -1.0], do="hold", face="sleepy")], X([0.15, 1.4, 1.0], [0, 1.1, -0.9], [0.08, 1.35, 0.6], fov=44), [F("fireflies")], [N("bell", "a sonné", gain=0.6)])
shot("Arrête de creuser", jardin(*cloche(0, -1.2, 1.0, 1.0, ROU, "PAPA", bras=False), B(0, -1.2, 1.2, 0.95, 1.0, 0, "#5a3a22")), "SPOOKY", [], X([0.1, 1.5, 0.4], [0, 1.28, -1.2], [0.04, 1.42, -0.05], fov=42), [ding("Arrête de creuser")], [N("bell", "Arrête de creuser", gain=0.5)])
shot("Elle te regarde", jardin(), "SPOOKY", [A("moi", [0, -1.0], do="scared", face="shocked")], C("close", "moi", yaw=0), [], [N("sting", "te regarde")])
shot("J'ai levé la tête", jardin(), "NIGHT", [A("moi", [0, -1.0], do="look_around", face="scared")], C("medium", "moi", yaw=0, angle="high"), [], [N("heartbeat", "la tête")])
shot("À la fenêtre", fenetre(), "NIGHT", [A("maman_nuit", [0, -2.75], y=0.75, do="idle", face="angry")], X([0.7, 1.2, 2.6], [0, 2.15, -2.2], [0.3, 1.5, 0.9], fov=46), [], [N("sting", "ne dormait pas")])
shot("Abonne-toi", jardin(), "SPOOKY", [A("moi", [0, -1.0], do="scared", face="scared")], C("close", "moi", yaw=0), [T("PARTIE 2 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, une cloche sonne si on pense à toi 🔔 (Partie 1)", ["cloche", "sonne", "toi", "matins", "maths", "rouge", "dimanches", "règle", "nuit", "trois", "ronfle", "voix", "Pardon", "enterrée", "terre", "creusé", "rouillée", "Papa", "papa", "creuser", "regarde", "fenêtre", "Maman", "Abonne-toi"])
