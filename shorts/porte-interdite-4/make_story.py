import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["petitpapi"] = {"skin": "#e0a878", "shirt": "#4a7a3a", "shirt_detail": "vest", "shirt2": "#5a3a22", "pants": "#4a4a4a", "hair": {"style": "short", "color": "#3a2a1a"}, "glasses": True, "kid": True}
CAST["ombre"] = {"skin": "#1a1a22", "shirt": "#14141c", "shirt_detail": "hoodie", "pants": "#14141c", "hair": {"style": "spiky", "color": "#0a0a10"}, "kid": True}
CAST["lea_maman"] = {"skin": "#f2c79b", "shirt": "#d8563a", "shirt_detail": "buttons", "shirt2": "#f4e0c0", "pants": "#3a3a5a", "hair": {"style": "long", "color": "#5a3820"}, "kid": True}
CAST["ombre_maman"] = {"skin": "#1a1a22", "shirt": "#14141c", "shirt_detail": "buttons", "pants": "#14141c", "hair": {"style": "long", "color": "#0a0a10"}, "kid": True}
S = []
def shot(w, **k): S.append(dict(w=w, **k))
GOLD = dict(color="#c8963a", lock=True, glow="#ffd84a")
OTHER = dict(wall="#3a3a6a", night=True)
TABLE = [dict(type="table", at=[0, -2.6]), dict(type="chair", at=[-0.8, -3.3]), dict(type="chair", at=[0.8, -3.3])]
# hook + rappel
shot(0, set=room("home", night=True), look="DARK", actors=[A("moi", [0, -2.0], face="scared", do="scared")], cam={"size": "close", "on": "moi", "move": "push_in"},
     fx=[{"type": "title", "t": 0, "dur": 2.4, "text": "IL EST RENTRÉ", "y": 0.16, "size": 130}], sfx=[{"w": 0, "kind": "heartbeat"}])
shot(W("Je suis ressorti"), set=room("home", night=True, pieces=[door(**GOLD, open=0.0)]), look="NIGHT", actors=[A("moi", [0.2, -2.6], yaw=0, face="worried")],
     cam={"size": "full", "on": [0.2, -3.0], "move": "push_in"})
shot(W("Et maintenant"), set=room("home", night=True, pieces=[dict(type="bed", at=[-1.0, -2.8])]), look="NIGHT", actors=[A("ombre", [-1.0, -2.6], do="sleep", face="sleepy")],
     cam={"size": "full", "on": [-1.0, -2.8], "move": "creep"}, sfx=[{"w": W("Et maintenant") + 3, "kind": "sting", "gain": 0.5}])
# famille
shot(W("Maman l'appelle"), set=room("home", pieces=[dict(type="chair", at=[-0.8, -3.3])]), look="INDOOR_WARM", actors=[A("maman", [1.3, -2.9], face_to="ombre", do="give", face="happy", talk=True), A("ombre", [-0.8, -3.3], yaw=0, do="sit", face="smug")],
     cam={"size": "full", "on": ["maman", "ombre"], "move": "push_in"})
shot(W("Et Papi lui"), set=room("home"), look="INDOOR_WARM", actors=[A("papi", [0, -2.2], face="sad")], cam={"size": "close", "on": "papi", "move": "push_in"})
# nuit
shot(W("Cette nuit"), set=room("home", night=True), look="NIGHT", actors=[A("moi", [2.6, -3.0], yaw=0, do="sit", face="worried")], cam={"size": "medium", "on": "moi", "move": "push_in"},
     sfx=[{"w": W("trois heures"), "kind": "tick"}])
shot(W("ma porte s'est ouverte"), set=room("home", night=True, pieces=[door(x=0.3, open=0.8)]), look="DARK", actors=[A("ombre", [0.3, -3.6], yaw=0, face="neutral")],
     cam={"size": "full", "on": [0.3, -3.8], "move": "push_in"}, sfx=[{"w": W("ma porte s'est ouverte") + 2, "kind": "creak"}])
shot(W("Mon ombre"), set=room("home", night=True), look="SPOOKY", actors=[A("ombre", [0, -2.0], face="neutral")], cam={"size": "medium", "on": "ombre", "move": "push_in"}, sfx=[{"w": W("Mon ombre"), "kind": "heartbeat"}])
shot(W("J'ai pris la clé"), set=room("home", night=True), look="NIGHT", actors=[A("moi", [0, -2.0], do="hold_up", holds="key", face="angry")], cam={"size": "close", "on": "moi", "move": "push_in"},
     fx=[{"type": "sparkles"}], sfx=[{"w": W("J'ai pris la clé"), "kind": "chime"}])
shot(W("Mais il s'est assis"), set=room("home", night=True, pieces=[dict(type="bed", at=[0, -2.8])]), look="NIGHT", actors=[A("ombre", [0.3, -2.4], yaw=0, do="sit", face="sad")],
     cam={"size": "full", "on": [0.2, -2.6], "move": "creep"})
shot(W("Je ne suis pas méchant"), set=room("home", night=True), look="NIGHT", actors=[A("ombre", [0, -2.0], do="talk", face="sad", talk=True)], cam={"size": "close", "on": "ombre", "move": "push_in"})
shot(W("Celle que tu as laissée"), set=room("home", **OTHER, pieces=[door(**GOLD, open=0.0)]), look="DREAM", actors=[A("ombre", [0.3, -2.8], yaw=0, do="sad", face="cry")],
     cam={"size": "full", "on": [0.3, -3.2], "move": "pull_out"}, fx=[{"type": "snow"}])
# photo
shot(W("Il m'a tendu"), set=room("home", night=True), look="NIGHT", actors=[A("ombre", [-0.5, -2.0], face_to="moi", do="give", holds="letter", face="sad"), A("moi", [0.5, -1.9], face_to="ombre", face="confused")],
     cam={"size": "full", "on": [0, -2.0], "move": "push_in"})
shot(W("Maman à dix ans"), set=room("home", pieces=[door(**GOLD)]), look="DREAM", actors=[A("lea_maman", [0.0, -3.0], yaw=0, face="smile"), A("ombre_maman", [0.9, -3.0], yaw=0, face="neutral")],
     cam={"size": "full", "on": [0.45, -3.2], "move": "creep"}, fx=[{"type": "tint", "color": "rgba(255,200,140,0.25)"}], sfx=[{"w": W("une petite fille toute noire"), "kind": "sting", "gain": 0.6}])
shot(W("Ta maman aussi"), set=room("home", night=True), look="NIGHT", actors=[A("ombre", [0, -2.0], do="talk", face="neutral", talk=True)], cam={"size": "close", "on": "ombre", "move": "push_in"})
shot(W("La vraie"), set=room("home", **OTHER), look="NIGHT", actors=[A("lea_maman", [0, -2.6], yaw=0, do="sit", face="sad")], cam={"size": "full", "on": [0, -2.6], "move": "push_in"}, fx=[{"type": "snow"}],
     sfx=[{"w": W("trente ans"), "kind": "bell", "gain": 0.5}])
shot(W("Alors j'ai compris"), set=room("home"), look="INDOOR_WARM", actors=[A("maman", [0, -2.0], face="happy")], cam={"size": "close", "on": "maman", "move": "push_in"})
shot(W("Il lui manquait"), set=room("home"), look="INDOOR_COOL", actors=[A("maman", [0, -2.0], face="neutral", look=0.5)], cam={"size": "medium", "on": "maman", "move": "pull_out"})
shot(W("Si on se reprend"), set=room("home", night=True), look="NIGHT", actors=[A("ombre", [-0.5, -2.0], face_to="moi", do="talk", face="determined", talk=True), A("moi", [0.5, -1.9], face_to="ombre", face="worried")],
     cam={"size": "medium", "on": "ombre", "ots": "moi"})
# descente
shot(W("On est descendus"), set=room("home", night=True), look="NIGHT", actors=[A("moi", [-1.5, -1.0], to=[0.5, -2.0], do="walk", face="worried"), A("ombre", [-2.2, -1.2], to=[-0.3, -2.2], do="walk", face="worried")],
     cam={"size": "wide", "on": [-0.5, -1.6], "move": "pan_right"})
shot(W("Papi nous attendait"), set=room("home", night=True), look="NIGHT", actors=[A("papi", [0, -2.4], yaw=0, face="determined")], cam={"size": "medium", "on": "papi", "move": "push_in"})
shot(W("Moi aussi j'ai laissé"), set=room("home", night=True), look="NIGHT", actors=[A("papi", [0, -2.2], do="talk", face="sad", talk=True)], cam={"size": "close", "on": "papi", "move": "push_in"})
# la porte
shot(W("La porte dorée"), set=room("home", night=True, pieces=[door(**GOLD, open=0.0)]), look="NIGHT", actors=[A("moi", [0.6, -2.4], yaw=180, face="determined"), A("ombre", [-0.4, -2.4], yaw=180, face="determined"), A("papi", [1.6, -1.8], yaw=200, face="worried")],
     cam={"from": [0.4, 1.8, 1.6], "to": [0.3, 1.2, -4.3], "fov": 50, "end": {"from": [0.4, 1.7, 0.6], "to": [0.3, 1.2, -4.3], "fov": 48}}, fx=[{"type": "sparkles"}], sfx=[{"w": W("La porte dorée"), "kind": "magic"}])
shot(W("J'ai tourné la clé"), set=room("home", night=True, pieces=[door(**GOLD, open=1.0)]), look="DREAM", cam={"from": [0.3, 1.4, -0.4], "to": [0.3, 1.2, -4.3], "fov": 46, "end": {"from": [0.3, 1.35, -1.8], "to": [0.3, 1.2, -4.3], "fov": 42}},
     fx=[{"type": "flash", "w": W("Une lumière immense"), "dur": 0.4}, {"type": "sparkles"}], sfx=[{"w": W("J'ai tourné la clé") + 3, "kind": "click"}, {"w": W("Une lumière immense"), "kind": "whoosh"}])
shot(W("De l'autre côté", after=W("J'ai tourné la clé")), set=room("home", **OTHER), look="NIGHT", actors=[A("lea_maman", [-0.6, -2.4], yaw=0, face="amazed"), A("petitpapi", [0.6, -2.4], yaw=0, face="amazed")],
     cam={"size": "full", "on": [0, -2.4], "move": "push_in"}, fx=[{"type": "snow"}, {"type": "sparkles"}])
shot(W("J'ai pris la main"), set=room("home", **OTHER), look="NIGHT", actors=[A("moi", [0.4, -2.0], face_to="ombre", do="give", face="determined"), A("ombre", [-0.4, -2.0], face_to="moi", do="give", face="smile")],
     cam={"size": "medium", "on": [0, -2.0], "move": "orbit_left"}, fx=[{"type": "sparkles"}])
shot(W("Papi a pris celle"), set=room("home", **OTHER), look="NIGHT", actors=[A("papi", [0.5, -2.0], face_to="petitpapi", do="give", face="cry"), A("petitpapi", [-0.4, -2.2], face_to="papi", do="give", face="smile")],
     cam={"size": "full", "on": [0, -2.1], "move": "push_in"})
shot(W("Et Maman en pyjama"), set=room("home", **OTHER), look="NIGHT", actors=[A("maman", [0.5, -2.0], face_to="lea_maman", do="sit", face="sad"), A("lea_maman", [-0.4, -2.2], face_to="maman", face="smile")],
     cam={"size": "full", "on": [0, -2.1], "move": "push_in"})
shot(W("Elle a pleuré"), set=room("home", **OTHER), look="NIGHT", actors=[A("maman", [0, -2.0], face="cry", do="sad")], cam={"size": "close", "on": "maman", "move": "push_in"}, sfx=[{"w": W("Elle a pleuré"), "kind": "chime", "gain": 0.6}])
shot(W("Puis il y a eu"), set=room("home", **OTHER), look="DREAM", cam={"size": "wide", "on": [0, -2.2], "move": "zoom_in"}, fx=[{"type": "flash", "w": W("grand flash"), "dur": 0.8, "amount": 1.0}, {"type": "sparkles"}],
     sfx=[{"w": W("grand flash"), "kind": "swoosh_up"}])
shot(W("Et quand j'ai rouvert"), set=room("home"), look="MORNING", actors=[A("papi", [-1.0, -2.2], face="happy", face_to="moi"), A("maman", [1.0, -2.2], face="happy", face_to="moi"), A("moi", [0, -1.8], yaw=0, face="happy")],
     cam={"size": "full", "on": [0, -2.0], "move": "push_in"}, fx=[{"type": "fade_in", "dur": 0.6}])
shot(W("Entiers"), set=room("home"), look="MORNING", actors=[A("maman", [-0.4, -2.0], face_to="moi", do="give", face="love"), A("moi", [0.4, -2.0], face_to="maman", do="give", face="happy")],
     cam={"size": "medium", "on": [0, -2.0], "move": "orbit_right"}, fx=[{"type": "hearts"}], sfx=[{"w": W("Entiers"), "kind": "chime"}])
shot(W("Depuis dans ce monde"), set=dict(type="street"), look="GOLDEN", cam={"size": "establishing", "on": [0, -6], "move": "crane_up"}, fx=[{"type": "leaves"}])
shot(W("Mais nous"), set=room("home", pieces=[door(**GOLD, open=0.0)]), look="GOLDEN", actors=[A("moi", [0.3, -2.4], yaw=180, face="smile")], cam={"size": "full", "on": [0.3, -3.0], "move": "pull_out"},
     fx=[{"type": "sparkles"}])
shot(W("Abonne-toi"), set=room("home", pieces=[door(**GOLD, open=0.0)]), look="GOLDEN", actors=[A("moi", [0.3, -1.8], yaw=0, do="wave", face="happy")],
     cam={"size": "full", "on": [0.3, -2.2], "move": "push_in"}, fx=[{"type": "title", "w": W("Abonne-toi"), "text": "FIN", "y": 0.2, "size": 150}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
save("Ici, chaque maison a une porte interdite 🚪 (Partie 4)", S, ["moi", "ombre", "papi", "petitpapi", "maman", "lea_maman", "ombre_maman"],
     ["porte", "ombre.", "peur.", "Maman", "Papi", "vraie", "trente", "pleuré.", "Entiers.", "Abonne-toi"],
     {"mood": "mystery", "stop_at_word": W("Puis il y a eu"), "level": 0.5})
