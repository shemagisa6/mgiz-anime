import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["petitpapi"] = {"skin": "#e0a878", "shirt": "#4a7a3a", "shirt_detail": "vest", "shirt2": "#5a3a22", "pants": "#4a4a4a", "hair": {"style": "short", "color": "#3a2a1a"}, "glasses": True, "kid": True}
CAST["ombre"] = {"skin": "#1a1a22", "shirt": "#14141c", "shirt_detail": "hoodie", "pants": "#14141c", "hair": {"style": "spiky", "color": "#0a0a10"}, "kid": True}
S = []
def shot(w, **k): S.append(dict(w=w, **k))
GOLD = dict(color="#c8963a", lock=True, glow="#ffd84a")
OTHER = dict(wall="#3a3a6a", night=True)          # la chambre de l'autre côté
STARS = [{"type": "snow"}, {"type": "sparkles"}]
# rappel
shot(0, set=room("home", night=True, pieces=[door(**GOLD, open=0.75)]), look="DARK", actors=[A("moi", [-0.45, -2.7], yaw=170, do="scared", face="scared", holds="key")],
     cam={"from": [-1.1, 1.25, 0.6], "to": [0.15, 1.0, -4.3], "fov": 42, "end": {"from": [-0.85, 1.2, -0.3], "to": [0.15, 1.0, -4.3], "fov": 40}}, fx=[{"type": "sparkles"}],
     sfx=[{"w": 2, "kind": "creak"}])
shot(W("Une voix a dit"), set=room("home", night=True, pieces=[door(**GOLD, open=0.9)]), look="DARK", actors=[A("moi", [-0.3, -1.6], to=[0.2, -3.6], yaw=170, face="determined", holds="key")],
     cam={"from": [-1.1, 1.35, 0.8], "to": [0.15, 1.0, -4.3], "fov": 44, "end": {"from": [-0.7, 1.3, -0.4], "to": [0.15, 1.0, -4.3], "fov": 40}}, sfx=[{"w": W("Alors je suis entré"), "kind": "whoosh"}], fx=[{"type": "flash", "w": W("Alors je suis entré") + 2, "dur": 0.3}])
# la chambre miroir
shot(W("De l'autre côté"), set=room("home", **OTHER), look="NIGHT", cam={"from": [2.4, 2.2, 1.6], "to": [-2.2, 0.6, -2.8], "fov": 50, "end": {"from": [1.8, 1.9, 0.6], "to": [-2.6, 0.6, -2.9], "fov": 46}}, fx=[{"type": "fade_in", "dur": 0.4}] + STARS, sfx=[{"w": W("De l'autre côté"), "kind": "magic"}])
shot(W("Exactement la même"), set=room("home", **OTHER), look="NIGHT", actors=[A("moi", [0, -1.5], do="look_around", face="amazed")],
     cam={"size": "medium", "on": "moi", "move": "orbit_right"}, fx=[{"type": "sparkles"}])
shot(W("Sauf que dehors"), set=dict(type="street", night=True), look="NIGHT", cam={"size": "establishing", "on": [0, -6], "move": "crane_up"}, fx=[{"type": "snow"}, {"type": "fireflies"}])
# le garçon sur le lit
shot(W("Sur mon lit"), set=room("home", **OTHER), look="NIGHT", actors=[A("petitpapi", [-3.3, -2.6], yaw=40, do="idle", face="neutral")],
     cam={"size": "full", "on": [-3.0, -2.8], "move": "push_in"}, sfx=[{"w": W("Sur mon lit") + 4, "kind": "sting", "gain": 0.6}])
shot(W("Des lunettes rondes"), set=room("home", **OTHER), look="NIGHT", actors=[A("petitpapi", [0, -2.0], face="neutral")], cam={"size": "close", "on": "petitpapi", "move": "push_in"})
shot(W("Je connaissais ce gilet"), set=room("home", **OTHER), look="NIGHT", actors=[A("moi", [0, -2.0], face="shocked", do="scared")], cam={"size": "close", "on": "moi", "move": "push_in"},
     sfx=[{"w": W("C'était celui de Papi"), "kind": "heartbeat", "gain": 0.7}])
shot(W("C'était celui de Papi"), set=room("home", wall="#d8c8a0"), look="GOLDEN", actors=[A("papi", [0, -2.2], face="worried")], cam={"size": "medium", "on": "papi", "move": "push_in"},
     fx=[{"type": "tint", "color": "rgba(255,190,110,0.18)"}])
# Enfin
shot(W("Enfin il a dit"), set=room("home", **OTHER), look="NIGHT", actors=[A("petitpapi", [0, -2.4], face_to="moi", do="talk", face="smile", talk=True), A("moi", [0.35, -1.0], face_to="petitpapi", face="worried")],
     cam={"size": "medium", "on": "petitpapi", "ots": "moi"})
shot(W("Ça fait cinquante ans"), set=room("home", **OTHER), look="NIGHT", actors=[A("petitpapi", [0, -2.2], do="talk", face="sad", talk=True)], cam={"size": "close", "on": "petitpapi", "move": "push_in"})
shot(W("C'était Papi Mais petit"), set=room("home", **OTHER), look="NIGHT", actors=[A("petitpapi", [-0.6, -2.2], face_to="moi", face="sad"), A("moi", [0.6, -2.0], face_to="petitpapi", face="shocked")],
     cam={"size": "full", "on": ["petitpapi", "moi"], "move": "push_in"}, sfx=[{"w": W("Coincé ici"), "kind": "sting", "gain": 0.6}])
# Mais Papi est à la maison
shot(W("Mais Papi est à la maison"), set=room("home", **OTHER), look="NIGHT", actors=[A("moi", [0, -2.0], do="talk", face="confused", talk=True)], cam={"size": "medium", "on": "moi", "move": "push_in"})
shot(W("Il ferme ses volets"), set=dict(type="street"), look="OVERCAST", actors=[A("papi", [0.6, -8.6], yaw=0, face="worried", do="reach")], cam={"size": "wide", "on": [0.6, -9], "move": "push_in"},
     sfx=[{"w": W("Il ferme ses volets") + 2, "kind": "thud"}])
shot(W("Il a souri tout triste"), set=room("home", **OTHER), look="NIGHT", actors=[A("petitpapi", [0, -2.2], do="talk", face="sad", talk=True)], cam={"size": "close", "on": "petitpapi", "move": "push_in"})
shot(W("Moi je suis la partie"), set=room("home", **OTHER), look="NIGHT", actors=[A("petitpapi", [0, -2.2], do="sad", face="sad")],
     cam={"size": "full", "on": "petitpapi", "move": "pull_out"}, fx=[{"type": "sparkles"}])
shot(W("Tu ne reviens pas pareil"), set=room("home", night=True, pieces=[door(lock=True, color="#5a2a2a"), text("INTERDIT", y=2.45, w=1.6, h=0.45)]), look="INDOOR_WARM",
     cam={"from": [0.9, 1.6, -0.2], "to": [0.4, 1.5, -4.3], "fov": 44, "end": {"from": [0.8, 1.55, -1.2], "to": [0.4, 1.5, -4.3], "fov": 42}}, sfx=[{"w": W("Tu ne reviens pas pareil") + 3, "kind": "creak"}])
# la photo
shot(W("Il m'a montré un tiroir"), set=room("home", **OTHER), look="NIGHT", actors=[A("petitpapi", [2.6, -1.9], yaw=-40, do="point", face="neutral"), A("moi", [1.6, -1.4], face_to="petitpapi", face="confused")],
     cam={"size": "full", "on": [2.2, -1.6], "move": "push_in"})
shot(W("Maman à dix ans"), set=room("home", pieces=[door(**GOLD)]), look="DREAM", actors=[A("lea_maman", [1.3, -3.2], yaw=-25, do="hold", holds="key", face="amazed", look=-0.7)],
     cam={"size": "full", "on": [0.6, -3.6], "move": "creep"}, fx=[{"type": "tint", "color": "rgba(255,200,140,0.22)"}, {"type": "sparkles"}], sfx=[{"w": W("Maman à dix ans"), "kind": "chime"}])
shot(W("Maman savait"), set=room("home"), look="INDOOR_WARM", actors=[A("maman", [0, -2.0], face="worried", head_yaw=30)], cam={"size": "medium", "on": "maman", "move": "push_in"})
shot(W("Maman était déjà venue"), set=room("home", **OTHER), look="NIGHT", actors=[A("moi", [0, -2.0], face="sad", do="sad")], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(W("Pourquoi elle ne m'a"), set=room("home", **OTHER), look="NIGHT", actors=[A("moi", [0, -2.0], do="talk", face="worried", talk=True)], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(W("Parce qu'elle non plus"), set=room("home", **OTHER), look="NIGHT", actors=[A("petitpapi", [0, -2.2], do="talk", face="sad", talk=True)], cam={"size": "close", "on": "petitpapi", "angle": "low", "move": "push_in"},
     sfx=[{"w": W("pas ressortie entière"), "kind": "sting", "gain": 0.6}])
# ne laisse jamais la porte se fermer
shot(W("Puis le petit Papi"), set=room("home", **OTHER), look="NIGHT", actors=[A("petitpapi", [0, -2.2], do="scared", face="scared")], cam={"size": "close", "on": "petitpapi", "move": "push_in"},
     fx=[{"type": "flash", "w": W("Ne laisse jamais"), "dur": 0.2}], sfx=[{"w": W("Ne laisse jamais"), "kind": "sting"}])
shot(W("Jamais", after=W("Ne laisse jamais") + 2), set=room("home", **OTHER, pieces=[door(**GOLD, open=0.8)]), look="NIGHT", actors=[A("petitpapi", [1.4, -3.1], yaw=-30, do="point", face="scared", look=-0.7)],
     cam={"size": "full", "on": [0.7, -3.5], "move": "push_in"})
# CLAC
shot(W("Derrière moi"), set=room("home", **OTHER, pieces=[door(**GOLD, open=0.0)]), look="DARK", actors=[A("moi", [0.3, -2.4], yaw=0, do="scared", face="shocked")],
     cam={"size": "full", "on": [0.3, -2.9], "move": "push_in"},
     fx=[{"type": "shake", "w": W("clac"), "dur": 0.5, "amount": 0.07}, {"type": "flash", "w": W("clac"), "dur": 0.2}], sfx=[{"w": W("clac"), "kind": "crash"}])
shot(W("La porte s'est fermée"), set=room("home", **OTHER, pieces=[door(**GOLD, open=0.0)]), look="NIGHT", cam={"from": [0.6, 1.4, 0.4], "to": [0.3, 1.1, -4.3], "fov": 46, "end": {"from": [0.5, 1.35, -0.6], "to": [0.3, 1.1, -4.3], "fov": 44}},
     fx=[{"type": "dust"}])
shot(W("Le silence"), set=room("home", **OTHER), look="DARK", actors=[A("moi", [0, -2.0], face="scared"), A("petitpapi", [-1.0, -2.4], yaw=20, face="scared")], cam={"size": "full", "on": [-0.5, -2.2], "move": "creep"})
shot(W("quelqu'un a frappé"), set=room("home", **OTHER, pieces=[door(**GOLD, open=0.0)]), look="DARK",
     cam={"from": [0.3, 1.4, -0.2], "to": [0.3, 1.1, -4.3], "fov": 46, "end": {"from": [0.3, 1.35, -1.2], "to": [0.3, 1.1, -4.3], "fov": 44}},
     fx=[{"type": "shake", "w": W("trois fois"), "dur": 0.2, "amount": 0.04}, {"type": "shake", "w": W("trois fois") + 1, "dur": 0.25, "amount": 0.05}],
     sfx=[{"w": W("trois fois"), "kind": "thud"}, {"w": W("trois fois") + 1, "kind": "thud"}, {"w": W("trois fois") + 1, "kind": "thud", "gain": 1.2}])
shot(W("Une voix a dit", after=100), set=room("home", **OTHER), look="DARK", actors=[A("moi", [0, -2.0], face="scared", do="scared")], cam={"size": "close", "on": "moi", "move": "push_in", "dist": 1.1},
     sfx=[{"w": W("Laisse-moi entrer"), "kind": "heartbeat"}])
shot(W("C'était ma voix"), set=room("home", night=True, pieces=[door(**GOLD, open=0.0)]), look="SPOOKY", actors=[A("ombre", [0.3, -3.3], yaw=0, do="idle", face="evil")],
     cam={"size": "full", "on": [0.3, -3.5], "angle": "low", "move": "push_in"}, fx=[{"type": "shake", "w": W("C'était ma voix") + 2, "dur": 0.4, "amount": 0.04}], sfx=[{"w": W("C'était ma voix") + 2, "kind": "sting"}])
shot(W("Abonne-toi"), set=room("home", **OTHER, pieces=[door(**GOLD, open=0.0)]), look="DARK", actors=[A("moi", [0.3, -2.5], yaw=0, do="scared", face="scared")],
     cam={"size": "full", "on": [0.3, -3.0], "move": "push_in"},
     fx=[{"type": "title", "w": W("Abonne-toi"), "text": "PARTIE 3 ?", "y": 0.2, "size": 120}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
CAST["lea_maman"] = {"skin": "#f2c79b", "shirt": "#d8563a", "shirt_detail": "buttons", "shirt2": "#f4e0c0", "pants": "#3a3a5a", "hair": {"style": "long", "color": "#5a3820"}, "kid": True}
save("Ici, chaque maison a une porte interdite 🚪 (Partie 2)", S, ["moi", "petitpapi", "papi", "maman", "lea_maman", "ombre"],
     ["porte", "Papi.", "Papi", "Maman", "cinquante", "clé.", "gilet.", "Jamais.", "clac.", "voix.", "Abonne-toi", "trois"],
     {"mood": "mystery", "stop_at_word": W("Derrière moi"), "level": 0.5})
