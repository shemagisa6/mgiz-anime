import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
def tel(x, z, y, c="#c8232c", s=1.0, up=False):
    b = lambda dx, dy, w, h, d, col, dz=0: B(x + dx * s, z + dz * s, w * s, h * s, d * s, y + dy * s, col)
    k = 0.16 if up else 0
    return [b(0, 0, 0.6, 0.16, 0.44, c), b(0, 0.16, 0.42, 0.14, 0.32, c), b(0, 0.15, 0.24, 0.12, 0.04, "#f4f0e6", 0.2), b(0, 0.36 + k, 0.66, 0.08, 0.12, c), b(-0.28, 0.29 + k, 0.16, 0.12, 0.17, c), b(0.28, 0.29 + k, 0.16, 0.12, 0.17, c)]
TAB = [P("table", 0, -2.6, w=1.5, d=0.9)]
def salon(*p, night=False, wall=None, col="#c8232c", **k): return R("home", *TAB, *tel(0, -2.6, 0.96, col), *p, night=night, **({"wall": wall} if wall else {}), **k)
HERE = {"type": "phone"}
def pend(t): return [B(0, -4.4, 1.9, 0.95, 0.12, 2.3, "#2a2a32"), B(0, -4.33, 1.7, 0.75, 0.04, 2.4, "#101014"), TXT(t, 0, -4.29, 2.77, 1.4, 0.5, "#6ae0ff")]
SPLIT = lambda who, a, b, wall: (R("home", B(0, -1.9, 0.08, 4.4, 3.0, 0, "#f4f0e6"), bare=True, wall=wall, window_x=4.6), [A(who, [-0.62, -2.0], yaw=20, do="talk", holds=HERE, talk=True, **a), A(who + "_hier", [0.62, -2.0], yaw=-20, holds=HERE, **b)])
for k in ("boulanger", "mamie", "lea", "moi"): CAST[k + "_hier"] = dict(CAST[k])
CAST["mamie_hier"].update(shirt="#4a7a8a", dress="#4a7a8a"); CAST["lea_hier"].update(shirt="#e8a83a"); CAST["moi_hier"].update(shirt="#7a8ab0")
CAST["boulanger_hier"].update(shirt="#e8d8b8")
D2 = [TXT("AUJOURD'HUI", -0.62, -1.2, 2.35, 1.0, 0.2, "#ffd84a"), TXT("HIER", 0.62, -1.2, 2.35, 0.8, 0.2, "#9ad8ff")]
def duo(who, a, b, wall="#e9d8b4"):
    st, ac = SPLIT(who, a, b, wall); st = dict(st, pieces=st["pieces"] + D2); return st, ac
DC = X([0, 1.6, 2.5], [0, 1.4, -2.0], [0, 1.6, 2.0])
shot(0, salon(night=True), "DARK", [A("moi", [0, -3.35], face="shocked", events=[{"t": 1.3, "do": "scared"}])], X([0, 1.7, 0.7], [0, 1.35, -3.2], [0, 1.65, 0.1]), [HOOK("NE RÉPONDS PAS", 120)], [N("bell", gain=0.6)])
st, ac = duo("moi", dict(face="smile"), dict(face="surprised"))
shot("Tu fais ton numéro", st, "MORNING", ac, DC, [], [N("click", "ton numéro"), N("ding", "toi qui réponds")])
st, ac = duo("boulanger", dict(face="worried", events=[E("N'oublie pas", face="angry")]), dict(face="embarrassed"), "#f0dcb0")
shot("Le boulanger s'appelle", st, "INDOOR_WARM", ac, X([0, 1.75, 2.9], [0, 1.6, -2.0], [0, 1.75, 2.4]), [], [N("ding", "s'appelle"), N("pop", "le sel")])
st, ac = duo("mamie", dict(face="happy"), dict(face="shocked"), "#d8c0e0")
shot("Mamie Rose s'appelle", st, "INDOOR_WARM", ac, DC, [], [N("pop", "la fin")])
st, ac = duo("mamie", dict(face="angry"), dict(face="angry", do="point"), "#d8c0e0")
shot("Et après elle", st, "INDOOR_COOL", ac, X([0, 1.6, 1.9], [0, 1.5, -2.0], [0, 1.6, 1.4]), [F("shake", "se dispute", dur=0.4, amount=0.03)], [N("boing", "se dispute")])
st, ac = duo("lea", dict(face="smug", events=[E("les réponses", face="wink")]), dict(face="amazed"), "#cfe0d0")
shot("Et Léa s'appelle", st, "MORNING", ac, X([0, 1.35, 2.1], [0, 1.2, -2.0], [0, 1.35, 1.6]), [], [N("chime", "les réponses")])
shot("Moi chaque soir", salon(*pend("20:00"), night=True), "INDOOR_WARM", [A("moi", [0.95, -2.3], yaw=-55, face="smile", events=[E("mon téléphone sonne", do="reach")])], X([0.4, 1.9, 2.4], [0.1, 1.6, -3.2], [0.3, 1.9, 1.8], fov=46), [], [N("bell", "mon téléphone sonne")])
shot("C'est moi demain", R("home", night=True), "INDOOR_WARM", [A("moi", [0, -1.8], do="talk", holds=HERE, face="smile")], C("medium", "moi", yaw=0), [], [N("ding", "demain")])
shot("Tout va bien Bonne nuit", R("home", wall="#8ab0d8"), "DREAM", [A("moi", [0, -1.8], do="talk", holds=HERE, face="happy", talk=True)], C("close", "moi", yaw=0), [F("tint", color="rgba(120,190,255,0.18)"), T("DEMAIN", "Tout va bien", size=120, color="#b8e4ff")])
shot("Mais hier soir", salon(*pend("20:00"), night=True), "INDOOR_COOL", [A("moi", [0.95, -2.3], yaw=-55, face="worried")], X([0.4, 1.9, 2.4], [0.1, 1.6, -3.2], [0.3, 1.9, 1.8], fov=46), [], [N("thud", "il n'a pas sonné")])
shot("Huit heures dix", salon(*pend("20:10"), night=True), "INDOOR_COOL", [], X([0.4, 1.9, 0.6], [0, 1.9, -3.8], [0.2, 1.9, 0.2], fov=46), [], [N("tick", "Huit heures dix")])
shot("Neuf heures Toujours", salon(*pend("21:00"), night=True), "DARK", [], X([0.2, 1.9, 0.2], [0, 1.9, -3.8], [0.1, 1.9, -0.2], fov=46), [], [N("tick", "Neuf heures")])
shot("Si je ne m'appelle", R("home", night=True), "DARK", [A("moi", [0, -1.8], do="think", face="scared")], C("close", "moi", yaw=0), [], [N("sting", "je ne peux pas")])
shot("J'ai couru chez Léa", SET("street"), "NIGHT", [A("moi", [-2.6, 0.4], to=[2.6, 0.4], speed=4.2, do="run", face="scared")], C("full", "moi", move="creep"))
shot("Son téléphone non plus", R("home", *TAB, *tel(0, -2.6, 0.96, "#e8508a"), night=True, wall="#e8b8c8"), "INDOOR_COOL", [A("lea", [-0.75, -3.0], yaw=35, do="headshake", face="scared"), A("moi", [0.8, -2.9], yaw=-30, face="worried")], X([0, 1.8, 1.3], [0, 1.1, -2.8], [0, 1.7, 0.7]), [], [N("thud", "n'avait pas sonné")])
shot("Celui du boulanger", R("bakery", night=True), "INDOOR_COOL", [A("boulanger", [0, -1.6], do="hold", holds=HERE, face="worried")], C("medium", "boulanger", yaw=0))
shot("Dans toute la ville", SET("square", fountain=False), "NIGHT", [], C("wide", [0, -1.0], yaw=0, dist=0.9), [], [N("sting", "ne répondait plus")], crowd=CROWD(12, (0, -1.4), 6, 2.4, ("hold", "shrug", "look_around"), ("worried", "scared")))
shot("À minuit enfin", salon(*pend("00:00"), night=True), "SPOOKY", [], X([0.5, 1.7, 0.4], [0, 1.6, -3.2], [0.3, 1.6, -0.4], fov=48), [F("shake", "a sonné", dur=0.5, amount=0.03)], [N("bell", "a sonné")])
shot("J'ai décroché", R("home", night=True), "DARK", [A("moi", [0, -1.8], do="talk", holds=HERE, face="worried")], C("medium", "moi", yaw=0), [], [N("click", "J'ai décroché")])
shot("J'entendais juste", R("home", night=True), "DARK", [A("moi", [0, -1.8], do="talk", holds=HERE, face="scared")], C("extreme", "moi", yaw=0, angle="straight"), [], [N("heartbeat", "une respiration")])
shot("Écoute-moi bien", R("home", night=True, wall="#5a7ab0"), "SPOOKY", [A("moi", [0, -1.8], do="talk", holds=HERE, face="scared", talk=True)], C("close", "moi", yaw=0), [F("tint", color="rgba(80,150,255,0.25)"), T("DEMAIN", "Écoute-moi bien", size=120, color="#b8e4ff")])
PO = R("home", door(0, color="#8a5a3a"), night=True, window_x=4.6)
shot("Demain matin Maman", PO, "SPOOKY", [], X([0.6, 1.7, 0.4], [0, 1.3, -4.3], [0.3, 1.6, -0.8]), [T("N'OUVRE PAS", "N'ouvre pas", size=130)], [N("thud", "frapper"), N("sting", "N'ouvre pas")])
shot("Parce que ce n'est", R("home", night=True, wall="#5a7ab0"), "SPOOKY", [A("moi", [0, -1.8], do="talk", holds=HERE, face="shocked", talk=True)], C("extreme", "moi", yaw=0, angle="straight"), [F("tint", color="rgba(80,150,255,0.25)"), F("flash", "Et ça a coupé", dur=0.2)], [N("click", "ça a coupé")])
shot("Je n'ai pas dormi", R("home", P("bed", 0, -3.0), night=True, bare=True, wall="#8a9ac0"), "INDOOR_COOL", [A("moi", [0, -2.9], y=0.62, do="sit", face="scared")], X([-0.4, 1.9, 0.4], [0, 1.4, -2.8], [-0.2, 1.85, -0.2]))
PJ = R("home", door(0, color="#8a5a3a"), window_x=2.6)
shot("Et là trois petits", PJ, "MORNING", [A("moi", [0, -1.6], yaw=180)], X([0.7, 1.7, 1.6], [0, 1.2, -4.0], [0.5, 1.6, 0.8]), [F("shake", "trois petits coups", dur=0.5, amount=0.03)], [N("thud", W("Et là trois") + 2), N("thud", W("Et là trois") + 3), N("thud", W("Et là trois") + 4)])
shot("Mon chéri C'est Maman", R("hall", wall="#5a4a4a"), "SPOOKY", [A("maman", [0, -1.9], do="knock", face="smile", talk=True)], C("medium", "maman", yaw=0), [], [N("heartbeat", "C'est Maman"), N("sting", "Ouvre")])
shot("Abonne-toi", PJ, "DARK", [A("moi", [0, -2.4], do="scared", face="shocked")], C("close", "moi", yaw=0), [T("PARTIE 2 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, les téléphones appellent hier 📞 (Partie 1)", ["téléphones", "téléphone", "hier", "demain", "Demain", "sonné", "minuit", "voix", "Maman", "N'ouvre", "coupé", "Ouvre", "Abonne-toi"])
