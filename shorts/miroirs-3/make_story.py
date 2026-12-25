import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["enf1"] = {"skin": "#c68a5a", "shirt": "#d8a83a", "pants": "#33415c", "hair": {"style": "curly", "color": "#1a1a1a"}, "kid": True}
CAST["enf2"] = {"skin": "#f7d8b8", "shirt": "#7ab05a", "shirt_detail": "stripes", "pants": "#4a3a5a", "hair": {"style": "bob", "color": "#d8a040"}, "kid": True}
CAST["enf3"] = {"skin": "#8d5a3a", "shirt": "#b04a7a", "pants": "#2a2a3a", "hair": {"style": "ponytail", "color": "#1a1010"}, "kid": True}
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
CAST["moi_fete"] = dict(CAST["moi"], hat={"type": "party", "color": "#ff5aa8"})
CAST["moi_pale"] = dict(CAST["moi_fete"], skin="#c8dcf0", shirt="#8ac0d8", hands="#a8d8ff", pants="#8a9ac0")
CAST["moi_verre"] = dict(CAST["moi_fete"], skin="#a8d8ff", shirt="#a8d8ff", hands="#d8f0ff", pants="#a8d8ff", hair={"style": "spiky", "color": "#8ab8e0"}, hat={"type": "party", "color": "#c8e8ff"})
CAST["soeur"] = {"skin": "#f7d8b8", "shirt": "#7a5aa8", "shirt_detail": "collar", "dress": "#7a5aa8", "hair": {"style": "bun", "color": "#a8622a"}, "kid": True}
CAST["lea_lun"] = dict(CAST["lea"], glasses=True)
BL = {"type": "tint", "color": "rgba(120,170,255,0.18)"}
CAV = CAVE(dict(type="crate", at=[-2.0, -3.2]), dict(type="barrel", at=[2.0, -3.4]), dict(type="crate", at=[2.4, -2.2]))
OEIL = dict(type="room", style="cave", furnish=False, night=True, pieces=pframe(wood="#0c0c12", mat="#1c1c28"))
def vitre(*p, wall="#5a6a9a", **k): return dict(type="room", style="home", furnish=False, night=True, wall=wall, pieces=pframe(**GLACE) + list(p), **k)
HM = room("hall", night=True, pieces=CAND)
HMIR = room("hall", night=True, pieces=mirror() + [q for x in (-3.2, 3.2) for q in mirror(x, big=False)] + CAND)
VERRES = [q for sx in (-1, 1) for q in (B(sx * 0.27, -1.2, 0.46, 0.4, 0.05, 1.2, "#4a3a6a"), B(sx * 0.27, -1.165, 0.36, 0.3, 0.03, 1.25, "#c8ecff", glow=0.4))] + [B(0, -1.2, 0.14, 0.06, 0.05, 1.4, "#4a3a6a")]
CHAP = [B(0, -1.6, 0.72, 0.05, 0.68, 0.02, "#1a1a22"), B(0, -1.6, 0.48, 0.42, 0.46, 0.06, "#1a1a22"), B(0, -1.6, 0.5, 0.08, 0.48, 0.1, "#b8323f")]
shot(0, OEIL, "INDOOR_COOL", [A("maire", [0, -2.0], face="evil")], PCAM, [BL, HOOK("IL EST LÀ", 140, 0.12)], [N("sting", gain=0.6)])
shot("Et le maire est", CAV, "DARK", [A("lea", [0, -2.0], face="amazed")], C("extreme", "lea", yaw=0, angle="straight"), [], [N("heartbeat", "les yeux")])
shot("Parce que les yeux", OEIL, "INDOOR_COOL", [A("moi_fete", [-0.1, -2.1], face="shocked"), A("maire", [0.24, -2.9], face="evil")], PCAM, [BL], [N("tick", "des miroirs")])
shot("Mes mains sont", CAV, "INDOOR_COOL", [A("moi_pale", [0, -2.0], do="hold", face="scared")], C("medium", "moi_pale", yaw=0), [F("sparkles", on="moi_pale")], [N("magic", "froides")])
shot("Puis transparentes", CAV, "INDOOR_COOL", [A("moi_verre", [0, -2.0], do="scared", face="shocked", events=[{"t": 1.0, "hide": True}])], C("medium", "moi_verre", yaw=0), [F("sparkles", on="moi_verre")], [N("magic", "transparentes")])
shot("Et je me suis", vitre(), "INDOOR_COOL", [A("moi_fete", [0, -1.9], do="knock", face="scared")], PCAM, [BL], [N("thud", "de la vitre")])
shot("Dans l'armoire", ARM, "INDOOR_COOL", [], X([-0.5, 2.0, 0.6], [0, 1.7, -4.0], [0.3, 1.9, -0.8]), [F("sparkles")], [N("creak", "l'armoire")])
shot("Dix ans tout neufs", ARM, "SPOOKY", [A("maire", [0, -2.0], do="laugh", face="evil", talk=True)], C("medium", "maire", yaw=0, angle="low"), [], [N("sting", "pour un siècle")])
shot("Dans le miroir d'à", vitre(wall="#7a5a9a"), "INDOOR_COOL", [A("soeur", [0, -1.9], face="sad", talk=True)], PCAM, [BL], [N("tick", "une petite fille")])
shot("Moi je tape depuis", vitre(wall="#7a5a9a"), "INDOOR_COOL", [A("soeur", [0, -1.75], do="knock", face="cry", talk=True)], PCAM, [BL, T("60 ANS", "soixante ans", size=150)], [N("thud", "soixante ans")])
shot("Alors j'ai réfléchi", vitre(), "INDOOR_COOL", [A("moi_fete", [0, -1.9], do="think", face="determined")], PCAM, [BL], [N("tick", "réfléchi")])
shot("Dans cette mairie", HMIR, "INDOOR_COOL", [A("maire", [-1.6, -1.6], to=[1.6, -1.6], speed=1.0, face="smug")], C("wide", [0, -2.2], yaw=0, dist=0.75), [], [N("chime", "partout")])
shot("Mais il ne se", HMIR, "DARK", [A("maire", [0, -2.4], do="idle", face="worried", look=-1)], C("close", "maire", yaw=0), [], [N("boing", "Pourquoi")])
shot("Parce que les miroirs", HALL_M, "INDOOR_COOL", [A("maire", [0.4, -2.8], yaw=170, face="neutral")], X([-0.7, 1.8, 2.0], [0.1, 1.75, -4.0], [-0.5, 1.8, 1.0], fov=50), [F("sparkles")], [N("ding", "montrent demain")])
shot("Et lui il n'a", HM, "DARK", [A("maire", [0, -2.0], face="sad")], C("medium", "maire", yaw=0), [T("DEMAIN : 0", "pas de demain", size=125)], [N("thud", "pas de demain")])
shot("Dehors Léa arrivait", HM, "NIGHT", [A("lea", [-2.4, -1.4], to=[0.2, -1.4], speed=4.2, face="determined", then="look_around")], C("full", [0, -1.4], yaw=0, dist=1.1), [], [N("tick", "Léa arrivait")])
shot("J'ai soufflé", vitre(), "INDOOR_COOL", [A("moi_fete", [0, -1.75], do="reach", face="determined")], PCAM, [BL, F("dust")], [N("pop", "sur la vitre")])
shot("Et avec mon doigt", vitre(TXT("LES", 0, 0.72, 1.5, 0.2, 0.075, "#ffffff", "#2a4a88"), TXT("LUNETTES", 0, 0.72, 1.435, 0.27, 0.07, "#ffffff", "#2a4a88")), "INDOOR_COOL", [A("moi_fete", [0, -3.3], do="idle", face="determined")], PCAM, [BL], [N("ding", "Les lunettes")])
shot("Léa a compris", HM, "INDOOR_WARM", [A("lea", [0, -1.6], do="point_up", face="amazed")], C("close", "lea", yaw=0), [], [N("chime", "a compris")])
shot("Elle a sorti", R("home", *VERRES, bare=True, night=True, wall="#8a6ab0"), "INDOOR_COOL", [], X([0.4, 1.7, 1.9], [0, 1.36, -1.2], [0.1, 1.5, 1.3], fov=42), [F("sparkles")], [N("ding", "Mamie Rose")])
shot("Et elle les a", HM, "INDOOR_WARM", [A("lea_lun", [0, -1.6], do="hands_hips", face="determined")], C("medium", "lea_lun", yaw=0, angle="low"), [], [N("pop", "sur son nez")])
shot("Monsieur le maire", HM, "INDOOR_COOL", [A("lea_lun", [-0.55, -1.2], face_to="maire", do="point", face="determined", talk=True), A("maire", [0.6, -2.4], yaw=160)], X([-0.3, 1.7, 2.0], [0.05, 1.35, -1.8], [-0.2, 1.65, 1.5], fov=48), [], [N("boing", "Regardez-moi")])
shot("Il s'est retourné", HM, "INDOOR_COOL", [A("maire", [0, -2.0], face="smug", events=[E("dans les yeux", face="surprised")])], C("close", "maire", yaw=0), [], [N("heartbeat", "dans les yeux")])
shot("Et dans les lunettes", HM, "DARK", [A("lea_lun", [0, -1.6], face="determined")], C("extreme", "lea_lun", yaw=0, angle="straight"), [T("PERSONNE", "personne", size=140)], [N("sting", "personne")])
R1 = W("Non", W("il n'y avait personne"))
shot(R1, HM, "SPOOKY", [A("maire", [0, -2.0], do="scared", face="shocked", talk=True, events=[E("Et son chapeau", hide=True)])], C("medium", "maire", yaw=0), [F("sparkles", on="maire")], [N("magic", "Et son chapeau")])
shot("est tombé par terre", room("hall", night=True, pieces=CHAP + CAND), "INDOOR_COOL", [], X([0.8, 1.6, 0.8], [0, 0.25, -1.6], [0.4, 1.1, -0.1]), [], [N("thud", "par terre"), N("tick", "Vide")])
shot("Alors tous les miroirs", ARM, "DREAM", [], X([0, 1.9, 0.4], [0, 1.7, -4.0], [0, 1.8, -0.6]), [F("flash", "se sont ouverts", dur=0.4), F("sparkles")], [N("magic", "se sont ouverts")])
shot("Et tous les enfants", HM, "GOLDEN", [A("enf1", [-1.0, -2.2], do="cheer", face="happy"), A("enf2", [1.0, -2.2], do="jump", face="laugh"), A("enf3", [0.5, -2.9], do="cheer", face="happy"), A("moi_fete", [-0.3, -1.4], do="cheer", face="laugh")], C("medium", [0, -1.9], yaw=0, dist=1.6), [F("confetti")], [N("chime", "sont sortis")])
shot("La petite fille a", dict(type="street"), "GOLDEN", [A("soeur", [-2.4, 0], to=[-0.5, 0], speed=3.4, do="run", face="happy", then="reach"), A("mamie", [0.55, -0.1], yaw=-60, face="cry", do="reach")], C("full", [0, 0], yaw=0, dist=1.05), [], [N("heartbeat", "Mamie Rose")])
shot("Tu as vieilli", dict(type="street"), "GOLDEN", [A("soeur", [-0.42, 0.1], yaw=40, face="smile", talk=True), A("mamie", [0.45, -0.2], yaw=-35, face="cry")], C("medium", [0, 0], yaw=0, dist=1.3), [F("hearts")], [N("chime", "petite sœur")])
shot("Depuis les miroirs", dict(type="room", style="home", furnish=False, wall="#e8d8a8", pieces=pframe()), "MORNING", [A("moi", [0, -1.9], do="wave", face="happy")], PCAM, [], [N("ding", "aujourd'hui")])
shot("Et ce matin dans", dict(type="room", style="home", furnish=False, wall="#e8d8a8", pieces=pframe()), "MORNING", [A("moi", [0, -1.7], face="smile")], PCAM, [], [N("pop", "juste moi")])
shot("Avec dix ans", dict(type="street"), "DAY_SUN", [A("moi_fete", [-0.4, 0], do="cheer", face="laugh"), A("lea", [0.45, -0.1], do="cheer", face="happy")], C("medium", [0, 0], yaw=0, dist=1.3), [F("confetti")], [N("chime", "mes lendemains")])
shot("Abonne-toi", dict(type="street"), "GOLDEN", [A("moi_fete", [-0.4, 0], do="wave", face="happy"), A("lea", [0.45, -0.1], do="wave", face="happy")], C("medium", [0, 0], yaw=0, dist=1.3), [T("FIN", "Abonne-toi", size=150)], [N("pop", "Abonne-toi")])
end("Ici, les miroirs montrent demain 🪞 (Partie 3)", ["miroirs", "demain", "maire", "yeux", "froides", "transparentes", "vitre", "siècle", "soixante", "jamais", "Pourquoi", "lunettes", "Regardez-moi", "personne", "Vide", "ouverts", "sœur", "aujourd'hui", "moi", "lendemains", "Abonne-toi"])
