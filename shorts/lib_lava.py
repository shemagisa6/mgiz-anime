import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#e8b48c", "shirt": "#3a8ae0", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#4a4a5a", "shoes": "#ffffff", "hair": {"style": "messy", "color": "#7a4a20"}, "freckles": True}, ("#7a4a20", "long", "#5ab07a"),
     dot={"skin": "#a8704a", "shirt": "#ffd23a", "shirt_detail": "star", "shirt2": "#e8433a", "pants": "#2a6a7a", "shoes": "#e8433a", "hair": {"style": "bun", "color": "#3a2214"}, "kid": True},
     gran={"skin": "#eec4a4", "shirt": "#e84a9a", "shirt_detail": "zip", "shirt2": "#ffffff", "pants": "#e84a9a", "shoes": "#ffffff", "hair": {"style": "curly", "color": "#f0f0f0"}, "glasses": True, "hat": {"type": "headband", "color": "#ffe04a"}},
     gsis={"skin": "#eec4a4", "shirt": "#4a9ae0", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#3a4a7a", "shoes": "#ffffff", "hair": {"style": "curly", "color": "#d8d8e0"}, "glasses": True},
     mk={"skin": "#c8946a", "shirt": "#ffffff", "shirt_detail": "tie", "shirt2": "#c8283a", "pants": "#2a2a3a", "shoes": "#1a1a20", "hair": {"style": "short", "color": "#1a1210"}, "kid": True, "hat": {"type": "tophat", "color": "#1a1a24"}, "scale": .8, "fscale": .86},
     bk={"skin": "#f4cba4", "shirt": "#f4f4f4", "shirt_detail": "buttons", "shirt2": "#c8a878", "pants": "#a86a3a", "shoes": "#6a3a1a", "hair": {"style": "short", "color": "#5a3418"}, "kid": True, "scale": .8, "fscale": .86})
LVC, LVG = "#f03c00", 0.22   # stronger = pink in Blender
def LF(y=0.04, stones=(), seed=0):
    import random; r = random.Random(seed)
    o = [glow(0, -1, 40, 0.03, 26, y, LVC, LVG)]
    for i in range(26): o.append(B(r.uniform(-7, 7), r.uniform(-4.5, 2.2), r.uniform(0.5, 1.5), 0.04, r.uniform(0.3, 0.8), y + 0.01 + .002 * (i % 5), "#7a1804" if i % 3 == 1 else "#ff8a00" if i % 3 else "#ffb400"))
    return o + [B(x, z, w, 0.14, w * 0.8, y, "#5a545e") for x, z, w in stones]
def COU(x=0, z=0, y=0.12, legs=4, cush=1): return [B(x, z, 2.5, 0.42, 1.0, y, "#7a4ac8"), B(x, z - 0.42, 2.5, 0.75, 0.24, y + 0.4, "#6a3ab8"), B(x - 1.22, z, 0.26, 0.72, 1.0, y, "#6a3ab8"), B(x + 1.22, z, 0.26, 0.72, 1.0, y, "#6a3ab8"), *([B(x - 0.55, z + 0.06, 1.0, 0.14, 0.75, y + 0.42, "#9a6ae8")] if cush else []), B(x + 0.55, z + 0.06, 1.0, 0.14, 0.75, y + 0.42, "#9a6ae8")]
LAV = lambda *p, s=(), seed=0, y=0.04, **k: rue(*LF(y, s, seed), *p, **k)
LCO = lambda *p, seed=0, **k: LAV(*COU(), *p, seed=seed, **k)
LPL = lambda *p, s=(), seed=0, y=0.04, **k: place(*LF(y, s, seed), *p, **k)
RF = lambda *p, **k: dict(type="field", pieces=[glow(0, -3, 60, 0.03, 40, 0.03, LVC, LVG), B(0, -1.2, 5.0, 1.5, 2.8, 0, "#c8b090"), B(0, -1.2, 5.4, 0.2, 3.2, 1.45, "#a84a3a"), *p], **k)
GAP = lambda *p, **k: dict(type="field", pieces=[glow(0, -3, 60, 0.03, 40, 0.03, LVC, LVG), *[z for sx, c in ((-1, "#c8b090"), (1, "#a8c0d0")) for z in (B(sx * 2.9, -1.2, 3.4, 1.5, 2.8, 0, c), B(sx * 2.9, -1.2, 3.6, 0.2, 3.0, 1.45, "#a84a3a"))], *p], **k)
CRK = CL(*[B(-1.3 + 0.35 * i, -1.0, 0.42, 0.05, 0.1 + 0.07 * (i % 3), 0.02, "#ff5210", rz=0) for i in range(8)])
PT = lambda *p: [B(0, -1.0, 2.4, 0.1, 1.2, 0.72, "#a8784a"), *p]
LOOKS = {"LAV": "GOLDEN", "LCO": "GOLDEN", "LPL": "GOLDEN", "RF": "GOLDEN", "GAP": "GOLDEN"}
ZS = dict(LAV=0.0, LCO=0.05, LPL=0.0, RF=-1.0, GAP=-1.0)
S1 = 'moi@-.55 {a} sit y.42 ; dot@.55 {b} sit y.42'
def D(t): return t
CH = ['''
In this town, at three o'clock, the floor is ^lava. | LAV() | | at 0,1.3,-2 6.4 | hook "3:00 P.M." ; bell@three ; shake@lava ; sting@lava
It isn't a game. It's ^lava. | LAV(seed=2) | | at 0,0.7,-0.6 3.6 | thud ; sting ; magic@lava
There's a siren. You've got one minute. And then, whatever you're standing on, you ^live there until four. | rue() | lea scared run | full | bell@siren ; tick@minute ; thud@live
The baker gets stuck on his oven a ^lot. | SHOP() | boulanger worried hands_hips | up | boing@lot
The mayor's got a ^ladder. He takes it everywhere. He got married on it. | place(*[B(x, -0.4, 0.1, 2.0, 0.1, 0, "#c89a5a") for x in (-0.4, 0.4)], *[B(0, -0.4, 0.8, 0.08, 0.1, 0.3 + 0.4 * i, "#c89a5a") for i in range(4)]) | maire@0,-0.7 y.9 proud | full 1.2 | boing@ladder ; chime@married
Dogs go up at two fifty-^five. Nobody taught them. They just know. | rue(B(0, -0.6, 1.3, 0.9, 0.9, 0, "#d84a4a"), *cat(0, -0.6, 0.9, 1.0, "#b87a4a", "#f0dcc0")) | | at 0,1.2,-0.6 3.6 | tick@Dogs ; ding@know
And my grandma's eighty-two, and she hasn't touched the ground on a weekday since nineteen ^ninety-eight. | RF() | gran@0,-1.2 y1.65 happy jump | at 0,2.6,-1.2 5 | boing ; magic@touched ; ding

I'm Rex. I'm ten. I'm really bad at ^jumping. | rue() | moi embarrassed | up | chime@Rex ; boing@jumping
In this town, that's a ^problem. | rue() | moi worried * | cl | thud@problem
I know every couch. I know every bench. I plan my whole day in little ^steps. | HAL() | moi determined think | up | tick@couch ; tick@bench ; tick@steps
And I used to have a best friend. Her name's ^Dot. | rue() | dot happy hands_hips | full | chime@friend ; hearts@Dot
Dot can jump over a ^car. | rue(B(0, -1.8, 3.0, 0.7, 1.2, 0.2, "#4a9ae0"), B(0.1, -1.8, 1.8, 0.5, 1.1, 0.9, "#8ac0f0")) | dot@0,-0.4 y.5 happy jump | full 1.1 | magic@car
We don't ^talk anymore. Not since last summer. | rue()/OVERCAST | dot@.75 angry cross_arms ; moi@-.75 sad | two 1.05 | thud@talk ; heartbeat@summer
It's a long ^story. | rue()/OVERCAST | moi sad * | cl | heartbeat@story
''', '''
On Tuesday, the siren went off at two forty-^one. | place(hour=2, minute=41) | | HORL | bell@siren ; bell ; sting
It's never early. It's never been early in twenty-eight ^years. | rue() | prof shocked look_around | up | heartbeat@early ; sting@years
Nobody was ^ready. The baker was in the middle of the road. With a cake. | rue(*cake(0, 0.55, 0.95, 0.9, 6)) | boulanger@0,0 shocked | up | thud@ready ; boing@cake
I was in the middle of the ^street, too. | rue() | moi shocked | cl | heartbeat ; sting@street
Bench? Too far. Wall? Too ^high. | rue() | moi scared look_around | up | tick@Bench ; tick@Wall ; thud@high
And then I saw it. It was garbage day. Somebody had thrown out a ^couch. | rue(*COU()) | | at 0,0.8,-0.2 4.2 | ding@garbage ; chime@couch
I ran. I ^jumped. Well, I fell forward, on purpose. | rue(*COU(0.6, -0.4)) | moi@-1.1,0 y.2 scared fall | full 1.1 | thud@ran ; boing@jumped
And at the exact same time, somebody landed on the other ^side. | LCO() | moi@-.55 shocked sit y.42 ; dot@.55 shocked sit y.42 | full .95 | thud@exact ; sting@side
"Get off my ^couch," said Dot. | LCO() | dot@.4 angry sit y.42 * | cl | thud@couch
"^Your couch?" | LCO() | moi@-.4 angry sit y.42 * | cl | boing@couch

And the street cracked open. And it all came ^up. | LAV(seed=5) | | at 0,0.8,-0.8 4 | creak@cracked ; shake@open ; thud@up
Here's something that they don't teach you in ^school. | ECO() | prof confused shrug | up | tick@school
Couches ^float. | LCO(seed=3) | moi@-.55 amazed sit y.42 ; dot@.55 amazed sit y.42 | full 1.15 | magic@float ; ding ; boing
We started to ^move. | LCO(seed=4) | moi@-.55 scared sit y.42 ; dot@.55 scared sit y.42 | full | creak@move ; heartbeat
"Make it ^stop!" "You make it stop!" | LCO(seed=4) | moi@-.45 angry sit y.42 * ; dot@.45 angry sit y.42 | two | boing@stop
There's no brake on a ^couch. We checked. We found eleven cents, and a really old grape. | LCO(seed=6) | moi@-.45 confused sit y.42 ; dot@.45 confused sit y.42 | two | tick@brake ; ding@cents ; boing@grape
And we went down Main ^Street. | LCO(seed=7) | moi@-.55 scared sit y.42 ; dot@.55 scared sit y.42 | full 1.3 | magic@down ; bell@Street
''', '''
Everybody was up on ^something. | RF() | papi@-.6,-1.2 y1.65 scared ; mamie@.6,-1.2 y1.65 scared | at 0,2.5,-1.2 5 | bell ; boing@something
The mayor was at the top of a lamppost. He was giving a ^speech. | LPL(B(0, -0.5, 0.2, 1.6, 0.2, 0, "#2a2a33")) | maire@0,-0.4 y1.5 determined point_up * | at 0,2.4,-0.4 5 | thud@lamppost ; boing@speech
"Stay calm!" he said. His shoe was on ^fire. | LPL(glow(0.1, 0.05, 0.3, 0.35, 0.2, 1.5, "#ffb02a", 1.4)) | maire@0,-0.4 y1.5 scared * | at 0,2.9,-0.4 3 | tick@calm ; boing@fire
"Catch!" yelled the baker. He threw us a rope. It was ^bread. It was a really long bread. | LAV(B(0.9, 0.3, 1.8, 0.16, 0.2, 1.5, "#d8a050", rz=20)) | boulanger@-.2 y.4 happy cheer | full | ding@Catch ; boing@bread
It burned in the ^middle. | LAV(B(-0.5, 0.2, 0.9, 0.16, 0.2, 0.9, "#d8a050", rz=-10), glow(0, 0.2, 0.24, 0.3, 0.2, 0.85, "#ffb02a", 1.4), B(0.5, 0.2, 0.9, 0.16, 0.2, 0.9, "#d8a050", rz=10)) | | at 0,1.0,0.2 3 | pop@burned ; thud@middle
"I'm the ^captain," said Dot. | LCO(seed=8) | dot@.4 proud sit y.42 * | cl | chime@captain
"Why are you the ^captain?" | LCO(seed=8) | moi@-.4 angry sit y.42 * | cl | tick@captain
"Because I can ^jump." | LCO(seed=8) | dot@.4 smug sit y.42 * | cl .9 | boing@jump
I didn't say anything after ^that. | LCO(seed=8) | moi@-.4 sad sit y.42 | cl | heartbeat ; heartbeat@that

We lost a ^cushion at the bank. | LAV(*COU(cush=0), *[glow(-1.9, 0.6, 0.5, 0.3, 0.4, 0.15, "#ffb02a", 1.3)]) | moi@-.55 scared sit y.42 ; dot@.55 scared sit y.42 | full 1.15 | pop@cushion ; boing@bank
Then we lost a ^leg. A couch has got four legs. It's not a lot. | LCO(seed=9) | moi@-.45 shocked sit y.42 ; dot@.45 shocked sit y.42 | two | thud@leg ; shake@leg ; tick@four
"It's okay," I said. "It stops at ^four." | LCO(seed=9) | moi@-.4 worried sit y.42 * | cl | heartbeat@okay ; tick@stops
We could see the clock from ^there. We watched it. Three fifty-eight. Three fifty-nine. | place(hour=3, minute=59)/SUNSET | | HORL | tick@clock ; tick@watched ; heartbeat
^Four. | place(hour=4, minute=0)/SUNSET | | HORL | bell@Four ; bell
And the lava didn't go ^down. | LAV(seed=11) | | at 0,0.6,-0.4 3 | heartbeat ; sting@down
It went ^up. | LCO(seed=12) | moi@-.45 shocked sit y.42 ; dot@.45 shocked sit y.42 | two .95 | sting@up ; shake@up ; thud
''', '''
It covered the bench. It covered the ^mailboxes. Nobody had ever seen that. | LAV(B(-1.3, -0.8, 0.7, 0.5, 0.5, 0.0, "#3a5ae0"), B(1.4, -1.0, 1.4, 0.14, 0.4, 0.1, "#8a5a34"), seed=13) | | at 0,0.8,-0.8 4.4 | thud@bench ; pop@mailboxes ; sting@seen
And we were going faster. Because at the end of Main Street, there's a ^hole. | LAV(seed=14) | | at 0,1.0,-2.5 5 | creak@faster ; heartbeat ; sting@hole
That's where it all comes ^from. | LPL(B(0, -0.8, 3.0, 0.05, 1.8, 0.06, "#ffe08a"), B(0, -0.8, 2.4, 0.06, 1.3, 0.08, "#fff8d0")) | | at 0,0.7,-0.8 4.2 | thud@all ; shake@from
"We've got to ^jump," said Dot. "To that roof. Now." | LCO(seed=15) | dot@.4 scared sit y.42 * | cl | heartbeat@jump ; thud@Now
It was about as far as a ^car. | GAP() | | at 0,1.8,-1.2 6 | tick@far ; sting@car
"You go," I ^said. | LCO(seed=15) | moi@-.4 sad sit y.42 * | cl | heartbeat@go
She looked at the roof. She looked at me. She sat back ^down. "I hate you so much," she said. | LCO(seed=15) | dot@.4 angry sit y.42 * | cl | heartbeat@roof ; thud@down ; boing@hate

"You didn't come to my ^birthday," said Dot. | LCO(seed=16) | dot@.4 sad sit y.42 * | cl | heartbeat ; sting@birthday
There it ^was. The long story. | LCO(seed=16) | moi@-.4 shocked sit y.42 | cl | heartbeat@was
"I had eleven chairs, on the roof," she said. "And a cake. And you told everybody that it was ^stupid, and nobody came." | RF(*cake(0, -0.7, 1.65, 1.0, 9)) | dot@0,-1.7 y1.65 sad sit | at 0,2.5,-1.2 4.2 | tick@chairs ; heartbeat@cake ; sting@stupid
"I never said ^that!" | LCO(seed=16) | moi@-.4 shocked sit y.42 * | cl | thud@that
"Then why weren't you ^there?" | LCO(seed=16) | dot@.4 cry sit y.42 * | cl | heartbeat@there
I looked at my ^shoes. | LCO(seed=16) | moi@-.4 sad sit y.42 | cl | heartbeat@shoes
"I was there," I said. "I was on the other roof. I was standing there for an ^hour." | GAP(*cake(2.6, -1.0, 1.65, .8, 9)) | moi@-1.7,-1.0 y1.65 sad ; dot@2.6,-1.6 y1.65 sad sit | at 0,2.3,-1.2 5.6 | heartbeat@there ; heartbeat@other ; hearts@hour
"I could see the cake. I just couldn't make the ^jump." | GAP() | moi@-1.7,-1.0 y1.65 cry | at -1.7,3.0,-1.0 2.6 | heartbeat@cake ; sting@jump
"Why didn't you tell ^me?" | LCO(seed=16) | dot@.4 cry sit y.42 * | cl .85 | heartbeat@tell
"Because then I'd have to tell you that I was ^scared." | LCO(seed=16) | moi@-.4 cry sit y.42 * | cl .85 | heartbeat@tell ; heartbeat@scared
Dot didn't say anything for a whole ^block. | LCO(seed=17) | moi@-.45 sad sit y.42 ; dot@.45 sad sit y.42 | two | tick ; heartbeat@block
"I told the whole school about Mister ^Carrots," she said. Mister Carrots is my rabbit. He's a toy. I'm ten. "I'm really sorry, Rex." | LCO(seed=17) | dot@.4 cry sit y.42 * | cl .85 | boing@Carrots ; tick@toy ; hearts@sorry
And under the couch, something went: ^Ssssss. | LAV(*COU(), s=((0, 0, 3.2),), seed=17) | moi@-.55 shocked sit y.42 ; dot@.55 shocked sit y.42 | full | magic@under ; dust ; sting
''', '''
We weren't ^moving. | LAV(*COU(), s=((0, 0, 3.2),), seed=18) | moi@-.45 confused sit y.42 look_around ; dot@.45 confused sit y.42 | two | tick ; pop@moving
I looked down. The lava was black. It was ^hard. It was a rock, and the couch was sitting on it. | LAV(*COU(), s=((0, 0, 3.4), (-2.2, 0.3, 0.9), (2.2, 0.4, 0.8)), seed=18) | | at 0,0.5,0.3 4 | thud@black ; ding@hard
"Say that ^again," I said. | LAV(s=((0, 0, 3.4),), seed=18) | moi amazed * | cl | chime@again
"I'm ^sorry?" | LAV(s=((0, 0, 3.4),), seed=18) | dot confused * | cl | magic@sorry
^Ssss. Another rock. A little one. | LAV(s=((0, 0.2, 1.1), (0.9, 0.7, 0.5)), seed=19) | | at 0.2,0.5,0.4 2.6 | magic ; pop@rock ; ding@little
We looked at each ^other. | LAV(s=((0, 0, 3.4),), seed=18) | moi@-.45 amazed ; dot@.45 amazed | two | tick ; chime@other
"I'm sorry that I said your drawing looked like a ^potato," I said. | LAV(s=((0, 0, 3.4),), seed=18) | moi embarrassed * | cl | boing@potato ; magic
Ssss. ^Rock. | LAV(s=((0, 0.2, 1.0), (1.2, 0.4, 0.9)), seed=20) | | at 0.5,0.5,0.4 2.8 | magic ; thud@Rock
"I'm sorry that I ate your ^sandwich. In second grade. And third." | LAV(s=((0, 0, 3.4),), seed=18) | dot embarrassed * | cl | boing@sandwich ; tick@second ; ding@third
Two ^rocks! | LAV(s=((0, 0.2, 1.0), (1.2, 0.4, 0.9), (-1.2, 0.3, 0.9)), seed=20) | | at 0,0.5,0.4 3.4 | thud ; thud@rocks
"I'm sorry that I told you your hamster ran ^away," I said. "He didn't run away." | LAV(s=((0, 0, 3.4),), seed=18) | moi scared * | cl .9 | tick@hamster ; sting@away
"^WHAT?" | LAV(s=((0, 0, 3.4),), seed=18) | dot shocked * | cl .8 | thud@WHAT ; shake@WHAT
That was a really big ^rock. | LAV(s=((0, -0.4, 5.6),), seed=21) | | at 0,0.7,-0.4 4.8 | thud@big ; ding@rock

And that's when I got ^it. "It's not lava," I said. "Well, it is. But it's not coming from the ground." | LAV(s=((0, 0, 3.4),), seed=18) | moi amazed * | up | ding@it ; chime@lava ; sting@ground
"It's coming from ^us." | LAV(s=((0, 0, 3.4),), seed=18) | moi determined * | cl | heartbeat@us
Every time somebody stops talking to somebody, there's a ^crack. | LAV(glow(0, 0.2, 0.3, 0.05, 3.4, 0.1, "#ffe08a", 1.2), s=((-1.7, 0, 3.0), (1.7, 0, 3.0)), seed=22) | papi@-.95 angry cross_arms ; prof@.95 angry cross_arms | full 1.35 | creak ; thud@crack
And we've got a whole town full of ^people who don't talk. | RF() | boulanger@-.7,-1.2 y1.65 angry cross_arms ; mamie@.7,-1.2 y1.65 angry cross_arms | at 0,2.5,-1.2 5 | heartbeat@town ; sting@people
''', '''
We ran on the ^rocks. We went to my house first. | LAV(s=((-0.6, 0, 1.6), (0.6, 0.1, 1.5), (0, -1.4, 1.4), (0, 0.9, 1.3)), seed=23) | moi@-.45 determined run ; dot@.45 determined run | two | thud@ran ; thud@rocks
My grandma was on the roof. Across the street, on the other roof, there was a lady in ^blue. | GAP() | gran@-2.4,-1.0 y1.65 angry cross_arms ; gsis@2.4,-1.0 y1.65 angry cross_arms | at 0,2.4,-1.2 5.6 | tick@roof ; sting@blue
"Who's that?" I ^asked. | LAV(s=((0, 0, 3.4),), seed=18) | moi confused * | cl | tick@that
"Nobody," said Grandma. "It's my ^sister." | RF() | gran@0,-1.2 y1.65 angry * | at 0,3.2,-1.2 2.6 | boing@Nobody ; sting@sister
I'd lived across from her for ten ^years. I thought that she was just a lady who stared. | LAV(s=((0, 0, 3.4),), seed=18) | moi shocked | cl | boing@years ; boing@stared
"She knows what she ^did," said Grandma. | RF() | gran@0,-1.2 y1.65 angry * | at 0,3.2,-1.2 2.4 | thud@did
"I put raisins in the ^cookies!" yelled the lady in blue. "ONCE! In nineteen eighty!" | RF() | gsis@0,-1.2 y1.65 sad * | at 0,3.2,-1.2 2.6 | boing@raisins ; thud@ONCE
Grandma's chin went all ^funny. "I love raisins," she said. "I just like being mad." | RF() | gran@0,-1.2 y1.65 cry * | at 0,3.2,-1.2 2.4 | heartbeat@chin ; boing@raisins ; hearts@mad
^Ssssss! The whole street went black. | LAV(s=((0, -0.4, 7.5), (-3, 0.8, 3), (3, 0.6, 3)), seed=24) | | at 0,0.9,-0.6 5.6 | magic ; thud@street ; dust ; ding@black

After that, it was like ^popcorn. | LAV(s=((0, 0, 3.4), (2.4, -0.4, 1.6), (-2.4, -0.2, 1.4)), seed=25) | moi@-.45 happy run ; dot@.45 happy run | two | pop@like ; pop@popcorn ; pop
"I'm sorry that I called your baby ^ugly!" "I'm sorry I backed over your gnome!" | RF() | papi@-.6,-1.2 y1.65 sad * ; prof@.6,-1.2 y1.65 embarrassed | at 0,2.6,-1.2 4.4 | boing@ugly ; pop ; boing@gnome
"I'm sorry I gave you a ^C," said my teacher. "It was a B. I was hungry." | rue() | prof embarrassed * | cl | tick ; ding@hungry
Street after street. Rock after ^rock. | LAV(s=((0, -0.4, 7.5), (-3, 0.8, 3), (3, 0.6, 3)), seed=26) | lea@-.45 cry hug ; mamie@.45 cry hug | two | thud@Street ; thud@Rock ; hearts@rock
And then we got to the ^square. And there was a gap, right in front of it. | GAP() | moi@-1.7,-1.0 y1.65 scared | at 0,2.2,-1.2 5.6 | thud@square ; heartbeat@gap ; sting
Dot went over it like it was ^nothing. | GAP() | dot@0,-1.0 y1.75 happy jump | at 0,2.4,-1.2 5 | magic@over ; boing@nothing
And I ^stopped. | GAP() | moi@-1.7,-1.0 y1.65 scared | at -1.7,3.0,-1.0 2.6 | heartbeat ; heartbeat@stopped
"I'm ^scared," I yelled. It was the second time I'd ever said it. It was a bit easier. | GAP() | moi@-1.7,-1.0 y1.65 scared * | at -1.7,3.0,-1.0 2.3 | heartbeat@scared ; heartbeat@second ; chime@easier
"I know!" yelled Dot. And she held out her hand. "Do it ^anyway! I've got you!" | GAP() | dot@1.7,-1.0 y1.65 determined reach * | at 1.7,3.0,-1.0 2.6 | heartbeat@know ; hearts@hand ; thud@anyway
I ^jumped. | GAP() | moi@-0.2,-1.0 y1.6 scared jump | at 0,2.4,-1.2 4.6 | magic@jumped ; heartbeat
I didn't make ^it. | GAP() | moi@0.5,-1.0 y1.0 shocked dangle | at 0.2,2.0,-1.2 4 | sting@make ; shake@it
She ^did. She had me by the sleeve. | GAP() | moi@0.75,-1.0 y1.0 scared dangle ; dot@1.7,-1.0 y1.65 determined reach | at 1.1,2.5,-1.0 4 | thud@did ; hearts@sleeve
''', '''
The square was the hottest place in ^town. | LPL(B(0, -0.8, 3.4, 0.05, 2.0, 0.06, "#ffe08a"), seed=30) | | at 0,1.2,-1 5.6 | shake@square ; thud@hottest
The mayor was hanging off his lamppost. And the baker was on top of the ^fountain. They were about six feet apart. | LPL(B(-1.0, -0.5, 0.2, 1.2, 0.2, 0, "#2a2a33"), B(1.0, -0.5, 1.0, 1.0, 0.9, 0, "#b9b2a4"), seed=31) | maire@-1.0,-0.4 y1.1 angry cross_arms ; boulanger@1.0,-0.5 y1.0 angry cross_arms | at 0,2.0,-0.6 5 | creak@lamppost ; boing@fountain ; sting@apart
"Say you're sorry!" yelled ^Dot. | GAP() | dot@1.7,-1.0 y1.65 determined * | at 1.7,3.0,-1.0 2.4 | thud@sorry
"For ^what?" said the mayor. "He started it!" | LPL(seed=32) | maire@0,-0.4 y.4 angry point * | cl | tick@what ; boing@started
"^I started it?" said the baker. | LPL(seed=32) | boulanger@0,-0.4 y.4 angry * | cl | boing@started
And the lava came up to their ^shoes. | LPL(glow(0, 0.1, 1.6, 0.3, 0.8, 0.0, "#ff8a2a", 1.3), seed=33, y=0.2) | boulanger@0,-0.3 scared | full | shake@lava ; sting@shoes
"What ^happened?" I yelled. "What did he even do?" | GAP() | moi@1.7,-1.0 y1.65 worried * | at 1.7,3.0,-1.0 2.4 | heartbeat@happened
It got really ^quiet. | LPL(seed=32) | maire@0,-0.4 y.4 embarrassed | cl | tick ; heartbeat@quiet

"We were ^nine," said the mayor. | LPL(seed=32) | maire@0,-0.4 y.4 sad * | cl | heartbeat@nine
"We were best friends. We were playing a game. On this square. In nineteen ninety-^eight." | place() | mk@-.45 happy jump ; bk@.45 happy jump | two | chime@best ; boing@game
Dot looked at me. I looked at ^Dot. | GAP() | moi@1.4,-1.0 y1.65 shocked ; dot@2.4,-1.0 y1.65 shocked | at 1.9,2.8,-1.0 3.2 | heartbeat@me ; sting@Dot
"What ^game?" I said. I already knew. | GAP() | moi@1.7,-1.0 y1.65 worried * | at 1.7,3.0,-1.0 2.2 | heartbeat@game ; tick@knew
"The Floor Is ^Lava," said the baker. | LPL(seed=32) | boulanger@0,-0.4 y.4 embarrassed * | cl | thud@Floor ; sting@Lava
"And he touched the ^floor!" yelled the mayor. | LPL(seed=32) | maire@0,-0.4 y.4 angry point * | cl | thud@touched ; shake@floor
"I did ^NOT touch the floor!" | LPL(seed=32) | boulanger@0,-0.4 y.4 angry * | cl .9 | thud@NOT ; shake@NOT
Twenty-eight years. A whole town, living on ^furniture. | RF() | gran@0,-1.2 y1.65 angry facepalm | at 0,2.8,-1.2 3.4 | heartbeat@years ; boing@furniture

The lamppost started to ^bend. | LPL(B(0, -0.6, 0.2, 1.2, 0.2, 0, "#2a2a33", rz=16), seed=34) | maire@0,-0.4 y.9 scared | full | creak@lamppost ; shake@bend
And the mayor looked at the baker. He looked at him for the first time in twenty-eight ^years. | LPL(seed=32) | maire@0,-0.4 y.4 sad | cl .9 | heartbeat@baker ; heartbeat@years
"I don't actually know if you touched it," he said, really ^quietly. "I wasn't looking. I just didn't want the game to be over." | LPL(seed=32) | maire@0,-0.4 y.4 cry * | cl .9 | heartbeat@know ; heartbeat@quietly ; hearts@over
The baker's mustache was ^shaking. | LPL(seed=32) | boulanger@0,-0.4 y.4 cry | cl .9 | heartbeat@shaking
"I ^touched it," he said. "A little bit. With my toe." | LPL(seed=32) | boulanger@0,-0.4 y.4 cry * | cl .85 | thud@touched ; boing@toe ; hearts@toe
''', '''
^SSSSSSSSS! | LPL(s=((0, -0.6, 6),), seed=35) | | at 0,1.2,-1 5 | magic ; shake ; thud ; flash ; dust
You could hear it from the next ^town. | place(B(0, 0.4, 14, 0.06, 9, 0.02, "#57525c"), B(-2, 1.0, 1.0, 0.5, 0.8, 0, "#dfe4ea"), B(2.4, 0.2, 1.2, 0.8, 0.8, 0, "#e8ecf0")) | | at 0,1.4,-1 6.4 | thud@hear ; dust@town
Everything went black. And hard. And ^cold. | place(B(0, 0.4, 14, 0.06, 9, 0.02, "#57525c")) | moi@-.45 amazed look_around ; dot@.45 amazed look_around | two | thud@black ; tick@hard ; chime@cold
The mayor climbed down. He put one foot on the floor. At four fifty-two, on a ^Tuesday. | place(B(0, 0.4, 14, 0.06, 9, 0.02, "#57525c")) | maire scared walk | full | tick@foot ; heartbeat@floor ; ding@Tuesday
Nothing ^happened. | place(B(0, 0.4, 14, 0.06, 9, 0.02, "#57525c")) | maire amazed | cl | tick ; chime@happened
And the baker said, "^Tag." | place(B(0, 0.4, 14, 0.06, 9, 0.02, "#57525c")) | boulanger@.4 happy ; maire@-.45 laugh | two | pop@Tag ; confetti@Tag ; hearts@Tag

There's grass now. It came up through the ^rock. My grandma walks on it. In slippers. With her sister. | champ() | gran@-.45 happy walk ; gsis@.45 happy walk | two | chime@grass ; hearts@sister
They make raisin cookies. They're ^awful. | KI(B(-0.3, -1.8, 0.3, 0.08, 0.3, 0.94, "#a8703a"), B(0.2, -1.8, 0.3, 0.08, 0.3, 0.94, "#a8703a")) | gran@-.45 proud ; gsis@.45 proud | two | ding@cookies ; boing@awful
And the couch is still ^there. In the middle of Main Street. Nobody wants to move it. | rue(*COU()) | | at 0,0.8,-0.2 4.4 | chime@there ; tick@move
If you're mad at somebody, you go and sit on it. The two of you. Until you're ^done. | rue(*COU()) | papi@-.55,0.05 angry sit y.42 ; prof@.55,0.05 angry sit y.42 | full | thud@mad ; tick@sit ; ding@done
It works. It takes about nine ^minutes. | rue(*COU()) | papi@-.55,0.05 laugh sit y.42 ; prof@.55,0.05 laugh sit y.42 | full .95 | tick@works ; hearts@minutes
I still can't jump. I'm ^terrible. | rue() | moi embarrassed | up | boing@terrible
But every day, at three o'clock, somebody still blows the siren. And everybody yells: "THE FLOOR IS ^LAVA!" | place(hour=3, minute=0) | | HORL | bell@three ; bell@siren ; confetti@LAVA ; shake@LAVA
And we run. For ^fun. | rue(*COU(0, -0.6)) | moi@-.5 laugh run ; dot@.5 laugh run | full | boing@run ; confetti@fun
And Dot always holds out her ^hand. | rue() | dot happy reach | up | hearts@hand ; chime

Last night, I woke up, and my floor was ^warm. | LIT() | moi confused | up | heartbeat@woke ; sting@warm
There was a crack. A tiny one. Between my bed, and my ^sister. | CL(glow(0, -0.2, 0.09, 0.03, 2.4, 0.02, "#ff7a2a", 1.6), glow(0.12, -0.6, 0.4, 0.03, 0.07, 0.02, "#ff7a2a", 1.6)) | | at 0,0.3,-0.4 2.4 | heartbeat@crack ; sting ; shake@tiny
"Hey," she whispered. "I'm sorry about your ^toothbrush." | LIT() | lea embarrassed * | cl | tick@Hey ; boing@toothbrush
"What about my ^toothbrush?" | LIT() | moi shocked * | cl .85 | sting@toothbrush ; boing
Subscribe. And tell me: who do you owe a ^sorry? | rue(*COU()) | moi@-.55,0.05 happy wave sit y.42 ; dot@.55,0.05 happy wave sit y.42 | full | "WHO DO YOU OWE A SORRY?"@who ; hearts@sorry
''']
import re as _r
for i in range(len(CH)): CH[i] = _r.sub(r"(sit y\.42) look_around", r"\1", _r.sub(r"happy wave sit", "happy sit", CH[i]))
run = chapters("lava", CH, "In this town, the floor is lava 🌋 | Full Story")
