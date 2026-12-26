import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
def gr(v): # la même couleur, sans couleur
    if isinstance(v, str) and v.startswith("#") and len(v) == 7:
        r, g, b = (int(v[i:i + 2], 16) for i in (1, 3, 5)); l = int(min(215, 30 + 0.8 * (0.3 * r + 0.59 * g + 0.11 * b))); return "#%02x%02x%02x" % (l, l, min(255, l + 5))
    if isinstance(v, dict): return {k: gr(x) for k, x in v.items()}
    return v
for n in ("moi", "boulanger", "lea", "maman"): CAST[n + "_g"] = gr(CAST[n])
CAST["boulanger_g"]["mustache"] = "#4a4a50"
CAST["moi_chau"] = dict(CAST["moi"], shoes="#8a8a90", pants="#50525a")
CAST["moi_pull"] = dict(CAST["moi_chau"], shirt="#8c8e94", hands="#e8c49c")
CAST["mamie_v"] = dict(CAST["mamie"], shirt="#8a3ac8", dress="#8a3ac8", shirt2="#d8a0ff", hair={"style": "bun", "color": "#b070e8"}, shoes="#5a1a8a")
CAST["lea_v"] = dict(CAST["lea"], hair={"style": "pigtails", "color": "#5ad05a"})
CAST["moi_coule"] = dict(CAST["moi_g"], hair=CAST["moi"]["hair"])
SAL = lambda *p, **k: R("home", *p, **k)
def rue(*p, **k): return dict(type="street", pieces=list(p), **k)
CH = "#b87a42"
def dog(x, z): return [B(x, z, 0.4, 0.34, 0.7, 0.22, CH), B(x, z + 0.42, 0.42, 0.4, 0.36, 0.45, CH), B(x, z + 0.64, 0.2, 0.16, 0.14, 0.48, "#f0dcc0"), B(x, z + 0.72, 0.09, 0.07, 0.05, 0.58, "#15151a"), *[B(x + s * 0.11, z + 0.61, 0.07, 0.09, 0.03, 0.68, "#15151a") for s in (-1, 1)], *[B(x + s * 0.24, z + 0.42, 0.1, 0.26, 0.16, 0.58, "#7a4a22") for s in (-1, 1)], *[B(x + s * 0.13, z + d, 0.12, 0.24, 0.12, 0, CH) for s in (-1, 1) for d in (-0.24, 0.24)]]
GAT = [P("table", 0, -1.2, w=1.5, d=0.8), B(0.05, -1.1, 0.7, 0.1, 0.5, 0.96, "#6a4a30"), B(-0.1, -1.1, 0.4, 0.12, 0.4, 1.06, "#4a3020"), B(0.18, -1.05, 0.2, 0.08, 0.2, 1.06, "#f4e0e8"), B(0.3, -1.1, 0.07, 0.26, 0.07, 1.02, "#d23c3c")]
# la piscine : bassin bleu, rebord blanc, carrelage
def PIS(*p, ink=False): return dict(type="room", style="shop", furnish=False, wall="#bfe4ea", window_x=30, pieces=[B(0, -2.4, 5.2, 0.42, 3.6, 0, "#e8f4f8"), B(0, -2.4, 4.8, 0.05, 3.2, 0.42, "#3ab0e0", glow=0.15), *[B(x, -4.2, 0.05, 0.04, 3.4, 0.4, "#ffffff") for x in ()], P("text", 0, -4.3, text="PISCINE", y=2.7, w=2.2, h=0.5, color="#ffffff", stroke="#2a7aa0"), *([B(dx, dz, w, 0.03, d, 0.47 + 0.004 * i, c) for i, (dx, dz, w, d, c) in enumerate(((0.0, -1.7, 1.7, 1.0, "#1f7f86"), (0.65, -1.3, 0.8, 0.5, "#33415c"), (-0.75, -1.45, 0.7, 0.4, "#5a3820"), (0.2, -1.05, 0.5, 0.28, "#2fa4a8")))] if ink else []), *p])
def pot(x, z, y, c, s=1.0): return [B(x, z, 0.34 * s, 0.36 * s, 0.34 * s, y, "#c8ccd4"), B(x, z, 0.3 * s, 0.03, 0.3 * s, y + 0.36 * s, c), B(x, z + 0.175 * s, 0.3 * s, 0.18 * s, 0.01, y + 0.09 * s, c), B(x + 0.1 * s, z + 0.18 * s, 0.05 * s, 0.14 * s, 0.02, y + 0.26 * s, c)]
ETA = [B(0, -4.2, 2.6, 0.08, 0.6, 1.2, "#6b4226"), B(0, -4.2, 2.6, 0.08, 0.6, 2.05, "#6b4226"), B(0, -4.42, 2.6, 2.6, 0.06, 0.2, "#4a2e1a"), *[B(sx * 1.3, -4.2, 0.1, 2.7, 0.62, 0.2, "#6b4226") for sx in (-1, 1)], B(0, -4.2, 2.7, 0.1, 0.64, 2.9, "#6b4226")]
POTS = [*pot(-0.8, -4.05, 1.28, "#2fa4a8", 1.2), *pot(0, -4.05, 1.28, "#f2c79b", 1.2), *pot(0.8, -4.05, 1.28, "#5a3820", 1.2), *pot(-0.45, -4.05, 2.13, "#33415c", 1.2), *pot(0.45, -4.05, 2.13, "#d8563a", 1.2)]
ARM = lambda *p, **k: R("home", *ETA, *p, bare=True, wall="#8a7a9a", window_x=30, **k)
DERN = [B(0, -1.0, 1.1, 1.15, 0.9, 0.7, "#5a5e68"), B(0, -1.0, 1.16, 0.12, 0.96, 1.85, "#3a3e48"), B(0, -0.53, 1.0, 0.72, 0.02, 0.86, "#e8e4d8"), B(0, -1.0, 0.2, 1.3, 1.0, 0.68, "#c8a83a"), B(0, -0.44, 0.26, 0.24, 0.1, 1.56, "#ffc83a"), *[B(sx * 0.09, -0.46, 0.05, 0.16, 0.05, 1.8, "#c8ccd4") for sx in (-1, 1)], B(0, -0.46, 0.23, 0.05, 0.05, 1.94, "#c8ccd4")]
DERN = [d for d in DERN if d.get("h") != 1.3]
shot(0, rue(), "OVERCAST", [A("moi_g", [0, 0], face="cry", do="sad")], C("medium", "moi_g", yaw=0, angle="straight"), [HOOK("TOUT GRIS ?!", 135)], [N("sting", gain=0.6)])
shot("D'abord les chaussures", rue(), "DAY_SUN", [A("moi_chau", [0, 0], face="worried", do="idle")], C("full", "moi_chau", yaw=0), [], [N("tick", "les chaussures")])
shot("Puis le pull", rue(), "DAY_SUN", [A("moi_pull", [0, 0], face="sad", do="sad")], C("full", "moi_pull", yaw=0), [], [N("tick", "Puis le pull")])
shot("Et si tu pleures", rue(), "OVERCAST", [A("moi_g", [0, 0], face="cry", do="sad")], C("close", "moi_g", yaw=0), [F("rain", on="moi_g")], [N("thud", "tout gris")])
shot("Le boulanger a raté", R("bakery", *GAT), "INDOOR_WARM", [A("boulanger_g", [0, -2.1], do="facepalm", face="cry")], X([0.2, 1.9, 1.6], [0, 1.45, -1.8], [0.1, 1.85, 1.1], fov=48), [], [N("thud", "un gâteau"), N("boing", "jusqu'au dessert")])
shot("Léa a perdu", rue(), "OVERCAST", [A("lea_g", [0, 0], do="look_around", face="cry")], C("medium", "lea_g", yaw=0), [], [N("heartbeat", "son chien")])
shot("Le soir il", rue(*dog(0.55, -0.6)), "GOLDEN", [A("lea", [-0.45, -0.3], yaw=30, do="cheer", face="laugh")], X([0.0, 1.5, 3.4], [0.05, 0.9, -0.5], [0.0, 1.45, 2.9], fov=46), [F("sparkles"), F("hearts")], [N("magic", "il est revenu")])
shot("Même une en trop", rue(), "GOLDEN", [A("lea_v", [0, 0], face="confused", do="shrug")], C("close", "lea_v", yaw=0), [], [N("boing", "une en trop")])
shot("Et Mamie Rose est", rue(), "DAY_SUN", [A("mamie_v", [0, 0], do="hands_hips", face="proud")], C("medium", "mamie_v", yaw=0), [], [N("pop", "violette")])
shot("Elle n'a pas", dict(type="field"), "DAY_SUN", [A("mamie_v", [-1.6, 0], to=[1.4, 0], speed=1.5, do="run", face="laugh")], C("full", [0, 0], yaw=0), [F("dust")], [N("boing", "d'être triste")])
shot("Une seule règle", rue(), "GOLDEN", [A("maman", [0.35, -0.4], yaw=-40, do="reach", face="love"), A("lea_g", [-0.38, -0.15], yaw=40, face="smile")], C("medium", [0, -0.3], yaw=0, dist=1.3), [F("hearts"), F("sparkles", "dans ses bras")], [N("chime", "dans ses bras")])
shot("Moi je n'ai", SAL(), "INDOOR_WARM", [A("moi", [0, -1.6], face="smug", do="hands_hips")], C("medium", "moi", yaw=0), [], [N("thud", "Jamais")])
shot("Mais hier à", PIS(), "DAY_SUN", [A("moi", [-0.55, -0.3], yaw=140, do="jump", face="happy")], X([0.9, 1.9, 3.4], [-0.25, 1.05, -1.4], [0.7, 1.8, 2.9], fov=52), [F("sparkles", "j'ai plongé")], [N("boing", "j'ai plongé")])
shot("Et quand je suis", PIS(ink=True), "INDOOR_COOL", [A("lea", [-0.78, -0.25], yaw=150, do="scared", face="shocked"), A("moi_coule", [0, -2.0], y=-0.3, face="surprised")], X([0.5, 1.9, 2.8], [-0.2, 0.95, -1.7], [0.4, 1.8, 2.3], fov=50), [], [N("tick", "me regardait")])
shot("Mon bleu coulait", PIS(ink=True), "INDOOR_COOL", [], X([0.4, 2.0, 0.6], [0, 0.45, -1.5], [0.2, 1.7, 0.0], fov=46), [], [N("sting", "dans l'eau")])
shot("C'était de la peinture", PIS(ink=True), "INDOOR_COOL", [A("moi_g", [0, -2.0], y=-0.3, face="shocked")], X([0.1, 1.5, 0.4], [0, 1.15, -2.0], [0.05, 1.45, -0.3], fov=46), [], [N("heartbeat", "j'étais gris")])
shot("J'ai couru chez", rue(), "OVERCAST", [A("moi_g", [-2.4, 0.3], to=[2.6, 0.3], speed=3.8, do="run", face="scared")], C("full", "moi_g", yaw=0, dist=1.1), [F("dust", on="moi_g")])
shot("Dans l'armoire de", ARM(*POTS), "INDOOR_COOL", [A("moi_g", [0.6, -2.7], yaw=190, do="idle")], X([-0.5, 1.8, 0.6], [0, 1.7, -4.0], [-0.3, 1.8, -0.3], fov=48), [], [N("creak", "l'armoire")])
shot("Bleu Beige Marron", ARM(*POTS), "INDOOR_WARM", [], X([-0.7, 1.75, -1.9], [-0.7, 1.55, -4.0], [0.7, 1.75, -1.9], [0.7, 1.55, -4.0]), [], [N("tick", "Bleu Beige"), N("tick", "Beige"), N("tick", "Marron"), N("sting", "mes couleurs")])
PIN = {"type": "box", "w": 0.07, "h": 0.5, "d": 0.07, "color": "#2fa4a8"}
shot("Maman tu me peins", SAL(), "INDOOR_COOL", [A("moi_g", [0, -1.6], do="talk", face="cry", talk=True)], C("close", "moi_g", yaw=0), [], [N("heartbeat", "tu me peins")])
shot("Toutes les nuits", SAL(night=True), "NIGHT", [A("maman", [0, -1.7], do="hold", holds=PIN, face="sad", talk=True)], C("medium", "maman", yaw=0), [], [N("thud", "Depuis un an")])
shot("Mais je ne suis", SAL(), "INDOOR_COOL", [A("moi_g", [0, -1.6], do="shrug", face="angry", talk=True)], C("medium", "moi_g", yaw=0), [], [N("tick", "pas triste")])
shot("Elle m'a serré", SAL(), "INDOOR_COOL", [A("maman", [0.35, -1.75], yaw=-40, do="reach", face="cry"), A("moi_g", [-0.38, -1.5], yaw=40, face="sad")], C("medium", [0, -1.6], yaw=0, dist=1.25), [F("hearts")], [N("chime", "Très fort"), N("thud", "resté gris")])
shot("Si mon cœur", SAL(), "DARK", [A("maman", [0, -1.7], do="talk", face="cry", talk=True)], C("close", "maman", yaw=0), [], [N("sting", "plus pourquoi")])
shot("Au fond de", ARM(*pot(0, -4.05, 1.28, "#8a8a90", 1.5)), "INDOOR_COOL", [], X([0.6, 1.8, -0.6], [0, 1.6, -4.0], [0.2, 1.75, -2.2], fov=46), [], [N("creak", "un dernier pot")])
shot("Fermé à clé", R("home", *DERN, bare=True, night=True, wall="#5a4a6a", window_x=30), "DARK", [], X([0.6, 1.8, 1.6], [0, 1.4, -0.8], [0.4, 1.75, 1.1], fov=44), [], [N("click", "à clé")])
shot("Et dessus il", R("home", *DERN, TXT("NE JAMAIS", 0, -0.5, 1.34, 0.9, 0.2, "#c8202c", "#e8e4d8"), TXT("LUI RENDRE", 0, -0.5, 1.06, 0.92, 0.2, "#c8202c", "#e8e4d8"), bare=True, night=True, wall="#5a4a6a", window_x=30), "INDOOR_COOL", [], X([0.15, 1.45, 1.3], [0, 1.15, -0.5], [0.05, 1.4, 0.75], fov=44), [], [N("sting", "Ne jamais lui")])
shot("Abonne-toi", SAL(night=True), "SPOOKY", [A("moi_g", [0, -1.5], do="scared", face="scared")], C("close", "moi_g", yaw=0), [T("PARTIE 2 ?", "Abonne-toi", size=130)], [N("pop", "Abonne-toi")])
end("Ici, la tristesse enlève les couleurs 🎨 (Partie 1)", ["triste", "couleurs", "chaussures", "pull", "gris", "chien", "trop", "violette", "règle", "bras", "Jamais", "bleu", "peinture", "pots", "peins", "nuits", "pourquoi", "clé", "rendre", "Abonne-toi"])
