import sys, copy, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
STONE = "#a9a69c"; STONE2 = "#97948a"
CAST["fondateur"] = {"skin": STONE, "shirt": STONE, "shirt_detail": "jacket", "shirt2": STONE2, "pants": STONE2, "hair": {"style": "short", "color": STONE2},
                     "beard": STONE2, "mustache": STONE2, "hat": {"type": "tophat", "color": STONE2}, "scale": 1.35}
CAST["petit"] = {"skin": STONE, "shirt": STONE, "shirt_detail": "hoodie", "pants": STONE2, "hair": {"style": "spiky", "color": STONE2}, "scale": 0.85}
S = []
def shot(w, **k): S.append(dict(w=w, **k))
SNOWG = "#eef2f6"
def plinth(x, z, w=1.5): return dict(type="box", at=[x, z], w=w, h=0.8, d=w, y=0, color="#8c897f")
ST_D = dict(type="street", grass=SNOWG, road="#dfe4ea")
ST_N = dict(type="street", grass=SNOWG, road="#dfe4ea", night=True)
SQ = dict(type="square", road="#e3e7ec", fountain=False, pieces=[plinth(0, -3)])
SQ_EMPTY = SQ
SQ_KID = dict(type="square", road="#e3e7ec", fountain=False, pieces=[plinth(0, -3), plinth(2.4, -3, 1.0)])
ST_MAIL = dict(ST_D, pieces=[dict(type="mailbox", at=[1.0, -5.2], rot=70)])
HOME_N = room("home", night=True)
HOME_D = room("home", night=True, pieces=[dict(type="door", at=[0.4, -4.3], w=1.2, h=2.3)])
ST_DOOR = dict(ST_N, pieces=[plinth(0, -1.0)])
SNOW = {"type": "snow"}
STATUE = lambda pos, y=0.8, do="point_up", face_to=[0, 6], **k: A("fondateur", pos, y=y, do=do, face="neutral", face_to=face_to, **k)
# accroche
shot(0, set=ST_N, look="NIGHT", actors=[STATUE([0, -1.0], y=0, do="point", face_to=[0, 6])], cam={"from": [0.5, 2.3, 1.8], "to": [0, 2.3, -1.0], "fov": 40, "end": {"from": [0.4, 2.3, 1.2], "to": [0, 2.3, -1.0], "fov": 38}},
     fx=[SNOW, {"type": "title", "t": 0, "dur": 2.4, "text": "NE REGARDE PAS", "y": 0.16, "size": 120}], sfx=[{"w": 0, "kind": "sting", "gain": 0.7}])
shot(W("les statues bougent"), set=SQ, look="MORNING", actors=[STATUE([0, -3])], cam={"size": "wide", "on": [0, -3], "move": "push_in"}, fx=[SNOW])
shot(W("Pas beaucoup"), set=ST_D, look="MORNING", actors=[A("fondateur", [-0.6, -0.5], to=[0.4, -0.5], speed=0.5, face="neutral", face_to=[0, 6])],
     cam={"size": "full", "on": "fondateur", "move": "static"}, fx=[SNOW], sfx=[{"w": W("Un seul pas"), "kind": "thud"}])
shot(W("Tant que la neige tombe"), set=ST_D, look="MORNING", actors=[A("fondateur", [-2.5, -1.0], to=[1.5, -1.0], speed=0.6, face="neutral")],
     cam={"size": "wide", "on": [0, -1], "move": "pan_right"}, fx=[SNOW], sfx=[{"w": W("elles avancent"), "kind": "thud"}])
shot(W("Personne ne sait où"), set=ST_D, look="MORNING", crowd={"n": 10, "w": 8, "d": 3, "at": [0, -1], "do": ["walk"], "face": ["worried"], "kids": "mixed", "yaw": 90},
     cam={"size": "wide", "on": [0, -1], "move": "creep"}, fx=[SNOW])
shot(W("Et il y a une règle"), set=ST_D, look="MORNING", actors=[A("moi", [0, 0], face="scared", face_to=[3, 0])], cam={"size": "close", "on": "moi", "move": "push_in"},
     fx=[SNOW, {"type": "title", "w": W("on ne regarde jamais"), "text": "NE LA REGARDE JAMAIS", "y": 0.16, "size": 90}], sfx=[{"w": W("on ne regarde jamais"), "kind": "sting"}])
shot(W("Sur la place il y a"), set=SQ, look="OVERCAST", actors=[STATUE([0, -3])], cam={"from": [3.5, 2.6, 3.0], "to": [0, 2.4, -3], "fov": 50, "end": {"from": [2.5, 2.6, 2.4], "to": [0, 2.4, -3], "fov": 48}})
shot(W("Avec son grand chapeau"), set=SQ, look="OVERCAST", actors=[STATUE([0, -3])], cam={"from": [0.3, 1.9, -0.4], "to": [0, 3.1, -3], "fov": 42, "end": {"from": [0.2, 1.9, -1.0], "to": [0, 3.1, -3], "fov": 40}})
shot(W("En cent ans"), set=SQ, look="OVERCAST", actors=[STATUE([0, -3])], cam={"size": "establishing", "on": [0, -3], "move": "crane_up"},
     fx=[{"type": "title", "w": W("Trois fois"), "text": "3 TOURS", "y": 0.16, "size": 150}], sfx=[{"w": W("Trois fois"), "kind": "tick"}])
shot(W("Le boulanger dit"), set=room("bakery"), look="INDOOR_WARM", actors=[A("boulanger", [0, -1.0], do="talk", face="smug", talk=True)], cam={"size": "close", "on": "boulanger", "move": "push_in"})
shot(W("Mamie Rose dit"), set=room("home"), look="INDOOR_WARM", actors=[A("mamie", [0, -1.0], do="talk", face="smile", talk=True, events=[{"w": W("c'est tout"), "do": "shrug"}])],
     cam={"size": "close", "on": "mamie", "move": "push_in"})
shot(W("Moi j'avais toujours"), set=ST_D, look="OVERCAST", actors=[A("moi", [0, 0], do="laugh", face="laugh")], cam={"size": "medium", "on": "moi", "move": "push_in"})
shot(W("Jusqu'à ce matin"), set=ST_D, look="MORNING", actors=[A("moi", [0, 0], face="worried")], cam={"size": "close", "on": "moi", "move": "push_in"}, fx=[SNOW],
     sfx=[{"w": W("Jusqu'à ce matin"), "kind": "sting", "gain": 0.6}])
shot(W("Ce matin il a neigé"), set=ST_D, look="MORNING", cam={"size": "establishing", "on": [0, -2], "move": "crane_up"}, fx=[SNOW])
shot(W("Et la statue n'était plus"), set=SQ_EMPTY, look="MORNING", actors=[A("moi", [1.6, 1.4], face="shocked", face_to=[0, -3])],
     cam={"from": [-2.5, 1.6, 4.5], "to": [0.4, 0.9, -3], "fov": 48, "end": {"from": [-2.0, 1.6, 3.4], "to": [0.4, 0.9, -3], "fov": 44}}, fx=[SNOW], sfx=[{"w": W("n'était plus sur la place"), "kind": "sting"}])
shot(W("Elle était au milieu"), set=ST_D, look="MORNING", actors=[STATUE([0, 0], y=0, do="idle")], cam={"size": "wide", "on": [0, 0], "move": "push_in"}, fx=[SNOW],
     sfx=[{"w": W("Dans notre rue"), "kind": "heartbeat"}])
shot(W("Et son doigt ne montrait plus"), set=ST_D, look="MORNING", actors=[STATUE([0, 2.0], y=0, do="point", face_to=[0, -11])],
     cam={"from": [0.9, 1.5, -4.5], "to": [0, 2.0, 2.0], "fov": 46, "end": {"from": [0.7, 1.5, -3.2], "to": [0, 2.1, 2.0], "fov": 42}}, fx=[SNOW],
     sfx=[{"w": W("Il montrait notre maison"), "kind": "sting"}])
shot(W("Maman a fermé tous les volets"), set=room("home"), look="INDOOR_COOL", actors=[A("maman", [2.6, -3.6], face="worried", face_to=[2.6, -4.5], do="reach",
     events=[{"w": W("Ne t'approche pas"), "face_to": [0, 3], "do": "talk", "talk": True, "face": "scared"}])],
     cam={"size": "medium", "on": "maman", "move": "push_in"}, sfx=[{"w": W("fermé tous les volets"), "kind": "thud"}])
shot(W("À l'école Léa"), set=room("school"), look="INDOOR_WARM", actors=[A("lea", [0, -1.0], do="talk", face="worried", talk=True)], cam={"size": "close", "on": "lea", "move": "push_in"})
shot(W("Elle avait traversé les jardins"), set=ST_MAIL, look="MORNING", actors=[A("maire", [-0.6, -4.2], face="angry", face_to=[1.0, -5.2], do="facepalm")],
     cam={"size": "full", "on": "maire", "move": "push_in"}, fx=[SNOW], sfx=[{"w": W("Elle avait écrasé"), "kind": "boing"}])
shot(W("Comme si elle était pressée"), set=room("school"), look="INDOOR_COOL", actors=[A("lea", [0, -1.0], face="scared")], cam={"size": "close", "on": "lea", "move": "push_in"})
# Papi
shot(W("Le soir Papi"), set=HOME_N, look="INDOOR_WARM", actors=[A("papi", [0, -1.0], face="sad", face_to=[0, 3])], cam={"size": "medium", "on": "papi", "move": "push_in"})
shot(W("Puis il m'a pris à part"), set=HOME_N, look="INDOOR_WARM", actors=[A("papi", [0, -1.0], do="talk", face="worried", talk=True)], cam={"size": "close", "on": "papi", "move": "push_in"})
shot(W("Et qu'est-ce qui s'est passé"), set=HOME_N, look="INDOOR_WARM", actors=[A("moi", [0, -1.0], do="talk", face="worried", talk=True)], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(W("Papi a regardé ses mains"), set=HOME_N, look="INDOOR_COOL", actors=[A("papi", [0, -1.0], face="sad", do="talk", talk=True)], cam={"size": "close", "on": "papi", "move": "push_in"})
shot(W("Et sur la place il y avait"), set=SQ_KID, look="SUNSET", actors=[STATUE([0, -3]), A("petit", [2.4, -3], y=0.8, face="sad", face_to=[0, 6])],
     cam={"from": [3.4, 1.4, 1.2], "to": [2.0, 1.4, -3], "fov": 44, "end": {"from": [3.0, 1.4, 0.0], "to": [2.3, 1.5, -3], "fov": 38}}, fx=[SNOW],
     sfx=[{"w": W("Un petit garçon"), "kind": "sting"}])
shot(W("J'ai eu froid partout"), set=HOME_N, look="INDOOR_COOL", actors=[A("moi", [0, -1.0], do="shiver", face="scared")], cam={"size": "close", "on": "moi", "move": "push_in"})
# la nuit
shot(W("La nuit la neige est retombée"), set=ST_N, look="NIGHT", cam={"size": "establishing", "on": [0, -2], "move": "crane_up"}, fx=[{"type": "blizzard"}])
shot(W("Dans la rue j'ai entendu"), set=ST_N, look="NIGHT", actors=[A("fondateur", [-3, 0.5], to=[1.5, 0.5], speed=0.5, face="neutral")],
     cam={"size": "full", "on": "fondateur", "angle": "low", "move": "creep"}, fx=[SNOW],
     sfx=[{"w": W("Un pas", after=W("Dans la rue")), "kind": "thud"}, {"w": W("Puis un autre"), "kind": "thud"}, {"w": W("Puis un autre", after=W("Puis un autre") + 1), "kind": "thud"}])
shot(W("Je n'ai pas regardé"), set=HOME_N, look="NIGHT", actors=[A("moi", [-3.6, -3.4], y=0.62, do="sleep", face="scared")],
     cam={"from": [-2.5, 1.8, -2.0], "to": [-3.6, 0.85, -3.9], "fov": 40, "end": {"from": [-2.8, 1.6, -2.6], "to": [-3.6, 0.85, -3.9], "fov": 36}})
shot(W("Cent douze"), set=HOME_N, look="NIGHT", actors=[A("moi", [-3.6, -3.4], y=0.62, do="sleep", face="worried")], cam={"size": "close", "on": "moi", "move": "push_in"},
     fx=[{"type": "title", "w": W("Cent douze"), "text": "112", "y": 0.16, "size": 170}], sfx=[{"w": W("Cent douze"), "kind": "thud"}])
shot(W("Le silence"), set=ST_N, look="NIGHT", cam={"size": "wide", "on": [0, -6], "move": "static"}, fx=[SNOW])
shot(W("Ensuite quelqu'un a frappé"), set=HOME_D, look="NIGHT", cam={"from": [0.4, 1.5, 0.8], "to": [0.4, 1.2, -4.3], "fov": 44, "end": {"from": [0.4, 1.5, -0.6], "to": [0.4, 1.2, -4.3], "fov": 42}},
     fx=[{"type": "shake", "w": W("Trois coups"), "dur": 0.3, "amount": 0.02}], sfx=[{"w": W("Trois coups"), "kind": "thud"}, {"w": W("Lents"), "kind": "thud"}, {"w": W("Lents") + 1, "kind": "thud"}])
shot(W("Maman dormait"), set=HOME_N, look="NIGHT", actors=[A("maman", [-3.6, -3.4], y=0.62, do="sleep")],
     cam={"from": [-2.5, 1.8, -2.0], "to": [-3.6, 0.85, -3.9], "fov": 40, "end": {"from": [-2.8, 1.6, -2.6], "to": [-3.6, 0.85, -3.9], "fov": 36}})
shot(W("Je suis descendu sans faire"), set=HOME_D, look="NIGHT", actors=[A("moi", [3.0, 0.5], to=[0.6, -2.9], speed=1.2, face="scared")], cam={"size": "full", "on": "moi", "move": "creep"})
shot(W("Je savais que c'était interdit"), set=HOME_D, look="NIGHT", actors=[A("moi", [0.4, -2.6], face="worried", face_to=[0.4, 3])], cam={"size": "close", "on": "moi", "move": "push_in"},
     sfx=[{"w": W("trou de la serrure"), "kind": "heartbeat"}])
shot(W("La statue était devant notre porte"), set=ST_DOOR, look="NIGHT", actors=[STATUE([0, -1.0], do="idle")],
     cam={"from": [0, 1.0, 2.6], "to": [0, 2.8, -1.0], "fov": 46, "end": {"from": [0, 1.0, 1.9], "to": [0, 3.0, -1.0], "fov": 42}}, fx=[SNOW, {"type": "tint", "color": "rgba(20,30,60,0.25)"}],
     sfx=[{"w": W("La statue était devant"), "kind": "sting"}])
shot(W("Et sur son socle"), set=ST_DOOR, look="NIGHT", actors=[STATUE([0, -1.0], do="idle")], cam={"from": [0.3, 1.0, 1.8], "to": [0, 0.7, -1.0], "fov": 44, "end": {"from": [0.2, 1.0, 1.0], "to": [0, 0.6, -1.0], "fov": 40}},
     fx=[SNOW, {"type": "title", "w": W("Le mien"), "text": "MON NOM", "y": 0.16, "size": 150}], sfx=[{"w": W("Le mien"), "kind": "sting"}])
shot(W("Abonne-toi"), set=HOME_N, look="NIGHT", actors=[A("moi", [0, -1.0], do="scared", face="shocked")], cam={"size": "close", "on": "moi", "move": "push_in"},
     fx=[{"type": "title", "w": W("Abonne-toi"), "text": "PARTIE 2 ?", "y": 0.2, "size": 120}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
save("Ici, quand il neige, les statues bougent ❄️ (Partie 1)", S, ["fondateur", "petit", "moi", "maman", "lea", "papi", "boulanger", "mamie", "maire"],
     ["neige", "statues", "statue", "jamais", "maison.", "garçon.", "Cent", "douze.", "porte.", "mien.", "Abonne-toi", "deux"],
     {"mood": "mystery", "stop_at_word": W("Jusqu'à ce matin"), "level": 0.5})
