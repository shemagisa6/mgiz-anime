import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#e0a878", "shirt": "#5a6ae0", "shirt_detail": "stripes", "shirt2": "#e8ecff", "pants": "#5a6ae0", "shoes": "#e0a878", "hair": {"style": "messy", "color": "#6a3a1c", "color2": "#8a5228"}}, ("#6a3a1c", "ponytail", "#d86a8a"),
     ivy={"skin": "#f7dcc0", "shirt": "#3aa86a", "shirt_detail": "hoodie", "pants": "#2a3a4a", "shoes": "#f0c030", "hair": {"style": "pigtails", "color": "#16121a"}, "kid": True},
     boy={"skin": "#d8c8d0", "shirt": "#b8a890", "shirt_detail": "buttons", "shirt2": "#8a7a62", "pants": "#6a5a4a", "shoes": "#d8c8d0", "hair": {"style": "bob", "color": "#e8e0d0"}, "kid": True, "scale": 0.62, "fscale": 0.75},
     k1={"skin": "#8a5634", "shirt": "#f0c0d0", "pants": "#f0c0d0", "shoes": "#8a5634", "hair": {"style": "curly", "color": "#1a1210"}, "kid": True},
     k2={"skin": "#f7d8b8", "shirt": "#a8d8b8", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#a8d8b8", "shoes": "#f7d8b8", "hair": {"style": "bob", "color": "#d8a040"}, "kid": True},
     k3={"skin": "#c68a5a", "shirt": "#f0d880", "pants": "#f0d880", "shoes": "#c68a5a", "hair": {"style": "short", "color": "#2a1a10"}, "kid": True})
def pj(who, c, c2="#ffffff"): d = dict(CAST[who], shirt=c, shirt_detail="stripes", shirt2=c2, pants=c, shoes=CAST[who]["skin"]); [d.pop(k, 0) for k in ("hat", "scarf", "dress", "cape")]; return d
CAST["momp"] = pj("maman", "#f0b8c8"); CAST["bakp"] = pj("boulanger", "#e8e0c8", "#c8a878"); CAST["mamp"] = pj("mamie", "#b8a8e0"); CAST["papp"] = pj("papi", "#a8c8a0"); CAST["maip"] = pj("maire", "#5a5a7a", "#c8a83a"); CAST["prop"] = pj("prof", "#a8d8e0")
CAST["ivyp"] = pj("ivy", "#a8e0c0"); CAST["boyn"] = dict(CAST["boy"], skin="#f0d8c8", shirt="#5a8ae0", shirt_detail="stripes", shirt2="#ffffff", pants="#5a8ae0")
def HOLE(*p, **k): return nplace(B(0, -2.6, 3.0, 0.34, 0.3, 0, "#6a6a76"), B(0, -4.8, 3.0, 0.34, 0.3, 0, "#6a6a76"), B(-1.5, -3.7, 0.3, 0.34, 2.4, 0, "#6a6a76"), B(1.5, -3.7, 0.3, 0.34, 2.4, 0, "#6a6a76"), B(0, -3.7, 2.8, 0.03, 2.1, 0.02, "#050508"), *p, fountain=False, **k)
def DEEP(*p, **k): return dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=list(p), **k)
def rdoor(o=0.0, z=-4.2, hands=True, red=0.0):  # the huge round stone door, rolls to the right when it opens
    x = 2.6 * o; P_ = [("#77727e", 3.4, 1.4), ("#77727e", 3.0, 2.2), ("#77727e", 2.2, 3.0), ("#6e6976", 1.4, 3.4)]
    o_ = [glow(0, z - 0.1 - 0.01 * i, w - 0.3, h - 0.3, 0.02, 1.8 - (h - 0.3) / 2, "#ff7a3a", 0.9) for i, (_, w, h) in enumerate(P_)] if o else ([glow(0, z - 0.12, w + red * 0.6, h + red * 0.6, 0.04, 1.8 - (h + red * 0.6) / 2, "#ff4a28", 1.1) for _, w, h in P_] if red else [])
    o_ += [B(x, z, w, h, 0.3, 1.8 - h / 2, c) for c, w, h in P_]
    if hands:
        for i, (hx, hy, c) in enumerate([(-1.0, 1.5, "#c8a8a0"), (-0.6, 1.0, "#a8c0c8"), (-0.2, 1.6, "#c8c0a0"), (0.3, 1.1, "#c0a8c8"), (0.7, 1.6, "#a8c8b0"), (1.1, 1.2, "#c8b0a0"), (-0.8, 2.2, "#b0b0c8"), (0.0, 2.3, "#c8a8b8"), (0.8, 2.3, "#c0c8a8"), (-0.3, 0.6, "#c8b8a8")]):
            o_ += [B(x + hx, z + 0.17, 0.2, 0.18, 0.02, hy, c)] + [B(x + hx - 0.07 + 0.07 * j, z + 0.17, 0.045, 0.12, 0.02, hy + 0.18, c) for j in range(3)] + [B(x + hx + 0.13, z + 0.17, 0.08, 0.05, 0.02, hy + 0.06, c)]
    return o_
def stairs(*p): return DEEP(*[B(0, -2.0 - 0.3 * i, 2.4, 0.24 * (i + 1), 0.3, 0, "#5a5662" if i % 2 else "#4e4a56") for i in range(10)], *p)
TOPH = X([0.9, 3.7, 0.4], [0, 0.1, -3.7], [0.5, 3.2, -0.6])
STEPS = [B(0, -2.95 - 0.28 * i, 2.6, 0.03, 0.26, 0.24 - 0.05 * i, c) for i, c in enumerate(["#8a8696", "#6a6676", "#4c4856", "#322f3a", "#1e1c24"])]
def BK(*p, **k): return R("bakery", *p, night=True, **k)
def UND(*p, **k): return dict(type="room", style="home", furnish=False, night=True, wall="#3a3040", window_x=30, pieces=[B(0, -2.2, 3.6, 0.14, 1.6, 1.75, "#8a6240"), B(-1.75, -2.2, 0.14, 1.75, 1.6, 0, "#7a5436"), B(1.75, -2.2, 0.14, 1.75, 1.6, 0, "#7a5436"), *p], **k)  # under the counter
BED = lambda *p, **k: LIT(*p, **k)
LOOKS = {"HOLE": "NIGHT", "DEEP": "DARK", "stairs": "DARK", "BK": "DARK", "UND": "DARK", "BED": "DARK"}
ZS = {"HOLE": -1.0, "DEEP": -2.4, "stairs": -1.2, "UND": -1.6, "BED": -1.7, "BK": -1.7}
CH = ['''
In this town, there's only one rule. At midnight, everybody has to be ^asleep. | nplace(hour=12, minute=0) | | HORL | hook "MIDNIGHT" ; bell ; bell@asleep
^Everybody. | nrue() | bakp@-.9 sleepy ; mamp@0 sleepy ; papp@.9 sleepy | two | thud
No movies. No video games. At eleven fifty-nine, the whole town turns off the ^lights. | nrue() | | at 0,2.0,-3.0 7.0 | click@movies ; click@games ; click@lights
The baker falls asleep standing up. With his bread in his ^hands. | SHOP()/DARK | boulanger sleepy h=bread | up | boing@hands
Grandma Rose sets three alarms. Not to wake up. To make sure she's ^sleeping. | LIT() | mamp@0,-2.7 y.55 sleepy lie | bed | bell@alarms ; boing@sleeping
And us kids, they put us to bed at eleven thirty. And they lock the ^door. | NOIR(P("door", 0, -4.2)) | maman@.5,-3.4 r-20 worried h=key | up | click ; click@door

Nobody knows ^why. | rue() | moi think | up | tick
I asked the mayor once. He just said: "It's for your own ^safety." | place() | maire@.45 smile * ; moi@-.45 worried | two | tick ; heartbeat@safety
Adults say that a ^lot. | place() | moi bored | cl | boing
My name is Owen. And I've always wondered what happens at twelve oh ^one. | BED() | moi@0,-2.4 y.42 determined sit | up | tick@Owen ; sting@one

So last night, I didn't ^sleep. | BED() | moi@0,-2.7 y.55 smug lie | bed | heartbeat
I closed my eyes. I breathed slowly. My heart was so ^loud. | BED() | moi@0,-2.7 y.55 sleepy lie | bed .9 | heartbeat ; heartbeat@slowly ; heartbeat@loud
Eleven fifty-nine. The whole house went ^quiet. | nplace(hour=11, minute=59) | | HORL | tick ; tick@house ; tick@quiet
Midnight. ^Nothing. | BED() | moi@0,-2.7 y.55 worried lie | bed .9 | bell ; heartbeat@Nothing
Twelve oh one. My bedroom door ^unlocked. | NOIR(P("door", 0, -4.2, open=0.05)) | | at 0,1.3,-4.1 3.2 | click@unlocked ; sting@unlocked
By ^itself. | NOIR(P("door", 0, -4.2, open=0.5)) | | at 0,1.3,-4.1 3.0 | creak
There was nobody in the ^hallway. | NOIR() | moi@0,-2.6 scared | up | heartbeat
But the front door was open. And it was ^cold. | NOIR(P("door", 0, -4.2, open=0.9, glow="#2a3a7a")) | moi@-.7,-2.8 r160 scared | at 0,1.4,-3.8 3.8 | creak ; dust@cold
I looked outside. And I saw my ^mom. | nrue() | momp@0,-0.6 r90 sleepy | up | sting@mom
She was walking down the street. In her pajamas. With her eyes ^closed. | nrue() | momp@-1.2,0 >1.2,0 sleepy walk | up | thud@walking ; thud@street ; heartbeat@closed
''', '''
And she wasn't ^alone. | nrue() | bakp@-1.6,0.2 >0.6,0.2 sleepy walk ; mamp@-0.4,-0.6 >1.8,-0.6 sleepy walk ; papp@-2.4,-0.7 >-0.2,-0.7 sleepy walk | at 0,1.4,0 5.0 | thud ; sting@alone
The baker. Grandma Rose. Old Walter. The ^mayor. | nrue() | maip@-.9 sleepy ; bakp@0 sleepy ; mamp@.9 sleepy | two | thud@baker ; thud@Rose ; thud@Walter ; sting@mayor
Every adult in town. In pajamas. ^Eyes closed. | nrue() | prop@-1.6,-1.2 >1.0,-1.2 sleepy walk ; papp@-0.6,0 >1.8,0 sleepy walk ; momp@-2.4,0.2 >0.2,0.2 sleepy walk | at 0,1.4,0 5.0 | thud ; thud@town ; heartbeat@closed
And they were all walking the same ^way. | nplace() | bakp@-1.0,-1.0 r180 sleepy ; momp@0,-0.6 r180 sleepy ; papp@1.0,-1.0 r180 sleepy | at 0,1.7,-1.0 5.0 | thud@walking ; thud@way
I followed them. ^Barefoot. | nrue() | moi@-1.0,0 >0.8,0 scared tiptoe | up | tick@followed ; tick@Barefoot
I said: ^"Mom?" She didn't stop. | nrue() | moi@-.5 scared * reach r40 ; momp@.5 sleepy r60 | two | heartbeat
I waved my hand in front of her face. ^Nothing. | nrue() | momp@0 sleepy | cl | tick@hand ; heartbeat@Nothing

On the square, they made a ^circle. Nobody made a sound. | nplace() | bakp@-1.7,-2.0 r50 sleepy ; mamp@-1.0,-3.0 r20 sleepy ; papp@0,-3.4 sleepy ; prop@1.0,-3.0 r-20 sleepy ; maip@1.7,-2.0 r-50 sleepy | at 0,1.5,-2.6 5.6 | thud ; heartbeat@sound
And in the middle of the circle, there was a ^girl. | nplace() | bakp@-1.7,-2.0 r50 sleepy ; papp@-.7,-3.4 sleepy ; prop@.7,-3.4 sleepy ; maip@1.7,-2.0 r-50 sleepy ; ivy@0,-1.6 scared | at 0,1.4,-2.0 4.6 | sting@girl
She was awake. She was looking right at ^me. | nplace() | ivy@0,-1.6 scared | cl | heartbeat@awake ; sting@me
I knew her. It was ^Ivy. She sits behind me in math. | nplace() | moi@0,-0.6 surprised | cl | ding@Ivy
She put one finger on her ^lips. | nplace() | ivy@0,-1.6 worried point_up | up | tick
Then she shook her head. Very slowly. ^No. | nplace() | ivy@0,-1.6 scared headshake | cl | heartbeat ; thud@No
I took one step ^back. | nplace() | moi@0,-0.6 scared | up | tick
And I stepped on a ^stick. | nplace() | moi@0,-0.6 shocked | cl .9 | creak@stick ; shake@stick

Every adult opened their ^eyes. | nplace() | bakp@-1.0,-2.0 r15 shocked ; momp@0,-1.8 shocked ; maip@1.0,-2.0 r-15 shocked | two .9 | sting ; flash@eyes
At the same ^time. | = | momp@0,-1.8 shocked | extreme | thud ; heartbeat
They turned around. All of them. ^Together. | nplace() | bakp@-1.4,-2.0 shocked ; mamp@-.7,-2.4 shocked ; momp@0,-1.7 shocked ; papp@.7,-2.4 shocked ; maip@1.4,-2.0 shocked | at 0,1.6,-2.0 4.0 | thud@around ; thud@Together ; shake@Together
And my mom said, with a voice that wasn't ^hers: | nplace()/DARK | momp@0,-1.8 shocked | cl | heartbeat ; sting@hers
"You weren't supposed to ^see this." | = | momp@0,-1.6 evil * | cl .85 | sting ; shake@see
''', '''
They all took one ^step. Same foot. Same second. | nplace() | bakp@-1.0,-1.6 shocked ; momp@0,-1.4 evil ; maip@1.0,-1.6 shocked | two .9 | thud@step ; thud@foot ; thud@second ; shake@second
Like one person, with a ^hundred legs. | nplace() | bakp@-1.0,-1.4 shocked ; momp@0,-1.2 evil ; maip@1.0,-1.4 shocked | full 1.1 | thud ; thud@legs
Ivy grabbed my hand. "^Run!" | nplace() | ivy@.4 scared * reach r-30 ; moi@-.4 scared r20 | two .9 | tick@hand ; sting@Run
We ^ran. | nrue() | ivy@-0.4,0.2 >1.6,0.2 scared run ; moi@-1.4,-0.3 >0.6,-0.3 scared run | at 0.2,1.3,0 4.0 | thud ; thud
Behind us, a hundred bare feet. Not running. Just ^walking. | nrue() | bakp@-1.0,-2.4 >-0.8,-1.0 shocked walk ; momp@0,-2.4 >0,-1.0 evil walk ; maip@1.0,-2.4 >0.8,-1.0 shocked walk | at 0,1.4,-1.4 4.4 | thud ; thud@hundred ; thud@walking
We hid in the bakery. Under the counter. In the ^flour. | UND(B(0, -1.8, 3.0, 0.1, 1.2, 0, "#f4f0e8")) | ivy@.45 scared sit r-10 ; moi@-.45 scared sit r10 | two | creak@bakery ; dust@flour
The bell on the door went ^ding. | BK(P("door", 1.4, -4.2, open=0.6, glow="#2a3a7a")) | | at 1.2,1.5,-4.1 3.2 | bell@ding ; sting@ding
Feet. Slow ^feet. They stopped right in front of us. | UND(B(-0.7, -0.9, 0.24, 0.8, 0.26, 0, "#e8e0c8"), B(-0.3, -0.9, 0.24, 0.8, 0.26, 0, "#e8e0c8"), B(0.7, -0.8, 0.24, 0.8, 0.26, 0, "#f0b8c8"), B(1.1, -0.8, 0.24, 0.8, 0.26, 0, "#f0b8c8")) | ivy@.45 scared sit ; moi@-.45 scared sit | at 0,1.1,-1.4 3.4 | thud@Feet ; thud@feet ; heartbeat@front
I didn't breathe. I counted to a ^hundred. | UND() | moi@0 scared sit | cl | heartbeat ; heartbeat@counted ; heartbeat@hundred
And then, they ^left. | BK() | | at 0,1.4,-3.0 5.0 | bell ; thud@left

"Why are you ^awake?" I whispered. | UND() | moi@-.45 worried sit * r10 ; ivy@.45 sad sit r-10 | two | tick
Ivy pulled up her sleeve. Her arm was covered in little ^crosses. | dict(type="room", style="home", furnish=False, night=True, wall="#3a3040", window_x=30, pieces=[B(0, -1.6, 2.6, 0.6, 0.5, 1.1, "#f7dcc0"), B(1.6, -1.6, 0.9, 0.7, 0.6, 1.05, "#3aa86a"), *[TXT("x", -1.0 + 0.22 * (i % 9), -1.33, 1.24 + 0.16 * (i // 9), 0.16, 0.16, "#2a2a6a") for i in range(27)]]) | | at 0.1,1.4,-1.4 1.9 | creak@sleeve ; sting@crosses
"One for every night. I haven't slept at midnight for three ^years. Somebody has to watch." | UND() | ivy@0 sad sit * | cl | heartbeat@years ; tick@watch
"Watch ^what?" | UND() | moi@0 scared sit * | cl | tick
She looked at the door. "When they fall asleep, something gets ^in." | UND() | ivy@0 scared sit * | cl .9 | heartbeat ; sting@in
"It walks with their legs. It talks with their mouths. I call it the ^Guest." | nplace()/DARK | momp@0,-1.6 evil | cl | thud@legs ; heartbeat@mouths ; sting@Guest
"And every night, it makes them ^dig." | HOLE(P("shovel", 0.6, -2.4)) | bakp@-.8,-2.2 sleepy sweep ; papp@.8,-2.2 sleepy sweep | at 0,1.4,-2.4 4.6 | thud@night ; thud@dig ; dust@dig
"Under the fountain. Deeper, and deeper, and ^deeper." | HOLE() | | TOPH | thud ; thud@Deeper ; thud@deeper
"What are they digging ^for?" | UND() | moi@0 scared sit * | cl | tick
"I don't know," said Ivy. "But last night, they ^stopped. I think they found it." | UND() | ivy@0 scared sit * | cl .85 | heartbeat ; sting@stopped ; heartbeat@found
''', '''
At one in the morning, everybody went back to ^bed. | nrue() | momp@-1.0,0 >1.0,0 sleepy walk | up | bell ; thud@bed
Like nothing had ^happened. | LITH() | momp@0,-2.7 y.55 sleepy lie | bed | tick
In the morning, my mom made ^pancakes. She was singing. | KI(*[B(0.45, -1.85, 0.4 - 0.02 * (i % 2), 0.05, 0.36, 0.95 + 0.055 * i, "#e0a050" if i % 2 else "#c8823a") for i in range(5)], B(0.45, -1.85, 0.14, 0.05, 0.12, 1.23, "#fff0a0")) | maman happy | up | chime@pancakes ; chime@singing
"Did you sleep ^well, sweetie?" | KI() | maman smile * | cl | tick
I looked at her hands. Under her nails, there was ^dirt. | KI(*sum([[B(k * 0.36, -1.75, 0.34, 0.12, 0.34, 0.95, "#e8b88c")] + [B(k * 0.36 - 0.12 + 0.08 * j, -1.5, 0.07, 0.08, 0.2, 0.95, "#e8b88c") for j in range(4)] + [B(k * 0.36 - 0.12 + 0.08 * j, -1.41, 0.06, 0.03, 0.06, 1.03, "#2a1c10") for j in range(4)] for k in (-1, 1)], [])) | maman@0 smile | X([0.5, 1.75, -0.5], [0.05, 1.0, -1.7], [0.3, 1.6, -0.8]) | heartbeat ; sting@dirt
"Yes," I said. "^Great." | KI() | moi worried * | cl | tick

At noon, the mayor called everybody to the ^square. | place() | maire proud point_up | up | bell@noon ; tick
"New rule!" he said. "Starting tonight, the children will sleep at midnight, too. A ^special sleep. No exceptions." | place() | maire smile * | cl | sting@rule ; heartbeat@children ; heartbeat@special
"The doctor made some very nice ^milk." | place(B(0.4, -0.2, 0.24, 0.34, 0.24, 1.3, "#ffffff"), B(0.4, -0.18, 0.26, 0.1, 0.24, 1.4, "#8ab8e8")) | maire@0,-0.6 smile * hold | up .9 | ding@milk
All the parents ^clapped. | place() | maman@-.9 happy cheer ; boulanger@0 happy cheer ; prof@.9 happy cheer | two | chime
Ivy grabbed my arm. She was ^white. | place() | ivy@.45 scared r-20 reach ; moi@-.45 worried r15 | two | heartbeat
"It's finished with the adults," she said. "Now, it wants the ^kids." | place() | ivy scared * | cl | heartbeat ; sting@kids ; shake@kids

That night, Mom brought me a glass of ^warm milk. | LIT() | maman@.45,-1.7 smile h=cup r-15 ; moi@-.45,-1.7 worried r15 | two | tick@glass ; heartbeat@milk
"Drink it ^all, sweetie." | LIT() | maman@0 smile * | cl | heartbeat
I held it to my mouth. I pretended to ^swallow. | LIT() | moi@0,-2.4 y.42 worried sit eat | up | tick ; boing@swallow
And when she left, I poured it into the ^plant. | LIT(P("flower", 0.6, -1.4), B(0.6, -1.4, 0.34, 0.12, 0.34, 0, "#b8623a")) | moi@-.1,-1.6 smug r40 reach | full .8 | tick ; bubbles@plant
The plant fell ^asleep. | LIT(B(0.0, -1.4, 0.5, 0.4, 0.5, 0.0, "#b8623a"), B(0.15, -1.4, 0.05, 0.4, 0.05, 0.36, "#3f8a3a", rz=-40), B(0.42, -1.4, 0.26, 0.24, 0.1, 0.48, "#f06aa0"), B(0.42, -1.37, 0.1, 0.1, 0.1, 0.55, "#f7d64a")) | | at 0.1,0.5,-1.4 1.6 | boing@asleep

I sat in the dark. I ^waited for Ivy. | BED() | moi@0,-2.4 y.42 worried sit | up | heartbeat ; tick@waited
Eleven fifty-nine. Somebody knocked on my ^window. | nplace(hour=11, minute=59) | | HORL | thud@knocked ; thud@window
It was ^her. | wall("#3a4a7a", B(0, -4.3, 1.9, 1.9, 0.1, 0.9, "#4a2a18"), glow(0, -4.24, 1.6, 1.6, 0.04, 1.05, "#28386a", 0.4), night=True) | ivyp@0,-4.0 y.1 sleepy | at 0,1.7,-4.0 2.6 | chime ; heartbeat@her
But her eyes were ^closed. | = | ivyp@0,-4.0 y.1 sleepy | at 0,1.75,-4.0 1.7 | sting ; heartbeat
And with a voice that wasn't hers, she said: ^"Open." | = | ivyp@0,-4.0 y.1 evil * | at 0,1.75,-4.0 1.4 | heartbeat@hers ; sting@Open ; shake@Open
''', '''
I didn't ^open. | BED() | moi@0,-1.7 scared | cl | heartbeat
It was a deep voice. Very deep. Very ^old. | wall("#3a4a7a", B(0, -4.3, 1.9, 1.9, 0.1, 0.9, "#4a2a18"), glow(0, -4.24, 1.6, 1.6, 0.04, 1.05, "#28386a", 0.4), night=True) | ivyp@0,-4.0 y.1 sleepy | at 0,1.75,-4.0 1.8 | heartbeat@deep ; heartbeat@old
"You're the last one ^awake," it said. "In the whole town." | = | ivyp@0,-4.0 y.1 evil * | at 0,1.75,-4.0 1.5 | sting@awake ; heartbeat@town
"Come to the fountain. Or you'll never see your ^friend again." | = | ivyp@0,-4.0 y.1 evil * | at 0,1.75,-4.0 1.3 | heartbeat ; sting@friend
Then Ivy turned around. And she walked away. ^Barefoot. In the cold. | nrue() | ivyp@0,-0.2 r180 sleepy walk | full .9 | tick@walked ; tick@Barefoot ; dust@cold

Midnight ^rang. | nplace(hour=12, minute=0) | | HORL | bell ; bell@rang
Every front door in town ^opened. | nrue(P("door", -1.6, -3.0, open=0.8), P("door", 0.2, -3.0, open=0.8), P("door", 2.0, -3.0, open=0.8)) | | at 0.2,1.6,-2.8 5.4 | creak ; creak@door ; sting@opened
And the kids came ^out. | nrue(P("door", -1.2, -3.0, open=0.8), P("door", 1.2, -3.0, open=0.8)) | k1@-1.2,-2.2 sleepy ; k2@0,-1.4 sleepy ; k3@1.2,-2.2 sleepy | at 0,1.4,-1.8 4.4 | thud ; heartbeat@out
All of them. In pajamas. In one long ^line. | nrue() | k1@-0.2,0 >1.6,0 sleepy walk ; k2@-1.2,0 >0.6,0 sleepy walk ; k3@-2.2,0 >-0.4,0 sleepy walk | at 0,1.2,0 4.4 | tick ; tick@pajamas ; tick@line
I climbed out of my window. I went to the end of the ^line. | nrue() | k3@-0.4,0 >1.2,0 sleepy walk ; moi@-1.6,0 >0.0,0 scared walk | at 0,1.2,0 3.8 | creak ; tick
And I closed my eyes. ^Almost. | nrue() | moi@0 smug | cl | heartbeat ; ding@Almost

The fountain was ^gone. | HOLE() | | TOPH | sting
There was a hole. And in the hole, there were ^stairs. | HOLE(*STEPS) | | TOPH | thud@hole ; thud@stairs
We went down. For a ^long time. | stairs() | k1@0,-3.2 y1.0 sleepy walk ; k2@-.4,-2.4 y.4 sleepy walk ; moi@.4,-1.4 scared walk | at 0,1.6,-2.2 4.0 | thud ; thud@down ; thud@long
It got warmer. And warmer. It smelled like ^dust and candles. | DEEP(P("candle", -1.6, -3.4), P("candle", 1.6, -3.4), P("candle", 0.8, -3.9)) | moi scared | up | tick@warmer ; dust@dust
At the very bottom, there was a ^door. | DEEP(*rdoor(hands=False)) | | at 0,1.7,-4.0 5.0 | heartbeat ; sting@door
A giant door. Round. Made of ^stone. | DEEP(*rdoor(hands=False)) | moi@-1.3,-3.2 r150 amazed | at 0,1.7,-3.8 4.6 | thud@giant ; thud@stone
And it was covered in ^handprints. | DEEP(*rdoor()) | | at 0,1.6,-4.0 3.0 | sting
Small ones. Hundreds of ^years of small hands. | DEEP(*rdoor()) | | at -0.4,1.5,-4.0 1.8 | heartbeat ; heartbeat@years

One by one, the kids put their hand on the ^stone. | DEEP(*rdoor()) | k1@0,-3.5 r180 sleepy reach ; k2@-.9,-2.4 r170 sleepy ; k3@.9,-2.4 r-170 sleepy | at 0,1.5,-3.4 4.0 | thud ; thud@hand ; thud@stone
^Nothing happened. | DEEP(*rdoor()) | k1@0,-3.0 sleepy | up | tick
And from behind the door, the voice said: "Not that one. ^Next." | DEEP(*rdoor())/SPOOKY | | at 0,1.8,-4.0 3.4 | heartbeat ; sting@Next ; shake@Next
''', '''
^"Next." | DEEP(*rdoor()) | k2@0,-3.4 r180 sleepy reach | up | thud ; heartbeat
"^Next." | DEEP(*rdoor()) | k3@0,-3.4 r180 sleepy reach | up | thud ; heartbeat
And then it was ^Ivy's turn. | DEEP(*rdoor()) | ivyp@0,-3.0 sleepy | up | sting
She lifted her ^hand. | DEEP(*rdoor()) | ivyp@0,-3.4 r170 sleepy reach | up .9 | heartbeat
I didn't think. I just ^ran. | DEEP() | moi@-1.0,-2.4 >0.8,-2.4 scared run | up | thud ; thud@ran
"Ivy! ^No!" | DEEP(*rdoor()) | moi@-.35,-3.0 scared * reach r40 ; ivyp@.35,-3.0 sleepy r-30 | two .9 | sting@No ; shake@No
I pulled her back so hard, we both ^fell. | DEEP(*rdoor()) | moi@-.45,-2.8 shocked fall ; ivyp@.45,-2.8 shocked fall | two | thud ; shake@fell ; dust@fell
For one second, she opened her ^eyes. Her real eyes. | DEEP() | ivyp@0,-2.6 shocked | cl .9 | ding ; heartbeat@real
"Owen," she whispered. "Don't touch the ^door." | = | ivyp@0,-2.6 scared * | cl .8 | heartbeat ; sting@door
"It can't open it with kids who are sleeping. It needs a kid who's ^awake." | = | ivyp@0,-2.6 scared * | extreme | heartbeat@sleeping ; sting@awake
I looked ^down. | DEEP(*rdoor()) | moi@0,-3.2 scared bow | up | heartbeat
When I fell, I had put out my hand. To catch ^myself. | DEEP(*rdoor()) | moi@-.6,-3.6 r120 shocked reach | at 0,1.4,-3.6 2.8 | tick ; heartbeat@myself
It was flat on the ^stone. | DEEP(*rdoor(), B(0, -3.96, 0.26, 0.24, 0.04, 1.3, "#e0a878"), *[B(-0.09 + 0.09 * j, -3.96, 0.06, 0.16, 0.04, 1.54, "#e0a878") for j in range(3)], B(0.17, -3.96, 0.1, 0.07, 0.04, 1.38, "#e0a878")) | | at 0,1.45,-3.9 1.7 | thud ; sting@stone

The door started to ^shake. | DEEP(*rdoor(red=0.2))/SPOOKY | | at 0,1.8,-4.0 4.6 | thud ; shake@shake ; dust@shake
A red light came through the ^cracks. | DEEP(*rdoor(red=0.4)) | moi@-.8,-2.6 r160 shocked ; ivyp@.8,-2.6 r-160 shocked | at 0,1.7,-3.6 4.4 | magic ; shake@cracks
All the kids woke up. And they started to ^scream. | DEEP() | k1@-.9 shocked ; k2@0 shocked ; k3@.9 shocked | two .9 | sting@woke ; shake@scream
And the voice laughed. Very ^softly. | DEEP(*rdoor(red=0.4)) | | at 0,1.8,-4.0 3.4 | heartbeat ; heartbeat@softly
"Thank you," it said. "I've been waiting for you for three hundred ^years." | DEEP() | moi@0 shocked | cl | heartbeat ; sting@hundred ; heartbeat@years
The stone ^rolled. | DEEP(*rdoor(0.45)) | | at 0,1.8,-4.0 5.0 | thud ; shake ; creak@rolled
Smoke. Light. ^Heat. | DEEP(*rdoor(1)) | | at 0,1.8,-4.0 4.6 | dust ; magic@Light
I put my arms around Ivy. I waited for the ^monster. | DEEP() | moi@-.32 scared hug r30 ; ivyp@.32 scared hug r-30 | two .9 | heartbeat ; sting@monster
And out of the light, very slowly, came… a little ^boy. | DEEP(*rdoor(1)) | boy@0,-3.6 scared | at 0,1.1,-3.8 3.4 | thud ; thud@slowly ; ding@boy
''', '''
He was tiny. He was maybe ^six. | DEEP(*rdoor(1)) | boy@0,-3.0 scared | up | tick ; heartbeat
He was holding a candle that had gone out a long, long time ^ago. | DEEP(*rdoor(1), B(0.24, -2.6, 0.08, 0.16, 0.08, 0.72, "#f4ecd8")) | boy@0,-3.0 sad hold | cl | heartbeat ; tick@ago
"Are you the ^monster?" I said. | DEEP() | moi@0 worried * | cl | tick
"No," he said. And the big deep voice was ^gone. "I'm Toby." | DEEP(*rdoor(1)) | boy@0,-3.0 sad * | cl | heartbeat@gone ; chime@Toby

Three hundred years ago, there was no ^rule. | nplace() | | at 0,1.9,-3.0 7.0 | chime ; tick
But there was a little boy who was afraid of the ^dark. | LITH() | boy@0,-2.4 y.42 scared sit | up | heartbeat
He cried every night. So loud, nobody could ^sleep. | LITH() | boy@0,-2.4 y.42 cry sit | cl | heartbeat@cried ; shake@loud
So one night, the town took him somewhere they couldn't ^hear him. | stairs() | maip@-.4,-1.4 r170 ; bakp@.5,-1.4 r-170 | at 0,1.6,-2.2 4.2 | thud ; heartbeat@hear
They closed the ^door. | DEEP(*rdoor(hands=False)) | | at 0,1.7,-4.0 4.6 | thud ; shake
And they made a rule. At midnight, everybody sleeps. So nobody would ever have to ^listen. | nplace(hour=12, minute=0) | | HORL | bell ; heartbeat@listen ; sting@listen

Toby wiped his ^nose. | DEEP(*rdoor(1)) | boy@0,-3.0 cry | cl | tick
"I didn't want to scare anybody. I borrowed their legs so they could come and ^get me." | = | boy@0,-3.0 sad * | cl .9 | heartbeat ; heartbeat@get
"I just wanted ^somebody to come and get me." | = | boy@0,-3.0 cry * | extreme | heartbeat
Nobody said ^anything. | DEEP() | k1@-.9 sad ; ivyp@0 cry ; k3@.9 sad | two .9 | heartbeat

"Close that ^door!" | stairs() | maire@0,-1.2 angry * point | up | thud ; sting@door
It was the mayor. He was awake. They were all ^awake. | stairs() | maire@0,-1.0 angry ; momp@-.9,-1.6 shocked ; bakp@.9,-1.6 shocked | two | sting@mayor ; heartbeat@awake
"You ^knew?" said Mom. | stairs() | momp@0,-1.2 shocked * | cl | heartbeat ; sting@knew
"Every mayor knows," he said. "It's one boy. Or the whole ^town." | stairs() | maire@0,-1.2 sad * | cl | heartbeat@boy ; sting@town
He walked up to the door. He put both hands on the ^stone. And he started to push. | DEEP(*rdoor(0.8)) | maire@1.5,-3.4 r-160 determined reach | at 0.6,1.6,-3.6 4.2 | thud ; creak@push
Nobody ^helped him. | DEEP() | bakp@-.9 angry cross_arms ; prop@0 angry cross_arms ; papp@.9 angry cross_arms | two .9 | thud@Nobody ; heartbeat@helped
Then my mom walked past him. In her pajamas. With dirt on her ^hands. | DEEP(*rdoor(1)) | momp@-1.2,-2.8 >0.2,-2.8 determined walk | up | tick@walked ; heartbeat@hands
And she sat down on the ^floor. Next to Toby. | DEEP(*rdoor(1)) | momp@-.35,-3.0 y-.35 smile sit r20 ; boy@.35,-3.0 surprised r-20 | at 0,0.9,-3.0 3.0 | tick ; chime@Toby
''', '''
"When Owen was little," she told him, "he was scared of the dark, ^too." | DEEP(*rdoor(1)) | momp@-.35,-3.0 y-.35 smile sit r20 * ; boy@.35,-3.0 surprised r-20 | at 0,0.9,-3.0 2.8 | tick ; chime@too
"Mom," I said. "Not in front of ^everyone." | DEEP() | moi embarrassed * | cl | boing
And she sang the song. The one she used to sing to ^me. | DEEP(*rdoor(1)) | momp@0,-3.0 y-.35 happy sit * | up | chime ; chime@song ; chime@me
Toby looked at her. For a long, long ^time. | DEEP(*rdoor(1)) | boy@0,-3.0 surprised | cl | heartbeat
Then he ^yawned. | DEEP(*rdoor(1)) | boy@0,-3.0 sleepy | cl .9 | boing
He put his head on her arm. And he fell ^asleep. | DEEP(*rdoor(1)) | momp@-.2,-3.0 y-.35 smile sit r15 ; boy@.25,-2.9 sleepy r-30 | at 0,0.9,-3.0 2.4 | heartbeat ; chime ; hearts@asleep
For the first time in three hundred ^years. | = | boy@.25,-2.9 sleepy r-20 | cl | chime

Mom carried him up the stairs. The whole town walked behind her. On ^tiptoe. | nplace() | momp@-.3,-0.4 smile hold ; boy@.05,-0.1 y.5 sleepy r-20 ; bakp@-1.3,-1.4 happy tiptoe ; mamp@1.2,-1.4 happy tiptoe | at 0,1.4,-0.6 4.2 | tick ; tick@walked ; tick@tiptoe
The mayor came last. He gave me the ^key to the town. "I don't think I should have this," he said. | nplace() | maire@.45 sad h=key * r-20 ; moi@-.45 surprised r15 | two | ding@key ; heartbeat@should
And the next day, we changed the ^rule. | place() | moi@-.5 proud ; ivy@.5 proud | two | chime ; ding@rule
Now, at midnight, nobody's allowed to ^sleep. | nplace(hour=12, minute=0) | | HORL | bell ; chime@sleep
We turn on every light. We make pancakes. The baker ^dances. He's terrible. | nplace(glow(-2.0, -3.0, 0.3, 0.3, 0.3, 2.6, "#ffd060"), glow(2.0, -3.0, 0.3, 0.3, 0.3, 2.6, "#ff80a0"), glow(0, -3.4, 0.3, 0.3, 0.3, 3.0, "#80d0ff"))/DARK | boulanger@0,-1.0 happy dance ; k1@-1.2,-1.4 happy cheer ; k2@1.2,-1.4 happy cheer | at 0,1.4,-1.2 4.4 | chime@light ; pop@pancakes ; boing@terrible ; confetti
So nobody in this town ever has to be alone in the dark ^again. | nplace()/DARK | mamie@-.9 happy ; ivy@0 happy ; papi@.9 happy | two | chime ; hearts

Toby lives with us now. He has a ^nightlight. Shaped like a duck. | LIT(P("table", 1.0, -2.8, w=0.6, d=0.6), glow(1.0, -2.8, 0.26, 0.24, 0.26, 0.92, "#ffd84a", 1.0), glow(1.0, -2.66, 0.16, 0.16, 0.16, 1.14, "#ffd84a", 1.0), glow(1.0, -2.54, 0.1, 0.05, 0.1, 1.18, "#ff8a2a", 1.0)) | boyn@0,-2.4 y.42 happy sit | at 0.4,1.3,-2.6 3.0 | chime ; boing@duck
And last night, just before he fell asleep, he asked me a ^question. | LIT() | moi@-.45,-1.6 smile r20 ; boyn@.45,-1.6 sleepy r-20 | two | tick
"Owen? When you opened the door… did the other one get out, ^too?" | LIT() | boyn@0,-1.6 worried * | cl | heartbeat@door ; sting@other ; heartbeat@too
"What other ^one?" | LIT() | moi@0,-1.6 worried * | cl | heartbeat
He pulled up his ^blanket. | LIT() | boyn@0,-2.4 y.42 scared sit | up | tick
"The one who was in there ^with me." | LIT()/SPOOKY | boyn@0,-2.4 y.42 scared sit * | cl .9 | sting ; heartbeat@me
Click. The duck went ^dark. | dict(type="room", style="home", furnish=False, night=True, wall="#2a3048", window_x=30, pieces=eyes(0.4, -4.0, 2.3, "#ff4030", 1.6))/SPOOKY | | at 0.2,1.8,-4.0 3.6 | click ; sting@dark ; heartbeat@dark
Subscribe. And don't fall ^asleep. | = | | at 0.3,2.1,-4.0 2.4 | heartbeat ; "DON'T FALL ASLEEP"@don't ; shake@asleep
''']
run = chapters("midnight", CH, "In this town, everybody must be asleep at midnight 🕛 | Full Story")
