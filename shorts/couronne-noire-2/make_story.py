import sys, copy, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
def crowned(name, color="#f2c230"):
    c = copy.deepcopy(CAST[name]); c["hat"] = {"type": "crown", "color": color}; return c
CAST.update({"boulanger_roi": crowned("boulanger"), "mamie_reine": crowned("mamie"), "lea_reine": crowned("lea"),
             "moi_noire": crowned("moi", "#1c1820"),
             "inconnu": {"skin": "#2a2a30", "shirt": "#1c1a22", "shirt_detail": "robe", "shirt2": "#3a2a4a", "pants": "#1c1a22", "hat": {"type": "hood", "color": "#1c1a22"}, "cape": "#2a1a3a"},
             "vieuxroi": {"skin": "#e8c8a8", "shirt": "#3a2a4a", "shirt_detail": "robe", "shirt2": "#c8a83a", "pants": "#2a1a2a", "hair": {"style": "long", "color": "#eeeef2"},
                          "beard": "#f4f4f6", "mustache": "#f4f4f6", "hat": {"type": "crown", "color": "#f2c230"}, "cape": "#6a1a2a", "scale": 1.05}})
S = []
def shot(w, **k): S.append(dict(w=w, **k))
TOWER = dict(type="tower", at=[0, -14], w=3.2, h=12, color="#9a8a7a", roof=False)
CASTLE_N = dict(type="castle", night=True, gate_glow="#ffd84a", pieces=[TOWER, dict(type="window", at=[0, -12.3], y_offset=9, glow="#ffd84a")] +
                [dict(type="window", at=[x, -9.1], y_offset=y, glow="#ffd84a") for x, y in [(-8, 4.5), (-5.5, 3.2), (-11, 3.2), (6, 4.5), (8.5, 3.2), (11, 4.5), (-14, 4.5), (14, 3.2)]])
CASTLE_OPEN = dict(CASTLE_N, gate_open=0.8)
SLEEP_CAM = {"from": [-2.5, 1.8, -2.0], "to": [-3.6, 0.85, -3.9], "fov": 40, "end": {"from": [-2.8, 1.6, -2.6], "to": [-3.6, 0.85, -3.9], "fov": 36}}
# couloir des tableaux : cadres dorés au mur du fond, le « portrait » = le personnage figé devant le cadre
def frame(x, cover=False):
    p = [dict(type="box", at=[x, -4.42], w=1.9, h=2.7, d=0.08, y=0.25, color="#c8a83a"), dict(type="box", at=[x, -4.37], w=1.6, h=2.4, d=0.04, y=0.4, color="#3a2a3a")]
    if cover: p.append(dict(type="box", at=[x, -4.3], w=2.1, h=2.9, d=0.12, y=0.15, color="#141018"))
    return p
CANDLES = [dict(type="candle", at=[x, -3.9], y_offset=0.0) for x in (-5.0, -1.5, 1.5, 5.0)]
HALLWAY = room("hall", night=True, pieces=frame(-3.2) + frame(0) + frame(3.2) + CANDLES)
COVERED = room("hall", night=True, pieces=frame(0, cover=True) + [dict(type="candle", at=[-1.6, -3.9]), dict(type="candle", at=[1.6, -3.9])])
TOWER_ROOM = room("hall", night=True, pieces=[dict(type="chair", at=[0, -3.4], scale=1.9, color="#7a7a82"), dict(type="candle", at=[-1.8, -3.2]), dict(type="candle", at=[1.8, -3.2])])
TOWER_ROOM_W = TOWER_ROOM
def portrait(who, x=0, face="proud"):
    return [A(who, [x, -3.75], face=face, do="idle", yaw=0)]
PCAM = lambda x=0: {"from": [x, 1.9, 1.6], "to": [x, 1.6, -4.3], "fov": 40, "end": {"from": [x, 1.85, 0.6], "to": [x, 1.6, -4.3], "fov": 38}}
# rappel + accroche
shot(0, set=dict(type="street", night=True), look="SUNSET", actors=[A("moi_noire", [0, 0], do="scared", face="shocked")],
     cam={"size": "close", "on": "moi_noire", "move": "push_in", "aim_y": 0.25},
     fx=[{"type": "title", "t": 0, "dur": 2.4, "text": "ROI À VIE ?", "y": 0.16, "size": 140}], sfx=[{"w": 0, "kind": "sting", "gain": 0.7}])
shot(W("Moi je me suis réveillé"), set=room("home"), look="MORNING", actors=[A("moi_noire", [0, -2.0], do="look_around", face="worried")],
     cam={"size": "medium", "on": "moi_noire", "move": "push_in", "aim_y": 0.3}, sfx=[{"w": W("couronne noire"), "kind": "thud"}])
shot(W("Et au coucher du soleil"), set=CASTLE_N, look="NIGHT", actors=[A("inconnu", [0, -13.4], y=12, face_to=[0, 6], do="wave"), A("moi_noire", [0, 3], hidden=True)],
     cam={"from": [0, 1.6, 6], "to": [0, 11, -13.4], "fov": 40, "end": {"from": [0, 1.6, 5], "to": [0, 12.8, -13.4], "fov": 24}}, sfx=[{"w": W("fait signe"), "kind": "heartbeat"}])
shot(W("Personne n'est entré"), set=CASTLE_N, look="NIGHT", cam={"size": "establishing", "on": [0, -10], "move": "crane_up"},
     fx=[{"type": "title", "w": W("depuis cent ans"), "text": "100 ANS", "y": 0.16, "size": 150}], sfx=[{"w": W("depuis cent ans"), "kind": "bell"}])
# la couronne tire
shot(W("Mais la couronne me tirait"), set=dict(type="street", night=True), look="NIGHT", actors=[A("moi_noire", [-2.5, 0.5], to=[2.5, 0.5], face="scared")],
     cam={"size": "full", "on": "moi_noire", "move": "creep"}, fx=[{"type": "sparkles", "on": "moi_noire"}], sfx=[{"w": W("Comme un aimant"), "kind": "magic", "gain": 0.6}])
shot(W("Mes pieds avançaient"), set=dict(type="street", night=True), look="NIGHT", actors=[A("moi_noire", [0, 0], face="worried", do="shiver")],
     cam={"size": "close", "on": "moi_noire", "move": "push_in", "aim_y": 0.2})
shot(W("Sur le chemin"), set=dict(type="street", night=True), look="NIGHT", actors=[A("moi_noire", [0.9, 0.4], face_to="lea", face="surprised"), A("lea", [-4.5, 0.6], to=[-0.6, 0.4], speed=4.2, then="idle", face="worried")],
     cam={"size": "full", "on": ["moi_noire", "lea"], "move": "creep"}, sfx=[{"w": W("Léa", after=W("Sur le chemin")), "kind": "whoosh"}])
shot(W("Pardon d'avoir reculé"), set=dict(type="street", night=True), look="NIGHT", actors=[A("lea", [0, 0], do="talk", face="sad", talk=True, events=[{"w": W("Mais je ne te laisse"), "face": "determined", "do": "nod"}])],
     cam={"size": "close", "on": "lea", "move": "push_in"})
# le château s'ouvre
shot(W("La grande porte du château"), set=CASTLE_OPEN, look="NIGHT", actors=[A("moi_noire", [0.8, 1.5], face_to=[0, -10], face="scared"), A("lea", [-0.8, 1.5], face_to=[0, -10], face="scared")],
     cam={"from": [3.5, 1.4, 6.5], "to": [0, 2.4, -10], "fov": 44, "end": {"from": [3.0, 1.4, 5.0], "to": [0, 2.4, -10], "fov": 42}},
     fx=[{"type": "flash", "w": W("s'est ouverte"), "dur": 0.2}], sfx=[{"w": W("s'est ouverte"), "kind": "creak", "gain": 1.2}])
shot(W("Dedans tout était couvert"), set=HALLWAY, look="INDOOR_COOL", actors=[A("moi_noire", [0.7, 0.6], face_to=[0.5, 6], do="look_around", face="worried"), A("lea", [-0.7, 0.8], face_to=[-0.5, 6], face="scared")],
     cam={"size": "full", "on": ["moi_noire", "lea"], "angle": "front", "move": "push_in"}, fx=[{"type": "dust"}])
shot(W("Un long couloir de tableaux"), set=HALLWAY, look="INDOOR_WARM", actors=portrait("boulanger_roi", -3.2) + portrait("mamie_reine", 0) + portrait("lea_reine", 3.2),
     cam={"from": [-4.5, 1.8, 2.5], "to": [1.5, 1.6, -4.3], "fov": 50, "end": {"from": [-3.0, 1.8, 2.0], "to": [2.5, 1.6, -4.3], "fov": 46}}, fx=[{"type": "sparkles"}], sfx=[{"w": W("brillants"), "kind": "chime"}])
shot(W("Sur le premier tableau"), set=HALLWAY, look="INDOOR_WARM", actors=portrait("boulanger_roi", 0, "proud"), cam=PCAM(0))
shot(W("Puis Mamie Rose"), set=HALLWAY, look="INDOOR_WARM", actors=portrait("mamie_reine", 0, "smile"), cam=PCAM(0))
shot(W("Puis Léa"), set=HALLWAY, look="INDOOR_WARM", actors=portrait("lea_reine", 0, "smug"), cam=PCAM(0))
shot(W("Tous les rois d'un jour"), set=HALLWAY, look="INDOOR_WARM", actors=portrait("boulanger_roi", -3.2) + portrait("mamie_reine", 0) + portrait("lea_reine", 3.2),
     cam={"from": [5.0, 1.8, 1.5], "to": [-2.0, 1.6, -4.3], "fov": 52, "end": {"from": [3.6, 1.8, 1.0], "to": [-2.5, 1.6, -4.3], "fov": 48}})
shot(W("Léa a lu la date"), set=HALLWAY, look="INDOOR_COOL", actors=[A("lea", [0, -1.0], face_to=[0.4, -4.3], face="shocked", do="scared")],
     cam={"size": "close", "on": "lea", "move": "push_in"}, sfx=[{"w": W("toute blanche"), "kind": "sting", "gain": 0.6}])
st, cm = letter(["LÉA, REINE D'UN JOUR", "PEINT EN 1926"], color="#3a2a10", paper="#d8b860", night=True)
shot(W("Le tableau avait été peint"), set=st, look="INDOOR_WARM", cam=cm, fx=[{"type": "title", "w": W("il y a cent ans"), "text": "IL Y A 100 ANS", "y": 0.18, "size": 110}],
     sfx=[{"w": W("il y a cent ans"), "kind": "sting"}])
shot(W("Le château savait"), set=HALLWAY, look="INDOOR_COOL", actors=portrait("boulanger_roi", -3.2, "neutral") + portrait("mamie_reine", 0, "neutral") + portrait("lea_reine", 3.2, "neutral"),
     cam={"from": [-5.0, 1.8, 1.5], "to": [2.0, 1.6, -4.3], "fov": 52, "end": {"from": [-3.6, 1.8, 1.0], "to": [2.5, 1.6, -4.3], "fov": 48}}, sfx=[{"w": W("quel jour"), "kind": "heartbeat", "gain": 0.6}])
# le tableau caché
shot(W("Au bout du couloir"), set=COVERED, look="INDOOR_COOL", cam={"from": [0, 1.7, 3.0], "to": [0, 1.6, -4.3], "fov": 44, "end": {"from": [0, 1.7, 0.8], "to": [0, 1.6, -4.3], "fov": 40}},
     sfx=[{"w": W("drap noir"), "kind": "heartbeat"}])
shot(W("J'ai voulu le soulever"), set=COVERED, look="INDOOR_COOL", actors=[A("moi_noire", [0.5, -2.6], face_to=[0, -4.3], do="reach", face="determined"),
     A("lea", [-1.5, -1.6], face_to="moi_noire", face="worried", events=[{"w": W("Léa m'a retenu"), "to": [-0.4, -2.3], "then": "reach"}])],
     cam={"from": [3.6, 1.7, 0.4], "to": [-0.4, 1.2, -3.0], "fov": 46, "end": {"from": [3.2, 1.7, -0.2], "to": [-0.4, 1.2, -3.0], "fov": 44}})
shot(W("Pas maintenant"), set=COVERED, look="INDOOR_COOL", actors=[A("lea", [0, -1.0], do="talk", face="scared", talk=True, events=[{"w": W("Monte"), "do": "point_up"}])],
     cam={"size": "close", "on": "lea", "move": "push_in"})
# la tour
shot(W("L'escalier de la tour"), set=CASTLE_N, look="NIGHT", cam={"from": [3, 2, 4], "to": [0, 4, -14], "fov": 46, "end": {"from": [3, 3, 2], "to": [0, 12, -14], "fov": 40}},
     sfx=[{"w": W("On a monté toute la nuit"), "kind": "tick"}])
shot(W("En haut il y avait"), set=TOWER_ROOM, look="INDOOR_COOL", actors=[A("inconnu", [0, -3.4], y=0.42, do="sit", face_to=[0, 3]), A("moi_noire", [1.7, 0.2], face_to="inconnu", face="scared"), A("lea", [-1.7, 0.3], face_to="inconnu", face="scared")],
     cam={"from": [0, 2.3, 4.5], "to": [0, 1.2, -2.2], "fov": 50, "end": {"from": [0, 2.1, 3.2], "to": [0, 1.2, -2.2], "fov": 48}}, sfx=[{"w": W("un trône de pierre"), "kind": "thud"}])
shot(W("Elle a enlevé sa capuche"), set=TOWER_ROOM, look="INDOOR_COOL", actors=[A("inconnu", [0, -3.4], y=0.42, do="sit", face_to=[0, 3])],
     cam={"size": "close", "on": "inconnu", "move": "push_in", "aim_y": 0.1})
shot(W("C'était un vieil homme"), set=TOWER_ROOM, look="INDOOR_WARM", actors=[A("vieuxroi", [0, -3.4], y=0.42, do="sit", face="neutral", face_to=[0, 3])],
     cam={"size": "close", "on": "vieuxroi", "move": "push_in"}, fx=[{"type": "flash", "dur": 0.25}], sfx=[{"w": W("C'était un vieil homme"), "kind": "sting"}])
shot(W("Enfin"), set=TOWER_ROOM, look="INDOOR_WARM", actors=[A("vieuxroi", [0, -3.4], y=0.42, do="sit", face="smile", talk=True, face_to=[0, 3])],
     cam={"size": "medium", "on": "vieuxroi", "angle": "low", "move": "push_in"}, fx=[{"type": "sparkles", "on": "vieuxroi"}])
shot(W("Les couronnes dorées"), set="square", look="DREAM", actors=[A("boulanger_roi", [0, 0], do="cheer", face="happy")],
     crowd={"n": 12, "w": 7, "d": 2, "at": [0, -2.4], "face_to": "boulanger_roi", "do": ["cheer", "idle"], "face": ["happy", "amazed"], "kids": "mixed"},
     cam={"size": "full", "on": "boulanger_roi", "move": "orbit_left"}, fx=[{"type": "confetti"}], sfx=[{"w": W("Les couronnes dorées"), "kind": "magic"}])
shot(W("Il a toussé"), set=TOWER_ROOM, look="INDOOR_COOL", actors=[A("vieuxroi", [0, -3.4], y=0.42, do="sit", face="sad", talk=True, face_to=[0, 3])],
     cam={"size": "close", "on": "vieuxroi", "move": "push_in"})
shot(W("La couronne noire choisit"), set=TOWER_ROOM, look="INDOOR_COOL", actors=[A("moi_noire", [0, 0.5], face_to=[0, -3], do="scared", face="shocked")],
     cam={"size": "close", "on": "moi_noire", "move": "push_in", "aim_y": 0.25},
     fx=[{"type": "flash", "w": W("Pour toujours"), "dur": 0.2}, {"type": "title", "w": W("Pour toujours"), "text": "À VIE", "y": 0.16, "size": 150}], sfx=[{"w": W("Pour toujours"), "kind": "sting"}])
shot(W("J'ai crié non"), set=TOWER_ROOM_W, look="MORNING", actors=[A("moi_noire", [-1.0, 0.6], to=[2.4, -3.7], speed=4.2, face="scared", then="reach")],
     cam={"size": "full", "on": "moi_noire", "move": "creep"}, sfx=[{"w": W("J'ai crié non"), "kind": "whoosh"}])
# la ville endormie
shot(W("Le soleil se levait"), set="square", look="MORNING", cam={"size": "establishing", "on": [0, -4], "move": "crane_up"}, sfx=[{"w": W("aucun bruit"), "kind": "chime", "gain": 0.4}])
shot(W("Pas de réveil"), set="street", look="MORNING", cam={"size": "wide", "on": [0, -4], "move": "creep"}, fx=[{"type": "leaves"}])
shot(W("Personne dans les rues"), set=room("home"), look="MORNING", actors=[A("maman", [-3.6, -3.4], y=0.62, do="sleep")], cam=SLEEP_CAM)
shot(W("Le vieux roi a souri"), set=TOWER_ROOM_W, look="MORNING", actors=[A("vieuxroi", [0, -3.4], y=0.42, do="sit", face="smug", face_to=[0, 3])],
     cam={"size": "close", "on": "vieuxroi", "angle": "low", "move": "push_in"})
shot(W("Ce matin personne"), set=TOWER_ROOM_W, look="MORNING", actors=[A("vieuxroi", [0, -3.4], y=0.42, do="sit", face="evil", talk=True, face_to=[0, 3])],
     cam={"size": "medium", "on": "vieuxroi", "angle": "low", "move": "push_in"}, sfx=[{"w": W("personne ne se réveillera"), "kind": "heartbeat"}])
shot(W("tant que tu ne seras pas"), set=TOWER_ROOM_W, look="MORNING", cam={"from": [0, 1.3, 1.2], "to": [0, 1.4, -3.4], "fov": 40, "end": {"from": [0, 1.35, -0.6], "to": [0, 1.4, -3.4], "fov": 36}},
     fx=[{"type": "sparkles"}], sfx=[{"w": W("sur ce trône"), "kind": "sting"}])
shot(W("Abonne-toi"), set=TOWER_ROOM_W, look="MORNING", actors=[A("moi_noire", [0, 0], do="scared", face="shocked")], cam={"size": "close", "on": "moi_noire", "move": "push_in", "aim_y": 0.25},
     fx=[{"type": "title", "w": W("Abonne-toi"), "text": "PARTIE 3 ?", "y": 0.2, "size": 120}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
save("Ici, chaque matin quelqu'un se réveille roi 👑 (Partie 2)", S, ["boulanger_roi", "mamie_reine", "lea_reine", "moi_noire", "lea", "inconnu", "vieuxroi", "maman"],
     ["couronne", "noire.", "château.", "Léa.", "Léa", "roi.", "trône.", "toujours.", "cent", "Abonne-toi", "trois"],
     {"mood": "mystery", "stop_at_word": W("C'était un vieil homme"), "level": 0.5})
