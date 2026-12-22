import sys, copy, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
def crowned(name, color="#f2c230"):
    c = copy.deepcopy(CAST[name]); c["hat"] = {"type": "crown", "color": color}; return c
CAST.update({"boulanger_roi": crowned("boulanger"), "maire_roi": crowned("maire"), "lea_reine": crowned("lea"), "moi_roi": crowned("moi"),
             "moi_noire": crowned("moi", "#1c1820"),
             "vieuxroi": {"skin": "#e8c8a8", "shirt": "#3a2a4a", "shirt_detail": "robe", "shirt2": "#c8a83a", "pants": "#2a1a2a", "hair": {"style": "long", "color": "#eeeef2"},
                          "beard": "#f4f4f6", "mustache": "#f4f4f6", "hat": {"type": "crown", "color": "#f2c230"}, "cape": "#6a1a2a", "scale": 1.05}})
S = []
def shot(w, **k): S.append(dict(w=w, **k))
TOWER = dict(type="tower", at=[0, -14], w=3.2, h=12, color="#9a8a7a", roof=False)
CASTLE_DAY = dict(type="castle", pieces=[TOWER, dict(type="window", at=[0, -12.3], y_offset=9, glow="#ffd84a")])
CASTLE_EVE = dict(type="castle", night=True, pieces=[TOWER, dict(type="window", at=[0, -12.3], y_offset=9, glow="#ffd84a")])
def frame(x, cover=False, wide=False):
    w = 3.4 if wide else 1.9
    p = [dict(type="box", at=[x, -4.42], w=w, h=2.7, d=0.08, y=0.25, color="#c8a83a"), dict(type="box", at=[x, -4.37], w=w - 0.3, h=2.4, d=0.04, y=0.4, color="#3a2a3a")]
    if cover: p.append(dict(type="box", at=[x, -4.3], w=w + 0.2, h=2.9, d=0.12, y=0.15, color="#141018"))
    return p
CANDLES = [dict(type="candle", at=[-2.4, -3.9]), dict(type="candle", at=[2.4, -3.9])]
HALLWAY = room("hall", night=True, pieces=frame(-3.2) + frame(0) + frame(3.2) + [dict(type="candle", at=[x, -3.9]) for x in (-5.0, -1.5, 1.5, 5.0)])
COVERED = room("hall", night=True, pieces=frame(0, cover=True, wide=True) + CANDLES)
PAINTING = room("hall", night=True, pieces=frame(0, wide=True) + CANDLES + [dict(type="chair", at=[x, -4.05], scale=1.3, color="#7a7a82") for x in (-0.55, 0.55)])
PAINT_KIDS = [A("moi_roi", [-0.55, -4.05], y=0.28, do="sit", face="proud", face_to=[-0.55, 3]), A("lea_reine", [0.55, -4.05], y=0.28, do="sit", face="smile", face_to=[0.55, 3])]
THRONE = [dict(type="chair", at=[0, -3.4], scale=1.9, color="#7a7a82"), dict(type="candle", at=[-1.8, -3.2]), dict(type="candle", at=[1.8, -3.2])]
TOWER_ROOM = room("hall", night=True, pieces=THRONE)
TWIN = room("hall", night=True, pieces=[dict(type="chair", at=[x, -3.4], scale=1.9, color="#7a7a82") for x in (-0.65, 0.65)] + [dict(type="candle", at=[-2.2, -3.2]), dict(type="candle", at=[2.2, -3.2])])
KING = lambda face="neutral", **k: A("vieuxroi", [-1.7, -2.6], face=face, face_to=[0.5, 3], **k)
PCAM = {"from": [0, 1.7, 2.2], "to": [0, 1.5, -4.3], "fov": 40, "end": {"from": [0, 1.65, 0.6], "to": [0, 1.5, -4.3], "fov": 38}}
TWIN_SEAT = [A("moi_roi", [-0.65, -3.4], y=0.42, do="sit", face="happy", face_to=[0, 3]), A("lea_reine", [0.65, -3.4], y=0.42, do="sit", face="happy", face_to=[0, 3])]
# rappel + accroche
shot(0, set=TOWER_ROOM, look="MORNING", actors=[A("moi_noire", [0, 0], do="scared", face="shocked")],
     cam={"size": "close", "on": "moi_noire", "move": "push_in", "aim_y": 0.25},
     fx=[{"type": "title", "t": 0, "dur": 2.4, "text": "UN SEUL ROI ?", "y": 0.16, "size": 130}], sfx=[{"w": 0, "kind": "sting", "gain": 0.7}])
shot(W("Mais ce matin toute la ville dort"), set="square", look="MORNING", cam={"size": "establishing", "on": [0, -4], "move": "crane_up"}, sfx=[{"w": W("toute la ville dort"), "kind": "chime", "gain": 0.4}])
shot(W("Et elle ne se réveillera"), set=TOWER_ROOM, look="MORNING", actors=[A("vieuxroi", [0, -3.4], y=0.42, do="sit", face="smug", face_to=[0, 3])],
     cam={"size": "medium", "on": "vieuxroi", "angle": "low", "move": "push_in"},
     fx=[{"type": "title", "w": W("Pour toujours"), "text": "À VIE", "y": 0.16, "size": 150}], sfx=[{"w": W("Pour toujours"), "kind": "sting"}])
shot(W("J'ai regardé le trône"), set=TOWER_ROOM, look="MORNING", actors=[KING("neutral")],
     cam={"from": [0.6, 1.3, 1.2], "to": [0, 1.2, -3.4], "fov": 42, "end": {"from": [0.4, 1.3, -0.4], "to": [0, 1.2, -3.4], "fov": 38}}, sfx=[{"w": W("le trône"), "kind": "heartbeat"}])
shot(W("Puis j'ai regardé Léa"), set=TOWER_ROOM, look="MORNING", actors=[A("lea", [0, 0], face="worried")], cam={"size": "close", "on": "lea", "move": "push_in"})
shot(W("Et là j'ai compris"), set=TOWER_ROOM, look="MORNING", actors=[A("moi_noire", [0, 0], face="surprised", events=[{"w": W("Attends"), "face": "determined", "do": "talk", "talk": True}])],
     cam={"size": "close", "on": "moi_noire", "move": "push_in", "aim_y": 0.2}, sfx=[{"w": W("Attends"), "kind": "ding"}])
shot(W("Léa a ouvert la bouche"), set=TOWER_ROOM, look="MORNING", actors=[A("lea", [0, 0], face="confused", do="shrug")], cam={"size": "close", "on": "lea", "move": "push_in"})
shot(W("Le vieux roi non plus"), set=TOWER_ROOM, look="MORNING", actors=[A("vieuxroi", [0, 0], face="surprised", face_to=[0, 3])], cam={"size": "close", "on": "vieuxroi", "move": "push_in"})
shot(W("Léa a murmuré"), set=TOWER_ROOM, look="MORNING", actors=[A("lea", [0, 0], face="determined", do="talk", talk=True, events=[{"w": W("Le drap noir"), "do": "point"}])],
     cam={"size": "close", "on": "lea", "move": "push_in"}, sfx=[{"w": W("Le drap noir"), "kind": "sting", "gain": 0.5}])
shot(W("On a redescendu l'escalier"), set=HALLWAY, look="INDOOR_COOL", actors=[A("moi_noire", [-4.5, 0.6], to=[3.5, 0.2], speed=4.5, face="determined"), A("lea", [-5.6, 0.9], to=[2.4, 0.5], speed=4.5, face="worried"),
     A("vieuxroi", [-6.5, 1.2], to=[-3.5, 1.0], speed=0.8, face="neutral")],
     cam={"size": "wide", "on": [0, 0], "move": "pan_right"}, sfx=[{"w": W("en courant"), "kind": "whoosh"}])
# le drap noir
shot(W("Au bout du couloir j'ai attrapé"), set=COVERED, look="INDOOR_COOL", actors=[A("moi_noire", [0.4, -3.3], face_to=[0, -4.3], do="reach", face="determined"), A("lea", [-1.4, -2.4], face_to=[0, -4.3], face="scared")],
     cam={"from": [3.6, 1.7, 0.4], "to": [-0.2, 1.2, -3.4], "fov": 46, "end": {"from": [3.2, 1.7, -0.2], "to": [-0.2, 1.2, -3.4], "fov": 44}}, sfx=[{"w": W("le drap noir", after=W("Au bout du couloir")), "kind": "heartbeat"}])
shot(W("Et je l'ai tiré"), set=PAINTING, look="INDOOR_WARM", actors=PAINT_KIDS, cam=PCAM, fx=[{"type": "flash", "dur": 0.25}, {"type": "dust"}], sfx=[{"w": W("Et je l'ai tiré"), "kind": "whoosh"}])
shot(W("Sur le tableau il y avait le trône"), set=PAINTING, look="INDOOR_WARM", actors=PAINT_KIDS, cam={"size": "full", "on": [0, -4.1], "move": "push_in"}, fx=[{"type": "sparkles"}])
shot(W("Il y en avait deux"), set=PAINTING, look="INDOOR_WARM", actors=PAINT_KIDS, cam={"from": [0, 1.5, 0.4], "to": [0, 1.2, -4.1], "fov": 40, "end": {"from": [0, 1.45, -1.4], "to": [0, 1.2, -4.1], "fov": 36}},
     fx=[{"type": "title", "w": W("Il y en avait deux"), "text": "DEUX", "y": 0.16, "size": 160}], sfx=[{"w": W("Il y en avait deux"), "kind": "sting"}])
shot(W("Chacun avec une moitié"), set=PAINTING, look="INDOOR_WARM", actors=PAINT_KIDS, cam={"from": [0, 1.75, -1.6], "to": [0, 1.6, -4.1], "fov": 34, "end": {"from": [0, 1.72, -2.2], "to": [0, 1.62, -4.1], "fov": 32}},
     fx=[{"type": "sparkles"}], sfx=[{"w": W("moitié de couronne"), "kind": "chime"}])
st, cm = letter(["LE DERNIER ROI", "NE SERA PAS SEUL"], color="#3a2a10", paper="#d8b860", night=True)
shot(W("En bas il était écrit"), set=st, look="INDOOR_WARM", cam=cm, sfx=[{"w": W("pas seul"), "kind": "magic", "gain": 0.6}])
shot(W("Léa n'était pas réveillée"), set=PAINTING, look="INDOOR_WARM", actors=[A("lea", [0, -1.4], face="amazed", face_to=[0, -4.3], events=[{"w": W("elle aussi"), "face_to": [0, 3], "face": "surprised"}])],
     cam={"size": "close", "on": "lea", "move": "push_in"}, fx=[{"type": "sparkles", "on": "lea"}])
shot(W("Le vieux roi s'est approché"), set=PAINTING, look="INDOOR_WARM", actors=[A("vieuxroi", [2.6, -1.6], to=[1.5, -3.4], speed=0.8, then="reach", face="sad", face_to=[0.6, -4.3])] + PAINT_KIDS,
     cam={"from": [-2.6, 1.6, 0.6], "to": [1.0, 1.4, -3.8], "fov": 46, "end": {"from": [-2.0, 1.6, 0.0], "to": [1.2, 1.4, -3.8], "fov": 42}})
shot(W("Et il s'est mis à pleurer"), set=PAINTING, look="INDOOR_COOL", actors=[A("vieuxroi", [0, -1.4], face="cry", do="cry", face_to=[0, 3])], cam={"size": "close", "on": "vieuxroi", "move": "push_in"})
shot(W("Cent ans que je pensais"), set=PAINTING, look="INDOOR_COOL", actors=[A("vieuxroi", [0, -1.4], face="sad", do="talk", talk=True, face_to=[0, 3])],
     cam={"size": "medium", "on": "vieuxroi", "move": "push_in"}, fx=[{"type": "title", "w": W("devait être seul"), "text": "SEUL", "y": 0.16, "size": 150}])
shot(W("J'étais trop fatigué"), set=TOWER_ROOM, look="NIGHT", actors=[A("vieuxroi", [0, -3.4], y=0.42, do="sleep", face="sleepy", face_to=[0, 3])],
     cam={"size": "medium", "on": "vieuxroi", "move": "pull_out"}, fx=[{"type": "dust"}])
# la couronne cassée
shot(W("J'ai enlevé la couronne noire"), set=PAINTING, look="INDOOR_COOL", actors=[A("moi_noire", [0, -1.0], face="determined", do="reach", face_to=[0, 3])],
     cam={"size": "close", "on": "moi_noire", "move": "push_in", "aim_y": 0.3}, sfx=[{"w": W("Très lourde"), "kind": "thud"}])
shot(W("J'ai serré de toutes mes forces"), set=PAINTING, look="INDOOR_COOL", actors=[A("moi_noire", [0, -1.0], face="angry", do="shiver", face_to=[0, 3])],
     cam={"size": "close", "on": "moi_noire", "move": "push_in", "aim_y": 0.3}, fx=[{"type": "shake", "w": W("Elle a craqué"), "dur": 0.6}, {"type": "flash", "w": W("cassée en deux"), "dur": 0.2}],
     sfx=[{"w": W("Elle a craqué"), "kind": "thud", "gain": 1.2}])
shot(W("Les deux moitiés"), set=PAINTING, look="INDOOR_WARM", actors=[A("moi_roi", [0, -1.0], face="amazed", face_to=[0, 3], do="cheer")],
     cam={"size": "close", "on": "moi_roi", "move": "push_in", "aim_y": 0.3}, fx=[{"type": "flash", "dur": 0.3}, {"type": "sparkles", "on": "moi_roi"}], sfx=[{"w": W("Les deux moitiés"), "kind": "magic"}])
shot(W("J'en ai donné une à Léa"), set=PAINTING, look="INDOOR_WARM", actors=[A("moi_roi", [0.7, -1.2], face="happy", face_to="lea_reine"), A("lea_reine", [-0.7, -1.2], face="happy", face_to="moi_roi", do="cheer")],
     cam={"size": "medium", "on": ["moi_roi", "lea_reine"], "move": "push_in"}, fx=[{"type": "sparkles"}], sfx=[{"w": W("une à Léa"), "kind": "chime"}])
# le trône à deux
shot(W("On est remontés"), set=TWIN, look="MORNING", actors=[A("moi_roi", [-0.9, 1.0], face="determined", face_to=[0, -3]), A("lea_reine", [0.9, 1.0], face="determined", face_to=[0, -3])],
     cam={"from": [3.4, 1.8, 3.2], "to": [0, 1.0, -3.0], "fov": 48, "end": {"from": [2.6, 1.8, 2.4], "to": [0, 1.0, -3.0], "fov": 46}})
shot(W("On s'est assis"), set=TWIN, look="MORNING", actors=TWIN_SEAT, cam={"from": [0, 1.9, 3.0], "to": [0, 1.1, -3.4], "fov": 44, "end": {"from": [0, 1.8, 1.8], "to": [0, 1.1, -3.4], "fov": 42}},
     fx=[{"type": "flash", "w": W("En même temps", after=W("On s'est assis")), "dur": 0.2}], sfx=[{"w": W("En même temps", after=W("On s'est assis")), "kind": "thud"}])
shot(W("Et tout en bas"), set="square", look="MORNING", cam={"size": "establishing", "on": [0, -4], "move": "crane_up"}, sfx=[{"w": W("une cloche a sonné"), "kind": "bell"}, {"w": W("Puis une autre"), "kind": "bell", "gain": 0.7}])
shot(W("Puis des coqs"), set="square", look="MORNING", actors=[A("maman", [0, 0], do="cheer", face="happy")],
     crowd={"n": 12, "w": 7, "d": 2, "at": [0, -2.4], "face_to": [0, 3], "do": ["cheer", "idle", "wave"], "face": ["happy", "amazed", "sleepy"], "kids": "mixed"},
     cam={"size": "full", "on": "maman", "move": "orbit_left"}, fx=[{"type": "confetti", "w": W("La ville se réveillait")}], sfx=[{"w": W("La ville se réveillait"), "kind": "chime"}])
shot(W("Le vieux roi souriait"), set=TWIN, look="MORNING", actors=[A("vieuxroi", [0, -1.0], face="smile", face_to=[0, 3])], cam={"size": "close", "on": "vieuxroi", "move": "push_in"},
     fx=[{"type": "sparkles", "on": "vieuxroi", "w": W("Sa barbe")}], sfx=[{"w": W("Sa barbe"), "kind": "magic", "gain": 0.6}])
shot(W("Et doucement il est devenu"), set=TWIN, look="DREAM", actors=[A("vieuxroi", [0, -1.0], face="happy", face_to=[0, 3], do="wave")],
     cam={"size": "medium", "on": "vieuxroi", "move": "pull_out"}, fx=[{"type": "sparkles"}, {"type": "tint", "color": "rgba(255,210,90,0.25)"}, {"type": "flash", "w": W("poussière d'or"), "dur": 0.4}],
     sfx=[{"w": W("poussière d'or"), "kind": "magic"}])
shot(W("Merci Je peux enfin"), set=TWIN, look="DREAM", actors=TWIN_SEAT, cam={"size": "full", "on": [0, -3.4], "move": "push_in"}, fx=[{"type": "sparkles"}, {"type": "tint", "color": "rgba(255,210,90,0.18)"}])
# nouvelle règle
shot(W("Depuis ce jour"), set="square", look="MORNING", actors=[A("moi_roi", [-0.7, 0], face="happy", do="wave"), A("lea_reine", [0.7, 0], face="happy", do="wave")],
     cam={"size": "full", "on": ["moi_roi", "lea_reine"], "move": "push_in"}, fx=[{"type": "title", "w": W("une nouvelle règle"), "text": "NOUVELLE RÈGLE", "y": 0.16, "size": 110}],
     sfx=[{"w": W("une nouvelle règle"), "kind": "ding"}])
shot(W("Chaque matin ce sont deux"), set="street", look="MORNING", actors=[A("moi_roi", [-0.7, 0], face="smile", face_to="lea_reine", do="talk", talk=True), A("lea_reine", [0.7, 0], face="smile", face_to="moi_roi", events=[{"w": W("à deux"), "do": "nod"}])],
     cam={"size": "medium", "on": ["moi_roi", "lea_reine"], "move": "push_in"}, fx=[{"type": "title", "w": W("Ensemble"), "text": "2 ROIS", "y": 0.16, "size": 140}])
shot(W("Le lendemain"), set=room("bakery"), look="INDOOR_WARM", actors=[A("boulanger_roi", [-0.8, -1.4], face="angry", face_to="maire_roi", do="talk", talk=True), A("maire_roi", [0.8, -1.4], face="angry", face_to="boulanger_roi", events=[{"w": W("prix des croissants"), "do": "talk", "talk": True}])],
     cam={"size": "medium", "on": ["boulanger_roi", "maire_roi"], "move": "push_in"}, sfx=[{"w": W("Ils se sont disputés"), "kind": "boing"}])
shot(W("Mais le soir"), set=room("bakery"), look="SUNSET", actors=[A("boulanger_roi", [-0.8, -1.4], face="laugh", face_to="maire_roi", do="laugh"), A("maire_roi", [0.8, -1.4], face="laugh", face_to="boulanger_roi", do="laugh")],
     cam={"size": "medium", "on": ["boulanger_roi", "maire_roi"], "move": "orbit_right"}, sfx=[{"w": W("fini par rire"), "kind": "pop"}])
shot(W("Et moi chaque fois"), set=CASTLE_EVE, look="SUNSET", actors=[A("moi_roi", [0.8, 2.5], face_to=[0, -12], face="smile"), A("lea_reine", [-0.8, 2.5], face_to=[0, -12], face="smile")],
     cam={"from": [3.0, 1.4, 7.0], "to": [0, 4, -12], "fov": 46, "end": {"from": [2.6, 1.4, 6.0], "to": [0, 6, -12], "fov": 42}})
shot(W("Comme si quelqu'un nous disait"), set=CASTLE_EVE, look="SUNSET", cam={"from": [0, 1.6, 6], "to": [0, 11, -13.4], "fov": 40, "end": {"from": [0, 1.6, 5], "to": [0, 12.8, -13.4], "fov": 22}},
     fx=[{"type": "sparkles"}], sfx=[{"w": W("bonjour"), "kind": "chime"}])
shot(W("Abonne-toi"), set="square", look="SUNSET", actors=[A("moi_roi", [-0.6, 0], do="wave", face="happy"), A("lea_reine", [0.6, 0], do="wave", face="happy")],
     cam={"size": "medium", "on": ["moi_roi", "lea_reine"], "move": "push_in"}, fx=[{"type": "title", "w": W("Abonne-toi"), "text": "FIN", "y": 0.2, "size": 150}, {"type": "confetti"}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
save("Ici, chaque matin quelqu'un se réveille roi 👑 (Partie 3)", S, ["moi_noire", "moi_roi", "lea", "lea_reine", "vieuxroi", "boulanger_roi", "maire_roi", "maman"],
     ["couronne", "noire", "Léa", "deux.", "seul.", "trône", "roi", "Merci.", "Ensemble.", "Abonne-toi", "histoire"],
     {"mood": "mystery", "stop_at_word": W("Les deux moitiés"), "level": 0.5})
