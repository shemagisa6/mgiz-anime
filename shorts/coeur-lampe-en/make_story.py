import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f2c79b", "shirt": "#f0c040", "shirt2": "#ffffff", "pants": "#4a4a6a", "shoes": "#f4f4f4", "hair": {"style": "bob", "color": "#c8702a"}, "freckles": True}, ("#c8702a", "long", "#d86a8a"),
     gran={"skin": "#f2d0b0", "shirt": "#3a9a5a", "shirt_detail": "scarf", "shirt2": "#f4ecd0", "pants": "#5a5a6a", "hair": {"style": "bun", "color": "#e8e8ee"}, "glasses": True})
CAST["pull"] = dict(CAST["moi"], shirt="#3a9a5a", shirt_detail="scarf", shirt2="#f4ecd0")
def HE(x=0, z=0.0, y=0.98, s=1.0, c="#ff2a60", g=0.55):   # the light in the chest: a heart made of boxes
    f = z + 0.24
    return [glow(x - 0.075 * s, f, 0.13 * s, 0.13 * s, 0.04, y + 0.09 * s, c, g), glow(x + 0.075 * s, f, 0.13 * s, 0.13 * s, 0.04, y + 0.09 * s, c, g), glow(x, f, 0.2 * s, 0.12 * s, 0.04, y + 0.02 * s, c, g), glow(x, f, 0.09 * s, 0.08 * s, 0.04, y - 0.05 * s, c, g)]
go('''
In this town, your heart ^glows when somebody who loves you is near. | nrue(*HE(0, 0, 0.95, 1.1)) | moi amazed | up | hook "IT CAN'T LIE" ; magic@glows ; chime@near
When my mom comes home, I look like a ^lamp. | KIN(*HE(0, -2.8, 1.0, 1.25)) | moi happy cheer | up | ding@home ; boing@lamp
My dad's really bad at hide and ^seek. | NOIR(P("cupboard", 0.75, -2.5), *HE(-0.25, -2.0, 1.15, 1.35)) | papa@-.25 embarrassed | up 1.1 | tick@hide ; boing@seek
The mayor's only glows when he looks in the ^mirror. | wall("#c8b0d0", *HE(0, -2.0, 1.15, 1.2)) | maire@0,-2.0 love | up 1.15 | tick ; ding@mirror
And you can't ^fake it. One guy tried a flashlight. | rue(glow(0, 0.24, 0.3, 0.3, 0.04, 1.05, "#fff8d0", 1.2)) | papi smug | up | thud@fake ; boing@flashlight

My grandma's was the best. When she hugged me, you needed ^sunglasses. | SAL(*HE(-0.33, -1.95, 0.95, 1.2)) | gran@.35 love hug ; moi@-.35 happy hug | two | hearts ; chime ; boing@sunglasses
"I'll always be close," she ^said. "You'll see." | SAL() | gran smile * | cl 1.2 | heartbeat@close ; chime@see
She died in ^October. | rue(*[B(x, z, 0.16, 0.02, 0.16, 0.0, c) for x, z, c in ((-0.6, 0.4, "#c8702a"), (0.5, 0.8, "#a84a1a"), (0.1, 1.0, "#d8902a"), (-0.2, 0.2, "#a84a1a"))])/OVERCAST | moi sad | full 1.1 | leaves ; heartbeat ; bell@October
And I ^waited. I sat in her chair. I slept in her bed. | LIT() | moi@0,-2.7 y.55 sad lie | bed | heartbeat@chair ; heartbeat@bed
^Nothing. All winter. | NOIR() | moi sad | cl | thud@Nothing ; snow
"She was ^wrong," I told my mom. | KIN() | maman@.45 sad ; moi@-.45 cry * | two 1.25 | heartbeat@wrong

Then, on Valentine's Day, I opened her ^closet. | NOIR(P("cupboard", 0.7, -3.0)) | moi@-.2 sad | up | creak@closet
I put on her big green ^sweater. It smelled like soap. | NOIR() | pull smile | up | tick@sweater ; chime@soap
And it started. Really ^small. Like a match. | NOIR(glow(0, -1.74, 0.07, 0.07, 0.04, 1.0, "#ff3a70", 0.9)) | pull surprised | at 0,1.3,-2 2.6 | heartbeat@started ; magic@small
And then the whole ^street saw it. | nrue(*HE(0, 0, 0.9, 1.7, g=1.0)) | pull cry cheer | full 1.15 | magic ; sparkles ; chime@street
There was a note in the ^pocket. | NOIR() | pull amazed | cl | tick ; heartbeat@pocket
"^Told you." | CL(B(0, -1.0, 1.3, 0.8, 0.04, 1.0, "#fff4d8"), TXT("TOLD YOU.", 0, -0.96, 1.42, 1.0, 0.26, "#c8204a")) | | at 0,1.35,-1 3.4 | chime ; hearts
Subscribe. And tell me: who makes ^you glow? | nrue(*HE(0, 0, 0.95, 1.2)) | pull happy wave | up | "WHO?"@who ; magic@glow
''', "Here, your heart glows when someone loves you 💗")
