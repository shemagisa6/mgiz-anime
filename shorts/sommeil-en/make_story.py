import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#8a5a3c", "shirt": "#5a6af0", "shirt_detail": "stars", "shirt2": "#ffe070", "pants": "#2a2a4a", "shoes": "#f4f4f4", "hair": {"style": "short", "color": "#140e0a"}}, ("#140e0a", "curly", "#e89a4a"),
     ven={"skin": "#d8dce8", "shirt": "#2a2438", "shirt_detail": "collar", "shirt2": "#c8a0ff", "pants": "#1a1626", "hair": {"style": "sidepart", "color": "#1a1626"}, "hat": {"type": "tophat", "color": "#2a2438"}})
JAR = lambda x, z, y, c="#8ab0ff", s=1.0: [B(x, z, 0.34 * s, 0.4 * s, 0.34 * s, y, "#dfe8f4"), glow(x, z + 0.03 * s, 0.28 * s, 0.28 * s, 0.32 * s, y + 0.03 * s, c, 1.1), B(x, z, 0.28 * s, 0.09 * s, 0.28 * s, y + 0.4 * s, "#8a5a34")]
def STAND(*p, **k): return nrue(B(0, -0.6, 2.0, 0.95, 0.6, 0, "#5a3a6a"), *JAR(-0.6, -0.6, 0.95), *JAR(0.6, -0.6, 0.95, "#c8a0ff"), *p, **k)
go('''
In this town, you can sell your ^sleep. | STAND() | ven@0,-1.4 smile | at 0,1.4,-1 4.0 | hook "SLEEP: $10/HR" ; chime@sleep
Ten dollars an ^hour. A man comes to your window with a jar. | CL(*JAR(0, -1.0, 1.0, "#8ab0ff", 1.6)) | | at 0,1.35,-1 2.4 | ding@hour ; tick@jar
You breathe in it. You're not ^tired anymore. | LIT() | moi amazed | up | magic ; ding@tired
The baker sold six years. He's never ^late. | SHOP() | boulanger shocked * | up | tick@years ; boing@late
And the mayor buys it. He's been asleep since ^March. | place(P("bed", 0, -0.5)) | maire@0,-0.2 y.62 sleepy lie | bed | bell ; boing@March
There's only one rule. Never sell your last ^night. | STAND() | ven@0,-1.4 neutral point_up * | cl | heartbeat ; sting@last

I wanted a ^skateboard. Three hundred dollars. | rue(B(0.5, 0.2, 0.34, 1.3, 0.08, 0.12, "#ff5a8a"), B(0.5, 0.25, 0.34, 0.16, 0.02, 0.7, "#ffe040"), *[B(0.5 + k * 0.13, 0.12, 0.08, 0.14, 0.14, y, "#f4f4f4") for k in (-1, 1) for y in (0.32, 1.05)]) | moi@-.45,0 love | at 0,1.2,0 4.2 | ding@skateboard
So I sold a night. Then ^another one. | STAND() | ven@.45,-1.4 smile ; moi@-.45,-1.4 happy | two | tick@night ; tick@another
At first, it's fun. You have the whole night for ^you. | nrue() | moi happy dance | full | chime ; confetti@you
After a week, I noticed the ^others. | nrue() | moi worried look_around | up | heartbeat ; sting@others
Everybody who sold their sleep. Standing in the street. Not ^moving. | nrue() | boulanger@-1.0 neutral ; prof@0 neutral ; papi@1.0 neutral | two | heartbeat ; sting@moving
"What are they ^doing?" I asked the man. | STAND() | moi@0,-1.4 scared * | cl | heartbeat@doing
"^Dreaming," he said. "You have to dream sometime, kid. They do it with their eyes open." | STAND() | ven@0,-1.4 smile * | cl | magic@Dreaming ; sting@open
Then he looked at his little ^book. | STAND() | ven@0,-1.4 smug hold h=book | up | tick@book
"You've got one night ^left," he said. "I'll give you ten thousand." | STAND() | ven@0,-1.4 smug * | cl .9 | heartbeat@left ; ding@thousand
I said no. I went home. I got into bed. I closed my ^eyes. | LIT() | moi@0,-2.7 y.55 sleepy lie | bed | thud@no ; tick@home ; heartbeat@eyes
And I heard my mom, downstairs. "He's nine," she said. "He won't ^miss it." | KIN() | maman@.4 worried * r-20 ; ven@-.4 smile r20 | two | heartbeat ; sting@miss ; shake@miss
Subscribe for ^part two! | STAND() | ven@0,-1.4 smile wave | up | "PART 2?" ; thud
''', "Here, you can sell your sleep 💤 (Part 1)")
