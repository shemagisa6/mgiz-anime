import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#6a4028", "shirt": "#3ac86a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#2a2a3a", "shoes": "#f4f4f4", "hair": {"style": "afro", "color": "#140e0a"}}, ("#140e0a", "bun", "#d05a8a"))
CAST["drv"] = dict(CAST["prof"], hat={"type": "cap", "color": "#2a4a8a"}, shirt="#f0b820")
def BUS(*p, **k): return dict(type="square", fountain=False, night=k.pop("night", False), pieces=[B(0, -2.2, 5.4, 2.1, 1.5, 0.35, "#f0b820"), B(0, -1.43, 5.0, 0.7, 0.04, 1.5, "#2a3a4a"), *[B(x, -1.42, 0.08, 0.7, 0.06, 1.5, "#f0b820") for x in (-1.5, -0.5, 0.5, 1.5)], *[B(x, -1.45, 0.7, 0.7, 0.2, 0, "#1a1a20") for x in (-1.7, 1.7)], B(0, -1.43, 5.4, 0.1, 0.04, 1.1, "#1a1a20"), *p], **k)
def SEATS(*p, **k): return dict(type="room", style="hall", furnish=False, night=True, wall="#c89820", floor="#3a3a40", window_x=30, pieces=[*[B(x, -3.6, 1.0, 0.9, 0.1, 1.5, "#101828") for x in (-1.7, 0, 1.7)], *[B(x, -2.9, 0.9, 1.1, 0.3, 0, "#3a5a8a") for x in (-1.1, 0, 1.1)], *p], **k)
LOOKS = {"SEATS": "INDOOR_COOL"}
ZS = {"SEATS": -1.9}
go('''
In this town, the school bus has one ^extra stop. | BUS() | | at 0,1.4,-1.6 4.6 | hook "DON'T GET OFF" ; bell ; sting@extra
It's not on the map. There's no house. Just a ^bench. | champ(B(0, -1.0, 1.6, 0.1, 0.5, 0.5, "#8a5a34"), B(-0.65, -1.0, 0.1, 0.5, 0.4, 0, "#5a3a24"), B(0.65, -1.0, 0.1, 0.5, 0.4, 0, "#5a3a24"), B(0, -1.22, 1.6, 0.5, 0.08, 0.75, "#8a5a34"))/OVERCAST | | at 0,0.9,-1 4.8 | tick@map ; heartbeat@bench
The bus stops. The door opens. It waits for ten ^seconds. | BUS()/OVERCAST | | at 0,1.4,-1.6 3.6 | creak@door ; heartbeat ; heartbeat@seconds
Nobody ever gets on. Nobody gets ^off. | SEATS() | moi@0,-1.9 bored | up | tick ; tick@off
And the driver always says: "^Evening, Tommy." | SEATS() | drv@0,-1.9 smile * wave | up | chime ; sting@Evening

One day, I asked her who ^Tommy was. | SEATS() | moi@0,-1.9 confused * | cl | tick@Tommy
She said, "The nicest kid on the bus. He sits next to ^you." | SEATS() | drv@0,-1.9 smile * | cl | heartbeat ; sting@you
The seat next to me was ^empty. | SEATS() | moi@-.55,-1.9 shocked r40 | at -0.1,1.35,-2.1 4.4 | heartbeat@empty
It was also ^warm. | SEATS() | moi@0,-1.9 scared | cl | sting@warm
So I started leaving things. A cookie. A ^sticker. | CL(B(0, -1.0, 1.6, 0.3, 1.0, 0.7, "#3a5a8a"), B(-0.2, -0.8, 0.3, 0.08, 0.3, 1.0, "#c88a4a"), B(0.25, -0.8, 0.22, 0.02, 0.22, 1.0, "#ffd23a")) | | at 0,1.1,-0.9 2.3 | tick@cookie ; pop@sticker
Every day, at the extra stop, they were ^gone. | SEATS() | moi@0,-1.9 amazed | up | magic@gone
Then on Friday, there was something for ^me. A drawing. Two kids on a bus. | paper(["ME + YOU"], first="#d83a3a") | | at 0,1.3,-1.0 2.5 | chime@me ; hearts@Two
And today was the last day of ^school. | ECO() | prof happy cheer | up | bell@last ; confetti@school
The bus stopped at the bench. The door opened. Ten ^seconds. | BUS()/SUNSET | | at 0,1.4,-1.6 3.8 | creak@opened ; heartbeat@seconds
And the driver ^cried. "Evening, Tommy," she said. | SEATS() | drv@0,-1.9 cry * | cl | heartbeat@cried ; hearts@Tommy
"There's no bus in the ^summer," I said. "Who's going to sit with him?" | SEATS() | moi@0,-1.9 worried * | cl | heartbeat@summer
Nobody ^answered. | SEATS() | drv@0,-1.9 sad | cl .9 | heartbeat
So I got ^off. | champ(B(0, -1.0, 1.6, 0.1, 0.5, 0.5, "#8a5a34"), B(-0.65, -1.0, 0.1, 0.5, 0.4, 0, "#5a3a24"), B(0.65, -1.0, 0.1, 0.5, 0.4, 0, "#5a3a24"), B(0, -1.22, 1.6, 0.5, 0.08, 0.75, "#8a5a34"))/GOLDEN | moi@0.3,-0.9 y.1 smile sit | at 0.1,1.0,-1 4.4 | thud@off ; chime ; hearts@off
Subscribe if you'd have got off ^too. | = | moi@0.35,-0.9 y.1 happy sit | at 0.2,1.1,-1 3.4 | hearts ; ding@too
''', "Here, the school bus has one extra stop 🚌")
