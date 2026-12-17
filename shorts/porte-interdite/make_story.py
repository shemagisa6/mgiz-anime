import json
DZ = -4.3  # door against back wall of a room
def door(x=0.3, z=DZ, **k): return dict(type="door", at=[x, z], **k)
def text(t, x=0.3, z=DZ + 0.12, y=1.55, w=1.3, h=0.42, color="#ff4a4a"): return dict(type="text", text=t, at=[x, z], y=y, w=w, h=h, color=color)
def A(who, at, **k): return dict(who=who, at=at, **k)
HOME = [dict(type="bed", at=[-3.8, -3.0]), dict(type="table", at=[3.2, -1.4]), dict(type="chair", at=[2.4, -0.8], rot=180), dict(type="shelf", at=[-2.3, -4.2], w=1.6), dict(type="rug", at=[0, 0.6]), dict(type="candle", at=[3.2, -1.4], y_offset=0.96)]
BAKERY = [dict(type="oven", at=[-3.6, -3.4]), dict(type="counter", at=[-1.6, -0.6], w=2.4), dict(type="shelf", at=[3.8, -4.2])] + [dict(type="bread", at=[-2.4 + i * 0.8, -0.6], y_offset=1.15) for i in range(3)]
HALL = [dict(type="banner", at=[-3, -4.3], y=4.2, color="#5a2a5a"), dict(type="banner", at=[3, -4.3], y=4.2, color="#5a2a5a"), dict(type="candle", at=[-1.6, -4.0], y_offset=0.0), dict(type="candle", at=[1.6, -4.0])]
def room(style="home", pieces=(), **k):
    base = {"home": HOME, "bakery": BAKERY, "hall": HALL}.get(style)
    if base is None: return dict(type="room", style=style, pieces=list(pieces), **k)
    return dict(type="room", style=style, furnish=False, pieces=base + list(pieces), **k)
cast = {
 "moi": {"skin": "#f2c79b", "shirt": "#2fa4a8", "shirt_detail": "hoodie", "pants": "#33415c", "hair": {"style": "spiky", "color": "#5a3820"}, "kid": True},
 "lea": {"skin": "#f7d8b8", "shirt": "#e8508a", "shirt_detail": "collar", "pants": "#2b2b2b", "hair": {"style": "pigtails", "color": "#c8602a"}, "kid": True, "freckles": True, "hat": {"type": "bow", "color": "#ffd84a"}},
 "boulanger": {"skin": "#e0a878", "shirt": "#f4f0e6", "shirt_detail": "apron", "shirt2": "#ffffff", "pants": "#5a5a6a", "hair": {"style": "short", "color": "#2a1a10"}, "hat": {"type": "chef"}, "mustache": True},
 "mamie": {"skin": "#f7d8b8", "shirt": "#7a5aa8", "shirt_detail": "scarf", "shirt2": "#e8e4f0", "dress": "#7a5aa8", "hair": {"style": "bun", "color": "#e8e8ee"}, "glasses": True},
 "papi": {"skin": "#e0a878", "shirt": "#4a7a3a", "shirt_detail": "vest", "shirt2": "#5a3a22", "pants": "#4a4a4a", "hair": {"style": "bald"}, "beard": "#e8e4d8", "glasses": True},
 "petitpapi": {"skin": "#e0a878", "shirt": "#4a7a3a", "shirt_detail": "vest", "shirt2": "#5a3a22", "pants": "#4a4a4a", "hair": {"style": "short", "color": "#3a2a1a"}, "glasses": True, "kid": True},
 "maman": {"skin": "#f2c79b", "shirt": "#d8563a", "shirt_detail": "buttons", "shirt2": "#f4e0c0", "pants": "#3a3a5a", "hair": {"style": "long", "color": "#5a3820"}},
 "maire": {"skin": "#c68a5a", "shirt": "#2a2a3a", "shirt_detail": "tie", "shirt2": "#c8323a", "pants": "#2a2a3a", "hair": {"style": "side", "color": "#1a1a1a"}, "hat": {"type": "tophat", "color": "#1a1a22"}, "mustache": "#1a1a1a", "scarf": "#c8a83a"},
}
FORBID = dict(lock=True, color="#5a2a2a")
S = []
def shot(w, **k): S.append(dict(w=w, **k))
# --- la règle
shot(0, set=room("home", pieces=[door(**FORBID), text("INTERDIT", y=2.45, w=1.6, h=0.45)]), look="INDOOR_WARM",
     actors=[A("moi", [1.3, -3.2], yaw=-25, face="worried", look=-0.7, do="idle")],
     cam={"size": "full", "on": [0.6, -3.6], "move": "push_in", "yaw": 0}, sfx=[{"w": 7, "kind": "thud"}])
shot(9, set=room("home", pieces=[door(**FORBID), text("INTERDIT", y=2.45, w=1.6, h=0.45)]), look="INDOOR_WARM",
     cam={"from": [0.9, 1.4, -2.3], "to": [0.62, 0.95, -4.3], "fov": 38, "end": {"from": [0.75, 1.15, -3.0], "to": [0.62, 0.9, -4.3], "fov": 34}})
shot(14, set=room("home", pieces=[door(**FORBID)]), look="INDOOR_WARM",
     actors=[A("moi", [0, -2.4], do="headshake", face="determined")], cam={"size": "close", "on": "moi", "move": "push_in"},
     fx=[{"type": "shake", "dur": 0.3, "amount": 0.04}])
# boulanger
shot(15, set=room("bakery", pieces=[door(1.6, color="#8a5a2a", lock=True)]), look="INDOOR_WARM",
     actors=[A("boulanger", [0.55, -3.0], yaw=15, do="hands_hips", face="smile", events=[{"w": 20, "do": "point", "face": "smug"}])],
     cam={"size": "full", "on": [1.1, -3.4], "move": "orbit_left", "dist": 1.2})
shot(24, set=room("bakery", night=True, pieces=[door(1.6, color="#8a5a2a", lock=True, glow="#ff9a3a", open=0.3)]), look="DARK",
     cam={"from": [1.9, 1.4, -0.6], "to": [1.6, 1.0, -4.3], "fov": 42, "end": {"from": [1.8, 1.3, -1.6], "to": [1.6, 1.0, -4.3], "fov": 38}},
     fx=[{"type": "dust"}], sfx=[{"w": 27, "kind": "magic", "gain": 0.6}])
# Mamie Rose
shot(31, set=room("home", wall="#cfe0f0", pieces=[door(color="#8ab8d8", lock=True, glow="#bfe8ff", open=0.05)]), look="INDOOR_COOL",
     actors=[A("mamie", [1.2, -3.3], yaw=-20, do="shiver", face="worried", look=-0.6)],
     cam={"size": "full", "on": [0.4, -3.4], "move": "push_in", "yaw": 12}, sfx=[{"w": 38, "kind": "chime"}])
shot(39, set="field", look="DAY_SUN", actors=[A("mamie", [0, 0], do="shiver", face="sad", hat={"type": "straw"})],
     cam={"size": "medium", "on": "mamie", "move": "push_in"}, fx=[{"type": "snow", "on": "mamie"}])
# Léa
shot(43, set=room("home", wall="#f4d0e0", pieces=[door(color="#e8508a", lock=True), text("PAS ENCORE", y=1.55, w=1.1, h=0.36, color="#ffd84a")]), look="INDOOR_WARM",
     actors=[A("lea", [-0.9, -3.3], yaw=30, do="point", face="confused", look=0.7)],
     cam={"size": "full", "on": [-0.3, -3.5], "move": "creep", "yaw": -12}, sfx=[{"w": 50, "kind": "ding"}])
shot(50, set=room("home", wall="#f4d0e0", pieces=[door(color="#e8508a", lock=True), text("PAS ENCORE", y=1.55, w=1.1, h=0.36, color="#ffd84a")]), look="INDOOR_WARM",
     cam={"from": [0.3, 1.5, -1.4], "to": [0.3, 1.4, -4.3], "fov": 42, "end": {"from": [0.3, 1.5, -2.0], "to": [0.3, 1.4, -4.3], "fov": 40}})
# personne ne sait
shot(52, set="square", look="OVERCAST", crowd={"n": 12, "w": 7, "d": 3, "at": [0, -1], "do": ["shrug", "think", "look_around"], "face": ["confused", "worried", "neutral"], "kids": "mixed"},
     cam={"size": "wide", "on": [0, -1], "move": "crane_up"})
shot(60, set="square", look="OVERCAST", actors=[A("maire", [0, -0.3], do="point_up", face="determined", talk=True), A("maman", [-1.0, -0.6], yaw=20, face="worried")],
     crowd={"n": 6, "w": 5, "d": 1.5, "at": [0, -2.6], "face_to": "maire", "kids": "kids", "do": ["idle", "scared"], "face": ["scared", "worried"]},
     cam={"size": "full", "on": ["maire", "maman"], "move": "push_in"})
shot(64, set="square", look="SPOOKY", actors=[A("maire", [0, 0], do="talk", face="evil", talk=True)],
     cam={"size": "close", "on": "maire", "angle": "low", "move": "push_in"}, sfx=[{"w": 69, "kind": "creak"}])
# le truc bizarre
shot(72, set=dict(type="street", night=True), look="NIGHT", cam={"size": "establishing", "on": [0, -6], "move": "crane_up"},
     fx=[{"type": "fireflies"}])
shot(78, set=room("hall", night=True, pieces=[door(lock=True, color="#8a6a9a", glow="#b48aff", open=0.06), dict(type="candle", at=[-0.9, -3.9]), dict(type="candle", at=[1.5, -3.9])]), look="NIGHT",
     cam={"from": [0.3, 1.4, 1.2], "to": [0.3, 1.1, -4.3], "fov": 44, "end": {"from": [0.3, 1.3, -0.6], "to": [0.3, 1.1, -4.3], "fov": 38}},
     sfx=[{"w": 85, "kind": "heartbeat", "gain": 0.7}])
# Moi ?
shot(87, set=room("home"), look="INDOOR_WARM", actors=[A("moi", [0, -1.5], do="sad", face="sad")], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(92, set="street", look="MORNING", actors=[A("moi", [0, 1.5], do="shrug", face="bored")],
     cam={"size": "wide", "on": [0, 0], "angle": "low", "move": "pull_out"})
shot(101, set=dict(type="room", style="home", furnish=False), look="INDOOR_COOL", actors=[A("moi", [0, -2.5], do="shrug", face="confused", events=[{"w": 103, "face": "sad"}])],
     cam={"size": "full", "on": "moi", "move": "orbit_right"}, sfx=[{"w": 103, "kind": "boing", "gain": 0.6}])
# école
shot(104, set=room("school"), look="INDOOR_WARM", actors=[A("moi", [0, 0.6], yaw=180, do="sad", face="embarrassed")],
     crowd={"n": 10, "w": 5, "d": 2, "at": [0, -2], "face_to": "moi", "kids": "kids", "do": ["laugh", "point"], "face": ["laugh", "smug"]},
     cam={"size": "wide", "on": [0, -1], "move": "push_in", "yaw": 10}, sfx=[{"w": 109, "kind": "boing"}])
shot(112, set="street", look="DAY_SUN", actors=[A("maire", [0, -1], face_to="moi", face="confused", do="cross_arms"), A("moi", [0.4, 0.6], face_to="maire", face="worried")],
     cam={"size": "medium", "on": "maire", "ots": "moi"})
# maman
shot(118, set=room("home"), look="INDOOR_WARM", actors=[A("maman", [-0.55, -2.0], face_to="moi", do="talk", face="smile", talk=True), A("moi", [0.55, -1.8], face_to="maman", face="worried")],
     cam={"size": "full", "on": ["maman", "moi"], "move": "push_in"})
shot(125, set=room("home"), look="INDOOR_WARM", actors=[A("maman", [0, -2.0], face="worried", head_yaw=35, events=[{"w": 131, "do": "look_around", "face": "embarrassed"}])],
     cam={"size": "medium", "on": "maman", "move": "push_in"})
# la nuit, toc toc toc
shot(135, set=room("home", night=True), look="DARK", actors=[A("moi", [-3.8, -3.6], y=0.62, do="sleep", face="sleepy")],
     cam={"from": [-2.2, 2.6, -0.8], "to": [-3.8, 0.7, -3.4], "fov": 40, "end": {"from": [-2.6, 2.3, -1.6], "to": [-3.8, 0.7, -3.4], "fov": 36}}, fx=[{"type": "fade_in", "dur": 0.4}])
shot(141, set=room("home", night=True), look="DARK", actors=[A("moi", [0, -2.0], do="scared", face="shocked")],
     cam={"size": "close", "on": "moi", "move": "push_in"},
     fx=[{"type": "shake", "w": 141, "dur": 0.2, "amount": 0.04}, {"type": "shake", "w": 142, "dur": 0.2, "amount": 0.05}, {"type": "shake", "w": 143, "dur": 0.25, "amount": 0.06}],
     sfx=[{"w": 141, "kind": "thud"}, {"w": 142, "kind": "thud"}, {"w": 143, "kind": "thud", "gain": 1.2}])
shot(144, set=room("home", night=True, pieces=[dict(type="box", at=[0, -4.25], w=0.9, h=0.7, d=0.06, y=1.5, color="#6b4226"), dict(type="box", at=[0, -4.2], w=0.7, h=0.5, d=0.06, y=1.5, color="#3d6a8a")]), look="DARK", fx=[{"type": "dust"}, {"type": "shake", "w": 146, "dur": 0.25, "amount": 0.03}],
     cam={"from": [0.4, 1.2, -1.2], "to": [0, 1.1, -4.5], "fov": 42, "end": {"from": [0.1, 1.15, -2.8], "to": [0, 1.1, -4.5], "fov": 36}})
# la porte
GOLD = dict(color="#c8963a", lock=True, glow="#ffd84a", open=0.03)
shot(150, set=room("home", pieces=[door(**GOLD)]), look="MORNING", actors=[A("moi", [1.3, -3.2], yaw=-25, do="scared", face="amazed", look=-0.7)],
     cam={"size": "full", "on": [0.6, -3.6], "move": "orbit_left"}, sfx=[{"w": 155, "kind": "magic"}])
shot(157, set=room("home", pieces=[door(**GOLD)]), look="MORNING",
     cam={"from": [0.3, 1.3, -1.6], "to": [0, 1.0, -4.3], "fov": 42, "end": {"from": [0.1, 1.2, -2.7], "to": [0, 1.0, -4.3], "fov": 38}}, fx=[{"type": "sparkles"}])
shot(161, set=room("home", pieces=[door(**GOLD), text("? ? ?", y=1.6, w=0.9, h=0.4, color="#ffd84a")]), look="MORNING",
     cam={"from": [0.3, 1.5, -2.3], "to": [0.3, 1.4, -4.3], "fov": 42, "end": {"from": [0.3, 1.5, -2.9], "to": [0.3, 1.4, -4.3], "fov": 38}}, sfx=[{"w": 166, "kind": "chime"}])
shot(168, set=room("home"), look="MORNING", actors=[A("moi", [0, -2.0], do="hold", holds="key", face="amazed")],
     cam={"size": "medium", "on": "moi", "move": "push_in"}, fx=[{"type": "sparkles", "on": "moi"}], sfx=[{"w": 175, "kind": "ding"}])
# Papi
shot(177, set="street", look="DAY_SUN", actors=[A("moi", [-2.5, 0.5], to=[2.5, 0.5], run=True, holds="key", face="determined")],
     cam={"size": "full", "on": "moi", "move": "creep"}, sfx=[{"w": 178, "kind": "whoosh"}])
shot(181, set=room("home", wall="#d8c8a0"), look="INDOOR_WARM", actors=[A("papi", [0, -2.4], face_to="moi", face="neutral", events=[{"w": 185, "face": "surprised"}]), A("moi", [0.35, -1.0], face_to="papi", do="hold", holds="key", face="worried")],
     cam={"size": "medium", "on": "papi", "ots": "moi"})
shot(187, set=room("home", wall="#d8c8a0"), look="INDOOR_WARM", actors=[A("papi", [0, -2.4], do="scared", face="shocked")],
     cam={"size": "close", "on": "papi", "move": "push_in"}, fx=[{"type": "flash", "w": 190, "dur": 0.25}], sfx=[{"w": 190, "kind": "sting", "gain": 0.7}])
shot(192, set=room("home", wall="#d8c8a0", night=True, pieces=[{"type": "candle", "at": [0.6, -1.6], "y_offset": 0.9}]), look="DARK",
     actors=[A("papi", [0, -2.2], do="talk", face="worried", talk=True)], cam={"size": "close", "on": "papi", "angle": "low", "move": "push_in"})
shot(202, set=room("home", pieces=[door(color="#c8963a", glow="#ffd84a", lock=True)]), look="DREAM",
     actors=[A("petitpapi", [1.3, -3.2], yaw=-25, do="hold", holds="key", face="amazed", look=-0.7)],
     cam={"size": "full", "on": [0.6, -3.6], "move": "creep"}, fx=[{"type": "tint", "color": "rgba(255,190,110,0.18)"}, {"type": "sparkles"}])
shot(208, set=room("home", wall="#d8c8a0", night=True), look="DARK", actors=[A("papi", [0, -2.2], do="sad", face="sad", talk=True)],
     cam={"size": "medium", "on": "papi", "move": "push_in"}, sfx=[{"w": 211, "kind": "sting", "gain": 0.6}])
shot(212, set=room("home", wall="#d8c8a0"), look="INDOOR_WARM", actors=[A("moi", [0, -1.4], face_to="papi", do="talk", face="determined", talk=True), A("papi", [0, -3.0], face_to="moi", face="worried")],
     cam={"size": "close", "on": "moi", "move": "push_in"})
shot(219, set=room("home", wall="#d8c8a0"), look="INDOOR_WARM", actors=[A("papi", [0, -2.4], yaw=180, face="sad", events=[{"w": 221, "to": [2.2, -3.6]}])],
     cam={"size": "full", "on": "papi", "move": "creep"})
shot(223, set=dict(type="street", night=True), look="NIGHT", actors=[A("papi", [0.6, -8.6], yaw=0, face="worried", do="reach")],
     cam={"size": "wide", "on": [0.6, -9], "move": "push_in"}, fx=[{"type": "fade_out", "w": 226, "dur": 0.5}], sfx=[{"w": 226, "kind": "thud"}])
# la serrure
OPEN = dict(color="#c8963a", lock=True, glow="#ffd86a")
shot(229, set=room("home", night=True, pieces=[door(**GOLD)]), look="DARK", actors=[A("moi", [0.45, -3.4], yaw=200, do="turn_key", holds="key", face="determined")],
     cam={"size": "medium", "on": "moi", "angle": "back_right", "move": "push_in"}, fx=[{"type": "fade_in", "dur": 0.4}], sfx=[{"w": 238, "kind": "click"}])
shot(239, set=room("home", night=True, pieces=[door(**GOLD)]), look="DARK", actors=[A("moi", [0.45, -3.4], yaw=200, do="turn_key", holds="key", face="worried")],
     cam={"from": [1.9, 1.35, -2.2], "to": [0.5, 1.0, -4.1], "fov": 40, "end": {"from": [1.6, 1.25, -2.6], "to": [0.5, 1.0, -4.1], "fov": 36}})
shot(244, set=room("home", night=True, pieces=[door(**OPEN, open=0.75)]), look="DARK", actors=[A("moi", [-0.45, -2.7], yaw=170, do="scared", face="shocked", holds="key")],
     cam={"from": [-1.1, 1.25, 0.6], "to": [0.15, 1.0, -4.3], "fov": 42, "end": {"from": [-0.85, 1.2, -0.5], "to": [0.15, 1.0, -4.3], "fov": 40}},
     fx=[{"type": "flash", "w": 246, "dur": 0.3}, {"type": "sparkles"}], sfx=[{"w": 246, "kind": "creak", "gain": 1.2}, {"w": 247, "kind": "magic"}])
shot(250, set=room("home", night=True, pieces=[door(**OPEN, open=0.75)]), look="DARK", actors=[A("moi", [-0.45, -2.7], yaw=160, do="scared", face="scared", holds="key")],
     cam={"from": [-1.3, 2.1, -0.4], "to": [0.3, 1.0, -4.3], "fov": 44, "end": {"from": [-1.1, 1.9, -1.0], "to": [0.3, 1.05, -4.3], "fov": 42}}, sfx=[{"w": 250, "kind": "heartbeat"}])
shot(254, set=room("home", night=True, pieces=[door(**OPEN, open=0.75)]), look="DARK", actors=[A("moi", [-0.4, -2.6], yaw=0, face="shocked", do="scared")],
     cam={"size": "close", "on": "moi", "move": "push_in", "dist": 1.1}, sfx=[{"w": 258, "kind": "sting"}], fx=[{"type": "shake", "w": 258, "dur": 0.4, "amount": 0.04}])
shot(260, set=room("home", night=True, pieces=[door(**OPEN, open=0.9)]), look="DARK", actors=[A("moi", [-0.45, -2.7], yaw=170, do="scared", face="scared", holds="key")],
     cam={"from": [-1.1, 1.25, 0.6], "to": [0.15, 1.0, -4.3], "fov": 42, "end": {"from": [-0.85, 1.2, -0.1], "to": [0.15, 1.0, -4.3], "fov": 40}},
     fx=[{"type": "title", "w": 260, "text": "PARTIE 2 ?", "y": 0.2, "size": 130}, {"type": "sparkles"}], sfx=[{"w": 260, "kind": "pop"}])
story = {"title": "Ici, chaque maison a une porte interdite 🚪 (Partie 1)", "fps": 30, "end_hold": 1.6,
 "captions": {"style": "word", "highlight": ["porte", "porte.", "portes", "interdite.", "Jamais.", "Léa,", "Papi.", "Papi", "Mamie", "Rose,", "clé", "dorée.", "prénom.", "Abonne-toi", "deux", "toc,", "toc."]},
 "music": {"mood": "mystery", "stop_at_word": 244, "level": 0.5}, "vignette": 0.3, "cast": cast, "shots": S}
json.dump(story, open("story.json", "w"), ensure_ascii=False, indent=1)
print(len(S), "shots")
