import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
BLACK = {"type": "flower", "color": "#0a0a0c", "scale": 1.0}
CAST["maman_chapeau"] = dict(CAST["maman"], hat={"type": "straw", "color": "#8a5a8a"})
CAST["maman_fleurs"] = dict(CAST["maman"], hat={"type": "flowers", "black": True})
CAST["papa"] = {"skin": "#d8a878", "shirt": "#5a6a4a", "shirt_detail": "buttons", "pants": "#3a3a2a", "hair": {"style": "curly", "color": "#4a3020"}, "beard": "#4a3020", "hat": BLACK}
CAST["papa_libre"] = {k: v for k, v in CAST["papa"].items() if k != "hat"}
CAST["maire_fleurs"] = dict(CAST["maire"], hat={"type": "flowers"})
CAST["moi_noire"] = dict(CAST["moi"], hat=BLACK)
S = []
def shot(w, **k): S.append(dict(w=w, **k))
ATTIC = room("home", night=True, pieces=[dict(type="bed", at=[0, -3.0]), dict(type="candle", at=[1.1, -2.4]), dict(type="box", at=[-2.0, -3.6], w=0.8, h=0.7, d=0.8, color="#7a5a3a"), dict(type="box", at=[2.2, -3.4], w=0.9, h=0.5, d=0.7, color="#6a4a2a")])
PORTE = room("home", night=True, pieces=[door(0, open=0.0, color="#8a4a2a")])
PORTE_O = room("home", night=True, pieces=[door(0, open=0.9, color="#8a4a2a")])
STAGE = dict(type="square", fountain=False, pieces=[dict(type="box", at=[0, -2.4], w=4.6, h=0.5, d=2.6, y=0, color="#a8743a", texture="planks"), dict(type="banner", at=[-2.9, -3.6], y=3.6, color="#5a2a5a"), dict(type="banner", at=[2.9, -3.6], y=3.6, color="#5a2a5a")])
FOULE = {"n": 16, "w": 8, "d": 3, "at": [0, 2.2], "yaw": 180, "do": ["idle", "look_around", "nod"], "face": ["neutral", "worried", "surprised"], "kids": "mixed"}
def scis(x, z, y, s=1.0): # une paire de ciseaux en blocs : deux anneaux rouges, deux lames en escalier qui se rejoignent
    b = lambda dx, dy, w, h, c, d=0.05: dict(type="box", at=[x + dx * s, z], w=w * s, h=h * s, d=d, y=y + dy * s, color=c)
    out = []
    for g in (-1, 1):
        out += [b(g * 0.05, 0.0, 0.05, 0.22, "#e0202c"), b(g * 0.21, 0.0, 0.05, 0.22, "#e0202c"), b(g * 0.13, 0.0, 0.2, 0.05, "#e0202c", 0.052), b(g * 0.13, 0.18, 0.2, 0.05, "#e0202c", 0.052)]
        out += [b(g * 0.075, 0.22, 0.09, 0.14, "#c8ced8" if g < 0 else "#e4e8ee"), b(g * 0.06, 0.36, 0.1, 0.18, "#c8ced8" if g < 0 else "#e4e8ee"), b(g * 0.05, 0.54, 0.08, 0.16, "#c8ced8" if g < 0 else "#e4e8ee"), b(g * 0.03, 0.70, 0.05, 0.12, "#c8ced8" if g < 0 else "#e4e8ee")]
    return out + [b(0, 0.32, 0.07, 0.07, "#5a5a66", 0.09)]
# accroche
shot(0, set="square", look="GOLDEN", actors=[A("maire", [0, 0], face="shocked", do="hold", events=[{"t": 0.9, "do": "scared"}])], cam={"size": "close", "on": "maire", "angle": "straight", "move": "push_in", "aim_y": 0.2},
     fx=[{"type": "title", "t": 0, "dur": 2.4, "text": "IL MENT", "y": 0.13, "size": 150}], sfx=[{"w": 0, "kind": "sting", "gain": 0.6}])
shot(W("Et hier"), set=room("school"), look="INDOOR_COOL", actors=[A("moi_noire", [0, -1.4], do="scared", face="scared")], cam={"size": "medium", "on": "moi_noire", "move": "push_in"}, sfx=[{"w": W("j'ai menti"), "kind": "boing"}])
shot(W("pour protéger Papa"), set=ATTIC, look="DARK", actors=[A("papa", [0, -2.2], do="sit", face="sad")], cam={"size": "full", "on": "papa", "move": "push_in"})
# le maire à la porte
shot(W("Ce soir"), set=PORTE_O, look="NIGHT", actors=[A("maire", [0, -3.6], to=[0, -2.4], face="smug", then="hands_hips"), A("maman_chapeau", [1.3, -1.6], face_to="maire", face="scared")],
     cam={"size": "full", "on": [0.4, -2.4], "move": "push_in"}, sfx=[{"w": W("a frappé"), "kind": "thud"}, {"w": W("a frappé") + 1, "kind": "thud"}])
shot(W("Demain à midi"), set=PORTE_O, look="NIGHT", actors=[A("maire", [0, -2.4], do="talk", face="evil", talk=True)], cam={"size": "close", "on": "maire", "angle": "low", "move": "push_in"})
shot(W("je montrerai"), set=PORTE_O, look="NIGHT", actors=[A("maman_chapeau", [0.5, -2.0], face="shocked", do="hold"), A("moi", [-0.5, -1.8], face="scared")], cam={"size": "medium", "on": [0, -1.9], "move": "push_in", "dist": 1.2}, sfx=[{"w": W("toute la ville"), "kind": "heartbeat"}])
# papa
shot(W("Papa a baissé"), set=ATTIC, look="DARK", actors=[A("papa", [-0.5, -2.0], do="sad", face="sad"), A("moi", [0.7, -1.7], face_to="papa", face="worried")], cam={"size": "full", "on": [0, -1.9], "move": "push_in"})
shot(W("Il a toujours un coiffeur"), set=room("hall"), look="MORNING", actors=[A("maire_fleurs", [0, -2.0], do="sit", face="smug", yaw=0)], cam={"size": "medium", "on": "maire_fleurs", "move": "push_in"}, fx=[{"type": "sparkles", "on": "maire_fleurs"}], sfx=[{"w": W("ses fleurs"), "kind": "pop"}])
shot(W("Personne ne nous croira"), set=ATTIC, look="DARK", actors=[A("papa", [0, -2.0], do="headshake", face="sad", talk=True)], cam={"size": "close", "on": "papa", "move": "push_in"})
shot(W("Un coiffeur alors"), set=ATTIC, look="INDOOR_WARM", actors=[A("moi", [0, -1.6], do="think", face="determined", events=[{"w": W("j'ai eu une idée"), "do": "point_up", "face": "happy"}])], cam={"size": "close", "on": "moi", "move": "push_in"}, sfx=[{"w": W("j'ai eu une idée"), "kind": "ding"}])
# les ciseaux
shot(W("Cette nuit"), set=dict(type="street"), look="NIGHT", actors=[A("moi", [-2.6, 0.6], to=[2.4, 0.6], run=True, speed=3.2, do="run", face="determined"), A("lea", [-3.6, 1.1], to=[1.5, 1.1], speed=3.2, do="run", face="smug")], cam={"size": "wide", "on": [0, 0.8], "move": "pan_right", "dist": 0.75})
shot(W("on a pris tous"), set=room("home", night=True, pieces=[p for r in range(2) for i in range(3) for p in scis(-0.75 + i * 0.75, -1.2, 0.95 + r * 1.05, 0.95)]), look="NIGHT", cam={"from": [0, 1.7, 3.6], "to": [0, 1.65, -1.2], "fov": 40, "end": {"from": [0, 1.7, 3.0], "to": [0, 1.65, -1.2], "fov": 40}}, sfx=[{"w": W("tous les ciseaux"), "kind": "ding"}])
shot(W("Ceux du coiffeur"), set=room("shop", night=True), look="NIGHT", actors=[A("moi", [0, -1.6], do="sweep", face="smug")], cam={"size": "full", "on": "moi", "move": "push_in"}, sfx=[{"w": W("Ceux du coiffeur"), "kind": "click"}])
shot(W("Ceux de l'école"), set=room("school", night=True), look="NIGHT", actors=[A("lea", [0, -1.8], do="reach", face="smug")], cam={"size": "full", "on": "lea", "move": "push_in"}, sfx=[{"w": W("Ceux de l'école"), "kind": "click"}])
shot(W("Même ceux"), set=room("home", night=True), look="NIGHT", actors=[A("mamie", [-3.8, -3.0], y=0.55, do="sleep", face="sleepy"), A("moi", [-2.2, -1.8], do="idle", face="embarrassed", yaw=20)], cam={"from": [-1.2, 2.0, 1.6], "to": [-2.9, 0.9, -2.8], "end": {"from": [-1.5, 1.9, 0.9], "to": [-2.9, 0.9, -2.8]}}, sfx=[{"w": W("Mamie Rose"), "kind": "click"}])
# midi
shot(W("À midi tout le monde"), set=STAGE, look="DAY_SUN", crowd=FOULE, actors=[A("maire", [0, -2.2], y=0.5, do="wave", face="smile")], cam={"from": [3.4, 3.6, 7.0], "to": [0, 1.2, -1.6], "fov": 46, "end": {"from": [2.0, 3.0, 5.6], "to": [0, 1.4, -2.0]}}, sfx=[{"w": W("À midi tout le monde"), "kind": "bell", "gain": 0.7}])
shot(W("Le maire est arrivé"), set=STAGE, look="DAY_SUN", actors=[A("maire", [0, -2.0], y=0.5, do="hands_hips", face="smug")], cam={"size": "medium", "on": [0, -2.0], "yaw": 0, "aim_y": 0.75, "move": "push_in"})
shot(W("Cette famille vous ment"), set=STAGE, look="DAY_SUN", actors=[A("maire", [0, -2.0], y=0.5, do="point", face="angry", talk=True)], cam={"from": [0.8, 1.5, 0.8], "to": [0, 2.1, -2.0], "end": {"from": [0.5, 1.6, 0.2], "to": [0, 2.15, -2.0]}}, sfx=[{"w": W("trois ans"), "kind": "thud"}])
shot(W("J'ai levé la main"), set="square", look="DAY_SUN", crowd={"n": 8, "w": 5, "d": 1.6, "at": [0, -1.8], "face_to": "moi", "do": ["idle"], "face": ["surprised"], "kids": "mixed"}, actors=[A("moi", [0, 0.4], do="point_up", face="determined")], cam={"size": "medium", "on": "moi", "move": "push_in"}, sfx=[{"w": W("J'ai levé la main"), "kind": "pop"}])
shot(W("une seule question"), set="square", look="DAY_SUN", actors=[A("moi", [0, 0.4], do="talk", face="determined", talk=True)], cam={"size": "close", "on": "moi", "angle": "low", "move": "push_in"}, sfx=[{"w": W("déjà menti"), "kind": "heartbeat"}])
shot(W("Il a souri"), set=STAGE, look="DAY_SUN", actors=[A("maire", [0, -2.0], y=0.5, do="idle", face="smile", talk=True, events=[{"w": W("Moi Jamais") + 1, "face": "smug"}])], cam={"from": [0.2, 2.2, 0.4], "to": [0, 2.25, -2.0], "fov": 40, "end": {"from": [0.1, 2.2, -0.3], "to": [0, 2.3, -2.0]}}, sfx=[{"w": W("Moi Jamais") + 1, "kind": "thud"}])
shot(W("Son chapeau a bougé"), set=STAGE, look="DAY_SUN", actors=[A("maire", [0, -2.0], y=0.5, do="shiver", face="worried", events=[{"w": W("Il l'a tenu"), "do": "facepalm", "face": "scared"}])], cam={"from": [0.5, 2.5, 1.4], "to": [0, 2.25, -2.0], "fov": 42, "end": {"from": [0.3, 2.5, 1.0], "to": [0, 2.25, -2.0], "fov": 42}},
     fx=[{"type": "shake", "w": W("Une fois"), "dur": 0.25, "amount": 0.04}, {"type": "shake", "w": W("Deux fois"), "dur": 0.25, "amount": 0.05}], sfx=[{"w": W("Une fois"), "kind": "boing"}, {"w": W("Deux fois"), "kind": "boing"}])
shot(W("Et le chapeau"), set=STAGE, look="DAY_SUN", actors=[A("maire_fleurs", [0, -2.0], y=0.5, do="scared", face="shocked")], cam={"from": [0.5, 2.6, 0.5], "to": [0, 2.3, -2.0], "end": {"from": [0.2, 2.5, -0.1], "to": [0, 2.35, -2.0]}}, fx=[{"type": "flash", "dur": 0.25}, {"type": "confetti"}], sfx=[{"w": W("Et le chapeau"), "kind": "pop"}])
shot(W("des centaines de fleurs"), set=STAGE, look="DAY_SUN", crowd=dict(FOULE, do=["point", "laugh", "cheer"], face=["shocked", "laugh"]), actors=[A("maire_fleurs", [0, -2.2], y=0.5, do="scared", face="embarrassed")], cam={"from": [-1.6, 3.9, 5.0], "to": [0, 1.7, -1.8], "fov": 44, "end": {"from": [-0.8, 3.7, 3.8], "to": [0, 1.8, -2.0], "fov": 44}}, sfx=[{"w": W("des centaines"), "kind": "magic"}])
# papa sort
shot(W("Alors Papa est sorti"), set="street", look="GOLDEN", actors=[A("papa", [0, -2.2], to=[0, -0.2], do="walk", face="determined")], cam={"size": "full", "on": [0, -0.4], "move": "push_in"})
shot(W("Sur sa tête"), set="street", look="GOLDEN", actors=[A("papa", [0, 0], face="sad")], cam={"size": "close", "on": "papa", "angle": "high", "move": "push_in"}, sfx=[{"w": W("Noire"), "kind": "ding"}])
shot(W("Oui j'ai menti"), set="street", look="GOLDEN", actors=[A("papa", [0, 0], do="talk", face="sad", talk=True)], cam={"size": "medium", "on": "papa", "move": "push_in"})
shot(W("Sa fleur est tombée"), set="street", look="DREAM", actors=[A("papa_libre", [-0.6, -0.2], face_to="moi", face="happy"), A("maman", [0.6, -0.3], yaw=-20, face="love"), A("moi", [0, 0.4], face="happy", do="cheer")], cam={"size": "medium", "on": [0, 0], "move": "push_in", "dist": 1.35}, fx=[{"type": "hearts"}, {"type": "confetti"}], sfx=[{"w": W("Sa fleur est tombée"), "kind": "magic"}])
shot(W("Quand on dit"), set="street", look="DREAM", crowd={"n": 8, "w": 5, "d": 1.6, "at": [0, -2.2], "do": ["cheer", "hop"], "face": ["happy"], "kids": "mixed"}, actors=[A("papa_libre", [-0.6, -0.2], do="cheer", face="happy"), A("maman", [0.6, -0.3], do="cheer", face="happy"), A("moi", [0, 0.4], face="laugh", do="hop")], cam={"size": "wide", "on": [0, -0.3], "move": "pull_out", "dist": 0.75}, fx=[{"type": "confetti"}])
# la fin
JARDIN = [dict(type="bush", at=[x, z], flowers=True) for x, z in [(-1.8, -0.8), (1.8, -0.8), (-2.6, 0.2), (2.6, 0.2), (-1.0, -1.8), (1.0, -1.8)]] + [dict(type="flower", at=[-1.2 + i * 0.4, 0.5]) for i in range(7)]
shot(W("Le maire lui"), set=dict(type="square", fountain=False, pieces=JARDIN), look="DAY_SUN", actors=[A("maire_fleurs", [0, -0.6], do="cross_arms", face="bored")], cam={"size": "medium", "on": "maire_fleurs", "move": "push_in"}, sfx=[{"w": W("avoué"), "kind": "boing"}])
shot(W("Aujourd'hui"), set=dict(type="square", fountain=False, pieces=JARDIN), look="DAY_SUN", actors=[A("maire_fleurs", [0, -0.6], do="cross_arms", face="angry"), A("lea", [0.85, -0.2], yaw=-25, do="laugh", face="laugh"), A("mamie", [-0.95, -0.4], yaw=25, do="hold", holds="bucket", face="happy")], cam={"size": "full", "on": [0, -0.3], "yaw": 0, "move": "push_in", "dist": 1.25}, fx=[{"type": "sparkles"}], sfx=[{"w": W("le plus beau jardin"), "kind": "chime"}])
shot(W("Abonne-toi"), set="street", look="GOLDEN", actors=[A("moi", [-0.4, 0], do="wave", face="happy"), A("lea", [0.45, 0], do="wave", face="happy")], cam={"size": "medium", "on": [0, 0], "move": "push_in", "dist": 1.2}, fx=[{"type": "title", "w": W("Abonne-toi"), "text": "FIN", "y": 0.14, "size": 150}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
save("Ici, mentir fait pousser une fleur 🌸 (Partie 3)", S, sorted({a["who"] for s in S for a in s.get("actors", [])}), ["mensonge", "fleur", "fleurs", "Papa", "maire", "ciseaux", "menti", "Jamais", "chapeau", "Noire", "vérité", "jardin", "Abonne-toi"], {"level": 0.3})
