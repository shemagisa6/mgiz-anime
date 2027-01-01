import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f6d8c0", "shirt": "#c84a5a", "shirt_detail": "stripes", "shirt2": "#f8e8d0", "pants": "#4a5a7a", "shoes": "#6a4a3a", "hair": {"style": "pigtails", "color": "#e0b060"}, "freckles": True}, ("#e0b060", "long", "#5a8ac0"), gus_={"skin": "#f8dcc4", "shirt": "#e8703a", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#4a4a3a", "hair": {"style": "bowl", "color": "#8a4a20"}, "kid": True})
SAL = lambda *p, **k: R("home", *p, bare=True, wall="#d8c8a0", window_x=-3.0, **k); SALN = lambda *p, **k: SAL(*p, night=True, **k)
LOOKS = {"SALN": "DARK"}; ZS = {"SAL": -1.8, "SALN": -1.8}
SC = lambda n=10, x=0, z=-1.0, y=0.5, w=0.9: [B(x, z, w, 0.18, 0.1, y + 0.18 * i, ("#ffd23a", "#ff8a4a", "#e84a6a", "#8a5ad0", "#4a8ae0", "#4ac08a")[i % 6]) for i in range(n)]
go('''
In this town, your grandma ^knits your life. | SAL(*SC(6, 0.9, -2.0, 0.3, .7)) | mamie@-.2 smile sit | up | hook "SHE KNITS YOUR LIFE" ; chime ; sting@knits
It's a long, long scarf. She starts it the day you're ^born. | CL(*SC(12, 0, -1.0, 0.3)) | | at 0,1.35,-1 3.0 | tick@long ; bell@born
Yellow's a good ^day. Blue's a sad one. | CL(*SC(12, 0, -1.0, 0.3)) | | at 0,1.6,-1 1.9 | ding@day ; heartbeat@sad
Red's when you fall in ^love. Or off a bike. | rue() | lea love | up | hearts@love ; thud@bike
Grey's for ^Mondays. Everybody's got a lot of grey. | rue() | papa bored | up | tick@Mondays ; boing@lot
And whatever she knits, it ^happens. | KI() | mamie smug | cl | heartbeat ; magic@happens
My brother's got a ^hole in his. It was a Tuesday. He won't talk about it. | rue() | gus_ embarrassed | up | pop@hole ; boing@Tuesday
I asked her once what she was making for ^tomorrow. She just smiled. | SAL() | mamie@-.2 smile sit | up | tick@once ; heartbeat@smiled

Mine's the ^prettiest. She never stops. Even when she eats. | SAL() | mamie happy eat | up | hearts@prettiest ; boing@eats
Last night, I couldn't ^sleep. I went down. She was still knitting. | SALN(*SC(5, 0.9, -2.0, 0.3, .7)) | mamie@-.2 sad sit | up | creak@sleep ; tick@knitting
But she wasn't going ^forward. | SALN() | mamie sad | cl | heartbeat ; sting@forward
She was pulling it ^out. Row by row. | CL(*SC(6, 0, -1.0, 0.3), *[B(0.5 + 0.1 * (i % 3), -0.9, 0.04, 0.5, 0.04, 0.4 + 0.3 * i, "#4a8ae0", rz=24 * (-1) ** i) for i in range(5)]) | | at 0,1.1,-1 2.8 | thud@out ; tick@Row ; tick@row
There was blue wool all over the ^floor. And red. And yellow. | SALN() | moi shocked look_around | up | heartbeat@floor ; tick@red ; tick@yellow
"Grandma? What are you ^doing?" | SALN() | moi worried * | cl | heartbeat@doing
She was ^crying. "I made a mistake," she said. "In March. I have to go back." | SALN() | mamie cry * | cl | heartbeat@crying ; sting@March ; tick@back
"What's in ^March?" | SALN() | moi scared * | cl | heartbeat@March
She held up the ^end. The last row was black. | CL(*SC(11, 0, -1.0, 0.5), B(0, -0.98, 0.94, 0.2, 0.12, 0.3, "#08080c")) | | at 0,0.9,-1 2.2 | sting@end ; thud@black
And then my grandma ran out of ^wool. | SALN() | mamie shocked | cl .85 | heartbeat@ran ; sting@wool
Subscribe for ^part two! | SALN() | moi shocked | cl .85 | "PART 2?" ; bell
''', "Here, your grandma knits your life 🧶 (Part 1)")
