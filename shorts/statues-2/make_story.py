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
shot(0, STN(), "NIGHT", [A("moi", [-0.1, 0.3], face="shocked", events=[{"t": 1.3, "do": "scared"}]), FO([0.35, -1.5], do="point")], X([0, 1.7, 3.0], [0.05, 1.65, -0.8], [0, 1.65, 2.4], fov=46), [SN, HOOK("ELLE EST LÀ", 130, 0.08)], [N("sting", gain=0.6)])
shot("Et cette nuit", R("home", door(0, color="#8a5a3a"), night=True, window_x=4.6), "NIGHT", [A("moi", [0, -1.6], yaw=180)], X([0.7, 1.7, 1.6], [0, 1.2, -4.0], [0.5, 1.6, 0.8]), [F("shake", "a frappé", dur=0.4, amount=0.04)], [N("thud", "a frappé"), N("thud", "à ma porte")])
shot("Avec mon nom", STN(socle(0, -1.0), TXT("MOI", 0, -0.23, 0.4, 0.9, 0.4, "#2a2a2a", stroke="#c8ccd4")), "NIGHT", [FO([0, -1.0], y=0.8, do="point")], X([0.4, 1.3, 3.0], [0, 0.3, -0.6], [0.2, 1.1, 2.2]), [SN], [N("heartbeat", "son socle")])
shot("J'aurais dû me cacher", POR, "NIGHT", [A("moi", [0, -2.4], face="determined", do="idle")], C("medium", "moi", yaw=0), [SN], [N("creak", "j'ai ouvert")])
shot("La statue n'a pas", STN(), "NIGHT", [FO([0, -1.0], do="point")], X([0.4, 1.9, 2.4], [0, 1.9, -1.0], [0.2, 1.95, 1.6]), [SN])
shot("Quand on les regarde", STN(), "NIGHT", [A("moi", [0, 0.4], face="amazed", do="think")], C("extreme", "moi", yaw=0, angle="straight"), [SN, T("REGARDE-LA", "Quand on les", size=110)], [N("ding", "ne peuvent plus")])
shot("Alors j'ai fermé", STN(), "NIGHT", [A("moi", [0, 0.4], face="sleepy")], C("close", "moi", yaw=0), [SN, F("shake", "la pierre frotter", dur=0.6, amount=0.02)], [N("creak", "la pierre frotter")])
shot("Et quand je les ai", STN(), "NIGHT", [FO([0, -1.0], do="point", yaw=65)], X([0.2, 1.9, 2.8], [0.2, 1.8, -1.0], [0.1, 1.9, 2.2]), [SN], [N("sting", "montrait la place")])
shot("Je l'ai suivie", STN(), "NIGHT", [FO([0.62, -1.2], yaw=80), A("moi", [-0.62, 0.0], yaw=50, face="determined")], X([0, 1.8, 4.4], [0, 1.3, -0.6], [0.1, 1.8, 3.8]), [SN], [N("thud", "Un pas")])
shot("Je ferme les yeux", STN(), "NIGHT", [FO([0.7, -1.8], yaw=80), A("moi", [-0.38, 0.0], yaw=15, face="sleepy")], X([0, 1.7, 3.7], [0, 1.35, -0.6], [0, 1.7, 3.2]), [SN], [N("thud", "Un autre pas")])
shot("Elle s'est arrêtée", SQN(socle(*KID, 1.0)), "NIGHT", [A("petit", KID, y=0.8, face="sad"), FO([-1.6, -1.3], yaw=80, do="point")], X([0.3, 2.1, 5.4], [-0.35, 1.5, -1.4], [0.2, 2.0, 4.7]), [SN], [N("thud", "Elle s'est arrêtée")])
shot("Le meilleur ami de Papi", SQN(socle(*KID, 1.0)), "NIGHT", [A("petit", KID, y=0.8, face="sad")], X([0.2, 2.1, 0.9], [0, 1.9, -1.6], [0.1, 2.1, 0.4]), [SN], [N("heartbeat", "ami de Papi")])
shot("J'ai couru réveiller", STN(), "NIGHT", [A("moi", [-2.6, 0.5], to=[2.6, 0.5], speed=4.2, do="run", face="worried")], C("full", "moi", move="creep"), [SN])
shot("Il est venu", STN(B(-0.14, 0.32, 0.22, 0.12, 0.4, 0.02, "#d86a8a"), B(0.14, 0.32, 0.22, 0.12, 0.4, 0.02, "#d86a8a")), "NIGHT", [A("papi", [0, 0.15], do="shiver", face="worried")], C("full", "papi", yaw=0), [SN], [N("pop", "en pantoufles")])
shot("Il a posé sa main", SQN(socle(0.35, -1.6, 1.0)), "NIGHT", [A("petit", [0.35, -1.6], y=0.25, face="sad"), A("papi", [-0.42, -1.2], yaw=50, do="reach", face="sad")], X([-0.05, 1.9, 2.5], [0, 1.4, -1.3], [0, 1.85, 2.0]), [SN], [N("tick", "la joue")])
shot("Pardon Je n'ai jamais", SQN(), "NIGHT", [A("papi", [0, -0.6], face="cry", talk=True)], C("close", "papi", yaw=0), [SN], [N("heartbeat", "te regarder")])
FISS = [B(dx, KID[1] + 0.33, 0.03, h, 0.02, 0.8 + y, "#ffd884", glow=0.9) for dx, y, h in ((-0.12, 0.75, 0.3), (0.05, 0.55, 0.32), (0.16, 0.85, 0.22), (-0.03, 0.95, 0.2))]
shot("Sa larme est tombée", SQN(socle(*KID, 1.0), *FISS), "NIGHT", [A("petit", KID, y=0.8, face="sad")], X([0.1, 2.0, 0.8], [0, 1.75, -1.6], [0.05, 2.0, 0.2]), [SN, F("shake", "a craqué", dur=0.4, amount=0.05), F("flash", "a craqué", dur=0.25)], [N("tick", "Sa larme"), N("thud", "a craqué")])
shot("Dessous il y avait", SQN(socle(*KID, 1.0)), "GOLDEN", [A("ami", KID, y=0.8, face="surprised", do="look_around")], X([0.2, 2.1, 1.3], [0, 1.65, -1.6], [0.1, 2.0, 0.8]), [SN, F("sparkles")], [N("magic", "un vrai petit garçon")])
shot("Tu en as mis", SQN(), "GOLDEN", [A("ami", [-0.5, -0.6], yaw=30, do="hands_hips", face="smug", talk=True), A("papi", [0.55, -0.7], yaw=-30, face="love")], C("medium", [0, -0.65], yaw=0, dist=1.35), [SN], [N("boing", "du temps")])
shot("On a ri", SQN(), "GOLDEN", [A("papi", [0.5, -0.7], do="laugh", face="laugh"), A("ami", [-0.4, -0.5], do="cheer", face="happy"), A("moi", [-1.2, -0.4], do="cheer", face="happy")], C("full", [-0.3, -0.5], yaw=0, dist=1.15), [SN, F("hearts")], [N("chime", "On a ri")])
shot("Et puis le petit", SQN(socle(0.7, -1.6, 1.0)), "NIGHT", [A("ami", [-0.4, -0.5], yaw=120, face="worried")], X([-0.2, 1.7, 2.4], [0.2, 0.9, -1.2], [-0.1, 1.6, 1.7]), [SN], [N("sting", "arrêté de rire")])
shot("Un socle ne reste", SQN(socle(0, -1.4, 1.0)), "SPOOKY", [], X([0.6, 1.7, 1.6], [0, 0.7, -1.4], [0.4, 1.5, 0.8]), [SN], [N("thud", "jamais vide")])
shot("Il a déjà choisi", SQN(), "SPOOKY", [A("ami", [0, -0.5], face="scared", talk=True)], C("close", "ami", yaw=0), [SN], [N("heartbeat", "le suivant")])
shot("J'ai voulu demander", SQN(), "SPOOKY", [A("moi", [0, -0.4], do="shiver", face="worried")], C("medium", "moi", yaw=0), [SN], [N("tick", "étaient froids")])
shot("J'ai regardé ma main", SQN(), "SPOOKY", [A("moi_gris", [0, -0.6], do="hold_up", face="shocked")] if False else [A("moi", [0, -0.6], do="idle", face="shocked")], X([0, 1.65, 1.9], [0, 1.2, -0.6], [0, 1.6, 1.5]), [SN], [N("heartbeat", "ma main")])
MAIN = [B(0, 0.3, 0.42, 0.42, 0.3, 1.0, ST1), *[B(-0.15 + 0.1 * i, 0.32, 0.08, 0.26, 0.16, 1.42, ST1 if i % 2 else ST2) for i in range(4)], B(0.27, 0.32, 0.12, 0.22, 0.16, 1.12, ST2), B(0, 0.3, 0.5, 0.4, 0.38, 0.6, "#2fa4a8"), *[B(dx, 0.46, 0.02, h, 0.01, y, "#5a5850") for dx, y, h in ((-0.08, 1.05, 0.2), (0.06, 1.15, 0.22), (0.13, 1.02, 0.1))]]
shot("Elle était grise", SQN(*MAIN), "SPOOKY", [], X([0.2, 1.5, 2.2], [0, 1.2, 0.3], [0.1, 1.4, 1.7]), [SN, F("shake", dur=0.3, amount=0.03)], [N("sting", "Elle était grise")])
shot("Abonne-toi", SQN(), "SPOOKY", [A("moi_gris", [0, -0.4], do="scared", face="shocked")], C("close", "moi_gris", yaw=0), [SN, T("PARTIE 3 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, quand il neige, les statues bougent ❄️ (Partie 2)", ["neige", "statues", "statue", "socle", "nom", "yeux", "pas", "Papi", "pierre", "craqué", "garçon", "vide", "suivant", "grise", "Abonne-toi"])
