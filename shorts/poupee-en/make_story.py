import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f6d2ae", "shirt": "#7a4ac0", "shirt_detail": "moons", "shirt2": "#ffe27a", "pants": "#7a4ac0", "shoes": "#f4d0a0", "hair": {"style": "bob", "color": "#2a1a14"}, "glasses": True}, ("#2a1a14", "long", "#3a9a7a"))
CAST["noir"] = {"skin": "#0c0c10", "hands": "#0c0c10", "shirt": "#0c0c10", "pants": "#0c0c10", "shoes": "#0c0c10", "hair": {"style": "bald"}, "scale": 1.1}
def dollh(x=0, z=-2.6, y=0.75, s=1.0, dolls=4, extra=False, light=True):  # the small house, open in front: two floors
    w, h, d = 2.0 * s, 1.7 * s, 0.7 * s; W_, F = "#f0dcb0", "#b07a4a"
    o = [B(x, z - d / 2, w, h, 0.05, y, W_), *[B(x + k * w / 2, z, 0.07 * s, h, d, y, "#c84a4a") for k in (-1, 1)], *[B(x, z, w, 0.05 * s, d, y + q * h, F) for q in (0, 0.5, 1)], B(x, z, 0.05 * s, h, d * 0.9, y, "#d8b080"), B(x, z, w + 0.3 * s, 0.14 * s, d + 0.2 * s, y + h, "#8a3a2a"), B(x, z, w - 0.3 * s, 0.14 * s, d, y + h + 0.14 * s, "#8a3a2a"), B(x, z, w - 0.8 * s, 0.14 * s, d * 0.8, y + h + 0.28 * s, "#8a3a2a")]
    o += [B(x - 0.5 * s, z - 0.1, 0.5 * s, 0.22 * s, 0.4 * s, y + 0.55 * h, "#3a6ad0"), B(x + 0.5 * s, z - 0.05, 0.45 * s, 0.2 * s, 0.3 * s, y + 0.03, "#a8703a"), B(x + 0.82 * s, z - 0.2, 0.2 * s, 0.65 * s, 0.16 * s, y + 0.53 * h, "#c82a3a")]
    P_ = [(-0.7, 0, "#3a9a7a", "#2a1a14"), (-0.35, 0, "#4a7a5a", "#2a1a14"), (0.2, 0, "#e8883a", "#e0b048"), (-0.25, 0.53, "#7a4ac0", "#2a1a14")]
    for i, (dx, f, c, hr) in enumerate(P_[:dolls]): k = 1 if i < 2 else 0.8; o += figur(x + dx * s, z + 0.12 * s, y + 0.05 * s + f * h, s * k, c, hr)
    if extra: o += figur(x + 0.62 * s, z + 0.0, y + 0.55 * h, s * 1.15, "#0a0a0e", "#0a0a0e", "#0a0a0e") + eyes(x + 0.62 * s, z + 0.11 * s, y + 0.55 * h + 0.45 * s, "#ffffff", 0.35 * s)
    return o
def figur(x, z, y, s, c, hr, sk="#f6d2ae"): return [B(x, z, 0.16 * s, 0.16 * s, 0.1 * s, y, "#0a0a0e" if sk == "#0a0a0e" else "#3a3a5a"), B(x, z, 0.22 * s, 0.2 * s, 0.12 * s, y + 0.16 * s, c), B(x, z, 0.16 * s, 0.15 * s, 0.14 * s, y + 0.36 * s, sk), B(x, z - 0.01, 0.18 * s, 0.05 * s, 0.17 * s, y + 0.5 * s, hr)]
MA = lambda *p, **k: NOIR(P("table", 0, -2.6, w=2.4, d=1.0), *p, **k)
def hand(x, y, z, s=1.0, c="#f6d2ae"): return [B(x, z, 1.1 * s, 2.6 * s, 0.8 * s, y + 0.9 * s, "#7a4ac0"), B(x, z, 0.9 * s, 0.9 * s, 0.6 * s, y, c), *[B(x + (-0.32 + 0.32 * i) * s, z + 0.1, 0.24 * s, 0.75 * s, 0.24 * s, y - 0.65 * s, c) for i in range(3)]]
go('''
In this town, every family gets a ^tiny copy of their house. | wall("#a8c0b0", P("table", 0, -2.6, w=2.4, d=1.0), *dollh(y=0.98)) | | at 0,1.8,-2.6 5.8 | hook "TINY COPY" ; magic@tiny
Same rooms. Same beds. Same ^people. | wall("#a8c0b0", P("table", 0, -2.6, w=2.4, d=1.0), *dollh(y=0.98)) | | at -0.45,1.4,-2.4 3.4 | tick@Same rooms ; tick@Same beds ; ding@people
And when you move, your ^doll moves too. | = | moi@-.75,-1.3 r150 amazed wave | at -0.1,1.6,-2.4 5.2 | boing@moves too
You can look. But you must ^never touch. | = | moi@.2,-1.7 worried | up | sting@never

I'm Nina. Mine is on my ^desk. | MA(*dollh(y=0.98)) | moi@.75,-1.7 smile | at 0.1,1.6,-2.4 5.2 | tick
Every night, I count us. Mom. Dad. My brother. ^Me. | MA(*dollh(y=0.98)) | | at -0.1,1.7,-2.5 4.6 | tick@Mom ; tick@Dad ; tick@brother ; ding@Me
^Four little dolls. | MA() | moi@0,-1.5 happy | cl | ding ; "4"@Four
Last night, I counted ^five. | MA(*dollh(y=0.98, extra=True)) | | at 0.05,1.8,-2.5 4.6 | sting@five ; thud ; "5"@five

It was ^very thin. It was standing behind the red curtain. | MA(*dollh(y=0.98, extra=True)) | | at 0.62,2.15,-2.5 1.7 | heartbeat ; heartbeat@standing
In my brother's ^room. | = | moi@0,-1.5 scared | cl | sting
I ran down the hall. I opened his ^door. | hall(0) | moi@-1.0,-1.2 >0.9,-1.2 scared run | full 1.1 | thud@ran ; creak@opened
He was asleep. The curtain was ^red. And it was moving. | LIT(B(1.1, -4.1, 0.9, 2.6, 0.12, 0, "#c82a3a"), B(1.1, -4.0, 0.12, 2.6, 0.12, 0, "#a81a2a")) | lea@0,-2.7 y.55 sleepy lie | at 0.5,1.4,-3.4 3.4 | heartbeat ; creak@moving
"Who's there?" I ^whispered. | LIT() | moi@0,-1.4 scared * | cl | tick
Nobody. Just the ^window. | LIT(B(-2.9, -4.2, 0.35, 1.7, 0.1, 1.5, "#c82a3a"))/INDOOR_COOL | moi@-1.2,-3.0 r200 worried | at -1.9,1.8,-3.8 4.0 | tick@Nobody

So I went back to my desk. And I ^looked again. | MA(*dollh(y=0.98)) | moi@.75,-1.7 r160 worried | at 0.1,1.6,-2.4 5.2 | heartbeat@looked
It wasn't in his room ^anymore. | = | moi@0,-1.5 shocked | cl | sting
It was in ^mine. | MA(*dollh(y=0.98, dolls=3), *figur(-0.25, -2.48, 1.93, 0.8, "#7a4ac0", "#2a1a14"), *figur(-0.75, -2.62, 1.92, 1.15, "#0a0a0e", "#0a0a0e", "#0a0a0e"), *eyes(-0.75, -2.5, 2.37, "#ffffff", 0.35)) | | at -0.4,2.1,-2.5 2.4 | thud ; sting ; shake

I didn't turn around. I ^broke the rule. | MA(*eyes(0.42, -3.6, 1.95, "#ffffff", 1.0)) | moi@-.25,-1.5 determined | up 1.05 | heartbeat
I put my hand in the tiny house. I grabbed the ^fifth doll. | MA(*dollh(y=0.98), B(-0.72, -1.9, 0.18, 0.18, 1.0, 2.0, "#f6d2ae")) | moi@-.1,-1.4 r180 determined reach | at -0.1,1.7,-2.4 4.8 | tick@tiny house ; thud@grabbed
And I pulled it ^out. | MA() | moi@0,-1.5 scared | up | thud@pulled ; flash@out
Behind me, something ^screamed. | MA()/SPOOKY | noir@0,-3.4 shocked tpose | at 0,1.8,-3.4 3.2 | sting ; shake

Then my ceiling opened. | R("home", *hand(0, 3.4, -2.6, 1.2), bare=True, night=True, wall="#6a6a90", window_x=30, ceiling=False)/DARK | moi@0,-1.2 r180 shocked | at 0,2.3,-2.4 5.2 | creak ; shake@ceiling ; thud@opened
And a ^giant hand came down. | R("home", *hand(0, 2.1, -2.3, 1.25), bare=True, night=True, wall="#6a6a90", window_x=30)/DARK | moi@0,-0.8 y0 r180 scared cheer | at 0,1.9,-2.3 5.0 | sting ; thud@giant
It had my ^bracelet on. | R("home", *hand(0, 1.6, -2.3, 1.25), B(0, -2.3, 1.25, 0.16, 0.85, 2.55, "#ffd84a"), bare=True, night=True, wall="#6a6a90", window_x=30)/INDOOR_COOL | | at 0,2.1,-2.2 3.8 | heartbeat ; ding@bracelet
Subscribe for ^part two! | R("home", *hand(0, 1.9, -2.6, 1.25), bare=True, night=True, wall="#6a6a90", window_x=30)/DARK | moi@0,-1.0 shocked | at 0,1.6,-1.2 3.0 | "PART 2?" ; pop
''', "Here, everyone has a tiny copy of their house 🏠 (Part 1)")
