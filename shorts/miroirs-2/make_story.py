import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["enf1"] = {"skin": "#c68a5a", "shirt": "#d8a83a", "pants": "#33415c", "hair": {"style": "curly", "color": "#1a1a1a"}, "kid": True}
CAST["enf2"] = {"skin": "#f7d8b8", "shirt": "#7ab05a", "shirt_detail": "stripes", "pants": "#4a3a5a", "hair": {"style": "bob", "color": "#d8a040"}, "kid": True}
CAST["enf3"] = {"skin": "#8d5a3a", "shirt": "#b04a7a", "pants": "#2a2a3a", "hair": {"style": "ponytail", "color": "#1a1010"}, "kid": True}
S = []
def shot(w, **k): S.append(dict(w=w, **k))
def mirror(x=0, z=-4.42, big=True, dark=False):
    a, h = (2.6, 3.4) if big else (1.5, 2.3)
    return [dict(type="box", at=[x, z], w=a + 0.25, h=h + 0.25, d=0.08, y=0.25, color="#c8a83a"), dict(type="box", at=[x, z + 0.05], w=a, h=h, d=0.03, y=0.37, color="#141018" if dark else "#a8d8ff", **({} if dark else {"glow": 0.35}))]
CAND = [dict(type="candle", at=[-2.2, -3.9]), dict(type="candle", at=[2.2, -3.9])]
HALL_M = room("hall", night=True, pieces=mirror() + CAND)
GLACE = dict(wood="#5a6a8a", mat="#d8e8ff")
def inm(night=True, wall="#5a6a9a"): return dict(type="room", style="home", furnish=False, night=night, wall=wall, pieces=pframe(**GLACE))
BLEU = {"type": "tint", "color": "rgba(120,170,255,0.18)"}
def petits(n=4): # l'armoire pleine de petits miroirs
    return [q for r in range(3) for i in range(n) for q in (dict(type="box", at=[-1.2 + i * 0.8, -4.0], w=0.6, h=0.8, d=0.06, y=0.35 + r * 1.0, color="#c8a83a"), dict(type="box", at=[-1.2 + i * 0.8, -3.95], w=0.48, h=0.68, d=0.03, y=0.41 + r * 1.0, color="#a8d8ff", glow=0.3),
        dict(type="box", at=[-1.2 + i * 0.8, -3.92], w=0.2, h=0.2, d=0.03, y=0.68 + r * 1.0, color=["#f2c79b", "#c68a5a", "#f7d8b8", "#8d5a3a"][(i + r) % 4]), dict(type="box", at=[-1.2 + i * 0.8, -3.92], w=0.26, h=0.24, d=0.03, y=0.43 + r * 1.0, color=["#d8a83a", "#7ab05a", "#b04a7a", "#4a7ad8"][(i * 2 + r) % 4]))]
ARM = room("hall", night=True, pieces=[dict(type="box", at=[0, -4.25], w=3.6, h=3.5, d=0.2, y=0.1, color="#4a2a1a")] + petits() + CAND)
VIDE = [dict(type="box", at=[0, -1.45], w=0.62, h=0.82, d=0.06, y=1.02, color="#c8a83a"), dict(type="box", at=[0, -1.4], w=0.5, h=0.7, d=0.03, y=1.08, color="#d8f0ff", glow=0.5)]
CAVE = lambda *p: dict(type="room", style="cave", furnish=False, night=True, pieces=list(p))
# accroche
shot(0, set=inm(), look="INDOOR_COOL", actors=[A("moi", [0, -1.9], do="knock", face="scared", yaw=0)], cam=PCAM, fx=[BLEU, {"type": "title", "t": 0, "dur": 2.4, "text": "PIÉGÉ", "y": 0.12, "size": 150}], sfx=[{"w": 0, "kind": "sting", "gain": 0.6}])
shot(W("Et demain je"), set=room("home", pieces=mirror(0.4, big=False)), look="INDOOR_COOL", actors=[A("moi", [0, -1.6], face="sad", do="sad")], cam={"size": "medium", "on": "moi", "move": "push_in"}, sfx=[{"w": W("je n'existe plus"), "kind": "heartbeat"}])
shot(W("Dans le grand miroir"), set=HALL_M, look="INDOOR_COOL", actors=[A("moi", [0.9, -2.0], yaw=180, face="scared")], cam={"size": "wide", "on": [0.2, -2.6], "yaw": 0, "move": "push_in", "dist": 0.8, "aim_y": 0.4})
shot(W("Cent ans plus tard"), set=dict(type="square", night=False, pieces=pframe(**GLACE)), look="OVERCAST", actors=[A("maire", [0, -2.0], face="smile")], cam=PCAM, fx=[BLEU, {"type": "title", "t": 0, "text": "DANS 100 ANS", "y": 0.1, "size": 90, "color": "#ffb0b0"}], sfx=[{"w": W("d'un seul jour"), "kind": "tick"}])
shot(W("Je t'attendais"), set=HALL_M, look="DARK", actors=[A("moi", [0, -1.8], face="shocked")], cam={"size": "close", "on": "moi", "yaw": 0, "move": "push_in"}, sfx=[{"w": W("a dit une voix"), "kind": "heartbeat"}])
shot(W("Elle venait"), set=room("hall", night=True, pieces=CAND), look="DARK", actors=[A("moi", [-0.25, -1.2], face="scared"), A("maire", [0.45, -2.9], face="evil")], cam={"from": [-0.1, 1.7, 1.6], "to": [0.1, 1.45, -2.0], "fov": 42, "end": {"from": [0, 1.7, 1.1], "to": [0.15, 1.5, -2.2]}}, sfx=[{"w": W("derrière moi"), "kind": "sting"}])
# l'armoire
shot(W("Le vrai maire"), set=ARM, look="INDOOR_COOL", actors=[A("maire", [1.9, -2.9], face_to=[0, -4], do="reach", face="smug")], cam={"from": [-1.0, 2.0, 1.8], "to": [0.3, 1.7, -4.0], "end": {"from": [-0.6, 2.0, 0.9], "to": [0.2, 1.75, -4.0]}}, sfx=[{"w": W("une armoire"), "kind": "creak"}])
shot(W("des dizaines"), set=ARM, look="INDOOR_COOL", cam={"from": [-0.9, 2.2, -1.3], "to": [-0.7, 2.0, -4.0], "end": {"from": [0.9, 1.7, -1.5], "to": [0.7, 1.6, -4.0]}}, fx=[{"type": "sparkles"}], sfx=[{"w": W("petits miroirs"), "kind": "chime"}])
shot(W("Et dans chaque miroir"), set=inm(), look="INDOOR_COOL", actors=[A("enf1", [0, -1.9], do="knock", face="cry")], cam=PCAM, fx=[BLEU], sfx=[{"w": W("un enfant tapait"), "kind": "thud"}])
shot(W("tapait contre la vitre"), set=inm(wall="#6a5a9a"), look="INDOOR_COOL", actors=[A("enf3", [0, -1.9], do="knock", face="scared")], cam=PCAM, fx=[BLEU], sfx=[{"w": W("contre la vitre"), "kind": "thud"}, {"w": W("contre la vitre") + 1, "kind": "thud"}])
shot(W("Un enfant c'est"), set=ARM, look="SPOOKY", actors=[A("maire", [0, -2.0], do="talk", face="smug", talk=True)], cam={"size": "medium", "on": "maire", "yaw": 0, "move": "push_in"})
shot(W("Moi je n'en ai plus"), set=ARM, look="SPOOKY", actors=[A("maire", [0, -2.0], face="sad", talk=True, events=[{"w": W("Alors je prends"), "face": "evil"}])], cam={"size": "close", "on": "maire", "yaw": 0, "angle": "low", "move": "push_in"}, sfx=[{"w": W("je prends les leurs"), "kind": "sting"}])
shot(W("Il a levé"), set=room("hall", night=True, pieces=VIDE + CAND), look="INDOOR_COOL", actors=[A("maire", [0, -2.0], do="hold", face="evil")], cam={"from": [0, 1.6, 1.4], "to": [0, 1.55, -1.6], "end": {"from": [0, 1.55, 0.4], "to": [0, 1.5, -1.6]}}, sfx=[{"w": W("un miroir vide"), "kind": "ding"}])
shot(W("À minuit tu auras"), set=ARM, look="DARK", actors=[A("moi", [0, -1.6], face="scared", do="shiver")], cam={"size": "close", "on": "moi", "yaw": 0, "move": "push_in"}, fx=[{"type": "title", "w": W("Une seule fois"), "text": "1 REGARD", "y": 0.13, "size": 140}], sfx=[{"w": W("Une seule fois"), "kind": "thud"}])
shot(W("J'ai fermé les yeux"), set="street", look="NIGHT", actors=[A("moi", [-2.6, 0.4], to=[2.6, 0.4], speed=4.2, do="run", face="scared")], cam={"size": "full", "on": "moi", "move": "creep"})
shot(W("Alors il ne faut"), set=room("home", night=True, wall="#e8b8c8"), look="INDOOR_WARM", actors=[A("lea", [0.5, -2.0], face_to="moi", do="point_up", face="determined", talk=True), A("moi", [-0.6, -1.9], face_to="lea", face="worried")], cam={"size": "medium", "on": [0, -1.95], "move": "push_in", "dist": 1.35}, sfx=[{"w": W("aucun miroir"), "kind": "pop"}])
DRAP = "#f0ece0"
shot(W("On a tout caché"), set=dict(type="street", pieces=[dict(type="box", at=[-1.3, -3.0], w=1.9, h=2.3, d=0.1, y=0.3, color=DRAP), dict(type="box", at=[1.3, -3.0], w=1.9, h=2.3, d=0.1, y=0.3, color="#c8d0e8")]), look="NIGHT", actors=[A("moi", [-1.3, -2.1], yaw=180, do="hold_up"), A("lea", [1.3, -2.1], yaw=180, do="hold_up")], cam={"size": "wide", "on": [0, -2.2], "yaw": 0, "move": "push_in", "dist": 0.8}, sfx=[{"w": W("Les vitrines"), "kind": "click"}, {"w": W("Les fenêtres"), "kind": "click"}])
CAST["mamie_sans"] = {k: v for k, v in CAST["mamie"].items() if k != "glasses"}
shot(W("Même les lunettes"), set=room("home", night=True, wall="#d8c0e0"), look="INDOOR_WARM", actors=[A("mamie_sans", [0, -2.0], do="look_around", face="confused")], cam={"size": "close", "on": "mamie_sans", "move": "push_in"}, sfx=[{"w": W("Mamie Rose"), "kind": "boing"}])
CAV = CAVE(dict(type="crate", at=[-2.0, -3.2]), dict(type="barrel", at=[2.0, -3.4]), dict(type="crate", at=[2.4, -2.2]))
DUO = [A("moi", [-0.42, -2.2], do="sit", face="scared"), A("lea", [0.42, -2.2], do="sit", face="worried")]
shot(W("Minuit moins une"), set=dict(type="square", hour=11, minute=59), look="NIGHT", cam={"size": "establishing", "on": [0, -5], "move": "push_in"}, fx=[{"type": "title", "t": 0, "text": "23:59", "y": 0.13, "size": 150}], sfx=[{"w": W("Minuit moins une"), "kind": "tick"}, {"w": W("moins une"), "kind": "tick"}])
shot(W("On s'est assis"), set=CAV, look="DARK", actors=DUO, cam={"size": "full", "on": [0, -2.2], "yaw": 0, "move": "push_in"})
shot(W("Pas de vitre"), set=CAV, look="DARK", actors=[A("moi", [0, -2.0], face="scared", do="look_around")], cam={"size": "close", "on": "moi", "yaw": 0, "move": "push_in"}, sfx=[{"w": W("Rien qui brille"), "kind": "heartbeat"}])
shot(W("Et là les cloches"), set=dict(type="square", hour=12, minute=0), look="NIGHT", cam={"size": "wide", "on": [0, -6], "move": "crane_up"}, sfx=[{"w": W("Et là les cloches"), "kind": "bell"}])
CAST["moi_fete"] = dict(CAST["moi"], hat={"type": "party", "color": "#ff5aa8"})
shot(W("J'avais dix ans"), set=CAV, look="INDOOR_WARM", actors=[A("moi_fete", [0, -2.0], face="surprised", events=[{"w": W("Et j'étais toujours"), "do": "cheer", "face": "happy"}])], cam={"size": "medium", "on": "moi_fete", "yaw": 0, "move": "push_in"}, fx=[{"type": "confetti", "w": W("Et j'étais toujours")}], sfx=[{"w": W("Et j'étais toujours"), "kind": "chime"}])
shot(W("Léa m'a pris"), set=CAV, look="INDOOR_WARM", actors=[A("lea", [0.4, -2.0], face_to="moi_fete", do="reach", face="happy", talk=True), A("moi_fete", [-0.45, -2.0], face_to="lea", face="happy")], cam={"size": "medium", "on": [0, -2.0], "yaw": 0, "move": "push_in", "dist": 1.3}, sfx=[{"w": W("On a gagné"), "kind": "ding"}])
shot(W("Elle pleurait de joie"), set=CAV, look="INDOOR_WARM", actors=[A("lea", [0, -2.0], face="cry")], cam={"size": "close", "on": "lea", "angle": "straight", "yaw": 0, "move": "push_in"})
shot(W("Et dans ses yeux"), set=CAV, look="DARK", actors=[A("lea", [0, -2.0], face="amazed")], cam={"size": "extreme", "on": "lea", "angle": "straight", "yaw": 0, "move": "push_in"}, sfx=[{"w": W("je me suis vu"), "kind": "heartbeat"}])
OEIL = dict(type="room", style="cave", furnish=False, night=True, pieces=pframe(wood="#0c0c12", mat="#1c1c28"))
shot(W("Tout petit"), set=OEIL, look="INDOOR_COOL", actors=[A("moi_fete", [0, -2.4], face="shocked")], cam=PCAM, fx=[BLEU], sfx=[{"w": W("Tout petit"), "kind": "tick"}])
shot(W("Et juste derrière"), set=OEIL, look="INDOOR_COOL", actors=[A("moi_fete", [-0.1, -2.1], face="shocked", do="scared"), A("maire", [0.22, -2.9], face="evil")], cam=PCAM, fx=[BLEU, {"type": "shake", "w": W("le maire souriait"), "dur": 0.4, "amount": 0.03}], sfx=[{"w": W("Et juste derrière"), "kind": "sting"}])
shot(W("Abonne-toi"), set=inm(), look="SPOOKY", actors=[A("moi_fete", [0, -1.9], do="knock", face="scared")], cam=PCAM, fx=[BLEU, {"type": "title", "w": W("Abonne-toi"), "text": "PARTIE 3 ?", "y": 0.12, "size": 130}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
save("Ici, les miroirs montrent demain 🪞 (Partie 2)", S, sorted({a["who"] for s in S for a in s.get("actors", [])}), ["miroirs", "miroir", "demain", "maire", "enfant", "minuit", "Minuit", "Léa", "yeux", "gagné", "souriait", "Abonne-toi"], {"level": 0.3})
