import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
S = []
def shot(w, **k): S.append(dict(w=w, **k))
MAIL = dict(type="mailbox", at=[0, -1.2], color="#7a4a2a")
SQ = lambda pieces=None, **k: dict(type="square", pieces=pieces or [MAIL], **k)
HANG = [dict(type="box", at=[-3.6 + (i % 8) * 1.0, -1.0 - (i // 8) * 1.2], w=0.35, h=0.25, d=0.02, y=3.1 + 0.25 * ((i * 7) % 3), color="#f4ecd8") for i in range(32)]
TURQ = dict(type="box", at=[0.4, -2.2], w=0.4, h=0.28, d=0.03, y=3.3, color="#2fa4a8", glow=0.9)
DESK = [dict(type="table", at=[0, -3.0], w=2.2, color="#4a3020"), dict(type="chair", at=[0, -3.8]), dict(type="candle", at=[-0.7, -3.0], y_offset=0.96)]
HALL = lambda extra=(), turq=True: room("cave", night=True, pieces=HANG + DESK + ([TURQ] if turq else []) + list(extra))
FALLING = room("cave", night=True, pieces=DESK + [dict(type="box", at=[-3.6 + (i % 8) * 1.0, -1.0 - (i // 8) * 1.2], w=0.35, h=0.25, d=0.02, y=0.02, color="#f4ecd8") for i in range(32)])
HAT = dict(type="box", at=[0, -3.0], w=0.38, h=0.36, d=0.36, y=0.18, color="#1a1a22")
# hook + rappel
shot(0, set=HALL(), look="INDOOR_WARM", actors=[A("maire", [0, -2.0], face="evil")], cam={"size": "close", "on": "maire", "angle": "low", "move": "push_in"},
     fx=[{"type": "title", "t": 0, "dur": 2.4, "text": "DIS NON", "y": 0.16, "size": 150}], sfx=[{"w": 0, "kind": "sting", "gain": 0.6}])
shot(W("Sous la vieille boîte"), set=HALL(), look="DARK", actors=[A("lea", [-0.6, 1.0], yaw=180, face="scared"), A("moi", [0.6, 1.0], yaw=180, face="shocked")],
     cam={"from": [0, 2.6, 4.6], "to": [0, 1.4, -2.5], "fov": 52, "end": {"from": [0, 2.2, 3.4], "to": [0, 1.6, -2.5], "fov": 48}}, fx=[{"type": "dust"}])
shot(W("Bonjour mon garçon"), set=HALL(), look="INDOOR_COOL", actors=[A("maire", [0, -3.75], yaw=0, do="sit", face="smug", talk=True)], cam={"size": "medium", "on": "maire", "move": "push_in"})
shot(W("Il réparait tout"), set=dict(type="street"), look="OVERCAST", cam={"size": "establishing", "on": [0, -6], "move": "pan_left"}, fx=[{"type": "rain"}])
shot(W("Moi je préfère"), set=HALL(), look="INDOOR_COOL", actors=[A("maire", [0, -2.2], do="hands_hips", face="evil", talk=True)], cam={"size": "close", "on": "maire", "angle": "low", "move": "push_in"},
     sfx=[{"w": W("besoin de moi"), "kind": "sting", "gain": 0.6}])
shot(W("Il a levé sa plume"), set=HALL(), look="INDOOR_COOL", actors=[A("maire", [0, -2.2], do="hold_up", holds="wand", face="smug", talk=True)], cam={"size": "medium", "on": "maire", "move": "push_in"})
shot(W("Et toi tu vas m'aider"), set=HALL(), look="DARK", actors=[A("maire", [0, -2.4], face_to="moi", do="point", face="evil", talk=True), A("moi", [0.3, 0.2], face_to="maire", face="scared")],
     cam={"size": "medium", "on": "maire", "ots": "moi"})
# Léa
shot(W("J'ai regardé Léa"), set=HALL(), look="DARK", actors=[A("lea", [0, 0.5], do="hold", holds="letter", face="determined")], cam={"size": "close", "on": "lea", "move": "push_in"})
st, cm = letter(["Quand il te demandera", "de l'aide…", "DIS NON."], color="#a81e2a", night=True)
shot(W("Celle qui disait"), set=st, look="DARK", cam=cm, sfx=[{"w": W("dis non"), "kind": "sting", "gain": 0.6}])
shot(W("Je croyais que"), set=HALL(), look="DARK", actors=[A("moi", [0, 0.5], face="confused", do="think")], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(W("C'était lui"), set=HALL(), look="INDOOR_COOL", actors=[A("maire", [0, -2.2], face="evil")], cam={"size": "extreme", "on": "maire", "move": "push_in"}, sfx=[{"w": W("C'était lui"), "kind": "heartbeat"}])
shot(W("Non a dit Léa"), set=HALL(), look="DARK", actors=[A("lea", [-0.4, 0.5], face_to="maire", do="stomp", face="angry", talk=True), A("moi", [0.5, 0.6], face_to="lea", face="surprised")],
     cam={"size": "full", "on": [0, 0.5], "move": "push_in"}, fx=[{"type": "shake", "w": W("Très fort"), "dur": 0.3, "amount": 0.04}], sfx=[{"w": W("Non a dit Léa"), "kind": "thud"}])
shot(W("Le maire a souri"), set=HALL(), look="INDOOR_COOL", actors=[A("maire", [0, -2.2], do="talk", face="smug", talk=True)], cam={"size": "close", "on": "maire", "move": "push_in"})
st2, cm2 = letter(["Si tu lis ça,", "je n'existe plus."], color="#a81e2a", night=True)
shot(W("Si tu lis ça"), set=st2, look="DARK", cam=cm2, fx=[{"type": "shake", "w": W("Si tu lis ça"), "dur": 0.3, "amount": 0.03}])
shot(W("Elle t'a fait descendre"), set=HALL(), look="INDOOR_COOL", actors=[A("maire", [0, -2.2], do="laugh", face="laugh")], cam={"size": "medium", "on": "maire", "move": "orbit_left"})
# première lettre
shot(W("Et là tout est devenu"), set=HALL(), look="DARK", actors=[A("moi", [0, 0.5], face="shocked")], cam={"size": "close", "on": "moi", "move": "push_in", "dist": 1.1}, sfx=[{"w": W("Et là tout est devenu"), "kind": "ding"}])
st3, cm3 = letter(["NE FAIS CONFIANCE", "À PERSONNE.", "MÊME PAS À MOI."], color="#a81e2a")
shot(W("Ma toute première lettre"), set=st3, look="INDOOR_WARM", cam=cm3, fx=[{"type": "tint", "color": "rgba(255,200,140,0.2)"}])
shot(W("Même pas aux lettres"), set=HALL(), look="DARK", actors=[A("moi", [0, 0.5], face="determined")], cam={"size": "close", "on": "moi", "move": "push_in"})
# l'enveloppe turquoise
shot(W("J'ai levé les yeux"), set=HALL(), look="DARK", cam={"from": [0, 1.4, 1.5], "to": [0, 3.6, -2.0], "fov": 52, "end": {"from": [0, 1.4, 1.0], "to": [0.3, 3.5, -2.2], "fov": 46}}, fx=[{"type": "dust"}, {"type": "fireflies"}])
shot(W("Une enveloppe turquoise"), set=HALL(), look="DARK", cam={"from": [0.4, 2.6, -0.6], "to": [0.4, 3.3, -2.2], "fov": 36}, fx=[{"type": "sparkles"}], sfx=[{"w": W("Une enveloppe turquoise"), "kind": "chime"}])
shot(W("Je suis monté sur la table"), set=HALL(), look="DARK", actors=[A("moi", [0.3, -3.0], y=0.95, yaw=180, do="reach", face="determined"), A("maire", [-1.2, -2.2], face_to="moi", do="scared", face="angry", talk=True),
     A("lea", [-1.6, -1.8], face_to="maire", do="reach", face="angry")], cam={"size": "wide", "on": [-0.4, -2.4], "move": "push_in"}, sfx=[{"w": W("Le maire a crié"), "kind": "whoosh"}])
shot(W("Et j'ai ouvert l'enveloppe"), set=HALL(), look="DREAM", actors=[A("moi", [0, -1.6], do="hold_up", holds="letter", face="amazed")], cam={"size": "close", "on": "moi", "move": "push_in"},
     fx=[{"type": "sparkles"}, {"type": "flash", "w": W("Et j'ai ouvert l'enveloppe") + 3, "dur": 0.3}], sfx=[{"w": W("Et j'ai ouvert l'enveloppe") + 3, "kind": "magic"}])
shot(W("Il y avait une voix"), set=room("home", night=True, pieces=[dict(type="table", at=[0, -2.4]), dict(type="candle", at=[-0.5, -2.4], y_offset=0.96)]), look="DREAM",
     actors=[A("moi_grand", [0, -3.1], yaw=0, do="sit", face="smile", talk=True)], cam={"size": "medium", "on": "moi_grand", "move": "push_in"}, fx=[{"type": "sparkles"}, {"type": "tint", "color": "rgba(140,220,230,0.18)"}])
# la phrase
shot(W("J'ai pris la plume"), set=HALL(), look="DARK", actors=[A("moi", [0, -2.3], yaw=0, holds="wand", do="hold", face="determined", look=0.6)], cam={"size": "medium", "on": "moi", "move": "push_in"})
shot(W("Le maire s'est figé"), set=HALL(), look="INDOOR_COOL", actors=[A("maire", [0, -1.6], face="shocked", do="scared")], cam={"size": "close", "on": "maire", "move": "push_in"})
st4, cm4 = letter(["À partir de demain,", "chacun écrira", "sa propre lettre."], color="#1e6a7a", paper="#f4ecd8")
shot(W("J'ai écrit"), set=st4, look="INDOOR_WARM", cam=cm4, sfx=[{"w": W("sa propre lettre"), "kind": "chime"}])
shot(W("Le plafond a tremblé"), set=HALL(), look="DARK", cam={"size": "wide", "on": [0, -2.0], "move": "crane_up"},
     fx=[{"type": "shake", "w": W("Le plafond a tremblé"), "dur": 1.2, "amount": 0.06}, {"type": "dust"}, {"type": "confetti"}], sfx=[{"w": W("Le plafond a tremblé"), "kind": "crash"}])
shot(W("Et quand elles ont touché"), set=room("cave", night=True, pieces=DESK + [HAT] + [dict(type="box", at=[-3.6 + (i % 8) * 1.0, -1.0 - (i // 8) * 1.2], w=0.35, h=0.25, d=0.02, y=0.02, color="#f4ecd8") for i in range(32)]),
     look="DARK", cam={"size": "full", "on": [0, -3.0], "move": "push_in"}, fx=[{"type": "dust"}], sfx=[{"w": W("Juste son chapeau"), "kind": "sting", "gain": 0.6}])
# le lendemain
shot(W("Le lendemain"), set=SQ(), look="MORNING", cam={"size": "establishing", "on": [0, -1.2], "move": "crane_up"}, sfx=[{"w": W("sept heures pile"), "kind": "bell"}])
shot(W("Alors toute la ville"), set=SQ(), look="MORNING", crowd={"n": 16, "w": 8, "d": 5, "at": [0, -2.5], "do": ["sit"], "face": ["smile", "happy", "neutral"], "kids": "mixed"},
     cam={"size": "wide", "on": [0, -2.5], "move": "push_in"}, fx=[{"type": "leaves"}])
shot(W("Moi j'ai écrit"), set=SQ(), look="MORNING", actors=[A("moi", [0.4, 0.2], do="sit", holds="letter", face="smile"), A("lea", [-0.5, 0.3], do="sit", holds="letter", face="happy")],
     cam={"size": "full", "on": [0, 0.2], "move": "orbit_left"})
st5, cm5 = letter(["Je t'attends."], color="#1e6a7a")
shot(W("Je t'attends"), set=st5, look="INDOOR_WARM", cam=cm5)
shot(W("Et le soir"), set=SQ(night=True), look="NIGHT", actors=[A("moi", [0.15, -0.5], yaw=180, do="reach", face="amazed")],
     cam={"from": [0.9, 1.4, 1.9], "to": [0, 1.0, -1.2], "fov": 44, "end": {"from": [0.6, 1.3, 0.9], "to": [0, 1.0, -1.2], "fov": 40}}, fx=[{"type": "fireflies"}], sfx=[{"w": W("une réponse"), "kind": "ding"}])
st6, cm6 = letter(["Merci."], color="#1e6a7a", night=True)
shot(W("Un seul mot"), set=st6, look="NIGHT", cam=cm6, fx=[{"type": "sparkles"}], sfx=[{"w": W("Merci"), "kind": "chime"}])
shot(W("Abonne-toi"), set=SQ(night=True), look="NIGHT", actors=[A("moi", [0, 0.2], do="hold_up", holds="letter", face="happy")], cam={"size": "full", "on": "moi", "move": "push_in"},
     fx=[{"type": "fireflies"}, {"type": "title", "w": W("Abonne-toi"), "text": "FIN", "y": 0.2, "size": 150}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
save("Ici, à dix ans, tu reçois une lettre du futur ✉️ (Partie 4)", S, ["moi", "moi_grand", "lea", "maire"],
     ["lettre", "non.", "lui.", "maire", "plume.", "turquoise", "chapeau.", "Merci.", "attends.", "Abonne-toi"],
     {"mood": "mystery", "stop_at_word": W("Le plafond a tremblé"), "level": 0.5})
