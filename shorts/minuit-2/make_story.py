import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["voisin1"] = {"skin": "#c68a5a", "shirt": "#3a6a9a", "shirt_detail": "buttons", "pants": "#2a2a3a", "hair": {"style": "short", "color": "#1a1a1a"}}
CAST["voisin2"] = {"skin": "#f2c79b", "shirt": "#9a3a5a", "shirt_detail": "collar", "pants": "#3a3a3a", "hair": {"style": "long", "color": "#c8a050"}}
CAST["voisin3"] = {"skin": "#8a5a3a", "shirt": "#5a8a4a", "shirt_detail": "vest", "shirt2": "#3a3a2a", "pants": "#4a3a2a", "hair": {"style": "bald"}, "beard": "#2a1a10"}
S = []
def shot(w, **k): S.append(dict(w=w, **k))
NIGHT_ST = dict(type="street", night=True)
SQ_N = dict(type="square", night=True)
ADULTS = ["maman", "boulanger", "mamie", "papi", "maire", "voisin1", "voisin2", "voisin3"]
def ring(face="sleepy", face_to="lea", do="idle", r=2.3, cx=0.0, cz=-1.5):
    out = []
    for i, who in enumerate(ADULTS):
        a = math.pi / 2 + 2 * math.pi * i / len(ADULTS)
        out.append(A(who, [round(cx + r * math.cos(a), 2), round(cz + r * math.sin(a), 2)], face_to=face_to, face=face, do=do))
    return out
GLOW = dict(type="box", at=[0, -7], w=4.2, h=0.06, d=4.2, y=0.02, color="#9a4aff", glow=0.9)
SQ_GLOW = dict(type="square", night=True, pieces=[GLOW])
DIG = dict(type="square", night=True, pieces=[GLOW, dict(type="box", at=[-2.6, -4.6], w=1.4, h=0.6, d=1.0, color="#5a3a22"), dict(type="box", at=[2.6, -4.8], w=1.2, h=0.5, d=1.0, color="#5a3a22")])
BAKERY_N = room("bakery", night=True)
HOME_N = room("home", night=True)
# rappel + accroche
shot(0, set=SQ_N, look="NIGHT", actors=[A("moi", [0, 0], do="scared", face="shocked")], cam={"size": "close", "on": "moi", "move": "push_in", "dist": 1.1},
     fx=[{"type": "title", "t": 0, "dur": 2.4, "text": "N'OUVRE PAS", "y": 0.16, "size": 140}], sfx=[{"w": 0, "kind": "sting", "gain": 0.7}])
shot(W("Hier soir j'ai suivi"), set=SQ_N, look="NIGHT", actors=ring() + [A("lea", [0, -1.5], face_to="camera", face="neutral")],
     cam={"from": [0, 8.5, 6.0], "to": [0, 0.4, -1.5], "fov": 46, "end": {"from": [0, 7.5, 5.0], "to": [0, 0.4, -1.5], "fov": 44}})
shot(W("Et Maman m'a parlé"), set=SQ_N, look="NIGHT", actors=[A("maman", [0, 0], do="talk", face="evil", talk=True)], cam={"size": "close", "on": "maman", "angle": "low", "move": "push_in"},
     sfx=[{"w": W("Tu n'aurais pas dû"), "kind": "heartbeat"}])
# la fuite
LINE = [A(w, [x, -2.2], to=[x, -0.9], face="evil", face_to=[0, 6]) for w, x in zip(["boulanger", "mamie", "maman", "maire", "papi"], [-2.4, -1.2, 0, 1.2, 2.4])]
shot(W("Tous les adultes ont fait"), set=SQ_N, look="NIGHT", actors=LINE, cam={"size": "wide", "on": [0, -1.5], "angle": "low", "move": "push_in"},
     fx=[{"type": "shake", "w": W("En même temps"), "dur": 0.3, "amount": 0.03}], sfx=[{"w": W("fait un pas"), "kind": "thud"}, {"w": W("En même temps"), "kind": "thud"}])
shot(W("Léa m'a attrapé"), set=SQ_N, look="NIGHT", actors=[A("lea", [0, 0], do="talk", face="scared", talk=True, events=[{"w": W("Cours"), "do": "point", "face": "determined"}])],
     cam={"size": "close", "on": "lea", "move": "push_in"}, sfx=[{"w": W("Cours"), "kind": "whoosh"}])
shot(W("On a couru"), set=NIGHT_ST, look="NIGHT", actors=[A("lea", [-4, 0.4], to=[4, 0.4], speed=4.2, face="scared"), A("moi", [-5, 1.2], to=[3, 1.2], speed=4.2, face="scared")],
     cam={"size": "wide", "on": [0, 0.8], "move": "pan_right"})
shot(W("On s'est cachés"), set=BAKERY_N, look="INDOOR_COOL", actors=[A("moi", [-1.2, 0.5], do="sit", face="scared", face_to=[0, 4]), A("lea", [-2.1, 0.5], do="sit", face="worried", face_to=[0, 4])],
     cam={"from": [-1.6, 0.9, 2.8], "to": [-1.6, 0.6, 0.4], "fov": 44, "end": {"from": [-1.6, 0.85, 2.2], "to": [-1.6, 0.6, 0.4], "fov": 42}}, fx=[{"type": "dust"}])
shot(W("Dehors il y avait des pas"), set=NIGHT_ST, look="NIGHT", crowd={"n": 12, "w": 8, "d": 2, "at": [0, -1.5], "do": ["walk"], "face": ["evil"], "kids": "adults", "yaw": 90},
     cam={"size": "wide", "on": [0, -1.5], "move": "pan_right"}, sfx=[{"w": W("Lents"), "kind": "thud", "gain": 0.6}, {"w": W("Des dizaines"), "kind": "thud", "gain": 0.6}])
shot(W("Puis plus rien"), set=BAKERY_N, look="INDOOR_COOL", actors=[A("lea", [0, 0], do="sit", face="worried", face_to=[0, 4])], cam={"size": "close", "on": "lea", "move": "push_in"})
shot(W("J'ai demandé"), set=BAKERY_N, look="INDOOR_COOL", actors=[A("moi", [0, 0], do="sit", face="worried", talk=True, face_to=[0, 4])], cam={"size": "close", "on": "moi", "move": "push_in"})
# les croix de Léa
shot(W("Léa a remonté sa manche"), set=BAKERY_N, look="INDOOR_COOL", actors=[A("lea", [0, 0], do="hold_up", face="sad", face_to=[0, 4])], cam={"size": "medium", "on": "lea", "move": "push_in"})
st, cm = letter(["X X X X X X X", "X X X X X X X", "X X X X X X X", "X X X X X X X"], color="#c8323a", paper="#f7d8b8", night=True)
shot(W("Sur son bras"), set=st, look="INDOOR_COOL", cam=cm, sfx=[{"w": W("Des centaines"), "kind": "sting", "gain": 0.6}])
shot(W("Une croix par nuit"), set=BAKERY_N, look="INDOOR_COOL", actors=[A("lea", [0, 0], do="talk", face="determined", talk=True, face_to=[0, 4])], cam={"size": "close", "on": "lea", "move": "push_in"},
     fx=[{"type": "title", "w": W("Ça fait trois ans"), "text": "3 ANS", "y": 0.16, "size": 150}], sfx=[{"w": W("Ça fait trois ans"), "kind": "tick"}])
# l'Invité
shot(W("Elle m'a tout expliqué"), set=SQ_N, look="NIGHT", actors=ring(face="sleepy", face_to=[0, -1.5]), cam={"size": "establishing", "on": [0, -3], "move": "crane_up"})
shot(W("Quelque chose qui vient"), set=SQ_GLOW, look="NIGHT", cam={"from": [0, 3.5, 1.0], "to": [0, 0.3, -7], "fov": 44, "end": {"from": [0, 3.0, -1.5], "to": [0, 0.3, -7], "fov": 42}},
     fx=[{"type": "fireflies"}, {"type": "title", "w": W("Elle l'appelle"), "text": "L'INVITÉ", "y": 0.16, "size": 150}], sfx=[{"w": W("Elle l'appelle"), "kind": "magic"}])
shot(W("L'Invité marche"), set=NIGHT_ST, look="NIGHT", crowd={"n": 14, "w": 7, "d": 4, "at": [0, -1.5], "do": ["walk"], "face": ["sleepy"], "kids": "adults"},
     cam={"from": [0, 7.0, 8.0], "to": [0, 0.6, -2.0], "fov": 46, "end": {"from": [0, 6.2, 6.5], "to": [0, 0.6, -2.0], "fov": 42}})
shot(W("Il parle avec leurs voix"), set=NIGHT_ST, look="NIGHT", actors=[A("maire", [0, 0], do="talk", face="evil", talk=True)], cam={"size": "close", "on": "maire", "angle": "low", "move": "push_in"})
DIGGERS = [A("boulanger", [-2.0, -4.0], face_to=[0, -7], do="sweep", holds="shovel", face="sleepy"), A("papi", [2.0, -4.2], face_to=[0, -7], do="sweep", holds="shovel", face="sleepy"),
           A("voisin1", [0, -3.6], face_to=[0, -7], do="sweep", holds="shovel", face="sleepy")]
shot(W("Et chaque nuit"), set=DIG, look="NIGHT", actors=DIGGERS, cam={"from": [3.5, 3.2, 1.5], "to": [0, 0.8, -5.5], "fov": 46, "end": {"from": [2.5, 2.8, 0.5], "to": [0, 0.8, -5.5], "fov": 44}},
     sfx=[{"w": W("il leur fait creuser"), "kind": "thud", "gain": 0.6}, {"w": W("Sous la fontaine"), "kind": "thud", "gain": 0.6}])
shot(W("Creuser quoi"), set=BAKERY_N, look="INDOOR_COOL", actors=[A("moi", [0, 0], do="sit", face="confused", talk=True, face_to=[0, 4])], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(W("Je ne sais pas"), set=BAKERY_N, look="INDOOR_COOL", actors=[A("lea", [0, 0], do="sit", face="scared", talk=True, face_to=[0, 4])], cam={"size": "close", "on": "lea", "move": "push_in"},
     sfx=[{"w": W("presque arrivés"), "kind": "heartbeat"}])
# le lendemain
shot(W("À une heure du matin"), set=dict(type="square", night=True, hour=1, minute=0), look="NIGHT", cam={"size": "establishing", "on": [0, -3], "move": "push_in"},
     fx=[{"type": "title", "w": W("À une heure du matin"), "text": "01:00", "y": 0.3, "size": 150}], sfx=[{"w": W("À une heure du matin"), "kind": "bell"}])
shot(W("Ils se sont recouchés"), set=HOME_N, look="NIGHT", actors=[A("maman", [-3.6, -3.4], y=0.62, do="sleep")],
     cam={"from": [-2.5, 1.8, -2.0], "to": [-3.6, 0.85, -3.9], "fov": 40, "end": {"from": [-2.8, 1.6, -2.6], "to": [-3.6, 0.85, -3.9], "fov": 36}})
shot(W("Le matin Maman m'a fait"), set=room("home"), look="MORNING", actors=[A("maman", [-0.5, -2.0], do="give", holds="cake", face="happy", face_to="moi"), A("moi", [1.1, -1.2], face_to="maman", face="worried")],
     cam={"size": "full", "on": ["maman", "moi"], "move": "push_in"}, sfx=[{"w": W("Elle chantait"), "kind": "chime", "gain": 0.5}])
shot(W("Elle ne se souvenait"), set=room("home"), look="MORNING", actors=[A("maman", [0, -2.0], do="dance", face="happy")], cam={"size": "medium", "on": "maman", "move": "orbit_right"})
shot(W("Mais sous ses ongles"), set=room("home"), look="INDOOR_COOL", actors=[A("maman", [0, -2.0], do="hold_up", face="smile")], cam={"size": "close", "on": "maman", "move": "push_in"},
     fx=[{"type": "flash", "w": W("de la terre"), "dur": 0.2}, {"type": "title", "w": W("de la terre"), "text": "DE LA TERRE", "y": 0.16, "size": 130}], sfx=[{"w": W("de la terre"), "kind": "sting"}])
# la nouvelle règle
shot(W("À midi le maire"), set=dict(type="square", hour=12, minute=0), look="DAY_SUN", actors=[A("maire", [0, 0], do="talk", face="smug", talk=True)],
     cam={"size": "medium", "on": "maire", "angle": "low", "move": "push_in"}, sfx=[{"w": W("Nouvelle règle"), "kind": "bell"}])
shot(W("À partir de ce soir"), set=dict(type="square", hour=12, minute=0), look="DAY_SUN", actors=[A("maire", [0, 0], do="point", face="smug", talk=True)],
     cam={"size": "close", "on": "maire", "angle": "low", "move": "push_in"})
shot(W("Tous les parents ont applaudi"), set="square", look="DAY_SUN", crowd={"n": 14, "w": 8, "d": 3, "at": [0, -1.5], "do": ["cheer"], "face": ["happy", "smile"], "kids": "adults"},
     cam={"size": "wide", "on": [0, -1.5], "move": "orbit_left"}, sfx=[{"w": W("ont applaudi"), "kind": "pop"}])
shot(W("Léa m'a regardé"), set="square", look="OVERCAST", actors=[A("lea", [0, 0], face="shocked", do="scared")], cam={"size": "close", "on": "lea", "move": "push_in"})
shot(W("Il n'a plus besoin"), set="square", look="OVERCAST", actors=[A("lea", [0, 0], do="talk", face="scared", talk=True)], cam={"size": "close", "on": "lea", "move": "push_in", "dist": 0.9},
     fx=[{"type": "shake", "w": W("il veut les enfants"), "dur": 0.3, "amount": 0.03}], sfx=[{"w": W("il veut les enfants"), "kind": "sting"}])
# le soir
shot(W("Ce soir Maman"), set=HOME_N, look="INDOOR_WARM", actors=[A("maman", [-0.4, -1.8], do="give", holds="cup", face="smile", face_to="moi"), A("moi", [1.1, -1.0], face_to="maman", face="worried")],
     cam={"size": "full", "on": ["maman", "moi"], "move": "push_in"})
shot(W("J'ai fait semblant de boire"), set=room("home", night=True, pieces=[dict(type="flower", at=[1.2, -3.8]), dict(type="bush", at=[1.9, -3.8], flowers=True)]), look="INDOOR_WARM",
     actors=[A("moi", [0.9, -2.6], face_to=[1.5, -3.8], do="hold", holds="cup", face="determined")], cam={"size": "medium", "on": "moi", "angle": "front_right", "move": "push_in"},
     sfx=[{"w": W("dans le pot de fleurs"), "kind": "splash", "gain": 0.6}])
shot(W("À minuit moins une"), set=HOME_N, look="NIGHT", cam={"from": [1.6, 2.0, -0.6], "to": [2.6, 2.3, -4.5], "fov": 42, "end": {"from": [2.0, 2.1, -2.0], "to": [2.6, 2.3, -4.5], "fov": 40}},
     fx=[{"type": "title", "w": W("À minuit moins une"), "text": "23:59", "y": 0.3, "size": 150}], sfx=[{"w": W("a tapé"), "kind": "click", "gain": 1.2}, {"w": W("a tapé") + 1, "kind": "click", "gain": 1.2}, {"w": W("a tapé") + 2, "kind": "click", "gain": 1.2}])
shot(W("C'était Léa Elle avait"), set=NIGHT_ST, look="NIGHT", actors=[A("lea", [0, 0], face="sleepy", face_to="camera")], cam={"size": "close", "on": "lea", "move": "push_in"},
     sfx=[{"w": W("les yeux fermés", after=W("C'était Léa Elle avait")), "kind": "heartbeat"}])
shot(W("Et avec une voix"), set=NIGHT_ST, look="NIGHT", actors=[A("lea", [0, 0], face="sleepy", face_to="camera", talk=True, events=[{"w": W("Ouvre"), "do": "point"}])],
     cam={"size": "close", "on": "lea", "move": "push_in", "dist": 0.85}, fx=[{"type": "shake", "w": W("Ouvre"), "dur": 0.3, "amount": 0.04}], sfx=[{"w": W("Ouvre"), "kind": "sting"}])
shot(W("Abonne-toi"), set=HOME_N, look="NIGHT", actors=[A("moi", [0, -1.5], do="scared", face="shocked")], cam={"size": "close", "on": "moi", "move": "push_in", "dist": 1.1},
     fx=[{"type": "title", "w": W("Abonne-toi"), "text": "PARTIE 3 ?", "y": 0.2, "size": 120}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
save("Ici, à minuit, tout le monde doit dormir 🌙 (Partie 2)", S, ["moi", "lea", "maman", "boulanger", "mamie", "papi", "maire", "voisin1", "voisin2", "voisin3"],
     ["minuit", "Minuit.", "Maman", "Léa.", "Léa", "l'Invité", "creuser.", "terre.", "enfants.", "Ouvre.", "Abonne-toi", "trois"],
     {"mood": "mystery", "stop_at_word": W("Et avec une voix"), "level": 0.5})
