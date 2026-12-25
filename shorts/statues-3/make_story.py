import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
ST1, ST2 = "#a9a69c", "#97948a"
CAST["fondateur"] = {"skin": ST1, "shirt": ST1, "shirt_detail": "jacket", "shirt2": ST2, "pants": ST2, "hair": {"style": "short", "color": ST2}, "beard": ST2, "mustache": ST2, "hat": {"type": "tophat", "color": ST2}, "scale": 1.35}
CAST["petit"] = {"skin": ST1, "shirt": ST1, "shirt_detail": "hoodie", "pants": ST2, "hair": {"style": "spiky", "color": ST2}, "scale": 0.85}
CAST["ami"] = {"skin": "#f2c79b", "shirt": "#c8a03a", "shirt_detail": "stripes", "shirt2": "#8a5a2a", "pants": "#5a4a3a", "hair": {"style": "spiky", "color": "#c87a3a"}, "scale": 0.85, "freckles": True}
CAST["moi_gris"] = dict(CAST["moi"], skin=ST1)
SN = F("snow"); G = "#eef2f6"
def socle(x, z, w=1.5): return B(x, z, w, 0.8, w, 0, "#8c897f")
STN = lambda *p: dict(type="street", grass=G, road="#dfe4ea", night=True, pieces=list(p))
SQN = lambda *p: dict(type="square", road="#e3e7ec", fountain=False, night=True, pieces=list(p))
SQD = lambda *p: dict(type="square", road="#e3e7ec", fountain=False, pieces=list(p))
def FO(at, do="idle", yaw=0, y=0, **k): return A("fondateur", at, do=do, yaw=yaw, y=y, face="neutral", **k)
POR = R("home", door(0, open=0.9, color="#8a5a3a"), night=True, window_x=4.6)
KID = [0.0, -1.6]
CAST["moi_bras"] = dict(CAST["moi"], hands=ST1, shirt="#6aa0a0")
CAST["moi_pierre"] = dict(CAST["moi"], shirt=ST1, hands=ST1, pants=ST2, shoes=ST2, shirt_detail="plain")
CAST["lea_h"] = dict(CAST["lea"], hat={"type": "beanie", "color": "#e8508a"}, scarf="#ffd84a")
def main(x=0): return [B(x, 0.3, 0.42, 0.42, 0.3, 1.0, ST1), *[B(x - 0.15 + 0.1 * i, 0.32, 0.08, 0.26, 0.16, 1.42, ST1 if i % 2 else ST2) for i in range(4)], B(x + 0.27, 0.32, 0.12, 0.22, 0.16, 1.12, ST2), B(x, 0.3, 0.5, 0.4, 0.38, 0.6, "#2fa4a8")]
def plaque(*t): return [B(0, -1.4, 2.0, 1.5, 1.4, 0, "#8c897f"), B(0, -0.69, 1.7, 1.1, 0.03, 0.2, "#a8a598"), *[TXT(s, 0, -0.66, y, w, h, c, "#c8c5b8") for s, y, w, h, c in t]]
PL1 = plaque(("À MON FILS", 1.0, 1.3, 0.24, "#2a2a2a"), ("PERDU DANS", 0.72, 1.3, 0.2, "#2a2a2a"), ("LA NEIGE", 0.46, 1.0, 0.2, "#2a2a2a"))
PL2 = plaque(("À MON FILS", 1.08, 1.1, 0.17, "#2a2a2a"), ("MOI", 0.68, 1.0, 0.42, "#c8202c"))
shot(0, SQN(*main()), "NIGHT", [], X([0.2, 1.5, 2.2], [0, 1.25, 0.3], [0.1, 1.4, 1.6]), [SN, HOOK("JE DEVIENS UNE STATUE", 86)], [N("sting", gain=0.6)])
shot("Et moi je suis", SQN(), "NIGHT", [A("moi_bras", [0, -0.6], do="hold", face="scared")], C("medium", "moi_bras", yaw=0), [SN], [N("heartbeat", "devenir une")])
shot("D'abord ma main", SQN(), "SPOOKY", [A("moi_bras", [0, -0.6], do="shiver", face="shocked")], C("close", "moi_bras", yaw=0), [SN], [N("thud", "Gris"), N("thud", "Lourd"), N("thud", "Glacé")])
shot("Le socle a besoin", SQN(socle(0.9, -1.8, 1.0)), "NIGHT", [A("ami", [-0.2, -0.7], do="talk", face="sad", talk=True)], X([0.2, 1.6, 1.9], [0.15, 1.25, -0.9], [0.15, 1.55, 1.4], fov=46), [SN], [N("tick", "besoin de quelqu'un")])
shot("Alors on casse", SQN(socle(0, -1.6, 1.0)), "NIGHT", [A("lea_h", [-0.7, -1.0], yaw=60, do="stomp", face="determined", holds={"type": "box", "w": 0.36, "h": 0.2, "d": 0.2, "color": "#8a8e98"}, talk=True)], X([0.5, 1.8, 2.2], [-0.1, 0.9, -1.2], [0.4, 1.7, 1.6], fov=48), [SN], [N("pop", "un marteau")])
shot("Elle a tapé de", SQN(socle(0, -1.4, 1.2)), "NIGHT", [], X([0.6, 1.6, 1.4], [0, 0.6, -1.4], [0.4, 1.4, 0.8]), [SN, F("shake", "toutes ses forces", dur=0.8, amount=0.05), F("dust")], [N("thud", "toutes ses forces"), N("thud", W("toutes ses forces") + 1), N("boing", "une fissure")])
shot("La pierre montait", SQN(), "SPOOKY", [A("moi_pierre", [0, -0.6], face="scared")], C("full", "moi_pierre", yaw=0, dist=0.9), [SN], [N("creak", "La pierre montait")])
shot("Et la grande statue", SQN(), "SPOOKY", [FO([0, -2.6], do="point"), A("moi_pierre", [-0.55, -0.4], yaw=170)], X([0.5, 1.5, 2.6], [0.05, 1.8, -2.2], [0.4, 1.5, 1.9], fov=50), [SN], [N("thud", "avançait toujours"), N("thud", "son doigt pointé")])
shot("Alors Papi a gratté", SQN(socle(0.3, -1.7, 1.4), B(0.3, -1.7, 1.5, 0.12, 1.5, 0.8, "#ffffff")), "NIGHT", [A("papi", [-0.6, -0.9], yaw=60, do="sweep", face="determined")], X([0.6, 1.8, 2.3], [0, 0.95, -1.3], [0.5, 1.7, 1.8], fov=48), [SN, F("dust")], [N("creak", "a gratté")])
shot("Dessous il y avait une", SQN(*PL1), "NIGHT", [], X([0.3, 1.0, 1.9], [0, 0.58, -0.7], [0.1, 0.85, 1.4], fov=44), [SN], [N("sting", "perdu dans la neige", gain=0.7)])
shot("Et en dessous un", SQN(*PL2), "INDOOR_COOL", [], X([0.15, 0.95, 1.4], [0, 0.66, -0.7], [0.05, 0.85, 1.0], fov=44), [SN], [N("heartbeat", "que le mien")])
shot("Là j'ai tout", SQN(), "NIGHT", [A("moi_pierre", [0, -0.6], face="amazed")], C("close", "moi_pierre", yaw=0), [SN], [N("ding", "tout compris")])
shot("Pendant cent ans", SQN(), "NIGHT", [FO([0, -1.6], do="idle")], X([0.3, 1.8, 2.2], [0, 2.0, -1.6], [0.2, 1.8, 1.5], fov=48), [SN], [N("tick", "faire de mal")])
CAST["fils"] = dict(CAST["ami"], shirt="#a84a3a", hat={"type": "cap", "color": "#5a4a3a"}, scarf="#e8e4d8")
shot("Elle cherchait son", dict(type="snow", village=False), "GOLDEN", [A("fils", [0, -0.6], do="wave", face="happy")], C("medium", "fils", yaw=0), [SN, F("tint", color="rgba(255,200,120,0.16)")], [N("chime", "son petit garçon")])
shot("J'ai levé la tête", SQN(), "NIGHT", [A("moi_pierre", [0, -0.6], face="determined")], C("medium", "moi_pierre", yaw=0, angle="high"), [SN], [N("tick", "dans les yeux")])
shot("Ce n'est pas moi", SQN(), "NIGHT", [A("moi_pierre", [0, -0.6], face="sad", talk=True)], C("close", "moi_pierre", yaw=0), [SN], [N("heartbeat", "ne l'oubliera pas")])
shot("La statue s'est", SQN(), "NIGHT", [FO([0, -1.6], do="point", events=[E("elle a baissé", do="idle")])], X([0.3, 1.8, 2.4], [0, 1.9, -1.6], [0.2, 1.8, 1.7], fov=48), [SN], [N("thud", "s'est arrêtée"), N("creak", "baissé son doigt")])
shot("Et une larme", SQN(), "NIGHT", [A("fondateur", [0, -1.6], face="cry", do="idle")], X([0.25, 2.35, 0.7], [0, 2.4, -1.6], [0.15, 2.35, 0.2], fov=44), [SN, F("sparkles")], [N("chime", "sur la pierre")])
shot("Il a arrêté", SQD(), "MORNING", [A("moi", [0, -0.6], do="cheer", face="happy")], C("medium", "moi", yaw=0), [F("sparkles", on="moi"), F("flash", dur=0.4)], [N("magic", "redevenue chaude")])
shot("Depuis quand il", SQD(), "GOLDEN", [A("fondateur", [0.55, -2.0], do="dance", face="happy"), A("petit", [-0.95, -1.4], do="dance", face="happy")], X([0.1, 1.7, 4.2], [0, 1.6, -1.8], [0, 1.7, 3.4], fov=50), [SN, F("confetti")], [N("chime", "Elles dansent")])
shot("Et maintenant on", SQD(), "GOLDEN", [A("moi", [-0.8, -0.5], do="nod", face="laugh"), A("lea_h", [0.0, -0.3], do="clap", face="happy"), A("papi", [0.8, -0.8], do="laugh", face="laugh")], C("medium", [0, -0.5], yaw=0, dist=1.7), [SN], [N("ding", "de regarder")])
shot("Abonne-toi", SQD(), "GOLDEN", [A("moi", [-0.42, -0.4], do="wave", face="happy"), A("lea_h", [0.42, -0.4], do="wave", face="happy")], C("medium", [0, -0.4], yaw=0, dist=1.25), [SN, T("FIN", "Abonne-toi", size=150)], [N("pop", "Abonne-toi")])
end("Ici, quand il neige, les statues bougent ❄️ (Partie 3)", ["neige", "statues", "main", "bras", "socle", "marteau", "Rien", "pierre", "statue", "doigt", "Papi", "fils", "prénom", "mien", "compris", "garçon", "yeux", "larme", "chaude", "dansent", "regarder", "Abonne-toi"])
