import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_new import *
H = {"skin": "#f4d0a8", "shirt": "#5ac8a8", "shirt_detail": "pajama", "shirt2": "#ffffff", "pants": "#5ac8a8", "shoes": "#f0b040", "hair": {"style": "spiky", "color": "#c84a1c"}, "freckles": True}
star(H, ("#c84a1c", "bun", "#e0a030"), bro={"skin": "#f4d0a8", "shirt": "#7a9af0", "shirt_detail": "star", "shirt2": "#ffe880", "pants": "#4a5a9a", "hair": {"style": "messy", "color": "#d8602a"}, "kid": True, "scale": 0.58})
CAST["papab"] = dict(CAST["papa"], hair={"style": "bald"})
def coin(x, z, y=0.02, s=1.0): return [B(x, z, 0.34 * s, 0.34 * s, 0.07 * s, y, "#ffc828"), B(x, z + 0.04 * s, 0.24 * s, 0.24 * s, 0.03, y + 0.05 * s, "#ffe070")]
def flat(x, z, y, s=1.0): return [B(x, z, 0.26 * s, 0.05 * s, 0.26 * s, y, "#ffc828"), B(x, z, 0.18 * s, 0.02, 0.18 * s, y + 0.05 * s, "#ffe070")]
PIL = B(0, -3.65, 0.9, 0.18, 0.5, 0.62, "#f8f8ff")
TOOTH = lambda x, y, z, s=1: [B(x, z, 0.26 * s, 0.2 * s, 0.2 * s, y + 0.1 * s, "#fffef4"), B(x - 0.07 * s, z, 0.09 * s, 0.14 * s, 0.14 * s, y, "#fffef4"), B(x + 0.07 * s, z, 0.09 * s, 0.14 * s, 0.14 * s, y, "#fffef4")]
FEE = {"skin": "#c8f0e8", "shirt": "#3a2a5a", "shirt_detail": "star", "shirt2": "#ffe880", "pants": "#3a2a5a", "dress": "#3a2a5a", "hair": {"style": "long", "color": "#e8e8ff"}, "scale": 0.8, "faceless": True}; CAST["fee"] = FEE
shot(0, NU(B(0, -1.2, 2.2, 0.5, 1.2, 0.5, "#8a8af0"), *TOOTH(0, 1.05, -1.1, 1.8), wall="#3a3a6a", night=True), "SPOOKY", [], X([0.3, 1.7, 2.2], [0, 1.2, -1.1], [0.1, 1.5, 1.2]), [HOOK("NEVER", 170, 0.08)], [N("sting", gain=0.6)])
shot("Everywhere else the Tooth", LIT(), "DREAM", [A("fee", [0, -1.8], do="float", face="smile")], up("fee", 0.35, 1.4), [F("sparkles", on="fee")], [N("magic", "Tooth Fairy"), N("ding", "a coin")])
shot("Here it's the same", LIT(), "DARK", [A("fee", [0, -1.8], do="float")], up("fee", 0.5, 1.0), [F("flash", "to stop", dur=0.2)], [N("sting", "when to stop")])
shot("Nobody told me", rue(P("crate", -1.1, -0.4), P("crate", 1.1, -0.6), P("crate", 1.1, -0.6, y_offset=0.75, scale=0.8)), "DAY_SUN", [A("moi", [0, 0], do="shrug", face="smile")], up("moi", 0.2, 1.35), [], [N("boing", "just moved")])
shot("So I lost a", LIT(*TOOTH(0.42, 1.25, -1.6, 0.7)), "INDOOR_WARM", [A("moi", [0, -1.8], do="hold_up", face="laugh")], up("moi", 0.3, 1.2), [F("sparkles")], [N("pop", "a tooth")])
shot("I put it under", LIT(), "DARK", [A("moi", [0, -2.8], y=0.55, do="lie", face="sleepy")], X([0.9, 2.1, 0.2], [0, 1.2, -3.0], [0.7, 2.0, -0.3]), [], [N("tick", "went to sleep")])
shot("In the morning there", LIT(*coin(0.35, -1.4, 0.55, 1.4)), "MORNING", [A("moi", [0, -2.2], face="amazed", do="cheer")], up("moi", 0.15, 1.25), [F("sparkles")], [N("ding", "gold coin"), N("chime", "so happy")])
shot("Then I went downstairs", SAL(), "INDOOR_WARM", [A("moi", [0, -1.9], do="walk", speed=0.1, face="confused")], up("moi"), [], [N("tick", "went downstairs")])
PILE = [q for i in range(5) for j in range(4) for q in flat(-0.42 + 0.21 * i, -1.86 + 0.2 * j, 0.62 + 0.09 * ((i * 3 + j) % 3), 0.7)]; SEAT = [B(0, -1.55, 1.3, 0.14, 1.0, 0.48, "#8a4a2a"), B(0, -2.1, 1.3, 1.3, 0.14, 0.5, "#8a4a2a"), *[B(k * 0.72, -1.55, 0.16, 0.5, 1.0, 0.48, "#6a3820") for k in (-1, 1)], *[B(k * 0.55, -1.2, 0.12, 0.48, 0.12, 0, "#6a3820") for k in (-1, 1)]]
shot("There was a coin", R("home", *SEAT, *PILE), "INDOOR_WARM", [], X([0.6, 2.2, 1.0], [0, 0.8, -1.6], [0.4, 2.0, 0.4]), [], [N("ding", "Grandpa's chair")])
shot("Twenty-eight coins actually", R("home", *SEAT, *PILE), "INDOOR_WARM", [], X([0.2, 1.9, 0.0], [0, 0.7, -1.6], [0.1, 1.7, -0.5]), [T("28", y=0.12, size=190)], [N("ding", "Twenty-eight")])
shot("And Grandpa was looking", SAL(), "INDOOR_WARM", [A("papi", [0, -1.9], do="look_around", face="confused")], cl("papi", 1.2), [], [N("boing", "his teeth")])
shot("We laughed He laughed", SAL(), "INDOOR_WARM", [A("moi", [-0.55, -1.7], yaw=30, do="laugh", face="laugh"), A("papi", [0.55, -2.0], yaw=-30, do="laugh", face="laugh")], two(-1.9, 1.5, 0.25), [], [N("pop", "He laughed too"), N("tick", "very weird")])
shot("The next night she", NOIR(), "DARK", [A("fee", [0, -2.4], do="float")], up("fee", 0.35, 1.5), [F("sparkles")], [N("sting", "came back")])
shot("This time there was", NU(B(0, -1.2, 1.7, 0.7, 0.7, 0, "#c8a070"), B(0, -1.1, 0.8, 0.05, 0.16, 0.7, "#3a5ac8"), *[B(-0.35 + 0.07 * i, -0.98, 0.03, 0.05, 0.16, 0.7, "#3a5ac8") for i in range(11)], *flat(0.1, -1.1, 0.76, 1.3), wall="#a8d0d8"), "MORNING", [], X([0.4, 1.7, 0.8], [0, 0.75, -1.1], [0.2, 1.4, 0.1]), [], [N("ding", "on the comb")])
shot("And Dad was bald", NU(wall="#a8d0d8"), "MORNING", [A("papab", [0, -1.8], do="scared", face="shocked")], cl("papab", 1.2), [F("shake", dur=0.3, amount=0.03)], [N("boing", "was bald")])
CAT = [B(0, -1.5, 0.7, 0.36, 0.34, 0.24, "#e89a3a"), B(-0.42, -1.5, 0.36, 0.34, 0.34, 0.46, "#e89a3a"), *[B(-0.42 + dx, -1.5, 0.1, 0.13, 0.08, 0.8, "#c8782a") for dx in (-0.12, 0.12)], *[B(dx, -1.5 + dz, 0.12, 0.26, 0.12, 0, "#c8782a") for dx in (-0.25, 0.25) for dz in (-0.1, 0.1)], *[B(-0.42 + dx, -1.32, 0.06, 0.08, 0.02, 0.64, "#1a1a1a") for dx in (-0.08, 0.08)], B(-0.42, -1.32, 0.06, 0.04, 0.03, 0.57, "#f07a8a"), *[B(dx, -1.5, 0.07, 0.37, 0.35, 0.24, "#c8782a") for dx in (-0.1, 0.1)]]
shot("The next night there", SAL(*CAT, *flat(0.56, -1.4, 0.02, 1.4)), "INDOOR_WARM", [], X([0.4, 1.2, 1.3], [0.12, 0.45, -1.5], [0.3, 1.0, 0.6]), [], [N("ding", "where the cat's"), N("boing", "used to be")])
NOTE = lambda ls, c="#f8f4e0", s=0.2: NU(B(0, -1.0, 1.5, 1.6, 0.05, 0.75, c), *[TXT(t, 0, -0.96, 2.08 - (s + 0.1) * i, 1.34, s, "#1a1a2a") for i, t in enumerate(ls)], wall="#4a4a6a", night=True)
NC = X([0.1, 1.6, 2.2], [0, 1.52, -1.0], [0.05, 1.55, 1.6])
shot("So I put a", LIT(), "DARK", [A("moi", [0, -1.8], do="hold", holds="letter", face="determined")], up("moi", 0.15), [], [N("tick", "under my pillow")])
shot("Please stop We don't", NOTE(("PLEASE STOP.", "WE DON'T WANT", "TO SELL", "ANYTHING ELSE")), "INDOOR_WARM", [], NC, [], [N("tick", "Please stop")])
shot("And in the morning", LIT(B(0, -2.3, 0.5, 0.03, 0.4, 0.86, "#1c1c2a")), "MORNING", [A("moi", [0, -1.7], yaw=160, do="bow", face="surprised")], X([1.0, 1.8, -0.2], [0, 0.9, -2.2], [0.7, 1.7, -0.7]), [], [N("sting", "another one")])
shot("In very small letters", NOTE(("dear customer", "you opened", "an account"), "#d8d0f0", 0.13), "INDOOR_COOL", [], NC, [], [N("tick", "small letters")])
shot("Dear customer You opened", NOTE(("DEAR CUSTOMER,", "YOU OPENED", "AN ACCOUNT."), "#d8d0f0"), "SPOOKY", [], X([0.1, 1.7, 1.9], [0, 1.75, -1.0], [0.05, 1.7, 1.2]), [], [N("thud", "an account")])
shot("You can close it", NOTE(("DEAR CUSTOMER,", "YOU OPENED", "AN ACCOUNT.", "ONE LAST PAYMENT"), "#d8d0f0"), "SPOOKY", [], X([0.1, 1.6, 2.0], [0, 1.5, -1.0], [0.05, 1.5, 1.6]), [], [N("sting", "last payment")])
shot("And next to the", LIT(B(0.0, -1.9, 1.3, 1.3, 0.16, 0.1, "#ffc828"), B(0.0, -1.8, 1.0, 1.0, 0.06, 0.25, "#ffe070")), "SPOOKY", [A("moi", [-0.85, -1.4], yaw=40, face="shocked")], X([0.2, 1.5, 2.8], [-0.2, 0.95, -1.7], [0.1, 1.4, 2.2]), [F("sparkles")], [N("ding", "biggest coin")])
shot("I ran to my", dict(type="room", style="hall", furnish=False, wall="#6a6a80", wall_texture="plaster", floor="#4a4a56", night=True, window_x=30, pieces=[]), "DARK", [A("moi", [-1.6, -1.6], to=[1.8, -1.6], do="run", speed=2.6, face="scared")], C("full", "moi", yaw=0, dist=1.2), [], [N("thud", "I ran")])
shot("The bed was empty", LIT(), "DARK", [], X([0.7, 2.3, 0.4], [0, 0.8, -3.0], [0.4, 2.1, -0.4]), [F("shake", dur=0.3, amount=0.03)], [N("sting", "was empty")])
shot("And his pillow was", LIT(), "DARK", [A("moi", [0.9, -2.6], yaw=-120, do="reach", face="cry")], X([-0.8, 1.8, -1.0], [0.2, 0.9, -3.2], [-0.6, 1.6, -1.5]), [], [N("heartbeat", "still warm"), N("heartbeat", "still warm", offset=0.7)])
end_card(NOIR(), "SPOOKY", [A("fee", [0.4, -2.2], do="float"), A("bro", [-0.6, -2.0], face="sleepy", yaw=20)], two(-2.1, 1.5, 0.3))
done("Here, never put your tooth under your pillow 🦷 (Part 1)", ["tooth", "pillow", "coin", "stop", "Twenty-eight", "teeth", "weird", "comb", "bald", "tail", "small", "account", "last", "payment", "biggest", "empty", "warm", "Subscribe"])
