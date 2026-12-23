import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
BLACK = {"type": "flower", "color": "#0a0a0c", "scale": 1.0}
CAST["maman_chapeau"] = dict(CAST["maman"], hat={"type": "straw", "color": "#8a5a8a"})
CAST["maman_fleurs"] = dict(CAST["maman"], hat={"type": "flowers", "black": True})
CAST["papa"] = {"skin": "#d8a878", "shirt": "#5a6a4a", "shirt_detail": "buttons", "pants": "#3a3a2a", "hair": {"style": "curly", "color": "#4a3020"}, "beard": "#4a3020", "hat": BLACK}
CAST["papa_jeune"] = {"skin": "#d8a878", "shirt": "#f4f0e6", "shirt_detail": "buttons", "pants": "#2a2a3a", "hair": {"style": "short", "color": "#4a3020"}}
CAST["maire_fleurs"] = dict(CAST["maire"], hat={"type": "flowers"})
CAST["moi_noire"] = dict(CAST["moi"], hat=BLACK)
S = []
def shot(w, **k): S.append(dict(w=w, **k))
ATTIC = room("home", night=True, pieces=[dict(type="bed", at=[0, -3.0]), dict(type="candle", at=[1.1, -2.4]), dict(type="box", at=[-2.0, -3.6], w=0.8, h=0.7, d=0.8, color="#7a5a3a"),
                                          dict(type="box", at=[2.2, -3.4], w=0.9, h=0.5, d=0.7, color="#6a4a2a")])
HALL = room("home", night=True, pieces=[dict(type="box", at=[0, -1.8], w=1.0, h=0.06, d=1.0, y=3.3, color="#d8c8a8"), dict(type="chair", at=[0, -1.8])])
MAIRIE = room("hall")
# accroche
shot(0, set=ATTIC, look="DARK", actors=[A("papa", [0, -1.6], face="sad", look=0.4)], cam={"size": "close", "on": "papa", "move": "push_in"},
     fx=[{"type": "title", "t": 0, "dur": 2.4, "text": "PAPA ?", "y": 0.16, "size": 150}], sfx=[{"w": 0, "kind": "heartbeat"}])
shot(W("Maman a des centaines"), set=room("home"), look="INDOOR_WARM", actors=[A("maman_fleurs", [0, -2.0], face="worried")], cam={"size": "medium", "on": "maman_fleurs", "angle": "high", "move": "push_in"})
st, cm = letter(["Ne lui dis rien.", "Il ne doit pas savoir", "que je suis toujours", "dans la maison."], color="#2a2a3a")
shot(W("Et hier j'ai trouvé"), set=st, look="INDOOR_COOL", cam=cm, sfx=[{"w": W("toujours dans la maison"), "kind": "sting", "gain": 0.6}])
shot(W("Papa Dans la maison"), set=room("home"), look="INDOOR_COOL", actors=[A("moi", [0, -1.6], face="shocked", look=0.4)], cam={"size": "close", "on": "moi", "move": "push_in"},
     fx=[{"type": "title", "w": W("Depuis trois ans"), "text": "3 ANS", "y": 0.16, "size": 150}])
# fouille
shot(W("J'ai tout fouillé"), set=room("home", pieces=[dict(type="cupboard", at=[0, -3.8])]), look="INDOOR_WARM", actors=[A("moi", [0, -2.8], face_to=[0, -3.8], do="reach", face="determined")],
     cam={"size": "full", "on": [0, -3.0], "move": "push_in"}, sfx=[{"w": W("Les placards"), "kind": "creak", "gain": 0.6}])
shot(W("La cave"), set=room("hall", night=True), look="DARK", actors=[A("moi", [0, -1.4], do="look_around", face="worried")], cam={"size": "full", "on": "moi", "move": "creep"})
shot(W("Sous les lits"), set=room("home", pieces=[dict(type="bed", at=[-0.6, -2.8])]), look="INDOOR_WARM", actors=[A("moi", [0.9, -1.6], face="sad", do="shrug")], cam={"size": "full", "on": [0.2, -2.2], "move": "push_in"},
     fx=[{"type": "title", "w": W("Rien"), "text": "RIEN", "y": 0.16, "size": 140}])
shot(W("Mais la nuit"), set=room("home", night=True, pieces=[dict(type="bed", at=[0, -2.8])]), look="NIGHT", actors=[A("moi", [0, -1.4], face="scared", look=0.8)],
     cam={"size": "medium", "on": "moi", "angle": "high", "move": "push_in"}, sfx=[{"w": W("Des pas"), "kind": "thud", "gain": 0.6}, {"w": W("Des pas") + 1, "kind": "thud", "gain": 0.6}, {"w": W("Juste au-dessus"), "kind": "thud", "gain": 0.6}])
# le grenier
shot(W("Le matin j'ai demandé"), set=room("home", pieces=[dict(type="table", at=[0, -2.6])]), look="MORNING",
     actors=[A("maman_chapeau", [-0.6, -3.2], yaw=0, do="eat", face="smile"), A("moi", [0.8, -1.9], face_to="maman_chapeau", face="smug", talk=True)], cam={"size": "full", "on": [0, -2.6], "move": "push_in"})
shot(W("Elle n'a pas levé"), set=room("home"), look="MORNING", actors=[A("maman_chapeau", [0, -2.0], face="neutral", talk=True)], cam={"size": "close", "on": "maman_chapeau", "move": "push_in"})
shot(W("Et sous son chapeau"), set=room("home"), look="MORNING", actors=[A("maman_chapeau", [0, -2.0], face="worried")], cam={"size": "close", "on": "maman_chapeau", "angle": "high", "move": "push_in"},
     fx=[{"type": "shake", "w": W("Une nouvelle fleur"), "dur": 0.3, "amount": 0.04}], sfx=[{"w": W("Une nouvelle fleur"), "kind": "boing"}])
shot(W("Le soir j'ai attendu"), set=HALL, look="NIGHT", actors=[A("moi", [0, -1.8], y=0.5, do="reach", face="determined")], cam={"size": "full", "on": "moi", "angle": "low", "move": "push_in"},
     sfx=[{"w": W("une petite trappe"), "kind": "click"}])
shot(W("Je l'ai poussée"), set=HALL, look="NIGHT", actors=[A("moi", [0, -1.8], y=0.5, do="hold_up", face="scared")], cam={"size": "medium", "on": "moi", "angle": "low", "move": "push_in"},
     sfx=[{"w": W("Elle s'est ouverte"), "kind": "creak"}], fx=[{"type": "dust"}])
shot(W("Là-haut il faisait sombre"), set=ATTIC, look="DARK", cam={"size": "wide", "on": [0, -2.8], "move": "creep"}, fx=[{"type": "dust"}])
shot(W("Au fond assis"), set=ATTIC, look="DARK", actors=[A("papa", [0, -2.4], do="sit", face="sad")], cam={"size": "full", "on": "papa", "move": "push_in"})
shot(W("Et sur la tête une seule"), set=ATTIC, look="DARK", actors=[A("papa", [0, -2.4], do="sit", face="sad")], cam={"size": "medium", "on": "papa", "angle": "high", "move": "push_in"},
     sfx=[{"w": W("fleur noire"), "kind": "sting", "gain": 0.6}])
shot(W("Il a levé les yeux"), set=ATTIC, look="DARK", actors=[A("papa", [0, -2.0], face="cry", talk=True)], cam={"size": "close", "on": "papa", "move": "push_in"})
shot(W("C'était Papa"), set=ATTIC, look="DARK", actors=[A("moi", [0, -1.6], face="cry")], cam={"size": "close", "on": "moi", "move": "push_in"}, sfx=[{"w": W("C'était Papa"), "kind": "heartbeat"}])
shot(W("Je me suis jeté"), set=ATTIC, look="DREAM", actors=[A("papa", [-0.35, -2.0], face_to="moi", do="give", face="cry"), A("moi", [0.4, -1.9], face_to="papa", face="cry")],
     cam={"size": "medium", "on": [0, -2.0], "move": "orbit_left"}, fx=[{"type": "hearts"}])
# l'histoire
shot(W("Puis il m'a tout raconté"), set=ATTIC, look="DARK", actors=[A("papa", [-0.6, -2.0], face_to="moi", do="talk", face="sad", talk=True), A("moi", [0.7, -1.7], face_to="papa", face="worried")],
     cam={"size": "full", "on": [0, -1.9], "move": "push_in"})
shot(W("Avant Papa était"), set=MAIRIE, look="MORNING", actors=[A("papa_jeune", [0.8, -2.0], face_to="maire", do="sweep", face="smile"), A("maire", [-0.6, -2.0], do="sit", face="smug", yaw=0)],
     cam={"size": "full", "on": [0, -2.0], "move": "push_in"}, fx=[{"type": "tint", "color": "rgba(255,220,150,0.15)"}])
shot(W("Chaque matin à six heures"), set="street", look="MORNING", actors=[A("papa_jeune", [-2, 0.5], to=[2, 0.5], face="smile")], cam={"size": "full", "on": "papa_jeune", "move": "pan_right"},
     fx=[{"type": "title", "w": W("à six heures"), "text": "6:00", "y": 0.16, "size": 150}, {"type": "tint", "color": "rgba(255,220,150,0.15)"}], sfx=[{"w": W("à six heures"), "kind": "bell"}])
shot(W("Et chaque matin il coupait"), set=MAIRIE, look="MORNING", actors=[A("maire_fleurs", [0, -2.0], do="sit", face="smug", yaw=0)], cam={"size": "medium", "on": "maire_fleurs", "angle": "high", "move": "push_in"},
     fx=[{"type": "tint", "color": "rgba(255,220,150,0.15)"}, {"type": "sparkles", "on": "maire_fleurs"}], sfx=[{"w": W("Des dizaines"), "kind": "pop"}, {"w": W("Des centaines"), "kind": "pop"}])
shot(W("Le maire n'est pas"), set="square", look="DAY_SUN", actors=[A("maire", [0, 0], do="wave", face="smile")], cam={"size": "medium", "on": "maire", "angle": "low", "move": "push_in"})
shot(W("C'est le plus grand menteur"), set="square", look="SPOOKY", actors=[A("maire_fleurs", [0, 0], do="hands_hips", face="evil")], cam={"size": "close", "on": "maire_fleurs", "angle": "low", "move": "push_in"},
     fx=[{"type": "title", "w": W("le plus grand menteur"), "text": "MENTEUR", "y": 0.16, "size": 140}], sfx=[{"w": W("le plus grand menteur"), "kind": "sting"}])
shot(W("Il a juste un très bon"), set=MAIRIE, look="INDOOR_WARM", actors=[A("maire", [0, -2.0], do="sit", face="smug", yaw=0)], cam={"size": "medium", "on": "maire", "move": "orbit_right"})
shot(W("Un jour Papa a dit"), set=MAIRIE, look="INDOOR_COOL", actors=[A("papa_jeune", [0.7, -1.8], face_to="maire", do="point", face="angry", talk=True), A("maire", [-0.7, -2.0], face_to="papa_jeune", face="neutral")],
     cam={"size": "full", "on": [0, -1.9], "move": "push_in"})
shot(W("Si tu parles"), set=MAIRIE, look="SPOOKY", actors=[A("maire", [0, -2.0], do="point", face="evil", talk=True)], cam={"size": "close", "on": "maire", "angle": "low", "move": "push_in"},
     sfx=[{"w": W("ta famille disparaît"), "kind": "sting"}])
shot(W("Alors Papa s'est caché"), set=ATTIC, look="DARK", actors=[A("papa", [0, -2.4], do="sit", face="sad")], cam={"size": "wide", "on": [0, -2.6], "move": "pull_out"})
shot(W("Et Maman ment"), set=room("home"), look="INDOOR_WARM", actors=[A("maman_chapeau", [0, -2.0], face="sad", do="hold")], cam={"size": "medium", "on": "maman_chapeau", "move": "push_in"})
shot(W("La fleur noire a dit"), set=ATTIC, look="DARK", actors=[A("papa", [0, -2.0], face="sad", talk=True)], cam={"size": "close", "on": "papa", "move": "push_in"}, fx=[{"type": "sparkles", "on": "papa"}])
# l'école
shot(W("Le lendemain à l'école"), set=room("school"), look="INDOOR_COOL", actors=[A("maire", [0, -2.8], to=[0, -2.0], face="smile")], crowd={"n": 8, "w": 5, "d": 2, "at": [0, -0.2], "face_to": "maire", "kids": "all"},
     cam={"size": "full", "on": "maire", "move": "push_in"})
shot(W("Il s'est penché"), set=room("school"), look="INDOOR_COOL", actors=[A("maire", [0, -1.6], face="smile", talk=True, do="bow")], cam={"size": "close", "on": "maire", "angle": "low", "move": "push_in"})
shot(W("J'ai pensé à Papa"), set=room("school"), look="INDOOR_COOL", actors=[A("moi", [0, -1.4], face="determined", talk=True)], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(W("J'ai senti quelque chose"), set=room("school"), look="INDOOR_COOL", actors=[A("moi_noire", [0, -1.4], face="scared")], cam={"size": "medium", "on": "moi_noire", "angle": "high", "move": "push_in"},
     fx=[{"type": "shake", "w": W("pousser sur ma tête"), "dur": 0.3, "amount": 0.04}], sfx=[{"w": W("pousser sur ma tête"), "kind": "boing"}])
shot(W("Le maire a regardé"), set=room("school"), look="SPOOKY", actors=[A("maire", [0, -1.6], face="smug", look=0.4)], cam={"size": "close", "on": "maire", "move": "push_in"},
     fx=[{"type": "title", "w": W("Elle était noire"), "text": "NOIRE", "y": 0.16, "size": 150}], sfx=[{"w": W("Elle était noire"), "kind": "sting"}])
shot(W("Et son sourire"), set=room("school"), look="SPOOKY", actors=[A("maire", [0, -1.6], face="evil", talk=True)], cam={"size": "close", "on": "maire", "angle": "low", "move": "push_in", "dist": 1.1},
     sfx=[{"w": W("C'est bien ce que"), "kind": "heartbeat"}])
shot(W("Abonne-toi"), set=room("school"), look="SPOOKY", actors=[A("moi_noire", [0, -1.4], face="scared", do="scared")], cam={"size": "close", "on": "moi_noire", "move": "push_in"},
     fx=[{"type": "title", "w": W("Abonne-toi"), "text": "PARTIE 3 ?", "y": 0.2, "size": 120}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
save("Ici, mentir fait pousser une fleur 🌸 (Partie 2)", S, ["moi", "moi_noire", "maman_chapeau", "maman_fleurs", "papa", "papa_jeune", "maire", "maire_fleurs"],
     ["Papa", "grenier", "trappe", "noire.", "menteur", "coiffeur.", "disparaît.", "protéger.", "voyage.", "pensais.", "Abonne-toi"],
     {"mood": "mystery", "stop_at_word": W("Je me suis jeté"), "level": 0.5})
