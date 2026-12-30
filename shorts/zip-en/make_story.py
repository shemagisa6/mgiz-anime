import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#c68a5a", "shirt": "#f0a030", "shirt_detail": "hoodie", "pants": "#3a4a6a", "shoes": "#5ab0f0", "hair": {"style": "curly", "color": "#2a1810"}}, ("#2a1810", "bun", "#8a5ad8"),
     lady={"skin": "#f7e0c8", "shirt": "#3a8a7a", "shirt_detail": "collar", "shirt2": "#ffffff", "dress": "#3a8a7a", "hair": {"style": "short", "color": "#a8622a"}, "glasses": True})
def zp(x, z, h="adult", o=0.0, c="#e8c040"):  # a zipper on somebody's back (they turn their back to us, r180)
    k = 1.0 if h == "adult" else 0.82; top, L_, zz = 1.5 * k, 0.72 * k, z + 0.23 * k
    r = [B(x, zz, 0.05, L_, 0.03, top - L_, "#5a5a66")] + [B(x + (0.035 if i % 2 else -0.035), zz + 0.01, 0.05, 0.03, 0.03, top - L_ + 0.05 * i, c) for i in range(int(L_ / 0.05))] + [B(x, zz + 0.03, 0.1, 0.15, 0.03, top - 0.12 - o * L_, c)]
    if o: r += [B(x, zz + 0.02, 0.16 + 0.1 * o, L_ * o, 0.03, top - L_ * o, "#050508")]
    return r
def BACK(o=0.0, *p): # a back, very close
    t = [B(0, -1.2, 2.4, 2.6, 0.5, 0, "#3a8a7a"), B(0, -0.94, 0.12, 2.3, 0.02, 0.2, "#4a4a56")] + [B(0.07 if i % 2 else -0.07, -0.92, 0.12, 0.06, 0.03, 0.22 + 0.095 * i, "#e8c040") for i in range(24)]
    if o: t += [B(0, -0.9, 0.5, 1.15, 0.02, 1.32, "#050508"), B(0, -0.9, 0.3, 0.4, 0.02, 0.95, "#050508"), B(0.0, -0.86, 0.24, 0.36, 0.03, 0.68, "#f0d060")]
    else: t += [B(0, -0.86, 0.24, 0.4, 0.03, 1.95, "#f0d060")]
    return dict(type="room", style="school", furnish=False, wall="#d8d0b8", window_x=30, pieces=t + list(p))
LOOKS = {"BACK": "INDOOR_WARM"}
go('''
In this town, everybody has a ^zipper on their back. | rue(*zp(-.42, 0), *zp(0.48, 0.1, "kid")) | maman@-.42,0 r180 ; moi@.48,0.1 r180 | at 0,1.3,0 4.4 | hook "NEVER PULL IT" ; tick ; creak@zipper
You're born with it. And there's only one rule. ^Never pull it. | BACK() | | at 0,1.4,-1.0 2.6 | tick@born ; sting@Never
Nobody knows what's inside. The doctor just says: ^"You are." | rue() | papa confused shrug * | up | heartbeat@inside ; boing@You
My dad keeps his under two ^sweaters. | LIT() | papa@0,-1.7 r180 | up | tick ; boing@sweaters
The mayor has a ^padlock. | place(*zp(0, 0), P("box", 0, 0.32, w=0.22, h=0.2, d=0.08, y=0.95, color="#c8a030")) | maire@0,0 r180 | at 0,1.4,0 2.4 | click@padlock
And if you see one open on the street, you look at your ^feet. | rue() | moi worried bow | up | tick ; heartbeat@feet

This is Miss Bell. My ^teacher. | ECO() | lady happy wave | up | chime ; tick@teacher
She's the nicest person in the ^world. | ECO() | lady love | cl | hearts ; chime
This morning, she turned around to write on the ^board. | ECO(*zp(0, -2.6, o=0.45)) | lady@0,-2.6 r180 | up | tick@board
And her zipper was ^down. | BACK(1) | | at 0,1.4,-1.0 2.6 | sting ; heartbeat@down
Halfway. She didn't ^know. | ECO() | moi@0,-2.0 shocked | cl | heartbeat ; tick@know
Nobody else saw. So I got up. Very ^quietly. | ECO(*zp(.5, -2.8, o=0.45)) | lady@.5,-2.8 r180 ; moi@-.7,-2.0 r140 scared tiptoe | full 1.1 | tick ; tick@up ; tick@quietly
I just wanted to close ^it. | BACK(1) | | at 0,1.2,-1.0 2.2 | heartbeat
But it was ^dark in there. Really dark. Like a very big room. | dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=[]) /DARK | | at 0,1.6,-3 5 | heartbeat@dark ; heartbeat@room
And far, far away, somebody had left a little ^light on. | dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=[glow(0, -4.1, 0.22, 0.3, 0.04, 1.6, "#ffd060", 1.2)]) /DARK | | at 0,1.7,-4.1 3.0 | heartbeat ; magic@light
I put my face ^closer. | ECO() | moi@0,-2.0 scared | cl .9 | heartbeat
And in there, a tiny voice ^whispered: | dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=[glow(0, -4.2, 0.9, 1.5, 0.04, 0.2, "#ffd060", 0.7), B(0, -3.9, 0.34, 0.5, 0.2, 0.2, "#0a0a10"), B(0, -3.9, 0.3, 0.3, 0.26, 0.7, "#0a0a10")]) /DARK | | at 0,0.9,-4.0 2.6 | heartbeat ; sting@whispered
"Are you the ^real one, too?" | = | | at 0,0.85,-4.0 1.7 | sting@real ; heartbeat@too
Then Miss Bell stopped ^writing. | ECO(*zp(0, -2.6, o=0.45)) | lady@0,-2.6 r180 | cl | tick ; thud@writing ; heartbeat
Subscribe for ^part two! | ECO() | lady@0,-2.6 smile | cl .85 | "PART 2?" ; sting
''', "Here, everyone has a zipper on their back 🤐 (Part 1)")
