import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import *
CAST["petitpapi"] = {"skin": "#e0a878", "shirt": "#4a7a3a", "shirt_detail": "vest", "shirt2": "#5a3a22", "pants": "#4a4a4a", "hair": {"style": "short", "color": "#3a2a1a"}, "glasses": True, "kid": True}
CAST["ombre"] = {"skin": "#1a1a22", "shirt": "#14141c", "shirt_detail": "hoodie", "pants": "#14141c", "hair": {"style": "spiky", "color": "#0a0a10"}, "kid": True}
S = []
def shot(w, **k): S.append(dict(w=w, **k))
GOLD = dict(color="#c8963a", lock=True, glow="#ffd84a")
OTHER = dict(wall="#3a3a6a", night=True)
DOORCAM = {"from": [0.3, 1.4, -0.2], "to": [0.3, 1.1, -4.3], "fov": 46, "end": {"from": [0.3, 1.35, -1.2], "to": [0.3, 1.1, -4.3], "fov": 44}}
# hook + rappel
shot(0, set=room("home", **OTHER), look="DARK", actors=[A("moi", [0, -2.0], face="scared", do="scared")], cam={"size": "close", "on": "moi", "move": "push_in"},
     fx=[{"type": "title", "t": 0, "dur": 2.4, "text": "N'OUVRE PAS", "y": 0.16, "size": 140}], sfx=[{"w": 0, "kind": "heartbeat"}])
shot(W("Hier soir"), set=room("home", night=True, pieces=[door(**GOLD, open=0.85)]), look="DARK", actors=[A("moi", [-0.3, -1.6], to=[0.2, -3.6], yaw=170, face="determined", holds="key")],
     cam={"from": [-1.1, 1.35, 0.8], "to": [0.15, 1.0, -4.3], "fov": 44, "end": {"from": [-0.7, 1.3, -0.4], "to": [0.15, 1.0, -4.3], "fov": 40}}, sfx=[{"w": W("refermée"), "kind": "crash"}],
     fx=[{"type": "shake", "w": W("refermée"), "dur": 0.4, "amount": 0.05}])
shot(W("Quelqu'un frappait"), set=room("home", **OTHER, pieces=[door(**GOLD, open=0.0)]), look="DARK", cam=DOORCAM,
     sfx=[{"w": W("Quelqu'un frappait") + 1, "kind": "thud"}], fx=[{"type": "shake", "w": W("Quelqu'un frappait") + 1, "dur": 0.2, "amount": 0.04}])
shot(W("Et il avait ma voix"), set=room("home", night=True, pieces=[door(**GOLD, open=0.0)]), look="SPOOKY", actors=[A("ombre", [0.3, -3.3], yaw=0, face="evil")],
     cam={"size": "full", "on": [0.3, -3.5], "angle": "low", "move": "push_in"}, sfx=[{"w": W("Et il avait ma voix") + 3, "kind": "sting", "gain": 0.6}])
# explication
shot(W("N'ouvre pas"), set=room("home", **OTHER), look="NIGHT", actors=[A("petitpapi", [0, -2.2], do="talk", face="scared", talk=True)], cam={"size": "close", "on": "petitpapi", "move": "push_in"})
shot(W("Il m'a expliqué"), set=room("home", **OTHER), look="NIGHT", actors=[A("petitpapi", [-0.6, -2.2], face_to="moi", do="talk", talk=True, face="sad"), A("moi", [0.6, -2.0], face_to="petitpapi", face="worried")],
     cam={"size": "full", "on": ["petitpapi", "moi"], "move": "push_in"})
shot(W("il se coupe en deux"), set=room("home", night=True, pieces=[door(**GOLD, open=0.9)]), look="DREAM", actors=[A("moi", [-0.5, -2.6], yaw=10, face="neutral"), A("ombre", [0.9, -2.6], yaw=-10, face="neutral")],
     cam={"size": "full", "on": [0.2, -2.8], "move": "pull_out"}, fx=[{"type": "flash", "w": W("il se coupe en deux") + 3, "dur": 0.3}, {"type": "sparkles"}], sfx=[{"w": W("il se coupe en deux") + 3, "kind": "magic"}])
shot(W("L'autre rentre"), set=dict(type="street"), look="GOLDEN", actors=[A("ombre", [0, -6.5], to=[0.4, -8.4], yaw=180, do="walk", face="smug")], cam={"size": "wide", "on": [0.3, -8.4], "move": "push_in"})
shot(W("Et la famille ne voit"), set=room("home"), look="INDOOR_WARM", actors=[A("maman", [-0.6, -2.2], face_to="ombre", face="smile"), A("ombre", [0.6, -2.0], face_to="maman", face="smug")],
     cam={"size": "full", "on": [0, -2.1], "move": "push_in"}, sfx=[{"w": W("différence"), "kind": "sting", "gain": 0.6}])
shot(W("Alors celui qui frappe"), set=room("home", **OTHER), look="NIGHT", actors=[A("moi", [0, -2.0], do="talk", face="shocked", talk=True)], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(W("Le petit Papi a hoché"), set=room("home", **OTHER), look="NIGHT", actors=[A("petitpapi", [0, -2.2], do="nod", face="sad", talk=True)], cam={"size": "close", "on": "petitpapi", "move": "push_in"})
shot(W("Et toi tu restes"), set=room("home", **OTHER), look="NIGHT", actors=[A("petitpapi", [-0.4, -2.3], face="sad"), A("moi", [0.5, -2.0], face="scared")], cam={"size": "full", "on": [0, -2.2], "move": "pull_out"},
     fx=[{"type": "snow"}])
# toc toc
shot(W("Toc"), set=room("home", **OTHER, pieces=[door(**GOLD, open=0.0)]), look="DARK", cam=DOORCAM,
     fx=[{"type": "shake", "w": W("Toc"), "dur": 0.2, "amount": 0.05}, {"type": "shake", "w": W("Toc") + 1, "dur": 0.2, "amount": 0.05}, {"type": "shake", "w": W("Toc") + 2, "dur": 0.25, "amount": 0.06}],
     sfx=[{"w": W("Toc"), "kind": "thud"}, {"w": W("Toc") + 1, "kind": "thud"}, {"w": W("Toc") + 2, "kind": "thud", "gain": 1.2}])
shot(W("Laisse-moi entrer"), set=room("home", night=True, pieces=[door(**GOLD, open=0.0)]), look="SPOOKY", actors=[A("ombre", [0.3, -3.0], yaw=0, do="talk", talk=True, face="smile")],
     cam={"size": "medium", "on": "ombre", "move": "push_in"}, sfx=[{"w": W("Maman nous attend"), "kind": "heartbeat"}])
shot(W("Et de très loin"), set=room("home"), look="INDOOR_COOL", actors=[A("maman", [0, -2.0], do="look_around", face="worried", talk=True)], cam={"size": "medium", "on": "maman", "move": "push_in"})
shot(W("Et le vieux Papi"), set=room("home"), look="INDOOR_COOL", actors=[A("papi", [0, -2.2], do="knock", face="worried")], cam={"size": "medium", "on": "papi", "move": "push_in"},
     sfx=[{"w": W("canne"), "kind": "thud"}])
# la fenêtre
shot(W("Il y a une autre sortie"), set=room("home", **OTHER), look="NIGHT", actors=[A("petitpapi", [0, -2.2], do="point_up", face="determined", talk=True)], cam={"size": "medium", "on": "petitpapi", "move": "push_in"})
shot(W("Mais elle ne s'ouvre"), set=room("home", **OTHER), look="NIGHT", actors=[A("moi", [0, -2.0], do="hold_up", holds="key", face="worried")], cam={"size": "close", "on": "moi", "move": "push_in"},
     fx=[{"type": "sparkles"}], sfx=[{"w": W("Mais elle ne s'ouvre"), "kind": "chime"}])
shot(W("J'ai regardé ma clé"), set=room("home", **OTHER), look="NIGHT", actors=[A("moi", [0.5, -1.6], face="sad", holds="key", face_to="petitpapi"), A("petitpapi", [-0.7, -2.6], face="sad", do="sit")],
     cam={"size": "full", "on": [-0.1, -2.2], "move": "creep"})
shot(W("Encore cinquante ans"), set=room("home", **OTHER), look="NIGHT", actors=[A("petitpapi", [0, -2.2], face="sad", do="sad")], cam={"size": "close", "on": "petitpapi", "move": "push_in"})
shot(W("Alors j'ai eu une idée"), set=room("home", **OTHER), look="NIGHT", actors=[A("moi", [0, -2.0], do="think", face="determined")], cam={"size": "close", "on": "moi", "move": "push_in"},
     sfx=[{"w": W("folle"), "kind": "ding"}])
shot(W("J'ai pris sa main"), set=room("home", **OTHER), look="NIGHT", actors=[A("moi", [0.4, -2.0], face_to="petitpapi", do="give", face="determined", talk=True), A("petitpapi", [-0.5, -2.2], face_to="moi", face="surprised")],
     cam={"size": "full", "on": [0, -2.1], "move": "push_in"})
shot(W("J'ai tourné la poignée"), set=room("home", **OTHER, pieces=[door(**GOLD, open=0.0)]), look="NIGHT", actors=[A("moi", [0.2, -3.5], yaw=180, do="turn_key", face="determined")],
     cam={"from": [-0.9, 1.5, -0.6], "to": [0.3, 1.1, -4.3], "fov": 44}, sfx=[{"w": W("J'ai tourné la poignée") + 3, "kind": "click"}])
shot(W("La porte s'est ouverte"), set=room("home", night=True, pieces=[door(**GOLD, open=1.0)]), look="DREAM", cam={"from": [0.3, 1.4, -0.4], "to": [0.3, 1.2, -4.3], "fov": 46, "end": {"from": [0.3, 1.35, -1.8], "to": [0.3, 1.2, -4.3], "fov": 42}},
     fx=[{"type": "flash", "w": W("La porte s'est ouverte") + 4, "dur": 0.35}, {"type": "sparkles"}], sfx=[{"w": W("La porte s'est ouverte") + 4, "kind": "whoosh"}])
shot(W("Et l'ombre"), set=room("home"), look="INDOOR_COOL", cam={"size": "wide", "on": [0, -2.5], "move": "pan_left"}, sfx=[{"w": W("n'était plus là"), "kind": "sting", "gain": 0.5}])
# retour
shot(W("Le couloir était vide"), set=room("home"), look="INDOOR_COOL", actors=[A("moi", [0, -1.8], do="look_around", face="worried")], cam={"size": "medium", "on": "moi", "move": "orbit_left"})
shot(W("Le petit Papi avait disparu"), set=room("home"), look="INDOOR_COOL", actors=[A("moi", [0, -2.0], face="sad", look=0.6)], cam={"size": "close", "on": "moi", "move": "push_in"})
shot(W("Et puis j'ai vu Maman"), set=room("home"), look="INDOOR_WARM", actors=[A("maman", [0.4, -3.2], yaw=0, face="smile")], cam={"size": "full", "on": "maman", "move": "creep"})
shot(W("Elle m'a souri"), set=room("home"), look="INDOOR_WARM", actors=[A("maman", [0, -2.0], face="happy")], cam={"size": "close", "on": "maman", "move": "push_in"})
shot(W("Trop parfait"), set=room("home"), look="SPOOKY", actors=[A("maman", [0, -2.0], face="evil")], cam={"size": "extreme", "on": "maman", "move": "push_in"}, sfx=[{"w": W("Trop parfait"), "kind": "sting"}])
shot(W("Te voilà enfin"), set=room("home"), look="INDOOR_WARM", actors=[A("maman", [0, -2.0], do="talk", talk=True, face="smile")], cam={"size": "medium", "on": "maman", "move": "push_in"})
shot(W("Ton frère"), set=room("home", pieces=[dict(type="table", at=[0, -2.6]), dict(type="chair", at=[0, -3.3])]), look="INDOOR_WARM", actors=[A("ombre", [0, -3.3], yaw=0, do="sit", face="evil")],
     cam={"size": "full", "on": [0, -3.0], "move": "push_in"}, sfx=[{"w": W("Ton frère"), "kind": "heartbeat"}])
shot(W("Je n'ai pas de frère"), set=room("home"), look="DARK", actors=[A("moi", [0, -2.0], face="shocked", do="scared")], cam={"size": "close", "on": "moi", "move": "push_in", "dist": 1.1},
     fx=[{"type": "flash", "w": W("frère", after=W("Je n'ai pas de")), "dur": 0.2}, {"type": "shake", "w": W("frère", after=W("Je n'ai pas de")), "dur": 0.4, "amount": 0.05}], sfx=[{"w": W("frère", after=W("Je n'ai pas de")), "kind": "crash"}])
shot(W("Abonne-toi"), set=room("home", pieces=[dict(type="table", at=[0, -2.6]), dict(type="chair", at=[0, -3.3])]), look="SPOOKY", actors=[A("ombre", [0, -3.3], yaw=0, do="sit", face="smug")],
     cam={"size": "full", "on": [0, -3.0], "move": "push_in"}, fx=[{"type": "title", "w": W("Abonne-toi"), "text": "PARTIE 4 ?", "y": 0.2, "size": 120}], sfx=[{"w": W("Abonne-toi"), "kind": "pop"}])
save("Ici, chaque maison a une porte interdite 🚪 (Partie 3)", S, ["moi", "petitpapi", "papi", "maman", "ombre"],
     ["porte", "ombre.", "voix.", "Papi", "Maman", "clé", "cinquante", "frère.", "parfait.", "Abonne-toi", "Toc."],
     {"mood": "mystery", "stop_at_word": W("Je n'ai pas de frère"), "level": 0.5})
