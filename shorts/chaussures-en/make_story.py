import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e8b88c", "shirt": "#4a9ad8", "shirt_detail": "star", "shirt2": "#ffffff", "pants": "#4a4a5a", "shoes": "#3ac06a", "hair": {"style": "side", "color": "#5a3820"}}, ("#5a3820", "ponytail", "#d8704a"))
def PAIR(x, z, c, s=1.0, k=False):
    o = []
    for d in (-0.1, 0.1): o += [B(x + d * s, z, 0.15 * s, 0.1 * s, 0.36 * s, 0.02, c), B(x + d * s, z - 0.09 * s, 0.15 * s, (0.24 if k else 0.1) * s, 0.16 * s, 0.1, c), B(x + d * s, z, 0.16 * s, 0.03, 0.38 * s, 0.0, "#f4f4f4")]
    if k: o += [B(x + d * s, z + 0.14 * s, 0.09 * s, 0.08 * s, 0.07 * s, 0.12, "#ffe060") for d in (-0.1, 0.1)] + [B(x + d * s, z + 0.19 * s, 0.05 * s, 0.03 * s, 0.05 * s, 0.14, "#ff8a2a") for d in (-0.1, 0.1)]
    return o
W4 = PAIR(-0.3, -3.0, "#5a3a22", 1.25) + PAIR(0.3, -3.0, "#d8405a", 1.1) + PAIR(-0.3, -2.4, "#3ac06a", 0.95) + PAIR(0.3, -2.4, "#8a5ac8", 0.85)
WET = [B(0.02, -1.78, 0.66, 0.02, 0.6, 0.0, "#4a7a9a")] + PAIR(0.02, -1.8, "#f0a020", 0.72, True)
ENT = lambda *p, **k: R("home", P("door", -0.1, -4.2, color="#7a4a2a"), B(0, -2.7, 1.5, 0.015, 1.3, 0.0, "#a89878"), *p, bare=True, night=True, wall="#7a8a9a", window_x=-3.4, **k)
Z0["ENT"] = -2.4; LOOKS = {"ENT": "INDOOR_WARM"}; SH = "X([0.25, 2.0, 0.5], [0, 0.15, -2.5], [0.12, 1.75, -0.1])"; SI = "X([0.1, 1.5, -0.3], [0, 0.12, -2.0], [0.05, 1.25, -0.6])"
FEET = [B(-1.6 + 0.62 * i + 0.06, -2.1 - 0.3 * (i % 2), 0.3, 0.014, 0.15, 0.3 * (i + 1), "#7ac0f0") for i in range(6)]; STEP = lambda n=6: [B(0.1 + 0.16 * (-1) ** i, -1.4 - 0.45 * i, 0.14, 0.012, 0.28, 0.012, "#3a5a7a") for i in range(n)]
go('''
In this town, you count the ^shoes before bed. | ENT(*W4) | | SH | hook "COUNT THE SHOES" ; tick ; sting@shoes
They go by the front door. Four people. ^Eight shoes. | ENT(*W4) | | SH | tick@door ; tick@Four ; ding@Eight
If there's eight, you can turn off the ^light. | ENT() | papa@0,-2.2 smile | up 1.1 | ding@eight ; click@light
If there's ^six, somebody's still outside. You wait for them. | nrue() | lea worried | full | heartbeat@six ; bell@outside
But if there's ^ten… | ENT(*W4, *WET) | | SI | heartbeat ; sting@ten
Then something came ^in. | ENT() | papa@0,-2.2 worried | cl 1.1 | creak ; thud@in
You don't yell. You don't look for it. You go to bed, and you ^lock your door. | LIT() | maman worried headshake | up | tick@yell ; tick@look ; click@lock
And in the morning, there's ^eight again. That's how it works. | KI() | maman smile ; papa smile | two 1.25 | chime@eight

Last night, it was my turn to ^count. | ENT(*W4, *WET) | moi@0,-3.75 smile point | at 0,0.85,-3.0 4.4 | tick@count
Two, four, six, ^eight. | ENT(*W4) | | SH | tick@Two ; tick@four ; tick@six ; ding@eight
^Ten. | ENT(*WET) | | at 0.02,0.2,-1.8 2.0 | sting ; shake
They were really small. They were wet. They had little ^ducks on them. | ENT(*WET) | | at 0.02,0.2,-1.8 1.5 | tick@small ; heartbeat@wet ; heartbeat@ducks
I know those ^boots. | ENT() | moi@0,-2.2 shocked | cl | heartbeat
They were ^mine. I lost them in the lake. I was four. | champ(dict(type="water", at=[0, -4], w=14, d=8), *PAIR(0, 0.3, "#f0a020", 0.9, True))/OVERCAST | | at 0,0.4,0 4.0 | sting@mine ; bubbles ; heartbeat@lake
My dad always says he pulled me out just in ^time. | champ(dict(type="water", at=[0, -4], w=14, d=8))/OVERCAST | papa@0,0 worried | cl 1.2 | heartbeat ; heartbeat@time

"How ^many?" he yelled, from upstairs. | hall() | papa@1.0,-2.6 y1.2 smile * | at 0.6,2.2,-2.6 4.0 | tick@many
I looked at the boots. I looked at the little wet ^footprints, going up to my room. | dict(hall(), pieces=hall()["pieces"] + FEET) | | X([0.3, 2.9, 2.0], [0, 0.9, -2.5], [0.2, 2.8, 1.0]) | heartbeat@boots ; sting@footprints
"^Eight," I said. | ENT() | moi@0,-2.2 scared * | cl | heartbeat ; thud
And from my room, a little voice said: "^Thank you." | LIT() | | at 0,1.0,-2.9 3.6 | heartbeat@voice ; sting@Thank
Subscribe for ^part two! | LITH(*eyes(0, -3.35, 0.16, "#c8e8ff", 0.8)) | moi@-.42,-1.8 scared | at 0,0.95,-2.4 5.2 | "PART 2?" ; thud
''', "Here, you count the shoes before bed 👟 (Part 1)")
