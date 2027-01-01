import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#6a4028", "shirt": "#f4c0d8", "shirt_detail": "heart", "shirt2": "#e83a6a", "pants": "#4a5a9a", "shoes": "#f4f4f4", "hair": {"style": "bun", "color": "#140e0a"}}, ("#140e0a", "long", "#e8b040"),
     copie={"skin": "#6a4028", "shirt": "#f4c0d8", "shirt_detail": "heart", "shirt2": "#e83a6a", "pants": "#4a5a9a", "shoes": "#f4f4f4", "hair": {"style": "bun", "color": "#140e0a"}, "kid": True})
CAST["boul2"] = dict(CAST["boulanger"])
def VM(*p, **k): return rue(B(0, -1.3, 1.6, 2.5, 0.8, 0, "#8a3ad0"), B(0, -0.88, 1.3, 1.4, 0.04, 0.9, "#d8c8ff"), B(0, -0.86, 1.3, 0.3, 0.04, 2.12, "#ffe070"), TXT("CLONES $5", 0, -0.82, 2.27, 1.2, 0.2, "#3a1a5a"), B(0, -0.86, 1.0, 0.35, 0.04, 0.3, "#2a1040"), *p, **k)
go('''
In this town, there's a machine that sells ^copies of you. | VM() | | at 0,1.4,-1 3.8 | hook "BUY A CLONE" ; tick ; magic@copies
Five dollars. It lasts one ^day. | VM() | moi@-.45,0 smile ; copie@.45,0 smile | two | pop ; ding@Five ; tick@day
You send it to school. You stay in ^bed. | ECO() | copie happy wave | up | chime@school ; boing@bed
The baker has nine. They argue about ^bread. | SHOP() | boul2@-.55,-2.2 angry * r25 ; boulanger@.55,-2.2 angry * r-25 | two | tick@nine ; boing@bread
My teacher sends hers to the ^dentist. Every time. | rue() | prof smug | up | boing@dentist
There's one rule. At ^midnight, you have to bring it back. | nplace(hour=11, minute=30) | | HORL | bell@midnight ; sting

Yesterday, I had a math ^test. So I bought one. | VM() | moi@0,-0.2 smug | full .95 | tick ; ding@bought
She was perfect. She even had my ^scar. | rue() | copie smile | cl | chime ; heartbeat@scar
She went to school. She got an A. She made my mom ^laugh. | KI() | maman@.5 laugh laugh ; copie@-.5 happy | two | ding ; chime@laugh
She remembered Grandma's ^birthday. I forgot. | KI() | copie happy hold | up | ding@birthday ; thud@forgot
She cleaned my ^room. I watched from the closet. | LIT(B(-1.1, -0.8, 1.0, 3.2, 0.1, 0, "#120a06")) | copie@.45,-1.8 happy sweep | full | tick@room ; heartbeat@closet
Honestly? She was better at being me than ^me. | LIT() | moi worried | cl | heartbeat@better ; sting@me
At eleven, I said: "Okay. Time to go ^back." | LIT() | moi@-.45 bored * r20 ; copie@.45 sad r-20 | two | bell@eleven ; heartbeat@back
She started to ^cry. "That's what I was going to say," she said. | LIT() | copie cry * | cl | heartbeat@cry ; sting@say
I ^laughed. | LIT() | moi laugh laugh | cl | boing@laughed
Then she turned my arm ^over. | CL(B(-0.6, -1.0, 0.5, 0.5, 0.34, 1.1, "#f4c0d8"), B(0.1, -1.0, 1.0, 0.4, 0.28, 1.15, "#6a4028")) | | at 0,1.35,-1 2.5 | heartbeat@over
There was a tiny little number on my ^wrist. | CL(B(-0.6, -1.0, 0.5, 0.5, 0.34, 1.1, "#f4c0d8"), B(0.1, -1.0, 1.0, 0.4, 0.28, 1.15, "#6a4028"), TXT("No. 0412", 0.1, -0.84, 1.36, 0.8, 0.18, "#ffe0c0")) | | at 0.1,1.3,-1 1.7 | sting@number ; thud@wrist
There wasn't one on ^hers. | LIT() | copie cry headshake | up | heartbeat ; sting@hers
I tried to remember ^yesterday. Before the machine. | LIT() | moi shocked | cl | heartbeat ; heartbeat@machine
There was ^nothing. | VIDE() | moi@0,-2.4 scared | cl | sting@nothing ; shake@nothing
Eleven ^fifty-nine. | nplace(hour=11, minute=59) | | HORL | tick ; tick ; bell
Subscribe for ^part two! | VM(glow(0, -0.84, 1.3, 1.4, 0.04, 0.9, "#c8a0ff", 1.0)) /NIGHT | moi@0,-0.1 scared r180 | full | "PART 2?" ; thud
''', "Here, a machine sells copies of you 👯 (Part 1)")
