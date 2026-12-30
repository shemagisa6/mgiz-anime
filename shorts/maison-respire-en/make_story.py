import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f0c8a8", "shirt": "#5ac8a0", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#7a4a3a", "shoes": "#ffffff", "hair": {"style": "short", "color": "#3a2214"}}, ("#3a2214", "ponytail", "#e8833a"))
MOU = lambda op=0: VIDE(B(0, -2.4, 4.4, 3.2, 1.2, 0, "#d8b888"), B(0, -2.4, 4.8, 0.9, 1.6, 3.2, "#8a3a2a"), *[z for sx in (-1, 1) for z in (glow(sx * 1.1, -1.77, 0.85, 0.75, 0.04, 2.0, "#ffe08a", 1.0), B(sx * 1.1, -1.72, 0.24, 0.3, 0.05, 2.2, "#14141c"))], B(0, -1.77, 1.7, 1.3 if op else 0.5, 0.05, 0.35, "#3a0e12"), *[B(-0.6 + 0.3 * i, -1.72, 0.2, 0.2, 0.05, (1.45 if op else 0.65), "#ffffff") for i in range(5)], *([B(0, -1.3, 1.1, 0.08, 1.4, 0.3, "#e05a6a")] if op else []))
LOOKS = {"MOU": "NIGHT"}
go('''
In this town, the houses are ^alive. | MOU() | | at 0,1.9,-1.8 7.6 | hook "FEED IT" ; creak ; sting@alive
It's not a big ^deal. They breathe. They sneeze. | rue() | moi happy shrug | up | tick@deal ; boing@sneeze
If you're nice to them, they keep you ^warm. | LIT() | moi happy | up | chime@nice ; hearts@warm
Ours is a hundred and four. It ^snores. | HAL()/NIGHT | papa sleepy | up | tick@hundred ; creak@snores
And every Sunday, you've got to ^feed it. | KI() | maman happy hold | up | bell@Sunday ; ding@feed
You leave a sandwich in the ^basement. And you don't look. | HAL()/DARK | moi@0,-2.4 r180 worried | full | tick@sandwich ; creak@basement ; heartbeat@look
On Sunday, my mom was ^sick. So it was my dad's turn. | LIT() | maman sad | up | heartbeat@sick ; tick@turn
On Monday, I asked him: "Did you feed the ^house?" | KI() | moi smile * | cl | tick@Monday ; heartbeat@house
My dad stopped ^chewing. | KI() | papa shocked | cl | tick ; sting@chewing

We heard its stomach. It was the whole ^floor. | HAL() | moi@-.45 scared ; papa@.45 scared | two | shake@stomach ; thud@floor
Then the ^doorbell rang. It was the pizza guy. | HAL()/NIGHT | lea happy | up | ding@doorbell ; pop@pizza
"We didn't order a ^pizza," said my mom. | HAL()/NIGHT | maman confused * | cl | heartbeat@pizza
He was holding his phone. "It says here," he ^said, "one large. From the house." | rue()/NIGHT | boulanger confused phone * | up | tick@phone ; heartbeat@large ; sting@house
"DON'T come ^in!" yelled my dad. | HAL()/DARK | papa shocked * | cl | thud@come ; shake@in
The door ^closed. It closed very slowly. Like lips. | MOU() | | at 0,1.7,-1.8 6.6 | creak@closed ; heartbeat@slowly ; sting@lips
And it was quiet. And then the whole house went: ^burp. | MOU(1) | | at 0,1.7,-1.8 7 | heartbeat@quiet ; shake@burp ; boing@burp ; dust
A little red hat came down the ^chimney. | rue(B(0, -0.6, 0.9, 0.24, 0.9, 0.5, "#e8433a"), B(0, -0.2, 0.7, 0.07, 0.6, 0.5, "#c8283a"))/NIGHT | | at 0,0.8,-0.5 3.4 | pop@hat ; thud@chimney
And then my phone went ^ding. It was the pizza place. | HAL()/DARK | moi scared phone | up | ding@ding ; heartbeat@place
"Your next order's on the way. For ^four." | HAL()/DARK | moi shocked | cl .9 | heartbeat@order ; sting@four
There are ^four of us. | HAL()/DARK | papa@-.45 scared ; maman@.45 scared | two | heartbeat ; thud@four ; sting
Subscribe for ^part two! | MOU(1) | | at 0,1.7,-1.8 6.4 | "PART 2?" ; creak
''', "Here, you have to feed your house 🏠 (Part 1)")
