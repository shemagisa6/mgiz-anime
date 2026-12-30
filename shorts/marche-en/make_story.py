import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e0ac80", "shirt": "#c83a5a", "shirt_detail": "stripes", "shirt2": "#2a2a36", "pants": "#4a5a7a", "shoes": "#f4f4f4", "hair": {"style": "side", "color": "#1a1a26", "color2": "#30303e"}}, ("#1a1a26", "ponytail", "#e8a030"))
def stairs(n=8, z=-1.2, c1="#8a6240", c2="#7a5436", dark=True):  # stairs that go down, away from the camera
    o = [B(0, z - 0.42 * i, 1.7, 0.2, 0.42, -0.2 - 0.24 * i, c1 if i % 2 else c2) for i in range(n)]
    return o
def cave(*p, n=12, lamp=False, **k):  # looking up from the bottom: steps rise at the back
    return dict(type="room", style="cave", furnish=False, night=True, pieces=[*[B(0, -2.0 - 0.3 * i, 1.8, 0.24 * (i + 1), 0.3, 0, "#8a6240" if i % 2 else "#7a5436") for i in range(9)], *p], **k)
PORTE = lambda o=0, g=None, *p, **k: NOIR(P("door", 0, -4.2, open=o, **({"glow": g} if g else {})), *p, **k)
def num(n, y=2.6, z=-2.0, c="#ffd84a", w=1.0): return TXT(str(n), 0, z, y, w, 0.7, c)
LOOKS = {"cave": "DARK", "PORTE": "DARK"}
go('''
In this town, your basement gets one more ^step every night. | cave(num("+1", 3.2, -2.0)) | | at 0,1.3,-2.6 4.8 | hook "ONE MORE STEP" ; creak ; thud@step
Just ^one. Nobody builds it. | cave() | | at 0,0.4,-1.9 2.6 | thud@one ; tick
Some houses have forty. The mayor's house has ^nine hundred. | cave(num("900", 3.0, -2.0)) | maire@0,-1.0 proud | at 0,1.7,-1.4 4.6 | thud@forty ; thud@nine hundred
And there's only one rule. You have to ^count them. | cave() | prof@.4,-1.0 determined * point_up ; moi@-.5,-0.9 worried | two | sting@count
Every evening. Out ^loud. | = | moi@0,-1.0 worried * | cl | tick@evening ; bell@loud

I'm Eli. My job is the ^counting. | PORTE() | moi bored | up | tick
^Fifty-one. Then fifty-two. Then fifty-three. | cave(num(53, 3.0, -2.0)) | moi@0,-0.8 bored * tiptoe | up 1.1 | thud@Fifty-one ; thud@fifty-two ; thud@fifty-three
Last night, I was ^tired. | cave() | moi@0,-0.8 sleepy | cl | tick
So I just said "fifty-four" from the ^door. I didn't go down. | PORTE(0.7) | moi@0,-2.8 sleepy * | up | tick@fifty-four ; sting@down
And something at the bottom said: ^"Fifty-five." | PORTE(0.9) | | at 0,1.3,-4.1 5.0 | heartbeat ; sting@Fifty-five

I closed the door. I ^locked it. | PORTE() | moi@0.1,-3.2 scared | up | thud@closed ; click@locked
"Mom, did you say ^something?" | KIN() | moi@-.5,-2.7 scared * ; maman confused | two | tick
Mom put down her glass. "What ^number did it say?" | KIN(B(0.3, -2.0, 0.14, 0.2, 0.14, 0.96, "#a8d8f0")) | maman worried * | up | click@glass ; heartbeat@number
"Fifty-five," I said. "But we have ^fifty-four." | KIN() | moi scared * | cl | tick@Fifty-five ; heartbeat@fifty-four
She ran to the door. She put her ^ear on it. | PORTE() | maman@0.1,-3.6 r160 worried reach | at 0,1.5,-3.8 3.6 | thud@ran ; heartbeat@ear

^Knock. | PORTE() | maman@.45,-3.2 r-10 shocked ; moi@-.45,-3.0 shocked | two | thud ; shake
That wasn't on the door. That was a ^foot. On a step. | PORTE()/DARK | | at 0,1.2,-4.1 4.8 | thud@foot ; thud@step
Then another one. Then ^another one. | PORTE() | moi@0,-2.6 scared shiver | cl | thud ; thud@another ; thud@another one Then ; shake
"It only counts when we ^don't," Mom whispered. "It counts its way up." | PORTE() | maman@.45,-2.9 scared * r-15 ; moi@-.45,-2.8 scared | two 1.1 | heartbeat@don't ; sting@up
"Fifty-four," I yelled. ^"Fifty-three! Fifty-two!" | PORTE() | moi@0,-3.0 scared * reach | up | thud@Fifty-four ; thud@Fifty-three ; thud@Fifty-two
The steps ^stopped. | PORTE() | | at 0,1.3,-4.1 5.0 | heartbeat
And right behind the door, a very small voice said: "Please don't ^stop. I almost made it home." | PORTE(0.12, "#ffdc9a") | moi@-.55,-3.0 r20 shocked | at -0.1,1.4,-3.9 4.8 | creak ; heartbeat@small ; sting@home
Subscribe for ^part two! | PORTE(0.35, "#ffdc9a") | | at 0,1.3,-4.1 5.0 | "PART 2?" ; creak
''', "Here, the basement gets one more step every night 🪜 (Part 1)")
