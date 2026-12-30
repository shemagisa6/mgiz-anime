import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e8b88c", "shirt": "#58b8a8", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#6a4a3a", "shoes": "#e85a4a", "hair": {"style": "short", "color": "#e0c060"}, "freckles": True}, ("#e0c060", "wavy", "#a85ac0"))
JAR = lambda x, z, y, c="#6ac8ff", f=0.5, s=1.0: [B(x, z, 0.3 * s, 0.4 * s, 0.3 * s, y, "#d8eef8"), B(x, z + 0.02 * s, 0.31 * s, 0.4 * f * s, 0.31 * s, y, c), B(x, z, 0.24 * s, 0.07 * s, 0.24 * s, y + 0.4 * s, "#a87a4a")]
go('''
In this town, you pay with your ^tears. | SHOP(*JAR(0.0, -1.0, 0.9)) | boulanger@0,-1.8 smile reach | up | hook "PAY IN TEARS" ; ding ; heartbeat@tears
One tear, one bread. Ten tears, a pair of ^shoes. | CL(*JAR(-0.36, -1, 0.95, f=0.2), *JAR(0.36, -1, 0.95, f=0.9)) | | at 0,1.25,-1 3.2 | ding ; ding@Ten ; tick@shoes
Sad tears are worth ^one. Happy tears are worth a hundred. | CL(*JAR(-0.36, -1, 0.95, "#5a8ac8", 0.7), *JAR(0.36, -1, 0.95, "#ffd84a", 0.7), glow(0.36, -1.3, 0.44, 0.6, 0.05, 0.9, "#ffe890", 0.7)) | | at 0,1.25,-1 3.2 | thud@one ; magic@hundred
So the richest man in town is the guy who chops ^onions. | KI(*[B(-0.5 + 0.3 * i, -1.75, 0.2, 0.2, 0.2, 0.94, "#e8d8b0" if i % 2 else "#c878a8") for i in range(5)]) | papi cry * | up | tick ; boing@onions
And nobody has seen a happy tear in ^years. | rue() | prof sad | up | heartbeat@years

My mom's a ^nurse. She used to cry every night. We ate really well. | KI() | maman cry | up | heartbeat@nurse ; ding@well
Then one day, she just ^stopped. | KI() | maman bored | cl | thud@stopped ; heartbeat
"I'm ^empty," she said. | KI() | maman bored * | cl .9 | heartbeat@empty
We sold the TV. We sold the ^chairs. | dict(type="room", style="home", furnish=False, night=True, wall="#8a8a9a", window_x=-3, pieces=[]) | moi@0,-2 sad sit | full | tick@TV ; thud@chairs
I tried to help. I watched sad ^movies. I pinched my arm. | LIT() | moi cry bow | up | tick ; boing@pinched
Three tears. That's not even a ^sandwich. | CL(*JAR(0, -1, 0.95, f=0.1, s=1.3)) | | at 0,1.25,-1 2.2 | ding ; heartbeat@sandwich
So last night, I made dinner. With what we ^had. | KIN(B(0, -1.75, 0.6, 0.03, 0.5, 0.94, "#ffffff"), B(0, -1.75, 0.34, 0.12, 0.24, 0.97, "#d8a050")) | moi proud | up | tick ; chime@had
One potato. I cut it in the shape of a ^heart. It looked like a foot. | KIN(B(0, -1.75, 0.6, 0.03, 0.5, 0.94, "#ffffff"), B(-0.07, -1.75, 0.16, 0.16, 0.2, 0.97, "#e8b860"), B(0.08, -1.72, 0.16, 0.13, 0.26, 0.97, "#e8b860")) | | at 0,1.1,-1.75 1.8 | tick ; hearts@heart ; boing@foot
Mom looked at the potato. She looked at ^me. | KIN() | maman surprised bow | up | heartbeat ; heartbeat@me
And she laughed. She laughed so much that she ^cried. | KIN() | maman laugh laugh | cl | chime ; hearts@cried
And it was ^gold. | CL(glow(0, -1.0, 0.16, 0.24, 0.06, 1.3, "#ffd84a", 2.0), glow(0, -1.0, 0.08, 0.14, 0.06, 1.52, "#ffd84a", 2.0)) | | at 0,1.4,-1 1.8 | magic@gold ; sparkles@gold
We could've bought a ^house. | KIN() | moi amazed | cl | ding@house
She put it in a little jar, by the window. We're never going to ^spend it. | KIN(*JAR(0, -1.8, 0.94, "#ffd84a", 0.3, 1.2)) | maman@-.5,-2.8 happy ; moi@.5,-2.8 happy | two | chime ; hearts@spend
Subscribe. And tell me: when did you last cry ^laughing? | rue() | moi laugh wave | up | ding@laughing
''', "Here, you pay with your tears 😭")
