import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e8b48c", "shirt": "#ff8a3a", "shirt_detail": "star", "shirt2": "#ffffff", "pants": "#2a6a5a", "shoes": "#ffffff", "hair": {"style": "pigtails", "color": "#5a2e18"}, "freckles": True}, ("#5a2e18", "bun", "#8a5ac8"))
CAST["may"] = dict(CAST["moi"], hat={"type": "tophat", "color": "#22222e"})
EGG = lambda x=0, z=-0.8, y=0, s=1.0: [B(x, z, w * s, 0.13 * s, w * s, y + 0.12 * i * s, "#ffcf30" if i % 2 else "#f4bc20") for i, w in enumerate((0.4, 0.56, 0.66, 0.68, 0.64, 0.56, 0.44, 0.28))]
LAW = lambda *l: CL(B(0, -1.0, 2.0, 2.0, 0.05, 0.5, "#f8ecc8"), B(0, -0.98, 2.2, 0.14, 0.14, 2.45, "#8a5a34"), B(0, -0.98, 2.2, 0.14, 0.14, 0.42, "#8a5a34"), *[TXT(t, 0, -0.95, 2.05 - 0.36 * i, 1.75, 0.26, "#c8283a" if i == 0 else "#2a2a3a") for i, t in enumerate(l)])
LOOKS = {"EGF": "DAY_SUN"}; EGF = lambda *p: champ(*EGG(0, -0.8, 0, 1.3), *p)
go('''
In this town, whoever finds the golden egg is the ^mayor. | EGF() | | at 0,0.8,-0.8 3.8 | hook "FINDERS KEEPERS" ; chime@golden ; sting@mayor
For one day. You can make any law you ^want. | place() | maire worried | up | tick@day ; ding@law ; boing@want
Last year, the baker found ^it. | SHOP() | boulanger proud | up | tick@year ; pop@it
Everybody had to say good morning to his ^bread. | SHOP() | papi embarrassed wave * | up | boing@bread
And the year before that, a dog found it. That was a great ^year. | place(*cat(0, -0.4, 0, 1.6, "#c88a4a", "#f4e4c8"), B(0, -0.35, 0.7, 0.05, 0.6, 1.5, "#22222e"), B(0, -0.35, 0.45, 0.35, 0.4, 1.52, "#22222e")) | | at 0,1.1,-0.4 3.8 | pop@dog ; confetti@great
This year, I found it in my ^boot. | rue() | moi amazed | cl | thud@boot ; magic
I'm eight. My mom said, "Oh ^no." | KI() | maman scared * | cl | tick@eight ; boing@no

Law number one. Bedtime is for ^parents. | LAW("LAW 1", "PARENTS GO", "TO BED AT 7") | | at 0,1.5,-1 4.9 | ding@one ; boing@parents
Law number two. Broccoli's ^illegal. | LAW("LAW 2", "BROCCOLI IS", "ILLEGAL") | | at 0,1.5,-1 4.9 | ding@two ; thud@illegal
They ^arrested one. | VIDE(B(0, -1.0, 0.24, 0.6, 0.24, 0.7, "#8ac85a"), *[B(dx, -1.0 + dz, 0.5, 0.42, 0.5, dy, "#2a8a3a") for dx, dy, dz in ((-0.3, 1.2, 0), (0.3, 1.2, 0), (0, 1.5, 0), (0, 1.15, 0.2))], *[B(-0.9 + 0.3 * i, -0.4, 0.06, 2.6, 0.06, 0, "#9aa0ac") for i in range(7)]) | | at 0,1.2,-0.8 4.4 | click@arrested ; boing
Law number three. The floor of the school is a ^trampoline. | ECO() | prof scared jump | full 1.2 | ding@three ; boing@trampoline ; boing
It was the best day of my ^life. | place() | may laugh hands_hips | up | confetti@best ; chime@life
And at five o'clock, an old man came to my ^office. | place(hour=5, minute=0) | | HORL | bell@five ; tick@office
"I've only got a small one," he ^said. "My wife's in the hospital. They close the doors at six. I'd like to stay until seven." | KI() | papi sad * | cl | heartbeat@small ; heartbeat@hospital ; heartbeat@seven
I had one law ^left. I was saving it. It was going to be a giraffe. | KI() | may sad | cl | tick@left ; boing@giraffe
Law number four. | LAW("LAW 4", "THE DOORS", "STAY OPEN") | | at 0,1.5,-1 4.9 | ding@four ; heartbeat
At midnight, all the laws ^stopped. That's the rule. | nplace(hour=0, minute=0) | | HORL | bell@midnight ; tick@stopped
But the mayor read number four, and he ^cleaned his glasses for a while. | nplace() | maire cry | cl | heartbeat@four ; hearts@while
It's still ^open. | LAW("LAW 4", "THE DOORS", "STAY OPEN") | | at 0,1.5,-1 4.5 | chime ; hearts@open
Subscribe. And tell me: what would be ^your first law? | rue() | may happy point | up | "YOUR LAW?"@what ; confetti@first ; ding
''', "Here, whoever finds the golden egg is mayor 🥚")
