import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
def bal(x, z, y, c, s=1.0, nom=None, nc="#ffffff"): # ballon en blocs arrondis
    p = [B(x, z, 0.62 * s, 0.62 * s, 0.62 * s, y, c), B(x, z, 0.74 * s, 0.44 * s, 0.44 * s, y + 0.09 * s, c), B(x, z, 0.44 * s, 0.76 * s, 0.44 * s, y - 0.07 * s, c), B(x, z, 0.44 * s, 0.44 * s, 0.74 * s, y + 0.09 * s, c), B(x, z, 0.14 * s, 0.1 * s, 0.14 * s, y - 0.16 * s, c), B(x - 0.2 * s, z + 0.32 * s, 0.09 * s, 0.16 * s, 0.03, y + 0.38 * s, "#ffffff")]
    if nom: p.append(TXT(nom, x, z + 0.4 * s, y + 0.3 * s, 0.6 * s, 0.24 * s, nc))
    return p
def fic(x, z, y0, y1): return B(x, z, 0.025, y1 - y0, 0.025, y0, "#f4f0e6")
def tenu(x, z, y, c, s=1.0, main=0.62, **k): return bal(x, z, y, c, s, **k) + [fic(x, z, main, y - 0.1 * s)]
RO, JA, BLE = "#e02028", "#f4c020", "#3a7ae0"
def incl(x, z, dx, y, c, n=9, main=0.7): # ballon qui tire sur le côté : ficelle en escalier
    return bal(x + dx, z, y, c) + [B(x + dx * (i + 0.5) / n, z, abs(dx) / n + 0.03, 0.03, 0.03, main + (y - 0.12 - main) * (i + 0.5) / n, "#f4f0e6") for i in range(n)] + [B(x + dx * i / n, z, 0.03, (y - 0.12 - main) / n, 0.03, main + (y - 0.12 - main) * (i - 0.5) / n, "#f4f0e6") for i in range(1, n)]
MAINK = 0.33 # décalage de la main d'un enfant
def ch(*p, night=False, **k): return R("home", P("bed", 2.6, -3.2), P("rug", 0, -0.8), *p, bare=True, night=night, wall="#b8c8e0", window_x=-3.4, **k)
COL = lambda *p, **k: dict(type="field", pieces=[B(0, -2.0, 7.0, 0.4, 5.0, 0, "#6aa844", texture="grass"), *p], **k)
PIERRE = [B(0.0, -2.0, 0.7, 0.42, 0.55, 0.4, "#8a8a90", texture="stone"), B(0.0, -2.0, 0.72, 0.06, 0.57, 0.56, "#e8dcc0")]
shot(0, SET("street", *tenu(0.44, 0.25, 1.8, RO, 0.9, 0.95)), "SUNSET", [A("moi", [0, 0], do="hold", face="scared", events=[{"t": 1.3, "face": "shocked"}])], X([0.18, 1.45, 4.3], [0.2, 1.3, 0], [0.18, 1.4, 3.7]), [HOOK("NE LÂCHE PAS", 130, 0.1)], [N("sting", gain=0.6)])
shot("Et il ne faut", SET("street", *bal(0.3, -2.0, 3.4, BLE), fic(0.3, -2.0, 2.4, 3.3)), "DAY_SUN", [A("lea", [0, -0.6], do="hold_up", face="shocked")], X([0.3, 1.1, 3.4], [0.1, 2.0, -1.4], [0.2, 1.0, 2.8], fov=48), [T("JAMAIS", "jamais jamais", size=140)], [N("thud", "jamais jamais")])
shot("Celui de Léa", SET("street", *tenu(0.44, 0.25, 1.8, JA, 0.9, 0.95), B(0.34, 0.6, 0.09, 0.12, 0.03, 2.1, "#1a1a1a"), B(0.56, 0.6, 0.09, 0.12, 0.03, 2.1, "#1a1a1a"), B(0.45, 0.6, 0.26, 0.05, 0.03, 1.96, "#1a1a1a")), "DAY_SUN", [A("lea", [0, 0], do="hold", face="proud")], X([0.18, 1.45, 4.3], [0.2, 1.3, 0], [0.18, 1.4, 3.7]), [T("GÉRARD", "Gérard", size=130)], [N("boing", "Gérard")])
shot("Le boulanger a accroché", R("bakery", *tenu(-3.0, -2.4, 2.1, BLE, 0.9, 1.4)), "INDOOR_WARM", [A("boulanger", [-1.9, -2.3], yaw=-20, do="hands_hips", face="proud", events=[E("Mauvaise idée", face="embarrassed", do="facepalm")])], X([-1.2, 1.9, 2.0], [-2.4, 1.6, -2.8], [-1.5, 1.85, 1.3], fov=46), [], [N("pop", "Mauvaise idée")])
shot("Il en est", SET("street", *[q for i, c in enumerate((BLE, "#8a5ad8", "#3aa85a")) for q in tenu(-0.9 + 0.9 * i, -0.8, 1.9 + 0.15 * (i % 2), c, 0.8, 1.2)]), "DAY_SUN", [A("boulanger", [0, 0], do="shrug", face="embarrassed")], C("medium", "boulanger", yaw=0, dist=1.2), [T("N°3", "troisième", size=140)], [N("pop", "troisième")])
shot("Et Mamie Rose", R("home", *tenu(0.5, -1.62, 1.6, "#c87a9a", 0.5, 1.15), wall="#d8c0e0"), "INDOOR_WARM", [A("mamie", [0, -1.9], do="hold", face="love", events=[E("Comme moi", face="laugh")])], X([0.15, 1.5, 2.1], [0.15, 1.25, -1.9], [0.15, 1.5, 1.5]), [F("hearts", on="mamie")], [N("ding", "tout ridé"), N("boing", "Comme moi")])
shot("Quand un ballon", SET("square", *bal(1.0, -5.0, 6.2, "#4a4a5a"), fic(1.0, -5.0, 5.0, 6.1), fountain=False), "OVERCAST", [A("maire", [0, 0], face="sad", do="idle")], X([-0.5, 0.9, 3.4], [0.4, 2.7, -1.8], [-0.4, 0.9, 2.9], fov=58), [], [N("heartbeat", "plus jamais")])
shot("C'est arrivé au maire", SET("square", fountain=False), "OVERCAST", [A("maire", [0, 0], face="bored", do="cross_arms")], C("close", "maire", yaw=0), [], [N("thud", "au maire")])
shot("Le mien est rouge", SET("street", *incl(0.4, 0.25, 0.75, 1.85, RO, main=0.95)), "MORNING", [A("moi", [0, 0], do="hold", face="confused")], X([0.5, 1.45, 4.6], [0.5, 1.3, 0], [0.55, 1.4, 4.0]), [], [N("pop", "rouge")])
shot("Les autres montent", SET("square", *[q for i, c in enumerate((JA, BLE, "#8a5ad8", "#3aa85a")) for q in tenu(-1.5 + 1.0 * i, -1.6, 1.9 + 0.15 * (i % 2), c, 0.8, 0.7)], fountain=False), "DAY_SUN", [], C("full", [0, -1.4], yaw=0, dist=1.5), [], [N("tick", "vers le ciel")], crowd=CROWD(4, (0, -1.8), 4, 0.3, ("hold",), ("happy",)))
shot("Le mien il tire", SET("street", *incl(0.2, 0.25, 0.95, 1.4, RO, main=0.95)), "OVERCAST", [A("moi", [-0.2, 0], do="hold", face="worried")], X([0.45, 1.35, 4.6], [0.45, 1.15, 0], [0.55, 1.3, 4.1]), [F("leaves")], [N("sting", "vers la forêt")])
shot("C'est le vent", R("home"), "INDOOR_COOL", [A("maman", [0, -1.9], do="talk", face="worried", talk=True, look=0.8)], C("medium", "maman", yaw=0))
shot("Mais dans ma chambre", ch(*incl(0.2, -1.8, -1.3, 1.5, RO), night=True), "NIGHT", [A("moi", [0.6, -1.9], do="hold", face="scared")], C("full", [-0.35, -1.8], yaw=0, dist=1.35), [], [N("heartbeat", "pas de vent")])
shot("Alors hier avec", SET("street", *incl(0.6, 0.3, 0.85, 1.6, RO)), "DAY_SUN", [A("moi", [0.2, 0.3], do="walk", yaw=80, face="determined"), A("lea", [-0.25, -0.75], do="walk", yaw=80, face="determined")], X([0.6, 1.35, 5.4], [0.7, 1.15, 0.2], [0.75, 1.3, 4.9], [0.75, 1.15, 0.2]))
shot("Il a traversé", SET("square", *incl(0.6, 0.3, 0.9, 1.5, RO), fountain=False), "GOLDEN", [A("moi", [0.2, 0.3], do="run", yaw=80, face="determined"), A("lea", [-0.25, -0.75], do="run", yaw=80, face="surprised")], X([0.6, 1.35, 5.4], [0.7, 1.15, 0.2], [0.8, 1.3, 4.9], [0.8, 1.15, 0.2]))
shot("Puis la forêt", SET("forest", *incl(0.6, 0.3, 1.0, 1.3, RO), pine=True), "SUNSET", [A("moi", [0.2, 0.3], do="run", yaw=80, face="worried"), A("lea", [-0.25, -0.75], do="run", yaw=80, face="worried")], X([0.6, 1.35, 5.4], [0.7, 1.15, 0.2], [0.85, 1.3, 4.9], [0.85, 1.15, 0.2]), [F("leaves")], [N("heartbeat", "de plus en plus fort")])
shot("Et tout en haut", COL(*tenu(0.5, -1.2, 2.4, RO, 0.9, 1.1)), "SUNSET", [A("moi", [0.1, -1.2], y=0.4, do="hold", face="surprised"), A("lea", [-0.9, -1.3], y=0.4, face="confused")], X([-0.4, 1.4, 3.8], [0, 1.7, -1.2], [-0.3, 1.4, 3.1], fov=48), [], [N("thud", "il s'est arrêté")])
FI = fic(0, -2.0, 0.6, 16)
shot("Il n'y avait rien", COL(*PIERRE, FI), "SUNSET", [], X([1.0, 1.8, 1.6], [0, 0.8, -2.0], [0.7, 1.6, 0.6]), [], [N("ding", "à une pierre")])
shot("Et la ficelle montait", COL(*PIERRE, FI, *[P("cloud", x, z, y_offset=11, size=4) for x, z in ((-1.5, -4), (2.0, -3))]), "SUNSET", [], X([0.6, 1.0, 0.6], [0, 5.2, -2.4], [0.5, 0.9, 0.2], fov=58), [], [N("sting", "dans les nuages")])
shot("J'ai tiré", COL(*PIERRE, *tenu(0, -2.0, 2.0, RO, 1.0, 0.6)), "SUNSET", [A("moi", [-0.95, -1.7], y=0.4, yaw=60, do="reach", face="amazed")], X([-0.2, 1.7, 2.4], [-0.3, 1.7, -1.9], [-0.2, 1.7, 1.8]), [], [N("magic", "un deuxième ballon")])
shot("Exactement comme", COL(*PIERRE, *tenu(0, -2.0, 1.75, RO, 1.0, 0.6), *tenu(-1.15, -1.7, 1.75, RO, 1.0, 1.0)), "SUNSET", [], X([-0.6, 2.1, 3.4], [-0.58, 1.75, -1.9], [-0.6, 2.1, 2.8]), [], [N("ding", "comme le mien")])
shot("Dessus il y avait mon", COL(*bal(0, -1.6, 1.2, RO, 1.5, nom="MOI")), "SUNSET", [], X([0.3, 1.8, 1.6], [0, 1.65, -1.6], [0.1, 1.7, 0.9]), [], [N("sting", "mon nom")])
shot("Alors j'ai retourné", COL(*tenu(0.44, -0.75, 2.2, RO, 0.9, 1.35)), "SUNSET", [A("moi", [0, -1.0], y=0.4, do="hold", face="scared")], X([0.18, 1.9, 3.3], [0.2, 1.7, -1.0], [0.18, 1.85, 2.7]))
shot("Et dessus il y avait un", COL(*bal(0, -1.6, 1.2, RO, 1.5, nom="NOA")), "DARK", [], X([0.3, 1.8, 1.6], [0, 1.65, -1.6], [0.1, 1.7, 0.9]), [F("shake", "un autre nom", dur=0.3, amount=0.03)], [N("sting", "un autre nom")])
shot("Léa a reculé", COL(), "SPOOKY", [A("lea", [0, -1.0], y=0.4, face="scared", do="idle", talk=True)], X([0, 1.7, 1.7], [0, 1.4, -1.0], [0, 1.65, 1.0]), [], [N("heartbeat", "tu es qui")])
shot("Abonne-toi", COL(), "SPOOKY", [A("moi", [0, -1.0], y=0.4, face="shocked", do="scared")], X([0, 1.7, 1.4], [0, 1.45, -1.0], [0, 1.65, 1.0]), [T("PARTIE 2 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, ne lâche jamais ton ballon 🎈 (Partie 1)", ["ballon", "jamais", "lâcher", "Gérard", "troisième", "rouge", "forêt", "vent", "ficelle", "nuages", "deuxième", "nom", "autre", "qui", "Abonne-toi"])
