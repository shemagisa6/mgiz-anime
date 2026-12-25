import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["maman"] = dict(CAST["maman"], ring="#e0202c")
CAST["maman_nuit"] = dict(CAST["maman"], shirt="#3a4a7a", shirt2="#5a6aa0")
CAST["moi_bague"] = dict(CAST["moi"], ring="#e0202c")
CAST["mamie_reine"] = dict(CAST["mamie"], hat={"type": "crown"})
CAST["double"] = dict(CAST["moi"], shirt="#c8323a")
def tv(at=(0, -3.6), **k): return dict(type="tv", at=list(at), **k)
SALON = [P("rug", 0, -0.6, w=4, d=2.6), P("shelf", -3.6, -4.2), P("table", 3.6, -3.4, w=1), P("candle", 3.6, -3.4, y_offset=0.96)]
def salon(screen=None, text=None, tw=3.0, **k):
    t = tv(w=tw, h=2.2, y=0.75)
    if screen: t["screen"] = screen
    if text: t["text"] = text
    return R("home", *SALON, t, bare=True, window_x=4.4, **k)
def frame(z=0.95, y=1.3): # l'écran de télé collé à la caméra : on voit le rêve à travers
    c = "#6b4226"; k = "#22222a"
    return [B(0, z, 1.2, 0.5, 0.05, y + 0.235, c), B(0, z, 1.2, 0.5, 0.05, y - 0.735, c), B(-0.36, z, 0.36, 0.6, 0.05, y - 0.3, c), B(0.36, z, 0.36, 0.6, 0.05, y - 0.3, c), B(-0.08, z + 0.03, 0.035, 0.035, 0.02, y - 0.29, "#e8c547"), B(0.08, z + 0.03, 0.035, 0.035, 0.02, y - 0.29, "#e8c547"),
            B(0, z - 0.03, 0.42, 0.02, 0.02, y + 0.22, k), B(0, z - 0.03, 0.42, 0.02, 0.02, y - 0.25, k)]
TVC = {"from": [0, 1.3, 2.0], "to": [0, 1.0, -3.0], "fov": 40, "end": {"from": [0, 1.3, 1.85], "to": [0, 1.0, -3.0], "fov": 40}}
LIT = [P("bed", 0, -2.8), P("table", 1.5, -3.6, w=0.7), P("lamp_hand", 1.5, -3.6, y_offset=1.15), P("shelf", -2.6, -4.2)]
def dream(*p, **k): return R("home", *p, bare=True, night=True, wall="#7a8ac0", **k)
DEUX = [A("moi", [-0.28, -2.8], y=0.55, do="sleep", face="sleepy"), A("double", [0.3, -2.8], y=0.55, do="sleep", face="sleepy")]
VIDE = [A("moi", [-0.28, -2.8], y=0.55, do="sleep", face="sleepy")]
RV = F("tint", color="rgba(255,170,240,0.14)")
REVE = dict(type="sky", pieces=[P("bench", 0, -1.4), P("lamp", -1.6, -1.8), P("flower", 1.3, -0.9), P("flower", 1.7, -1.3, color="#8a6aff"), P("flower", -1.1, -0.7, color="#f7d64a")])
CAST["maman_sb"] = {k: v for k, v in CAST["maman"].items() if k != "ring"}
CAST["moi_roi"] = dict(CAST["moi_bague"], hat={"type": "crown"})
CHJ = R("home", *LIT, bare=True, wall="#e8d8a8")
CUIS = R("home", P("table", 0, -1.2, w=1.5, d=0.8), B(0, -1.1, 0.36, 0.2, 0.36, 0.96, "#3a8ad8"), B(0, -1.1, 0.3, 0.04, 0.3, 1.13, "#f4f0e6"), *[B(-0.08 + 0.08 * i, -1.1 + 0.05 * (i % 2), 0.07, 0.05, 0.07, 1.15, "#e8a83a") for i in range(3)])
TAB = [B(0, -4.2, 3.6, 1.7, 0.08, 1.1, "#6b4226"), B(0, -4.15, 3.4, 1.5, 0.05, 1.2, "#1e4a3a")]
def tableau(t=None): return R("school", *TAB, *([TXT(t, 0, -4.08, 2.42, 2.3, 0.5, "#ffffff")] if t else []), *frame(), bare=True)
PLACE = dict(type="square", fountain=False, clocktower=False, pieces=[tv([0, -6], w=5.6, h=4.0, y=1.4, screen="#1e4a3a", text="JE SUIS LÀ")])
GTV = [P("tv", 0, -2.2, w=2.0, h=1.5, y=0.75, screen="#8ab0ff"), B(0.0, -1.62, 0.26, 0.26, 0.06, 0.56, "#d8202c", glow=0.3)]
NOIR = R("home", bare=True, night=True, wall="#0a0a10", floor="#0a0a10")
shot(0, dream(*LIT, *frame()), "NIGHT", [A("moi_bague", [0, -1.7], do="knock", face="scared")], TVC, [HOOK("COINCÉ !", 150, 0.1)], [N("thud", gain=0.6), N("sting", 3, gain=0.5)])
shot("Et moi je suis", REVE, "DREAM", [A("moi_bague", [0, -0.6], do="look_around", face="worried")], C("medium", "moi_bague", yaw=0), [RV, F("sparkles")], [N("heartbeat", "coincé dedans")])
shot("Dehors mon frère", CHJ, "MORNING", [A("double", [0, -2.8], y=0.55, do="sleep", face="smile")], X([0.2, 2.5, -0.9], [0, 0.85, -3.1], [0.1, 2.3, -1.3], fov=42), [], [N("tick", "Mon lit")])
shot("Mon bol", CUIS, "MORNING", [A("double", [0, -2.0], do="eat", face="happy")], X([0.2, 1.7, 1.2], [0, 1.35, -1.7], [0.1, 1.65, 0.7], fov=46), [], [N("tick", "Mon bol")])
shot("Ma maman", salon(), "INDOOR_WARM", [A("maman_sb", [0.42, -1.7], yaw=-20, do="idle", face="love"), A("double", [-0.42, -1.2], yaw=15, face="smile")], C("medium", [0, -1.3], yaw=0, dist=1.35), [], [N("heartbeat", "personne n'a rien vu")])
shot("Alors j'ai couru", REVE, "DREAM", [A("moi_bague", [-2.2, -0.2], to=[2.2, -0.2], speed=3.4, do="run", face="determined")], C("full", "moi_bague", yaw=0, dist=1.1), [RV, F("sparkles")], [N("pop", "de rêve en rêve")])
shot("Dans celui du boulanger", R("bakery", *frame()), "DREAM", [A("boulanger", [0.25, -2.6], yaw=-20, do="dance", face="love"), A("moi_bague", [-0.28, -2.1], yaw=15, do="cheer", face="scared", talk=True)], TVC, [RV], [N("tick", "j'ai crié")])
shot("Il m'a donné une", R("bakery"), "DREAM", [A("boulanger", [0.5, -1.7], face_to="moi_bague", do="give", holds={"type": "box", "w": 0.12, "h": 0.12, "d": 0.7, "color": "#d8904a"}, face="happy"), A("moi_bague", [-0.5, -1.5], yaw=25, face="confused")], C("medium", [0, -1.6], yaw=0, dist=1.35), [RV], [N("boing", "une baguette")])
shot("Dans celui de Mamie", dict(type="castle", night=True, pieces=frame()), "NIGHT", [A("mamie_reine", [0.28, -2.6], yaw=-20, face="proud"), A("moi_bague", [-0.28, -2.2], do="jump", face="scared")], TVC, [RV], [N("tick", "les bras")])
shot("Elle m'a donné sa", dict(type="castle", night=True), "GOLDEN", [A("moi_roi", [0, 0], do="shrug", face="confused")], C("medium", "moi_roi", yaw=0), [RV, F("sparkles", on="moi_roi")], [N("boing", "sa couronne")])
shot("Et dans celui de Léa", tableau(), "DREAM", [A("moi_roi", [0, -2.6], yaw=160, do="point_up", face="determined")], TVC, [RV], [N("ding", "un tableau")])
shot("Alors j'ai écrit", tableau("JE SUIS LÀ"), "DREAM", [A("moi_roi", [-0.55, -2.4], yaw=20, do="idle", face="determined")], TVC, [RV], [N("sting", "Je suis là", gain=0.7)])
shot("Le lendemain", PLACE, "MORNING", [], X([2.0, 3.6, 5.6], [0, 2.4, -5], [0.4, 3.0, 4.0], fov=46), [], [N("bell", "à sept heures", gain=0.6)], crowd=CROWD(16, (0, -1.6), 8, 3.4, ("point", "idle", "scared"), ("shocked", "surprised"), yaw=180))
shot("Léa a couru", dict(type="street"), "MORNING", [A("lea", [-2.4, 0.2], to=[2.4, 0.2], speed=3.8, do="run", face="determined")], C("full", "lea", yaw=0, dist=1.1), [F("dust", on="lea")], [N("tick", "chez nous")])
shot("Elle a regardé", salon(), "INDOOR_COOL", [A("lea", [-0.55, -1.3], face_to="double", face="determined"), A("double", [0.55, -1.5], face_to="lea", face="surprised")], C("medium", [0, -1.4], yaw=0, dist=1.35), [], [N("tick", "mon frère")])
shot("Toi tu n'es", salon(), "INDOOR_COOL", [A("lea", [0, -1.3], do="point", face="angry", talk=True)], C("close", "lea", yaw=0), [], [N("sting", "tu n'es pas lui")])
shot("Il a baissé", salon(), "INDOOR_COOL", [A("double", [0, -1.4], do="sad", face="cry")], C("medium", "double", yaw=0), [], [N("heartbeat", "Il pleurait")])
shot("Dix ans dans", salon(), "DARK", [A("double", [0, -1.4], do="talk", face="cry", talk=True)], C("close", "double", yaw=0), [], [N("chime", "une maman")])
shot("Maman n'a pas crié", salon(), "INDOOR_WARM", [A("maman_sb", [0.26, -1.55], yaw=-40, do="reach", face="cry"), A("double", [-0.26, -1.25], yaw=130, do="reach", face="sad")], C("medium", [0, -1.4], yaw=0, dist=1.25), [F("hearts")], [N("chime", "dans ses bras")])
shot("Mais un seul", salon(), "INDOOR_COOL", [A("double", [0, -1.3], do="talk", face="sad", talk=True)], C("close", "double", yaw=0), [T("UN SEUL", "un seul de nous", size=150)], [N("thud", "la règle")])
shot("Maman a regardé", salon("#8ab0ff"), "INDOOR_COOL", [A("maman_sb", [0, -1.2], do="think", face="determined")], C("medium", "maman_sb", yaw=0), [], [N("tick", "la télé")])
shot("Il y a une autre", salon("#8ab0ff"), "DARK", [], X([0.5, 1.9, 1.0], [0, 1.7, -3.6], [0.2, 1.8, -0.4], fov=46), [T("JAMAIS", "jamais éteindre", size=150)], [N("thud", "jamais éteindre")])
shot("Et si on l'éteint", salon("#8ab0ff"), "INDOOR_COOL", [A("double", [0, -1.2], do="talk", face="scared", talk=True)], C("medium", "double", yaw=0))
shot("Je ne sais pas", salon("#8ab0ff"), "INDOOR_COOL", [A("maman_sb", [0, -1.2], do="talk", face="determined", talk=True)], C("close", "maman_sb", yaw=0), [], [N("heartbeat", "jamais essayé")])
shot("Elle a posé son doigt", R("home", *GTV, bare=True, night=True), "DARK", [A("maman_sb", [-0.72, -1.5], yaw=70, do="reach", face="determined")], X([0.4, 1.5, 2.0], [-0.12, 0.85, -1.9], [0.2, 1.35, 1.4], [-0.05, 0.75, -1.9], fov=48), [], [N("click", "elle a appuyé")])
shot("Tout est devenu", NOIR, "DARK", [], X([0, 1.6, 2.0], [0, 1.5, -3], [0, 1.6, 1.8]), [F("tint", color="rgba(0,0,0,0.92)"), T("…", "Trois secondes", size=200, y=0.4)], [N("thud", "noir"), N("tick", "Trois"), N("tick", "secondes")])
shot("Et quand la lumière", salon(), "MORNING", [A("moi_roi", [0, -1.4], do="sit", face="surprised")], C("full", "moi_roi", yaw=0, dist=0.95), [F("flash", dur=0.5), F("sparkles")], [N("magic", "est revenue")])
shot("Avec une couronne", salon(), "MORNING", [A("moi_roi", [0, -1.4], do="hold_up", holds={"type": "box", "w": 0.12, "h": 0.7, "d": 0.12, "color": "#d8904a"}, face="laugh")], C("full", "moi_roi", yaw=0, dist=0.95), [F("confetti")], [N("ding", "Et une baguette")])
shot("Depuis la télé reste", R("home", *SALON, tv(w=3.0, h=2.2, y=0.75), P("flower", 0, -3.6, y_offset=2.98), bare=True, window_x=4.4), "GOLDEN", [], X([0.6, 2.2, 1.6], [0, 1.9, -3.6], [0.3, 2.1, 0.4], fov=46), [], [N("chime", "dans les têtes")])
shot("Et le matin dans", CHJ, "MORNING", [A("moi", [-0.4, -1.5], do="laugh", face="laugh", talk=True), A("double", [0.4, -1.5], do="laugh", face="happy")], C("medium", [0, -1.5], yaw=0, dist=1.25), [F("sparkles")], [N("chime", "Tous les deux")])
shot("Abonne-toi", CHJ, "GOLDEN", [A("moi", [-0.4, -1.5], do="wave", face="happy"), A("double", [0.4, -1.5], do="wave", face="happy")], C("medium", [0, -1.5], yaw=0, dist=1.3), [T("FIN", "Abonne-toi", size=150)], [N("pop", "Abonne-toi")])
end("Ici, tes rêves passent à la télé 📺 (Partie 3)", ["rêves", "rêve", "télé", "coincé", "frère", "place", "baguette", "couronne", "là", "message", "pleurait", "maman", "bras", "seul", "règle", "éteindre", "bouton", "noir", "lumière", "têtes", "deux", "Abonne-toi"])
