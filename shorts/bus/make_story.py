import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["mari"] = {"skin": "#e0a878", "shirt": "#3a4a6a", "shirt_detail": "tie", "shirt2": "#c8323a", "pants": "#2a2a3a", "hair": {"style": "side", "color": "#c8c4bc"}, "mustache": "#c8c4bc"}
CAST["maman_petite"] = dict(CAST["maman"], kid=True, shirt="#e8a83a")
BC = "#2a4a9a"; YL = "#ffd884"
def bus(x, z, nom="", o=0.0, s=1.0): # bus vu de face, le nom au-dessus du pare-brise
    b = lambda dx, y, w, h, d, c, dz=0, **k: B(x + dx * s, z + dz * s, w * s, h * s, d * s, y * s, c, **k)
    p = [b(0, 0.35, 2.4, 2.6, 6.0, BC, -3.0), b(0, 2.95, 2.3, 0.12, 5.9, "#e8e4d8", -3.0), b(0, 1.25, 2.1, 1.0, 0.06, YL, 0.02, glow=0.55), b(0, 1.25, 0.07, 1.0, 0.05, "#1a2a5a", 0.07), b(0, 2.4, 1.9, 0.44, 0.08, "#101014", 0.03),
         b(0, 0.35, 2.5, 0.22, 0.12, "#c8c8d0", 0.05), b(0, 0.95, 2.42, 0.14, 0.04, "#e8c547", 0.02)]
    p += [b(sx * 0.85, 0.65, 0.32, 0.22, 0.06, "#fff4c0", 0.04, glow=0.7) for sx in (-1, 1)] + [b(sx * 0.95, 0, 0.35, 0.6, 0.7, "#1a1a20", -0.8) for sx in (-1, 1)]
    if nom: p.append(TXT(nom, x, z + 0.09 * s, 2.62 * s, 1.7 * s, 0.38 * s, "#ffb03a"))
    return p
def cote(x, z, o=False, nom=""): # bus vu de côté, porte au milieu
    p = [B(x, z, 6.4, 2.6, 2.2, 0.35, BC), B(x, z, 6.3, 0.12, 2.1, 2.95, "#e8e4d8"), B(x, z + 1.12, 6.42, 0.14, 0.04, 0.95, "#e8c547")]
    p += [B(x + dx, z + 1.12, 0.95, 0.85, 0.05, 1.45, YL, glow=0.5) for dx in (-2.5, -1.35, 1.35, 2.5)] + [B(x + dx, z + 1.0, 0.75, 0.75, 0.35, 0, "#1a1a20") for dx in (-2.2, 2.2)]
    p += [B(x, z + 1.13, 1.15, 2.1, 0.05, 0.45, "#ffe9a0" if o else "#1a2a5a", **({"glow": 0.7} if o else {}))] + ([] if o else [B(x, z + 1.17, 0.05, 2.1, 0.03, 0.45, "#c8c8d0")])
    if nom: p += [B(x, z + 1.13, 1.7, 0.36, 0.06, 2.6, "#101014"), TXT(nom, x, z + 1.18, 2.78, 1.5, 0.3, "#ffb03a")]
    return p
def rue(*p): return dict(type="street", night=True, pieces=list(p))
BANC = P("bench", 0, -0.6)
def dedans(*p): # l'intérieur du bus : couloir, sièges, vitres noires
    q = []
    for i in range(4):
        for sx in (-1, 1):
            z = -3.6 + i * 1.3; q += [B(sx * 1.05, z, 0.95, 0.42, 0.55, 0, "#8a2a3a"), B(sx * 1.05, z - 0.3, 0.95, 1.05, 0.12, 0, "#a83a4a"), B(sx * 1.88, z, 0.05, 0.8, 0.95, 1.15, "#101830")]
    q += [B(0, -4.4, 1.0, 1.9, 0.05, 0.3, "#101830"), *[B(sx * 0.55, z, 0.05, 2.6, 0.05, 0, "#e8c547") for sx in (-1, 1) for z in (-3.0, -0.4)], B(0, -2.0, 0.5, 0.05, 5, 2.75, "#ffe9b0", glow=0.7)]
    return dict(type="room", style="shop", furnish=False, w=4, h=2.9, night=True, wall="#3a5aa8", wall_texture="metal", floor="#5a5a66", floor_texture="metal", window_x=30, ceiling=True, pieces=q + list(p))
SV = [F("sparkles"), F("tint", color="rgba(255,190,90,0.14)")]
shot(0, rue(*bus(0, -2.4, "???")), "NIGHT", [A("moi", [0, 0.2], face="shocked", events=[{"t": 1.3, "do": "scared"}])], X([0, 1.7, 3.2], [0, 1.65, -1.0], [0, 1.65, 2.6], fov=46), [HOOK("NE MONTE PAS", 125, 0.08)], [N("sting", gain=0.6)])
shot("Il n'a pas de chauffeur", rue(*bus(0, -4.0, "")), "NIGHT", [], X([0.9, 1.7, 1.6], [0, 1.6, -4.0], [0.5, 1.7, 0.4], fov=46), [F("dust")], [N("heartbeat", "pas de chauffeur")])
shot("Et devant il y a", rue(*bus(0, -4.0, "PAPI")), "NIGHT", [], X([0.3, 2.3, -0.2], [0, 2.4, -4.0], [0.1, 2.4, -1.6]), [], [N("ding", "un nom")])
shot("Si c'est le tien", rue(*cote(0, -3.0, True, "PAPI")), "NIGHT", [A("papi", [0.9, 0.6], to=[0, -1.4], speed=0.9, do="walk", face="amazed")], X([1.6, 1.9, 4.2], [0, 1.5, -1.8], [1.2, 1.8, 3.4], fov=48), [], [N("creak", "tu montes")])
shot("Et tu passes une nuit", SET("field"), "DREAM", [A("papi", [0, 0], do="cheer", face="happy")], C("full", "papi", yaw=0), SV + [F("confetti")], [N("magic", "plus beau souvenir")])
shot("Le boulanger a revu", R("bakery"), "GOLDEN", [A("boulanger", [-2.3, -2.4], do="hold_up", holds="bread", face="love")], X([-0.4, 1.9, 1.6], [-2.7, 1.3, -2.9], [-0.8, 1.8, 0.9]), SV, [N("ding", "fournée")])
shot("Mamie Rose a dansé", SET("square", night=True, fountain=False, clocktower=False), "GOLDEN", [A("mamie", [-0.45, 0], yaw=50, do="dance", face="love"), A("mari", [0.5, 0], yaw=-50, do="dance", face="love")], C("full", [0, 0], yaw=0, move="orbit_left"), SV + [F("hearts")], [N("chime", "avec son mari")])
shot("Une dernière fois", SET("square", night=True, fountain=False, clocktower=False), "GOLDEN", [A("mamie", [0, 0], face="cry")], C("close", "mamie", yaw=0), SV, [N("heartbeat", "Une dernière fois")])
shot("Et Léa est revenue", SET("street"), "MORNING", [A("lea", [0, 0], do="hands_hips", face="laugh", events=[E("Elle refuse", face="smug", do="cross_arms")])], C("close", "lea", yaw=0), [F("sparkles", on="lea")], [N("ding", "une dent en or"), N("boing", "d'en parler")])
shot("Une seule règle", rue(*bus(0, -4.0, "PAPI")), "NIGHT", [A("maman", [0, -0.6], do="point_up", face="angry", talk=True)], C("medium", "maman", yaw=0, dist=1.15), [T("PAS TON NOM ?", "si ce n'est pas", y=0.09, size=100)], [N("thud", "jamais")])
shot("Moi j'attends mon tour", rue(BANC), "NIGHT", [A("moi", [0, -0.5], y=0.12, do="sit", face="bored")], C("full", [0, -0.5], yaw=0), [], [N("tick", "des années")])
shot("Hier le bus est arrivé", rue(*bus(0, -4.6, "MAMAN")), "NIGHT", [], X([0.9, 1.8, 2.0], [0, 1.7, -4.6], [0.5, 1.9, 0.2], fov=46), [], [N("creak", "est arrivé")])
shot("Et devant c'était", rue(*bus(0, -4.6, "MAMAN")), "NIGHT", [], X([0.2, 2.4, -1.4], [0, 2.5, -4.6], [0.05, 2.45, -2.4]), [], [N("sting", "Maman")])
shot("Elle a lâché", rue(B(0.55, 0.35, 0.42, 0.34, 0.24, 0, "#7a4a2a"), B(0.55, 0.35, 0.24, 0.08, 0.06, 0.34, "#5a3a1a")), "NIGHT", [A("maman", [0, 0], do="headshake", face="shocked", talk=True)], C("medium", "maman", yaw=0), [], [N("thud", "son sac")])
shot("Pas encore Elle m'avait" if False else W("Pas encore", W("Non Pas encore") + 3), rue(BANC), "NIGHT", [A("moi", [0, 0.2], do="think", face="confused")], C("close", "moi", yaw=0), [], [N("heartbeat", "jamais montée")])
shot("Les portes se sont ouvertes", rue(*cote(0, -3.0, True, "MAMAN")), "NIGHT", [A("maman", [0.35, -0.9], yaw=-30, face="sad", do="reach"), A("moi", [-0.45, -0.5], yaw=40, face="worried")], C("medium", [0, -0.7], yaw=0, dist=1.6), [], [N("creak", "ouvertes")])
shot("Je reviens demain", rue(*cote(0, -3.0, True)), "NIGHT", [A("maman", [0, -1.0], do="wave", face="smile", talk=True)], C("medium", "maman", yaw=0), [], [N("chime", "Promis")])
shot("Ce matin le bus", SET("street", *cote(0, -3.0, True, "MAMAN")), "MORNING", [A("moi", [0.9, 0.8], yaw=200, face="worried")], X([1.8, 1.9, 4.4], [0, 1.4, -1.8], [1.4, 1.8, 3.6], fov=48), [], [N("creak", "est revenu")])
shot("Et personne n'est", SET("street", *cote(0, -3.0, True, "MAMAN")), "OVERCAST", [], X([1.3, 1.9, 3.8], [0, 1.5, -2.0], [0.7, 1.7, 2.4], fov=48), [], [N("sting", "descendu")])
PHOTO = [B(-1.05, -0.95, 0.44, 0.34, 0.03, 0.44, "#f4ecd8"), B(-1.05, -0.93, 0.36, 0.26, 0.02, 0.48, "#c8a878")]
shot("Sur son siège", dedans(*PHOTO), "INDOOR_COOL", [], X([-0.2, 1.7, 0.9], [-1.0, 0.6, -1.0], [-0.5, 1.4, 0.2], fov=44), [], [N("ding", "une vieille photo")])
SEP = F("tint", color="rgba(190,140,70,0.28)")
PH = dict(type="room", style="shop", furnish=False, w=5, h=3.2, wall="#c8a878", floor="#8a6a4a", window_x=30, pieces=pframe(wood="#f0e4c8", mat="#f8f0dc") + [B(0, -2.6, 2.2, 0.42, 0.55, 0, "#8a5a4a"), B(0, -2.9, 2.2, 1.1, 0.12, 0, "#9a6a5a")])
shot("Maman toute petite", PH, "GOLDEN", [A("maman_petite", [0, -2.45], y=0.02, do="sit", face="smile")], PCAM, [SEP], [N("tick", "toute petite")])
shot("Et à côté d'elle", PH, "GOLDEN", [A("maman_petite", [-0.42, -2.45], y=0.02, do="sit", face="smile"), A("moi", [0.42, -2.45], y=0.02, do="sit", face="smug")], PCAM, [SEP, F("shake", "il y avait moi", dur=0.4, amount=0.02)], [N("sting", "il y avait moi")])
shot("Ce soir le bus", rue(*bus(0, -4.6, ""), P("bench", 1.9, -1.0)), "SPOOKY", [A("moi", [0.6, -0.4], yaw=200, face="worried")], X([0.5, 1.8, 3.2], [0, 1.6, -3.0], [0.3, 1.8, 2.2], fov=46), [], [N("creak", "s'est arrêté")])
shot("Et devant il n'y avait", rue(*bus(0, -4.6, "")), "SPOOKY", [], X([0.2, 2.4, -0.8], [0, 2.4, -4.6], [0.05, 2.45, -2.0]), [], [N("heartbeat", "aucun nom")])
shot("Je suis monté", dedans(), "DARK", [A("moi", [0, -1.0], do="idle", face="determined", events=[E("Les portes ont claqué", face="shocked", do="scared")])], C("medium", "moi", yaw=0), [F("shake", "ont claqué", dur=0.4, amount=0.05)], [N("thud", "ont claqué")])
PASS = [("mari", -1.05, -3.45), ("boulanger", 1.05, -3.45), ("maire", -1.05, -2.15), ("mari", 1.05, -2.15)]
CAST["p1"] = {"skin": "#c8b8a8", "shirt": "#5a6a7a", "pants": "#3a3a4a", "hair": {"style": "bob", "color": "#8a8a90"}}; CAST["p2"] = {"skin": "#b8a898", "shirt": "#6a5a7a", "shirt_detail": "tie", "pants": "#3a3a4a", "hair": {"style": "side", "color": "#5a5a60"}}
CAST["p3"] = {"skin": "#c0b0a0", "shirt": "#7a6a5a", "shirt_detail": "scarf", "pants": "#3a3a3a", "hair": {"style": "bun", "color": "#a8a8b0"}, "glasses": True}; CAST["p4"] = {"skin": "#a89888", "shirt": "#5a7a6a", "pants": "#3a3a3a", "hair": {"style": "curly", "color": "#4a4a50"}}
shot("Et tous les passagers", dedans(), "INDOOR_COOL", [A(k, [x, z], yaw=y, do="sit", face="sleepy", events=[E("ont tourné la tête", yaw=y * 0.16, face="determined")]) for k, x, z, y in (("p1", -0.3, -3.7, 70), ("p2", 0.36, -3.7, -70), ("p3", -0.84, -2.3, 80), ("p4", 0.84, -2.3, -80))], X([0, 1.85, 1.3], [0, 1.0, -3.0], [0, 1.8, 1.0], fov=62), [F("shake", "ont tourné la tête", dur=0.3, amount=0.03)], [N("sting", "ont tourné la tête")])
shot("Abonne-toi", dedans(), "INDOOR_COOL", [A("moi", [0, -1.0], do="scared", face="scared")], C("close", "moi", yaw=0), [T("PARTIE 2 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, un bus vient te chercher la nuit 🚌 (Partie 1)", ["bus", "nuit", "nom", "chauffeur", "souvenir", "Maman", "jamais", "Promis", "personne", "photo", "moi", "claqué", "passagers", "Abonne-toi"])
