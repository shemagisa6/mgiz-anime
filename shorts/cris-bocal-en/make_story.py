import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f7dcc0", "shirt": "#3a8a5a", "shirt_detail": "stripes", "shirt2": "#f0e0a0", "pants": "#5a4a7a", "shoes": "#2a2a2a", "hair": {"style": "messy", "color": "#8a4a1a"}, "freckles": True}, ("#8a4a1a", "bun", "#c86a8a"))
JAR = lambda x, z, y, c="#ff7a5a", s=1.0: [B(x, z, 0.34 * s, 0.4 * s, 0.34 * s, y, "#dfe8f4"), glow(x, z + 0.03 * s, 0.28 * s, 0.28 * s, 0.32 * s, y + 0.03 * s, c, 1.1), B(x, z, 0.28 * s, 0.09 * s, 0.28 * s, y + 0.4 * s, "#5a4634")]
CAVE = lambda *p, **k: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#4a4454", wall_texture="plaster", floor="#3a3440", pieces=[B(x, -4.0, 1.5, 0.08, 0.5, y, "#6a4a34") for x in (-1.6, 0, 1.6) for y in (0.5, 1.2, 1.9)] + [o for i in range(12) for o in JAR(-1.9 + 0.35 * i, -3.95, 0.58 + 0.7 * (i % 3), ("#ff7a5a", "#ffb04a", "#c87aff")[i % 3], .9)] + list(p), **k)
LOOKS = {"CAVE": "INDOOR_COOL"}
ZS = {"CAVE": -2.2}
go('''
In this town, we keep our screams in ^jars. | CAVE() | moi smile hold | up | hook "DON'T OPEN" ; pop ; sting@jars
You're angry? You take a jar. You ^scream. You close the lid. | CL(*JAR(0, -1.0, 1.0, "#ff7a5a", 1.7)) | | at 0,1.3,-1 2.7 | tick ; shake@scream ; click@lid
And after that, it's gone. You feel ^great. | rue() | maman happy | up | chime ; ding@great
So nobody yells here. The teacher's ^sweet. The baker sings. | rue() | prof@-.5 happy ; boulanger@.5 happy dance | two | chime@sweet ; boing@sings
Even the dogs are ^calm. | champ() | papi smile | up | chime@calm
And all the jars go down to the ^basement. | CAVE() | | at 0,1.4,-3.9 3.6 | creak@jars ; heartbeat@basement
My grandma's has a jar from every single ^Monday of her life. | KI() | mamie smug * | cl | tick ; boing@Monday

There's one rule. Never open somebody ^else's. | CAVE() | maman worried * point_up | up | heartbeat ; sting@else's
You don't know what's in there. You don't know how ^loud. | CAVE() | maman worried * | cl | creak@there ; heartbeat@loud
Yesterday, I was looking for the ^jam. | CAVE() | moi think | up | tick@jam
And way in the back, I found one with ^dust on it. And a label. | CL(*JAR(0, -1.0, 1.0, "#9ad0ff", 1.7), B(0, -0.68, 0.5, 0.2, 0.02, 1.15, "#f8f4e0")) | | at 0,1.3,-1 2.6 | heartbeat@back ; tick@dust ; sting@label
It had my name on it. In my mom's ^writing. | CAVE() | moi confused | cl | heartbeat@name ; sting@writing
And a date. Four years ^before I was born. | CAVE() | moi shocked | cl .95 | tick@date ; sting@before
I know the ^rule. I know. | CAVE() | moi worried | cl | heartbeat@rule
I just opened it a ^little bit. | CL(*JAR(0, -1.0, 1.0, "#9ad0ff", 1.7)) | | at 0,1.4,-1 1.9 | creak@opened ; heartbeat@little
And it wasn't a ^scream. | CAVE() | moi amazed | cl | heartbeat ; heartbeat@scream
It was a baby. ^Laughing. | CL(*JAR(0, -1.0, 1.0, "#ffe07a", 1.7)) | | at 0,1.4,-1 1.7 | chime@baby ; sting@Laughing
Behind me, somebody dropped a ^plate. | CAVE() | maman shocked | up | thud@plate ; shake@plate
"Close it," said my mom. "Close it before he ^hears." | CAVE() | maman scared * | cl .9 | heartbeat ; sting@hears
Subscribe for ^part two! | CAVE() | moi shocked | cl .85 | "PART 2?" ; thud
''', "Here, we keep our screams in jars 🫙 (Part 1)")
