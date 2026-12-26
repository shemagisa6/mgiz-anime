import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["maman_chapeau"] = dict(CAST["maman"], hat={"type": "straw", "color": "#8a5a8a"})
CAST["maman_fleurs"] = dict(CAST["maman"], hat={"type": "flowers"})
CAST["maman_noire"] = dict(CAST["maman"], hat={"type": "flowers", "black": True})
CAST["eleve"] = {"skin": "#c68a5a", "shirt": "#3d7be0", "shirt_detail": "collar", "pants": "#2a2a3a", "hair": {"style": "short", "color": "#1a1a1a"}, "kid": True, "hat": {"type": "flower", "color": "#ffffff"}}
CAST["moi_fleur"] = dict(CAST["moi"], hat={"type": "flower"})
S = []
def shot(w, **k): S.append(dict(w=w, **k))
BED = [dict(type="bed", at=[-0.6, -2.8]), dict(type="table", at=[1.2, -3.2], w=0.7), dict(type="candle", at=[1.2, -3.2], y_offset=0.96)]
MAMIE_ROOM = room("home", night=True, pieces=BED)
# hook
shot(0, set=room("home", night=True), look="DARK", actors=[A("moi_fleur", [0, -2.0], face="shocked", do="scared")], cam={"size": "close", "on": "moi_fleur", "move": "push_in", "dist": 1.4, "aim_y": 0.25},
     fx=[{"type": "title", "t": 0, "dur": 2.4, "text": "NE MENS PAS", "y": 0.16, "size": 140}], sfx=[{"w": 0, "kind": "heartbeat"}])
shot(W("Une petite fleur rose"), set=dict(type="street"), look="DAY_SUN", actors=[A("moi_fleur", [0, 0], face="embarrassed", look=0.4)], cam={"size": "medium", "on": "moi_fleur", "move": "push_in", "aim_y": 0.42},
     fx=[{"type": "sparkles", "on": "moi_fleur"}], sfx=[{"w": W("Une petite fleur rose"), "kind": "boing"}])
shot(W("Alors ici personne"), set=dict(type="street"), look="DAY_SUN", cam={"size": "establishing", "on": [0, -6], "move": "crane_up"}, fx=[{"type": "leaves"}])
shot(W("Le boulanger te dit"), set=room("bakery"), look="INDOOR_WARM", actors=[A("boulanger", [0, -2.2], do="shrug", face="embarrassed", talk=True)], cam={"size": "medium", "on": "boulanger", "move": "push_in"})
shot(W("Mamie Rose dit"), set=dict(type="square"), look="DAY_SUN", actors=[A("mamie", [0, 0], do="headshake", face="angry", talk=True)], cam={"size": "medium", "on": "mamie", "move": "orbit_right"})
shot(W("Et à l'école"), set=room("school"), look="INDOOR_COOL", actors=[A("eleve", [0, -1.6], face="embarrassed", do="shrug")], cam={"size": "medium", "on": "eleve", "angle": "high", "move": "push_in", "aim_y": 0.2},
     sfx=[{"w": W("marguerite"), "kind": "boing"}])
shot(W("Moi j'en ai eu"), set=room("school"), look="INDOOR_COOL", actors=[A("moi_fleur", [0.5, -1.6], face_to="lea", face="embarrassed"), A("lea", [-0.5, -1.6], face_to="moi_fleur", do="laugh", face="laugh")],
     cam={"size": "full", "on": [0, -1.6], "move": "push_in"})
# le maire
shot(W("Le seul qui n'a jamais"), set=dict(type="square"), look="DAY_SUN", actors=[A("maire", [0, 0], do="hands_hips", face="proud")], cam={"size": "medium", "on": "maire", "angle": "low", "move": "push_in"})
shot(W("Les gens disent"), set=dict(type="square"), look="DAY_SUN", crowd={"n": 14, "w": 8, "d": 4, "at": [0, -2.5], "face_to": "maire", "do": ["cheer", "idle"], "face": ["happy", "smile"], "kids": "mixed"},
     actors=[A("maire", [0, 1.0], yaw=180, do="wave", face="smile")], cam={"size": "wide", "on": [0, -1.0], "move": "push_in"}, fx=[{"type": "confetti"}])
# Maman
shot(W("Mais depuis trois ans"), set=room("home"), look="INDOOR_COOL", actors=[A("moi", [0, -2.4], do="look_around", face="worried")], cam={"size": "full", "on": "moi", "move": "push_in"}, sfx=[{"w": W("bizarre"), "kind": "sting", "gain": 0.5}])
shot(W("Maman porte un chapeau"), set=room("home"), look="INDOOR_WARM", actors=[A("maman_chapeau", [0, -2.0], face="smile")], cam={"size": "medium", "on": "maman_chapeau", "move": "push_in"})
shot(W("Au dîner"), set=room("home", pieces=[dict(type="table", at=[0, -2.6])]), look="INDOOR_WARM", actors=[A("maman_chapeau", [-0.6, -3.2], yaw=0, do="eat", face="smile"), A("moi", [0.8, -1.9], face_to="maman_chapeau", do="sit", face="confused")],
     cam={"size": "full", "on": [0, -2.6], "move": "push_in"})
shot(W("Même pour dormir"), set=MAMIE_ROOM, look="NIGHT", actors=[A("maman_chapeau", [-0.6, -2.8], y=0.55, do="sleep", face="sleepy")], cam={"size": "full", "on": [-0.6, -2.4], "el": 28, "yaw": 20, "move": "creep"})
shot(W("Et chaque fois"), set=room("home"), look="INDOOR_WARM", actors=[A("moi", [0.5, -1.8], face_to="maman_chapeau", do="talk", face="worried", talk=True), A("maman_chapeau", [-0.5, -2.0], face_to="moi", face="smile")],
     cam={"size": "full", "on": [0, -1.9], "move": "push_in", "dist": 0.9})
shot(W("Papa est en voyage"), set=room("home"), look="INDOOR_WARM", actors=[A("maman_chapeau", [0, -2.0], do="talk", face="smile", talk=True)], cam={"size": "close", "on": "maman_chapeau", "move": "push_in"})
shot(W("Trois ans de voyage"), set=room("home", pieces=[dict(type="mailbox", at=[0.4, -3.2])]), look="OVERCAST", actors=[A("moi", [0, -1.8], face="sad", look=0.4)], cam={"size": "medium", "on": "moi", "move": "pull_out"})
# la nuit
shot(W("Hier soir"), set=room("home", night=True), look="NIGHT", actors=[A("moi", [2.6, -3.0], yaw=0, do="sit", face="determined")], cam={"size": "medium", "on": "moi", "move": "push_in"}, sfx=[{"w": W("Hier soir") + 3, "kind": "tick"}])
shot(W("Je suis entré"), set=MAMIE_ROOM, look="DARK", actors=[A("maman_chapeau", [-0.6, -2.8], y=0.55, do="sleep", face="sleepy"), A("moi", [1.4, -1.2], to=[0.4, -2.2], do="walk", face="worried")],
     cam={"size": "wide", "on": [-0.1, -2.4], "move": "creep"}, sfx=[{"w": W("sans faire de bruit"), "kind": "creak", "gain": 0.6}])
shot(W("Et j'ai soulevé"), set=MAMIE_ROOM, look="DARK", actors=[A("moi", [0.3, -2.2], yaw=-60, do="reach", face="scared")], cam={"size": "medium", "on": "moi", "move": "push_in"}, sfx=[{"w": W("le chapeau"), "kind": "heartbeat"}])
shot(W("Sa tête était couverte"), set=MAMIE_ROOM, look="NIGHT", actors=[A("maman_fleurs", [0, -2.0], face="sleepy")], cam={"size": "medium", "on": "maman_fleurs", "angle": "high", "aim_y": 0.3, "dist": 1.1, "move": "push_in"},
     fx=[{"type": "flash", "w": W("Sa tête était couverte"), "dur": 0.25}], sfx=[{"w": W("Sa tête était couverte"), "kind": "sting"}])
shot(W("Des centaines"), set=MAMIE_ROOM, look="NIGHT", actors=[A("maman_fleurs", [0, -2.0], face="sleepy")], cam={"size": "medium", "on": "maman_fleurs", "angle": "high", "aim_y": 0.3, "dist": 1.1, "move": "orbit_left"}, fx=[{"type": "sparkles"}])
shot(W("Mille fois"), set=MAMIE_ROOM, look="DARK", actors=[A("moi", [0, -2.0], face="shocked", do="scared")], cam={"size": "close", "on": "moi", "move": "push_in", "dist": 1.1})
# réveil
shot(W("J'ai reculé"), set=MAMIE_ROOM, look="DARK", actors=[A("moi", [1.0, -1.8], do="fall", face="scared")], cam={"size": "full", "on": [0.6, -2.0], "move": "static"},
     fx=[{"type": "shake", "w": W("J'ai fait tomber") + 2, "dur": 0.3, "amount": 0.05}], sfx=[{"w": W("J'ai fait tomber") + 2, "kind": "crash"}])
shot(W("Maman s'est réveillée"), set=MAMIE_ROOM, look="NIGHT", actors=[A("maman_fleurs", [0, -2.0], face="shocked")], cam={"size": "medium", "on": "maman_fleurs", "angle": "high", "aim_y": 0.3, "dist": 1.1, "move": "push_in"})
shot(W("Où est Papa"), set=MAMIE_ROOM, look="NIGHT", actors=[A("moi", [0, -2.0], do="talk", face="determined", talk=True)], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(W("Elle a ouvert la bouche"), set=MAMIE_ROOM, look="NIGHT", actors=[A("maman_fleurs", [0, -2.0], do="talk", face="worried", talk=True)], cam={"size": "medium", "on": "maman_fleurs", "angle": "high", "move": "push_in"})
shot(W("Et devant moi"), set=MAMIE_ROOM, look="NIGHT", actors=[A("maman_noire", [0, -2.0], face="scared")], cam={"size": "medium", "on": "maman_noire", "angle": "high", "move": "push_in"},
     fx=[{"type": "shake", "w": W("Elle était noire"), "dur": 0.4, "amount": 0.05}, {"type": "flash", "w": W("Elle était noire"), "dur": 0.2}], sfx=[{"w": W("Elle était noire"), "kind": "crash"}])
shot(W("Maman a pleuré"), set=MAMIE_ROOM, look="NIGHT", actors=[A("maman_noire", [-0.3, -2.0], face_to="moi", do="give", face="cry"), A("moi", [0.4, -1.9], face_to="maman_noire", face="sad")],
     cam={"size": "medium", "on": [0, -2.0], "move": "push_in"})
shot(W("Ne pose plus jamais"), set=MAMIE_ROOM, look="DARK", actors=[A("maman_noire", [0, -2.0], do="talk", face="scared", talk=True)], cam={"size": "medium", "on": "maman_noire", "angle": "high", "move": "push_in"},
     sfx=[{"w": W("Pour ta sécurité"), "kind": "sting", "gain": 0.6}])
# la lettre
shot(W("Ce matin"), set=room("home", pieces=[dict(type="cupboard", at=[0, -3.8])]), look="MORNING", actors=[A("moi", [0, -2.8], yaw=180, do="reach", face="neutral")], cam={"size": "full", "on": [0, -3.2], "move": "push_in"})
shot(W("Avec l'écriture de Papa"), set=room("home"), look="INDOOR_COOL", actors=[A("moi", [0, -2.0], do="hold_up", holds="letter", face="shocked")], cam={"size": "close", "on": "moi", "move": "push_in"},
     sfx=[{"w": W("Datée d'hier"), "kind": "heartbeat"}])
st, cm = letter(["Ne lui dis rien.", "Il ne doit pas savoir", "que je suis toujours", "dans la maison."], color="#2a2a3a")
shot(W("Ne lui dis rien"), set=st, look="DARK", cam=cm, fx=[{"type": "shake", "w": W("toujours dans la maison"), "dur": 0.4, "amount": 0.05}], sfx=[{"w": W("toujours dans la maison"), "kind": "sting"}])
shot(W("Abonne-toi"), set=room("home", night=True), look="DARK", actors=[A("moi", [0, -1.8], do="look_around", face="scared")], cam={"size": "full", "on": [0, -2.0], "move": "pull_out"},
     fx=[{"type": "title", "w": W("Abonne-toi"), "text": "PARTIE 2 ?", "y": 0.2, "size": 120}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
save("Ici, mentir fait pousser une fleur 🌸 (Partie 1)", S, ["moi", "moi_fleur", "lea", "boulanger", "mamie", "maire", "eleve", "maman_chapeau", "maman_fleurs", "maman_noire"],
     ["mens", "fleur", "chapeau.", "voyage.", "Papa", "fleurs.", "noire.", "maison.", "Abonne-toi", "jamais."],
     {"mood": "mystery", "stop_at_word": W("Ne lui dis rien"), "level": 0.5})
