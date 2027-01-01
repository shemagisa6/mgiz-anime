import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f7d8b8", "shirt": "#4ab0a0", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#5a4a7a", "shoes": "#ffffff", "hair": {"style": "ponytail", "color": "#e0b040"}}, ("#e0b040", "long", "#d86a5a"),
     pere2={"skin": "#f7d8b8", "shirt": "#6a4a3a", "shirt_detail": "vest", "shirt2": "#8a6a4a", "pants": "#3a3a44", "hair": {"style": "side", "color": "#e0b040"}},
     mere2={"skin": "#f7d8b8", "shirt": "#4a6a5a", "shirt_detail": "collar", "shirt2": "#f4f4f4", "pants": "#3a3a44", "hair": {"style": "bun", "color": "#e0b040"}})
def KY(x=0, z=-1.0, y=1.0, s=1.0, c="#f0c030"):
    b = lambda dx, w, h, yy, cc=c: B(x + dx * s, z, w * s, h * s, 0.08 * s, y + yy * s, cc)
    return [b(-0.34, 0.34, 0.08, 0.26), b(-0.34, 0.34, 0.08, 0.0), b(-0.48, 0.08, 0.3, 0.02), b(-0.2, 0.08, 0.3, 0.02), b(0.16, 0.7, 0.09, 0.125), b(0.32, 0.08, 0.14, 0.0), b(0.46, 0.08, 0.18, -0.04)]
MAI = lambda *p, **k: nrue(B(0, -2.6, 4.6, 3.6, 1.0, 0, "#a894bc"), B(0, -2.6, 5.0, 0.3, 1.3, 3.6, "#5a4a78"), B(0, -2.06, 1.0, 2.0, 0.08, 0, "#5a2a22"), B(0.34, -2.0, 0.08, 0.1, 0.06, 0.95, "#f0c030"), *[B(s * 1.2, -2.08, 0.7, 0.8, 0.06, 1.3, "#1a2030") for s in (-1, 1)], *p, **k)
def CAD(x, y, *c, z=-4.1, s=1.0):   # a framed family picture made of heads
    o = [B(x, z, 1.1 * s, 0.9 * s, 0.05, y, "#8a5a34"), B(x, z + 0.03, 0.98 * s, 0.78 * s, 0.02, y + 0.06 * s, "#d8e4ec")]
    for i, (skin, hair, sh) in enumerate(c):
        xx = x + (i - (len(c) - 1) / 2) * 0.3 * s; kid = i == 1
        yy = y + (0.12 if kid else 0.22) * s
        o += [B(xx, z + 0.05, 0.28 * s, 0.24 * s, 0.02, y + 0.06 * s, sh), B(xx, z + 0.06, 0.2 * s, 0.2 * s, 0.02, yy + 0.16 * s, skin), B(xx, z + 0.07, 0.22 * s, 0.07 * s, 0.03, yy + 0.33 * s, hair)] + [B(xx + e * 0.045 * s, z + 0.075, 0.025 * s, 0.035 * s, 0.01, yy + 0.25 * s, "#14141c") for e in (-1, 1)]
    return o
FAM = (("#f7d8b8", "#e0b040", "#6a4a3a"), ("#f7d8b8", "#e0b040", "#4ab0a0"), ("#f7d8b8", "#e0b040", "#4a6a5a"))
go('''
In this town, your house key opens one other ^door. | CL(*KY(0, -1.0, 1.2, 1.1)) | | at 0,1.42,-1 3.4 | hook "WHICH DOOR?" ; click@key ; sting@door
Nobody knows which ^one. You're not supposed to look. | rue() | moi smile hold | up | tick@knows ; thud@look
Everybody ^looks. | rue() | lea smug turn_key | up | boing ; click@looks
The baker's opens the bank. So he bakes ^really calmly. | rue() | boulanger smug | up 1.1 | ding@bank ; boing@calmly
My dad's opens the school. He's never ^told anybody. | rue() | papa embarrassed | up | bell@school ; tick@told
My teacher's opens a bathroom, at a ^gas station. | ECO() | prof bored | cl 1.1 | boing@station

I tried mine on every door in ^town. It took all summer. | rue() | moi determined turn_key | up | click@mine ; click@door ; tick@summer
There was only one ^left. The empty house, on Elm Street. | MAI() | | at 0,1.9,-2.2 7.6 | heartbeat@left ; sting@empty
Nobody's ever ^lived there. That's what my mom says. | KIN() | maman worried | up | heartbeat@lived ; tick@mom
I put in the key. ^Click. | MAI() | moi@0,-1.2 worried turn_key r160 | at 0,1.3,-1.6 4.0 | tick@key ; click@Click ; creak

Inside, the lights were ^on. There was dinner on the table. | KIN(*[B(x, -1.75, 0.34, 0.04, 0.28, 0.94, "#f4f4fa") for x in (-0.42, 0, 0.42)], *[B(x, -1.75, 0.2, 0.08, 0.16, 0.98, c) for x, c in ((-0.42, "#c86a3a"), (0, "#5ab04a"), (0.42, "#c86a3a"))]) | | X([0.3, 2.5, 1.2], [0, 0.9, -1.9], [0.2, 2.3, 0.7]) | click@lights ; heartbeat@dinner
Three ^plates. | = | | X([0.1, 2.2, 0.2], [0, 0.9, -1.8], [0, 2.0, -0.1]) | tick ; sting@plates
There were pictures on the ^wall. They were all pictures of me. | SAL(*CAD(0, 1.5, *FAM, z=-3.9, s=1.3)) | | at 0,2.0,-3.8 3.6 | tick@wall ; sting@me
With two people I've never ^seen. | = | | at 0,2.05,-3.8 2.3 | heartbeat@people ; sting@seen
There was a bedroom. It had my name on the ^door. | NOIR(P("door", 0, -3.6, color="#7a5ac8"), B(0, -3.44, 0.76, 0.3, 0.03, 1.5, "#fff4d8"), TXT("EMMA", 0, -3.41, 1.65, 0.6, 0.18, "#c8204a")) | | at 0,1.5,-3.4 3.4 | heartbeat@bedroom ; sting@door
I turned around to ^leave. | NOIR() | moi scared | cl | heartbeat
And the front door ^opened. | NOIR() | pere2@-.42,-2.4 happy ; mere2@.42,-2.4 happy | two 1.3 | creak@opened ; sting@opened
"You're home ^early," she said. | NOIR() | mere2 smile * | cl 1.1 | heartbeat@home ; sting@early
Subscribe for ^part two! | NOIR() | moi shocked | cl .9 | "PART 2?" ; thud ; shake
''', "Here, your key opens one other door 🔑 (Part 1)")
