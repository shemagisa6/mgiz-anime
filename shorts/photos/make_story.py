import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["mariee"] = {"skin": "#c68a5a", "shirt": "#ffffff", "shirt_detail": "collar", "dress": "#ffffff", "hair": {"style": "bun", "color": "#2a1a10"}, "hat": {"type": "bow", "color": "#ffffff"}}
CAST["mari"] = {"skin": "#e0a878", "shirt": "#6a4a3a", "shirt_detail": "tie", "shirt2": "#c8a83a", "pants": "#4a3a2a", "hair": {"style": "side", "color": "#e8e8ee"}, "mustache": "#e8e8ee"}
CAST["inconnu"] = {"skin": "#d8b090", "shirt": "#15151c", "shirt_detail": "jacket", "shirt2": "#2a2a34", "pants": "#15151c", "hair": {"style": "side", "color": "#5a3820"}, "scale": 1.08}
S = []
def shot(w, **k): S.append(dict(w=w, **k))
def ph(*pieces, wall="#c8b48a", night=False, **k): return dict(type="room", style="home", furnish=False, wall=wall, night=night, pieces=pframe() + list(pieces), **k)
SEPIA = {"type": "tint", "color": "rgba(255,200,120,0.14)"}
def cadre(x=0, z=-4.4, y=1.5, back=False): # le cadre accroché au mur
    p = [dict(type="box", at=[x, z], w=1.5, h=1.1, d=0.08, y=y, color="#7a4a2a")]
    return p + ([dict(type="box", at=[x, z + 0.05], w=1.3, h=0.9, d=0.03, y=y + 0.1, color="#b89868", texture="planks")] if back else [dict(type="box", at=[x, z + 0.05], w=1.3, h=0.9, d=0.03, y=y + 0.1, color="#e8d8b0"),
        *[dict(type="box", at=[x + dx, z + 0.08], w=0.2, h=0.3, d=0.03, y=y + 0.2, color=c) for dx, c in ((-0.34, "#d8563a"), (0, "#2fa4a8"), (0.34, "#4a7a3a"))], *[dict(type="box", at=[x + dx, z + 0.08], w=0.22, h=0.22, d=0.03, y=y + 0.51, color="#f2c79b") for dx in (-0.34, 0, 0.34)]])
FAM = [("maman", -0.62), ("moi", 0.0), ("papi", 0.62)]
def fam(**over): return [A(n, [x, -2.6 if n != "moi" else -2.2], yaw=0, **dict(dict(do="static_smile" if False else "idle", face="smile"), **over.get(n, {}))) for n, x in FAM if over.get(n) is not False]
SAL = room("home", night=True, pieces=cadre())
SALJ = room("home", pieces=cadre())
SALB = room("home", night=True, pieces=cadre(back=True))
PORTE = lambda o: door(0, z=-4.3, open=o, color="#3a2418", **({"glow": "#ff4a3a"} if o else {}))
# accroche
shot(0, set=ph(night=True, wall="#6a5a78"), look="NIGHT", actors=[A("inconnu", [0.12, -2.9], face="evil"), A("moi", [-0.05, -2.2], face="shocked", do="idle")], cam=PCAM,
     fx=[{"type": "title", "t": 0, "dur": 2.4, "text": "C'EST QUI ?", "y": 0.12, "size": 135}], sfx=[{"w": 0, "kind": "sting", "gain": 0.6}])
shot(W("Et chaque matin"), set=dict(type="room", style="home", furnish=False, pieces=cadre(-1.7, y=1.7) + cadre(0, y=1.2) + cadre(1.7, y=1.7)), look="MORNING", cam={"from": [-1.2, 1.9, 1.6], "to": [-0.7, 1.8, -4.4], "end": {"from": [1.0, 1.9, 0.9], "to": [0.8, 1.8, -4.4]}}, sfx=[{"w": W("à la même place"), "kind": "ding"}])
# exemples
shot(W("Sur sa photo"), set=ph(dict(type="rug", at=[0, -2.4])), look="GOLDEN", actors=[A("boulanger", [0.42, -2.4], face="embarrassed", do="eat", holds="cake"), A("mariee", [-0.45, -2.5], face_to="boulanger", face="angry", do="hands_hips")], cam=PCAM, fx=[SEPIA], sfx=[{"w": W("tout le gâteau"), "kind": "boing"}])
shot(W("Le mari de Mamie"), set=ph(wall="#b8a8c8"), look="GOLDEN", actors=[A("mari", [0, -2.0], face="smile", events=[{"w": W("un clin d'œil"), "face": "wink", "do": "wave"}])], cam=PCAM, fx=[SEPIA], sfx=[{"w": W("un clin d'œil"), "kind": "pop"}])
shot(W("Tous les matins"), set=room("home", wall="#d8c0e0", pieces=cadre()), look="MORNING", actors=[A("mamie", [0.3, -2.6], face="love", do="wave", yaw=-10)], cam={"size": "medium", "on": "mamie", "move": "push_in"}, fx=[{"type": "hearts", "on": "mamie"}])
shot(W("Et sur ma photo de classe"), set=dict(type="room", style="school", furnish=False, pieces=pframe()), look="INDOOR_WARM", crowd={"n": 4, "w": 2.4, "d": 0.6, "at": [0, -3.4], "do": ["idle"], "face": ["smile"], "kids": True}, actors=[A("maire", [0.5, -2.6], face="angry", face_to="lea", do="cross_arms"), A("lea", [-0.4, -2.1], face="laugh", do="wave")], cam=PCAM, sfx=[{"w": W("tire la langue"), "kind": "boing"}])
# la règle
shot(W("Il n'y a qu'une"), set=SALJ, look="INDOOR_COOL", actors=[A("papi", [-0.9, -3.0], face="worried", do="headshake")], cam={"from": [0.9, 1.9, 0.8], "to": [-0.2, 1.7, -4.2], "end": {"from": [0.6, 1.9, 0.1], "to": [-0.2, 1.7, -4.2]}}, sfx=[{"w": W("jamais une photo"), "kind": "thud"}])
# chez nous
shot(W("Chez nous"), set=ph(), look="GOLDEN", actors=fam(), cam=PCAM, fx=[SEPIA])
shot(W("On sourit"), set=ph(), look="GOLDEN", actors=fam(), cam=dict(PCAM, end={"from": [0, 1.3, 1.84], "to": [0, 1.0, -3.0]}), fx=[SEPIA], sfx=[{"w": W("jamais Elle est"), "kind": "tick"}])
shot(W("Elle est cassée"), set=SALJ, look="INDOOR_WARM", actors=[A("maman", [0, -2.4], face="embarrassed", do="shrug", talk=True)], cam={"size": "medium", "on": "maman", "move": "push_in"})
shot(W("Mais lundi"), set=ph(), look="OVERCAST", actors=fam(maman=dict(face="worried", yaw=150)), cam=PCAM, fx=[SEPIA, {"type": "title", "t": 0, "text": "LUNDI", "y": 0.1, "size": 100}], sfx=[{"w": W("ne souriait plus"), "kind": "heartbeat"}])
shot(W("Mardi"), set=ph(PORTE(0)), look="OVERCAST", actors=fam(maman=dict(face="scared", yaw=150), papi=dict(face="worried")), cam=PCAM, fx=[SEPIA, {"type": "title", "t": 0, "text": "MARDI", "y": 0.1, "size": 100}], sfx=[{"w": W("Mardi"), "kind": "thud"}])
shot(W("Mercredi"), set=ph(PORTE(0.8)), look="SPOOKY", actors=fam(maman=dict(face="scared", yaw=150), papi=dict(face="scared", yaw=-150), moi=dict(face="worried")), cam=PCAM, fx=[{"type": "title", "t": 0, "text": "MERCREDI", "y": 0.1, "size": 100}], sfx=[{"w": W("Mercredi"), "kind": "creak"}])
# papi
shot(W("Papi est devenu"), set=SALJ, look="INDOOR_COOL", actors=[A("papi", [0, -2.2], face="scared", do="shiver")], cam={"size": "close", "on": "papi", "move": "push_in"})
shot(W("Il ne devait"), set=SALJ, look="DARK", actors=[A("papi", [0, -2.2], face="scared", talk=True)], cam={"size": "close", "on": "papi", "angle": "low", "move": "push_in"}, sfx=[{"w": W("revenir"), "kind": "sting"}])
shot(W("Qui ça Papi"), set=SALJ, look="INDOOR_COOL", actors=[A("moi", [-0.6, -2.0], face_to="papi", face="worried", talk=True), A("papi", [0.6, -2.3], yaw=60, face="sad")], cam={"size": "full", "on": [0, -2.1], "move": "push_in"})
shot(W("Il a pris"), set=SALB, look="DARK", actors=[A("papi", [0.75, -3.3], face_to=[0, -4.4], do="reach", face="scared")], cam={"from": [-1.7, 1.9, 0.2], "to": [0.1, 1.7, -4.2], "end": {"from": [-1.3, 1.9, -0.5], "to": [0.1, 1.75, -4.2]}}, sfx=[{"w": W("contre le mur Cette"), "kind": "thud"}])
# la nuit
shot(W("Cette nuit"), set=room("home", night=True), look="NIGHT", actors=[A("moi", [-3.8, -3.0], y=0.55, do="sleep", face="sleepy", events=[{"w": W("m'a réveillé"), "face": "shocked"}])], cam={"from": [-1.8, 2.2, -0.6], "to": [-3.7, 0.8, -3.2], "end": {"from": [-2.3, 2.0, -1.3], "to": [-3.7, 0.8, -3.4]}}, sfx=[{"w": W("Trois petits coups"), "kind": "thud"}, {"w": W("Trois petits coups") + 1, "kind": "thud"}, {"w": W("Trois petits coups") + 2, "kind": "thud"}])
shot(W("Ça venait du mur"), set=SALB, look="NIGHT", actors=[A("moi", [0.2, -1.4], yaw=180, face="scared")], cam={"size": "full", "on": [0.1, -2.0], "yaw": 0, "move": "push_in"}, sfx=[{"w": W("de la photo"), "kind": "heartbeat"}])
shot(W("Alors je l'ai"), set=SALB, look="NIGHT", actors=[A("moi", [0.75, -3.4], face_to=[0, -4.4], do="reach", face="determined")], cam={"from": [-1.3, 1.8, -0.9], "to": [0.1, 1.6, -4.2], "end": {"from": [-0.9, 1.8, -1.5], "to": [0.1, 1.7, -4.2]}}, sfx=[{"w": W("retournée Maman"), "kind": "creak"}])
shot(W("Maman n'était plus"), set=ph(PORTE(0.8), night=True, wall="#7a6a8a"), look="SPOOKY", actors=[A("moi", [0, -2.2], face="scared")], cam=PCAM, sfx=[{"w": W("Papi non plus"), "kind": "heartbeat"}])
shot(W("Et derrière moi"), set=ph(PORTE(0.8), night=True, wall="#7a6a8a"), look="SPOOKY", actors=[A("moi", [0, -2.2], face="shocked"), A("inconnu", [0.16, -2.85], face="smile")], cam=PCAM, sfx=[{"w": W("Et derrière moi"), "kind": "sting"}])
shot(W("la main posée"), set=ph(PORTE(0.8), night=True, wall="#7a6a8a"), look="SPOOKY", actors=[A("moi", [-0.1, -1.7], face="shocked"), A("inconnu", [0.25, -2.25], face="evil", do="reach", yaw=-15)], cam=PCAM)
shot(W("J'ai voulu reculer"), set=SAL, look="DARK", actors=[A("moi", [0, -1.8], face="scared", do="shiver")], cam={"size": "medium", "on": "moi", "yaw": 0, "move": "push_in"}, sfx=[{"w": W("je ne pouvais pas"), "kind": "heartbeat"}])
shot(W("Parce que sur mon"), set=SAL, look="DARK", actors=[A("moi", [0, -1.8], face="shocked")], cam={"size": "close", "on": "moi", "yaw": 0, "move": "push_in"})
shot(W("il y avait une main"), set=SAL, look="DARK", actors=[A("moi", [0, -1.7], face="shocked"), A("inconnu", [0.3, -2.35], face="evil", do="reach", yaw=-15)], cam={"from": [0, 1.7, 0.6], "to": [0.05, 1.45, -1.9], "fov": 42, "end": {"from": [0, 1.65, 0.2], "to": [0.08, 1.5, -1.9]}}, fx=[{"type": "shake", "w": W("il y avait une main"), "dur": 0.4, "amount": 0.04}], sfx=[{"w": W("il y avait une main"), "kind": "sting"}])
shot(W("Abonne-toi"), set=ph(night=True, wall="#7a6a8a"), look="SPOOKY", actors=[A("inconnu", [0, -2.1], face="smile", events=[{"t": 0.8, "do": "wave", "face": "evil"}])], cam=PCAM, fx=[{"type": "title", "w": W("Abonne-toi"), "text": "PARTIE 2 ?", "y": 0.12, "size": 130}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
save("Ici, les photos bougent la nuit 📸 (Partie 1)", S, sorted({a["who"] for s in S for a in s.get("actors", [])}), ["photos", "photo", "Maman", "Papi", "Léa", "porte", "revenir", "homme", "main", "mur", "Abonne-toi", "jamais"], {"level": 0.3})
