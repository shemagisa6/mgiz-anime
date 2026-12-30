import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#8a5634", "shirt": "#f0c030", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#3a5a8a", "shoes": "#e85a3a", "hair": {"style": "pigtails", "color": "#17100c"}}, ("#17100c", "long", "#c84a5a"),
     gm={"skin": "#8a5634", "shirt": "#7a5aa8", "shirt_detail": "collar", "shirt2": "#ffffff", "dress": "#7a5aa8", "hair": {"style": "bun", "color": "#d8d8d8"}, "glasses": True},
     a={"skin": "#f7d8b8", "shirt": "#e8503a", "pants": "#3a4a6a", "hair": {"style": "messy", "color": "#d8a040"}, "kid": True},
     b={"skin": "#c68a5a", "shirt": "#4aa86a", "pants": "#4a3a5a", "hair": {"style": "bob", "color": "#2a1810"}, "kid": True},
     c={"skin": "#f7dcc0", "shirt": "#5a8ae0", "pants": "#33415c", "hair": {"style": "ponytail", "color": "#c85a2a"}, "kid": True},
     d={"skin": "#a86a40", "shirt": "#b07ad8", "pants": "#3a3a4a", "hair": {"style": "curly", "color": "#1c120c"}, "kid": True},
     x={"skin": "#c8ccd0", "shirt": "#6a6e74", "shirt_detail": "vest", "shirt2": "#a8acb0", "pants": "#4a4e54", "hair": {"style": "side", "color": "#1a1a1e"}, "kid": True, "faceless": True})
for k in "abcd": CAST[k + "g"] = dict(CAST[k], skin="#d0ccc0", shirt="#8a867a", pants="#5a564c", hair=dict(CAST[k]["hair"], color="#4a463c"))
CAST["gmg"] = dict(CAST["moi"], skin="#a8a498", shirt="#8a867a", pants="#5a564c", hair={"style": "pigtails", "color": "#2a281f"})
def FR(*p, c="#f4f0e4", wall="#8ab0d0"): return dict(type="room", style="school", furnish=False, wall=wall, window_x=30, pieces=[B(0, -0.2, 2.6, 0.5, 0.05, 0.05, c), B(0, -0.2, 2.6, 0.4, 0.05, 2.35, c), B(-1.05, -0.2, 0.3, 2.4, 0.05, 0.2, c), B(1.05, -0.2, 0.3, 2.4, 0.05, 0.2, c), *p])
def OLD(*p): return FR(*p, c="#d8ccac", wall="#a8a08a")
FC = "at 0,1.4,-0.5 4.2"
LOOKS = {"FR": "INDOOR_COOL", "OLD": "INDOOR_WARM"}
ZS = {"FR": -1.6, "OLD": -1.6}
go('''
In this town, there's always one ^extra kid in the class photo. | FR(TXT("CLASS 5B", 0, -0.15, 0.3, 1.2, 0.2, "#3a3a4a")) | a@-.5,-1.6 smile ; b@0,-1.6 happy ; c@.5,-1.6 smile ; x@.25,-3.2 y.35 faceless | FC | hook "COUNT THE KIDS" ; click ; sting@extra
There are twenty-four kids in my class. On the picture, there are ^twenty-five. | FR(TXT("24 + 1", 0, -0.15, 0.3, 1.2, 0.24, "#c82a2a")) | a@-.5,-1.6 smile ; b@0,-1.6 happy ; c@.5,-1.6 smile ; x@.25,-3.2 y.35 faceless | FC | tick ; heartbeat@picture
Always a boy. Always in the back row. Always a little bit ^gray. | FR() | x@0,-3.0 faceless | at 0,1.5,-3.0 3.6 | tick ; heartbeat@row ; sting@gray
"It's the camera," says my ^teacher. | ECO() | prof smile * shrug | up | click@camera ; boing@teacher
But I like to look at old ^pictures. | LIT() | moi@0,-1.7 think | up | tick

This is my mom's class. He's ^there. | FR(TXT("1998", 0, -0.15, 0.3, 1.2, 0.24, "#3a3a4a"), c="#f0e4c8", wall="#c8a878") | d@-.5,-1.6 smile ; a@0,-1.6 happy ; b@.5,-1.6 smile ; x@-.25,-3.0 y.35 faceless | FC | click ; sting@there
This is Grandma's class. He's there, ^too. | OLD(TXT("1962", 0, -0.15, 0.3, 1.2, 0.24, "#3a3a2a")) | cg@-.5,-1.6 smile ; gmg@0,-1.6 smile ; dg@.5,-1.6 smile ; x@.25,-3.4 y.35 faceless | FC | click ; sting@too
Same shirt. Same hair. He never gets any ^older. | OLD() | x@0,-3.0 faceless | at 0,1.6,-3.0 2.8 | heartbeat ; heartbeat@hair ; thud@older
I showed it to Grandma. She put her tea ^down. | KI() | gm worried | up | tick ; thud@down
"That's not the ^same picture," she said. | KI() | gm scared * | cl | sting@same
"In 1962, he was in the last ^row. I remember. Now, he's in the third." | OLD(TXT("1962", 0, -0.15, 0.3, 1.2, 0.24, "#3a3a2a")) | cg@-.55,-1.4 smile ; gmg@0,-1.4 smile ; dg@.55,-1.4 smile ; x@.27,-2.1 y.3 faceless | FC | heartbeat@row ; sting@third

I put all the pictures on the floor. Sixty ^years of them. | LIT(*[B(-0.6 + 0.4 * (i % 4), -1.3 - 0.4 * (i // 4), 0.32, 0.02, 0.26, 0, "#f4f0e4") for i in range(12)], *[B(-0.6 + 0.4 * (i % 4), -1.3 - 0.4 * (i // 4), 0.24, 0.025, 0.18, 0, "#7a9ab0") for i in range(12)]) | moi@0,-2.9 worried bow | at 0,0.8,-1.9 4.0 | tick ; tick@floor ; heartbeat@years
Every year, he moves one ^step closer. | FR(TXT("LAST YEAR", 0, -0.15, 0.3, 1.2, 0.2, "#3a3a4a")) | a@-.55,-1.6 smile ; moi@0,-1.6 smile ; b@.55,-1.6 smile ; x@.27,-2.2 y.3 faceless | FC | heartbeat ; thud@step
Closer to ^what? | LIT() | moi@0,-1.7 scared | cl | heartbeat
This morning, we got the new ^picture. | FR() | a@-.5,-1.6 happy ; b@.5,-1.6 happy | FC | click ; tick
I'm in the front row. I'm ^smiling. | FR(TXT("THIS YEAR", 0, -0.15, 0.3, 1.2, 0.2, "#c82a2a")) | moi@0,-1.5 smile ; a@-.55,-1.7 smile ; b@.55,-1.7 smile | FC | tick ; heartbeat@smiling
And there's a grey hand on my ^shoulder. | FR(B(0.24, -1.22, 0.17, 0.14, 0.3, 1.2, "#c8ccd0"), *[B(0.18 + 0.05 * i, -1.06, 0.035, 0.12, 0.05, 1.1, "#c8ccd0") for i in range(4)]) | moi@0,-1.5 smile ; x@.2,-2.0 y.25 faceless | at 0,1.5,-1.6 2.6 | sting@hand ; heartbeat@shoulder
It's not on the picture ^anymore. It's cold. | LIT(B(0.24, -1.42, 0.17, 0.14, 0.3, 1.2, "#c8ccd0"), *[B(0.18 + 0.05 * i, -1.26, 0.035, 0.12, 0.05, 1.1, "#c8ccd0") for i in range(4)]) | moi@0,-1.7 scared | cl 1.2 | heartbeat ; sting@anymore ; shake@cold
Subscribe for ^part two! | = | moi@0,-1.7 scared | cl .95 | "PART 2?" ; thud
''', "Here, there's one extra kid in every class photo 📸 (Part 1)")
