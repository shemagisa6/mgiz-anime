import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
ME, MD = "#b8bec8", "#8a909c"
def asc(o=0.0, glow=None, x=0, z=-4.25, etage=None): # porte d'ascenseur vue du couloir ; o = ouverture 0..1
    p = [B(x, z, 2.1, 2.7, 0.12, 0, "#5a5f6a"), B(x, z + 0.05, 1.7, 2.4, 0.06, 0, glow or "#1a1a22", **({"glow": 0.6} if glow else {}))]
    w = 0.84 * (1 - o)
    if w > 0.06: p += [B(x + sx * (0.85 - w / 2), z + 0.11, w, 2.4, 0.07, 0, ME if sx < 0 else "#c4cad4") for sx in (-1, 1)]
    p += [B(x, z + 0.08, 0.8, 0.3, 0.05, 2.38, "#101014")] + ([TXT(etage, x, z + 0.14, 2.53, 0.6, 0.24, "#ffb03a")] if etage else [])
    return p + [B(x + 1.3, z, 0.2, 0.34, 0.06, 1.1, MD), B(x + 1.3, z + 0.05, 0.1, 0.1, 0.03, 1.22, "#ffd84a", glow=0.5)]
def couloir(*p, night=True, **k): return dict(type="room", style="hall", furnish=False, wall="#c8b89a", wall_texture="plaster", floor="#8a3a3a", floor_texture="carpet", night=night, window_x=30, pieces=list(p), **k)
def panneau(allume=False, pain=False, z=-1.0, num=True): # le panneau de boutons, en gros plan
    p = [B(0, z, 1.3, 2.0, 0.08, 0.55, ME)]
    for i in range(5):
        x, y = (-0.3 if i % 2 == 0 else 0.3), 0.72 + 0.5 * (i // 2)
        p += [B(x, z + 0.06, 0.38, 0.38, 0.06, y, "#f4f0e6"), TXT(str(i + 1), x, z + 0.11, y + 0.19, 0.3, 0.3, "#ffffff")]
    p += [B(0.3, z + 0.06, 0.38, 0.38, 0.08, 1.72, "#e02028" if allume else "#7a2a30", **({"glow": 0.8} if allume else {}))]
    if pain: p += [B(0.3, z + 0.16, 0.5, 0.26, 0.14, 1.78, "#d8904a"), B(0.3, z + 0.17, 0.42, 0.1, 0.14, 1.98, "#e8a860")]
    return dict(type="room", style="lab", furnish=False, wall=MD, night=True, window_x=30, pieces=p)
PC = X([0.2, 1.65, 2.1], [0, 1.4, -1.0], [0.08, 1.6, 1.7])
PCZ = X([0.35, 1.8, 0.7], [0.25, 1.85, -1.0], [0.3, 1.85, 0.2])
def cabine(*p, col="#9aa0ac", **k): return dict(type="room", style="lab", furnish=False, w=3.6, d=5, h=3.0, wall=col, floor="#5a5a66", ceiling=True, window_x=30, night=True, pieces=[B(0, -1.9, 3.0, 0.1, 0.06, 1.0, "#e8c547"), B(0, -0.8, 1.4, 0.04, 1.0, 2.9, "#fff4d0", glow=0.7), *p], **k)
def etg(t): return [B(0, -1.92, 1.3, 0.6, 0.06, 2.1, "#101014"), TXT(t, 0, -1.87, 2.4, 1.0, 0.5, "#ffb03a")]
CHZ = R("home", P("bed", -2.6, -3.0), P("candle", 1.4, -3.2), night=True, bare=True, wall="#8a9ac0")
TAPIS = B(0, -0.9, 3.0, 0.02, 1.8, 0.005, "#7a3a8c")
def chez(*p, night=False, **k): return R("home", TAPIS, P("table", 0, -2.5, w=1.7, d=0.9), P("chair", -1.5, -2.5, rot=90), P("chair", 1.5, -2.5, rot=-90), *p, bare=True, night=night, **k)
GATO = [B(0, -2.5, 0.62, 0.3, 0.62, 0.96, "#f4d0e0"), B(0, -2.5, 0.64, 0.07, 0.64, 1.22, "#e8508a"), *[q for i in range(5) for q in (B(-0.22 + 0.11 * i, -2.4, 0.035, 0.16, 0.035, 1.28, "#f4f0e6"), B(-0.22 + 0.11 * i, -2.4, 0.04, 0.06, 0.04, 1.44, "#ffb347", glow=1.0))]]
shot(0, couloir(*asc(0.0, etage="?")), "DARK", [A("moi", [0, -2.4], face="shocked", events=[{"t": 1.3, "do": "scared"}])], C("medium", "moi", dist=1.45, yaw=0, angle="straight"), [HOOK("6 BOUTONS ?", 130)], [N("sting", gain=0.6)])
shot("Il n'a pas de numéro", panneau(), "INDOOR_COOL", [], PCZ, [T("INTERDIT", "Et on n'appuie", size=130)], [N("thud", "jamais dessus")])
IMM = dict(type="street", pieces=[B(0, -5.0, 4.6, 8.4, 3, 0, "#c87a5a", texture="brick"), B(0, -5.0, 4.9, 0.3, 3.3, 8.4, "#5a4a4a"), *[B(dx, -3.47, 0.8, 0.9, 0.05, 0.55 + 1.6 * i, "#9ad0f0") for i in range(5) for dx in (-1.4, 0, 1.4)], *[TXT(str(i + 1), -2.0, -3.42, 1.0 + 1.6 * i, 0.4, 0.4, "#ffd84a") for i in range(5)]])
shot("Dans notre immeuble", IMM, "DAY_SUN", [], X([1.6, 1.6, 8.4], [0, 4.0, -4.0], [1.0, 2.2, 7.4], fov=56), [], [N("tick", "cinq étages")])
shot("Et six boutons", panneau(), "INDOOR_COOL", [], PC, [], [N("ding", "six boutons")])
shot("Le boulanger a collé", panneau(pain=True), "INDOOR_WARM", [], PC, [], [N("boing", "du pain")])
MARCHES = [B(0, -3.6 + 0.0 - 0.55 * i, 2.6, 0.3 * (i + 1), 0.56, 0, "#a8845a") for i in range(2)]
ESC = dict(type="room", style="hall", furnish=False, wall="#c8b89a", wall_texture="plaster", floor="#8a7a6a", window_x=30, pieces=[B(-1.6 + 0.62 * i, -2.6, 0.62, 0.3 * (i + 1), 1.8, 0, "#b08a5a" if i % 2 else "#a07a4a") for i in range(6)])
shot("Mamie Rose prend", ESC, "INDOOR_WARM", [A("mamie", [-0.36, -2.5], y=0.9, yaw=40, do="hold", holds="bucket", face="worried")], X([-0.6, 2.2, 1.9], [-0.1, 1.7, -2.5], [-0.4, 2.2, 1.4]), [], [N("pop", "ses courses")])
shot("Et Léa jure", couloir(*asc(0.0)), "INDOOR_COOL", [A("lea", [0, -2.2], do="talk", face="scared", talk=True)], C("medium", "lea", yaw=0))
shot("Il était plein", cabine(), "INDOOR_COOL", [], X([0, 1.8, 1.7], [0, 1.25, -1.2], [0, 1.75, 1.3], fov=54), [F("tint", color="rgba(90,140,255,0.12)")], [N("heartbeat", "personne ne bougeait")], crowd=CROWD(6, (0, -1.2), 1.9, 0.7, ("idle",), ("neutral",)))
shot("Moi j'habite", CHZ, "NIGHT", [A("moi", [0, -1.8], face="worried", do="look_around")], C("medium", "moi", yaw=0, angle="high"), [F("shake", "marcher au-dessus", dur=0.4, amount=0.03)], [N("thud", "j'entends marcher"), N("thud", W("j'entends marcher") + 1)])
TOIT = dict(type="street", night=True, pieces=[B(0, -2.0, 12, 0.3, 12, 6.0, "#6a6a74", texture="stone"), B(0, -6.4, 12, 0.8, 0.3, 6.3, "#8a5a4a", texture="brick"), B(1.3, -4.6, 0.9, 1.7, 0.9, 6.3, "#a65a3a", texture="brick"), B(1.3, -4.6, 1.05, 0.15, 1.05, 8.0, "#5a4a4a"), B(-1.4, -5.2, 0.06, 2.0, 0.06, 6.3, "#c8c8d0"), B(-1.4, -5.2, 0.9, 0.05, 0.05, 8.0, "#c8c8d0"), B(-1.4, -5.2, 0.6, 0.05, 0.05, 7.7, "#c8c8d0")])
shot("Mais au-dessus", TOIT, "NIGHT", [], X([0.8, 8.6, 2.6], [0, 7.2, -4.0], [0.4, 8.3, 1.6], fov=52), [F("dust")], [N("sting", "que le toit")])
shot("Mardi j'ai entendu", CHZ, "NIGHT", [A("moi", [0, -1.8], do="think", face="confused")], C("close", "moi", yaw=0), [T("MARDI", "Mardi", size=130, dur=1.6), T("MERCREDI", "Mercredi", size=130)], [N("chime", "de la musique"), N("ding", "des rires")])
shot("Et hier quelqu'un", CHZ, "DARK", [A("moi", [0, -1.8], do="scared", face="shocked")], C("close", "moi", yaw=0), [], [N("sting", "mon nom")])
shot("Tu as rêvé", chez(night=True), "INDOOR_WARM", [A("maman", [0, -1.5], do="talk", face="worried", talk=True)], C("medium", "maman", yaw=0), [], [N("tick", "Tu as rêvé")])
shot("Et elle a débranché", couloir(*asc(0.0), B(1.9, -4.2, 0.5, 0.7, 0.14, 0.9, "#e8b83a")), "DARK", [A("maman", [1.15, -3.4], face_to=[1.9, -4.3], do="turn_key", face="determined")], X([-0.4, 1.9, 0.2], [1.2, 1.3, -4.0], [0.0, 1.8, -0.5]), [], [N("click", "débranché l'ascenseur")])
shot("Cette nuit il s'est", couloir(*asc(0.0, etage="...")), "SPOOKY", [], X([0.5, 1.6, 1.0], [0, 1.5, -4.2], [0.3, 1.6, 0.2]), [F("flash", "rallumé", dur=0.2)], [N("ding", "tout seul")])
shot("Les portes se sont", couloir(*asc(0.9, "#ffe9b0")), "SPOOKY", [A("moi", [0, -1.7], yaw=180)], X([0.7, 1.8, 2.0], [0, 1.3, -4.0], [0.5, 1.7, 1.2]), [], [N("creak", "ouvertes")])
shot("Et le bouton sans", panneau(allume=True), "DARK", [], PCZ, [], [N("heartbeat", "brillait")])
shot("Oui je sais", cabine(), "INDOOR_COOL", [A("moi", [0, -0.9], do="shrug", face="embarrassed", events=[E("Mais j'ai appuyé", do="reach", face="determined")])], C("medium", "moi", yaw=0), [], [N("click", "appuyé")])
shot("Trois Quatre Cinq", cabine(), "INDOOR_COOL", [A("moi", [0, -0.9], face="scared", look=0.0)], X([0, 1.55, 2.2], [0, 1.45, -0.9], [0, 1.5, 1.8], fov=48), [T("3", "Trois", dur=0.45, size=190), T("4", "Quatre", dur=0.45, size=190), T("5", W("Quatre") + 1, dur=0.6, size=190), T("?", "Et il montait", size=200), F("shake", "Et il montait", dur=0.5, amount=0.03)], [N("ding", "Trois"), N("ding", "Quatre"), N("ding", W("Quatre") + 1), N("heartbeat", "montait encore")])
shot(W("Les portes se sont ouvertes", W("il montait encore")), couloir(*asc(0.9, "#ffd884")), "GOLDEN", [A("moi", [0, -3.3], face="amazed")], C("medium", "moi", yaw=0), [F("sparkles")], [N("magic", W("Les portes se sont ouvertes", W("il montait encore")) + 4)])
shot("La même table", chez(*GATO), "GOLDEN", [], X([-1.2, 2.2, 1.8], [0, 0.9, -2.5], [-0.6, 2.0, 0.8]), [], [N("chime", "avec un gâteau")])
FAM = [A("maman", [-0.78, -3.4], face="smile"), A("papi", [0.78, -3.4], face="smile"), A("lea", [0.0, -3.15], face="smile")]
shot("Maman Papi et Léa", chez(*GATO), "GOLDEN", FAM, X([0, 2.5, 1.5], [0, 1.2, -3.0], [0, 2.4, 1.0], fov=56), [], [N("ding", "me souriaient")])
shot("Te voilà enfin", chez(*GATO), "GOLDEN", [A("maman", [0, -3.4], face="smile", talk=True)], X([0, 1.9, 0.0], [0, 1.6, -3.4], [0, 1.85, -0.7]), [], [N("heartbeat", W("depuis lundi", W("Te voilà enfin")))])
shot("J'ai fait un pas", chez(*GATO), "GOLDEN", [A("moi", [0, -0.6], face="smile", events=[E("Et derrière moi", face="shocked")])], C("medium", "moi", yaw=0), [F("shake", "refermées", dur=0.4, amount=0.04)], [N("thud", "refermées")])
shot("Alors tout en bas", couloir(*asc(0.0, etage="?")), "SPOOKY", [A("moi", [0, -3.3], yaw=180, do="knock")], X([0.6, 1.8, 0.6], [0, 1.2, -4.0], [0.4, 1.7, -0.2]), [], [N("heartbeat", "très loin")])
shot("j'ai entendu la vraie", chez(night=True), "DARK", [A("maman", [0, -1.4], do="scared", face="scared", talk=True)], C("medium", "maman", yaw=0), [F("tint", color="rgba(80,120,255,0.2)")], [N("sting", "crier mon nom")])
shot("Abonne-toi", couloir(*asc(0.0, etage="?")), "SPOOKY", [A("moi", [0, -2.4], do="scared", face="shocked")], C("close", "moi", yaw=0), [T("PARTIE 2 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, l'ascenseur a un bouton de trop 🛗 (Partie 1)", ["ascenseur", "l'ascenseur", "bouton", "boutons", "six", "toit", "musique", "rires", "nom", "appuyé", "Cinq", "gâteau", "enfin", "vraie", "Maman", "Abonne-toi"])
