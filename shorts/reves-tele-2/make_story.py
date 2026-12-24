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
shot(0, dream(*LIT), "NIGHT", DEUX[:1] + [dict(DEUX[1], events=[{"t": 1.0, "face": "evil"}])], X([0.2, 2.5, -0.6], [0, 0.85, -3.1], [0.15, 2.3, -1.2], fov=44), [HOOK("QUI EST-CE ?", 130)], [N("sting", gain=0.6)])
shot("Et ce matin dans", dict(type="square", fountain=False, clocktower=False, pieces=[tv([0, -6], w=5.6, h=4.0, y=1.4, screen="#8ab0ff", text="7 H 00")]), "MORNING", [], X([2.0, 3.6, 5.6], [0, 2.4, -5], [0.4, 3.0, 4.0], fov=46), [], [N("bell", "toute la ville", gain=0.6)], crowd=CROWD(16, (0, -1.6), 8, 3.4, ("point", "idle", "scared"), ("shocked", "surprised"), yaw=180))
shot("Avec le même visage", dream(*LIT, *frame()), "NIGHT", DEUX, TVC, [], [N("heartbeat", "le même visage")])
shot("Maman c'est qui", salon("#8ab0ff"), "INDOOR_COOL", [A("moi", [0, -1.2], do="point", face="scared", talk=True)], C("medium", "moi", yaw=0))
shot("Elle a touché", salon("#8ab0ff"), "INDOOR_COOL", [A("maman", [0, -1.3], do="hold", face="sad")], C("medium", "maman", yaw=0), [], [N("ding", "bague rouge")])
shot("C'est ton frère", salon("#8ab0ff"), "DARK", [A("maman", [0, -1.3], face="cry", talk=True)], C("close", "maman", yaw=0), [], [N("sting", "ton frère")])
shot("Une nuit mon frère", REVE, "DREAM", [A("double", [0, -0.6], do="dance", face="happy")], C("full", "double", yaw=0, move="orbit_left"), [RV, F("sparkles"), F("confetti")], [N("magic", "un rêve si beau")])
shot("Le matin son lit", dream(*LIT), "MORNING", VIDE + [A("maman_nuit", [1.35, -2.6], yaw=-90, face="shocked")], X([-0.4, 2.3, 0.7], [0.2, 0.9, -2.9], [-0.2, 2.2, -0.1]), [], [N("thud", "était vide")])
shot("Il était resté", REVE, "DREAM", [A("double", [0, -1.35], y=0.12, do="sit", face="neutral")], C("full", "double", yaw=0), [RV, F("sparkles")], [N("heartbeat", "resté dedans")])
shot("Et moi pourquoi", salon("#8ab0ff"), "INDOOR_COOL", [A("moi", [0, -1.2], do="talk", face="sad", talk=True)], C("close", "moi", yaw=0))
shot("Parce que tu lui", salon("#8ab0ff"), "INDOOR_WARM", [A("maman", [0.5, -1.4], yaw=-30, do="talk", face="sad", talk=True), A("moi", [-0.5, -1.2], yaw=35, face="surprised")], C("medium", [0, -1.3], yaw=0, dist=1.4), [], [N("chime", "de la place")])
shot("Alors j'ai regardé", salon("#ffb0e0"), "INDOOR_COOL", [A("moi", [0, -0.8], face="determined")], C("close", "moi", yaw=0), [], [N("tick", "autrement")])
shot("Dans le rêve du", R("bakery", *frame()), "DREAM", [A("boulanger", [-0.18, -2.4], do="hold", holds="bread", face="love"), A("double", [0.42, -3.2], face="smile")], TVC, [RV], [N("sting", "un garçon en rouge", gain=0.7)])
shot("Dans celui de Mamie", dict(type="castle", night=True, pieces=frame()), "NIGHT", [A("mamie_reine", [-0.3, -2.6], face="proud"), A("double", [0.35, -2.4], do="hold", holds={"type": "box", "w": 0.34, "h": 0.2, "d": 0.34, "color": "#e8c547"}, face="smile")], TVC, [RV], [N("ding", "la couronne")])
shot("Et dans celui de Léa", R("school", *frame()), "DREAM", [A("lea", [-0.3, -2.9], face="proud"), A("double", [0.32, -3.0], yaw=-50, do="talk", talk=True, face="smug")], TVC, [RV], [N("pop", "soufflait les réponses")])
shot("Il était là depuis", salon("#ffffff"), "DARK", [A("moi", [0, -1.0], do="scared", face="shocked")], C("close", "moi", yaw=0), [], [N("heartbeat", "personne ne l'avait vu")])
shot("Ce soir Maman m'a", R("home", *LIT, night=True, bare=True), "INDOOR_WARM", [A("maman_nuit", [0.5, -1.4], yaw=-30, do="give", holds={"type": "box", "w": 0.12, "h": 0.12, "d": 0.12, "color": "#e0202c", "glow": 0.5}, face="sad"), A("moi", [-0.5, -1.2], yaw=35, do="reach", face="worried")], C("medium", [0, -1.3], yaw=0, dist=1.4), [], [N("ding", W("sa bague", W("Ce soir Maman m'a")))])
shot("Et pour la première", R("home", *LIT, night=True, bare=True), "NIGHT", [A("moi_bague", [0, -2.8], y=0.55, do="sleep", face="sleepy")], X([0.3, 2.4, 0.2], [0, 0.8, -2.9], [0.15, 2.2, -0.8]), [F("sparkles"), F("flash", "j'ai rêvé", dur=0.4)], [N("magic", "j'ai rêvé")])
shot("Il était là assis", REVE, "DREAM", [A("double", [0, -1.35], y=0.12, do="sit", face="smile"), A("moi_bague", [-0.9, 0.4], yaw=150)], X([0.6, 1.7, 3.2], [0, 1.0, -1.2], [0.4, 1.6, 2.4]), [RV, F("sparkles")], [N("chime", "sur un banc")])
shot("Je t'attendais", REVE, "DREAM", [A("double", [0, -1.35], y=0.12, do="sit", face="smile", talk=True)], C("close", "double", yaw=0), [RV], [N("heartbeat", "Je t'attendais")])
shot("Viens on rentre", REVE, "DREAM", [A("moi_bague", [-0.5, -0.4], yaw=40, do="reach", face="happy", talk=True), A("double", [0.5, -0.5], yaw=-35, face="neutral")], C("medium", [0, -0.45], yaw=0, dist=1.35), [RV])
shot("Il a souri", REVE, "DREAM", [A("double", [0, -0.5], do="idle", face="smile", talk=True)], C("medium", "double", yaw=0), [RV], [N("pop", "D'accord")])
shot("Mais un seul", REVE, "SPOOKY", [A("double", [0, -0.5], do="point_up", face="evil", talk=True)], C("close", "double", yaw=0, angle="low"), [T("UN SEUL", "un seul de nous", size=150)], [N("sting", "peut se réveiller")])
shot("À sept heures", salon("#ffffff", "7 H 00"), "MORNING", [A("lea", [-0.6, -1.2], yaw=180), A("mamie", [0.7, -1.4], yaw=180)], X([0.2, 1.9, 2.4], [0, 1.6, -3.4], [0.1, 1.9, 1.6]), [], [N("bell", "À sept heures")])
shot(W("Dans mon lit", W("À sept heures")), R("home", *LIT, bare=True, wall="#b8c8e0"), "MORNING", [A("double", [0, -2.8], y=0.55, do="lie", face="sleepy", events=[E("a ouvert les yeux", face="neutral")])], X([0.1, 2.3, -1.5], [0, 0.85, -3.25], [0.05, 1.9, -2.2], fov=38), [], [N("heartbeat", "a ouvert les yeux")])
shot("Il portait un pull", R("home", *LIT, bare=True, wall="#b8c8e0"), "INDOOR_COOL", [A("double", [0, -1.0], do="idle", face="smile")], C("medium", "double", yaw=0), [F("shake", "un pull rouge", dur=0.3, amount=0.03)], [N("sting", "un pull rouge")])
shot("Abonne-toi", REVE, "SPOOKY", [A("moi_bague", [0, -0.5], do="scared", face="scared")], C("close", "moi_bague", yaw=0), [T("PARTIE 3 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, tes rêves passent à la télé 📺 (Partie 2)", ["rêves", "rêve", "télé", "visage", "bague", "frère", "vide", "dedans", "rouge", "couronne", "rêvé", "seul", "réveiller", "pull", "Abonne-toi"])
