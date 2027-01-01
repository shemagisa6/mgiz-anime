import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#ff8a3a", "shirt_detail": "star", "shirt2": "#ffffff", "pants": "#3a5a8a", "shoes": "#ffffff", "hair": {"style": "bowl", "color": "#3a2010"}}, ("#3a2010", "long", "#6a9ad0"))
def CLAW(y=3.0, x=0, z=-1.6, op=1): return [B(x, z, 0.14, 9, 0.14, y + 0.7, "#8a909c"), B(x, z, 0.8, 0.5, 0.8, y + 0.4, "#d0d4dc"), B(x, z, 1.0, 0.12, 1.0, y + 0.4, "#e83a4a"), *[B(x + k * (0.62 if op else 0.42), z, 0.16, 1.0, 0.22, y - 0.55, "#c0c6d0", rz=k * (28 if op else 8)) for k in (-1, 1)], B(x, z + 0.42, 0.18, 0.95, 0.12, y - 0.5, "#b0b6c2")]
CP = lambda y=3.0, **k: place(*CLAW(y, **k)); NCP = lambda y=3.0, **k: nplace(*CLAW(y, **k))
LOOKS = {"CP": "DAY_SUN", "NCP": "NIGHT"}
go('''
In this town, a giant claw comes down from the ^sky. | CP(2.4) | | at 0,2.3,-1.6 6.2 | hook "DON'T MOVE" ; creak ; sting@sky
Once a month. Always on a ^Friday. It takes one person. | CP(2.1) | | at 0,2.1,-1.6 5.2 | bell@Friday ; thud@takes
We close the shops. We hold on to ^trees. | place() | maire scared | up | click@shops ; creak@trees
It hangs there. It ^wobbles. Everybody freezes. | place() | boulanger@-.5 scared ; prof@.5 scared | two | creak@wobbles ; heartbeat@freezes
Then it drops, and it closes, and it ^misses. | CP(1.5, op=0) | | at 0,1.7,-1.6 4.8 | thud@drops ; click@closes ; boing@misses
It nearly always misses. It's really ^bad at this. | rue() | papi laugh | up | boing@bad
It got my uncle by the ^pants once. It dropped him. He lost the pants. | rue() | papa embarrassed | full | thud@dropped ; boing@pants
He still wears two ^belts. And a rope. | rue() | papa embarrassed walk | up | tick@belts ; boing@rope

Nobody knows who's ^playing. | nplace() | maire worried look_around | up | heartbeat ; sting@playing
But my grandma says that when she was little, you could hear the ^coins. | KIN() | mamie sad * | up | ding ; ding@coins
Today's Friday. It came down over the ^school. | CP(2.6) | | at 0,2.3,-1.6 5.6 | bell@Friday ; creak@school
We were at recess. Nobody ^moved. The ball just rolled away. | champ() | lea@-.5 scared ; moi@.5 scared | two | heartbeat@moved ; tick@ball
It didn't wobble. | CP(2.4) | | at 0,2.3,-1.6 4.6 | heartbeat ; sting
It went straight for my best ^friend. | rue() | lea scared | cl | thud@straight ; heartbeat@friend
And it didn't ^miss. | CP(1.9, op=0) | lea@0,-1.6 scared dangle y.5 | at 0,1.7,-1.6 4.8 | click ; thud@miss ; shake@miss
I grabbed her foot. We went ^up together. | champ() | lea@0,-1.0 scared dangle y1.6 ; moi@0.05,-0.8 scared dangle y.2 | at 0,1.9,-1 5.6 | creak@grabbed ; magic@up
Over the roofs. Over the ^clouds. | champ(B(0, -4, 9, 0.5, 2, 0.2, "#ffffff"), B(1.5, -2.6, 2.4, 0.6, 1.4, 0.5, "#f4f8ff"), B(-1.6, -2.4, 2.0, 0.5, 1.2, 0.6, "#ffffff")) | moi@0,-1 scared dangle y.6 | up | magic@clouds ; heartbeat
And I saw a huge pair of ^eyes. And I heard a little girl say, "Mom! I got TWO!" | VIDE(*eyes(0, -3.4, 1.6, "#9ae0ff", 3.4)) | | at 0,1.7,-3.4 4.6 | sting@eyes ; heartbeat ; ding@TWO ; shake@TWO
Subscribe for ^part two! | VIDE() | moi@-.4,-1.7 shocked ; lea@.4,-1.7 shocked | two | "PART 2?" ; thud
''', "Here, a giant claw comes down from the sky 🕹️ (Part 1)")
