import sys, os, copy; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["moi_fete"] = copy.deepcopy(CAST["moi"]); CAST["moi_fete"]["hat"] = {"type": "party", "color": "#ff5aa8"}
S = []
def shot(w, **k): S.append(dict(w=w, **k))
def mirror(x=-1.5, z=-4.42, w=1.5, h=2.3, covered=None, big=False):
    if big: w, h = 2.6, 3.4
    p = [dict(type="box", at=[x, z], w=w + 0.25, h=h + 0.25, d=0.08, y=0.25, color="#c8c8d4"),
         dict(type="box", at=[x, z + 0.05], w=w, h=h, d=0.03, y=0.37, color="#d8f0ff", glow=0.7)]
    if covered: p.append(dict(type="box", at=[x, z + 0.1], w=w + 0.4, h=h + 0.45, d=0.06, y=0.2, color=covered))
    return p
# « demain » dans le miroir : lumière de rêve + étiquette
TOMORROW = [{"type": "title", "t": 0, "text": "DEMAIN", "y": 0.1, "size": 90, "color": "#bfe8ff"}, {"type": "tint", "color": "rgba(150,200,255,0.12)"}]
def tom(*extra): return TOMORROW + list(extra)
ROOM_M = room("home", pieces=mirror(0.4))
ROOM_T = room("home", pieces=mirror(0.4, covered="#f4f4f0"))
MCAM = {"from": [0.4, 1.6, 1.2], "to": [0.4, 1.6, -4.4], "fov": 44, "end": {"from": [0.4, 1.6, -0.6], "to": [0.4, 1.6, -4.4], "fov": 42}}
def at_mirror(who, face="neutral", do="idle", x=0.4, **k):
    return A(who, [x + 0.15, -2.5], face_to=[x, -4.4], face=face, do=do, **k)
def SIDE(who, x=0.4, y=1.1):
    return {"from": [x + 0.35, y + 0.15, -4.05], "to": [x + 0.15, y, -2.5], "fov": 52, "end": {"from": [x + 0.3, y + 0.12, -3.85], "to": [x + 0.15, y, -2.5], "fov": 44}}
# accroche
shot(0, set=ROOM_M, look="INDOOR_COOL", actors=[A("moi", [0, -1.0], do="scared", face="shocked")], cam={"size": "close", "on": "moi", "move": "push_in", "aim_y": 0.2},
     fx=[{"type": "title", "t": 0, "dur": 2.4, "text": "PAS DE DEMAIN", "y": 0.16, "size": 140}], sfx=[{"w": 0, "kind": "sting", "gain": 0.7}])
shot(W("Ils montrent demain"), set=ROOM_M, look="MORNING", cam=MCAM, fx=[{"type": "sparkles"}], sfx=[{"w": W("Ils montrent demain"), "kind": "magic"}])
shot(W("Chaque matin tout le monde"), set="street", look="MORNING", crowd={"n": 10, "w": 8, "d": 2, "at": [0, -1], "do": ["idle", "think", "nod"], "face": ["smile", "neutral", "surprised"], "kids": "mixed"},
     cam={"size": "wide", "on": [0, -1], "move": "crane_up"})
# exemples
shot(W("Le boulanger vérifie"), set=room("bakery", pieces=mirror(0.6)), look="INDOOR_WARM", actors=[at_mirror("boulanger", "think", x=0.6)], cam=SIDE("boulanger", 0.6, 1.6))
shot(W("s'il va brûler"), set=room("bakery", pieces=[dict(type="fire", at=[-3.6, -3.0])]), look="DREAM", actors=[A("boulanger", [0.6, -2.4], do="hold", holds="bread", face="shocked")],
     cam={"size": "medium", "on": "boulanger", "move": "push_in"}, fx=tom({"type": "dust"}), sfx=[{"w": W("brûler"), "kind": "whoosh"}])
shot(W("Mamie Rose regarde"), set="street", look="DREAM", actors=[A("mamie", [0, 0], do="shiver", face="worried")], cam={"size": "medium", "on": "mamie", "move": "push_in"},
     fx=tom({"type": "rain"}), sfx=[{"w": W("parapluie"), "kind": "splash", "gain": 0.5}])
shot(W("Et Léa vérifie"), set=room("school"), look="DREAM", actors=[A("lea", [0, -2.0], do="sad", face="cry")], cam={"size": "close", "on": "lea", "move": "push_in"}, fx=tom())
shot(W("elle révise toute la nuit"), set=room("home", night=True), look="INDOOR_WARM", actors=[A("lea", [0, -2.0], do="hold", holds="book", face="determined")],
     cam={"size": "medium", "on": "lea", "move": "push_in"})
# la règle
shot(W("Il n'y a qu'une règle"), set=ROOM_M, look="INDOOR_COOL", cam=MCAM, fx=[{"type": "title", "w": W("On ne couvre jamais"), "text": "NE JAMAIS COUVRIR", "y": 0.16, "size": 110}],
     sfx=[{"w": W("Jamais"), "kind": "thud"}])
shot(W("Le maire dit que"), set="square", look="OVERCAST", actors=[A("maire", [0, 0], do="talk", face="smug", talk=True)], cam={"size": "close", "on": "maire", "angle": "low", "move": "push_in"},
     sfx=[{"w": W("disparaissent"), "kind": "sting", "gain": 0.6}])
# Moi
shot(W("Moi j'adore mon miroir"), set=ROOM_M, look="MORNING", actors=[at_mirror("moi", "happy")], cam=SIDE("moi", 0.4, 1.3))
shot(W("Hier je me suis vu"), set=room("home"), look="DREAM", actors=[A("moi_fete", [0, -2.0], do="cheer", holds="cake", face="happy")], cam={"size": "medium", "on": "moi_fete", "move": "push_in", "aim_y": 0.5, "dist": 1.25},
     fx=tom({"type": "confetti"}), sfx=[{"w": W("dix bougies"), "kind": "pop"}])
shot(W("Mais ce matin"), set=room("home"), look="MORNING", actors=[A("moi", [-3.6, -3.4], y=0.62, do="sleep", events=[{"w": W("quand je me suis levé"), "face": "sleepy"}])],
     cam={"from": [-2.5, 1.8, -2.0], "to": [-3.6, 0.85, -3.9], "fov": 40, "end": {"from": [-2.8, 1.6, -2.6], "to": [-3.6, 0.85, -3.9], "fov": 36}})
shot(W("j'ai regardé", after=W("Mais ce matin")), set=ROOM_M, look="MORNING", actors=[at_mirror("moi", "neutral")], cam=SIDE("moi", 0.4, 1.3))
shot(W("Et il n'y avait personne"), set=room("home"), look="DREAM", cam={"from": [0, 1.7, 3.5], "to": [-1, 1.2, -3.5], "fov": 50, "end": {"from": [0, 1.7, 2.5], "to": [-1, 1.2, -3.5], "fov": 46}},
     fx=tom(), sfx=[{"w": W("Et il n'y avait personne"), "kind": "sting"}])
shot(W("Ma chambre oui"), set=room("home"), look="DREAM", cam={"from": [-1.5, 1.4, -0.5], "to": [-3.8, 0.6, -3.2], "fov": 44, "end": {"from": [0.5, 1.4, -0.5], "to": [2.4, 0.8, -1.0], "fov": 44}}, fx=tom())
shot(W("Mais pas moi"), set=ROOM_M, look="INDOOR_COOL", actors=[at_mirror("moi", "shocked", "scared")], cam=SIDE("moi", 0.4, 1.3),
     sfx=[{"w": W("Mais pas moi"), "kind": "heartbeat"}])
shot(W("J'ai couru dans la salle de bain"), set=room("home", wall="#cfe0f0", pieces=mirror(0.4)), look="INDOOR_COOL", actors=[A("moi", [-3, -1], to=[0.6, -2.6], speed=4.2, face="scared")],
     cam={"size": "full", "on": "moi", "move": "creep"}, sfx=[{"w": W("Pareil"), "kind": "ding"}])
shot(W("Le miroir de l'entrée"), set=room("home", wall="#cfe0f0"), look="DREAM", cam={"from": [0, 1.7, 3.0], "to": [0, 1.2, -3.5], "fov": 50, "end": {"from": [0, 1.7, 2.0], "to": [0, 1.2, -3.5], "fov": 46}},
     fx=tom(), sfx=[{"w": W("Pareil", after=W("Le miroir de l'entrée")), "kind": "ding"}])
shot(W("Demain je n'étais nulle part"), set=room("home", wall="#cfe0f0"), look="INDOOR_COOL", actors=[A("moi", [0, -1.5], do="look_around", face="scared")], cam={"size": "close", "on": "moi", "move": "push_in"},
     fx=[{"type": "title", "w": W("nulle part"), "text": "NULLE PART", "y": 0.16, "size": 140}])
# Maman
shot(W("J'ai appelé Maman"), set=ROOM_M, look="INDOOR_COOL", actors=[A("maman", [0.0, -1.6], face_to=[0.2, -4.4], face="worried"), A("moi", [0.85, -1.7], face_to=[0.6, -4.4], face="scared")],
     cam={"from": [0.45, 1.6, -4.05], "to": [0.45, 1.45, -1.6], "fov": 60, "end": {"from": [0.45, 1.6, -3.9], "to": [0.45, 1.45, -1.6], "fov": 56}})
shot(W("Dans le reflet demain"), set=room("home"), look="DREAM", actors=[A("maman", [-2.6, -2.6], face_to=[0, 3], do="sad", face="cry")], cam={"size": "medium", "on": "maman", "move": "push_in"},
     fx=tom(), sfx=[{"w": W("Et elle pleurait"), "kind": "sting", "gain": 0.6}])
shot(W("Maman a recouvert le miroir"), set=ROOM_T, look="INDOOR_COOL", actors=[A("maman", [-0.7, -3.0], face_to=[0.4, -4.4], do="shiver", face="scared")],
     cam={"from": [-2.8, 1.7, 0.6], "to": [-0.2, 1.4, -3.6], "fov": 46, "end": {"from": [-2.5, 1.7, 0.0], "to": [-0.2, 1.4, -3.6], "fov": 44}}, sfx=[{"w": W("avec une serviette"), "kind": "whoosh"}])
shot(W("Tu ne sors pas"), set=ROOM_T, look="INDOOR_COOL", actors=[A("maman", [0, -1.5], do="talk", face="angry", talk=True)], cam={"size": "close", "on": "maman", "move": "push_in"})
shot(W("Mais je suis sorti"), set="street", look="MORNING", actors=[A("moi", [-2, 0.6], to=[3, 0.6], speed=4.2, face="determined")], cam={"size": "full", "on": "moi", "move": "creep"},
     sfx=[{"w": W("Par la fenêtre"), "kind": "whoosh"}])
# la ville
shot(W("Dans la vitrine de la boulangerie"), set=dict(type="square", pieces=[dict(type="bench", at=[0, -1.0])]), look="DREAM", actors=[A("lea", [0, -1.0], do="sit", face="sad", face_to=[0, 6])],
     cam={"size": "full", "on": "lea", "move": "push_in"}, fx=tom({"type": "leaves"}))
st, cm = letter(["DISPARU", "10 ANS, SWEAT TURQUOISE", "SI VOUS L'AVEZ VU…"], color="#c8323a", paper="#f4f0e6")
shot(W("Dans la vitrine du coiffeur"), set=st, look="DREAM", cam=cm, fx=tom(), sfx=[{"w": W("Disparu"), "kind": "sting"}])
shot(W("Il ne me restait"), set="street", look="SUNSET", actors=[A("moi", [0, 0], do="idle", face="determined")], cam={"size": "close", "on": "moi", "move": "push_in"},
     fx=[{"type": "title", "w": W("qu'un jour"), "text": "24 H", "y": 0.16, "size": 150}], sfx=[{"w": W("qu'un jour"), "kind": "tick"}])
shot(W("Papi m'a dit"), set=room("home", wall="#d8c8a0"), look="INDOOR_WARM", actors=[A("papi", [0, -2.2], do="talk", face="worried", talk=True)], cam={"size": "close", "on": "papi", "move": "push_in"})
shot(W("Le grand miroir de la mairie"), set=room("hall", night=True, pieces=mirror(0, big=True, covered="#141018") + [dict(type="candle", at=[-2.2, -3.9]), dict(type="candle", at=[2.2, -3.9])]),
     look="INDOOR_COOL", cam={"from": [0, 2.0, 5.0], "to": [0, 1.9, -4.4], "fov": 50, "end": {"from": [0, 2.0, 3.0], "to": [0, 1.9, -4.4], "fov": 46}}, sfx=[{"w": W("drap noir"), "kind": "heartbeat"}])
# la mairie
HALL_C = room("hall", night=True, pieces=mirror(0, big=True, covered="#141018") + [dict(type="candle", at=[-2.2, -3.9]), dict(type="candle", at=[2.2, -3.9])])
HALL_O = room("hall", night=True, pieces=mirror(0, big=True) + [dict(type="candle", at=[-2.2, -3.9]), dict(type="candle", at=[2.2, -3.9])])
shot(W("Ce soir je suis entré"), set=HALL_C, look="INDOOR_COOL", actors=[A("moi", [1.5, 1.5], to=[0.9, -2.8], face="scared", face_to=[0, -4.4])],
     cam={"size": "full", "on": "moi", "angle": "front_right", "move": "creep"}, sfx=[{"w": W("Ce soir je suis entré"), "kind": "creak"}])
shot(W("Et j'ai tiré le drap"), set=HALL_O, look="INDOOR_COOL", actors=[A("moi", [0.9, -2.8], face_to=[0, -4.4], do="reach", face="shocked")],
     cam={"from": [-2.6, 1.9, 1.8], "to": [0.3, 1.7, -4.0], "fov": 50, "end": {"from": [-2.2, 1.9, 1.0], "to": [0.3, 1.7, -4.0], "fov": 46}}, fx=[{"type": "flash", "dur": 0.25}, {"type": "sparkles"}], sfx=[{"w": W("Et j'ai tiré le drap"), "kind": "whoosh"}])
FAR = [{"type": "title", "t": 0, "text": "DANS 100 ANS", "y": 0.1, "size": 90, "color": "#ffb0b0"}, {"type": "tint", "color": "rgba(60,40,80,0.25)"}, {"type": "dust"}]
shot(W("Le miroir ne montrait pas demain"), set="square", look="OVERCAST", cam={"size": "establishing", "on": [0, -4], "move": "crane_up"}, fx=FAR, sfx=[{"w": W("dans très longtemps"), "kind": "sting"}])
shot(W("La ville était vide"), set="street", look="OVERCAST", cam={"size": "wide", "on": [0, -5], "move": "creep"}, fx=FAR + [{"type": "leaves"}])
shot(W("Et au milieu de la place"), set="square", look="OVERCAST", actors=[A("maire", [0, -2.5], yaw=180)], cam={"size": "wide", "on": "maire", "angle": "back", "move": "push_in"}, fx=FAR)
shot(W("Le maire Pas plus vieux"), set="square", look="OVERCAST", actors=[A("maire", [0, -2.5], yaw=180)], cam={"size": "full", "on": [0, -2.5], "yaw": 0, "move": "push_in"}, fx=FAR,
     sfx=[{"w": W("Pas plus vieux"), "kind": "heartbeat"}])
shot(W("Il s'est retourné"), set="square", look="OVERCAST", actors=[A("maire", [0, -2.5], yaw=180, events=[{"t": 0.3, "face_to": "camera", "face": "neutral"}])],
     cam={"size": "medium", "on": "maire", "yaw": 0, "move": "push_in"}, fx=FAR, sfx=[{"w": W("Il s'est retourné"), "kind": "whoosh"}])
shot(W("Et il a souri"), set="square", look="OVERCAST", actors=[A("maire", [0, 0], face="evil", face_to="camera")], cam={"size": "close", "on": "maire", "move": "push_in"}, fx=FAR)
shot(W("Je t'attendais"), set="square", look="OVERCAST", actors=[A("maire", [0, 0], face="evil", face_to="camera", talk=True)], cam={"size": "close", "on": "maire", "move": "push_in", "dist": 0.8},
     fx=FAR + [{"type": "shake", "dur": 0.3, "amount": 0.04}], sfx=[{"w": W("Je t'attendais"), "kind": "sting"}])
shot(W("Abonne-toi"), set=HALL_O, look="INDOOR_COOL", actors=[A("moi", [0, -1.5], do="scared", face="shocked")], cam={"size": "close", "on": "moi", "move": "push_in", "aim_y": 0.2},
     fx=[{"type": "title", "w": W("Abonne-toi"), "text": "PARTIE 2 ?", "y": 0.2, "size": 120}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
save("Ici, les miroirs montrent demain 🪞 (Partie 1)", S, ["moi", "moi_fete", "lea", "maman", "boulanger", "mamie", "papi", "maire"],
     ["miroirs", "miroir", "demain.", "demain", "Maman.", "Léa", "personne.", "Disparu.", "mairie.", "maire.", "Abonne-toi", "deux"],
     {"mood": "mystery", "stop_at_word": W("Et il n'y avait personne"), "level": 0.5})
