import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e8b88a", "shirt": "#f0c030", "shirt_detail": "star", "shirt2": "#e04a6a", "pants": "#3a4a7a", "shoes": "#f4f4f4", "hair": {"style": "pigtails", "color": "#6a2a1a"}, "freckles": True}, ("#6a2a1a", "long", "#c84a6a"))
CO = ("#e8384a", "#3a8ae8", "#f0b830", "#4ac06a", "#a04ae0", "#f07ab0", "#30c0c0")
def bal(x, z, y, i=0, s=1.0, y0=0.9, x0=None):  # a blocky balloon on its string
    x0 = x if x0 is None else x0; c = CO[i % 7]; return [B(x, z, 0.42 * s, 0.5 * s, 0.42 * s, y, c), B(x - 0.1 * s, z + 0.22 * s, 0.08 * s, 0.14 * s, 0.01, y + 0.26 * s, "#ffffff"), B(x, z, 0.1 * s, 0.07 * s, 0.1 * s, y - 0.07 * s, c), B((x + x0) / 2, z, 0.018, max(0.1, y - y0), 0.018, y0, "#f4f4f4", rot=0)]
def bunch(x, z, n, y=2.7, x0=None): return [q for i in range(n) for q in bal(x + ((i * 37) % 11 - 5) * 0.13, z - ((i * 53) % 7) * 0.09, y + ((i * 29) % 9) * 0.17, i, 0.85, 0.9)]
DAD = lambda n, **k: KI(*bunch(0.75, -3.0, n, 2.6), **k)
go('''
In this town, every ^lie ties a ^balloon to your wrist. | rue(*bal(0.42, 0, 2.3, 0), *bal(0.62, -0.1, 2.75, 1)) | moi embarrassed wave | at 0.3,2.0,0 4.0 | hook "1 LIE = 1 BALLOON" ; pop ; boing@balloon
Just one string. And ^only you can cut it. | = | moi worried think | at 0.35,1.9,0 3.4 | tick@string ; ding@only you
By telling the ^truth. | rue(*bal(0.9, 0.2, 2.9, 0)) | moi happy cheer | up | chime ; sparkles

The baker has two. He says his bread is fresh. | SHOP(*bal(0.55, -1.7, 2.6, 2), *bal(0.8, -1.8, 3.0, 4)) | boulanger smile h=bread * | at 0.3,2.1,-1.7 3.8 | tick@two ; boing@fresh
The mayor has ^thirty. He has to wear iron shoes. | place(*bunch(0.0, -0.3, 26, 3.3), B(-0.13, 0.05, 0.3, 0.22, 0.5, 0, "#5a5a66"), B(0.13, 0.05, 0.3, 0.22, 0.5, 0, "#4a4a56")) | maire smile hands_hips | at 0.1,2.4,0 6.0 | thud@thirty ; thud@iron shoes

My dad never had ^one. Not one, in his whole life. | KI() | papa smile ; moi@-.6,-2.7 happy | two | ding@one
Then, in September, my mom went to the ^hospital. | wall("#a8c8d8", P("bed", 0, -2.8)) | maman@0,-2.7 y.55 smile lie | bed | heartbeat@hospital
"She just has a cold," said Dad. ^Pop. A red balloon. | DAD(1) | papa smile * ; moi@-.6,-2.7 surprised | at 0.1,1.75,-2.8 4.6 | pop@Pop ; sting@red

"She's coming home on Monday." A ^blue one. | DAD(2) | papa@.4 smile * | at 0.45,1.8,-2.9 4.3 | pop@blue
"I'm not crying. It's the onions." A ^green one. | DAD(4) | papa@.4 cry * | at 0.45,1.8,-2.9 4.3 | pop@green
"I'm fine, sweetie. I'm ^fine." | DAD(9)/INDOOR_COOL | papa@.4 sad * | at 0.45,1.85,-2.9 4.4 | pop@fine ; pop@sweetie

In November, he had to put ^rocks in his pockets. | nrue(*bunch(0.1, -0.2, 17, 3.0), B(-0.36, 0.1, 0.24, 0.24, 0.3, 0.75, "#8a8a92"), B(0.36, 0.1, 0.24, 0.24, 0.3, 0.75, "#7a7a84"))/SUNSET | papa sad | at 0.1,2.2,0 5.2 | thud@rocks
And last night, I heard a bump. On the ^ceiling. | LIT() | moi@0,-2.4 y.42 scared sit | up | thud@bump ; sting@ceiling ; shake@bump
He was ^asleep. He was floating. | NOIR(*bunch(0.1, -2.8, 14, 3.4))/DARK | papa@0,-2.4 y1.0 sleepy float | at 0,2.6,-2.4 4.4 | magic
His window was ^open. | dict(type="room", style="home", furnish=False, night=True, wall="#6a6a90", window_x=0.6, pieces=[*bunch(0.5, -3.8, 10, 3.1)])/DARK | papa@-.2,-3.2 y.9 sleepy float | at 0.2,2.4,-3.4 4.2 | sting ; creak@open

I jumped. I caught his ^foot. | NOIR(*bunch(0.1, -2.8, 14, 3.4)) | papa@0.1,-2.4 y1.0 surprised float ; moi@-.45,-2.0 y.3 scared reach | at 0,2.0,-2.3 4.8 | thud@foot
"^Dad," I said. "Is Mom going to be okay?" | = | moi@-.45,-2.0 y.3 cry * | cl | heartbeat@okay
He looked at me. He opened his mouth. And his ^wrist started to shake. | = | papa@0.1,-2.4 y1.0 worried float | cl | heartbeat@opened ; creak@shake
"I don't ^know," he whispered. | = | papa@0.1,-2.4 y1.0 cry float * | cl 0.9 | 
^Pop. Pop. Pop. Pop. | NOIR(*bunch(0.1, -2.8, 5, 3.0)) | papa@0.1,-2.4 y.5 cry float ; moi@-.6,-2.0 amazed | at 0,1.9,-2.3 4.6 | pop ; pop@Pop Pop Pop ; pop@Pop Pop ; flash
He came down. He held me all night. We both ^cried. | NOIR() | papa@0.35,-2.2 cry r-30 hug ; moi@-.2,-2.1 cry r30 hug | two 1.1 | chime ; hearts

This morning, only ^one balloon was left. | KI(*bal(1.0, -2.9, 2.5, 0)) | papa@.4 smile ; moi@-.6,-2.7 worried | at 0.1,1.75,-2.8 4.6 | tick@one
"Which lie is that?" I asked. | = | moi confused * | cl | tick
He smiled. "I told you the ^cookies were gone." | KI(P("plate", 0, -1.8, y_offset=0.96), *[B(-0.1 + 0.1 * i, -1.8, 0.12, 0.05, 0.12, 1.02 + 0.05 * i, "#b87a3a") for i in range(3)]) | papa wink * | up | boing@cookies ; pop
Subscribe if you would catch his ^foot. | rue(*bal(0.7, 0.0, 2.8, 1), *bal(1.0, 0.0, 3.2, 0)) | papa@0.25 laugh ; moi@-.4 happy wave | two | "WOULD YOU?" ; chime
''', "Here, every lie ties a balloon to your wrist 🎈")
