import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#d8a078", "shirt": "#6a4ac8", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#e8c23a", "shoes": "#2a2a3a", "hair": {"style": "bob", "color": "#1a1218"}, "glasses": True}, ("#1a1218", "bun", "#3a8a9a"),
     gard={"skin": "#c8946a", "shirt": "#2a3a5a", "shirt_detail": "buttons", "shirt2": "#e8c23a", "pants": "#2a3a5a", "shoes": "#14141c", "hair": {"style": "short", "color": "#5a5a64"}, "hat": {"type": "cap", "color": "#2a3a5a"}},
     pet={"skin": "#d8a078", "shirt": "#6a4ac8", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#e8c23a", "shoes": "#2a2a3a", "hair": {"style": "bob", "color": "#1a1218"}, "glasses": True, "kid": True, "scale": .8, "fscale": .8})
FR = lambda *p, bg="#a8c8d8", **k: dict(type="room", style="hall", furnish=False, window_x=30, wall="#e8e4dc", wall_texture="plaster", floor="#8a6a4a", pieces=[B(0, -3.2, 2.1, 2.7, 0.1, 0.55, "#c8982a"), B(0, -3.13, 1.8, 2.4, 0.05, 0.7, bg), *p], **k)
MUS = lambda *p: dict(type="room", style="hall", furnish=False, window_x=30, wall="#e8e4dc", wall_texture="plaster", floor="#8a6a4a", pieces=[*[q for x, y, a, b, c in ((-0.85, 0.85, "#7a9ab8", "#e0b088", "#c8583a"), (0.85, 0.85, "#d8b8a0", "#8a5a3a", "#3a8a5a"), (-0.85, 2.7, "#b8d0b0", "#f0cca8", "#e8c23a"), (0.85, 2.7, "#c8a8d8", "#c8946a", "#3a5ab0"), (-2.6, 0.85, "#d8b8a0", "#e0b088", "#6a4ac8"), (2.6, 0.85, "#7a9ab8", "#f0cca8", "#e87a9a")) for q in (B(x, -3.6, 1.4, 1.65, 0.1, y, "#c8982a"), B(x, -3.53, 1.2, 1.45, 0.05, y + 0.1, a), B(x, -3.49, 0.42, 0.42, 0.04, y + 0.75, b), B(x - 0.1, -3.46, 0.06, 0.08, 0.03, y + 0.95, "#1a1a24"), B(x + 0.1, -3.46, 0.06, 0.08, 0.03, y + 0.95, "#1a1a24"), B(x, -3.49, 0.75, 0.62, 0.04, y + 0.12, c))], *p])
LOOKS = {"FR": "INDOOR_WARM", "MUS": "INDOOR_WARM", "FRN": "INDOOR_COOL"}
FRN = lambda *p: FR(B(0, -3.09, 1.8, 0.7, 0.03, 0.7, "#1e2a3a"), B(0, -3.06, 0.7, 0.08, 0.05, 1.35, "#6a4a34"), B(0, -3.07, 0.7, 0.75, 0.03, 1.4, "#54382a"), *p, bg="#3a4a68"); ZS = {"FR": -1.0, "FRN": -1.0, "MUS": -1.2}
go('''
In this town, there's a painting of ^everybody in the museum. | MUS() | | at 0,2.2,-3.5 8.2 | hook "FIND YOURS" ; chime ; sting@everybody
You're born, and it's just there. ^Nobody paints them. | MUS() | gard bored | up | tick@born ; heartbeat@Nobody
And they ^move. | FR() | pet@0,-2.7 y.72 smile wave | at 0,1.75,-3 5.6 | magic@move
They show you what you'll be doing in one ^minute. | MUS() | moi amazed | up | tick@doing ; sting@minute
The baker's painting is always eating a ^donut. | SHOP() | boulanger proud eat | up | boing@donut
The mayor visits his every morning. He's checking his ^hair. He wears a hat. | MUS() | maire proud | cl | tick@morning ; boing@hair
Mine's really boring. It's just me, looking at a ^painting. | FR() | pet@0,-2.7 y.72 bored | at 0,1.75,-3 5.6 | tick@boring ; boing@painting

On Tuesday, my school went on a ^trip there. | MUS() | prof@-.45 happy ; lea@.45 bored | two | bell@Tuesday ; tick@trip
So I went to say hi to ^myself. | FR() | pet@0,-2.7 y.72 smile | at 0,1.75,-3 5.6 | chime@myself
The painting was ^running. | FR() | pet@0,-2.7 y.72 scared run | at 0,1.75,-3 5.6 | thud@running ; heartbeat ; sting
"Huh," I said. "Why am I ^running?" | MUS() | moi confused * | cl | tick@Huh ; heartbeat@running
I looked at the painting next to it. That was Lucy. Lucy was running, ^too. | FR(bg="#d8b8a0") | lea@0,-2.7 y.72 scared run | at 0,1.75,-3 5.6 | thud@Lucy ; sting@too
The teacher was running. The guard was ^running. | FR(bg="#b8d0b0") | gard@0,-2.7 y.62 scared run | at 0,1.75,-3 5.6 | thud@teacher ; thud@guard ; shake@running
Every painting, in the whole ^museum. | MUS() | moi shocked look_around | up | heartbeat@Every ; heartbeat@museum
Except for ^one. | FRN() | | at 0,1.75,-3 5.6 | thud@Except ; sting@one
It was an old one. In the corner. It didn't have a ^name on it. | FRN() | | at 0,1.75,-3 5.6 | tick@corner ; heartbeat@name
And whoever was supposed to be in it had already climbed ^out. | FRN(B(0.5, -2.6, 0.5, 0.03, 0.3, 0.02, "#1a2238"), B(0.3, -2.0, 0.5, 0.03, 0.3, 0.02, "#1a2238"), B(0.7, -1.4, 0.5, 0.03, 0.3, 0.02, "#1a2238")) | | at 0.1,1.35,-2.8 6.2 | heartbeat@supposed ; creak@climbed ; sting@out
I had about forty ^seconds. | MUS() | moi scared | cl .9 | tick@forty ; tick@seconds ; tick ; heartbeat
Subscribe for ^part two! | FRN(*eyes(0, -2.95, 2.45, "#ffe040", 1.4)) | | at 0,1.8,-3 5 | "PART 2?" ; thud
''', "Here, your painting shows the next minute 🖼️ (Part 1)")
