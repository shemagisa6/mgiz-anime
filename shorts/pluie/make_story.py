import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["gris"] = {"skin": "#d8b898", "shirt": "#6a6a72", "shirt_detail": "buttons", "shirt2": "#4a4a52", "pants": "#3a3a42", "hair": {"style": "short", "color": "#2a2a2a"}, "hat": {"type": "tophat", "color": "#4a4a52"}}
CAST["gris2"] = dict(CAST["gris"], skin="#c68a5a")
S = []
def shot(w, **k): S.append(dict(w=w, **k))
RAIN = [{"type": "rain"}]
NOTE = lambda t, x, y, c="#fff2a0": [dict(type="box", at=[x, -4.25], w=1.3, h=0.42, d=0.02, y=y, color=c), dict(type="text", text=t, at=[x, -4.22], y=y + 0.2, w=1.2, h=0.32, color="#2a2a3a")]
MAMIE = room("home", pieces=NOTE("TU AS UN CHAT", 0.6, 2.15) + NOTE("IL S'APPELLE BISCUIT", 0.6, 1.65) + NOTE("CLÉS = TIROIR", 2.4, 2.0) + NOTE("ÉTEINS LE FOUR", 2.4, 1.45, "#ffc8d8"))
SCHOOL = room("school")
# hook
shot(0, set=dict(type="street"), look="OVERCAST", actors=[A("moi", [0, 0], face="scared", look=0.5, do="look_around")], cam={"size": "close", "on": "moi", "move": "push_in", "dist": 1.6},
     fx=RAIN + [{"type": "title", "t": 0, "dur": 2.4, "text": "IL VA PLEUVOIR", "y": 0.16, "size": 130}], sfx=[{"w": 0, "kind": "splash", "gain": 0.6}])
shot(W("Tout La journée"), set=dict(type="street"), look="OVERCAST", cam={"size": "establishing", "on": [0, -6], "move": "crane_up"}, fx=RAIN + [{"type": "fade_out", "w": W("existé"), "dur": 0.5}],
     sfx=[{"w": W("s'efface"), "kind": "whoosh"}])
shot(W("Alors ici"), set=dict(type="street"), look="DAY_SUN", cam={"size": "wide", "on": [0, -6], "move": "pan_right"}, fx=[{"type": "fade_in", "dur": 0.4}])
shot(W("la ville se cache"), set=dict(type="street"), look="OVERCAST", crowd={"n": 14, "w": 8, "d": 5, "at": [0, -3], "do": ["run"], "face": ["scared", "worried"], "kids": "mixed"},
     cam={"size": "wide", "on": [0, -3], "move": "push_in"}, sfx=[{"w": W("la ville se cache") + 3, "kind": "thud", "gain": 0.6}])
shot(W("Les parapluies"), set=dict(type="street"), look="OVERCAST", actors=[A("papi", [0.6, -8.6], yaw=0, do="reach", face="worried")], cam={"size": "wide", "on": [0.6, -9], "move": "push_in"},
     sfx=[{"w": W("Les fenêtres"), "kind": "thud"}])
shot(W("Et chacun écrit"), set=room("home"), look="INDOOR_WARM", actors=[A("maman", [0, -2.0], do="hold", holds="book", face="worried", look=0.6)], cam={"size": "medium", "on": "maman", "move": "push_in"})
shot(W("Le boulanger note"), set=room("bakery"), look="INDOOR_WARM", actors=[A("boulanger", [0, -2.2], do="think", face="confused")], cam={"size": "medium", "on": "boulanger", "move": "orbit_right"})
shot(W("Mamie Rose a collé"), set=MAMIE, look="INDOOR_WARM", actors=[A("mamie", [-0.55, -2.6], yaw=0, face="confused", do="look_around")], cam={"size": "wide", "on": [0, -3.4], "move": "push_in"})
shot(W("Sur son frigo"), set=MAMIE, look="INDOOR_WARM", cam={"from": [0.6, 1.9, -0.8], "to": [0.6, 1.8, -4.3], "fov": 46, "end": {"from": [0.6, 1.9, -1.2], "to": [0.6, 1.8, -4.3], "fov": 45}}, sfx=[{"w": W("Biscuit"), "kind": "ding"}])
# le secret
shot(W("Moi j'ai un secret"), set=room("home", night=True), look="NIGHT", actors=[A("moi", [0, -2.0], do="hold", holds="book", face="determined")], cam={"size": "close", "on": "moi", "move": "push_in"},
     sfx=[{"w": W("Je n'oublie jamais"), "kind": "magic"}], fx=[{"type": "sparkles"}])
shot(W("Même sous la pluie"), set=dict(type="street"), look="OVERCAST", actors=[A("moi", [0, 0], face="smug", look=0.4)], cam={"size": "medium", "on": "moi", "move": "orbit_left"}, fx=RAIN)
shot(W("Personne ne le sait"), set=dict(type="street"), look="DAY_SUN", actors=[A("lea", [0, 0], do="wave", face="happy")], cam={"size": "medium", "on": "lea", "move": "push_in"})
shot(W("Parce qu'à l'école"), set=SCHOOL, look="INDOOR_COOL", actors=[A("maire", [0, -2.8], yaw=0, do="talk", face="angry", talk=True)], crowd={"n": 8, "w": 5, "d": 2, "at": [0, -0.2], "face_to": "maire", "kids": "all"},
     cam={"size": "full", "on": "maire", "move": "push_in"})
shot(W("Ceux qui n'oublient pas"), set=SCHOOL, look="INDOOR_COOL", actors=[A("maire", [0, -2.4], do="point", face="evil", talk=True)], cam={"size": "close", "on": "maire", "angle": "low", "move": "push_in"},
     sfx=[{"w": W("signaler"), "kind": "sting", "gain": 0.7}])
# mardi
shot(W("Mardi dernier"), set=dict(type="street"), look="OVERCAST", cam={"size": "establishing", "on": [0, -4], "move": "pan_left"}, fx=RAIN, sfx=[{"w": W("Mardi dernier"), "kind": "splash", "gain": 0.6}])
shot(W("Le soir toute la ville"), set=dict(type="street", night=True), look="NIGHT", crowd={"n": 10, "w": 8, "d": 4, "at": [0, -3], "do": ["idle"], "face": ["confused", "bored"], "kids": "mixed"},
     cam={"size": "wide", "on": [0, -3], "move": "creep"})
shot(W("Sauf moi"), set=room("home", night=True), look="NIGHT", actors=[A("moi", [2.6, -3.3], yaw=0, face="worried", do="look_around")], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(W("Et j'ai vu quelque chose"), set=dict(type="street"), look="OVERCAST", actors=[A("moi", [0, 0], face="shocked")], cam={"size": "close", "on": "moi", "move": "push_in", "dist": 1.1}, fx=RAIN,
     sfx=[{"w": W("Et j'ai vu quelque chose"), "kind": "heartbeat"}])
shot(W("Pendant l'averse"), set=dict(type="square"), look="OVERCAST", actors=[A("gris", [-0.8, -2.5], to=[-0.8, 1.5], yaw=0, do="walk", face="neutral"), A("gris2", [0.8, -3.0], to=[0.8, 1.0], yaw=0, do="walk", face="neutral")],
     cam={"size": "wide", "on": [0, -0.5], "angle": "low", "move": "push_in"}, fx=RAIN, sfx=[{"w": W("manteau gris"), "kind": "sting", "gain": 0.6}])
shot(W("Ils marchaient sous la pluie"), set=dict(type="street"), look="OVERCAST", actors=[A("gris", [0, 0], do="walk", face="neutral")], cam={"size": "medium", "on": "gris", "move": "pan_right"}, fx=RAIN)
shot(W("Et eux non plus"), set=dict(type="street"), look="OVERCAST", actors=[A("gris", [0, 0], face="evil")], cam={"size": "close", "on": "gris", "move": "push_in"}, fx=RAIN)
shot(W("Ils sont entrés chez Léa"), set=room("home", night=True, pieces=[dict(type="bed", at=[-3.6, -3.0])]), look="DARK", actors=[A("gris", [-2.0, -2.6], yaw=-60, do="reach", face="neutral"), A("gris2", [0.4, -1.4], yaw=180, face="neutral", look=0.3)],
     cam={"from": [1.6, 1.7, 1.2], "to": [-1.4, 1.0, -2.4], "fov": 48, "end": {"from": [1.2, 1.6, 0.4], "to": [-1.4, 1.0, -2.4], "fov": 46}}, sfx=[{"w": W("Ils ont pris"), "kind": "creak"}])
shot(W("Et ils sont repartis"), set=dict(type="street"), look="OVERCAST", actors=[A("gris", [-0.4, 0], to=[-0.4, -6], yaw=180, do="walk", holds="box"), A("gris2", [0.5, 0.2], to=[0.5, -5.8], yaw=180, do="walk")],
     cam={"size": "wide", "on": [0, -2], "move": "static"}, fx=RAIN)
# Léa ne sait plus
shot(W("Le lendemain"), set=SCHOOL, look="DAY_SUN", actors=[A("lea", [0, -1.8], to=[0, -0.6], yaw=0, do="walk", face="smile")], cam={"size": "full", "on": "lea", "move": "push_in"})
shot(W("Mais elle ne savait plus"), set=SCHOOL, look="INDOOR_COOL", actors=[A("moi", [0, -1.4], face="sad")], cam={"size": "close", "on": "moi", "move": "push_in"}, sfx=[{"w": W("qui j'étais"), "kind": "sting", "gain": 0.6}])
shot(W("Salut elle a dit"), set=SCHOOL, look="INDOOR_COOL", actors=[A("lea", [-0.5, -1.4], face_to="moi", do="wave", face="smile", talk=True), A("moi", [0.5, -1.2], face_to="lea", face="shocked")],
     cam={"size": "medium", "on": "lea", "ots": "moi"})
shot(W("On est amis"), set=dict(type="field"), look="GOLDEN", actors=[A("lea", [-0.5, 0], face_to="moi", do="laugh", face="laugh"), A("moi", [0.5, 0], face_to="lea", do="laugh", face="laugh")],
     cam={"size": "full", "on": ["lea", "moi"], "move": "orbit_left"}, fx=[{"type": "tint", "color": "rgba(255,200,140,0.22)"}, {"type": "leaves"}], sfx=[{"w": W("On est amis"), "kind": "chime"}])
# la menace
shot(W("Ce soir la météo"), set=dict(type="street", night=True), look="SPOOKY", cam={"size": "establishing", "on": [0, -6], "move": "crane_up"}, fx=[{"type": "rain"}, {"type": "flash", "w": W("Beaucoup de pluie"), "dur": 0.2}],
     sfx=[{"w": W("Beaucoup de pluie"), "kind": "crash", "gain": 0.7}])
shot(W("Trois jours"), set=room("home", night=True), look="NIGHT", actors=[A("moi", [0, -2.0], face="scared")], cam={"size": "close", "on": "moi", "move": "push_in"}, fx=[{"type": "rain"}])
shot(W("Et ce matin"), set=room("home", pieces=[door(), dict(type="letter", at=[0.3, -3.6])]), look="INDOOR_COOL", actors=[A("moi", [0.3, -2.6], yaw=180, do="reach", face="confused")],
     cam={"from": [0.9, 1.6, -0.2], "to": [0.4, 1.0, -4.3], "fov": 44}, sfx=[{"w": W("sous ma porte"), "kind": "swoosh_up"}])
st, cm = letter(["On sait que tu", "n'oublies pas."], color="#a81e2a", paper="#d8dce4")
shot(W("On sait que tu"), set=st, look="DARK", cam=cm, fx=[{"type": "shake", "w": W("On sait que tu"), "dur": 0.4, "amount": 0.05}, {"type": "flash", "w": W("On sait que tu"), "dur": 0.2}], sfx=[{"w": W("On sait que tu"), "kind": "sting"}])
shot(W("Abonne-toi"), set=dict(type="street"), look="OVERCAST", actors=[A("gris", [-1.2, -4.0], yaw=0, face="evil"), A("gris2", [1.2, -4.2], yaw=0, face="evil"), A("moi", [0, 0.6], yaw=180, face="scared")],
     cam={"size": "wide", "on": [0, -2.0], "move": "push_in"}, fx=RAIN + [{"type": "title", "w": W("Abonne-toi"), "text": "PARTIE 2 ?", "y": 0.2, "size": 120}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
save("Ici, quand il pleut, tout le monde oublie ☔ (Partie 1)", S, ["moi", "lea", "boulanger", "mamie", "maire", "maman", "papi", "gris", "gris2"],
     ["pleut", "oublie", "pluie", "Biscuit.", "secret.", "jamais.", "gris", "Léa", "nouveau", "pas.", "Abonne-toi"],
     {"mood": "mystery", "stop_at_word": W("On sait que tu"), "level": 0.5})
