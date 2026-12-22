import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
S = []
def shot(w, **k): S.append(dict(w=w, **k))
NIGHT_ST = dict(type="street", night=True)
HOME_N = room("home", night=True)
HOLE = [dict(type="box", at=[0, -6], w=3.2, h=0.03, d=3.2, y=0.01, color="#4a0a04", glow=0.5), dict(type="box", at=[0, -4.3], w=3.6, h=0.25, d=0.3, color="#7a7268", texture="stone"),
        dict(type="box", at=[0, -7.7], w=3.6, h=0.25, d=0.3, color="#7a7268", texture="stone"), dict(type="box", at=[-1.75, -6], w=0.3, h=0.25, d=3.6, color="#7a7268", texture="stone"),
        dict(type="box", at=[1.75, -6], w=0.3, h=0.25, d=3.6, color="#7a7268", texture="stone"), dict(type="box", at=[0, -5.0], w=2.6, h=0.03, d=0.6, y=0.02, color="#5a524a")]
SQ_HOLE = dict(type="square", night=True, fountain=False, hour=0, minute=0, pieces=HOLE)
random.seed(4)
HANDS = [dict(type="box", at=[round(random.uniform(-1.7, 1.7), 2), -4.18], w=0.22, h=0.26, d=0.02, y=round(random.uniform(0.4, 3.6), 2), color="#f2dcc0") for _ in range(46)]
def under(open_=False):
    p = [dict(type="box", at=[0, -4.45], w=5.0, h=4.9, d=0.2, y=0, color="#a8987e"), dict(type="box", at=[0, -4.32], w=4.2, h=4.3, d=0.24, y=0.2, color="#3e3630")] + HANDS
    p.append(dict(type="box", at=[0, -4.17], w=0.14 if not open_ else 0.4, h=4.0, d=0.02, y=0.2, color="#ff2a1a" if open_ else "#1a1410", glow=1.6 if open_ else None))
    p += [dict(type="candle", at=[x, -3.6]) for x in (-3.0, 3.0)]
    return room("hall", night=True, pieces=p)
UNDER = under(); UNDER_OPEN = under(True)
RED = {"type": "tint", "color": "rgba(255,40,20,0.18)"}
# accroche
shot(0, set=NIGHT_ST, look="NIGHT", actors=[A("lea", [0, 0], face="sleepy", face_to="camera")], cam={"size": "close", "on": "lea", "move": "push_in"},
     fx=[{"type": "title", "t": 0, "dur": 2.4, "text": "NE TOUCHE PAS", "y": 0.16, "size": 130}], sfx=[{"w": 0, "kind": "sting", "gain": 0.7}])
shot(W("Ce soir je n'ai pas bu"), set=HOME_N, look="NIGHT", actors=[A("moi", [0, -1.0], face="determined")], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(W("Et à minuit moins une"), set=HOME_N, look="NIGHT", cam={"from": [1.6, 2.0, -0.6], "to": [2.6, 2.3, -4.5], "fov": 42, "end": {"from": [2.0, 2.1, -2.0], "to": [2.6, 2.3, -4.5], "fov": 40}},
     fx=[{"type": "title", "w": W("Et à minuit moins une"), "text": "23:59", "y": 0.3, "size": 150}], sfx=[{"w": W("a tapé"), "kind": "click", "gain": 1.2}, {"w": W("a tapé") + 1, "kind": "click", "gain": 1.2}])
shot(W("Ouvre"), set=NIGHT_ST, look="NIGHT", actors=[A("lea", [0, 0], face="sleepy", face_to="camera", talk=True)], cam={"size": "close", "on": "lea", "move": "push_in", "dist": 0.85},
     sfx=[{"w": W("Ouvre"), "kind": "heartbeat"}])
shot(W("Ce n'était pas sa voix"), set=HOME_N, look="NIGHT", actors=[A("moi", [0, -1.0], face="scared", do="shiver")], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(W("Je n'ai pas ouvert"), set=HOME_N, look="NIGHT", actors=[A("moi", [1.8, -2.4], face="worried", face_to=[2.6, -4.5])], cam={"size": "medium", "on": "moi", "angle": "front_right", "move": "push_in"})
st, cm = letter(["X X X X X X X", "X X X X X X X", "X X X X X  . . ."], color="#c8323a", paper="#f7d8b8", night=True)
shot(W("Il n'y avait pas de nouvelle croix"), set=st, look="INDOOR_COOL", cam=cm, sfx=[{"w": W("pas de nouvelle croix"), "kind": "sting", "gain": 0.6}])
shot(W("Léa s'était endormie"), set=NIGHT_ST, look="NIGHT", actors=[A("lea", [0, 0], face="sleepy", face_to="camera")], cam={"size": "close", "on": "lea", "move": "push_in", "dist": 0.8},
     fx=[{"type": "title", "w": W("endormie"), "text": "ENDORMIE", "y": 0.16, "size": 140}])
shot(W("Tu es le dernier enfant"), set=NIGHT_ST, look="NIGHT", actors=[A("lea", [0, 0], face="evil", face_to="camera", talk=True)], cam={"size": "close", "on": "lea", "angle": "low", "move": "push_in"},
     fx=[{"type": "tint", "color": "rgba(140,60,255,0.15)"}], sfx=[{"w": W("le dernier enfant"), "kind": "heartbeat"}])
shot(W("Viens à la fontaine"), set=NIGHT_ST, look="NIGHT", actors=[A("lea", [0, 0], face="evil", face_to="camera", talk=True, events=[{"w": W("Viens à la fontaine"), "do": "point"}])],
     cam={"size": "medium", "on": "lea", "move": "push_in"}, fx=[{"type": "tint", "color": "rgba(140,60,255,0.15)"}], sfx=[{"w": W("jamais ton amie"), "kind": "sting"}])
shot(W("Puis Léa a fait demi-tour"), set=NIGHT_ST, look="NIGHT", actors=[A("lea", [0, 0.5], to=[0, -5.5], speed=0.9, face="sleepy")], cam={"size": "full", "on": "lea", "move": "creep"}, fx=[{"type": "snow"}])
shot(W("Minuit a sonné"), set=dict(type="square", night=True, hour=0, minute=0), look="NIGHT", cam={"size": "establishing", "on": [9, -13], "move": "push_in"},
     fx=[{"type": "title", "w": W("Minuit a sonné"), "text": "00:00", "y": 0.3, "size": 150}], sfx=[{"w": W("Minuit a sonné"), "kind": "bell"}])
shot(W("Toutes les portes de la ville"), set=NIGHT_ST, look="NIGHT", cam={"size": "wide", "on": [0, -9], "move": "pan_right"}, sfx=[{"w": W("se sont ouvertes"), "kind": "creak"}, {"w": W("En même temps"), "kind": "creak", "gain": 0.7}])
shot(W("Et les enfants sont sortis"), set=NIGHT_ST, look="NIGHT", crowd={"n": 12, "w": 8, "d": 3, "at": [0, -1.5], "do": ["walk"], "face": ["sleepy"], "kids": True, "yaw": 90},
     cam={"size": "wide", "on": [0, -1.5], "move": "creep"})
shot(W("Ils marchaient en ligne"), set=NIGHT_ST, look="NIGHT", crowd={"n": 10, "w": 2, "d": 10, "at": [0, -1.5], "do": ["walk"], "face": ["sleepy"], "kids": True},
     cam={"from": [0, 7.0, 8.0], "to": [0, 0.6, -3.0], "fov": 46, "end": {"from": [0, 6.2, 6.5], "to": [0, 0.6, -3.0], "fov": 42}})
shot(W("Je suis descendu par la fenêtre"), set=NIGHT_ST, look="NIGHT", actors=[A("moi", [3.0, 2.0], to=[0.5, 0.4], speed=1.6, face="determined")],
     crowd={"n": 6, "w": 6, "d": 1, "at": [-2.5, -0.5], "do": ["walk"], "face": ["sleepy"], "kids": True, "yaw": 90},
     cam={"from": [5.5, 1.7, 5.0], "to": [1.0, 0.9, 0.6], "fov": 46, "end": {"from": [5.0, 1.7, 4.4], "to": [0.8, 0.9, 0.6], "fov": 44}})
shot(W("Et j'ai fermé les yeux"), set=NIGHT_ST, look="NIGHT", actors=[A("moi", [0, 0], face="sleepy", do="walk")], cam={"size": "close", "on": "moi", "move": "push_in"},
     sfx=[{"w": W("Presque"), "kind": "heartbeat", "gain": 0.6}])
# le trou
shot(W("Sur la place la fontaine"), set=SQ_HOLE, look="NIGHT", crowd={"n": 10, "w": 6, "d": 2, "at": [0, -2.0], "do": ["idle"], "face": ["sleepy"], "kids": True},
     cam={"size": "establishing", "on": [0, -5], "move": "crane_up"}, sfx=[{"w": W("n'était plus là"), "kind": "sting", "gain": 0.6}])
shot(W("À sa place il y avait un trou"), set=SQ_HOLE, look="NIGHT", cam={"from": [0, 4.6, 1.0], "to": [0, 0, -6], "fov": 50, "end": {"from": [0, 4.2, -0.5], "to": [0, 0, -6], "fov": 48}},
     fx=[{"type": "tint", "color": "rgba(255,60,20,0.12)"}], sfx=[{"w": W("sous la terre"), "kind": "heartbeat"}])
shot(W("On est descendus"), set=UNDER, look="DARK", crowd={"n": 8, "w": 2, "d": 6, "at": [0, 0.5], "do": ["walk"], "face": ["sleepy"], "kids": True},
     cam={"from": [2.5, 2.4, 4.5], "to": [0, 1.0, -2.0], "fov": 48, "end": {"from": [2.0, 2.2, 3.5], "to": [0, 1.0, -2.0], "fov": 46}}, fx=[RED, {"type": "dust"}])
# la porte
shot(W("Tout en bas il y avait une porte"), set=UNDER, look="INDOOR_COOL", cam={"from": [0, 2.0, 3.5], "to": [0, 2.0, -4.3], "fov": 50, "end": {"from": [0, 2.0, 2.0], "to": [0, 2.0, -4.3], "fov": 48}},
     fx=[RED], sfx=[{"w": W("Une immense porte ronde"), "kind": "thud"}])
shot(W("Et elle était couverte"), set=UNDER, look="INDOOR_COOL", cam={"from": [0.4, 2.0, -2.2], "to": [0, 2.0, -4.3], "fov": 40, "end": {"from": [0.2, 2.0, -3.0], "to": [0, 2.0, -4.3], "fov": 38}},
     fx=[RED], sfx=[{"w": W("Des centaines de traces"), "kind": "sting", "gain": 0.6}])
shot(W("Les enfants avançaient"), set=UNDER, look="INDOOR_COOL", actors=[A("lea", [-1.2, -1.6], face="sleepy", face_to=[0, -4.4])],
     crowd={"n": 5, "w": 1, "d": 3, "at": [0.6, -1.0], "do": ["idle"], "face": ["sleepy"], "kids": True},
     cam={"from": [3.6, 1.7, 1.0], "to": [-0.2, 1.2, -3.4], "fov": 48, "end": {"from": [3.2, 1.7, 0.4], "to": [-0.2, 1.2, -3.4], "fov": 46}}, fx=[RED])
shot(W("Derrière la porte la voix"), set=UNDER, look="INDOOR_COOL", cam={"size": "wide", "on": [0, -4.3], "move": "push_in"},
     fx=[RED, {"type": "shake", "w": W("Pas celui-là"), "dur": 0.4, "amount": 0.03}], sfx=[{"w": W("grondait"), "kind": "thud", "gain": 1.2}])
shot(W("Puis c'était le tour de Léa"), set=UNDER, look="INDOOR_COOL", actors=[A("lea", [0.2, -3.0], face="sleepy", face_to=[0, -4.4], do="reach")],
     cam={"from": [2.6, 1.6, -1.2], "to": [0, 1.3, -3.6], "fov": 44, "end": {"from": [2.2, 1.6, -1.8], "to": [0, 1.3, -3.6], "fov": 42}}, fx=[RED])
shot(W("Je n'ai pas réfléchi"), set=UNDER, look="INDOOR_COOL", actors=[A("lea", [0.2, -3.0], face="sleepy", face_to=[0, -4.4], do="reach"), A("moi", [-3.5, -0.5], to=[-0.5, -2.7], speed=4.5, then="reach", face="determined")],
     cam={"from": [3.4, 1.7, 1.2], "to": [-0.5, 1.2, -2.6], "fov": 50, "end": {"from": [3.0, 1.7, 0.6], "to": [-0.3, 1.2, -2.8], "fov": 48}}, fx=[RED], sfx=[{"w": W("J'ai couru"), "kind": "whoosh"}])
shot(W("Une seconde Léa a ouvert"), set=UNDER, look="INDOOR_COOL", actors=[A("lea", [0, -1.4], face="surprised", face_to=[0, 3])], cam={"size": "close", "on": "lea", "move": "push_in"},
     fx=[{"type": "flash", "dur": 0.15}], sfx=[{"w": W("a ouvert les yeux"), "kind": "ding"}])
shot(W("Ne touche pas la porte"), set=UNDER, look="INDOOR_COOL", actors=[A("lea", [0, -1.4], face="scared", face_to=[0, 3], talk=True)], cam={"size": "close", "on": "lea", "move": "push_in", "dist": 0.9},
     fx=[{"type": "title", "w": W("Il lui faut un enfant"), "text": "UN ENFANT RÉVEILLÉ", "y": 0.16, "size": 95}], sfx=[{"w": W("Il lui faut un enfant"), "kind": "heartbeat"}])
shot(W("J'ai baissé les yeux"), set=UNDER, look="INDOOR_COOL", actors=[A("moi", [0, -1.4], face="worried", face_to=[0, 3])], cam={"size": "close", "on": "moi", "angle": "high", "move": "push_in"}, fx=[RED])
shot(W("Pour ne pas tomber"), set=UNDER, look="INDOOR_COOL", actors=[A("moi", [0.6, -3.2], face="shocked", face_to=[0.6, -4.4], do="reach")],
     cam={"from": [2.4, 1.5, -1.4], "to": [0.6, 1.3, -4.0], "fov": 42, "end": {"from": [2.0, 1.5, -2.0], "to": [0.6, 1.3, -4.0], "fov": 40}}, fx=[RED], sfx=[{"w": W("sur la pierre"), "kind": "sting"}])
shot(W("La porte s'est mise à trembler"), set=UNDER_OPEN, look="DARK", actors=[A("moi", [0.9, -2.2], face="shocked", face_to=[0, -4.4], do="scared"), A("lea", [-0.9, -2.0], face="scared", face_to=[0, -4.4])],
     cam={"size": "wide", "on": [0, -3.6], "move": "push_in"}, fx=[{"type": "shake", "dur": 1.0, "amount": 0.04}, {"type": "flash", "w": W("Une lumière rouge"), "dur": 0.25}, RED],
     sfx=[{"w": W("trembler"), "kind": "thud", "gain": 1.2}, {"w": W("Une lumière rouge"), "kind": "sting"}])
shot(W("Et la voix a ri"), set=UNDER_OPEN, look="DARK", cam={"from": [0, 2.0, 2.0], "to": [0, 2.0, -4.3], "fov": 50, "end": {"from": [0, 2.0, 0.6], "to": [0, 2.0, -4.3], "fov": 48}},
     fx=[RED, {"type": "sparkles"}], sfx=[{"w": W("tout doucement"), "kind": "heartbeat"}])
shot(W("Merci Ça fait trois cents ans"), set=UNDER_OPEN, look="DARK", actors=[A("moi", [0, -1.6], face="shocked", face_to=[0, 3], do="scared")], cam={"size": "close", "on": "moi", "move": "push_in"},
     fx=[RED, {"type": "title", "w": W("trois cents ans"), "text": "300 ANS", "y": 0.16, "size": 150}], sfx=[{"w": W("trois cents ans"), "kind": "sting"}])
shot(W("Abonne-toi"), set=UNDER_OPEN, look="DARK", actors=[A("moi", [0, -1.6], do="scared", face="shocked")], cam={"size": "close", "on": "moi", "move": "push_in", "dist": 1.1},
     fx=[RED, {"type": "title", "w": W("Abonne-toi"), "text": "PARTIE 4 ?", "y": 0.2, "size": 120}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
save("Ici, à minuit, tout le monde doit dormir 🌙 (Partie 3)", S, ["moi", "lea", "maman"],
     ["minuit", "Minuit", "Léa", "Ouvre.", "fontaine.", "enfants", "porte", "réveillé.", "pierre.", "Merci.", "Abonne-toi", "quatre"],
     {"mood": "mystery", "stop_at_word": W("La porte s'est mise à trembler"), "level": 0.5})
