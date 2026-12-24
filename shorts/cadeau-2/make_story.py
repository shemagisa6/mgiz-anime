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
shot(0, NUIT, "NIGHT", [A("moi", [0, -2.75], face="shocked", events=[{"t": 1.2, "do": "scared"}])], C("medium", "moi", yaw=0, angle="straight"), [HOOK("NE SAUTE PAS", 125)], [N("sting", gain=0.6)])
shot("Et cette année", NUIT, "NIGHT", [], X([0.6, 1.3, 1.2], [0.1, 0.5, -1.7], [0.45, 1.0, 0.2]), [F("sparkles")], [N("chime", "mon nom")])
shot("Premier coup de minuit", NUIT, "INDOOR_COOL", [A("moi", [0.95, -2.1], face_to=[0, -1.7], do="reach", face="determined")], X([-0.5, 1.7, 1.9], [0.3, 0.75, -1.9], [-0.3, 1.5, 1.2]), [T("1", 0 and None or "Premier coup", size=190)], [N("bell", "Premier coup")])
shot("Dans la boîte", BOITE, "INDOOR_WARM", [A("moi", [0, -3.3], face="amazed")], X([0, 2.6, 0.9], [0, 0.75, -2.4], [0, 2.4, 0.3]), [F("sparkles")], [N("magic", "Dans la boîte")])
shot("Il y avait un salon", BOITE, "INDOOR_WARM", [A("mini", [0.1, -1.9], y=0.04, face="neutral")], X([0.35, 1.5, 0.1], [0, 0.25, -2.1], [0.15, 1.15, -0.55]), [], [N("ding", "Notre salon")])
shot("Et dedans un garçon", BOITE, "INDOOR_WARM", [A("mini", [0.1, -1.85], y=0.04, face="amazed")], X([0.12, 0.95, -0.75], [0.1, 0.28, -1.95], [0.1, 0.8, -1.05], fov=40), [], [N("heartbeat", "levait la tête")])
shot("Enfin Saute", FAUX, "INDOOR_WARM", [A("garcon", [0, -1.8], do="wave", face="happy", talk=True)], C("medium", "garcon", angle="high"), [], [N("pop", "Saute")])
shot("Quatrième coup", NUIT, "NIGHT", [A("moi", [0, -2.75], face="sleepy", events=[E("et j'ai sauté", do="jump")])], C("medium", "moi", yaw=0, dist=1.2), [T("4", "Quatrième coup", size=190)], [N("bell", "Quatrième coup"), N("boing", "et j'ai sauté")])
shot("De l'autre côté", FAUX, "INDOOR_WARM", [A("moi", [0, -1.4], do="look_around", face="confused")], C("full", "moi", dist=1.15), [F("flash", dur=0.25), F("sparkles")], [N("magic", "De l'autre côté")])
shot("Mais les fenêtres", FAUX, "INDOOR_WARM", [A("moi", [0.15, -3.5], face_to=[1.1, -4.4], do="reach", face="confused")], X([0.6, 2.0, 0.6], [0.8, 1.8, -4.4], [0.7, 2.0, -0.6]), [], [N("sting", "étaient peintes")])
shot("Ici c'est toujours Noël", FAUX, "INDOOR_WARM", [A("garcon", [0, -1.8], do="talk", face="smile", talk=True)], C("medium", "garcon", yaw=0), [F("sparkles")], [N("chime", "toujours Noël")])
shot("Au début c'est bien", FAUX, "INDOOR_COOL", [A("garcon", [0, -1.8], do="idle", face="sad", talk=True)], C("close", "garcon"))
shot("Il portait un vieux pull", FAUX, "INDOOR_WARM", [A("garcon", [0, -1.8], do="idle", face="neutral")], C("medium", "garcon", yaw=0, move="rise"))
shot("Et il avait les yeux", FAUX, "INDOOR_WARM", [A("garcon", [0, -1.8], do="idle", face="neutral")], C("extreme", "garcon", yaw=0, angle="straight"), [], [N("ding", "les yeux de Papi")])
shot("Tu es son grand frère", FAUX, "INDOOR_WARM", duo(dict(do="point", face="shocked", talk=True), dict(face="sad", events=[E("Il a hoché", do="nod")])), C("medium", [0, -1.9], yaw=0, dist=1.35), [], [N("sting", "grand frère", gain=0.7)])
shot("J'ai ouvert le cadeau", FAUX, "INDOOR_COOL", [A("garcon", [0, -1.8], do="talk", face="sad", talk=True)], C("medium", "garcon", yaw=0), [T("60 ANS", "il y a soixante ans")], [N("tick", "soixante ans")])
PORTE = R("home", door(0, color="#8a5a3a"), wall="#a8a8b0", window_x=4.6)
shot("Mon corps est rentré", PORTE, "INDOOR_COOL", [A("vide", [0, -2.6], yaw=180)], C("full", [0, -3.0], yaw=0), [], [N("thud", "je suis resté")])
shot("Voilà pourquoi il", PORTE, "INDOOR_COOL", [A("vide", [-0.55, -3.0], yaw=50, face="bored")], X([1.4, 1.5, -0.4], [-0.2, 1.1, -3.4], [1.0, 1.45, -1.0]))
shot("Il s'attendait", PORTE, "DARK", [A("vide", [0, -1.8], face="cry")], C("close", "vide", yaw=0), [], [N("heartbeat", "lui-même")])
shot("Et pourquoi mon nom", FAUX, "INDOOR_WARM", [A("moi", [0, -1.7], do="talk", face="confused", talk=True)], C("medium", "moi"))
shot("Parce que tu étais", FAUX, "INDOOR_WARM", [A("garcon", [0, -1.8], do="point", face="smile", talk=True)], C("close", "garcon", yaw=0), [], [N("chime", "le seul")])
shot("Huitième coup", plafond(2.0), "SPOOKY", [A("moi", [-0.5, -2.2], face="scared"), A("garcon", [0.5, -2.2], face="worried")], X([0, 0.7, 1.6], [0, 3.1, -2.2], [0, 0.6, 1.2], fov=62), [T("8", "Huitième coup", dur=0.8, size=190), T("9", "Neuvième coup", size=190), F("shake", "Neuvième coup", dur=0.4, amount=0.04)], [N("bell", "Huitième coup"), N("bell", "Neuvième coup")])
shot("la boîte se refermait", plafond(0.7), "SPOOKY", [A("moi", [-0.5, -2.2], face="shocked"), A("garcon", [0.5, -2.2], face="sad")], X([0, 0.6, 1.2], [0, 3.2, -2.2], [0, 0.6, 0.9], fov=62), [F("shake", "se refermait", dur=0.4, amount=0.04)], [N("thud", "se refermait")])
shot("Je lui ai tendu", FAUX, "INDOOR_COOL", duo(dict(do="reach", face="determined", talk=True), dict(face="sad")), C("medium", [0, -1.9], yaw=0, dist=1.35), [], [N("pop", "Viens on rentre")])
shot("Il n'a pas bougé", FAUX, "INDOOR_COOL", [A("garcon", [0, -1.8], do="headshake", face="sad", talk=True)], C("medium", "garcon", yaw=0))
shot("Si je sors", FAUX, "DARK", [A("garcon", [0, -1.8], do="idle", face="cry", talk=True)], C("close", "garcon", yaw=0), [], [N("heartbeat", "prendre ma place")])
shot("Onzième coup", plafond(0.3), "SPOOKY", [A("moi", [0, -1.8], do="scared", face="shocked")], C("close", "moi", yaw=0), [T("11", "Onzième coup", size=190), F("shake", dur=0.4, amount=0.04)], [N("bell", "Onzième coup")])
shot("Et derrière nous", FAUX, "SPOOKY", [A("moi", [-0.52, -1.2], face="shocked"), A("garcon", [0.52, -1.2], face="shocked"), A("papi", [0, -3.2], face="smile")], X([0, 1.8, 3.1], [0, 1.3, -2.0], [0, 1.75, 2.5]), [], [N("sting", "a dit Moi")])
shot("C'était Papi", FAUX, "GOLDEN", [A("papi", [0, -2.2], face="smile")], C("close", "papi", yaw=0), [], [N("thud", "Papi", )] if False else [N("chime", "C'était Papi")])
shot("Abonne-toi", FAUX, "GOLDEN", [A("papi", [0, -2.2], do="wave", face="sad")], C("medium", "papi", yaw=0), [T("PARTIE 3 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, un cadeau de Noël est interdit 🎁 (Partie 2)", ["cadeau", "minuit", "Noël", "garçon", "salon", "Papi", "frère", "nom", "coup", "Moi", "place", "Saute", "Abonne-toi"])
