import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f7dcc0", "shirt": "#a85ad8", "shirt_detail": "hoodie", "pants": "#3a4a6a", "shoes": "#f4f4f4", "hair": {"style": "anime", "color": "#2a1a2a"}}, ("#2a1a2a", "long", "#e8903a"),
     man={"skin": "#f4ece4", "shirt": "#ffffff", "shirt_detail": "stripes", "shirt2": "#f7a8c0", "pants": "#ffffff", "shoes": "#ffffff", "hands": "#ffffff", "hair": {"style": "short", "color": "#f0f0f0"}, "hat": {"type": "cap", "color": "#f7a8c0"}})
def TRK(*p, board=True, **k):  # the ice cream truck at night
    o = [B(0, -2.0, 3.6, 2.5, 1.4, 0.35, "#f8c8d8"), B(0, -2.0, 3.7, 0.2, 1.5, 2.75, "#ffffff"), B(-0.55, -1.28, 1.5, 0.95, 0.04, 1.45, "#120c18"), glow(-0.55, -1.3, 1.4, 0.85, 0.04, 1.5, "#ffe0a0", 0.35), B(-0.55, -1.1, 1.6, 0.08, 0.4, 1.38, "#ffffff"), B(-0.55, -1.0, 1.7, 0.06, 0.6, 2.5, "#f06a9a")] + [B(k_, -1.3, 0.7, 0.7, 0.2, 0, "#1a1a20") for k_ in (-1.2, 1.2)]
    if board: o += [B(1.0, -1.27, 1.0, 1.5, 0.04, 1.0, "#2a2a3a"), TXT("ICE CREAM", 1.0, -1.24, 2.35, 0.9, 0.15, "#ffe060")] + [glow(0.68, -1.24, 0.13, 0.13, 0.02, 2.02 - 0.24 * i, c, 0.3) for i, c in enumerate(["#ff9ab8", "#8ad0ff", "#a8f0a0", "#ffe060"])] + [B(1.12, -1.24, 0.5, 0.05, 0.02, 2.06 - 0.24 * i, "#e8e8f0") for i in range(4)]
    return nrue(*o, *p, **k)
def MENU(ls): return CL(B(0, -1.0, 1.6, 2.3, 0.04, 0.3, "#2a2a3a"), TXT("FLAVORS", 0, -0.96, 2.35, 1.2, 0.26, "#ffe060"), *[TXT(t, 0, -0.96, 1.95 - 0.36 * i, 1.4, 0.18, c) for i, (t, c) in enumerate(ls)])
LOOKS = {"TRK": "NIGHT", "MENU": "INDOOR_COOL"}
ZS = {"TRK": 0.0}
go('''
In this town, the ice cream truck only comes at ^night. | TRK() | | at 0.1,1.5,-1.5 8.6 | hook "DON'T GO OUTSIDE" ; bell ; chime@cream ; heartbeat@night
You hear the music at three in the morning. It's always your ^favorite song. | LIT() | moi@0,-2.7 y.55 surprised lie | bed | chime ; bell@three ; chime@favorite
And in the morning, your parents always say the same ^thing. "What truck?" | KI() | maman smile * shrug | up | tick ; sting@truck
The ice cream is ^free. But it doesn't taste like strawberry. | TRK() | man@0,-0.1 smile h=cup | up | ding@free ; heartbeat@strawberry
It tastes like a ^day. | rue() | moi amazed eat | cl | magic
My friend Theo had a blue one. It tasted like the day he learned to ^swim. | champ(B(0, 0.1, 2.6, 0.04, 1.6, 0, "#5ac0f0")) | lea happy cheer | full | bubbles ; chime@swim
He was so happy, he cried. But he can't swim ^anymore. | rue() | lea sad | cl | chime ; sting@anymore

Last night, I heard my ^song. | nrue() | moi@-1.0,0 >0.6,0 worried walk | up | chime ; heartbeat@song
The man was all white. He had a very nice ^smile. | TRK() | man@0,0 smile wave | up | thud@white ; chime@smile
"What would you like, ^Luna?" I never told him my name. | TRK() | man@0,0 smile * | cl | tick ; sting@Luna
I read the menu. First day of school. First ^snow. My dog. | MENU([("FIRST DAY OF SCHOOL", "#ff9ab8"), ("FIRST SNOW", "#8ad0ff"), ("MY DOG", "#a8f0a0")]) | | at 0,1.45,-1.0 3.3 | tick ; tick@snow ; tick@dog
They were all ^mine. My days. | TRK() | moi@0,0 shocked | cl | heartbeat ; sting@mine
And at the very bottom, there was a black one. No ^name. Just a date. | MENU([("FIRST DAY OF SCHOOL", "#ff9ab8"), ("FIRST SNOW", "#8ad0ff"), ("MY DOG", "#a8f0a0"), ("TOMORROW", "#ff4a4a")]) | | at 0,1.35,-1.0 2.7 | thud@black ; heartbeat@name ; sting@date
^Tomorrow's date. | = | | at 0,0.95,-1.0 1.9 | heartbeat ; heartbeat
"What does that one taste like?" I ^asked. | TRK() | moi@0,0 scared * | cl | heartbeat
He stopped smiling. For the first ^time. | TRK() | man@0,0 sad | cl | thud@smiling ; heartbeat
"I don't know," he whispered. "Nobody's ever come back for a second ^scoop." | TRK() | man@0,0 worried * | cl .9 | heartbeat ; sting@Nobody's ; heartbeat@scoop
And he was already holding out the ^cone. | TRK(B(0.0, 0.6, 0.13, 0.24, 0.13, 0.86, "#d8a050"), B(0.0, 0.6, 0.24, 0.2, 0.24, 1.08, "#0c0a10")) | man@0,0 smile reach | up | sting@cone ; heartbeat
Subscribe for ^part two! | TRK() | man@0,0 smile | cl | "PART 2?" ; thud
''', "Here, the ice cream truck only comes at night 🍦 (Part 1)")
