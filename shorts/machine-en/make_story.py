import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e0a880", "shirt": "#3ab07a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#3a3a5a", "shoes": "#ffffff", "hair": {"style": "messy", "color": "#2a1a10"}}, ("#2a1a10", "ponytail", "#c86a4a"))
VM = lambda x=0, z=-1.6, on=1: [B(x, z, 1.5, 2.7, 0.9, 0, "#c8283a"), glow(x - 0.18, z + 0.46, 0.95, 1.7, 0.04, 0.8, "#bfe8ff" if on else "#0c1018", 0.6 if on else 0.02), *[B(x - 0.48 + 0.3 * i, z + 0.5, 0.18, 0.26, 0.06, 0.95 + 0.52 * j, c) for j, r in enumerate((("#ffd23a", "#5ac83a", "#ff7ab8"), ("#ff8a3a", "#3a7ae0", "#ffffff"), ("#8a5ac8", "#ffd23a", "#3ab07a"))) for i, c in enumerate(r)], B(x + 0.52, z + 0.47, 0.24, 0.5, 0.05, 1.4, "#2a2a34"), B(x - 0.15, z + 0.47, 0.8, 0.3, 0.05, 0.25, "#14141c")]
TB = lambda c, *p: CL(B(0, -1.0, 1.8, 0.1, 1.2, 0.72, "#8a909c"), *p)
FL = lambda x=0, y=0.95: [B(x - 0.1, -0.9, 0.6, 0.2, 0.2, y, "#e8433a"), B(x + 0.3, -0.9, 0.24, 0.3, 0.3, y - 0.05, "#3a3a44"), glow(x + 0.43, -0.9, 0.04, 0.24, 0.24, y - 0.02, "#fff0a0", 1.6)]
go('''
In this town, there's a vending machine that knows what you ^need. | rue(*VM()) | | at 0,1.4,-1.6 7.2 | hook "ONE DOLLAR" ; ding ; sting@need
Not what you want. What you ^need. | rue(*VM()) | moi confused | up | tick@want ; thud@need
You put in a dollar. You don't pick. It ^picks. | rue(*VM()) | | at 0,1.4,-1.6 5.8 | click@dollar ; thud@picks
The baker wanted a soda. He got a ^bandage. | rue() | boulanger confused hold | up | tick@soda ; boing@bandage
Ten minutes later, he cut his ^thumb. | rue() | boulanger shocked | cl | tick@minutes ; sting@thumb
My teacher got an umbrella. In ^July. | rue() | prof confused hold | up | boing@July ; thud
She was mad. Then the ^sprinklers came on. | rue() | prof shocked | cl | boing@mad ; pop@sprinklers
The mayor got a mirror, and a piece of ^spinach fell out of his teeth. | place() | maire embarrassed | cl | ding@mirror ; boing@spinach
It's never been wrong. Not ^once. | rue() | moi worried * | up | tick@never ; heartbeat@once
Some people don't even look anymore. They just say ^thanks. | rue() | papi smile | up | tick@look ; ding@thanks

On Tuesday, I wanted ^chips. | rue(*VM()) | moi@.2,0.2 happy | full | bell@Tuesday ; pop@chips
I got a ^flashlight. | TB(0, *FL()) | | at 0,1.0,-1 3.2 | thud ; sting@flashlight
Okay. That's weird. So I put in another ^dollar. | rue() | moi confused shrug | up | boing@weird ; click@dollar
I got a second ^flashlight. | TB(0, *FL(0), *FL(0, 1.3)) | | at 0,1.0,-1 3.6 | thud@second ; sting
"One's for me," said Lucy, behind me. "Look." She had one, ^too. | rue() | lea scared hold * | up | tick@me ; heartbeat ; sting@too
And the baker. And my teacher. And the mayor. | rue() | boulanger@-.45 scared hold ; prof@.45 scared hold | two | tick@baker ; tick@teacher ; thud@mayor
The whole line had a ^flashlight. | rue() | papi@-.45 scared hold ; mamie@.45 scared hold | two | heartbeat@whole ; sting@flashlight
We all stood there. It was noon. It was ^sunny. | place(hour=12, minute=0) | | HORL | bell@noon ; tick@sunny
And the machine's light went ^off. | rue(*VM(on=0)) | | at 0,1.4,-1.6 5.8 | click@off ; heartbeat
And then, all the ^others. | nrue() | moi scared look_around | up | thud@others ; shake@others ; sting
Subscribe for ^part two! | VIDE(*eyes(0, -3.4, 1.7, "#ffe040", 1.4)) | | at 0,1.6,-3.4 4 | "PART 2?" ; thud
''', "Here, the vending machine knows what you need 🥤 (Part 1)")
