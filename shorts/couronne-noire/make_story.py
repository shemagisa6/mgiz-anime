import sys, copy; import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
def crowned(name, color="#f2c230"):
    c = copy.deepcopy(CAST[name]); c["hat"] = {"type": "crown", "color": color}; return c
CAST.update({"papi_nu": dict(CAST["papi"], glasses=False), "boulanger_roi": crowned("boulanger"), "mamie_reine": crowned("mamie"), "lea_reine": crowned("lea"),
             "moi_noire": crowned("moi", "#1c1820"),
             "inconnu": {"skin": "#2a2a30", "shirt": "#1c1a22", "shirt_detail": "robe", "shirt2": "#3a2a4a", "pants": "#1c1a22", "hat": {"type": "hood", "color": "#1c1a22"}, "cape": "#2a1a3a"}})
S = []
def shot(w, **k): S.append(dict(w=w, **k))
TOWER = dict(type="tower", at=[0, -14], w=3.2, h=12, color="#9a8a7a", roof=False)
CASTLE_N = dict(type="castle", night=True, gate_glow="#ffd84a", pieces=[TOWER, dict(type="window", at=[0, -12.3], y_offset=9, glow="#ffd84a")] +
                [dict(type="window", at=[x, -9.1], y_offset=y, glow="#ffd84a") for x, y in [(-8, 4.5), (-5.5, 3.2), (-11, 3.2), (6, 4.5), (8.5, 3.2), (11, 4.5), (-14, 4.5), (14, 3.2)]])
CASTLE_D = dict(type="castle", gate_open=0, pieces=[TOWER])
SLEEP_CAM = {"from": [-2.5, 1.8, -2.0], "to": [-3.6, 0.85, -3.9], "fov": 40, "end": {"from": [-2.8, 1.6, -2.6], "to": [-3.6, 0.85, -3.9], "fov": 36}}
def SCHOOL(): return room("school", furnish=False, pieces=[dict(type="box", at=[0, -4.3], w=5, h=2, d=0.1, y=1.2, color="#2f4a3a"), dict(type="table", at=[-3.2, -0.6], w=1.6, d=0.9), dict(type="table", at=[3.2, -0.6], w=1.6, d=0.9)])
# règle
shot(0, set=room("home"), look="MORNING", actors=[A("boulanger_roi", [-3.6, -2.95], y=0.62, do="sleep")],
     cam={"from": [-2.7, 2.5, -2.3], "to": [-3.6, 0.9, -3.65], "fov": 44, "end": {"from": [-2.9, 2.3, -2.6], "to": [-3.6, 0.9, -3.7], "fov": 40}}, sfx=[{"w": 10, "kind": "magic"}],
     fx=[{"type": "sparkles", "on": "boulanger_roi"}])
shot(14, set=dict(type="castle"), look="DAY_SUN", actors=[A("boulanger_roi", [0, 0], do="cheer", face="proud")],
     crowd={"n": 14, "w": 8, "d": 3, "at": [0, -3.2], "face_to": "boulanger_roi", "do": ["cheer", "bow", "idle"], "face": ["happy", "amazed"], "kids": "mixed"},
     cam={"size": "full", "on": "boulanger_roi", "angle": "low", "move": "push_in"}, sfx=[{"w": 21, "kind": "bell"}])
shot(22, set=room("bakery"), look="GOLDEN", actors=[A("boulanger_roi", [0.6, -2.6], do="point_up", face="happy", talk=True)],
     cam={"size": "medium", "on": "boulanger_roi", "aim_y": 0.45, "move": "push_in"})
shot(29, set="square", look="DAY_SUN", actors=[A("boulanger_roi", [0, -0.5], do="give", holds="bread", face="laugh")],
     crowd={"n": 10, "w": 6, "d": 2, "at": [0, -2.4], "face_to": "boulanger_roi", "do": ["cheer", "eat"], "face": ["happy", "love"], "kids": "mixed"},
     cam={"size": "full", "on": "boulanger_roi", "move": "orbit_left"}, fx=[{"type": "confetti"}], sfx=[{"w": 30, "kind": "pop"}])
shot(35, set="square", look="MORNING", actors=[A("mamie_reine", [0, 0], do="point", face="determined", talk=True)],
     cam={"size": "medium", "on": "mamie_reine", "aim_y": 0.45, "move": "push_in"})
shot(44, set=dict(type="street", night=False), look="MORNING", crowd={"n": 10, "w": 8, "d": 3, "at": [0, 0], "do": ["sleep"], "face": ["sleepy"], "kids": "mixed"},
     cam={"size": "wide", "on": [0, 0], "angle": "high", "move": "crane_up"}, sfx=[{"w": 48, "kind": "boing", "gain": 0.6}])
shot(51, set=SCHOOL(), look="INDOOR_WARM", actors=[A("lea_reine", [0, -2.6], do="hands_hips", face="smug")],
     cam={"size": "medium", "on": "lea_reine", "aim_y": 0.45, "move": "push_in"})
shot(56, set=SCHOOL(), look="INDOOR_WARM", actors=[A("lea_reine", [0, -1.2], do="cheer", face="happy")],
     crowd={"n": 10, "w": 6, "d": 1.4, "at": [0, -3.2], "face_to": "lea_reine", "kids": "kids", "do": ["cheer", "jump"], "face": ["happy", "laugh"]},
     cam={"size": "full", "on": [0, -2.0], "move": "push_in"}, fx=[{"type": "confetti"}], sfx=[{"w": 59, "kind": "ding"}])
# la règle et le mystère
shot(62, set=dict(type="square", night=False), look="SUNSET", actors=[A("lea_reine", [0, 0], do="idle", face="worried", look=0.5)],
     cam={"size": "full", "on": "lea_reine", "angle": "low", "move": "push_in"}, sfx=[{"w": 79, "kind": "chime"}])
shot(80, set="square", look="GOLDEN", actors=[A("lea_reine", [0, 0], do="idle", face="proud")],
     cam={"size": "close", "on": "lea_reine", "move": "push_in", "aim_y": 0.3}, fx=[{"type": "sparkles", "on": "lea_reine"}], sfx=[{"w": 90, "kind": "magic", "gain": 0.6}])
# Moi
shot(92, set=room("home"), look="INDOOR_COOL", actors=[A("moi", [0, -2.0], do="sad", face="sad")], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(99, set=room("home"), look="INDOOR_COOL", actors=[A("moi", [0, -2.0], do="shrug", face="bored")], cam={"size": "medium", "on": "moi", "move": "orbit_right"},
     fx=[{"type": "title", "w": 103, "text": "10 ANS", "y": 0.14, "size": 150}], sfx=[{"w": 103, "kind": "tick"}])
shot(106, set=room("home"), look="MORNING", actors=[A("moi_noire", [-3.6, -2.95], y=0.62, do="sleep")],
     cam={"from": [-2.7, 2.5, -2.3], "to": [-3.6, 0.9, -3.65], "fov": 44, "end": {"from": [-2.9, 2.3, -2.6], "to": [-3.6, 0.9, -3.7], "fov": 40}})
shot(109, set=room("home"), look="MORNING", actors=[A("moi_noire", [0, -2.0], do="look_around", face="confused", events=[{"w": 122, "do": "cheer", "face": "happy"}])],
     cam={"size": "medium", "on": "moi_noire", "move": "push_in", "aim_y": 0.3}, sfx=[{"w": 123, "kind": "ding"}])
shot(124, set=room("home"), look="INDOOR_COOL", actors=[A("moi_noire", [0, -2.0], face="shocked", do="scared")],
     cam={"size": "close", "on": "moi_noire", "move": "push_in", "aim_y": 0.3}, fx=[{"type": "flash", "w": 131, "dur": 0.25}], sfx=[{"w": 131, "kind": "sting"}])
# la rue
shot(132, set="street", look="OVERCAST", actors=[A("moi_noire", [0, 1.0], yaw=180, do="idle", face="worried")],
     crowd={"n": 14, "w": 8, "d": 3, "at": [0, -2], "face_to": "moi_noire", "do": ["scared", "idle"], "face": ["scared", "worried", "shocked"], "kids": "mixed"},
     cam={"size": "wide", "on": [0, -0.5], "angle": "high", "move": "push_in"}, sfx=[{"w": 142, "kind": "whoosh"}])
shot(143, set=dict(type="street", pieces=[dict(type="house", at=[0, -3.5], w=4, d=3, text="MAIRIE")]), look="OVERCAST", actors=[A("maire", [0, -1.7], do="scared", face="scared")],
     cam={"size": "full", "on": "maire", "move": "push_in"}, sfx=[{"w": 146, "kind": "thud"}])
shot(149, set="street", look="OVERCAST", actors=[A("lea", [0, -0.4], face_to="moi_noire", do="scared", face="worried", events=[{"w": 151, "to": [0.4, -1.6]}]), A("moi_noire", [0.3, 1.2], face_to="lea", face="sad")],
     cam={"size": "medium", "on": "lea", "ots": "moi_noire"})
# Papi
shot(153, set=room("home", wall="#d8c8a0"), look="INDOOR_WARM", actors=[A("papi", [0, -2.2], do="think", face="shocked")], cam={"size": "close", "on": "papi", "move": "push_in"})
shot(161, set=room("home", wall="#d8c8a0", night=True, pieces=[dict(type="candle", at=[0.7, -1.6], y_offset=0.9)]), look="DARK",
     actors=[A("papi_nu", [0, -2.2], do="talk", face="worried", talk=True)], cam={"size": "medium", "on": "papi_nu", "angle": "low", "move": "push_in"}, sfx=[{"w": 163, "kind": "heartbeat", "gain": 0.6}])
shot(170, set=dict(type="castle", gate_open=0), look="OVERCAST", cam={"size": "establishing", "on": [0, -10], "move": "crane_up"}, sfx=[{"w": 176, "kind": "sting", "gain": 0.7}])
shot(177, set=CASTLE_D, look="OVERCAST", actors=[A("moi_noire", [0.6, 2], yaw=180, face="worried")], cam={"from": [1.2, 1.6, 7.5], "to": [0, 4.5, -10], "fov": 46, "end": {"from": [1.0, 1.6, 6.0], "to": [0, 4.5, -10], "fov": 44}},
     fx=[{"type": "title", "w": 184, "text": "100 ANS", "y": 0.14, "size": 150}], sfx=[{"w": 183, "kind": "creak"}])
# coucher du soleil
shot(186, set="street", look="SUNSET", actors=[A("moi_noire", [0, 0], do="reach", face="determined", events=[{"w": 195, "do": "shiver", "face": "scared"}])],
     cam={"size": "medium", "on": "moi_noire", "aim_y": 0.45, "move": "push_in"}, fx=[{"type": "shake", "w": 195, "dur": 0.4, "amount": 0.03}], sfx=[{"w": 195, "kind": "thud"}])
shot(200, set=CASTLE_N, look="NIGHT", actors=[A("moi_noire", [0.6, 3], yaw=180, face="scared")], cam={"from": [1.2, 1.5, 9], "to": [0, 5, -10], "fov": 48, "end": {"from": [1.1, 1.5, 7.5], "to": [0, 5, -10], "fov": 46}},
     fx=[{"type": "flash", "w": 202, "dur": 0.2}], sfx=[{"w": 202, "kind": "magic"}, {"w": 210, "kind": "ding"}, {"w": 211, "kind": "ding"}, {"w": 212, "kind": "ding"}])
shot(210, set=CASTLE_N, look="NIGHT", cam={"from": [-7.6, 3.2, 1.5], "to": [-8.2, 3.9, -9.1], "fov": 52, "end": {"from": [-4.5, 3.2, 1.5], "to": [-5.2, 3.9, -9.1], "fov": 52}})
shot(213, set=CASTLE_N, look="NIGHT", actors=[A("inconnu", [0, -13.4], y=12, face_to="moi_noire", do="wave"), A("moi_noire", [0, 3], hidden=True)],
     cam={"from": [0, 1.6, 6], "to": [0, 11, -13.4], "fov": 40, "end": {"from": [0, 1.6, 5], "to": [0, 12.8, -13.4], "fov": 22}}, sfx=[{"w": 222, "kind": "heartbeat"}])
shot(222, set=CASTLE_N, look="NIGHT", actors=[A("inconnu", [0, -13.4], y=12, face_to="moi_noire", do="wave", face="smile"), A("moi_noire", [0, 3], hidden=True)],
     cam={"from": [0, 13.4, -9.4], "to": [0, 13.3, -13.4], "fov": 40, "end": {"from": [0, 13.4, -10.4], "to": [0, 13.3, -13.4], "fov": 38}}, sfx=[{"w": 227, "kind": "sting"}])
shot(228, set=CASTLE_N, look="NIGHT", actors=[A("moi_noire", [0.6, 3], yaw=180, do="scared", face="scared"), A("inconnu", [0, -13.4], y=12, face_to="moi_noire", do="wave")], cam={"from": [1.3, 1.5, 8], "to": [0, 6, -10], "fov": 50, "end": {"from": [1.2, 1.5, 7], "to": [0, 6, -10], "fov": 48}},
     fx=[{"type": "title", "w": 228, "text": "PARTIE 2 ?", "y": 0.2, "size": 130}], sfx=[{"w": 228, "kind": "pop"}])
save("Ici, chaque matin quelqu'un se réveille roi 👑 (Partie 1)", S, ["boulanger_roi", "mamie_reine", "lea_reine", "moi", "moi_noire", "lea", "maire", "papi", "papi_nu", "inconnu"],
     ["couronne", "couronne.", "roi.", "Léa.", "Léa", "Papi", "Mamie", "Rose.", "noire.", "noire…", "château.", "dorée.", "Abonne-toi", "deux", "boulanger."],
     {"mood": "mystery", "stop_at_word": 200, "level": 0.5})
