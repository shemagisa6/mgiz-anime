import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#e8d04a", "shirt_detail": "stripes", "shirt2": "#4a6ad8", "pants": "#6a7ab0", "shoes": "#ffffff", "hair": {"style": "short", "color": "#3a2414"}}, ("#3a2414", "long", "#8a5ac8"))
def MON(x=0, z=-1.0, y=0.9, s=1.0, n=1, c="#4ae06a"):
    b = lambda dx, dz, w, h, d, yy, c_, **k: B(x + dx * s, z + dz * s, w * s, h * s, d * s, y + yy * s, c_)
    return [b(0, 0, 0.62, 0.8, 0.3, 0, "#eef0f4"), b(0.2, 0, 0.07, 0.4, 0.07, 0.78, "#c8ccd4"), b(0, 0.155, 0.46, 0.26, 0.02, 0.44, "#1a2230")] + [b(-0.15 + 0.1 * i, 0.16, 0.05, 0.22, 0.02, 0.1, "#9aa0ac") for i in range(4)] + [glow(x + (-0.16 + 0.08 * i) * s, z + 0.17 * s, 0.05 * s, (0.05 + 0.035 * i) * s, 0.02, y + 0.49 * s, c if i < n else "#2a3444", 0.9 if i < n else 0.0) for i in range(5)]
BED = lambda *p: LIT(B(1.0, -2.0, 0.84, 0.62, 0.5, 0, "#8a5a34"), glow(1.2, -2.0, 0.28, 0.24, 0.26, 0.84, "#3a7aff", 0.6), B(1.2, -2.0, 0.07, 0.22, 0.07, 0.62, "#c8ccd4"), B(1.2, -2.0, 0.18, 0.04, 0.18, 0.62, "#c8ccd4"), *MON(0.84, -1.9, 0.62, 0.4, *p))
go('''
In this town, every house gets a baby ^monitor. | CL(*MON(0, -1.0, 0.95, 1.1, 2)) | | at 0,1.45,-1 3.3 | hook "DON'T TURN IT OFF" ; click ; sting@monitor
Even if you don't have a ^baby. | KI() | maman confused ; papa confused shrug | two 1.25 | boing@baby
The town gives it to you. You plug it in. You never turn it ^off. | rue() | maire smile hold | up | ding@town ; click@plug ; thud@off
Most nights, it just ^breathes. That's fine. That's normal. | CL(*MON(0, -1.0, 0.95, 1.1, 2)) | | at 0,1.45,-1 2.9 | heartbeat@breathes ; heartbeat@normal
But if it cries, you've got to ^sing. Any song. Until it stops. | SAL() | maman worried * | up | sting@cries ; chime@sing
My dad only knows the song from the ^pizza commercial. | NOIR() | papa happy dance | full 1.05 | chime ; boing@pizza

Last night, my parents were ^out. I was all alone. | BED(1) | moi worried | at 0.2,1.2,-2 3.8 | tick@out ; heartbeat@alone
And it started to ^cry. | CL(*MON(0, -1.0, 0.95, 1.1, 5, "#ff4a3a"))/DARK | | at 0,1.45,-1 2.7 | sting@cry ; shake@cry
So I ^sang. I did the pizza one. It stopped. | LIT() | moi embarrassed * | up | chime@sang ; boing@pizza ; tick@stopped
And then it said: "^Again." | CL(*MON(0, -1.0, 0.95, 1.1, 3))/DARK | | at 0,1.5,-1 2.4 | heartbeat ; sting@Again

I did it again. It ^laughed. It was kind of cute. | LIT() | moi smile | cl | chime@laughed
"Where ^are you?" I said. | LIT() | moi happy * | cl | tick
It thought about it for a long ^time. | CL(*MON(0, -1.0, 0.95, 1.1, 1))/DARK | | at 0,1.45,-1 2.6 | heartbeat ; heartbeat@time
"You've got a blue ^lamp," it said. | BED(4) | | at 1.0,0.9,-2.0 2.5 | heartbeat@got ; sting@lamp
"You've got one sock ^on." | LIT() | moi shocked | cl | heartbeat@got ; sting@sock
I stopped ^singing. | LIT() | moi scared shiver | up | thud
"Don't ^stop!" it whispered. "I'm not the one in your room. I'm hiding from it, too." | CL(*MON(0, -1.0, 0.95, 1.1, 5, "#ff4a3a"))/DARK | | at 0,1.5,-1 2.2 | sting@stop ; heartbeat@room ; shake@hiding
Subscribe for ^part two! | LITH(*eyes(0, -3.35, 0.18, "#ffe040", 0.9)) | moi@-.42,-1.8 scared | at 0,0.95,-2.4 5.2 | "PART 2?" ; thud
''', "Here, every house gets a baby monitor 👶 (Part 1)")
