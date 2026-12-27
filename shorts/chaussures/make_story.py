import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
ROUGE = "#d8323c"
for k in ("moi",): CAST[k] = dict(CAST[k], shoes=ROUGE)
CAST["boul_pyj"] = dict(CAST["boulanger"], shirt="#8ab0e0", shirt_detail="stripes", shirt2="#f4f4f8", pants="#8ab0e0", hat={"type": "beanie", "color": "#8ab0e0"})
CAST["lea_plage"] = dict(CAST["lea"], hat={"type": "straw"}, shoes="#e8c547")
CAST["dentiste"] = {"skin": "#c68a5a", "shirt": "#f4f8ff", "shirt_detail": "buttons", "shirt2": "#4ab0a0", "pants": "#4ab0a0", "hair": {"style": "side", "color": "#2a1a10"}, "glasses": True}
CAST["dame"] = {"skin": "#f2c79b", "shirt": "#5a8a5a", "shirt_detail": "apron", "shirt2": "#f4e8d0", "pants": "#4a3a2a", "hair": {"style": "bun", "color": "#5a3820"}}
CAST["homme"] = {"skin": "#e0b088", "shirt": "#8a4a2a", "shirt_detail": "vest", "shirt2": "#5a3a22", "pants": "#3a3a4a", "hair": {"style": "short", "color": "#3a2414"}, "beard": "#3a2414"}
SAL = R("home")
def soulier(x, c=ROUGE, boue=False, y=0.95, z=-1.0):
    p = [B(x, z, 0.46, 0.1, 0.96, y, "#f4f0e6"), B(x, z - 0.26, 0.44, 0.42, 0.42, y + 0.1, c), B(x, z + 0.24, 0.44, 0.22, 0.46, y + 0.1, c), *[B(x, z + 0.06 + 0.13 * i, 0.3, 0.03, 0.05, y + 0.32, "#ffffff") for i in range(3)], B(x, z - 0.26, 0.32, 0.03, 0.3, y + 0.51, "#2a1010")]
    if boue: p += [B(x, z, 0.5, 0.13, 1.0, y - 0.01, "#5a3a1e"), B(x - 0.12, z + 0.36, 0.24, 0.16, 0.26, y + 0.1, "#6a4626"), B(x + 0.14, z - 0.2, 0.2, 0.2, 0.44, y + 0.1, "#5a3a1e"), B(x + 0.05, z + 0.62, 0.22, 0.05, 0.18, y, "#6a4626")]
    return p
def paire(boue=False, *p, **k): return R("home", P("table", 0, -1.0, w=1.9, d=1.3), *soulier(-0.36, boue=boue), *soulier(0.36, boue=boue), *p, bare=True, **k)
PIED = X([0.6, 2.3, 1.2], [0, 1.15, -1.0], [0.3, 2.1, 0.6], fov=42)
CORDE = "#d8b878"
LITC = R("home", P("bed", 0, -3.4), *soulier(-0.3, y=0.02, z=-1.6), *soulier(0.3, y=0.02, z=-1.6), B(0, -1.62, 1.12, 0.07, 0.12, 0.22, CORDE), B(0, -1.95, 0.08, 0.07, 0.6, 0.3, CORDE), B(0, -2.18, 1.5, 0.1, 0.1, 0.3, CORDE), B(0, -1.55, 0.18, 0.16, 0.16, 0.26, CORDE), bare=True, night=True, wall="#7a8ac0")
CH = R("home", P("bed", 0, -2.8), P("shelf", -2.8, -4.2), bare=True, night=True, wall="#7a8ac0")
def rue(*p, **k): return dict(type="street", pieces=list(p), **k)
def bus(x, z): return [B(x, z, 4.6, 2.3, 1.9, 0.3, "#2a6ab8"), B(x, z + 0.97, 4.62, 0.14, 0.04, 0.95, "#e8c547"), *[B(x + dx, z + 0.97, 0.85, 0.8, 0.05, 1.35, "#cfe8ff") for dx in (-1.6, -0.55, 0.55, 1.6)], *[B(x + dx, z + 0.9, 0.7, 0.7, 0.3, 0, "#1a1a20") for dx in (-1.5, 1.5)]]
def pas(l): return [B(x, z, 0.12, 0.02, 0.26, 0.012, "#1e120a") for x, z in l]
BOUE = [B(0, -2, 5, 0.012, 7, 0.004, "#5a4028")]
UN = [(-0.55 + (0.1 if i % 2 else -0.1), 0.6 - 0.42 * i) for i in range(12)]
DEUX = UN + [(0.55 + (0.1 if i % 2 else -0.1), 0.5 - 0.42 * i) for i in range(12)]
def maison(o=0.0, *p): # la petite maison dans la clairière
    return dict(type="forest", night=True, pieces=[B(0, -5.0, 4.4, 2.6, 2.6, 0, "#a8704a", texture="planks"), B(0, -5.0, 5.0, 0.4, 3.2, 2.6, "#5a2e24"), B(0, -5.0, 3.6, 0.4, 2.2, 3.0, "#5a2e24"), B(0, -5.0, 2.0, 0.4, 1.2, 3.4, "#5a2e24"), B(1.3, -4.8, 0.5, 1.2, 0.5, 3.2, "#6a4a3a"), P("door", 0, -3.66, color="#6a3a22", scale=0.85, open=o, glow="#ffd070"), *[B(sx * 1.45, -3.68, 0.8, 0.8, 0.06, 1.1, "#ffd070", glow=0.8) for sx in (-1, 1)], *p])
def table(*p): return R("home", P("table", 0, -2.3, w=2.2, d=1.0), P("chair", -0.45, -1.35, rot=180), P("chair", 0.45, -1.35, rot=180), *[q for x, z in ((-0.7, -2.5), (0.7, -2.5), (-0.45, -2.0), (0.45, -2.0)) for q in (B(x, z, 0.34, 0.04, 0.3, 0.96, "#f4f4f8"), B(x, z, 0.2, 0.06, 0.18, 1.0, "#d8904a"))], *p, bare=True, night=True, wall="#d8a868")
FEN = [B(0, 0.35, 3.0, 1.0, 0.12, 0.0, "#4a2e1c"), B(0, 0.35, 0.06, 2.4, 0.1, 1.0, "#6a4630"), *[B(sx * 1.05, 0.35, 0.9, 3.4, 0.12, 0, "#4a2e1c") for sx in (-1, 1)], B(0, 0.35, 3.0, 0.8, 0.12, 2.35, "#4a2e1c")]
shot(0, rue(), "DAY_SUN", [A("moi", [-1.1, 0], to=[1.1, 0], speed=0.75, face="scared")], X([-0.2, 0.95, 3.0], [-0.75, 0.95, 0], [1.0, 0.95, 2.8], [0.75, 0.95, 0], fov=50), [HOOK("ELLES DÉCIDENT", 118)], [N("tick", gain=0.6), N("tick", 3), N("tick", 6)])
shot("Et elles t'emmènent", rue(), "DAY_SUN", [A("moi", [-1.8, 0], to=[1.8, 0], speed=3.0, do="run", face="shocked")], C("full", "moi", yaw=0, dist=1.05), [F("dust", on="moi")], [N("boing", "tu ne veux pas")])
shot("Le boulanger voulait", rue(night=True), "NIGHT", [A("boul_pyj", [-0.9, 0], to=[0.9, 0], speed=0.9, face="sleepy")], C("full", "boul_pyj", yaw=0), [], [N("tick", "voulait dormir")])
shot("En pyjama", R("bakery"), "INDOOR_WARM", [A("boul_pyj", [0.5, -1.4], do="shrug", face="embarrassed")], C("medium", "boul_pyj", yaw=0), [], [N("boing", "En pyjama")])
shot("Léa voulait aller", dict(type="beach"), "DAY_SUN", [A("lea_plage", [0, 0], do="cheer", face="happy", holds="ball")], C("medium", "lea_plage", yaw=0, aim_y=0.5, dist=1.25), [], [N("pop", "à la plage")])
DENT = R("lab", B(0, -4.15, 2.6, 0.7, 0.08, 2.5, "#4ab0a0"), TXT("DENTISTE", 0, -4.08, 2.85, 2.3, 0.5, "#ffffff"), B(1.3, -2.8, 0.6, 1.0, 0.5, 0, "#d8e4ea"), bare=True)
shot("Ses chaussures l'ont emmenée", DENT, "INDOOR_COOL", [A("lea_plage", [-0.5, -1.6], face="shocked", do="scared"), A("dentiste", [0.6, -2.2], face="happy", do="wave")], C("medium", [0, -1.9], yaw=0, dist=1.5), [], [N("sting", "chez le dentiste", gain=0.7)])
shot("Et Mamie Rose a", rue(*bus(1.6, -2.6)), "DAY_SUN", [A("mamie", [-0.5, 0.2], yaw=40, do="wave", face="worried")], C("full", [0, 0], yaw=0, dist=1.15), [], [N("pop", "son bus")])
shot(W("Ses chaussures ont", W("Et Mamie Rose a")), rue(), "DAY_SUN", [A("mamie", [0, 0], do="hands_hips", face="angry")], C("medium", "mamie", yaw=0, angle="high"), [], [N("thud", "de courir")])
st, cm = letter(["LE BUS", "N'EST JAMAIS", "ARRIVÉ"], paper="#e8e4d8")
shot("Le soir on a", st, "INDOOR_COOL", [], cm, [], [N("sting", "jamais arrivé")])
shot("Une seule règle", LITC, "NIGHT", [], X([0.6, 1.8, 0.9], [0, 0.35, -1.9], [0.3, 1.5, 0.2], fov=44), [T("ATTACHÉES !", "on attache", size=120)], [N("click", "on attache")])
shot("Moi les miennes", rue(), "DAY_SUN", [A("moi", [0, 0], do="hands_hips", face="proud")], C("full", "moi", yaw=0, dist=0.9), [], [N("ding", "sont sages")])
shot("Elles vont à l'école", rue(P("sign", 1.3, -0.8, text="ÉCOLE")), "MORNING", [A("moi", [-1.0, 0], to=[0.5, 0], speed=0.6, face="smile")], C("full", [0, 0], yaw=0), [], [N("tick", "Elles rentrent")])
shot("Mais depuis une semaine", paire(True, wall="#c8c0d8"), "MORNING", [], PIED, [], [N("sting", "pleines de boue")])
shot("Alors hier soir", CH, "NIGHT", [A("moi", [0, -1.2], do="think", face="determined")], C("medium", "moi", yaw=0), [], [N("tick", "pas attachées")])
shot("Et à minuit", paire(night=True, wall="#7a8ac0"), "NIGHT", [], X([0.4, 2.2, 0.9], [0, 1.15, -1.0], [0.2, 2.0, 0.4], fov=42), [T("00:00", "à minuit", size=150)], [N("bell", "à minuit", gain=0.6)])
shot("Elles ont traversé la ville", rue(night=True), "NIGHT", [A("moi", [-1.6, 0], to=[1.6, 0], speed=1.3, face="worried")], C("full", "moi", yaw=0, dist=1.05), [], [N("tick", "la ville")])
FOR = dict(type="forest", night=True)
shot("Elles ont traversé la forêt", FOR, "NIGHT", [A("moi", [-1.6, 0], to=[1.6, 0], speed=1.3, face="scared")], C("full", "moi", yaw=0, dist=1.15), [F("fireflies")], [N("creak", "la forêt")])
shot("Sans jamais hésiter", FOR, "NIGHT", [A("moi", [-0.55, 0], to=[1.2, 0], speed=1.1)], X([0, 0.5, 1.9], [0, 0.35, 0], [0.4, 0.5, 1.6], [0.3, 0.35, 0], fov=46), [], [N("tick", "hésiter")])
shot("Comme si elles", FOR, "DARK", [A("moi", [0, 0], face="worried", do="idle")], C("close", "moi", yaw=0), [], [N("heartbeat", "par cœur")])
shot("Et elles se sont", maison(), "NIGHT", [A("moi", [-0.5, -0.4], yaw=180, do="idle")], X([0.7, 1.9, 4.2], [0, 1.5, -4.0], [0.5, 1.8, 3.2], fov=52), [], [N("thud", "arrêtées"), N("chime", "de la lumière")])
DEDANS = [A("homme", [-0.75, -3.1], face="sad"), A("dame", [0.75, -3.1], face="sad")]
shot("Par la fenêtre", table(*FEN), "INDOOR_WARM", DEDANS, X([0.3, 1.75, 2.6], [0, 1.4, -2.5], [0.2, 1.75, 2.1], fov=46), [], [N("tick", "Une maman")])
shot("Et deux chaises", table(), "INDOOR_COOL", [], X([0.9, 2.2, 0.9], [0, 0.85, -1.7], [0.5, 2.0, 0.3], fov=48), [T("2", "deux chaises", size=190)], [N("heartbeat", "chaises vides")])
shot("Et au mur il", dict(type="room", style="home", furnish=False, wall="#d8a868", pieces=pframe()), "INDOOR_WARM", [A("moi", [0, -1.8], face="smile")], PCAM, [], [N("sting", "ma photo")])
shot("La porte s'est", maison(0.75), "NIGHT", [A("dame", [0.1, -3.0], face="surprised")], X([-0.3, 1.7, 1.4], [0.1, 1.4, -3.2], [-0.2, 1.65, 0.4], fov=48), [], [N("creak", "ouverte")])
shot("La dame a regardé", maison(0.75), "NIGHT", [A("dame", [0, -2.8], face="shocked", events=[E("Et elle s'est mise", face="cry")])], C("close", "dame", yaw=0), [], [N("heartbeat", "à pleurer")])
shot("Vous êtes enfin", maison(0.75), "NIGHT", [A("dame", [0, -2.8], do="reach", face="cry", talk=True)], C("medium", "dame", yaw=0), [], [N("thud", W("Tous les deux", W("Vous êtes enfin")))])
shot(W("Tous les deux", W("Vous êtes enfin") + 6), FOR, "DARK", [A("moi", [0, 0], do="shrug", face="confused", talk=True, events=[E("Je suis venu", face="worried")])], C("close", "moi", yaw=0), [], [N("tick", "tout seul")])
shot("Alors je me suis", FOR, "NIGHT", [A("moi", [0, 0], yaw=180, do="look_around")], C("medium", "moi", yaw=0), [], [N("heartbeat", "retourné")])
shot("Dans la boue il", dict(type="forest", night=True, pieces=BOUE + pas(UN), flowers=False), "INDOOR_COOL", [], X([-0.2, 2.2, 1.8], [-0.4, 0, -1.4], [-0.3, 1.9, 1.0], fov=50), [], [N("tick", "de pas")])
shot("Et juste à côté", dict(type="forest", night=True, pieces=BOUE + pas(DEUX), flowers=False), "INDOOR_COOL", [], X([0, 2.2, 1.6], [0, 0, -1.4], [0, 1.8, 0.9], fov=54), [], [N("sting", "d'autres")])
shot("Abonne-toi", FOR, "SPOOKY", [A("moi", [0, 0], do="scared", face="scared")], C("close", "moi", yaw=0), [T("PARTIE 2 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, tes chaussures décident où tu vas 👟 (Partie 1)", ["chaussures", "aller", "pyjama", "plage", "dentiste", "bus", "jamais", "règle", "attache", "sages", "boue", "minuit", "forêt", "cœur", "lumière", "vides", "photo", "pleurer", "deux", "seul", "traces", "d'autres", "Abonne-toi"])
