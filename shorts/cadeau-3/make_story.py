import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["garcon"] = {"skin": "#e0a878", "shirt": "#a83a3a", "shirt_detail": "stripes", "shirt2": "#3a7a4a", "pants": "#5a4a3a", "hair": {"style": "side", "color": "#7a4a2a"}, "glasses": True, "kid": True}
CAST["mini"] = dict(CAST["garcon"], scale=0.19); CAST["mini"].pop("kid")
CAST["vide"] = dict(CAST["garcon"], skin="#c8b8a8", shirt="#8a8a8a", shirt2="#a0a0a0", pants="#5a5a5a")
def gift(x, z, c="#c8323a", s=0.5, rib="#e8c547", glow=None, y=0):
    return [B(x, z, s, s * 0.8, s, y, c, **({"glow": glow} if glow else {})), B(x, z, s * 0.14, s * 0.82, s * 1.02, y, rib), B(x, z, s * 1.02, s * 0.82, s * 0.14, y, rib)]
TREE = [P("pine", -1.6, -3.4, h=0.3, scale=0.62, color="#2f7a4a"), P("lantern", -1.6, -3.4, y=3.1, size=0.3, color="#ffd24a")]
GIFTS = gift(-2.3, -2.8, "#3d7be0") + gift(-1.0, -2.7, "#2f8f6f", 0.45) + gift(-1.7, -2.4, "#e8c547", 0.4, "#c8323a")
BIG = gift(0, -1.7, "#2a4ad8", 1.1, "#e8e8f0")
NUIT = R("home", *TREE, *GIFTS, *BIG, TXT("MOI", 0.33, -1.12, 0.45, 0.42, 0.2), night=True)
# la boîte ouverte, avec le salon miniature dedans
def boite(z=-2.0, w=1.7):
    c = "#2a4ad8"; h = 0.62; e = w / 2
    p = [B(0, z, w, 0.04, w, 0, "#b07a4a", texture="planks"), B(0, z - e, w + 0.08, h, 0.06, 0, c), B(-e, z, 0.06, h, w, 0, c), B(e, z, 0.06, h, w, 0, c), B(0, z + e, w + 0.08, 0.2, 0.06, 0, c)]
    p += [B(0, z - e + 0.045, w - 0.1, 0.5, 0.02, 0.05, "#e9d8b4"), B(0.45, z - e + 0.06, 0.26, 0.24, 0.02, 0.24, "#ffe9a0", glow=0.5)]
    p += [P("pine", -0.42, z - 0.35, h=0.3, scale=0.17, color="#2f7a4a"), B(-0.42, z - 0.35, 0.07, 0.07, 0.07, 0.83, "#ffd24a", glow=0.9)]
    p += gift(-0.6, z - 0.05, "#c8323a", 0.1, y=0.04) + gift(-0.3, z - 0.02, "#e8c547", 0.09, "#c8323a", y=0.04) + gift(-0.45, z + 0.1, "#2f8f6f", 0.1, y=0.04)
    p += [B(0.42, z - 0.45, 0.5, 0.12, 0.24, 0.04, "#7a4a9c"), B(0.42, z - 0.56, 0.5, 0.26, 0.06, 0.04, "#7a4a9c"), B(0.2, z + 0.15, 0.7, 0.015, 0.5, 0.04, "#c8503a")]
    return p
BOITE = R("home", *TREE, *GIFTS, *boite(), night=True)
GUIRL = [B(-2.4 + i * 0.6, -4.4, 0.13, 0.13, 0.05, 3.3 + 0.16 * abs((i % 4) - 2), ["#c8323a", "#e8b83a", "#2f8f6f", "#3d7be0"][i % 4], glow=0.35) for i in range(9)]
def fenetre(x): return [B(x, -4.42, 1.5, 1.5, 0.06, 1.3, "#6b4226"), B(x, -4.38, 1.3, 1.3, 0.04, 1.4, "#9fd4f4"), B(x + 0.35, -4.35, 0.3, 0.3, 0.02, 2.25, "#ffd84a"), B(x, -4.35, 1.3, 0.4, 0.02, 1.4, "#7ab84a"), B(x - 0.35, -4.33, 0.3, 0.34, 0.02, 1.62, "#e8e0d0"), B(x - 0.35, -4.325, 0.38, 0.12, 0.02, 1.96, "#c8503a")]
FAUX = R("home", *TREE, *GIFTS, *GUIRL, *fenetre(1.1), wall="#f0d8b0", window_x=4.6)
def plafond(w): return dict(type="room", style="home", furnish=False, wall="#8a7ab0", ceiling=True, window_x=4.6, pieces=TREE + [B(0, 3.0, 3.0, 1.6, 0.1, 0.8, "#ffe0b0", glow=2.0), B(0, -2.0, 3.4, 0.05, 3.4, 4.5, "#2a4ad8"), B(0, -2.0, w, 0.05, 2.6, 4.44, "#e8f0ff", glow=0.7)])
SNOW = F("snow")
G2 = [A("moi", [-0.55, -1.9], face_to="garcon"), A("garcon", [0.55, -1.9], face_to="moi")]
def duo(a, b): return [dict(G2[0], **a), dict(G2[1], **b)]

CAST["esprit"] = dict(CAST["garcon"], skin="#ffe9b0", shirt="#ffd84a", shirt2="#fff0c0", pants="#e8c98a", hair={"style": "side", "color": "#ffcf6a"})
CAST["tshirt"] = dict(CAST["garcon"], shirt="#f0ece4", shirt_detail="plain")
CAST["vieux"] = {"skin": "#e0a878", "shirt": "#a83a3a", "shirt_detail": "stripes", "shirt2": "#3a7a4a", "pants": "#5a4a3a", "hair": {"style": "side", "color": "#e8e8ee"}, "glasses": True, "mustache": "#e8e8ee"}
CAST["moi_b"] = dict(CAST["moi"], hat={"type": "beanie", "color": "#c8323a"})
CAST["papi_s"] = CAST["papi"]
CANNE = [B(0.95, -2.0, 0.06, 0.95, 0.06, 0, "#6b4226"), B(0.88, -2.0, 0.2, 0.06, 0.06, 0.95, "#6b4226")]
def D(a, b): return [dict(A("papi", [0.52, -1.9], face_to="garcon"), **a), dict(A("garcon", [-0.52, -1.9], face_to="papi"), **b)]
OFFR = [*gift(0, -1.6, "#c8323a", 0.9, y=0)]
def tas(*l): # la boîte ouverte où l'on pose les dons
    p = [B(0, -1.7, 1.5, 0.05, 1.1, 0, "#b07a4a"), B(0, -2.25, 1.5, 0.6, 0.06, 0, "#c8323a"), B(0, -1.15, 1.5, 0.34, 0.06, 0, "#c8323a"), B(-0.75, -1.7, 0.06, 0.6, 1.1, 0, "#c8323a"), B(0.75, -1.7, 0.06, 0.6, 1.1, 0, "#c8323a")]
    if "canne" in l: p += [B(0.45, -1.8, 0.07, 0.95, 0.07, 0.1, "#6b4226"), B(0.38, -1.8, 0.22, 0.07, 0.07, 1.05, "#6b4226")]
    if "pull" in l: p += [B(-0.3, -1.7, 0.6, 0.12, 0.5, 0.35, "#a83a3a"), B(-0.3, -1.7, 0.61, 0.05, 0.51, 0.47, "#3a7a4a"), B(-0.3, -1.7, 0.6, 0.1, 0.5, 0.52, "#a83a3a")]
    if "bonnet" in l: p += [B(0.12, -1.5, 0.4, 0.22, 0.36, 0.36, "#c8323a"), B(0.12, -1.5, 0.43, 0.08, 0.39, 0.32, "#8a1a24"), B(0.12, -1.5, 0.12, 0.12, 0.12, 0.58, "#f4f0e6")]
    return R("home", *TREE, *GUIRL, *p, wall="#f0d8b0", window_x=4.6, bare=True)
TC = X([0.5, 2.2, 1.3], [0, 0.55, -1.7], [0.3, 2.0, 0.6], fov=46)
SALON = R("home", *TREE, *GIFTS, P("rug", 0, -1.4), night=True)
TEL = [P("table", 1.0, -2.4, w=0.8, d=0.7), B(1.0, -2.3, 0.4, 0.14, 0.28, 0.96, "#c8323a"), B(1.0, -2.3, 0.5, 0.08, 0.12, 1.12, "#8a1a24")]
shot(0, NUIT, "NIGHT", [A("moi", [0, -2.75], face="shocked", events=[{"t": 1.2, "do": "scared"}])], C("medium", "moi", yaw=0, angle="straight"), [HOOK("QUI RESTE ?", 130)], [N("sting", gain=0.6)])
shot("Et si tu l'ouvres", BOITE, "DARK", [A("mini", [0.1, -1.85], y=0.04, face="sad")], X([0.3, 1.5, 0.0], [0.05, 0.25, -2.0], [0.15, 1.1, -0.8]), [], [N("thud", "rester dedans")])
shot("Onzième coup", plafond(0.7), "SPOOKY", [A("papi", [0, -2.0], face="determined")], X([0, 0.7, 1.4], [0, 2.9, -2.2], [0, 0.6, 1.0], fov=62), [T("11", "Onzième coup", size=190, dur=1.2), F("shake", dur=0.4, amount=0.04)], [N("bell", "Onzième coup"), N("boing", "dans la boîte")])
shot("Papi non", FAUX, "INDOOR_COOL", [A("moi", [0, -1.7], do="scared", face="cry", talk=True)], C("medium", "moi", yaw=0))
shot("Il a posé sa canne", R("home", *TREE, *GUIRL, *CANNE, wall="#f0d8b0", window_x=4.6), "INDOOR_WARM", [A("papi", [0.35, -2.1], do="talk", face="smile", talk=True)], C("medium", "papi", yaw=0), [T("60 NOËLS", "soixante Noëls", size=120)], [N("thud", "sa canne"), N("chime", "sa place")])
shot("Son grand frère l'a", FAUX, "INDOOR_WARM", [A("garcon", [0, -1.8], face="surprised")], C("close", "garcon", yaw=0), [], [N("heartbeat", "l'a regardé")])
shot("Un enfant de dix ans", FAUX, "INDOOR_WARM", D(dict(face="sad"), dict(face="smile", do="talk", talk=True)), C("medium", [0, -1.9], yaw=0, dist=1.45), [], [N("ding", "petit frère")])
shot("Et toi tu as", FAUX, "INDOOR_WARM", D(dict(face="smug", do="point", talk=True), dict(face="embarrassed")), C("medium", [0, -1.9], yaw=0, dist=1.3), [], [N("boing", "pull horrible")])
shot("Et ils ont ri", FAUX, "GOLDEN", D(dict(do="laugh", face="laugh"), dict(do="laugh", face="laugh")), C("medium", [0, -1.9], yaw=0, dist=1.4), [F("sparkles"), F("hearts", on="garcon")], [N("chime", "tous les deux")])
shot("Mais au plafond", plafond(0.4), "SPOOKY", [A("moi", [-0.8, -2.2], face="shocked"), A("garcon", [0, -2.2], face="scared"), A("papi", [0.85, -2.3], face="worried")], X([0, 0.7, 1.7], [0, 3.0, -2.2], [0, 0.6, 1.3], fov=64), [F("shake", "se refermait", dur=0.4, amount=0.04)], [N("creak", "se refermait")])
shot("Et là j'ai compris", FAUX, "INDOOR_COOL", [A("moi", [0, -1.7], do="think", face="worried", events=[E("j'ai compris", face="amazed")])], C("close", "moi", yaw=0), [], [N("ding", "j'ai compris")])
shot("Le cadeau ne peut", tas(), "INDOOR_COOL", [], TC, [T("VIDE ?", "rester vide", size=130)], [N("tick", "rester vide")])
shot("Mais un cadeau", FAUX, "INDOOR_WARM", [A("moi", [0, -1.7], do="talk", face="determined", talk=True)], C("medium", "moi", yaw=0), [], [N("tick", "avec quelqu'un")])
shot("Ça se remplit avec", FAUX, "GOLDEN", [A("moi", [0, -1.7], do="give", face="happy", talk=True)], C("close", "moi", yaw=0), [F("sparkles")], [N("magic", "qu'on donne")])
shot("Papi a donné", tas("canne"), "INDOOR_WARM", [A("papi", [0.5, -3.0], do="give", face="smile")], TC, [], [N("pop", "sa canne")])
shot("Son frère a donné", tas("canne", "pull"), "INDOOR_WARM", [A("tshirt", [-0.45, -3.0], do="give", face="laugh")], TC, [], [N("pop", "pull horrible")])
shot("Et moi j'ai donné", tas("canne", "pull", "bonnet"), "INDOOR_WARM", [A("moi", [0.1, -3.0], do="give", face="happy")], TC, [], [N("pop", "bonnet préféré")])
shot("La boîte a tremblé", tas("canne", "pull", "bonnet"), "GOLDEN", [], X([0.2, 1.7, 0.6], [0, 0.5, -1.7], [0.1, 1.4, -0.2]), [F("shake", dur=1.4, amount=0.06), F("sparkles"), T("12", "Douzième coup", size=190)], [N("thud", "a tremblé"), N("bell", "Douzième coup", gain=1.3)])
shot("Et on est tombés", SALON, "INDOOR_WARM", [A("moi", [-0.95, -1.4], do="sit", face="surprised"), A("tshirt", [0, -1.1], do="sit", face="laugh"), A("papi", [0.95, -1.5], do="sit", face="happy")], X([0, 1.9, 2.6], [0, 0.7, -1.4], [0, 1.7, 2.0], fov=50), [F("flash", dur=0.25), F("dust")], [N("thud", "sont tombés")] if False else [N("thud", "sur le tapis")])
shot("Le garçon brillait", SALON, "NIGHT", [A("esprit", [0, -1.6], y=0.25, do="float", face="smile", talk=True)], C("medium", "esprit", yaw=0), [F("sparkles", on="esprit")], [N("magic", "brillait")])
shot("Et il est parti", SALON, "NIGHT", [A("esprit", [0, -1.9], y=1.0, do="float", face="happy", events=[E("une étincelle", hide=True)]), A("papi", [0.95, -1.7], face_to="esprit", do="wave", face="cry"), A("moi", [-0.95, -1.6], face_to="esprit", do="wave", face="sad")], X([0, 1.6, 2.6], [0, 1.6, -1.7], [0, 1.6, 2.1], fov=52), [F("sparkles"), F("flash", "une étincelle", dur=0.3)], [N("chime", "une étincelle")])
shot("Le téléphone a sonné", R("home", *TREE, *TEL, bare=True, night=True), "INDOOR_WARM", [A("papi", [0.3, -2.0], face_to=[1.0, -2.3], face="surprised")], X([0.2, 1.8, 1.3], [0.7, 1.15, -2.2], [0.4, 1.7, 0.7]), [], [N("bell", "a sonné"), N("click", "a décroché")])
shot("Puis il a pleuré", SALON, "INDOOR_WARM", [A("papi", [0, -1.7], do="idle", holds="phone", face="cry", talk=True)], C("close", "papi", yaw=0), [F("hearts", on="papi")], [N("heartbeat", "de joie")])
shot("Il vient de rire", R("home", *TREE, P("chair", 0, -2.2, scale=1.1), bare=True), "GOLDEN", [A("vieux", [0, -1.7], do="laugh", face="laugh", holds="cup")], C("medium", "vieux", yaw=0), [F("sparkles")], [N("ding", "un chocolat chaud")])
shot("Depuis ce soir-là", dict(type="snow", pieces=[*gift(-1.7, -1.6, "#3d7be0", 0.6), *gift(1.7, -1.6, "#2f8f6f", 0.6)]), "DAY_SUN", [A("mamie", [-0.9, -1.0], do="hold", face="happy"), A("boulanger", [0.9, -1.0], do="cheer", face="laugh"), A("lea", [0, -0.7], do="cheer", face="happy")], C("medium", [0, -0.9], yaw=0, dist=1.6), [F("snow"), F("confetti")], [N("chime", "tout le monde")])
shot("Mais avant il faut", SALON, "GOLDEN", [A("moi", [0, -1.5], do="give", face="smile", holds="book")], C("medium", "moi", yaw=0), [F("sparkles", on="moi")], [N("magic", "quelqu'un d'autre")])
shot("Abonne-toi", SALON, "GOLDEN", [A("moi", [-0.45, -1.5], do="wave", face="happy"), A("papi", [0.5, -1.7], do="wave", face="happy")], C("medium", [0, -1.6], yaw=0, dist=1.3), [T("FIN", "Abonne-toi", size=150), F("snow")] if False else [T("FIN", "Abonne-toi", size=150)], [N("pop", "Abonne-toi")])
end("Ici, un cadeau de Noël est interdit 🎁 (Partie 3)", ["Noël", "cadeau", "rester", "Papi", "Onzième", "soixante", "frère", "horrible", "ri", "compris", "donne", "canne", "pull", "bonnet", "Douzième", "brillait", "étincelle", "chocolat", "Abonne-toi"])
