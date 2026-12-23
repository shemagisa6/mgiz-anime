import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
S = []
def shot(w, **k): S.append(dict(w=w, **k))
def gift(x, z, c="#c8323a", s=0.5, rib="#e8c547", glow=None, y=0):
    g = dict(type="box", at=[x, z], w=s, h=s * 0.8, d=s, y=y, color=c)
    if glow: g["glow"] = glow
    return [g, dict(type="box", at=[x, z], w=s * 0.14, h=s * 0.82, d=s * 1.02, y=y, color=rib), dict(type="box", at=[x, z], w=s * 1.02, h=s * 0.82, d=s * 0.14, y=y, color=rib)]
TREE = [dict(type="pine", at=[-1.6, -3.4], h=0.3, scale=0.62, color="#2f7a4a"), dict(type="lantern", at=[-1.6, -3.4], y=3.1, size=0.3, color="#ffd24a")]
GIFTS = gift(-2.3, -2.8, "#3d7be0") + gift(-1.0, -2.7, "#2f8f6f", 0.45) + gift(-1.7, -2.4, "#e8c547", 0.4, "#c8323a")
EXTRA = gift(-0.4, -2.2, "#c8323a", 0.55)
BLUE = gift(-0.4, -2.2, "#2a4ad8", 0.55, "#e8e8f0", glow=0.35)
LIVING = room("home", pieces=TREE + GIFTS + EXTRA)
LIVING_N = room("home", night=True, pieces=TREE + GIFTS + EXTRA)
LIVING_BLUE = room("home", night=True, pieces=TREE + GIFTS + BLUE)
LIVING_BLUE_FIRE = room("home", night=True, pieces=TREE + GIFTS + BLUE + [dict(type="fire", at=[2.2, -3.6])])
SNOWST = dict(type="street", grass="#eef2f6")
# accroche
shot(0, set=LIVING_BLUE, look="NIGHT", actors=[A("moi", [0.6, -1.4], face_to=[-0.4, -2.2], face="scared")],
     cam={"from": [0.9, 1.0, 0.4], "to": [-0.4, 0.4, -2.2], "fov": 46, "end": {"from": [0.5, 0.9, -0.4], "to": [-0.4, 0.3, -2.2], "fov": 44}},
     fx=[{"type": "title", "t": 0, "dur": 2.4, "text": "NE L'OUVRE PAS", "y": 0.16, "size": 120}], sfx=[{"w": 0, "kind": "heartbeat"}])
shot(W("sous chaque sapin"), set=LIVING_N, look="INDOOR_WARM", cam={"from": [1.2, 1.4, 0.6], "to": [-1.2, 0.6, -2.7], "fov": 48, "end": {"from": [0.6, 1.1, -0.4], "to": [-0.6, 0.4, -2.4], "fov": 44}},
     fx=[{"type": "snow"}, {"type": "title", "w": W("un cadeau de trop"), "text": "UN DE TROP", "y": 0.16, "size": 130}], sfx=[{"w": W("un cadeau de trop"), "kind": "chime"}])
shot(W("Personne ne l'a acheté"), set=LIVING, look="INDOOR_WARM", cam={"from": [0.4, 0.9, -0.6], "to": [-0.4, 0.3, -2.2], "fov": 40, "end": {"from": [0.1, 0.8, -1.1], "to": [-0.4, 0.3, -2.2], "fov": 38}})
shot(W("Et il y a une seule règle"), set=LIVING, look="INDOOR_WARM", actors=[A("maman", [0.6, -1.8], face="angry", do="point", talk=True)], cam={"size": "medium", "on": "maman", "move": "push_in"},
     fx=[{"type": "title", "w": W("on ne l'ouvre jamais"), "text": "JAMAIS", "y": 0.16, "size": 150}], sfx=[{"w": W("on ne l'ouvre jamais"), "kind": "sting", "gain": 0.6}])
shot(W("Le matin du vingt-six"), set=room("home", pieces=TREE + GIFTS), look="INDOOR_WARM", cam={"from": [0.4, 0.9, -0.6], "to": [-0.4, 0.3, -2.2], "fov": 40, "end": {"from": [0.1, 0.8, -1.1], "to": [-0.4, 0.3, -2.2], "fov": 38}},
     fx=[{"type": "sparkles"}], sfx=[{"w": W("il a disparu"), "kind": "whoosh"}])
# la ville
shot(W("Le boulanger le cache"), set=room("bakery", pieces=gift(0.8, -2.4, "#c8323a", 0.5)), look="INDOOR_WARM", actors=[A("boulanger", [-0.3, -2.2], face="worried", face_to=[0.8, -2.4], do="reach")],
     cam={"size": "full", "on": [0.2, -2.3], "move": "push_in"})
shot(W("Mamie Rose le pose dehors"), set=dict(SNOWST, pieces=gift(1.0, -0.4, "#c8323a", 0.5)), look="MORNING", actors=[A("mamie", [-0.4, -0.6], face="worried", face_to=[1.0, -0.4], do="headshake")],
     cam={"size": "full", "on": [0.3, -0.5], "move": "push_in"}, fx=[{"type": "snow"}])
shot(W("Et le maire dit"), set="square", look="DAY_SUN", actors=[A("maire", [0, 0], do="talk", face="smile", talk=True)], cam={"size": "medium", "on": "maire", "angle": "low", "move": "push_in"}, fx=[{"type": "snow"}])
shot(W("Qu'il ne faut pas poser"), set="square", look="OVERCAST", actors=[A("maire", [0, 0], do="point", face="angry", talk=True)], cam={"size": "close", "on": "maire", "angle": "low", "move": "push_in"}, fx=[{"type": "snow"}])
# moi et le cadeau
shot(W("Moi chaque année"), set=LIVING_N, look="INDOOR_WARM", actors=[A("moi", [0.6, -1.2], face_to=[-0.4, -2.2], face="confused", do="think")], cam={"size": "full", "on": [0.1, -1.7], "move": "push_in"})
shot(W("Papier rouge ruban doré"), set=LIVING_N, look="INDOOR_WARM", cam={"from": [0.3, 0.8, -1.0], "to": [-0.4, 0.3, -2.2], "fov": 36, "end": {"from": [0.1, 0.7, -1.4], "to": [-0.4, 0.3, -2.2], "fov": 34}},
     fx=[{"type": "sparkles"}])
shot(W("Et il est léger"), set=LIVING_N, look="INDOOR_WARM", actors=[A("moi", [0, -1.4], face="confused", do="hold_up", holds={"type": "box", "w": 0.4, "h": 0.3, "d": 0.4, "color": "#c8323a"})],
     cam={"size": "medium", "on": "moi", "move": "push_in"}, sfx=[{"w": W("Comme s'il était vide"), "kind": "pop", "gain": 0.6}])
# Papi
shot(W("Papi est le seul"), set=LIVING_BLUE_FIRE if False else room("home", night=True, pieces=[dict(type="fire", at=[0.8, -3.6])]), look="INDOOR_WARM",
     actors=[A("papi", [-0.5, -2.4], do="sit", face="sad", yaw=20), A("moi", [0.6, -1.6], face_to="papi", face="worried", do="sit")], cam={"size": "full", "on": [0, -2.0], "move": "push_in"})
shot(W("Quand il était petit"), set=SNOWST, look="SUNSET", actors=[A("eleve_ancien", [0, 0], face="smug", do="hold_up", holds={"type": "box", "w": 0.4, "h": 0.3, "d": 0.4, "color": "#c8323a"})],
     cam={"size": "medium", "on": "eleve_ancien", "move": "push_in"}, fx=[{"type": "tint", "color": "rgba(255,210,140,0.25)"}, {"type": "snow"}])
shot(W("Qu'est-ce qu'il y avait"), set=room("home", night=True), look="INDOOR_WARM", actors=[A("moi", [0, -1.6], face="curious" if False else "confused", talk=True)], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(W("Papi a secoué la tête"), set=room("home", night=True, pieces=[dict(type="fire", at=[0.8, -3.6])]), look="INDOOR_WARM", actors=[A("papi", [0, -2.0], face="sad", talk=True, do="headshake")],
     cam={"size": "close", "on": "papi", "move": "push_in"})
shot(W("Mais le lendemain"), set=room("home"), look="OVERCAST", actors=[A("eleve_ancien", [0, -2.0], face="sleepy", do="sit", face_to=[0, 5])], cam={"size": "medium", "on": "eleve_ancien", "move": "creep"},
     fx=[{"type": "tint", "color": "rgba(200,190,170,0.35)"}])
shot(W("Il passait ses journées"), set=room("home", pieces=[door(0.3)]), look="OVERCAST", actors=[A("eleve_ancien", [0.3, -1.2], face="sleepy", face_to=[0.3, -4.3])],
     cam={"from": [1.8, 1.3, 0.6], "to": [0.3, 1.2, -3.6], "fov": 46, "end": {"from": [1.4, 1.3, -0.2], "to": [0.3, 1.2, -3.6], "fov": 44}}, fx=[{"type": "tint", "color": "rgba(200,190,170,0.35)"}],
     sfx=[{"w": W("Comme s'il attendait"), "kind": "heartbeat"}])
# Noël
shot(W("Hier soir c'était Noël"), set=room("home", night=True, pieces=TREE + GIFTS + EXTRA + [dict(type="table", at=[1.2, -2.8])]), look="INDOOR_WARM",
     actors=[A("maman", [1.0, -1.4], face="happy", do="cheer"), A("papi", [1.9, -2.0], face="smile", face_to="maman"), A("moi", [0.1, -1.4], face="happy", do="cheer")],
     cam={"size": "wide", "on": [0.2, -2.0], "move": "push_in"}, fx=[{"type": "confetti"}], sfx=[{"w": W("c'était Noël"), "kind": "bell"}])
shot(W("Un pull pour moi"), set=LIVING_N, look="INDOOR_WARM", actors=[A("moi", [0, -1.4], face="laugh", do="hold_up", holds={"type": "box", "w": 0.5, "h": 0.2, "d": 0.3, "color": "#3d7be0"})],
     cam={"size": "medium", "on": "moi", "move": "push_in"}, sfx=[{"w": W("Un pull"), "kind": "pop"}])
shot(W("Un livre pour Maman"), set=LIVING_N, look="INDOOR_WARM", actors=[A("maman", [-0.5, -1.6], face="happy", holds="book", do="hold_up"), A("papi", [0.6, -1.6], face="smile", do="wave")],
     cam={"size": "full", "on": [0, -1.6], "move": "orbit_left"}, sfx=[{"w": W("Une écharpe"), "kind": "pop"}])
shot(W("Et sous le sapin il y avait"), set=LIVING_N, look="INDOOR_COOL", cam={"from": [0.4, 0.9, -0.6], "to": [-0.4, 0.3, -2.2], "fov": 40, "end": {"from": [0.1, 0.8, -1.1], "to": [-0.4, 0.3, -2.2], "fov": 36}},
     sfx=[{"w": W("le cadeau de trop"), "kind": "sting", "gain": 0.5}])
shot(W("Mais cette année"), set=LIVING_BLUE, look="NIGHT", cam={"from": [0.6, 1.0, -0.4], "to": [-0.4, 0.3, -2.2], "fov": 40, "end": {"from": [0.2, 0.8, -1.1], "to": [-0.4, 0.3, -2.2], "fov": 36}},
     fx=[{"type": "flash", "w": W("Il était bleu"), "dur": 0.25}, {"type": "sparkles"}], sfx=[{"w": W("Il était bleu"), "kind": "magic"}])
st, cm = letter(["POUR :", "MOI"], color="#1a2a8a", paper="#e8ecf8")
shot(W("Et il y avait un nom"), set=st, look="INDOOR_COOL", cam=cm, sfx=[{"w": W("Le mien"), "kind": "sting"}])
shot(W("Le mien"), set=LIVING_BLUE, look="NIGHT", actors=[A("moi", [0, -1.4], face="shocked")], cam={"size": "close", "on": "moi", "move": "push_in", "dist": 1.1})
shot(W("Maman est devenue"), set=LIVING_BLUE, look="NIGHT", actors=[A("maman", [0, -1.6], face="scared", do="hold_up", holds={"type": "box", "w": 0.45, "h": 0.36, "d": 0.45, "color": "#2a4ad8"})],
     cam={"size": "medium", "on": "maman", "move": "push_in"})
shot(W("Va te coucher"), set=LIVING_BLUE, look="NIGHT", actors=[A("maman", [0, -1.6], face="angry", do="point", talk=True)], cam={"size": "close", "on": "maman", "angle": "low", "move": "push_in"},
     sfx=[{"w": W("Tout de suite"), "kind": "thud"}])
# Léa
shot(W("Dans ma chambre le téléphone"), set=room("home", night=True, pieces=[dict(type="bed", at=[-0.6, -2.8])]), look="NIGHT", actors=[A("moi", [0.6, -1.6], face="worried", holds="phone", do="hold_up")],
     cam={"size": "medium", "on": "moi", "move": "push_in"}, sfx=[{"w": W("le téléphone a sonné"), "kind": "ding"}, {"w": W("le téléphone a sonné") + 2, "kind": "ding"}])
shot(W("C'était Léa"), set=room("home", night=True), look="NIGHT", actors=[A("lea", [0, -1.4], face="scared", holds="phone", do="hold_up", talk=True)], cam={"size": "close", "on": "lea", "move": "push_in"})
shot(W("Et chez le boulanger"), set=dict(SNOWST, night=True), look="NIGHT", cam={"size": "establishing", "on": [0, -6], "move": "crane_up"}, fx=[{"type": "snow"}])
shot(W("Dans toute la ville"), set=room("home", night=True), look="NIGHT", actors=[A("lea", [0, -1.4], face="scared", holds="phone", do="hold_up", talk=True)], cam={"size": "close", "on": "lea", "move": "push_in", "dist": 1.1},
     fx=[{"type": "title", "w": W("seul nom"), "text": "UN SEUL NOM", "y": 0.16, "size": 120}], sfx=[{"w": W("seul nom"), "kind": "sting"}])
# minuit moins cinq
st, cm = letter(["23:55"], color="#c8323a", paper="#1a1a22", night=True)
shot(W("À minuit moins cinq"), set=st, look="DARK", cam=cm, sfx=[{"w": W("À minuit moins cinq"), "kind": "tick"}])
shot(W("je suis descendu"), set=LIVING_BLUE, look="DARK", actors=[A("moi", [2.2, -0.6], to=[0.8, -1.4], speed=0.6, face="scared")], cam={"from": [-1.0, 1.4, 2.6], "to": [1.4, 1.0, -1.0], "fov": 48, "end": {"from": [-0.8, 1.4, 2.0], "to": [1.0, 1.0, -1.2], "fov": 46}},
     sfx=[{"w": W("sans faire de bruit"), "kind": "creak", "gain": 0.6}])
shot(W("Le cadeau n'était plus"), set=LIVING_BLUE, look="DARK", cam={"from": [0.6, 1.0, -0.4], "to": [-0.4, 0.3, -2.2], "fov": 40, "end": {"from": [0.2, 0.8, -1.1], "to": [-0.4, 0.3, -2.2], "fov": 36}},
     fx=[{"type": "sparkles"}], sfx=[{"w": W("Il était revenu"), "kind": "sting"}])
shot(W("Je me suis penché"), set=LIVING_BLUE, look="DARK", actors=[A("moi", [0.4, -1.4], face_to=[-0.4, -2.2], do="reach", face="scared")], cam={"size": "medium", "on": "moi", "move": "push_in"})
shot(W("C'était la mienne"), set=LIVING_BLUE, look="DARK", actors=[A("moi", [0, -1.4], face="shocked")], cam={"size": "close", "on": "moi", "move": "push_in", "dist": 1.1}, sfx=[{"w": W("C'était la mienne"), "kind": "heartbeat"}])
st, cm = letter(["Ouvre-moi avant minuit.", "Après, ce sera", "trop tard."], color="#1a2a8a", paper="#e8ecf8", night=True)
shot(W("En dessous il y avait"), set=st, look="DARK", cam=cm, fx=[{"type": "shake", "w": W("trop tard"), "dur": 0.3, "amount": 0.04}], sfx=[{"w": W("trop tard"), "kind": "sting"}])
shot(W("L'horloge a sonné"), set=dict(SNOWST, night=True, pieces=[dict(type="clocktower", at=[0, -9])]), look="NIGHT", cam={"from": [0, 1.6, 6.0], "to": [0, 4.5, -9], "fov": 50, "end": {"from": [0, 1.6, 4.5], "to": [0, 4.8, -9], "fov": 48}},
     fx=[{"type": "snow"}, {"type": "title", "w": W("L'horloge a sonné"), "text": "00:00", "y": 0.16, "size": 150}], sfx=[{"w": W("le premier coup"), "kind": "bell"}])
shot(W("Et dans la boîte"), set=LIVING_BLUE, look="DARK", cam={"from": [0.2, 0.7, -1.0], "to": [-0.4, 0.3, -2.2], "fov": 36, "end": {"from": [0.0, 0.6, -1.5], "to": [-0.4, 0.3, -2.2], "fov": 32}},
     fx=[{"type": "shake", "w": W("Ma voix"), "dur": 0.3, "amount": 0.03}, {"type": "sparkles"}], sfx=[{"w": W("une petite voix"), "kind": "magic"}])
shot(W("Dépêche-toi"), set=LIVING_BLUE, look="DARK", actors=[A("moi", [0, -1.4], face="scared", do="scared")], cam={"size": "close", "on": "moi", "move": "push_in", "dist": 1.1},
     fx=[{"type": "title", "w": W("Dépêche-toi"), "text": "DÉPÊCHE-TOI", "y": 0.16, "size": 120}], sfx=[{"w": W("Dépêche-toi"), "kind": "sting"}])
shot(W("Abonne-toi"), set=LIVING_BLUE, look="DARK", actors=[A("moi", [0.6, -1.3], face_to=[-0.4, -2.2], face="scared")], cam={"size": "full", "on": [0.1, -1.8], "move": "pull_out"},
     fx=[{"type": "title", "w": W("Abonne-toi"), "text": "PARTIE 2 ?", "y": 0.2, "size": 120}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
CAST["eleve_ancien"] = {"skin": "#d8a878", "shirt": "#8a5a3a", "shirt_detail": "buttons", "pants": "#3a3a2a", "hair": {"style": "short", "color": "#6a4a2a"}, "kid": True, "hat": {"type": "beanie", "color": "#5a3a2a"}}
save("Ici, un cadeau de Noël est interdit 🎁 (Partie 1)", S, ["moi", "maman", "papi", "lea", "boulanger", "mamie", "maire", "eleve_ancien"],
     ["cadeau", "jamais.", "vide.", "porte.", "bleu.", "mien.", "nom.", "mienne.", "minuit.", "tard.", "Dépêche-toi.", "Abonne-toi"],
     {"mood": "mystery", "stop_at_word": W("Et sous le sapin il y avait"), "level": 0.5})
