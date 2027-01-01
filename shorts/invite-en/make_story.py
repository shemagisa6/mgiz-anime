import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f0c0a0", "shirt": "#ffb02a", "shirt_detail": "star", "shirt2": "#ffffff", "pants": "#5a3a8a", "shoes": "#ffffff", "hair": {"style": "pigtails", "color": "#5a3018"}}, ("#5a3018", "long", "#5aa06a"),
     inv={"skin": "#e8e8ee", "shirt": "#8a2a4a", "shirt_detail": "tie", "shirt2": "#f0d060", "pants": "#2a1a2a", "shoes": "#141014", "hair": {"style": "none", "color": "#2a1a2a"}, "hat": {"type": "party", "color": "#c83a6a"}})
GI = lambda c="#c83a6a", r="#ffe04a", s=1.0: [B(0, -1.0, 1.2 * s, 0.95 * s, 1.0 * s, 0.7, c), B(0, -0.48, 0.2 * s, 0.95 * s, 0.04, 0.7, r), B(0, -1.0, 1.26 * s, 0.2 * s, 1.06 * s, 0.7 + 0.95 * s, c), B(-0.2, -0.8, 0.36, 0.2, 0.2, 0.9 + 0.98 * s, r, rz=24), B(0.2, -0.8, 0.36, 0.2, 0.2, 0.9 + 0.98 * s, r, rz=-24)]
go('''
In this town, every birthday party has one extra ^guest. | KI(*cake(-.3, -1.9, 0.94, 0.7, 6)) | inv@.35 smile | up | hook "WHO INVITED HIM?" ; chime ; sting@guest
Nobody invites him. He's just ^there. By the chips. | KI() | inv smile eat | up | tick ; pop@chips
He sings really ^well. He wears the little hat. | KI() | inv happy * | cl | chime@well ; boing@hat
He helps with the ^dishes. Parents love him. | KI() | inv smile | up | ding@dishes ; hearts@love
And he always brings the biggest ^gift. | CL(*GI()) | | at 0,1.2,-1 3.8 | thud@biggest ; ding@gift
You say thank ^you. You put it in the garage. You never, ever open it. | rue() | maman worried point_up * | up | tick@you ; click@garage ; sting@never
Our street's got ^ninety of them. | CL(*GI(s=.62), B(-0.75, -1.6, 0.9, 0.8, 0.7, 0, "#4a8ae0"), B(0.8, -1.7, 0.9, 1.0, 0.7, 0, "#5ac07a"), B(0.0, -1.7, 0.8, 0.6, 0.7, 0, "#ffb02a"), B(-0.6, -1.9, 0.7, 0.7, 0.7, 0.8, "#c86ae0"), B(0.75, -1.9, 0.7, 0.6, 0.6, 1.0, "#ff7a5a")) | | at 0,1.1,-1.3 4.2 | boing@ninety
Sometimes, at night, one of them ^moves. | CL(*GI()) | | at 0,1.1,-1 3.0 | heartbeat@night ; sting@moves

Yesterday, I turned ^nine. We had six kids, a cake, and a balloon dog. | KI(*cake(0, -1.9, 0.94, 0.8, 9)) | moi happy cheer | up | confetti@nine ; ding@cake
I counted the ^hats. One, two, three, four, five, six. | KI() | moi happy point | cl | tick@hats ; tick@three ; tick@six
Six. There was no ^seven. | KI() | moi confused look_around | cl | heartbeat ; sting@seven
He didn't ^come. | KI() | moi worried | cl .9 | heartbeat@come
My mom went really pale. She called the ^neighbors. | KI() | maman scared phone | up | tick ; bell@neighbors
All the lights on our street came ^on. | nrue() | | at 0,1.8,-3 6 | click ; click@street ; click@on
"He always comes," she whispered. "He came to all of them. Except for ^one." | KI() | maman scared * | cl | heartbeat@always ; sting@one
"Which ^one?" | KI() | moi worried * | cl | tick@one
And the doorbell ^rang. | KI() | maman shocked | cl .9 | bell@rang ; thud
He was standing on the step. He didn't have a ^gift. | nrue() | inv sad | full | heartbeat@step ; sting@gift
He had a ^suitcase. | nrue(B(0.55, 0.1, 0.6, 0.5, 0.25, 0, "#7a4a2a"), B(0.55, 0.1, 0.2, 0.1, 0.06, 0.5, "#4a2a1a")) | inv@-.15 smile wave | full | thud@suitcase
"Happy birthday," he said. "I'm all out of presents. So I brought ^me." | nrue() | inv smile * | cl | chime@Happy ; heartbeat ; sting@me
Subscribe for ^part two! | nrue() | inv smile | cl .8 | "PART 2?" ; thud
''', "Here, every birthday party has an extra guest 🎁 (Part 1)")
