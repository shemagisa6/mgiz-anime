import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["gris"] = {"skin": "#d8b898", "shirt": "#6a6a72", "shirt_detail": "buttons", "shirt2": "#4a4a52", "pants": "#3a3a42", "hair": {"style": "short", "color": "#2a2a2a"}, "hat": {"type": "tophat", "color": "#4a4a52"}}
CAST["gris2"] = dict(CAST["gris"], skin="#c68a5a")
S = []
def shot(w, **k): S.append(dict(w=w, **k))
RAIN = {"type": "rain"}
JAR = {"type": "box", "w": 0.26, "h": 0.36, "d": 0.26, "color": "#2a6aff", "glow": 0.7}
JAR_EMPTY = {"type": "box", "w": 0.26, "h": 0.36, "d": 0.26, "color": "#c8d8e0"}
ST_N = dict(type="street", night=True)
HOME_N = room("home", night=True)
random.seed(7)
def cellar(empty_label=False):
    p = []
    for x in (-3.6, -1.2, 1.2, 3.6):
        for y in (0.5, 1.3, 2.1, 2.9):
            p.append(dict(type="box", at=[x, -4.1], w=2.2, h=0.08, d=0.6, y=y, color="#5a3a22"))
            for j in range(5):
                if random.random() < 0.85:
                    p.append(dict(type="box", at=[round(x - 0.85 + j * 0.42, 2), -4.05], w=0.24, h=0.32, d=0.24, y=y + 0.08, color="#2a6aff", glow=0.7))
    return room("hall", night=True, pieces=p)
CELLAR = cellar()
LABEL = lambda lines: letter(lines, color="#2a2a3a", paper="#f2ead0", night=True)
# accroche
shot(0, set=ST_N, look="NIGHT", actors=[A("gris", [0, -0.5], face="neutral", holds=JAR, do="hold_up")], cam={"size": "close", "on": "gris", "angle": "low", "move": "push_in"},
     fx=[RAIN, {"type": "title", "t": 0, "dur": 2.4, "text": "ILS VOLENT", "y": 0.16, "size": 140}], sfx=[{"w": 0, "kind": "sting", "gain": 0.7}])
st, cm = letter(["ON SAIT QUE TU", "N'OUBLIES PAS."], color="#2a2a3a", paper="#d8dce0", night=True)
shot(W("Et ce matin quelqu'un"), set=st, look="INDOOR_COOL", cam=cm, sfx=[{"w": W("On sait que tu"), "kind": "heartbeat"}])
S.append(dict(w=W("Puis la pluie a commencé"), set="street", look="OVERCAST", cam={"size": "establishing", "on": [0, -4], "move": "crane_up"}, fx=[RAIN, {"type": "title", "w": W("Trois jours"), "text": "3 JOURS", "y": 0.16, "size": 150}],
              sfx=[{"w": W("Trois jours"), "kind": "tick"}]))
shot(W("Pour ne pas me faire remarquer"), set=room("school"), look="INDOOR_COOL", actors=[A("moi", [0, -1.2], do="hold", holds="book", face="smug")], cam={"size": "medium", "on": "moi", "move": "push_in"}, fx=[RAIN])
shot(W("Mais la nuit"), set=HOME_N, look="NIGHT", actors=[A("moi", [2.6, -3.3], face_to=[2.6, -4.5], face="worried")],
     cam={"from": [1.2, 1.7, -0.8], "to": [2.6, 1.6, -4.3], "fov": 46, "end": {"from": [1.6, 1.7, -1.6], "to": [2.6, 1.6, -4.3], "fov": 44}})
shot(W("Les hommes gris sont sortis"), set=ST_N, look="NIGHT", actors=[A("gris", [-2.5, -1.0], to=[1.0, -1.0], speed=1.0, holds=JAR, face="neutral"), A("gris2", [-3.8, 0.2], to=[-0.3, 0.2], speed=1.0, holds=JAR, face="neutral")],
     cam={"size": "wide", "on": [-0.5, -0.4], "move": "pan_right"}, fx=[RAIN], sfx=[{"w": W("un bocal en verre"), "kind": "chime", "gain": 0.6}])
shot(W("Ils s'arrêtaient devant"), set=ST_N, look="NIGHT", actors=[A("gris", [0.6, -7.6], face_to=[0.6, -11], holds=JAR, do="hold_up")],
     cam={"from": [3.0, 1.6, -2.5], "to": [0.6, 2.0, -9.5], "fov": 46, "end": {"from": [2.6, 1.6, -3.3], "to": [0.6, 2.0, -9.5], "fov": 44}}, fx=[RAIN])
shot(W("Et par la fenêtre"), set=ST_N, look="NIGHT", actors=[A("gris", [0, -0.5], face_to=[0, 6], holds=JAR, do="hold_up", face="smug")], cam={"size": "medium", "on": "gris", "move": "push_in"},
     fx=[RAIN, {"type": "sparkles", "on": "gris"}, {"type": "tint", "color": "rgba(80,160,255,0.15)"}], sfx=[{"w": W("une petite lumière bleue"), "kind": "magic"}])
shot(W("J'ai compris"), set=HOME_N, look="NIGHT", actors=[A("moi", [0, -1.2], face="shocked")], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(W("Ils volent les souvenirs"), set=ST_N, look="NIGHT", actors=[A("gris", [-0.8, -0.6], holds=JAR, face="evil", face_to=[0, 6]), A("gris2", [0.8, -0.6], holds=JAR, face="evil", face_to=[0, 6])],
     cam={"size": "full", "on": ["gris", "gris2"], "angle": "low", "move": "push_in"}, fx=[RAIN, {"type": "title", "w": W("Ils volent les souvenirs"), "text": "VOLEURS", "y": 0.16, "size": 140}],
     sfx=[{"w": W("Ils volent les souvenirs"), "kind": "sting"}])
# Léa
shot(W("Le lendemain je suis allé"), set=room("home"), look="OVERCAST", actors=[A("moi", [0.7, -1.4], face_to="lea", do="hold_up", holds="letter", face="happy"), A("lea", [-0.7, -1.6], face_to="moi", face="confused")],
     cam={"size": "medium", "on": ["moi", "lea"], "move": "push_in"}, fx=[RAIN])
st, cm = letter(["MOI + LÉA", "4 ANS", "NOTRE CABANE"], color="#3a2a10", paper="#f4e8c8")
shot(W("Avec une photo"), set=st, look="INDOOR_WARM", cam=cm, sfx=[{"w": W("notre cabane"), "kind": "chime", "gain": 0.6}])
shot(W("Elle l'a regardée longtemps"), set=room("home"), look="OVERCAST", actors=[A("lea", [0, -1.4], face="confused", talk=True, events=[{"w": W("Mais je ne te connais pas"), "do": "shrug"}])],
     cam={"size": "close", "on": "lea", "move": "push_in"}, fx=[RAIN])
shot(W("Dans son carnet"), set=room("home"), look="OVERCAST", actors=[A("moi", [0, -1.4], face="sad", do="hold", holds="book")], cam={"size": "close", "on": "moi", "move": "push_in"},
     sfx=[{"w": W("avaient été arrachées"), "kind": "whoosh"}])
# la cave
shot(W("Le deuxième soir"), set=ST_N, look="NIGHT", actors=[A("gris", [-1.0, -3.0], to=[-1.0, -8.0], speed=1.0, holds=JAR), A("moi", [2.5, 1.5], to=[1.0, -1.0], speed=0.8, face="determined")],
     cam={"size": "wide", "on": [0, -3], "move": "creep"}, fx=[RAIN])
shot(W("Je me suis glissé"), set=room("hall", night=True), look="DARK", actors=[A("moi", [2.5, 0.5], to=[0.5, -1.5], speed=0.8, face="scared")], cam={"size": "full", "on": "moi", "move": "creep"})
shot(W("En bas il y avait des étagères"), set=CELLAR, look="NIGHT", cam={"from": [0, 2.0, 3.5], "to": [0, 1.6, -4.1], "fov": 52, "end": {"from": [0, 2.0, 2.0], "to": [0, 1.6, -4.1], "fov": 50}},
     fx=[{"type": "tint", "color": "rgba(80,160,255,0.12)"}, {"type": "dust"}], sfx=[{"w": W("Des milliers de pots"), "kind": "magic"}])
shot(W("Et sur chaque bocal"), set=CELLAR, look="NIGHT", actors=[A("moi", [0.4, -2.8], face_to=[0.4, -4.1], face="amazed")],
     cam={"from": [2.4, 1.7, -0.8], "to": [0, 1.5, -4.1], "fov": 46, "end": {"from": [2.0, 1.7, -1.4], "to": [0, 1.5, -4.1], "fov": 44}}, fx=[{"type": "sparkles"}])
st, cm = LABEL(["MAMIE ROSE", "LE JOUR DE BISCUIT"])
shot(W("Mamie Rose Le jour"), set=st, look="INDOOR_COOL", cam=cm)
st, cm = LABEL(["LE BOULANGER", "PREMIÈRE FOURNÉE"])
shot(W("Le boulanger Sa première"), set=st, look="INDOOR_COOL", cam=cm)
st, cm = LABEL(["LÉA", "MOI ET LA CABANE"])
shot(W("Et tout au bout"), set=st, look="INDOOR_COOL", cam=cm, fx=[{"type": "sparkles"}], sfx=[{"w": W("Moi et la cabane"), "kind": "sting"}])
shot(W("J'ai pris le bocal"), set=CELLAR, look="NIGHT", actors=[A("moi", [0.4, -2.8], to=[3.5, 1.0], speed=4.2, holds=JAR, face="determined")], cam={"size": "full", "on": "moi", "move": "creep"},
     sfx=[{"w": W("Et j'ai couru"), "kind": "whoosh"}])
# le souvenir rendu
shot(W("Chez Léa je l'ai ouvert"), set=room("home"), look="INDOOR_WARM", actors=[A("moi", [0.7, -1.4], face_to="lea", holds=JAR, do="hold_up", face="determined"), A("lea", [-0.7, -1.6], face_to="moi", face="confused")],
     cam={"size": "medium", "on": ["moi", "lea"], "move": "push_in"}, fx=[{"type": "sparkles", "on": "lea", "w": W("La lumière bleue est sortie")}], sfx=[{"w": W("La lumière bleue est sortie"), "kind": "magic"}])
shot(W("et elle est entrée dans ses yeux"), set=room("home"), look="DREAM", actors=[A("lea", [0, -1.4], face="amazed")], cam={"size": "close", "on": "lea", "move": "push_in"},
     fx=[{"type": "flash", "dur": 0.3}, {"type": "tint", "color": "rgba(80,160,255,0.2)"}])
shot(W("Léa a cligné des yeux"), set=room("home"), look="INDOOR_WARM", actors=[A("lea", [-0.4, -1.5], face="happy", do="cheer", events=[{"w": W("T'étais où"), "talk": True, "face": "laugh"}]), A("moi", [0.6, -1.4], face="happy", face_to="lea")],
     cam={"size": "medium", "on": ["lea", "moi"], "move": "push_in"}, fx=[{"type": "hearts"}], sfx=[{"w": W("m'a sauté dans les bras"), "kind": "pop"}])
shot(W("J'ai pleuré"), set=room("home"), look="INDOOR_WARM", actors=[A("moi", [0, -1.4], face="cry")], cam={"size": "close", "on": "moi", "move": "push_in"})
# le bocal vide
shot(W("Mais en rentrant chez moi"), set=ST_N, look="NIGHT", actors=[A("moi", [-2, 0.5], to=[2, 0.5], speed=0.8, face="worried")], cam={"size": "full", "on": "moi", "move": "creep"}, fx=[RAIN])
st, cm = LABEL(["MOI", "(VIDE)"])
shot(W("Sur la dernière étagère"), set=st, look="INDOOR_COOL", cam=cm, sfx=[{"w": W("Avec mon nom dessus"), "kind": "sting"}])
shot(W("Le troisième soir"), set=room("home", night=True, pieces=[door(0.3)]), look="NIGHT", actors=[A("maman", [-1.0, -2.0], to=[0.0, -3.0], speed=0.8, face="worried")],
     cam={"from": [1.8, 1.4, 0.8], "to": [0.2, 1.2, -3.8], "fov": 50, "end": {"from": [1.5, 1.4, 0.0], "to": [0.2, 1.2, -3.8], "fov": 48}}, fx=[RAIN], sfx=[{"w": W("quelqu'un a frappé"), "kind": "thud"}, {"w": W("quelqu'un a frappé") + 1, "kind": "thud"}])
shot(W("C'était un homme gris"), set=ST_N, look="NIGHT", actors=[A("gris", [0, -0.5], face="smug", holds=JAR_EMPTY, face_to=[0, 6])], cam={"size": "medium", "on": "gris", "angle": "low", "move": "push_in"}, fx=[RAIN])
shot(W("Bonsoir madame"), set=ST_N, look="NIGHT", actors=[A("gris", [0, -0.5], face="smile", talk=True, holds=JAR_EMPTY, face_to=[0, 6])], cam={"size": "close", "on": "gris", "move": "push_in"}, fx=[RAIN],
     sfx=[{"w": W("chercher votre fils"), "kind": "heartbeat"}])
shot(W("Maman l'a regardé"), set=HOME_N, look="NIGHT", actors=[A("maman", [0, -1.2], face="confused", talk=True)], cam={"size": "close", "on": "maman", "move": "push_in"},
     fx=[{"type": "title", "w": W("je n'ai pas d'enfant"), "text": "PAS D'ENFANT ?", "y": 0.16, "size": 120}], sfx=[{"w": W("je n'ai pas d'enfant"), "kind": "sting"}])
shot(W("Abonne-toi"), set=HOME_N, look="NIGHT", actors=[A("moi", [0, -1.2], face="shocked", do="scared")], cam={"size": "close", "on": "moi", "move": "push_in"},
     fx=[{"type": "title", "w": W("Abonne-toi"), "text": "PARTIE 3 ?", "y": 0.2, "size": 120}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
save("Ici, quand il pleut, tout le monde oublie ☔ (Partie 2)", S, ["moi", "lea", "maman", "gris", "gris2"],
     ["pluie", "oublie", "gris", "bocal", "souvenirs.", "Léa.", "cabane.", "vide.", "fils.", "d'enfant.", "Abonne-toi", "trois"],
     {"mood": "mystery", "stop_at_word": W("Chez Léa je l'ai ouvert"), "level": 0.5})
