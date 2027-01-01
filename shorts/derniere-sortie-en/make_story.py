import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e0a878", "shirt": "#5a8a3a", "shirt_detail": "hoodie", "shirt2": "#ffffff", "pants": "#3a4060", "shoes": "#f4f4f4", "hair": {"style": "bowl", "color": "#1a1210"}, "backpack": "#d84a3a"}, ("#1a1210", "long", "#3a8ac0"))
def CAR(x=0, z=-2.4, c="#d84a4a", lit=True, face=False):
    o = [B(x, z, 2.3, 0.62, 1.1, 0.28, c), B(x, z - 0.05, 1.5, 0.55, 1.0, 0.9, c), B(x, z + 0.47, 1.25, 0.4, 0.03, 0.98, "#1a2230"), B(x - 0.5, z + 0.57, 0.3, 0.2, 0.02, 0.42, "#8a3030")]
    o += [B(x + s * 0.72, z + 0.5, 0.48, 0.48, 0.2, 0.02, "#17171c") for s in (-1, 1)] + [B(x + s * 0.72, z + 0.61, 0.2, 0.2, 0.02, 0.16, "#b8b8c0") for s in (-1, 1)]
    return o + ([glow(x + 1.14, z + 0.35, 0.06, 0.18, 0.25, 0.55, "#ffe9a0", 1.0)] if lit else [])
SCH = lambda *p, **k: rue(B(0, -4.2, 6.5, 3.6, 1.0, 0, "#b8604a"), B(0, -3.66, 2.6, 0.6, 0.06, 2.6, "#f4ecd0"), TXT("SCHOOL", 0, -3.6, 2.9, 2.1, 0.42, "#3a3a4a"), B(0, -3.66, 1.3, 2.0, 0.06, 0, "#3a5a7a"), *p, **k)
Z0["SCH"] = 0.0; LOOKS = {"SCH": "DAY_SUN"}
go('''
In this town, never be the last kid at ^pickup. | SCH()/GOLDEN | moi@0,-1.2 worried | full 1.15 | hook "LAST KID" ; bell ; sting@last
School's out at three. The cars come. The kids ^go. | SCH(*CAR(0.6, -1.6, "#4a8ad8")) | lea@-.7,-.6 happy wave | at 0,1.1,-1.2 4.4 | bell@three ; tick@cars ; pop@go
By three twenty, there's usually one kid ^left. | SCH()/GOLDEN | moi@0,-1.2 worried look_around | up 1.1 | tick@twenty ; heartbeat@left
And at three thirty, there's one more ^car. | SCH(*CAR(0, -1.6))/GOLDEN | | at 0,0.95,-1.6 6.2 | heartbeat@thirty ; sting@car
It always looks like your ^mom's. | rue(*CAR(0, -1.6))/GOLDEN | | at 0,0.95,-1.4 5.0 | heartbeat ; tick@looks
Same color. Same dent. Same gum on the ^seat. | = | | at -0.4,0.7,-1.2 2.0 | tick@color ; tick@dent ; boing@gum
The kids who get in come back on Monday. They're really, ^really polite. | ECO() | lea@-.45 smile ; moi@.45 scared | two | bell@Monday ; heartbeat@really ; sting@polite

Yesterday, it was ^me. | SCH()/GOLDEN | moi@0,-1.2 scared | cl | heartbeat ; thud@me
The window went down. "Hi, sweetie," she said. "Get ^in." | VIDE(B(0, -1.55, 2.6, 1.0, 0.1, 0, "#d84a4a"))/GOLDEN | maman smile * | up | creak@window ; chime@sweetie ; heartbeat@in
It was her voice. It was her ^hair. | = | maman smile | cl | tick@voice ; tick@hair
But my mom never calls me ^sweetie. | SCH()/GOLDEN | moi@0,-1.2 confused | cl | sting@never ; heartbeat@sweetie
"What's the ^password?" I said. | SCH()/GOLDEN | moi@0,-1.2 determined * | up | thud@password
She kept ^smiling. "We don't need a password. It's cold." | VIDE(B(0, -1.55, 2.6, 1.0, 0.1, 0, "#d84a4a"))/NIGHT | maman smile * | cl .9 | heartbeat@smiling ; heartbeat@password ; sting@cold

Then my phone ^buzzed. It was my mom. | SCH()/GOLDEN | moi@0,-1.2 shocked phone | up | click@buzzed ; sting@mom
"Running late. Stay with your ^teacher." | CL(B(0, -1.0, 1.35, 2.0, 0.06, 0.45, "#17171f"), B(0, -0.96, 1.2, 1.7, 0.02, 0.6, "#dfe8f4"), B(0, -0.94, 1.05, 0.95, 0.02, 1.0, "#ffffff"), TXT("MOM", 0, -0.92, 2.08, 0.6, 0.24, "#3a6ad0"), TXT("RUNNING LATE.", 0, -0.92, 1.72, 0.95, 0.2, "#2a2a3a"), TXT("STAY WITH", 0, -0.92, 1.46, 0.8, 0.2, "#2a2a3a"), TXT("YOUR TEACHER", 0, -0.92, 1.2, 0.95, 0.2, "#c8202e")) | | at 0,1.35,-1 3.5 | ding ; heartbeat@teacher
I turned around. My teacher was at the ^door. She was waving. | SCH()/GOLDEN | prof@0,-2.9 smile wave | up 1.15 | tick@turned ; ding@teacher
"Go on," she said. "Your mom's ^here." | SCH()/GOLDEN | prof@0,-2.9 smile * | cl 1.1 | heartbeat ; sting@here
She had the same ^smile. | SCH()/NIGHT | prof@0,-2.9 smile | cl .85 | heartbeat ; sting@same ; shake@smile
Subscribe for ^part two! | SCH(*CAR(0.9, -2.4))/NIGHT | moi@-.45,-.9 scared | at 0,1.0,-1.4 5.0 | "PART 2?" ; thud
''', "Here, never be the last kid at pickup 🚗 (Part 1)")
