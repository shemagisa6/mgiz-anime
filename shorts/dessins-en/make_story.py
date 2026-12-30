import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f7dcc0", "shirt": "#f0c83a", "shirt_detail": "heart", "shirt2": "#e8503a", "pants": "#4a6ad0", "shoes": "#f4f4f4", "hair": {"style": "pigtails", "color": "#c8622a"}, "freckles": True}, ("#c8622a", "wavy", "#6ab88a"),
     pere={"skin": "#f4f4ec", "shirt": "#5a8ae0", "pants": "#2a2a34", "shoes": "#2a2a34", "hair": {"style": "short", "color": "#2a2a34"}, "hands": "#f4f4ec"})
CR = "#e8503a"
def DR(*p, y=1.4, **k): return CL(B(0, -1.0, 1.9, 1.5, 0.04, y - 0.75, "#fdfcf4"), *p, **k)
def SUN(x, y, s=.3): return [B(x, -0.96, s, s, 0.02, y - s / 2, "#ffc820")] + [B(x + dx * s, -0.96, s * .3 if dx else s * .12, s * .12 if dx else s * .3, 0.02, y + dy * s - s * .06, "#ffc820") for dx, dy in ((-.9, 0), (.9, 0), (0, .8), (0, -1.0))]
def MAN(x, y, c="#2a2a34", s=1.0, sm=True):  # stick man, y = feet
    r = [B(x, -0.96, .24 * s, .24 * s, .02, y + .56 * s, c), B(x, -0.945, .18 * s, .18 * s, .02, y + .59 * s, "#fdfcf4"), B(x, -0.96, .05 * s, .32 * s, .02, y + .24 * s, c), B(x, -0.96, .4 * s, .05 * s, .02, y + .42 * s, c), B(x - .09 * s, -0.96, .05 * s, .28 * s, .02, y, c, rz=-20), B(x + .09 * s, -0.96, .05 * s, .28 * s, .02, y, c, rz=20), B(x - .04 * s, -0.93, .03 * s, .04 * s, .02, y + .7 * s, c), B(x + .04 * s, -0.93, .03 * s, .04 * s, .02, y + .7 * s, c)]
    return r + ([B(x, -0.93, .1 * s, .025 * s, .02, y + .63 * s, "#c82a2a")] if sm else [])
def FL(x, y): return [B(x, -0.96, .04, .3, .02, y, "#3a9a4a"), B(x, -0.95, .14, .14, .02, y + .28, "#e85a9a")]
LOOKS = {"DR": "INDOOR_WARM"}
def EY(x, z, y, w, h, c): return [B(x + k * w * .62, z, w * .5, h, 0.04, y, c) if c.startswith('#2') else glow(x + k * w * .62, z, w * .5, h, 0.04, y, c, 1.4) for k in (-1, 1)]
go('''
In this town, whatever kids draw comes ^true. | DR(*SUN(-.3, 1.86, .22), *MAN(-.05, .98), *FL(.36, .98)) | | at 0,1.4,-1.0 2.7 | hook "DRAW IT" ; tick ; magic@true
It takes one night. You draw it, you sleep, and in the morning, it's ^there. | rue(*cat(0.45, 0.4, 0, 1.0, "#5ab8e8", "#d8f0ff")) | moi@-.25,0 amazed | at 0,1.1,0 3.9 | magic ; pop@there
That's why our sun has a ^smile. | place(B(0, -4.5, 1.5, 1.5, 0.2, 3.0, "#ffd030"), *EY(0, -4.3, 4.1, 0.6, 0.24, "#2a2a34"), B(0, -4.3, 0.7, 0.12, 0.1, 3.4, "#c8502a"))/DAY_SUN | | at 0,3.2,-4.4 6.0 | chime ; boing@smile
That's why the mayor has ^seven fingers. | CL(B(0, -1, 0.62, 0.55, 0.2, 0.95, '#c08a5a'), B(0, -1, 0.5, 0.2, 0.18, 0.76, '#ffffff'), B(0, -1, 0.7, 0.4, 0.24, 0.4, '#17171f'), *[B(-0.27 + 0.09 * i, -1, 0.07, 0.42 + 0.04 * (3 - abs(3 - i)), 0.18, 1.5, '#c08a5a') for i in range(7)]) | | at 0,1.4,-1 2.6 | tick ; boing@seven
And that's why kids don't get ^black crayons. | CL(*[B(-0.4 + 0.2 * i, -1, 0.13, 0.7, 0.16, 1.05, c) for i, c in enumerate(("#e8503a", "#ffc820", "#3aa85a", "#3a7ae0"))], B(0.4, -1, 0.13, 0.7, 0.16, 1.05, "#17171c"), B(0.4, -0.86, 0.42, 0.07, 0.03, 1.36, "#e02a2a", rz=45), B(0.4, -0.86, 0.42, 0.07, 0.03, 1.36, "#e02a2a", rz=-45)) | | at 0,1.4,-1 3.0 | heartbeat ; sting@black

I only ever wanted to draw one ^thing. | KI() | moi sad | cl | heartbeat@thing
My ^dad. I was two when he left. I don't have a photo. | KI() | moi sad * | cl .95 | heartbeat@dad ; heartbeat@photo
So I asked Mom: what did he look ^like? | KI() | moi@-.5 worried * r15 ; maman@.5 sad r-15 | two | tick@like
"Tall," she said. "And he had a really stupid ^laugh." | KI() | maman smile * | cl | chime@Tall ; boing@laugh
It's hard to draw a ^laugh. But I tried. | DR(*MAN(0, .72, s=1.15)) | | at 0,1.4,-1.0 2.6 | tick ; tick@draw ; chime@tried
I put it under my ^pillow. And I closed my eyes. | LIT() | moi@0,-2.7 y.55 sleepy lie | bed | tick@pillow ; heartbeat ; magic@eyes
In the morning, somebody was making ^noise in the kitchen. | LIT() | moi surprised | cl | thud ; sting@noise
He was there. A bit flat. A bit crooked. With ^my lines. | KI() | pere@0 happy wave | up | magic ; boing@flat ; hearts@my
"I don't know how to talk," he said. "You didn't draw me a ^voice." No. Wait. I made that up. | KI() | moi laugh * | cl | tick ; boing@Wait
He didn't say anything at all. He just ^laughed. | KI() | pere laugh laugh | up | heartbeat@anything ; chime@laughed
And in the doorway, Mom dropped her ^cup. | KI() | maman cry | cl | thud@cup ; heartbeat
"That's ^it," she said. "That's exactly it." | KI() | maman cry * | cl .9 | chime@it ; hearts@exactly
Subscribe. And tell me what you'd draw ^first. | DR(*SUN(-.3, 1.86, .2), *MAN(-.22, .98, s=.95), *MAN(.28, .98, CR, .62)) | | at 0,1.4,-1.0 2.7 | ding ; "DRAW IT!"@first
''', "Here, everything kids draw comes true 🖍️")
