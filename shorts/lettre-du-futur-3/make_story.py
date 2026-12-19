import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
S = []
def shot(w, **k): S.append(dict(w=w, **k))
MAIL = dict(type="mailbox", at=[0, -1.2], color="#7a4a2a")
SQ = lambda pieces=None, **k: dict(type="square", pieces=pieces or [MAIL], **k)
MAILCAM = {"from": [0.9, 1.4, 1.9], "to": [0, 1.0, -1.2], "fov": 44, "end": {"from": [0.6, 1.3, 0.9], "to": [0, 1.0, -1.2], "fov": 40}}
HANG = [dict(type="box", at=[-3.6 + (i % 8) * 1.0, -1.0 - (i // 8) * 1.2], w=0.35, h=0.25, d=0.02, y=3.1 + 0.25 * ((i * 7) % 3), color="#f4ecd8") for i in range(32)]
DESK = [dict(type="table", at=[0, -3.0], w=2.2, color="#4a3020"), dict(type="chair", at=[0, -3.8]), dict(type="candle", at=[-0.7, -3.0], y_offset=0.96),
        dict(type="box", at=[0, -4.15], w=0.75, h=0.55, d=0.08, y=1.15, color="#2fa4a8")]
HALLSET = lambda extra=(): room("cave", night=True, pieces=HANG + DESK + list(extra))
# hook + rappel
st, cm = letter(["DERNIÈRE LETTRE", "Si tu lis ça,", "je n'existe plus."], color="#a81e2a", night=True)
shot(0, set=SQ(night=True), look="NIGHT", actors=[A("moi", [0, 0.2], do="hold", holds="letter", face="shocked")], cam={"size": "close", "on": "moi", "move": "push_in"},
     fx=[{"type": "title", "t": 0, "dur": 2.4, "text": "DERNIÈRE LETTRE", "y": 0.16, "size": 130}], sfx=[{"w": 0, "kind": "heartbeat"}])
shot(W("Ce matin"), set=st, look="DARK", cam=cm, fx=[{"type": "shake", "w": W("je n'existe plus"), "dur": 0.3, "amount": 0.03}], sfx=[{"w": W("je n'existe plus"), "kind": "sting", "gain": 0.7}])
shot(W("Léa m'a pris la lettre"), set=SQ(), look="MORNING", actors=[A("lea", [-0.5, 0.4], face_to="moi", do="reach", face="determined", talk=True), A("moi", [0.5, 0.5], face_to="lea", holds="letter", face="worried")],
     cam={"size": "full", "on": ["lea", "moi"], "move": "push_in"})
st2, cm2 = letter(["Mardi grande pluie : CORRIGÉ", "Boulangerie en feu : CORRIGÉ", "Le pont : CORRIGÉ", "Le bus : CORRIGÉ"], color="#2a2a3a", paper="#e8dcc0")
shot(W("Au dos il y avait"), set=st2, look="INDOOR_WARM", cam=cm2, sfx=[{"w": W("Corrigé"), "kind": "tick"}])
shot(W("Le mardi de la grande pluie"), set=dict(type="street"), look="OVERCAST", cam={"size": "establishing", "on": [0, -6], "move": "crane_up"}, fx=[{"type": "rain"}], sfx=[{"w": W("Le mardi"), "kind": "splash", "gain": 0.6}])
shot(W("Le jour où la boulangerie"), set=room("bakery"), look="INDOOR_WARM", actors=[A("boulanger", [0, -2.2], do="scared", face="scared")], cam={"size": "medium", "on": "boulanger", "move": "push_in"},
     fx=[{"type": "dust"}, {"type": "tint", "color": "rgba(255,120,40,0.18)"}])
shot(W("Ce n'est pas toi"), set=SQ(), look="MORNING", actors=[A("lea", [0, 0.2], do="talk", face="determined", talk=True)], cam={"size": "close", "on": "lea", "move": "push_in"})
shot(W("C'est toi plus vieux"), set=room("home", night=True, pieces=[dict(type="table", at=[0, -2.4]), dict(type="candle", at=[-0.5, -2.4], y_offset=0.96)]), look="DREAM",
     actors=[A("moi_grand", [0, -3.1], yaw=0, do="sit", holds="letter", face="determined")], cam={"size": "full", "on": [0, -2.8], "move": "creep"}, fx=[{"type": "sparkles"}, {"type": "tint", "color": "rgba(255,200,140,0.18)"}])
shot(W("Et maintenant"), set=SQ(), look="OVERCAST", actors=[A("moi", [0, 0.2], face="sad", do="sad")], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(W("Ce qui voulait dire"), set=SQ(), look="OVERCAST", cam={"size": "establishing", "on": [0, -1.2], "move": "pull_out"}, fx=[{"type": "leaves"}], sfx=[{"w": W("Jamais"), "kind": "bell", "gain": 0.6}])
# la ville
shot(W("Autour de nous"), set=SQ(), look="OVERCAST", crowd={"n": 16, "w": 8, "d": 5, "at": [0, -2.5], "face_to": "camera", "do": ["idle", "sad"], "face": ["worried", "sad"], "kids": "mixed"},
     cam={"size": "wide", "on": [0, -2.5], "move": "push_in"})
shot(W("Le boulanger regardait"), set=SQ(), look="OVERCAST", actors=[A("boulanger", [0, 0], face="worried", look=0.6)], cam={"size": "medium", "on": "boulanger", "move": "push_in"})
shot(W("Mamie Rose pleurait"), set=SQ(), look="OVERCAST", actors=[A("mamie", [0, 0], face="cry", do="sad")], cam={"size": "close", "on": "mamie", "move": "push_in"})
shot(W("Le maire lui"), set=SQ(), look="OVERCAST", actors=[A("maire", [0, 0], face="smug", do="hands_hips")], cam={"size": "close", "on": "maire", "angle": "low", "move": "push_in"},
     sfx=[{"w": W("souriait"), "kind": "sting", "gain": 0.6}])
# il est dans la boîte
shot(W("C'est là que j'ai vu"), set=SQ(), look="OVERCAST", actors=[A("moi", [0, 0.2], do="hold_up", holds="letter", face="confused")], cam={"size": "close", "on": "moi", "move": "push_in"})
st3, cm3 = letter(["Il est dans", "la boîte."], color="#a81e2a", paper="#f4ecd8", tilt=0.2)
shot(W("Il est dans la boîte"), set=st3, look="DARK", cam=cm3, fx=[{"type": "shake", "w": W("Il est dans la boîte"), "dur": 0.3, "amount": 0.04}], sfx=[{"w": W("Il est dans la boîte"), "kind": "sting"}])
shot(W("J'ai ouvert la vieille"), set=SQ(), look="OVERCAST", actors=[A("moi", [0.15, -0.5], yaw=180, do="reach", face="determined")], cam=MAILCAM, sfx=[{"w": W("J'ai ouvert") + 2, "kind": "creak"}])
shot(W("Il y avait un escalier"), set=SQ(pieces=[MAIL, dict(type="portal", at=[0, -1.9], color="#6a4aff")]), look="SPOOKY", cam={"from": [1.8, 1.9, 3.4], "to": [0, 1.0, -1.4], "fov": 46, "end": {"from": [1.3, 1.7, 2.4], "to": [0, 1.0, -1.4], "fov": 44}},
     fx=[{"type": "flash", "w": W("Il y avait un escalier"), "dur": 0.3}, {"type": "sparkles"}], sfx=[{"w": W("Il y avait un escalier"), "kind": "magic"}])
shot(W("Qui descendait"), set=room("cave", night=True), look="DARK", actors=[A("moi", [0, -3.6], yaw=0, face="scared")], cam={"size": "wide", "on": [0, -3.6], "move": "drop"}, fx=[{"type": "dust"}])
shot(W("Léa m'a regardé"), set=SQ(), look="OVERCAST", actors=[A("lea", [-0.5, 0.2], face_to="moi", do="talk", face="worried", talk=True), A("moi", [0.5, 0.3], face_to="lea", face="determined")],
     cam={"size": "medium", "on": "lea", "ots": "moi"})
shot(W("Je sais"), set=SQ(), look="OVERCAST", actors=[A("moi", [0, 0.2], do="nod", face="sad", talk=True)], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(W("Alors non"), set=SQ(), look="OVERCAST", actors=[A("lea", [0, 0.2], do="talk", face="smile", talk=True, events=[{"w": W("Et elle est descendue"), "do": "walk"}])], cam={"size": "close", "on": "lea", "move": "push_in"})
# la salle
shot(W("En bas il y avait"), set=HALLSET(), look="DARK", actors=[A("lea", [-0.6, 2.0], yaw=180, face="amazed"), A("moi", [0.6, 2.0], yaw=180, face="amazed")],
     cam={"from": [0, 2.6, 4.6], "to": [0, 1.4, -2.5], "fov": 52, "end": {"from": [0, 2.2, 3.4], "to": [0, 1.6, -2.5], "fov": 48}}, fx=[{"type": "dust"}, {"type": "fireflies"}], sfx=[{"w": W("immense"), "kind": "chime"}])
shot(W("Des milliers de lettres"), set=HALLSET(), look="DARK", cam={"size": "wide", "on": [0, -1.5], "move": "crane_up"}, fx=[{"type": "dust"}])
shot(W("Une grande table"), set=HALLSET(), look="DARK", cam={"size": "full", "on": [0, -3.2], "move": "push_in"}, fx=[{"type": "fireflies"}])
shot(W("Sur le dossier"), set=HALLSET(), look="DARK", cam={"from": [1.2, 1.7, -0.2], "to": [0, 1.0, -4.0], "fov": 42, "end": {"from": [0.9, 1.6, -1.0], "to": [0, 1.0, -4.0], "fov": 40}}, sfx=[{"w": W("Mon sweat"), "kind": "heartbeat"}])
shot(W("Et quelqu'un était déjà"), set=HALLSET(), look="DARK", actors=[A("maire", [0, -3.75], yaw=0, do="sit", face="neutral", look=0.7)], cam={"from": [0, 1.9, 0.8], "to": [0, 1.3, -3.7], "fov": 44, "end": {"from": [0, 1.8, -0.2], "to": [0, 1.3, -3.7], "fov": 42}})
shot(W("Ce n'était pas moi"), set=HALLSET(), look="DARK", actors=[A("moi", [0, 1.0], yaw=180, face="shocked", do="scared")], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(W("C'était le maire"), set=HALLSET(), look="SPOOKY", actors=[A("maire", [0, -3.75], yaw=0, do="sit", face="evil")], cam={"size": "medium", "on": "maire", "angle": "low", "move": "push_in"},
     fx=[{"type": "flash", "w": W("maire", after=W("C'était le")), "dur": 0.2}, {"type": "shake", "w": W("maire", after=W("C'était le")), "dur": 0.4, "amount": 0.05}], sfx=[{"w": W("maire", after=W("C'était le")), "kind": "crash"}])
shot(W("Il a levé les yeux"), set=HALLSET(), look="SPOOKY", actors=[A("maire", [0, -3.75], yaw=0, do="sit", face="smug", talk=True)], cam={"size": "close", "on": "maire", "move": "push_in"})
shot(W("Abonne-toi"), set=HALLSET(), look="DARK", actors=[A("lea", [-0.6, 1.0], yaw=180, face="scared"), A("moi", [0.6, 1.0], yaw=180, face="shocked")],
     cam={"size": "full", "on": [0, 1.0], "move": "push_in"}, fx=[{"type": "title", "w": W("Abonne-toi"), "text": "PARTIE 4 ?", "y": 0.2, "size": 120}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
save("Ici, à dix ans, tu reçois une lettre du futur ✉️ (Partie 3)", S, ["moi", "moi_grand", "lea", "boulanger", "mamie", "maire"],
     ["lettre", "Corrigé.", "boîte.", "maire.", "Jamais.", "escalier.", "sweat.", "avenir.", "Abonne-toi", "non."],
     {"mood": "mystery", "stop_at_word": W("C'était le maire"), "level": 0.5})
