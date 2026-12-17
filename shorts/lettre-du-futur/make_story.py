import sys; import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
S = []
def shot(w, **k): S.append(dict(w=w, **k))
CAKE = [dict(type="cake", at=[3.2, -1.4], y_offset=0.96)] if False else []
# règle
shot(0, set=room("home"), look="MORNING", actors=[A("moi", [0, -2.0], do="hold", holds="letter", face="happy")],
     cam={"size": "medium", "on": "moi", "move": "push_in"}, fx=[{"type": "confetti", "on": "moi"}], sfx=[{"w": 12, "kind": "pop"}])
shot(11, set=room("home"), look="MORNING", actors=[A("moi", [0, -2.0], do="hold_up", holds="letter", face="amazed")],
     cam={"size": "close", "on": "moi", "move": "push_in", "aim_y": 0.1}, fx=[{"type": "sparkles", "on": "moi"}], sfx=[{"w": 12, "kind": "chime"}])
shot(13, set=room("home", night=True), look="DREAM", actors=[A("moi_grand", [3.0, -2.2], yaw=-30, do="think", holds="letter", face="smile")],
     cam={"size": "medium", "on": "moi_grand", "move": "orbit_left"}, fx=[{"type": "tint", "color": "rgba(170,140,255,0.18)"}, {"type": "sparkles"}], sfx=[{"w": 18, "kind": "magic"}])
# exemples
shot(21, set="square", look="DAY_SUN", actors=[A("lea", [0, 0], do="hold", holds="letter", face="confused")],
     cam={"size": "medium", "on": "lea", "move": "push_in"})
st, cm = letter(["PRENDS TON", "PARAPLUIE", "MARDI."]); shot(33, set=st, look="INDOOR_WARM", cam=cm)
shot(37, set="street", look="OVERCAST", actors=[A("lea", [0, 0.5], do="hold_up", holds="book", face="smug")],
     crowd={"n": 8, "w": 7, "d": 2, "at": [0, -2.5], "do": ["shiver", "run"], "face": ["sad", "worried"], "kids": "mixed"},
     cam={"size": "full", "on": "lea", "move": "pull_out"}, fx=[{"type": "rain"}], sfx=[{"w": 40, "kind": "splash"}])
shot(44, set=room("bakery"), look="INDOOR_WARM", actors=[A("boulanger", [0.6, -2.6], do="hold", holds="letter", face="surprised")],
     cam={"size": "medium", "on": "boulanger", "move": "push_in"})
shot(49, set=room("bakery", pieces=[dict(type="bread", at=[-2.4 + (i % 4) * 0.5, -0.6 + (i // 4) * 0.01], y_offset=1.3 + (i // 4) * 0.15) for i in range(8)]), look="GOLDEN",
     actors=[A("boulanger", [0.6, -2.2], do="hands_hips", face="proud")],
     cam={"size": "full", "on": "boulanger", "move": "orbit_right"}, sfx=[{"w": 52, "kind": "ding"}])
shot(54, set=room("home", wall="#d8c8a0"), look="GOLDEN", actors=[A("papi", [0, -2.2], do="hold", holds="letter", face="proud")],
     cam={"size": "medium", "on": "papi", "move": "push_in"})
st, cm = letter(["COURAGE."], color="#b8323f", paper="#e8dcc0"); shot(65, set=st, look="GOLDEN", cam=cm, sfx=[{"w": 68, "kind": "chime"}])
# 7 h pile
shot(69, set=dict(type="square", hour=7, minute=0), look="MORNING", cam={"size": "establishing", "on": [0, -3], "move": "crane_up"}, sfx=[{"w": 74, "kind": "bell"}, {"w": 76, "kind": "bell"}])
shot(77, set="street", look="MORNING", actors=[], cam={"size": "close", "on": [0, -0.5], "move": "push_in", "aim_y": -0.6},
     fx=[{"type": "dust"}], sfx=[{"w": 81, "kind": "whoosh"}])
S[-1]["set"] = dict(type="street", pieces=[dict(type="mailbox", at=[0, -0.5])])
# Moi
shot(84, set=room("home", pieces=[dict(type="cake", at=[3.2, -1.4], y_offset=0.96)]), look="INDOOR_WARM", actors=[A("moi", [2.2, -1.9], yaw=-20, do="cheer", face="happy")],
     cam={"size": "full", "on": [2.6, -1.7], "move": "push_in"}, fx=[{"type": "confetti"}], sfx=[{"w": 88, "kind": "pop"}])
shot(89, set=room("home"), look="INDOOR_WARM", actors=[A("moi", [0, -2.0], do="cheer", face="laugh")], cam={"size": "medium", "on": "moi", "move": "push_in"}, fx=[{"type": "confetti", "on": "moi"}])
shot(91, set=dict(type="street", pieces=[dict(type="mailbox", at=[0.5, -0.4])]), look="MORNING", actors=[A("moi", [-0.4, 0.1], face_to="camera", do="hold_up", holds="letter", face="amazed")],
     cam={"size": "full", "on": [0, 0], "move": "push_in"}, fx=[{"type": "sparkles", "on": "moi"}], sfx=[{"w": 96, "kind": "ding"}])
st, cm = letter(["CHER MOA,", "SA VA ?", "C'EST TOA."], color="#2a4a9a"); shot(99, set=st, look="INDOOR_WARM", cam=cm)
shot(104, set=room("home"), look="INDOOR_WARM", actors=[A("moi", [0, -2.0], do="nod", holds="letter", face="smug")], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(108, set=room("home"), look="INDOOR_COOL", actors=[A("moi", [0, -2.0], do="hold", holds="letter", face="confused")], cam={"size": "medium", "on": "moi", "move": "orbit_right"})
st, cm = letter(["NE FAIS CONFIANCE", "À PERSONNE.", "MÊME PAS À MOI."], color="#a81e2a"); shot(113, set=st, look="DARK", cam=cm, fx=[{"type": "shake", "w": 118, "dur": 0.4, "amount": 0.03}], sfx=[{"w": 118, "kind": "sting"}])
# Maman
shot(122, set=room("home"), look="INDOOR_WARM", actors=[A("moi", [0.55, -1.8], face_to="maman", do="give", holds="letter", face="worried"), A("maman", [-0.55, -2.0], face_to="moi", face="neutral")],
     cam={"size": "full", "on": ["maman", "moi"], "move": "push_in"})
shot(128, set=room("home"), look="INDOOR_WARM", actors=[A("maman", [0, -2.0], face="smile", holds="letter")], cam={"size": "close", "on": "maman", "move": "push_in"})
shot(131, set=room("home"), look="INDOOR_WARM", actors=[A("maman", [0, -2.0], face="worried", holds="letter", head_yaw=30, events=[{"w": 134, "holds": None, "do": "look_around"}])],
     cam={"size": "medium", "on": "maman", "move": "creep"}, sfx=[{"w": 134, "kind": "swoosh_up"}])
# Léa
shot(140, set="street", look="SUNSET", actors=[A("lea", [-0.5, 0], face_to="moi", do="laugh", face="laugh"), A("moi", [0.5, 0.1], face_to="lea", face="worried")],
     cam={"size": "full", "on": ["lea", "moi"], "move": "push_in"})
shot(150, set="street", look="SUNSET", actors=[A("lea", [0, 0], face="smug", look=-0.5, head_yaw=-15)], cam={"size": "close", "on": "lea", "angle": "low", "move": "push_in"},
     sfx=[{"w": 153, "kind": "heartbeat", "gain": 0.6}])
# 2e lettre
shot(158, set=dict(type="street", pieces=[dict(type="mailbox", at=[0.5, -0.4])]), look="MORNING", actors=[A("moi", [-2.5, 0.4], to=[-0.2, 0.2], run=True, face="surprised")],
     cam={"size": "full", "on": [0, 0], "move": "creep"}, fx=[{"type": "sparkles"}])
shot(168, set=dict(type="street"), look="MORNING", actors=[A("moi", [0, 0], do="hold_up", holds="letter", face="shocked")], cam={"size": "close", "on": "moi", "move": "push_in"},
     fx=[{"type": "title", "w": 169, "text": "2", "y": 0.11, "size": 170}], sfx=[{"w": 169, "kind": "sting"}])
shot(171, set="square", look="OVERCAST", actors=[A("moi", [0, 1.2], yaw=180, holds="letter", do="hold_up", face="worried")],
     crowd={"n": 14, "w": 7, "d": 3, "at": [0, -1.5], "face_to": "moi", "do": ["scared", "point", "idle"], "face": ["shocked", "surprised", "scared"], "kids": "mixed"},
     cam={"size": "wide", "on": [0, -0.5], "move": "push_in"}, sfx=[{"w": 180, "kind": "thud"}])
st, cm = letter(["ILS SAVENT", "QUE TU SAIS."], color="#3a3a4a", paper="#e8e0cc", night=True)
shot(181, set=st, look="DARK", cam=cm, fx=[{"type": "shake", "amount": 0.015}], sfx=[{"w": 184, "kind": "heartbeat"}])
st, cm = letter(["CACHE LA", "PREMIÈRE LETTRE."], color="#a81e2a", paper="#e8e0cc", night=True); shot(189, set=st, look="DARK", cam=cm, fx=[{"type": "shake", "amount": 0.02}])
shot(193, set=room("home", night=True), look="DARK", actors=[A("moi", [0, -2.0], do="think", face="worried", holds="letter")], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(197, set=room("home", night=True, pieces=[dict(type="candle", at=[3.2, -1.4], y_offset=0.96)]), look="DARK",
     actors=[A("maman", [3.2, -2.3], yaw=0, do="hold", holds="letter", face="worried", look=0.6)],
     cam={"size": "medium", "on": "maman", "move": "push_in"}, sfx=[{"w": 198, "kind": "sting", "gain": 0.6}])
# 3e lettre
shot(201, set=dict(type="street", night=True, pieces=[dict(type="mailbox", at=[0, -0.5])]), look="NIGHT",
     cam={"size": "close", "on": [0, -0.5], "move": "push_in", "aim_y": -0.6}, fx=[{"type": "shake", "w": 209, "dur": 0.3, "amount": 0.04}], sfx=[{"w": 209, "kind": "crash", "gain": 0.7}])
shot(210, set=room("home", night=True), look="DARK", actors=[A("moi", [0, -2.0], do="hold_up", holds="letter", face="scared")], cam={"size": "medium", "on": "moi", "move": "push_in"},
     fx=[{"type": "title", "w": 211, "text": "3", "y": 0.11, "size": 170}], sfx=[{"w": 211, "kind": "sting"}])
st, cm = letter(["REGARDE DEHORS.", "MAINTENANT."], color="#c81e2a", paper="#f4ecd8", night=True)
shot(216, set=st, look="DARK", cam=cm, fx=[{"type": "shake", "w": 218, "dur": 0.4, "amount": 0.05}], sfx=[{"w": 218, "kind": "sting"}])
shot(219, set=room("home", night=True), look="NIGHT", actors=[A("moi", [2.3, -3.5], yaw=180, do="reach", face="scared")],
     cam={"from": [0.9, 1.4, -0.6], "to": [2.5, 1.7, -4.4], "fov": 42, "end": {"from": [1.2, 1.4, -1.4], "to": [2.5, 1.7, -4.4], "fov": 40}}, sfx=[{"w": 220, "kind": "swoosh_up"}])
TOWN = {"n": 22, "w": 9, "d": 6, "at": [0, -1.5], "face_to": "fenetre", "do": ["idle"], "face": ["neutral"], "kids": "mixed"}
WIN = A("fenetre", [0, 9], hidden=True)
shot(223, set=dict(type="street", night=True), look="NIGHT", actors=[WIN], crowd=TOWN,
     cam={"from": [0, 7.5, 8.5], "to": [0, 0.6, -1.5], "fov": 46, "end": {"from": [0, 6.5, 7.0], "to": [0, 0.6, -1.5], "fov": 42}}, fx=[{"type": "fireflies"}])
G = lambda: [WIN, A("lea", [-1.2, 0.8], face_to="fenetre", holds="letter", do="hold", face="neutral"), A("boulanger", [0.0, 0.4], face_to="fenetre", holds="letter", do="hold", face="neutral"),
             A("papi", [1.2, 0.8], face_to="fenetre", holds="letter", do="hold", face="neutral"), A("maman", [0.6, -0.6], face_to="fenetre", holds="letter", do="hold", face="neutral")]
shot(231, set=dict(type="street", night=True), look="NIGHT", actors=G(), crowd=TOWN, cam={"size": "full", "on": ["lea", "boulanger", "papi"], "angle": "high", "move": "push_in"},
     sfx=[{"w": 231, "kind": "heartbeat"}])
shot(236, set=dict(type="street", night=True), look="NIGHT", actors=G(), crowd=TOWN, cam={"size": "medium", "on": "lea", "angle": "high", "move": "push_in"})
shot(238, set=room("home", night=True), look="NIGHT", actors=[A("moi", [2.6, -3.3], yaw=0, do="scared", face="shocked")],
     cam={"size": "close", "on": "moi", "move": "push_in"}, fx=[{"type": "shake", "dur": 0.4, "amount": 0.04}], sfx=[{"w": 238, "kind": "sting"}])
shot(240, set=dict(type="street", night=True), look="NIGHT", actors=[WIN], crowd=TOWN,
     cam={"from": [0, 6.5, 7.0], "to": [0, 0.6, -1.5], "fov": 42, "end": {"from": [0, 6.0, 6.0], "to": [0, 0.6, -1.5], "fov": 40}},
     fx=[{"type": "title", "w": 240, "text": "PARTIE 2 ?", "y": 0.2, "size": 130}], sfx=[{"w": 240, "kind": "pop"}])
CAST["fenetre"] = CAST["moi"]
save("Ici, à dix ans, tu reçois une lettre du futur ✉️ (Partie 1)", S, ["moi", "moi_grand", "lea", "boulanger", "papi", "maman", "fenetre"],
     ["lettre", "lettre.", "futur.", "Léa", "Papi", "Maman.", "Maman", "Courage.", "deuxième", "troisième", "Abonne-toi", "deux", "personne.", "dehors."],
     {"mood": "mystery", "stop_at_word": 216, "level": 0.5})
