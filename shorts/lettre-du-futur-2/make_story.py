import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
S = []
def shot(w, **k): S.append(dict(w=w, **k))
TOWN = {"n": 22, "w": 9, "d": 6, "at": [0, -1.5], "face_to": "fenetre", "do": ["idle"], "face": ["neutral"], "kids": "mixed"}
WIN = A("fenetre", [0, 9], hidden=True)
TOWN_MOI = {"n": 18, "w": 8, "d": 5, "at": [0, -2.5], "face_to": "moi", "do": ["hold"], "face": ["neutral"], "kids": "mixed"}
MAIL = dict(type="mailbox", at=[0, -1.2])
SQ = lambda **k: dict(type="square", pieces=[MAIL], **k)
# rappel
st, cm = letter(["NE FAIS CONFIANCE", "À PERSONNE.", "MÊME PAS À MOI."], color="#a81e2a")
shot(0, set=room("home"), look="INDOOR_WARM", actors=[A("moi", [0, -2.0], do="hold_up", holds="letter", face="amazed")], cam={"size": "medium", "on": "moi", "move": "push_in"},
     fx=[{"type": "sparkles", "on": "moi"}], sfx=[{"w": 3, "kind": "chime"}])
shot(W("La mienne disait"), set=st, look="DARK", cam=cm, fx=[{"type": "shake", "w": W("Même pas à moi"), "dur": 0.3, "amount": 0.03}], sfx=[{"w": W("Même pas à moi"), "kind": "sting", "gain": 0.7}])
shot(W("Et hier soir"), set=dict(type="street", night=True), look="NIGHT", actors=[WIN], crowd=TOWN,
     cam={"from": [0, 7.5, 8.5], "to": [0, 0.6, -1.5], "fov": 46, "end": {"from": [0, 6.5, 7.0], "to": [0, 0.6, -1.5], "fov": 42}}, fx=[{"type": "fireflies"}])
shot(W("Tous regardaient ma fenêtre"), set=room("home", night=True), look="NIGHT", actors=[A("moi", [2.6, -3.3], yaw=0, do="scared", face="shocked")],
     cam={"size": "close", "on": "moi", "move": "push_in"}, sfx=[{"w": W("Tous regardaient ma fenêtre") + 2, "kind": "heartbeat"}])
# descendre
shot(W("Je suis descendu"), set=dict(type="street", night=True), look="NIGHT", actors=[A("moi", [0, 2.4], to=[0, 1.3], yaw=180, face="scared")], crowd=TOWN_MOI,
     cam={"from": [0.6, 3.4, 6.5], "to": [0, 0.8, -1.5], "fov": 46, "end": {"from": [0.5, 3.0, 5.4], "to": [0, 0.8, -1.5], "fov": 44}}, sfx=[{"w": W("Mes jambes"), "kind": "heartbeat", "gain": 0.6}])
shot(W("Personne ne parlait"), set=dict(type="street", night=True), look="NIGHT",
     actors=[A("boulanger", [-1.1, -0.4], face_to="camera", holds="letter", do="hold", face="neutral"), A("mamie", [0, -0.6], face_to="camera", holds="letter", do="hold", face="neutral"), A("maire", [1.1, -0.4], face_to="camera", holds="letter", do="hold", face="neutral")],
     cam={"size": "full", "on": ["boulanger", "mamie", "maire"], "move": "creep"})
shot(W("même Léa"), set=dict(type="street", night=True), look="NIGHT", actors=[A("lea", [0, 0], holds="letter", do="hold", face="neutral")], cam={"size": "close", "on": "lea", "move": "push_in"})
# tous ouvrent
shot(W("Alors tous en même temps"), set=dict(type="street", night=True), look="NIGHT", actors=[A("moi", [0, 1.6], yaw=180, face="worried")],
     crowd={"n": 18, "w": 8, "d": 5, "at": [0, -2.5], "face_to": "moi", "do": ["hold_up"], "face": ["neutral"], "kids": "mixed"},
     cam={"size": "wide", "on": [0, -1.5], "angle": "high", "move": "push_in"}, sfx=[{"w": W("ont ouvert leur lettre"), "kind": "whoosh"}])
shot(W("Et toutes les lettres"), set=dict(type="street", night=True), look="NIGHT", actors=[A("papi", [0, 0], do="hold_up", holds="letter", face="neutral")], cam={"size": "medium", "on": "papi", "move": "push_in"})
st, cm = letter(["SUIS-LE."], color="#c81e2a", paper="#f4ecd8", night=True)
shot(W("Deux mots"), set=st, look="DARK", cam=cm, fx=[{"type": "shake", "w": W("Suis-le"), "dur": 0.4, "amount": 0.05}], sfx=[{"w": W("Suis-le"), "kind": "sting"}])
shot(W("Le suivre lui"), set=dict(type="street", night=True), look="NIGHT", actors=[A("moi", [0, 0], do="point", face="shocked", events=[{"w": W("Moi", after=W("Le suivre lui")), "do": "scared"}])],
     cam={"size": "close", "on": "moi", "move": "push_in"})
# Maman
shot(W("Maman est sortie"), set=dict(type="street", night=True), look="NIGHT", actors=[A("maman", [-0.6, -0.2], face_to="moi", do="give", holds="letter", face="worried"), A("moi", [0.6, 0.0], face_to="maman", face="confused")],
     cam={"size": "full", "on": ["maman", "moi"], "move": "push_in"})
shot(W("Retourne-la"), set=dict(type="street", night=True), look="NIGHT", actors=[A("maman", [0, 0], do="talk", face="determined", talk=True)], cam={"size": "close", "on": "maman", "move": "push_in"})
st, cm = letter(["   🗺  CARTE", "PLACE  →  ✕"], color="#a81e2a", paper="#e8dcc0", night=True)
st, cm = letter(["LA PLACE", "→ ✕ ←", "LA BOÎTE"], color="#a81e2a", paper="#e8dcc0", night=True)
shot(W("Derrière il y avait"), set=st, look="DARK", cam=cm, sfx=[{"w": W("une croix rouge"), "kind": "ding"}])
shot(W("sur la vieille boîte"), set=SQ(night=True), look="NIGHT", cam={"from": [0.9, 1.4, 1.9], "to": [0, 0.8, -1.2], "fov": 44, "end": {"from": [0.6, 1.25, 0.9], "to": [0, 0.8, -1.2], "fov": 42}}, fx=[{"type": "dust"}], sfx=[{"w": W("rouillée"), "kind": "creak"}])
# Léa
shot(W("Léa m'a pris la main"), set=dict(type="street", night=True), look="NIGHT", actors=[A("lea", [-0.5, 0], face_to="moi", face="worried"), A("moi", [0.5, 0.1], face_to="lea", face="surprised")],
     cam={"size": "full", "on": ["lea", "moi"], "move": "push_in"})
shot(W("Ma lettre à moi"), set=dict(type="street", night=True), look="NIGHT", actors=[A("lea", [0, 0], do="talk", face="worried", talk=True, holds="letter")], cam={"size": "close", "on": "lea", "move": "push_in"})
st, cm = letter(["QUAND IL TE DEMANDERA", "DE L'AIDE…", "DIS NON."], color="#3a3a4a", paper="#f4d0e0", night=True)
shot(W("quand il te demandera"), set=st, look="DARK", cam=cm, sfx=[{"w": W("dis non"), "kind": "sting", "gain": 0.7}])
shot(W("Et tu vas dire non"), set=dict(type="street", night=True), look="NIGHT", actors=[A("moi", [0.35, -1.0], face_to="lea", do="talk", face="worried", talk=True), A("lea", [0, -2.4], face_to="moi", face="neutral")],
     cam={"size": "medium", "on": "lea", "ots": "moi"})
shot(W("Elle a regardé la boîte"), set=dict(type="street", night=True), look="NIGHT", actors=[A("lea", [0, 0], face="determined", head_yaw=25, events=[{"w": W("Non", after=W("Elle a regardé la boîte")), "do": "nod", "face": "smile"}])],
     cam={"size": "close", "on": "lea", "move": "push_in"}, sfx=[{"w": W("Non", after=W("Elle a regardé la boîte")), "kind": "ding"}])
# la place
shot(W("On a marché"), set=dict(type="street", night=True), look="NIGHT", actors=[A("moi", [-0.4, 2.0], to=[-0.4, -2.0], yaw=180, face="determined"), A("lea", [0.4, 2.0], to=[0.4, -2.0], yaw=180, face="determined")],
     crowd={"n": 14, "w": 6, "d": 2, "at": [0, 3.6], "do": ["walk"], "face": ["neutral"], "kids": "mixed"},
     cam={"from": [0, 5.8, 11.0], "to": [0, 0.6, -1.0], "fov": 44, "end": {"from": [0, 5.2, 9.5], "to": [0, 0.6, -1.5], "fov": 42}})
shot(W("L'horloge a sonné"), set=dict(type="square", night=True, hour=7, minute=0, pieces=[MAIL]), look="NIGHT", cam={"size": "establishing", "on": [0, -3], "move": "crane_up"},
     sfx=[{"w": W("sept heures"), "kind": "bell"}, {"w": W("sept heures") + 1, "kind": "bell"}])
shot(W("Et la vieille boîte"), set=SQ(night=True), look="SPOOKY", cam={"from": [-0.9, 1.3, 1.6], "to": [0, 0.8, -1.2], "fov": 44, "end": {"from": [-0.5, 1.2, 0.7], "to": [0, 0.8, -1.2], "fov": 42}},
     fx=[{"type": "shake", "w": W("s'est ouverte toute seule"), "dur": 0.4, "amount": 0.05}, {"type": "flash", "w": W("s'est ouverte toute seule") + 2, "dur": 0.3}, {"type": "sparkles"}],
     sfx=[{"w": W("s'est ouverte toute seule"), "kind": "creak", "gain": 1.2}, {"w": W("s'est ouverte toute seule") + 2, "kind": "magic"}])
shot(W("Une lettre en est sortie"), set=SQ(night=True), look="NIGHT", actors=[A("moi", [0, 0.9], do="reach", face="amazed")], cam={"size": "medium", "on": "moi", "move": "push_in"},
     fx=[{"type": "sparkles", "on": "moi"}], sfx=[{"w": W("Elle a volé"), "kind": "whoosh"}])
shot(W("Sur l'enveloppe"), set=SQ(night=True), look="NIGHT", actors=[A("moi", [0, 0.9], do="hold_up", holds="letter", face="shocked")], cam={"size": "close", "on": "moi", "move": "push_in"})
st, cm = letter(["DERNIÈRE", "LETTRE."], color="#2a2a3a", paper="#f4ecd8", night=True)
shot(W("Et il y avait écrit"), set=st, look="DARK", cam=cm, sfx=[{"w": W("Dernière lettre"), "kind": "sting", "gain": 0.8}])
shot(W("Je l'ai ouverte"), set=SQ(night=True), look="NIGHT", actors=[A("moi", [0, 0.9], do="hold", holds="letter", face="worried")],
     crowd={"n": 14, "w": 8, "d": 3, "at": [0, 4.0], "face_to": "moi", "do": ["idle"], "face": ["neutral"], "kids": "mixed"},
     cam={"size": "medium", "on": "moi", "angle": "high", "move": "push_in"}, sfx=[{"w": W("Une seule phrase"), "kind": "heartbeat"}])
st, cm = letter(["SI TU LIS ÇA,", "C'EST QUE", "JE N'EXISTE PLUS."], color="#c81e2a", paper="#e8e0cc", night=True)
shot(W("Si tu lis ça"), set=st, look="DARK", cam=cm, fx=[{"type": "shake", "w": W("je n'existe plus"), "dur": 0.5, "amount": 0.05}], sfx=[{"w": W("je n'existe plus"), "kind": "sting"}])
shot(W("Abonne-toi"), set=SQ(night=True), look="NIGHT", actors=[A("moi", [0, 0.9], do="scared", holds="letter", face="shocked")], cam={"size": "close", "on": "moi", "move": "push_in"},
     fx=[{"type": "title", "w": W("Abonne-toi"), "text": "PARTIE 3 ?", "y": 0.2, "size": 120}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
CAST["fenetre"] = CAST["moi"]
save("Ici, à dix ans, tu reçois une lettre du futur ✉️ (Partie 2)", S, ["moi", "lea", "boulanger", "mamie", "maire", "papi", "maman", "fenetre"],
     ["lettre", "lettre.", "futur.", "Léa", "Maman", "Suis-le.", "Non.", "rouge…", "boîte", "Dernière", "plus.", "Abonne-toi", "trois"],
     {"mood": "mystery", "stop_at_word": W("Et la vieille boîte"), "level": 0.5})
