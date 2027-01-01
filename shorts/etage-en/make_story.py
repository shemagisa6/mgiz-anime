import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e8b88c", "shirt": "#6a4ad0", "shirt_detail": "hoodie", "pants": "#2a2a3a", "shoes": "#e8503a", "hair": {"style": "messy", "color": "#2a1a12"}}, ("#2a1a12", "ponytail", "#e0a040"))
def STAIR(*p, **k): return dict(type="room", style="cave", furnish=False, night=True, window_x=30, wall="#3a3444", floor="#4a4454", pieces=[B(0, -1.6 - 0.42 * i, 2.0, 0.24 * (i + 1), 0.42, 0, "#5a5266" if i % 2 else "#4e475a") for i in range(8)] + [B(s * 1.12, -3.0, 0.08, 0.08, 3.4, 1.6, "#8a5a34") for s in (-1, 1)] + list(p), **k)
def DOOR(n, *p, c="#7a4a2a", **k): return dict(type="room", style="cave", furnish=False, night=True, window_x=30, wall="#3a3444", floor="#4a4454", pieces=[B(0, -4.1, 1.3, 2.4, 0.12, 0, c), B(0.45, -4.0, 0.12, 0.12, 0.08, 1.1, "#e8c050"), B(0, -4.0, 0.5, 0.4, 0.05, 1.72, "#e8d8b0"), TXT(str(n), 0, -3.95, 1.92, 0.4, 0.3, "#2a2a34"), *p], **k)
LOOKS = {"STAIR": "INDOOR_COOL", "DOOR": "INDOOR_COOL"}
ZS = {"STAIR": -0.8, "DOOR": -2.6}
go('''
In this town, never count the ^stairs. | STAIR() | moi@0,-0.6 r180 worried walk | at 0,1.4,-1.2 4.6 | hook "DON'T COUNT" ; tick ; sting@stairs
If you count them, there's always one ^more. | STAIR() | | at 0,0.9,-2 3.8 | thud ; thud@always ; sting@more
Nobody counts. We hum. We sing. The mailman ^screams. | rue() | papi happy * dance | up | chime@sing ; boing@screams
Our elevator's been broken since ^forever. Nobody wants to fix it. | STAIR() | moi@0,-0.6 worried shrug | up | thud@broken ; heartbeat@fix
My building has four floors. Everybody ^knows that. | rue(P("house", 0, -3.2, w=4, d=2)) | moi@0,0 smile point_up | full | tick ; ding@knows

But yesterday, I was tired. And I ^forgot to hum. | STAIR() | moi@0,-0.6 sleepy walk | up | tick ; heartbeat@forgot
One. Two. Three. My feet were counting by ^themselves. | STAIR() | moi@0,-0.6 bored walk | full .95 | thud ; thud@Two ; thud@Three ; sting@themselves
Floor one. Floor two. Floor ^three. | DOOR(3) | | at 0,1.5,-4 3.2 | ding ; ding@two ; ding@three
Floor four. My floor. But the stairs kept ^going up. | STAIR() | moi@0,-0.6 confused | cl | ding@four ; heartbeat ; creak@going
I should've ^stopped. I know. But my feet just went. | STAIR() | moi@0,-0.6 scared walk | full .95 | heartbeat@stopped ; thud@feet ; thud@went
There was a floor ^five. | DOOR(5, c="#8a2a2a") | | at 0,1.6,-4 2.8 | thud@five ; sting ; shake@five
One door. It was warm. And it smelled like my mom's ^pancakes. | DOOR(5, c="#8a2a2a") | moi@0,-2.4 amazed | cl | heartbeat@warm ; chime@pancakes
"You're home early!" said a voice. It was ^Mom's voice. | DOOR(5, glow(0, -4.0, 1.3, 0.05, 0.05, 0.0, "#ffd080", 1.5), c="#8a2a2a") | moi@0,-2.4 smile | up | chime ; heartbeat@voice ; sting@Mom's
And right then, my phone ^rang. | DOOR(5, c="#8a2a2a") | moi@0,-2.4 surprised phone | up | bell@phone ; bell@rang
It was Mom. "Where are you?" she said. "I'm on ^four. I heard you walk past our door." | KI() | maman worried * phone | up | heartbeat ; tick@four ; sting@past
I looked at the ^door. | DOOR(5, c="#8a2a2a") | moi@0,-2.4 scared | cl | heartbeat@door
The handle was ^turning. | DOOR(5, c="#8a2a2a") | | at 0.35,1.2,-4 1.6 | creak ; creak@turning ; heartbeat
"Sweetie," said the voice. "Come in. We've been ^counting on you." | DOOR(5, glow(-0.6, -3.95, 0.1, 2.3, 0.05, 0.02, "#ffd080", 1.6), c="#8a2a2a") | | at 0,1.5,-4 3.0 | creak ; heartbeat@Come ; sting@counting
I turned around to run. And the stairs were ^gone. | DOOR(5, c="#8a2a2a") | moi@0,-2.4 scared | cl .9 | thud ; sting@gone ; shake@gone
Subscribe for ^part two! | DOOR(6, c="#1a1a22") | | at 0,1.6,-4 3.0 | "PART 2?" ; thud
''', "Here, never count the stairs 🪜 (Part 1)")
