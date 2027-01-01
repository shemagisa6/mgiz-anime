import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#c68a5a", "shirt": "#5ac06a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#3a3a4a", "shoes": "#e84a4a", "hair": {"style": "curly", "color": "#1a100a"}}, ("#1a100a", "long", "#d88a3a"),
     voisin={"skin": "#f0dcc8", "shirt": "#8a98a8", "shirt_detail": "vest", "shirt2": "#5a6878", "pants": "#4a4a54", "hair": {"style": "side", "color": "#d8c8a0"}})
def WL(a, b, x=0, z=0.0, y=2.1, c="#ffd23a", k="#1a1a22", w=1.16):   # the warning label above the head
    return [B(x, z, w, 0.52, 0.05, y, c), B(x, z + 0.005, w, 0.06, 0.05, y, k), B(x, z + 0.005, w, 0.06, 0.05, y + 0.46, k), TXT(a, x, z + 0.035, y + 0.35, w - 0.16, 0.14, "#c8202e"), TXT(b, x, z + 0.035, y + 0.17, w - 0.14, 0.15, k)]
go('''
In this town, everybody comes with a ^warning label. | rue(*WL("WARNING", "TALKS A LOT")) | moi smile | at 0,1.55,0 3.6 | hook "READ IT FIRST" ; ding@warning
You're born with it. You can't ^change it. | LIT(*WL("WARNING", "NEVER SLEEPS", 0, -2.0)) | lea sleepy | at 0,1.55,-2 3.6 | tick@born ; thud@change
My dad's says: contains ^jokes. | KIN(*WL("WARNING", "CONTAINS JOKES", 0, -2.8, 2.5)) | papa laugh | at 0,1.8,-2.8 4.2 | boing@jokes
My teacher's says: do not ^shake. | ECO(*WL("DANGER", "DO NOT SHAKE", 0, -2.6, 2.85)) | prof angry cross_arms | at 0,2.05,-2.6 4.4 | thud@shake
The mayor's says: ^empty inside. He says it's a typo. | place(*WL("NOTICE", "EMPTY INSIDE", y=2.98)) | maire embarrassed | at 0,2.0,0 4.8 | boing@empty ; tick@typo
It's actually really ^useful. You always know who you're dealing with. | rue() | moi proud hands_hips | up | ding@useful

Then we got a new ^neighbor. Mr. Gray. | rue() | voisin smile wave | up | bell@neighbor
He's really nice. He brought us ^cookies. | rue(B(0.28, 0.42, 0.5, 0.04, 0.3, 0.98, "#f4f4fa"), *[B(0.14 + 0.14 * i, 0.42, 0.11, 0.05, 0.11, 1.02, "#c8884a") for i in range(3)]) | voisin happy hold | up 1.1 | chime@cookies
But he didn't have a ^label. | rue() | voisin smile | cl 1.1 | heartbeat ; sting@label
"It fell off," he ^said. | rue() | voisin happy * | cl | tick@fell ; heartbeat
Labels don't fall ^off. | SAL() | maman worried headshake | up | heartbeat@off

Last night, I was taking out the ^trash. | nrue() | moi bored walk | full | tick@trash
And I saw it, in his garbage can. Something ^yellow. | nrue(B(0, 0, 0.8, 0.95, 0.7, 0, "#4a5a5a"), B(0, 0, 0.86, 0.06, 0.76, 0.93, "#3a4848"), B(0.08, 0.1, 0.62, 0.34, 0.05, 0.9, "#ffd23a", ry=8)) | | at 0,0.85,0 2.7 | heartbeat@saw ; magic@yellow
It was ripped into four ^pieces. I put them back together. | NOIR(B(0, -1.8, 1.1, 0.5, 0.05, 1.1, "#ffd23a"), B(0, -1.77, 0.02, 0.5, 0.03, 1.1, "#8a6a10"), B(0, -1.77, 1.1, 0.02, 0.03, 1.34, "#8a6a10")) | | at 0,1.35,-1.8 2.8 | tick@ripped ; tick@pieces
It ^said: | NOIR() | moi worried | cl | heartbeat ; heartbeat@said
Do not let him ^in. | CL(B(0, -1.0, 1.36, 0.9, 0.04, 0.95, "#ffd23a"), TXT("DO NOT", 0, -0.96, 1.6, 1.0, 0.26, "#c8202e"), TXT("LET HIM IN", 0, -0.96, 1.25, 1.16, 0.26, "#1a1a22")) | | at 0,1.38,-1 3.6 | sting ; shake@in
I ran home. I locked the ^door. | NOIR(P("door", 0, -3.6, color="#7a4a2a")) | moi scared | up 1.1 | tick@ran ; click@locked
And from the kitchen, I heard my mom ^laughing. "Oh, Mr. Gray! Have another cookie!" | NOIR() | moi shocked | cl .9 | heartbeat@kitchen ; sting@Gray ; heartbeat@cookie
Subscribe for ^part two! | KIN() | voisin smile | cl 1.2 | "PART 2?" ; thud ; sting@two
''', "Here, everyone comes with a warning label ⚠️ (Part 1)")
