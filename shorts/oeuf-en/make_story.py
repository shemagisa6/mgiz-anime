import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#c68a5a", "shirt": "#f0d040", "shirt_detail": "star", "shirt2": "#e84a4a", "pants": "#4a6a4a", "shoes": "#ffffff", "hair": {"style": "ponytail", "color": "#2a160c"}}, ("#2a160c", "long", "#6a8ad8"))
def EG(x=0, z=-1.8, y=0.94, s=1.0, c="#a8e0c0", d="#5ab08a", cr=0, e=None):   # a stacked-block egg with spots
    o = [B(x, z, w * s, 0.16 * s, w * s, y + i * 0.15 * s, c) for i, w in enumerate((0.42, 0.56, 0.62, 0.6, 0.5, 0.34))]
    o += [B(x + dx * s, z + 0.3 * s, 0.11 * s, 0.1 * s, 0.03, y + dy * s, d) for dx, dy in ((-0.16, 0.35), (0.14, 0.24), (0.1, 0.52), (-0.1, 0.6))]
    if cr: o += [B(x + (-0.2 + 0.1 * i) * s, z + 0.315 * s, 0.11 * s, 0.03, 0.03, y + (0.44 + 0.07 * (i % 2)) * s, "#14141c", rz=(32 if i % 2 else -32)) for i in range(5)]
    if e: o += [glow(x + sx * 0.12 * s, z + 0.33 * s, 0.1 * s, 0.1 * s, 0.02, y + 0.42 * s, e, 1.2) for sx in (-1, 1)]
    return o
go('''
In this town, every kid in second grade gets an ^egg. | ECO(*EG(0.42, -1.55, 0.86, 0.85)) | moi@-.3 amazed | at 0.02,1.35,-2.0 4.0 | hook "DON'T DROP IT" ; ding@second ; magic@egg
You keep it warm for thirty days. You ^talk to it. You don't drop it. | LIT(*EG(0.4, -1.5, 0.7, 0.85)) | moi@-.32,-2.1 love * | at 0.02,1.25,-1.8 3.9 | tick@warm ; chime@talk ; thud@drop
And whatever comes out is ^yours. Forever. | ECO() | prof smile | up | ding@yours ; magic@Forever
Kevin got a ^turtle. | champ(B(0, 0, 0.9, 0.34, 0.8, 0.14, "#4a8a3a"), B(0, 0, 0.66, 0.16, 0.56, 0.48, "#6ab04a"), B(0, 0.52, 0.34, 0.3, 0.32, 0.26, "#a8d880"), *[B(s * 0.34, t, 0.2, 0.18, 0.2, 0, "#a8d880") for s in (-1, 1) for t in (-0.26, 0.28)], *[B(s * 0.1, 0.69, 0.06, 0.08, 0.02, 0.4, "#14141c") for s in (-1, 1)]) | | at 0,0.5,0.2 2.8 | pop@turtle ; boing
Mia got something with six ^legs. She loves it. We don't ask. | champ(B(0, 0, 1.2, 0.3, 0.44, 0.5, "#8a5ac8"), B(0, 0.1, 0.5, 0.46, 0.5, 0.62, "#a87ae0"), *[B(x, 0.16, 0.08, 0.52, 0.08, 0, "#5a3a8a") for x in (-0.5, -0.3, -0.1, 0.1, 0.3, 0.5)], *[glow(x, 0.36, 0.1, 0.12, 0.02, 0.84, "#ffffff", 0.4) for x in (-0.13, 0, 0.13)], *[B(x, 0.375, 0.04, 0.06, 0.02, 0.87, "#14141c") for x in (-0.13, 0, 0.13)]) | | at 0,0.65,0.1 3.0 | pop@six ; boing@legs
My dad's had his for thirty years. It's a ^duck. They don't talk anymore. | KI(B(0.52, -1.75, 0.4, 0.26, 0.3, 0.94, "#ffe060"), B(0.4, -1.7, 0.22, 0.24, 0.22, 1.18, "#ffe060"), B(0.4, -1.55, 0.14, 0.06, 0.1, 1.24, "#ff8a2a"), *[B(0.4 + s * 0.07, -1.585, 0.03, 0.05, 0.02, 1.33, "#14141c") for s in (-1, 1)]) | papa@-.2 bored cross_arms | at 0.05,1.5,-2.3 4.0 | tick@years ; boing@duck ; tick@talk

Mine was ^heavy. And it was always cold. | LIT(*EG(0.4, -1.5, 0.7, 0.85, "#3a3a52", "#8a2a4a")) | moi@-.32,-2.1 confused | at 0.02,1.25,-1.8 3.9 | thud@heavy ; heartbeat@cold
On day ten, it started to ^hum. | CL(*EG(0, -1.0, 0.95, 1.1, "#3a3a52", "#8a2a4a")) | | at 0,1.4,-1 3.2 | heartbeat@ten ; magic@hum
It was the song my mom ^sings me. | LIT() | maman smile * | up | chime@song ; heartbeat@sings
On day twenty, it said my ^name. | CL(*EG(0, -1.0, 0.95, 1.1, "#3a3a52", "#8a2a4a")) | | at 0,1.4,-1 2.6 | heartbeat@twenty ; sting@name ; shake@name
I told my teacher. She went really ^white. | ECO() | prof scared | cl 1.1 | tick@teacher ; sting@white
"Which box did you take it ^from?" she said. "The blue one? Or the red one?" | ECO(B(-0.42, -1.5, 0.6, 0.36, 0.44, 0.86, "#3a7ae0"), B(0.42, -1.5, 0.6, 0.36, 0.44, 0.86, "#d8303a")) | prof worried * | at 0,1.45,-2.0 4.2 | heartbeat@from ; tick@blue ; sting@red
There was a red ^one? | ECO() | moi shocked | cl | heartbeat ; sting@one

I ran home. My bedroom door was ^open. | LITH() | moi scared | up | tick@ran ; creak@open
The egg was on my bed. It was ^empty. | LITH(*EG(0, -2.2, 0.62, 0.9, "#3a3a52", "#8a2a4a", cr=1)) | | at 0,1.0,-2.3 3.2 | heartbeat@bed ; sting@empty
And it was broken from the ^outside. | = | | at 0,1.0,-2.0 2.1 | heartbeat@broken ; thud@outside ; shake@outside
Somebody had let it ^out. | LITH() | moi shocked look_around | cl | heartbeat@Somebody ; sting@out
And downstairs, my mom was ^singing. But my mom was at work. | LITH() | moi scared shiver | cl .9 | chime@singing ; heartbeat ; sting@work
Subscribe for ^part two! | NOIR(*eyes(0, -3.0, 1.5, "#ff4a6a", 1.0)) | | at 0,1.4,-2.6 4.0 | "PART 2?" ; thud
''', "Here, every kid gets a mystery egg 🥚 (Part 1)")
