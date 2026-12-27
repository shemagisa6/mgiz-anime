import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["maman"] = dict(CAST["maman"], ring="#e0202c")
CAST["maman_nuit"] = dict(CAST["maman"], shirt="#3a4a7a", shirt2="#5a6aa0")
CAST["boul_roi"] = dict(CAST["boulanger"])
CAST["mamie_reine"] = dict(CAST["mamie"], hat={"type": "crown"})
CAST["double"] = dict(CAST["moi"], shirt="#c8323a")
S = []
def shot(w, **k): S.append(dict(w=w, **k))
def tv(at=(0, -3.6), **k): return dict(type="tv", at=list(at), **k)
SALON = [dict(type="rug", at=[0, -0.6], w=4, d=2.6), dict(type="shelf", at=[-3.6, -4.2]), dict(type="table", at=[3.6, -3.4], w=1), dict(type="candle", at=[3.6, -3.4], y_offset=0.96)]
def salon(screen=None, text=None, tw=3.0, **k):
    t = tv(w=tw, h=2.2, y=0.75)
    if screen: t["screen"] = screen
    if text: t["text"] = text
    return dict(type="room", style="home", furnish=False, window_x=4.4, pieces=SALON + [t], **k)
def place(screen="#5ab4ff", text=None): return dict(type="square", fountain=False, clocktower=False, pieces=[tv([0, -6], w=5.6, h=4.0, y=1.4, screen=screen, **({"text": text} if text else {}))])
# un rêve vu à travers l'écran : cadre de télé collé à la caméra
def frame(z, y=1.3):
    c = "#6b4226"; k = "#22222a"
    return [dict(type="box", at=[0, z], w=1.2, h=0.5, d=0.05, y=y + 0.235, color=c), dict(type="box", at=[0, z], w=1.2, h=0.5, d=0.05, y=y - 0.735, color=c),
            dict(type="box", at=[-0.36, z], w=0.36, h=0.6, d=0.05, y=y - 0.3, color=c), dict(type="box", at=[0.36, z], w=0.36, h=0.6, d=0.05, y=y - 0.3, color=c),
            dict(type="box", at=[-0.08, z + 0.03], w=0.035, h=0.035, d=0.02, y=y - 0.29, color="#e8c547"), dict(type="box", at=[0.08, z + 0.03], w=0.035, h=0.035, d=0.02, y=y - 0.29, color="#e8c547"),
            dict(type="box", at=[0, z - 0.03], w=0.42, h=0.02, d=0.02, y=y + 0.22, color=k), dict(type="box", at=[0, z - 0.03], w=0.42, h=0.02, d=0.02, y=y - 0.25, color=k)]
def dream(pieces=(), cz=2.0, y=1.3, to=(0, 0.95, -2.6)):
    st = dict(type="room", style="home", furnish=False, night=True, wall="#7a8ac0", pieces=list(pieces))
    return st
LIT = [dict(type="bed", at=[0, -2.8]), dict(type="table", at=[1.5, -3.6], w=0.7), dict(type="lamp_hand", at=[1.5, -3.6], y_offset=1.15), dict(type="shelf", at=[-2.6, -4.2])]
HOT = [dict(type="tv", at=[0, -3.6])]
w = W
# --- accroche
shot(0, set=place("#ff6ad0"), look="MORNING", crowd={"n": 12, "w": 7, "d": 3, "at": [0, -2.4], "yaw": 180, "do": ["cheer", "idle", "point"], "kids": "mixed"}, actors=[A("moi", [0, 0.6], yaw=0, do="idle", face="shocked", events=[{"t": 1.2, "do": "scared"}])],
     cam={"size": "medium", "on": "moi", "angle": "straight", "move": "push_in", "aim_y": 0.45}, fx=[{"type": "title", "t": 0, "dur": 2.4, "text": "NE DORS PAS", "y": 0.13, "size": 140}], sfx=[{"w": 0, "kind": "sting", "gain": 0.6}])
shot(w("Chaque matin"), set=place("#5ab4ff", "7 H 00"), look="MORNING", crowd={"n": 18, "w": 9, "d": 4, "at": [0, -1.6], "yaw": 180, "do": ["cheer", "idle", "hop", "point"], "kids": "mixed"}, cam={"from": [2.6, 4.2, 6.5], "to": [0, 2.4, -5], "fov": 46, "end": {"from": [0.4, 3.0, 4.2], "to": [0, 3.0, -6]}}, sfx=[{"w": w("à sept heures"), "kind": "bell", "gain": 0.6}])
# --- exemples
shot(w("Le boulanger"), set=room("bakery"), look="DREAM", actors=[A("boulanger", [0, 0.6], do="dance", holds="bread", face="love")], cam={"size": "full", "on": "boulanger", "move": "orbit_left"}, fx=[{"type": "hearts", "on": "boulanger"}], sfx=[{"w": w("dansait"), "kind": "boing"}])
shot(w("Toute la rue"), set=dict(type="street"), look="DAY_SUN", crowd={"n": 12, "w": 6, "d": 2.4, "at": [0, -2.4], "face_to": "boulanger", "do": ["cheer", "laugh", "cheer", "hop"], "face": ["happy", "laugh"], "kids": "mixed"}, actors=[A("boulanger", [0, 0.4], do="bow", face="embarrassed", events=[{"t": 1.0, "do": "wave"}])], cam={"size": "wide", "on": [0, -0.4], "move": "push_in"}, fx=[{"type": "confetti"}], sfx=[{"w": w("applaudi"), "kind": "pop"}])
shot(w("Mamie Rose"), set=dict(type="castle"), look="NIGHT", actors=[A("mamie_reine", [-2.2, -1.5], to=[2.4, 0.6], do="run", face="evil", then="laugh")], cam={"size": "full", "on": "mamie_reine", "yaw": 20, "move": "creep"}, sfx=[{"w": w("volait"), "kind": "whoosh"}])
shot(w("Depuis le maire"), set=dict(type="street"), look="DAY_SUN", actors=[A("mamie", [-0.45, 0.5], do="walk", face="embarrassed", look=0.8, events=[{"t": 0.1, "do": "sad"}, {"t": 1.0, "face": "smile", "do": "wave"}]), A("maire", [0.5, -0.4], face_to="mamie", do="cross_arms", face="smug")], cam={"size": "medium", "on": [0.05, 0.2], "angle": "straight", "move": "push_in", "dist": 1.55}, sfx=[{"w": w("surveille"), "kind": "ding"}])
shot(w("Et Léa"), set=room("school"), look="INDOOR_WARM", actors=[A("lea", [0, -2.9], do="point_up", face="proud", holds="book")], cam={"size": "medium", "on": "lea", "move": "push_in"})
shot(w("avec toutes les réponses"), set=dict(type="room", style="school", furnish=False, pieces=[tv([0, -3.7], w=2.2, h=1.6, y=2.3, screen="#2a6a4a", text="2+2=4")]), look="INDOOR_WARM", crowd={"n": 8, "w": 4.4, "d": 1.8, "at": [0, -1.0], "face_to": "lea", "do": ["cheer", "hop"], "face": ["happy"], "kids": True}, actors=[A("lea", [0, 0.8], do="shrug", face="embarrassed", events=[{"w": w("Merci Léa"), "do": "facepalm"}])], cam={"size": "full", "on": [0, 0.2], "move": "pull_out"}, sfx=[{"w": w("Merci Léa"), "kind": "ding"}])
# --- la règle
shot(w("Il n'y a"), set=salon("#e04848", "INTERDIT", tw=2.0), look="INDOOR_COOL", actors=[A("papi", [0.95, -2.4], yaw=-155, do="reach", face="worried")], cam={"from": [-0.7, 1.9, 3.4], "to": [0.15, 1.6, -3.6], "end": {"from": [-0.3, 1.9, 2.3], "to": [0.1, 1.65, -3.6]}}, sfx=[{"w": w("jamais éteindre"), "kind": "thud"}])
# --- moi
shot(w("Moi Moi"), set=salon(), look="INDOOR_COOL", actors=[A("moi", [0, -1.0], do="shrug", face="bored")], cam={"size": "medium", "on": "moi", "move": "push_in"}, sfx=[{"w": w("Moi Moi"), "kind": "pop"}])
shot(w("Quand c'est mon tour"), set=salon(), look="INDOOR_COOL", actors=[A("moi", [-0.5, -1.4], yaw=180, do="idle", face="sad"), A("maman", [0.55, -1.5], yaw=180, do="idle", face="sad")], cam={"size": "wide", "on": [0, -2.0], "move": "push_in", "yaw": 0}, sfx=[{"w": w("reste noir"), "kind": "click"}])
shot(w("Depuis toujours"), set=salon(), look="DARK", actors=[A("moi", [0, -1.2], do="sad", face="sad")], cam={"size": "close", "on": "moi", "move": "push_in"})
# --- ce matin
shot(w("Mais ce matin"), set=salon("#cfe6ff"), look="DARK", actors=[A("moi", [0, -1.0], yaw=180, do="hop", face="shocked")], cam={"size": "full", "on": [0, -1.6], "move": "push_in", "yaw": 0}, fx=[{"type": "flash", "w": w("s'est allumé"), "dur": 0.4}], sfx=[{"w": w("s'est allumé"), "kind": "magic"}])
DC = {"from": [0, 1.3, 2.0], "to": [0, 1.0, -3.0], "fov": 40}
shot(w("On voyait"), set=dream(LIT + frame(0.95)), look="NIGHT", actors=[A("moi", [0, -2.8], y=0.55, do="sleep", face="sleepy")], cam=dict(DC, end={"from": [0, 1.3, 1.85], "to": [0, 1.0, -3.0]}), sfx=[{"w": w("la nuit"), "kind": "creak", "gain": 0.5}])
shot(w("Et quelqu'un"), set=dream(LIT), look="NIGHT", actors=[A("moi", [0, -2.8], y=0.55, do="sleep", face="sleepy")], cam={"from": [1.3, 2.4, 0.4], "to": [0, 0.8, -2.8], "end": {"from": [0.7, 2.1, -0.7], "to": [0, 0.8, -3.0]}}, sfx=[{"w": w("dormait"), "kind": "heartbeat"}])
shot(w("C'était moi"), set=salon("#8ab0ff"), look="DARK", actors=[A("moi", [0, -1.2], do="scared", face="shocked")], cam={"size": "close", "on": "moi", "angle": "straight", "move": "push_in"}, fx=[{"type": "shake", "t": 0, "dur": 0.3, "amount": 0.04}], sfx=[{"w": w("C'était moi") + 1, "kind": "sting"}])
shot(w("Léa a ri"), set=salon("#8ab0ff"), look="INDOOR_WARM", actors=[A("lea", [0.45, -1.2], face_to="moi", do="laugh", face="laugh", talk=True, events=[{"w": w("Tu rêves"), "do": "point"}]), A("moi", [-0.55, -1.2], face_to="lea", do="idle", face="worried")], cam={"size": "medium", "on": [0, -1.2], "move": "push_in", "dist": 1.4}, sfx=[{"w": w("Tu rêves"), "kind": "boing"}])
shot(w("Mais Maman"), set=salon("#8ab0ff"), look="DARK", actors=[A("maman", [0, -1.2], do="idle", face="scared")], cam={"size": "close", "on": "maman", "angle": "front_left", "move": "push_in"}, sfx=[{"w": w("ne riait pas"), "kind": "heartbeat"}])
# --- qui regarde ?
shot(w("Parce que dans"), set=salon("#8ab0ff"), look="INDOOR_COOL", actors=[A("moi", [0, -1.0], do="think", face="confused")], cam={"size": "medium", "on": "moi", "move": "orbit_right"})
shot(w("Alors qui était"), set=dream(LIT), look="DARK", actors=[A("moi", [0, -2.8], y=0.55, do="sleep", face="sleepy"), A("maman_nuit", [0.2, -0.5], yaw=180, do="idle")], cam={"size": "wide", "on": [0.1, -1.6], "yaw": 12, "move": "push_in", "dist": 0.85}, sfx=[{"w": w("en train de me"), "kind": "heartbeat"}])
shot(w("Sur l'écran une main"), set=dream(LIT), look="NIGHT", actors=[A("moi", [0, -2.8], y=0.55, do="sleep", face="sleepy"), A("maman_nuit", [1.35, -3.1], yaw=-90, do="reach", face="sad")], cam={"from": [-1.5, 2.0, -1.2], "to": [0.2, 1.1, -3.4], "end": {"from": [-1.1, 1.8, -1.6], "to": [0.3, 1.15, -3.4]}}, sfx=[{"w": w("s'est approchée"), "kind": "creak", "gain": 0.6}])
shot(w("Une main avec"), set=dream(LIT), look="NIGHT", actors=[A("maman_nuit", [0, -2.0], do="hold", face="sad")], cam={"from": [-0.55, 1.95, -0.7], "to": [0.4, 1.2, -1.58], "fov": 34, "end": {"from": [-0.35, 1.9, -0.85], "to": [0.36, 1.22, -1.58], "fov": 24}}, sfx=[{"w": w("bague rouge"), "kind": "ding"}])
shot(w("Maman a caché"), set=salon("#8ab0ff"), look="INDOOR_COOL", actors=[A("maman", [0, -1.2], do="hold", face="worried", events=[{"w": w("dans son dos"), "do": "sad", "face": "scared"}])], cam={"size": "medium", "on": "maman", "move": "push_in"}, sfx=[{"w": w("caché"), "kind": "whoosh"}])
shot(w("Trop tard"), set=salon("#8ab0ff"), look="DARK", actors=[A("moi", [0, -1.2], do="point", face="determined")], cam={"size": "medium", "on": "moi", "angle": "front_left", "move": "push_in"}, sfx=[{"w": w("Trop tard"), "kind": "thud"}])
# --- l'aveu
shot(w("Elle a murmuré"), set=salon("#8ab0ff"), look="INDOOR_WARM", actors=[A("maman", [0.45, -1.3], face_to="moi", do="talk", face="sad", talk=True), A("moi", [-0.5, -1.1], face_to="maman", face="worried")], cam={"size": "medium", "on": [0, -1.2], "move": "push_in", "dist": 1.4})
shot(w("C'est le mien"), set=salon("#8ab0ff"), look="DARK", actors=[A("maman", [0, -1.2], do="talk", face="cry", talk=True)], cam={"size": "close", "on": "maman", "move": "push_in"}, sfx=[{"w": w("C'est le mien"), "kind": "heartbeat"}])
shot(w("c'est un souvenir"), set=salon("#8ab0ff"), look="DARK", actors=[A("moi", [0, -1.2], do="scared", face="shocked")], cam={"size": "close", "on": "moi", "move": "push_in"}, sfx=[{"w": w("souvenir"), "kind": "sting"}])
# --- la chute
shot(w("Alors l'image"), set=salon("#ffffff"), look="DARK", actors=[A("moi", [-0.5, -1.2], yaw=180, do="idle"), A("maman", [0.6, -1.0], yaw=180, do="sad")], cam={"size": "wide", "on": [0, -1.8], "yaw": 0, "move": "push_in"}, fx=[{"type": "flash", "w": w("a changé"), "dur": 0.4}], sfx=[{"w": w("a changé"), "kind": "click"}])
shot(w("Le même lit"), set=dream(LIT + frame(0.95)), look="NIGHT", cam=dict(DC, end={"from": [0, 1.3, 1.8], "to": [0, 1.0, -3.0]}))
DEUX = [A("moi", [-0.28, -2.8], y=0.55, do="sleep", face="sleepy"), A("double", [0.3, -2.8], y=0.55, do="sleep", face="sleepy")]
shot(w("Mais dans le lit"), set=dream(LIT), look="NIGHT", actors=DEUX, cam={"from": [0, 2.3, 0.9], "to": [0, 0.8, -2.9], "end": {"from": [0, 2.5, -0.6], "to": [0, 0.75, -3.1]}}, sfx=[{"w": w("deux enfants"), "kind": "sting"}])
shot(w("Et le deuxième"), set=dream(LIT), look="DARK", actors=[DEUX[0], dict(DEUX[1], events=[{"w": w("mon visage"), "face": "evil"}])], cam={"from": [0.5, 2.5, -1.7], "to": [0.2, 0.85, -3.25], "fov": 38, "end": {"from": [0.42, 2.0, -2.4], "to": [0.3, 0.85, -3.3], "fov": 34}}, fx=[{"type": "shake", "w": w("mon visage"), "dur": 0.4, "amount": 0.03}], sfx=[{"w": w("mon visage"), "kind": "crash"}])
shot(w("Abonne-toi"), set=dream(LIT), look="DARK", actors=[A("double", [0, -1.6], do="idle", face="evil", events=[{"t": 0.9, "do": "wave"}])], cam={"size": "medium", "on": "double", "angle": "straight", "move": "push_in", "aim_y": 0.5}, fx=[{"type": "title", "w": w("Abonne-toi"), "text": "PARTIE 2 ?", "y": 0.14, "size": 130}], sfx=[{"w": w("Abonne-toi"), "kind": "pop"}])
names = sorted({a["who"] for s in S for a in s.get("actors", [])})
save("Ici, tes rêves passent à la télé 📺 (Partie 1)", S, names, ["rêves", "télé", "noir", "allumé", "moi", "bague", "rouge", "souvenir", "deux", "visage", "Abonne-toi", "jamais"], {"level": 0.3})
