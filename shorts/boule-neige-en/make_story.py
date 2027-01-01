import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#b07a50", "shirt": "#7a4ac8", "shirt_detail": "hoodie", "pants": "#3a3a4a", "shoes": "#4ae0c0", "hair": {"style": "curly", "color": "#2a160c"}}, ("#2a160c", "bun", "#4a8ac8"))
SN = "#cdd8e6"
def GL(x=0, z=-1.8, y=0.94, s=1.0, me=True, snow=0):   # the snow globe: a base, a frame, tiny houses
    b = lambda dx, dz, w, h, d, yy, c: B(x + dx * s, z + dz * s, w * s, h * s, d * s, y + yy * s, c)
    o = [b(0, 0, 0.9, 0.16, 0.7, 0, "#7a3a2a"), b(0, 0, 0.8, 0.06, 0.62, 0.16, SN)] + [b(sx * 0.42, sz * 0.31, 0.03, 0.72, 0.03, 0.18, "#a8d0e8") for sx in (-1, 1) for sz in (-1, 1)] + [b(0, 0, 0.9, 0.04, 0.68, 0.9, "#a8d0e8")]
    for dx, dz, c, r in ((-0.24, -0.12, "#e8b0c0", "#a04040"), (0.24, -0.14, "#a8c8e8", "#4a5a9a"), (0.02, -0.2, "#f0d890", "#8a5a3a")): o += [b(dx, dz, 0.2, 0.2, 0.16, 0.22, c), b(dx, dz, 0.24, 0.07, 0.2, 0.42, r), b(dx, dz + 0.085, 0.05, 0.09, 0.01, 0.22, "#5a3a22")]
    if me: o += [b(0.02, 0.1, 0.07, 0.1, 0.05, 0.22, "#7a4ac8"), b(0.02, 0.1, 0.07, 0.07, 0.06, 0.32, "#b07a50"), b(0.02, 0.1, 0.085, 0.03, 0.075, 0.38, "#2a160c")]
    import random; R_ = random.Random(3)
    return o + [b(R_.uniform(-0.36, 0.36), R_.uniform(-0.1, 0.28), 0.025, 0.025, 0.025, R_.uniform(0.3, 0.85), "#ffffff") for _ in range(snow)]
WH = lambda *p, h=0.05, **k: rue(B(0, 0, 14, h, 9, 0, SN), *p, **k); Z0["WH"] = 0.0; LOOKS = {"WH": "OVERCAST"}
go('''
In this town, one kid decides if there's ^school. | KI(*GL(0, -1.75)) | moi smug | at 0,1.45,-2.4 3.6 | hook "SNOW DAY" ; magic ; chime@school
It's ^me. | KI(*GL(0, -1.75)) | moi proud hands_hips | at 0,1.5,-2.5 3.0 | ding
I found a snow globe at a yard sale. It's got our whole town ^inside. | CL(*GL(0, -1.0, 1.0, 1.5, me=False)) | | at 0,1.7,-1 3.4 | tick@globe ; magic@inside
If I shake it, it ^snows. For real. | WH() | moi amazed point_up | up | snow ; magic@shake ; chime@snows
On Monday, we had a math test. I shook it ^once. No school! | CL(*GL(0, -1.0, 1.0, 1.5, me=False, snow=40)) | | at 0,1.7,-1 3.2 | shake@shook ; bell@school ; snow
On Tuesday, I shook it ^twice. No school. No road. | WH(h=0.55) | moi@0,0 y.5 happy cheer | full | shake@shook ; snow ; thud@road
On Wednesday, we had broccoli for lunch. So I shook it ^really hard. | CL(*GL(0, -1.0, 1.0, 1.5, me=False, snow=90)) | | at 0,1.7,-1 2.9 | boing@broccoli ; shake@really ; thud@hard ; snow
By Friday, the mayor was living on his ^roof. | rue(B(0, -3.0, 6, 2.2, 3, 0, SN), B(0, -2.0, 2.4, 0.16, 1.4, 2.2, "#a04040"))/OVERCAST | maire@0,-2.0 y2.35 bored sit | at 0,3.4,-2 4.4 | snow ; boing@roof
"Who keeps ^doing this?" said my teacher. I looked at my shoes. | ECO() | prof angry * hands_hips | up 1.1 | thud@doing ; tick@shoes

Then, last night, I looked a little ^closer. | LIT(*GL(0, -1.35, 0.75, 1.0, snow=8)) | moi@0,-2.1 confused | at 0,1.35,-1.8 3.2 | heartbeat ; magic@closer
There was a tiny house. There was a tiny ^me. | CL(*GL(0, -1.0, 1.0, 1.5)) | | at 0.02,1.5,-0.9 2.2 | tick@house ; sting@me
I ^waved. He waved. | LIT() | moi smile wave | up | tick@waved ; heartbeat
He was holding a tiny ^globe. | CL(*GL(0, -1.0, 1.0, 1.5), B(0.03, -0.72, 0.1, 0.035, 0.07, 1.36, "#7a3a2a"), glow(0.03, -0.72, 0.08, 0.07, 0.06, 1.395, "#d8f0ff", 0.6)) | | at 0.03,1.48,-0.75 1.6 | heartbeat ; sting@globe
So I thought: if I'm holding ^him… | LIT() | moi worried think | cl | heartbeat@thought ; heartbeat@him
I looked ^up. | nrue() | moi scared | cl | sting@up
There was a hand in the ^sky. | champ(B(-0.3, -7, 3.2, 1.6, 1.0, 5.0, "#b07a50"), *[B(-1.5 + 0.8 * i, -6.8, 0.6, 1.5, 0.8, 3.7 - 0.15 * (i % 2), "#b07a50") for i in range(4)], B(-0.3, -7.05, 3.6, 2.2, 1.1, 6.5, "#7a4ac8"), night=True)/NIGHT | | at 0,3.9,-5 10.5 | sting ; shake ; heartbeat@sky
And somebody, really far away, said: "Ooh. A ^math test." | nrue() | moi shocked | cl .9 | heartbeat@far ; sting@math ; shake@test
Subscribe for ^part two! | CL(*GL(0, -1.0, 1.0, 1.5, snow=50)) | | at 0,1.7,-1 3.2 | "PART 2?" ; thud ; shake
''', "Here, one kid decides if there's school ❄️ (Part 1)")
