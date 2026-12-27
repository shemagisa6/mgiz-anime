import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["voisin1"] = {"skin": "#c68a5a", "shirt": "#3a6a9a", "shirt_detail": "buttons", "pants": "#2a2a3a", "hair": {"style": "short", "color": "#1a1a1a"}}
CAST["voisin2"] = {"skin": "#f2c79b", "shirt": "#9a3a5a", "shirt_detail": "collar", "pants": "#3a3a3a", "hair": {"style": "long", "color": "#c8a050"}}
CAST["voisin3"] = {"skin": "#8a5a3a", "shirt": "#5a8a4a", "shirt_detail": "vest", "shirt2": "#3a3a2a", "pants": "#4a3a2a", "hair": {"style": "bald"}, "beard": "#2a1a10"}
S = []
def shot(w, **k): S.append(dict(w=w, **k))
NIGHT_ST = dict(type="street", night=True)
ADULTS = ["maman", "boulanger", "mamie", "papi", "maire", "voisin1", "voisin2", "voisin3"]
def ring(face="sleepy", face_to="lea", do="idle", r=2.3, cx=0.0, cz=-1.5):
    out = []
    for i, who in enumerate(ADULTS):
        a = math.pi / 2 + 2 * math.pi * i / len(ADULTS)          # maman en face de la caméra
        out.append(A(who, [round(cx + r * math.cos(a), 2), round(cz + r * math.sin(a), 2)], face_to=face_to, face=face, do=do))
    return out
# la règle
shot(0, set=dict(type="square", night=True, hour=0, minute=0), look="NIGHT", actors=[A("moi", [0, 0.2], do="idle", face="shocked", events=[{"t": 1.0, "do": "scared", "face": "scared"}]),
     A("maman", [-1.0, -2.6], face="sleepy", do="idle"), A("maire", [1.0, -2.7], face="sleepy", do="idle"), A("boulanger", [-2.5, -3.2], face="sleepy", do="idle"), A("mamie", [2.5, -3.2], face="sleepy", do="idle")],
     cam={"size": "medium", "on": "moi", "angle": "straight", "move": "push_in", "dist": 1.45}, fx=[{"type": "title", "t": 0, "dur": 2.4, "text": "NE TE RÉVEILLE PAS", "y": 0.1, "size": 125}],
     sfx=[{"w": 0, "kind": "sting", "gain": 0.6}, {"w": W("À minuit pile"), "kind": "bell"}])
shot(W("Tout le monde", after=W("doit dormir")), set=room("home", night=True), look="DARK", actors=[A("moi", [-3.8, -3.6], y=0.62, do="sleep", face="sleepy")],
     cam={"from": [-2.2, 2.6, -0.8], "to": [-3.8, 0.7, -3.4], "fov": 40, "end": {"from": [-2.6, 2.3, -1.6], "to": [-3.8, 0.7, -3.4], "fov": 36}})
shot(W("Pas de film"), set=room("home"), look="INDOOR_WARM", actors=[A("moi", [0, -2.0], do="headshake", face="sad")], cam={"size": "medium", "on": "moi", "move": "push_in"})
shot(W("À minuit moins une"), set=dict(type="street", night=True), look="NIGHT", cam={"size": "establishing", "on": [0, -6], "move": "crane_up"},
     fx=[{"type": "fade_out", "w": W("éteint la lumière"), "dur": 0.6}], sfx=[{"w": W("éteint la lumière"), "kind": "click"}])
# exemples
shot(W("Le boulanger s'endort"), set=room("bakery"), look="INDOOR_WARM", actors=[A("boulanger", [0.6, -2.4], do="hold", holds="bread", face="sleepy")],
     cam={"size": "medium", "on": "boulanger", "move": "push_in"}, fx=[{"type": "fade_in", "dur": 0.3}], sfx=[{"w": W("même debout"), "kind": "boing", "gain": 0.6}])
shot(W("Mamie Rose met"), set=room("home", wall="#cfe0f0"), look="INDOOR_COOL", actors=[A("mamie", [0, -2.0], do="hold_up", face="determined", events=[{"w": W("Pour être sûre"), "face": "sleepy", "do": "idle"}])],
     cam={"size": "medium", "on": "mamie", "move": "push_in"}, sfx=[{"w": W("trois réveils"), "kind": "ding"}, {"w": W("trois réveils") + 1, "kind": "ding"}])
shot(W("Et les enfants"), set=room("home", night=True), look="DARK", actors=[A("maman", [-1.6, -2.6], yaw=-40, face="smile", do="talk"), A("moi", [-3.8, -3.6], y=0.62, do="sleep", face="bored")],
     cam={"size": "full", "on": [-2.6, -3.0], "move": "push_in"})
shot(W("Et ils ferment la porte"), set=room("home", night=True, pieces=[door(lock=True, color="#6b4226")]), look="NIGHT",
     cam={"from": [0.9, 1.6, -0.2], "to": [0.4, 1.4, -4.3], "fov": 44, "end": {"from": [0.8, 1.55, -1.2], "to": [0.4, 1.4, -4.3], "fov": 42}}, sfx=[{"w": W("à clé"), "kind": "click", "gain": 1.2}])
shot(W("Personne ne sait pourquoi"), set="square", look="OVERCAST", crowd={"n": 10, "w": 7, "d": 3, "at": [0, -1], "do": ["shrug", "think"], "face": ["confused", "neutral"], "kids": "mixed"},
     cam={"size": "wide", "on": [0, -1], "move": "crane_up"})
shot(W("Le maire dit juste"), set="square", look="OVERCAST", actors=[A("maire", [0, 0], do="talk", face="smug", talk=True)], cam={"size": "close", "on": "maire", "angle": "low", "move": "push_in"})
# Moi
shot(W("Moi je me suis toujours"), set=room("home"), look="INDOOR_WARM", actors=[A("moi", [0, -2.0], do="think", face="confused")], cam={"size": "medium", "on": "moi", "move": "orbit_right"})
shot(W("Alors hier soir"), set=room("home", night=True), look="DARK", actors=[A("moi", [-3.8, -3.6], y=0.62, do="sleep", face="sleepy")],
     cam={"from": [-2.2, 2.6, -0.8], "to": [-3.8, 0.7, -3.4], "fov": 40, "end": {"from": [-2.6, 2.3, -1.6], "to": [-3.8, 0.7, -3.4], "fov": 36}}, sfx=[{"w": W("Le cœur qui cognait"), "kind": "heartbeat"}])
shot(W("Onze heures cinquante-neuf"), set=dict(type="square", night=True, hour=23, minute=59), look="NIGHT", cam={"size": "establishing", "on": [0, -3], "move": "push_in"}, fx=[{"type": "title", "w": W("Onze heures cinquante-neuf"), "text": "23:59", "y": 0.3, "size": 150}], sfx=[{"w": W("Onze heures cinquante-neuf"), "kind": "tick"}])
shot(W("Toute la maison est devenue"), set=dict(type="street", night=True), look="NIGHT", cam={"size": "wide", "on": [0, -6], "move": "creep"}, fx=[{"type": "fireflies"}])
shot(W("Minuit Rien"), set=dict(type="square", night=True, hour=0, minute=0), look="NIGHT", cam={"size": "establishing", "on": [0, -3], "move": "push_in"}, fx=[{"type": "title", "w": W("Minuit Rien"), "text": "00:00", "y": 0.3, "size": 150}], sfx=[{"w": W("Minuit Rien"), "kind": "bell"}])
shot(W("Minuit et une J'ai entendu"), set=room("home", night=True, pieces=[door(lock=True, color="#6b4226", open=0.06)]), look="NIGHT",
     cam={"from": [0.9, 1.6, -0.2], "to": [0.4, 1.4, -4.3], "fov": 44, "end": {"from": [0.8, 1.55, -1.2], "to": [0.4, 1.4, -4.3], "fov": 42}},
     fx=[{"type": "shake", "w": W("se déverrouiller"), "dur": 0.25, "amount": 0.03}], sfx=[{"w": W("se déverrouiller"), "kind": "click", "gain": 1.3}, {"w": W("Toute seule", after=W("se déverrouiller")), "kind": "creak"}])
shot(W("J'ai regardé par la fenêtre"), set=room("home", night=True), look="NIGHT", actors=[A("moi", [2.3, -3.5], yaw=180, do="reach", face="scared")],
     cam={"from": [0.9, 1.4, -0.6], "to": [2.5, 1.7, -4.4], "fov": 42, "end": {"from": [1.2, 1.4, -1.4], "to": [2.5, 1.7, -4.4], "fov": 40}})
shot(W("Et j'ai vu Maman"), set=NIGHT_ST, look="NIGHT", actors=[A("maman", [-2.0, 0.2], to=[1.5, 0.2], face="sleepy")], cam={"size": "full", "on": "maman", "move": "creep"},
     sfx=[{"w": W("Et j'ai vu Maman") + 3, "kind": "sting", "gain": 0.6}])
shot(W("Elle marchait dans la rue"), set=NIGHT_ST, look="NIGHT", actors=[A("maman", [0, 0], face="sleepy")], cam={"size": "close", "on": "maman", "move": "push_in"})
# tous les adultes
shot(W("Et elle n'était pas seule"), set=NIGHT_ST, look="NIGHT", actors=[A("boulanger", [-1.3, 0.0], to=[-1.3, -3.0], yaw=180, face="sleepy"), A("mamie", [0.0, 0.6], to=[0.0, -2.4], yaw=180, face="sleepy"),
     A("papi", [1.3, 0.2], to=[1.3, -2.8], yaw=180, face="sleepy")], cam={"size": "full", "on": ["boulanger", "mamie", "papi"], "move": "creep"})
shot(W("Le maire Tous les adultes"), set=NIGHT_ST, look="NIGHT", actors=[A("maire", [0, 0], face="sleepy")], cam={"size": "medium", "on": "maire", "move": "push_in"})
shot(W("Ils marchaient tous lentement"), set=NIGHT_ST, look="NIGHT", crowd={"n": 18, "w": 7, "d": 5, "at": [0, -1.5], "do": ["walk"], "face": ["sleepy"], "kids": "adults"},
     cam={"from": [0, 7.0, 8.0], "to": [0, 0.6, -2.0], "fov": 46, "end": {"from": [0, 6.2, 6.5], "to": [0, 0.6, -2.0], "fov": 42}}, fx=[{"type": "fireflies"}])
shot(W("Je suis sorti"), set=NIGHT_ST, look="NIGHT", actors=[A("moi", [0, 2.0], to=[0, -1.0], yaw=180, face="scared")], cam={"size": "full", "on": "moi", "move": "creep"})
shot(W("Pieds nus"), set=NIGHT_ST, look="NIGHT", actors=[A("moi", [0, 0], face="worried", do="look_around")], cam={"size": "close", "on": "moi", "move": "push_in"}, sfx=[{"w": W("Je les ai suivis"), "kind": "heartbeat", "gain": 0.6}])
# le cercle
LEA = A("lea", [0, -1.5], face_to="camera", face="neutral")
shot(W("Sur la place"), set=dict(type="square", night=True), look="NIGHT", actors=ring() + [LEA],
     cam={"from": [0, 8.5, 6.0], "to": [0, 0.4, -1.5], "fov": 46, "end": {"from": [0, 7.5, 5.0], "to": [0, 0.4, -1.5], "fov": 44}}, sfx=[{"w": W("Sans un bruit"), "kind": "sting", "gain": 0.5}])
shot(W("Au milieu il y avait Léa"), set=dict(type="square", night=True), look="NIGHT", actors=ring() + [LEA], cam={"size": "medium", "on": "lea", "angle": "high", "move": "push_in"})
shot(W("Elle me regardait"), set=dict(type="square", night=True), look="NIGHT", actors=[A("lea", [0, 0], face="neutral")], cam={"size": "close", "on": "lea", "move": "push_in"}, sfx=[{"w": W("Elle me regardait"), "kind": "heartbeat"}])
# les yeux s'ouvrent
shot(W("Et d'un coup"), set=dict(type="square", night=True), look="SPOOKY", actors=[A("maman", [0, 0], face="sleepy", events=[{"w": W("ont ouvert les yeux"), "face": "evil"}])],
     cam={"size": "close", "on": "maman", "move": "push_in"}, fx=[{"type": "flash", "w": W("ont ouvert les yeux"), "dur": 0.2}, {"type": "shake", "w": W("ont ouvert les yeux"), "dur": 0.4, "amount": 0.04}],
     sfx=[{"w": W("ont ouvert les yeux"), "kind": "sting"}])
MOI = A("moi", [0, 2.6], yaw=180, face="scared", do="scared")
shot(W("Ils se sont tournés"), set=dict(type="square", night=True), look="SPOOKY", actors=ring(face="evil", face_to="moi") + [A("lea", [0, -1.5], face_to="moi", face="worried"), MOI],
     cam={"from": [0.6, 2.2, 5.8], "to": [0, 1.0, -1.5], "fov": 46, "end": {"from": [0.4, 2.0, 4.9], "to": [0, 1.0, -1.5], "fov": 44}}, sfx=[{"w": W("Ils se sont tournés"), "kind": "whoosh"}])
shot(W("Et Maman a dit"), set=dict(type="square", night=True), look="SPOOKY", actors=[A("maman", [0, 0], do="talk", face="evil", talk=True)], cam={"size": "close", "on": "maman", "angle": "low", "move": "push_in"},
     sfx=[{"w": W("Tu n'aurais pas dû"), "kind": "heartbeat"}])
shot(W("Abonne-toi"), set=dict(type="square", night=True), look="SPOOKY", actors=[A("moi", [0, 0], do="scared", face="shocked")], cam={"size": "close", "on": "moi", "move": "push_in", "dist": 1.1},
     fx=[{"type": "shake", "w": W("Abonne-toi") - 2, "dur": 0.4, "amount": 0.05}, {"type": "title", "w": W("Abonne-toi"), "text": "PARTIE 2 ?", "y": 0.2, "size": 120}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
save("Ici, à minuit, tout le monde doit dormir 🌙 (Partie 1)", S, ["moi", "lea", "maman", "boulanger", "mamie", "papi", "maire", "voisin1", "voisin2", "voisin3"],
     ["minuit", "Minuit.", "Minuit", "dormir.", "Maman.", "Maman", "Léa.", "fermés.", "fermés…", "sécurité.", "Abonne-toi", "deux"],
     {"mood": "mystery", "stop_at_word": W("Et d'un coup"), "level": 0.5})
