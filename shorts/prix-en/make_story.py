import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e0a878", "shirt": "#e8584a", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#3a4a6a", "shoes": "#ffffff", "hair": {"style": "messy", "color": "#2a1a10"}}, ("#2a1a10", "bun", "#4aa08a"),
     petit={"skin": "#e0a878", "shirt": "#4ac0e0", "shirt_detail": "star", "shirt2": "#ffe060", "pants": "#6a5a8a", "shoes": "#ffb030", "hair": {"style": "side", "color": "#2a1a10"}, "kid": True, "scale": 0.72},
     riche={"skin": "#f2d0b0", "shirt": "#3a2a4a", "shirt_detail": "tie", "shirt2": "#f0c030", "pants": "#2a2034", "hair": {"style": "short", "color": "#8a8a92"}, "glasses": True})
def PT(t, x=0, z=0.0, y=2.12, c="#f4ecd0", k="#2a2a3a", w=0.98):   # a big price tag above the head
    return [B(x, z, w, 0.34, 0.05, y, c), B(x, z, 0.02, 0.16, 0.02, y + 0.34, "#c8a060"), B(x - w / 2 + 0.08, z + 0.03, 0.07, 0.07, 0.01, y + 0.135, "#6a4a2a"), TXT(t, x + 0.05, z + 0.035, y + 0.17, w - 0.28, 0.2, k)]
go('''
In this town, everybody has a ^price tag. | rue(*PT("$4,210")) | moi smile | at 0,1.5,0 3.4 | hook "WHAT ARE YOU WORTH?" ; ding@price
It goes up when you're ^kind. It goes down when you're not. | rue(*PT("$4,350", c="#8af0a0")) | moi happy cheer | at 0,1.5,0 3.6 | ding@kind ; boing@not
The baker gives away free donuts. He's at nine ^million. | rue(*PT("$9,000,000", y=2.5, c="#8af0a0", w=1.3)) | boulanger happy wave | at 0,1.8,0 4.2 | chime@donuts ; ding@million
The mayor's on ^sale. | place(*PT("50% OFF", y=2.98, c="#ff8a7a", k="#8a1020")) | maire embarrassed | at 0,1.95,0 4.6 | thud@sale ; boing@sale
It's just a number. Nobody can really ^buy you. | SAL() | maman smile | up | tick@number ; heartbeat@buy
That's what we ^thought. | SAL() | maman worried | cl 1.1 | heartbeat@thought

On Monday, a man came with a ^suitcase. | rue(B(0.5, 0.15, 0.62, 0.46, 0.24, 0.02, "#3a2a22"), B(0.5, 0.28, 0.62, 0.05, 0.02, 0.22, "#f0c030")) | riche@-.3 smug | full 1.1 | thud@man ; sting@suitcase
His tag was ^scratched out. | rue(*PT("#####", y=2.14, c="#8a8078", k="#1a1018")) | riche smug | at 0,1.6,0 3.6 | heartbeat@tag ; sting@scratched
"I'll take the little ^one," he said. And he pointed at my brother. | rue() | riche smug point * | up | heartbeat@little ; sting@pointed
My brother's ^four. | rue() | petit confused | full .9 | heartbeat@four
My mom stood in front of him. "He's not for ^sale." | rue() | maman angry hands_hips * | up | thud@stood ; thud@sale
"Everybody's got a ^number," said the man. "Turn around, kid." | rue() | riche smug * | cl 1.1 | heartbeat@number ; tick@around

We'd never looked at his ^tag. He always wears that big hood. | rue() | moi worried think | cl | heartbeat@tag ; tick@hood
The man looked. He counted the zeros. He counted ^again. | rue() | riche surprised | cl 1.1 | tick@looked ; tick@zeros ; tick@again
He closed the suitcase. He ^ran. | rue() | riche scared run r90 | full 1.1 | thud@closed ; boing@ran
So I ^looked. | rue() | moi surprised | cl | heartbeat
It didn't have a number. It was my mom's ^handwriting. | CL(B(0, -1.0, 1.3, 0.8, 0.04, 1.0, "#f4ecd0"), TXT("MINE.", 0, -0.96, 1.42, 1.0, 0.36, "#c8204a")) | | at 0,1.35,-1 3.4 | heartbeat@number ; chime@handwriting ; hearts
It was on the back of mine, ^too. | SAL() | maman@-.5 love hug ; petit@.42 happy hug | two 1.2 | chime@too ; hearts
Subscribe. And tell me: who's ^priceless to you? | rue(*PT("MINE.", c="#ffd0dc", k="#c8204a")) | moi happy wave | at 0,1.5,0 3.4 | "WHO?"@who's ; ding@priceless
''', "Here, everyone has a price tag 🏷️")
