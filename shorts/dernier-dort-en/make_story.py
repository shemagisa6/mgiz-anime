import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#c08a5c", "shirt": "#4a8ae0", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#4a8ae0", "shoes": "#c08a5c", "hair": {"style": "messy", "color": "#1c1410", "color2": "#38281c"}}, ("#1c1410", "bun", "#c84a8a"), autre={"skin": "#d8d0d8", "shirt": "#d8d8e4", "shirt_detail": "stripes", "shirt2": "#9a9aac", "pants": "#d8d8e4", "shoes": "#d8d0d8", "hair": {"style": "long", "color": "#2a2a34"}, "kid": True})
def tour(n, c="#ffd84a", **k): return dict(type="square", night=True, clocktower=False, fountain=False, pieces=[B(0, -5.4, 2.6, 6.4, 2.0, 0, "#5a5a6a"), B(0, -4.36, 2.2, 1.75, 0.1, 3.45, "#14141c"), TXT("AWAKE", 0, -4.27, 4.92, 1.2, 0.3, "#8ab0d0"), TXT(str(n), 0, -4.27, 4.12, 2.1, 1.1, c)], **k)
TC = X([0.6, 2.2, 1.6], [0, 4.2, -4.4], [0.4, 2.6, 0.4])
LOOKS = {"tour": "NIGHT"}
go('''
In this town, the last person to fall asleep ^disappears. | tour(1, "#ff4a4a") | | TC | hook "LAST ONE AWAKE" ; sting@disappears ; bell
There's a sign on the tower. It tells you how many people are still ^awake. | tour(412) | | TC | tick@tower ; ding@awake
At seven o'clock, everybody ^runs home. | nrue()/SUNSET | lea@-1.4,0.3 >1.0,0.3 scared run ; boulanger@-2.2,-0.5 >0.6,-0.5 scared run | at 0,1.3,0 4.6 | bell@seven ; thud@runs
Nobody drinks coffee. Nobody tells ^scary stories. | place() | papi@.5 worried headshake ; prof@-.5 worried headshake | two | tick@coffee ; boing@scary stories

I'm Noah. I'm usually asleep by ^eight. | LIT() | moi@0,-2.7 y.55 sleepy lie | bed | tick ; chime@eight
But yesterday, I took a ^nap. | R("home", P("bed", 0, -2.9), bare=True, wall="#a8c0d8", window_x=-2.2)/MORNING | moi@0,-2.4 y.42 embarrassed sit | up | boing@nap
At nine, the sign said ^two hundred. | tour(200) | | TC | bell@nine ; tick@two hundred
At ten, it said ^thirty. | tour(30) | | TC | bell@ten ; tick@thirty
I closed my eyes. I counted ^sheep. I got to six hundred. | LIT() | moi@0,-2.7 y.55 worried lie | bed 1.2 | boing@sheep ; tick@hundred
At eleven, it said ^four. | tour(4, "#ff9a3a") | | TC | bell@eleven ; heartbeat@four
"Mom? Are you ^awake?" | NOIR(P("bed", 0, -2.9)) | moi@.6,-1.6 r-20 scared * | up | tick
She was ^snoring. | NOIR(P("bed", 0, -2.9)) | maman@0,-2.7 y.55 sleepy lie | bed | boing
^Three. | tour(3, "#ff7a3a") | | TC | thud
My dad was ^snoring. | NOIR(P("bed", 0, -2.9)) | papa@0,-2.7 y.55 sleepy lie | bed | boing
^Two. | tour(2, "#ff5a3a") | | TC | thud ; sting

Two. Me, and somebody ^else. | LIT() | moi@0,-2.4 y.42 shocked sit | up | heartbeat@Me ; sting@else
I looked out the window. All the houses were dark. Except ^one. | nrue(P("house", 0.2, -4.0, w=3.2, d=2.6, color="#5a4a6a", night=True), P("lamp", 1.6, -2.4, night=True)) | | at 0.2,2.0,-3.2 7.5 | tick@window ; ding@one
A girl was standing in the light. She was holding a sign. ^"DON'T SLEEP." | nrue(B(0, 0.42, 1.0, 0.62, 0.04, 0.72, "#f4ecd8"), TXT("DON'T", 0, 0.46, 1.14, 0.8, 0.22, "#c8202c"), TXT("SLEEP", 0, 0.46, 0.86, 0.8, 0.22, "#c8202c")) | autre worried hold | at 0,1.0,0.4 3.6 | heartbeat@girl ; sting@SLEEP
I ^nodded. I pinched my arm. | LIT() | moi@0,-2.4 y.42 scared sit | cl | tick@nodded ; boing@pinched
She turned her sign around. "It only takes you if you're ^alone." | nrue(B(0, 0.42, 1.1, 0.8, 0.04, 0.66, "#f4ecd8"), TXT("IT TAKES YOU", 0, 0.46, 1.24, 0.96, 0.15, "#2a2a3a"), TXT("ONLY IF YOU'RE", 0, 0.46, 1.02, 0.96, 0.15, "#2a2a3a"), TXT("ALONE", 0, 0.46, 0.76, 0.8, 0.22, "#c8202c")) | autre sad hold | at 0,1.0,0.4 3.6 | tick@turned ; heartbeat@alone
So we looked at each other. For ^hours. | nrue() | autre smile wave | up | chime ; heartbeat@hours
At five in the morning, I ^blinked. Just once. | LIT() | moi@0,-2.4 y.42 sleepy sit | cl | bell@five ; tick@blinked
Her light was ^off. | nrue(P("house", 0.2, -4.0, w=3.2, d=2.6, color="#5a4a6a")) | | at 0.2,2.0,-3.2 7.5 | click ; sting
And the sign on the tower said ^one. | tour(1, "#ff3030") | | TC | bell ; heartbeat ; sting@one
Subscribe for ^part two! | LIT(*eyes(0.62, -4.0, 1.9, "#ffffff", 1.0)) | moi@0,-2.4 y.42 scared sit | up | "PART 2?" ; thud
''', "Here, the last person to fall asleep disappears 😴 (Part 1)")
