import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#c68a5a", "shirt": "#5ab8e8", "shirt_detail": "heart", "shirt2": "#ffffff", "pants": "#5ab8e8", "shoes": "#f4f4f4", "hair": {"style": "curly", "color": "#1c120c"}}, ("#1c120c", "ponytail", "#e8c040"))
def PEL(x, z, y=0.0, c="#b8763a", c2="#e8c898", s=1.0, one=False, arm=False, k=""):  # a teddy bear sitting
    b = lambda dx, dy, dz, w, h, d, k: B(x + dx * s, z + dz * s, w * s, h * s, d * s, y + dy * s, k)
    r = [b(0, 0, 0, .42, .42, .32, c), b(0, .06, .17, .26, .28, .02, c2), b(0, .4, 0, .46, .38, .36, c), *([b(-.13, .74, 0, .12, .46, .1, c), b(.13, .74, 0, .12, .46, .1, c), b(-.13, .8, .055, .06, .32, .02, c2), b(.13, .8, .055, .06, .32, .02, c2)] if k == "rab" else [b(-.13, .74, .08, .16, .13, .16, c), b(.13, .74, .08, .16, .13, .16, c), b(0, .43, .32, .4, .16, .34, c), *[b(-.15 + .075 * j, .39, .47, .04, .06, .03, "#ffffff") for j in range(5)]] if k == "cro" else [b(-.27, .5, .02, .2, .3, .06, c), b(.27, .5, .02, .2, .3, .06, c), b(0, .2, .26, .11, .36, .1, c)] if k == "ele" else [b(-.2, .72, 0, .15, .15, .1, c), b(.2, .72, 0, .15, .15, .1, c)]), *([b(0, .44, .19, .2, .14, .06, c2), b(0, .52, .23, .07, .05, .03, "#1a1210")] if k != "cro" else []), b(-.12, .6, .185, .065, .075, .02, "#0c0a0a"), b(-.17, -.02, .2, .16, .15, .3, c), b(.17, -.02, .2, .16, .15, .3, c), b(-.28, .14, .05, .14, .28, .16, c)]
    r.append(b(.12, .6, .185, .065, .075, .02, "#0c0a0a") if not one else b(.12, .62, .185, .1, .02, .02, "#0c0a0a")); r.append(b(.28, .34 if arm else .14, .05, .14, .28 if not arm else .4, .16, c)); return r
RAB = dict(k="rab", c="#e8a0c0", c2="#fbe4ee"); ELE = dict(k="ele", c="#8a9ab8", c2="#c8d4e8"); LION = dict(c="#e8b040", c2="#fbe8b0"); CRO = dict(k="cro", c="#5aa85a", c2="#c8e8a0")
def TOYS(*p, **k): return LIT(*PEL(-1.0, -1.5, **RAB), *PEL(-0.5, -1.2, **ELE), *PEL(0.0, -1.1), *PEL(0.5, -1.2, **LION), *PEL(1.0, -1.5, **CRO), *p, **k)
LOOKS = {"TOYS": "NIGHT"}
ZS = {"TOYS": -2.6}
go('''
In this town, your stuffed animals ^vote at night. | TOYS() | | at 0,0.7,-1.3 5.4 | hook "THEY VOTE" ; tick ; sting@vote
You're asleep. They sit in a circle. And they decide who gets to ^stay. | TOYS() | | at 0,0.65,-1.3 4.3 | heartbeat ; sting@stay
In the morning, there's always one ^missing. | LIT(*PEL(-0.42, -1.2, **ELE), *PEL(0.42, -1.2, **LION)) | moi@0,-2.0 confused | full 1.0 | tick ; thud@missing
Your parents say it's under the bed. It's ^never under the bed. | LIT() | maman smile shrug | up | tick ; heartbeat@never

I had twelve. ^Now I have three. | LIT(*PEL(-0.5, -1.2, **RAB), *PEL(0, -1.1, one=True), *PEL(0.5, -1.2, **CRO)) | moi@0,-2.0 sad | full 1.0 | tick@twelve ; thud@Now
I used to think I just ^lost them. Everybody does. | LIT() | moi sad shrug | up | tick ; heartbeat@lost
The rabbit. The crocodile. And ^Mister Buttons. | LIT(*PEL(0, -1.2, 0.5, s=1.4, one=True)) | | at 0,1.05,-1.1 2.6 | tick ; tick@crocodile ; chime@Mister
He's old. He's missing an eye. He's been mine since I was ^born. | LIT(*PEL(0, -1.2, 0.5, s=1.4, one=True)) | | at 0,1.3,-1.1 1.9 | tick ; hearts@born
Last night, I only ^pretended to sleep. | LIT() | moi@0,-2.7 y.55 sleepy lie | bed | tick ; heartbeat@pretended
At midnight, I heard little feet on the ^floor. | LIT() | moi@0,-2.7 y.55 scared lie | bed | bell@midnight ; tick ; tick@feet
They climbed down off the bed, one by ^one. I didn't breathe. | LIT() | moi@0,-2.7 y.55 scared lie | bed | tick ; tick@bed ; tick@one ; heartbeat@breathe
"All in favor?" said the ^rabbit. | LIT(*PEL(0, -1.2, 0.5, s=1.5, arm=True, **RAB))/NIGHT | | at 0,1.4,-1.1 2.9 | sting@rabbit
The crocodile put his hand ^up. | LIT(*PEL(0, -1.2, 0.5, s=1.5, arm=True, **CRO))/NIGHT | | at 0,1.2,-1.1 2.3 | tick ; thud@up
I thought it was Mister Buttons' ^turn. I was going to scream. | LIT() | moi@0,-2.7 y.55 scared lie | bed | heartbeat@turn ; sting@scream
Then he stood up. "^No," he said. "Not her." | LIT(*PEL(0, -1.2, 0.5, s=1.5, one=True))/NIGHT | | at 0,1.2,-1.1 2.3 | thud ; sting@No
^Her? | LIT() | moi@0,-2.0 shocked | cl | sting ; shake
"She's getting too big," whispered the rabbit. "She'll throw ^us out." | LIT(*PEL(0, -1.2, 0.5, s=1.5, **RAB))/NIGHT | | at 0,1.45,-1.1 2.3 | heartbeat ; sting@us
"The rule is one, every ^night. We've run out of toys." | LIT(*PEL(0, -1.2, 0.5, s=1.5, **CRO))/NIGHT | | at 0,1.35,-1.1 1.7 | heartbeat ; heartbeat@night ; thud@toys
And they all turned around. And looked at my ^bed. | LIT(*PEL(-0.62, -1.2, 0, one=False, **RAB), *PEL(0, -1.0, 0.0, one=True), *PEL(0.62, -1.2, **CRO))/NIGHT | | at 0,0.65,-1.0 4.0 | creak ; sting@bed ; shake@bed
Subscribe for ^part two! | = | | at 0,0.6,-1.0 3.0 | "PART 2?" ; thud
''', "Here, your stuffed animals vote at night 🧸 (Part 1)")
