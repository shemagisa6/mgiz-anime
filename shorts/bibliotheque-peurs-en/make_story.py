import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f7dcc0", "shirt": "#4ab0c8", "shirt_detail": "hoodie", "pants": "#3a3a4a", "shoes": "#ffd23a", "hair": {"style": "spiky", "color": "#e8c050"}}, ("#e8c050", "bob", "#8a6ac0"),
     bib={"skin": "#e8d8c8", "shirt": "#4a3a5a", "shirt_detail": "buttons", "shirt2": "#c8a050", "pants": "#2a2234", "hair": {"style": "bun", "color": "#6a6070"}, "glasses": True})
SHV = lambda *p, **k: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#4a3a34", wall_texture="plaster", floor="#4a2e20", pieces=[B(x, -3.9, 1.5, 0.08, 0.5, y, "#5a3a24") for x in (-1.6, 0, 1.6) for y in (0.45, 1.15, 1.85, 2.55)] + [B(-2.2 + 0.27 * i, -3.85, 0.18, 0.44 + 0.04 * (i % 3), 0.34, 0.53 + 0.7 * (i % 4), ("#8a3a3a", "#3a5a8a", "#4a7a4a", "#c8a050", "#6a4a8a")[i % 5]) for i in range(17)] + list(p), **k)
BOOK = lambda t, c="#8a2a3a", t2="": [B(0, -1.0, 1.3, 1.7, 0.2, 0.55, c), B(0, -0.98, 1.22, 1.62, 0.2, 0.59, c), *[TXT(x, 0, -0.86, 1.75 - 0.36 * i, 1.12, 0.24, "#ffe0a0") for i, x in enumerate(t)]]
LOOKS = {"SHV": "INDOOR_WARM"}
ZS = {"SHV": -2.2}
go('''
In this town, the library lends out ^fears. | SHV() | bib@0,-2.2 smile * | up | hook "FEARS TO LEND" ; tick ; sting@fears
You're scared of dogs? You bring it back. They put it on a ^shelf. | CL(*BOOK(["DOGS"])) | | at 0,1.3,-1 3.6 | tick@dogs ; thud@shelf
And you go home, and you're not scared ^anymore. | rue(*cat(0.5, 0.4, 0, 1.3, "#a87a4a", "#f4ecd8")) | moi@-.3,0 happy | at 0,1.1,0 4.0 | chime ; hearts@anymore
The baker gave back spiders. Grandma gave back ^thunder. | SHV() | boulanger@-.5,-2.2 happy ; mamie@.5,-2.2 happy | two | tick@spiders ; bell@thunder
And the mayor gave back ^everything. | place() | maire happy cheer | up | ding@everything ; boing
He walked across the highway. He's in the ^hospital. | place() | maire confused | up | thud@highway ; boing@hospital

My little sister's scared of the ^dark. | LIT() | lea scared shiver | up | heartbeat@dark
So I took it to the ^library for her. | SHV() | moi@-.45,-2.0 smile r20 give ; bib@.45,-2.3 smile r-20 | two | tick@library
The lady looked at the book. She stopped ^smiling. | SHV() | bib@0,-2.2 worried bow | cl | heartbeat ; sting@smiling
"This isn't a fear," she said. "This is a ^warning." | SHV() | bib@0,-2.2 scared * | cl | heartbeat@fear ; sting@warning
"A ^what?" | SHV() | moi@0,-2.0 confused * | cl | boing@what
"Fears are about things that ^could be there. Look at the last page." | SHV() | bib@0,-2.2 scared * | cl .95 | heartbeat@could ; tick@page
I opened it. My sister had drawn our ^bedroom. | CL(B(0, -1.0, 1.6, 1.3, 0.05, 0.75, "#f8f4e0"), B(-0.35, -0.96, 0.6, 0.22, 0.02, 0.95, "#4a6ad0"), B(-0.35, -0.95, 0.16, 0.16, 0.02, 1.17, "#e8c050"), B(0.45, -0.96, 0.34, 0.8, 0.02, 0.95, "#8a5a34")) | | at 0,1.25,-1 4.1 | creak@opened ; heartbeat@bedroom
Her bed. The closet. And in the closet, she'd drawn ^eyes. | CL(B(0, -1.0, 1.6, 1.3, 0.05, 0.75, "#f8f4e0"), B(-0.35, -0.96, 0.6, 0.22, 0.02, 0.95, "#4a6ad0"), B(-0.35, -0.95, 0.16, 0.16, 0.02, 1.17, "#e8c050"), B(0.45, -0.96, 0.34, 0.8, 0.02, 0.95, "#1a1420"), *eyes(0.45, -0.94, 1.45, "#ff4a3a", 0.5)) | | at 0.42,1.3,-1 2.4 | tick@bed ; tick@closet ; sting@eyes ; shake@eyes
"Did she sleep there last ^night?" asked the lady. "Without this?" | SHV() | bib@0,-2.2 scared * | cl .9 | heartbeat@night ; sting@Without
I looked at my ^phone. Mom said: "She slept like a baby. She's still in bed." | SHV() | moi@0,-2.0 scared hold h=phone | up | click@phone ; heartbeat ; sting@still
Subscribe for ^part two! | LIT(*eyes(0, -3.6, 1.7, "#ff4a3a", 1.2)) | | at 0,1.4,-3 3.4 | "PART 2?" ; thud
''', "Here, the library lends out fears 📚 (Part 1)")
