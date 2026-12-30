import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#2ab0b8", "shirt_detail": "hoodie", "pants": "#3a3f5a", "shoes": "#f0b030", "hair": {"style": "messy", "color": "#6a4020", "color2": "#8a5a30"}}, ("#6a4020", "bun", "#d86a7a"),
     zoe={"skin": "#a86a40", "shirt": "#f0c030", "shirt_detail": "star", "shirt2": "#e8503a", "pants": "#4a5a8a", "shoes": "#f4f4f4", "hair": {"style": "pigtails", "color": "#3a2014"}, "kid": True},
     milo={"skin": "#a86a40", "shirt": "#e8503a", "shirt_detail": "stripes", "shirt2": "#f4f4f4", "pants": "#4a5a8a", "hair": {"style": "short", "color": "#3a2014"}, "kid": True, "scale": .62, "fscale": .75},
     vf={"skin": "#e8c4a4", "shirt": "#2a9aa2", "shirt_detail": "hoodie", "pants": "#3a3f5a", "shoes": "#b08030", "hair": {"style": "messy", "color": "#e4e4ea"}, "beard": "#e4e4ea", "glasses": True},
     vz={"skin": "#a86a40", "shirt": "#e0b030", "shirt_detail": "star", "shirt2": "#e8503a", "dress": "#e0b030", "hair": {"style": "bun", "color": "#e8e8ee"}},
     k1={"skin": "#c68a5a", "shirt": "#5a9ae8", "pants": "#33415c", "hair": {"style": "curly", "color": "#1a1a1a"}, "kid": True},
     k2={"skin": "#f7d8b8", "shirt": "#7ab05a", "shirt_detail": "stripes", "pants": "#4a3a5a", "hair": {"style": "bob", "color": "#a85a2a"}, "kid": True})
PAP, TURQ = "#f8f4e0", "#2ab0b8"
def env(x, y, z=-1.0, s=1.0, c=PAP, seal="#d83a3a", g=0): k = {"glow": g} if g else {}; return [dict(type="box", at=[x, z], w=0.62 * s, h=0.4 * s, d=0.03, y=y, color=c, **k), B(x, z + 0.02, 0.62 * s, 0.03 * s, 0.02, y + 0.24 * s, "#c8bfa0" if c == PAP else "#1a7a80"), B(x, z + 0.03, 0.12 * s, 0.12 * s, 0.03, y + 0.17 * s, seal)]
def SLOT(*p): return dict(type="room", style="hall", furnish=False, night=True, wall="#4a3a34", wall_texture="plaster", floor="#4a3426", window_x=30, pieces=[B(0, -4.2, 2.0, 3.3, 0.14, 0, "#2a5a7a"), B(0, -4.1, 1.5, 1.0, 0.06, 1.9, "#23506c"), B(0, -4.1, 0.8, 0.2, 0.08, 1.2, "#d8b040"), B(0, -4.05, 0.62, 0.09, 0.06, 1.25, "#120c08"), B(0.75, -4.08, 0.14, 0.14, 0.14, 1.5, "#d8b040"), *p])   # the front door seen from inside, with its letter slot
PL = lambda *p, **k: paper(*p, **k)
def MBOX(*p, night=False, open=0, **k):   # the old rusty mailbox on the square
    r = "#a8502a"; o = [B(0, -1.0, 1.1, 1.9, 0.9, 0.15, r), B(0, -1.0, 1.2, 0.2, 1.0, 0, "#6a3018"), B(0, -1.0, 1.2, 0.24, 1.0, 2.05, "#c8682e"), B(0, -1.0, 0.9, 0.14, 0.84, 2.29, r), B(0.3, -0.53, 0.2, 0.3, 0.04, 0.4, "#7a3a20"), B(-0.36, -0.53, 0.22, 0.2, 0.04, 1.0, "#7a3a20"), TXT("MAIL", 0, -0.5, 1.45, 0.6, 0.2, "#f4e0b0")]
    o += [B(0, -0.52, 0.8, 0.14, 0.05, 1.68, "#120c08")] if not open else [glow(0, -0.52, 0.8, 1.35, 0.05, 0.25, "#ffc860", 0.7), B(0.62, -0.25, 0.08, 1.4, 0.6, 0.22, "#8a4022")]
    return dict(type="square", night=night, pieces=o + list(p), **k)
def BRG(*p, broken=False, **k):   # the old bridge: the river comes towards us, people cross from left to right
    w1, w2 = "#8a5a34", "#7a4c2a"; ms = [m for m in range(-7, 8) if not (broken and -2 <= m <= 2)]
    o = [B(0, -6, 5.4, 0.05, 22, 0.0, "#3a90d8"), B(0, 0, 0.9, 0.06, 20, 0.0, "#6ab4ec"), B(1.6, -4, 0.4, 0.06, 20, 0.0, "#6ab4ec"), B(-1.7, -3, 0.3, 0.06, 20, 0.0, "#6ab4ec")]
    o += [B(s * 5.0, -3.0, 4.6, 1.0, 9, 0, "#5a9a40") for s in (-1, 1)] + [B(s * 2.8, -3.0, 0.2, 1.02, 9, 0, "#7a5a3a") for s in (-1, 1)]
    o += [B(m * 0.42, -2.4, 0.38, 0.12, 1.7, 1.0, w1 if m % 2 else w2) for m in ms] + [B(m * 0.42, -3.2, 0.1, 0.8, 0.1, 1.12, w2) for m in ms if m % 2] + [B(s * 2.0, -3.2, 1.9 if broken else 2.9, 0.1, 0.12, 1.86, w1) for s in ((-1, 1) if broken else (-.5, .5))]
    if broken: o += [B(-0.3, -1.4, 0.38, 0.1, 1.2, 0.05, w1, ry=30), B(0.7, -0.6, 0.38, 0.1, 1.2, 0.05, w2, ry=-50)]
    return dict(type="field", pieces=o + list(p), **k)
def POST(*p, full=None, **k):   # the post office: a wall of little boxes
    o = [B(0, -4.3, 7.0, 3.9, 0.3, 0, "#6a4a30")]; r = random.Random(4)
    for a in range(12):
        for b in range(7):
            x, y = -3.0 + a * 0.545, 0.22 + b * 0.52; me = (a, b) == (5, 3)
            o.append(B(x, -4.12, 0.46, 0.42, 0.04, y, "#23160c" if not me else "#0c1a1c"))
            if me and full: o += [B(x + 0.02 * i, -4.05 + 0.02 * i, 0.4, 0.06, 0.2, y + 0.06 * i, PAP) for i in range(6)]
            elif r.random() < .45: o.append(B(x, -4.06, 0.34, 0.05 + 0.1 * r.random(), 0.1, y, PAP))
    return dict(type="room", style="home", furnish=False, night=True, wall="#5a4a3a", window_x=30, pieces=o + [P("candle", -2.6, -3.0), P("candle", 2.6, -3.0)] + list(p), **k)
def HANG(n=60, seed=3, z0=-4.4, z1=-1.6, xs=4.2, lo=2.5): # letters that hang from the ceiling
    r = random.Random(seed); o = []
    for i in range(n):
        x, z, y = r.uniform(-xs, xs), r.uniform(z0, z1), r.uniform(lo, 4.0); o += [B(x, z, 0.34, 0.22, 0.03, y, PAP if i % 5 else "#f0dcb0"), B(x, z + 0.02, 0.05, 0.05, 0.02, y + 0.09, "#d83a3a"), B(x, z, 0.015, 4.6 - y, 0.015, y + 0.22, "#8a8070")]
    return o
def DESK(*p, z=-1.9): return [B(0, z, 2.6, 0.12, 0.9, 0.82, "#7a4a28"), B(-1.15, z, 0.14, 0.82, 0.7, 0, "#5a3418"), B(1.15, z, 0.14, 0.82, 0.7, 0, "#5a3418"), B(1.0, z, 0.2, 0.06, 0.2, 0.94, "#c89a30"), B(1.0, z, 0.05, 0.36, 0.05, 1.0, "#c89a30"), glow(1.0, z, 0.3, 0.2, 0.3, 1.34, "#ffd070", 1.3), B(-0.95, z, 0.34, 0.2, 0.26, 0.94, PAP), B(-0.95, z, 0.36, 0.03, 0.28, 1.0, "#d83a3a"), *p]
def ROOM(*p, desk=True, n=60, seed=3, **k): return dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=HANG(n, seed) + (DESK() if desk else []) + list(p), **k)
def FALL(*p, desk=True): r = random.Random(8); return ROOM(*[B(r.uniform(-3.4, 3.4), r.uniform(-4, -0.8), 0.32, 0.03, 0.22, r.uniform(0.0, 0.03), PAP, ry=r.randint(0, 90)) for _ in range(46)], *[B(r.uniform(-3.2, 3.2), r.uniform(-3.8, -1.2), 0.32, 0.22, 0.03, r.uniform(0.3, 3.0), PAP, rz=r.randint(-60, 60)) for _ in range(26)], *p, desk=desk, n=8)
def STEP(*p): return dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=[B(0, -2.0 - 0.3 * i, 2.4, 0.24 * (i + 1), 0.3, 0, "#6a6672" if i % 2 else "#5e5a66") for i in range(10)] + [P("candle", -1.5, -2.4), P("candle", 1.5, -2.4)] + list(p))
def EXIT(*p): return dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=[B(0, -4.3, 2.0, 3.1, 0.1, 0, "#5a3a20"), glow(0, -4.22, 1.7, 2.85, 0.05, 0, "#ffd890", 1.0), *p])
def PEN(*p, c="#1a1a2a"): return CL(B(0, -1.0, 0.09, 0.9, 0.09, 0.85, c, rz=-28), B(0.21, -1.0, 0.2, 0.5, 0.05, 1.35, TURQ, rz=-28), B(-0.2, -1.0, 0.05, 0.14, 0.05, 0.78, "#d8b040", rz=-28), *p)
def SIDEW(*p, **k): return nrue(*p, **k)
LOOKS = {"SLOT": "INDOOR_COOL", "MBOX": "DAY_SUN", "BRG": "DAY_SUN", "POST": "INDOOR_WARM", "ROOM": "INDOOR_WARM", "FALL": "INDOOR_WARM", "STEP": "DARK", "EXIT": "INDOOR_WARM", "PEN": "INDOOR_COOL", "PL": "INDOOR_WARM"}
ZS = {"SLOT": -2.4, "MBOX": 0.4, "BRG": -2.4, "POST": -2.0, "ROOM": -2.9, "FALL": -2.9, "STEP": -1.2, "EXIT": -2.4}
LITD = dict(LIT(), night=False)
CH = ['''
In this town, when you turn ten, you get a letter from ^yourself. | SLOT(*env(0, 1.18, -3.85, 0.9)) | | at 0,1.45,-4 3.0 | hook "FROM THE FUTURE" ; creak ; chime@yourself
From the ^future. | PL(["Dear me,", "", "it's me."]) | | at 0,1.45,-1 2.7 | magic@future ; ding
It comes at midnight. It's your handwriting. And it tells you one ^thing. | LIT() | k1@0,-2.4 y.42 amazed sit h=letter | up | bell@midnight ; tick@handwriting ; ding@thing
My teacher's letter said: "On your wedding day, bring an ^umbrella." | PL(["On your wedding day,", "bring an umbrella."]) | | at 0,1.45,-1 2.6 | tick ; bubbles@umbrella
She did. She was the only dry person in the ^church. | place(B(0.42, 0.3, 0.05, 1.7, 0.05, 1.0, "#5a5a66"), B(0.2, 0.2, 1.7, 0.1, 1.3, 2.62, "#e8323c"), B(0.2, 0.2, 1.2, 0.12, 0.9, 2.72, "#c8202c"), B(0.2, 0.2, 0.6, 0.12, 0.5, 2.84, "#e8323c")) | prof@0,0.1 proud ; maire@-1.5,-0.3 sad ; boulanger@1.7,-0.3 sad | at 0,1.6,0 5.2 | rain ; bubbles@dry ; boing@church
The baker's letter said: "Don't get the ^tattoo." | SHOP() | boulanger worried | up | tick ; thud@tattoo
He got the tattoo. It says "No ^regerts." | CL(B(0, -1.0, 1.9, 1.3, 0.4, 0.75, "#f0c8a0"), TXT("NO REGERTS", 0, -0.78, 1.42, 1.6, 0.34, "#2a3a6a"), B(0, -0.78, 1.2, 0.05, 0.02, 1.1, "#2a3a6a")) | | at 0,1.4,-0.9 2.5 | boing@regerts

My name is Finn. Last night, I turned ^ten. | LIT(*cake(0.0, -1.5, 0.75, 0.8, 10)) | moi@0,-2.4 y.42 happy sit | up | chime@Finn ; ding@ten
I sat in front of the door. In my ^pajamas. I waited. | SLOT() | moi@0,-2.6 r180 idle | full | tick ; tick@pajamas ; heartbeat@waited
Eleven fifty-eight. ^Eleven fifty-nine. | nplace(hour=11, minute=58) | | HORL | tick ; tick ; heartbeat
Clack. The slot ^moved. | SLOT(*env(0, 1.18, -3.85, 0.9)) | | at 0,1.4,-4 2.4 | thud@Clack ; creak@moved
It was my handwriting. Same crooked F. But the paper was yellow. And very ^old. | CL(*env(0, 0.95, -1.0, 2.6, c="#e8d8a0"), TXT("FINN", 0, -0.95, 1.22, 0.8, 0.24, "#2a2a3a")) | | at 0,1.42,-1 2.3 | tick ; ding@crooked ; heartbeat@old
I opened ^it. | SLOT() | moi@0,-2.4 amazed h=letter | up | creak@opened
"Don't trust anyone. Not even ^me." | PL(["Don't trust", "anyone.", "", "NOT EVEN ME."], c="#ecdca8") | | at 0,1.45,-1 2.8 | heartbeat ; sting@me ; shake@me
That was all. I turned it over. There was one more ^line. | SLOT() | moi@0,-2.4 confused h=letter | cl | tick ; heartbeat@line
"P.S. Look out the ^window." | PL(["P.S.", "", "Look out", "the window."], c="#ecdca8") | | at 0,1.45,-1 2.6 | tick ; sting@window
I pulled the ^curtain. | LIT(P("window", 0, -4.2)) | moi@0,-2.6 r180 idle | up | creak@curtain
The whole town was standing in the ^street. | nrue() | boulanger@-1.8,-0.4 bored ; mamie@-.95,-1.1 bored ; maire@0,-0.5 bored ; prof@.95,-1.1 bored ; papi@1.8,-0.4 bored ; k1@-.5,0.4 bored ; k2@.5,0.4 bored | at 0,1.4,-0.4 5.6 | thud ; sting@street
In the dark. Not moving. Each of them was holding a ^letter. | nrue(*env(-1.05, 0.9, 0.55, .7), *env(0, 1.0, 0.55, .7), *env(1.05, 0.9, 0.55, .7)) | mamie@-1.05,0.1 bored ; boulanger@0,0 bored ; prof@1.05,0.1 bored | two 1.05 | heartbeat@dark ; heartbeat ; sting@letter
And they were all looking at ^me. | nrue() | boulanger@0,0 bored | cl .85 | heartbeat ; sting@me ; shake@me
''', '''
The next morning, everybody was ^normal. | place() | boulanger@-1.1 happy wave ; mamie@0 smile wave ; papi@1.1 happy wave | two | chime ; tick@normal
"Hello, Finn!" said the baker. "Happy ^birthday!" | SHOP() | boulanger happy * wave | up | bell ; chime@birthday
"What were you doing under my window last ^night?" | SHOP() | moi@0,0.6 worried * | cl | heartbeat@night
"Me? I was ^sleeping." | SHOP() | boulanger embarrassed * | cl | boing@sleeping
There was a letter in his ^apron. I could see the corner. | SHOP(*env(0.12, 0.98, -1.12, 0.8)) | boulanger@0,-1.5 worried | up | tick ; sting@apron
I told my best friend. Zoe is ten and a half. She knows ^everything. | rue() | moi@-.5 worried * r15 ; zoe@.5 proud r-15 cross_arms | two | tick ; ding@everything
"What did your letter ^say?" I asked. | rue() | moi confused * | cl | tick
She looked at her shoes. "Mine's ^stupid," she said. "Forget it." | rue() | zoe embarrassed bow | cl | heartbeat ; tick@stupid
Zoe never says "forget ^it." | rue() | moi worried | cl | sting@it

So we stole the baker's ^letter. | SHOP() | zoe@-.5,-0.6 smug tiptoe ; moi@.5,-0.6 worried tiptoe | two | tick ; tick ; boing@stole
Zoe asked for a cake shaped like a ^giraffe. I took the letter. | SHOP(*env(0.8, 0.75, -0.9, 0.7)) | boulanger@-.6,-1.5 confused think ; moi@.8,-1.3 determined reach | two | boing@giraffe ; magic@letter
There were only two words. "^Follow him." | PL(["FOLLOW HIM."], size=0.3) | | at 0,1.45,-1 2.4 | heartbeat ; sting@Follow
"Follow ^who?" said Zoe. | rue() | zoe confused * | cl | tick
Then we turned ^around. | rue() | moi@-.5 shocked ; zoe@.5 shocked | two | heartbeat@around
They were all ^there. | rue() | boulanger@-1.5,-0.4 bored ; mamie@-.75,-1.0 bored ; papi@0,-0.4 bored ; prof@.75,-1.0 bored ; k1@1.5,-0.4 bored | at 0,1.4,-0.4 5.0 | thud ; sting@there
I took a step. They took a ^step. | rue() | boulanger@-1.2 >-1.2,.4 bored walk ; mamie@0 >0,.4 bored walk ; prof@1.2 >1.2,.4 bored walk | at 0,1.4,0.2 4.8 | tick@step ; thud@took
I hopped on one foot. They hopped on one ^foot. | rue() | boulanger@-1.2 bored hop ; mamie@0 bored hop ; prof@1.2 bored hop | two | boing ; boing@hopped ; boing@foot
"Okay," said Zoe. "That's the creepiest thing I've ever ^seen. Do it again." | rue() | zoe scared * | cl | tick@Okay ; boing@again
Only one person wasn't ^moving. | rue() | moi worried point | up | heartbeat
The mayor. He was reading his letter. And he was ^smiling. | place(*env(0, 1.0, 0.5, .8)) | maire@0,0 smug | up | heartbeat@mayor ; sting@smiling
That night, at midnight, my slot moved ^again. | SLOT(*env(0, 1.18, -3.85, 0.9, c="#e8d8a0")) | | at 0,1.4,-4 2.4 | bell@midnight ; creak@moved
Nobody gets two letters. Nobody. ^Ever. | SLOT() | moi@0,-2.4 scared h=letter | cl 1.1 | heartbeat ; heartbeat ; sting@Ever
There was only one ^word. | SLOT() | moi@0,-2.4 scared h=letter | cl .9 | heartbeat
"^Run." | PL(["RUN."], size=0.6, c="#ecdca8", ink="#c82a2a") | | at 0,1.45,-1 2.3 | sting@Run ; shake@Run
''', '''
So I ^ran. | nrue() | moi@-1.6 >1.6,0 scared run | at 0,1.2,0 4.6 | thud ; heartbeat
Behind me, doors were opening. One by ^one. | nrue(P("window", 1.3, -2.4, glow="#ffd080")) | boulanger@-1,-1.4 >-1,-0.6 bored walk ; mamie@0,-1.6 >0,-0.8 bored walk ; papi@1,-1.4 >1,-0.6 bored walk | at 0,1.4,-0.9 4.8 | creak ; creak@One ; creak@one
Zoe was already outside. In her ^slippers. "This way!" | nrue() | zoe determined point * | up | tick ; boing@slippers
There's one place in town where nobody ever goes. The old post ^office. | nplace(B(0, -2.4, 3.4, 2.7, 1.4, 0, "#8a5a44"), B(0, -2.4, 3.7, 0.3, 1.6, 2.7, "#5a3426"), B(0, -1.66, 0.9, 1.8, 0.06, 0, "#2a1a10"), TXT("POST OFFICE", 0, -1.6, 2.25, 2.4, 0.34, "#f4e0b0")) | | at 0,1.6,-1.7 5.6 | tick ; creak@old
Nobody works there. Nobody ever has. So who brings the ^letters? | POST() | zoe@-.6 scared look_around ; moi@.6 scared look_around | two 1.1 | creak ; heartbeat@Nobody ; sting@letters
There was a wall of little boxes. One for every person in ^town. | POST() | | at 0,1.9,-4.1 4.6 | tick ; chime@town
The baker's box was empty. Grandma Rose's box was ^empty. | POST() | zoe@0 worried look_around | up | tick ; tick@empty
Mine was ^full. | POST(full=1) | | at 0.0,2.0,-4.1 1.9 | sting@full
There were ^hundreds of them. All addressed to me. All written by me. | CL(*[k for i in range(24) for k in env(-1.5 + 0.6 * (i % 6), 0.2 + 0.55 * (i // 6), -1.0 - 0.02 * (i % 3), 0.88, c=PAP if i % 3 else "#ecdca8")]) | | at 0,1.35,-1 2.9 | thud ; heartbeat@hundreds ; heartbeat@by
"Don't eat the fish on ^Tuesday." | PL(["Don't eat the fish", "on Tuesday."]) | | at 0,1.45,-1 2.6 | boing@Tuesday
"Take the dog out ^before the thunder." | PL(["Take the dog out", "BEFORE the thunder."]) | | at 0,1.45,-1 2.6 | thud@before
"Tell the baker his oven is still ^on." | PL(["Tell the baker", "his oven is", "still ON."]) | | at 0,1.45,-1 2.6 | sting@on
And on every single one, there was a red stamp. "^Fixed." | PL(["", "", ""], c=PAP) | | at 0,1.45,-1 2.6 | thud@Fixed ; "FIXED"@Fixed ; shake@Fixed
"I never got ^any of these," I said. | POST() | moi confused * | cl | heartbeat@any
"No," said Zoe. "Because somebody already took care of ^it." | POST() | zoe worried think * | cl | tick ; sting@it
At the very bottom, there was one without a ^stamp. | POST() | moi@0 worried bow h=letter | up | heartbeat ; tick@stamp
"Zoe. The old bridge. Thursday, four ^fifteen." | PL(["ZOE.", "", "The old bridge.", "Thursday, 4:15."], first="#c82a2a") | | at 0,1.45,-1 2.8 | heartbeat ; heartbeat@bridge ; sting@fifteen
"What day is it ^today?" I asked. | POST() | moi scared * | cl | heartbeat
Zoe didn't answer. The sun was coming up. It was ^Thursday. | POST() | zoe shocked | cl .85 | thud ; sting@Thursday ; shake@Thursday
''', '''
"It's ^easy," said Zoe. "I just won't go near the bridge." | rue() | zoe determined cross_arms * | up | tick ; ding@easy
So we stayed in her room. All ^day. With the door locked. | LITD/INDOOR_WARM | zoe@-.5,-2.2 bored sit y.42 ; moi@.5,-2.2 bored sit y.42 | two | click ; tick ; click@locked
Three ^o'clock. Four o'clock. Four oh five. | place(hour=4, minute=5) | | HORL | tick ; tick ; bell@oh
"See?" said Zoe. "Nothing. The future is ^stupid." | LITD/INDOOR_WARM | zoe@0,-2.2 smug * shrug | up | boing@stupid
Then I looked out the ^window. | LITD/INDOOR_WARM | moi@0,-2.2 worried | cl | heartbeat@window
Zoe has a little brother. Milo. He's ^four. | BRG() | milo@-0.4,-2.4 y1.12 happy walk | at 0,1.8,-2.4 4.4 | tick ; chime@Milo
And Milo was on the ^bridge. | = | milo@0,-2.4 y1.12 happy hop | at 0,1.9,-2.4 3.0 | sting@bridge
I've never seen anybody run that ^fast. | rue() | zoe@-1.8 >1.8,0 scared run | at 0,1.2,0 4.6 | thud ; thud ; heartbeat@fast
Four thirteen. The wood was ^cracking. | BRG() | milo@0,-2.4 y1.12 scared | at 0,1.7,-2.4 3.0 | tick ; creak@cracking ; shake@cracking
Four fourteen. "Milo! Don't ^move!" | BRG() | zoe@-2.9,-2.4 y1.0 scared reach r60 * ; milo@0,-2.4 y1.12 cry | at -1.2,1.7,-2.4 4.6 | tick ; heartbeat@move
Four ^fifteen. | place(hour=4, minute=15) | | HORL | bell@fifteen ; sting
The bridge ^broke. | BRG(broken=1) | | at 0,1.0,-2.0 5.0 | thud@broke ; shake@broke ; dust@broke
Zoe caught his hand. And I caught ^hers. | BRG(broken=1) | milo@-0.55,-2.0 y.42 cry r-60 reach ; zoe@-1.6,-2.4 y1.12 scared r60 reach ; moi@-2.6,-2.4 y1.0 determined r60 reach | at -1.4,1.75,-2.2 4.9 | thud@caught ; heartbeat ; thud@hers
But I'm ^ten. I couldn't pull two people. | BRG(broken=1) | moi@-2.6,-2.4 y1.0 cry | cl 1.1 | heartbeat@ten ; heartbeat
My fingers were ^slipping. | BRG(broken=1) | moi@-2.6,-2.4 y1.0 scared | cl .9 | heartbeat ; sting@slipping
And then, somebody grabbed my ^hood. | BRG(broken=1) | moi@-2.6,-2.4 y1.0 surprised ; boulanger@-3.5,-2.4 y1.0 determined r60 reach | at -3.0,2.25,-2.4 4.4 | thud@hood
It was the ^baker. And behind him, Grandma Rose. And behind her, everybody. | BRG(broken=1) | boulanger@-3.0,-2.4 y1.0 determined r50 reach ; mamie@-3.9,-2.4 y1.0 determined r50 reach ; papi@-4.8,-2.4 y1.0 determined r50 reach ; prof@-5.7,-2.4 y1.0 determined r50 reach ; k1@-6.5,-2.4 y1.0 determined r50 reach | at -4.6,2.1,-2.4 5.8 | chime@baker ; thud ; chime@everybody
One long chain. The whole town. They ^pulled. | = | boulanger@-3.0,-2.4 y1.0 angry r50 reach ; mamie@-3.9,-2.4 y1.0 angry r50 reach ; papi@-4.8,-2.4 y1.0 angry r50 reach ; prof@-5.7,-2.4 y1.0 angry r50 reach | at -4.2,2.15,-2.4 5.2 | heartbeat@chain ; thud@pulled ; shake@pulled
"^Follow him." | PL(["FOLLOW HIM."], size=0.3) | | at 0,1.45,-1 2.4 | chime@Follow
They weren't an army. They were the ^rope. | champ() | milo@0,-0.4 happy ; zoe@-.6,-0.4 cry hug ; boulanger@-1.4,-0.7 happy ; mamie@.8,-0.7 happy ; moi@1.5,-0.4 happy | at 0,1.35,-0.5 5.4 | chime ; hearts@rope ; confetti@rope
''', '''
That night, all the letters in town went ^blank. | PL(["", "", ""]) | | at 0,1.45,-1 2.6 | magic@blank
All of them. Except ^one. | rue(*env(0, 1.0, 0.42, .8, c="#e8d8a0"))/GOLDEN | moi surprised | up | tick ; ding@one
"Good job. That was the easy ^part." | PL(["Good job.", "", "That was the", "easy part."], c="#ecdca8") | | at 0,1.45,-1 2.7 | chime ; heartbeat@part
"Now come ^down here. I need to talk to you." | PL(["Now come down", "here.", "", "P.S. Mailbox."], c="#ecdca8") | | at 0,1.45,-1 2.7 | heartbeat@down ; sting@talk
On the town square, there's an old mailbox. Nobody uses it. It's been rusty for a hundred ^years. | MBOX(night=True)/NIGHT | | at 0,1.4,-0.9 4.0 | tick ; creak@rusty
I put my hand on ^it. | MBOX(night=True)/NIGHT | moi@-1.0,0.2 worried reach r110 ; zoe@1.0,0.2 worried r-20 | two 1.15 | tick ; heartbeat@it
And the whole front ^opened. | MBOX(night=True, open=1)/NIGHT | | at 0,1.3,-0.7 3.4 | creak@opened ; magic
There were no letters inside. There were ^stairs. | STEP()/INDOOR_WARM | | at 0,1.6,-3.0 4.2 | heartbeat ; sting@stairs
"Remember what your letter said," I whispered. "Don't trust ^anyone." | STEP()/INDOOR_WARM | moi@-.4 scared * ; zoe@.4 worried | two | heartbeat ; heartbeat@anyone
"I don't," said Zoe. And she went down ^first. | STEP()/INDOOR_WARM | zoe determined | up | tick ; thud@first
At the bottom, there was a ^huge room. | ROOM(desk=False, n=90) | moi@-.5,-1.6 amazed ; zoe@.5,-1.6 amazed | full 1.35 | magic@huge
Thousands of letters were hanging from the ^ceiling. | ROOM(desk=False, n=90) | | at 0,3.1,-3.0 4.0 | chime ; magic@ceiling
There was a table. A lamp. A pen. And somebody was ^writing. | ROOM() | vf@0,-2.9 r180 idle | full | tick ; tick@lamp ; tick@pen ; heartbeat@writing
He was wearing a blue hoodie. It was ^mine. But bigger. | ROOM() | vf@0,-2.9 r180 idle | up | heartbeat ; sting@mine ; heartbeat@bigger
"You're two minutes ^late," he said. | ROOM() | vf@0,-2.9 r180 * | cl | sting ; tick@late
And he turned ^around. | ROOM() | vf smile | up | heartbeat ; sting@around ; flash@around
He was about seventy. He had a big white beard. And my ^nose. | ROOM() | vf smile | cl | chime ; ding@beard ; boing@nose
"Hello, Finn," said the old man. "I'm ^you." | ROOM() | vf love * | cl .9 | chime ; heartbeat@you
Zoe looked at him. Then at me. "Wow," she said. "You're going to need a ^comb." | ROOM(desk=False) | zoe@.0,-2.0 smug * | cl | tick ; tick@me ; boing@comb
''', '''
He'd been down there for sixty ^years. | ROOM() | vf bored | up | tick ; heartbeat@sixty
Every night, he writes a letter to the past. And something bad doesn't ^happen. | ROOM(*env(0, 0.98, -1.75, .8)) | vf smile bow | up | tick ; magic@past ; chime@happen
The fire at the bakery. Fixed. The big flood. ^Fixed. | PL(["FIRE.  Fixed.", "FLOOD.  Fixed.", "MILO.  Fixed."]) | | at 0,1.45,-1 2.6 | thud@Fixed ; thud@big ; thud
"That's ^amazing!" I said. | ROOM(desk=False) | moi@0,-2.0 amazed cheer * | up | chime@amazing
"It is," he said. "But every time I fix a day, I ^lose one." | ROOM() | vf sad * | cl | heartbeat ; sting@lose
"I don't remember my dog. I don't remember the ^sea." | ROOM() | vf sad * | cl .92 | heartbeat@dog ; heartbeat@sea
He looked at Zoe for a long time. "I'm sorry," he said. "What's your ^name, young lady?" | ROOM() | vf confused * | cl | heartbeat ; sting@name
Zoe stopped ^smiling. | ROOM(desk=False) | zoe@0,-2.0 shocked | cl | heartbeat@smiling
"I'm too old, Finn. My hands shake. I need somebody to take the ^chair." | ROOM() | vf sad reach * | up | tick ; heartbeat@chair
He held out the ^pen. "Will you help me?" | PEN() | | at 0,1.35,-1 2.0 | magic@pen ; heartbeat@help
I was going to say yes. Of course I was. He was ^me. | ROOM(desk=False) | moi@0,-2.0 worried reach | cl 1.1 | heartbeat ; heartbeat@me
"^NO!" | ROOM(desk=False) | zoe@0,-2.0 angry * | cl .85 | sting@NO ; shake@NO
Zoe was holding her letter. The ^stupid one. Her hands were shaking. | ROOM(*env(0, 1.0, -1.55, .7), desk=False) | zoe@0,-2.0 cry | up | tick ; heartbeat@stupid
"When he asks you for help, say ^no." | PL(["When he asks", "you for help,", "SAY NO."], c="#f4dce4") | | at 0,1.45,-1 2.6 | heartbeat ; sting@no
"I thought 'he' was ^you," she told me. "I thought I had to stop being your friend." | ROOM(desk=False) | zoe@0,-2.0 cry * | cl | heartbeat@you ; heartbeat@friend
The old man was staring at the ^paper. | ROOM() | vf shocked | cl | heartbeat ; tick@paper
"That's not my handwriting," he ^whispered. | ROOM() | vf scared * | cl .9 | sting@not
"No," said Zoe. "It's ^mine." | ROOM(desk=False) | zoe@0,-2.0 determined * | cl .9 | sting@mine ; shake@mine
''', '''
Somewhere in the future, an old Zoe was writing letters, ^too. | PL(["ZOE"], size=0.4, c="#f4dce4") | | at 0,1.45,-1 2.4 | magic ; chime@too
The old man looked up. At the ^highest letter in the room. A yellow one. | ROOM(*env(0, 3.25, -1.5, 0.9, c="#ffd23a", g=0.5), desk=False, n=40) | | at 0,3.35,-1.5 2.9 | heartbeat ; magic@highest
"That one came forty years ago," he said. "I was too scared to ^open it." | ROOM() | vf scared * | cl | heartbeat ; heartbeat@open
"You fix the ^whole world," said Zoe. "And you're scared of a letter?" | ROOM(desk=False) | zoe@0,-2.0 confused * hands_hips | up | tick ; boing@letter
I climbed on the table. I opened ^it. | ROOM(*env(0, 2.1, -1.9, .9, c="#ffd23a", g=0.4)) | moi@0,-1.95 y.94 determined reach | at 0,2.0,-1.9 3.4 | thud ; creak@opened
"Dear Finn. I'm at the ^bridge. I come here every Thursday." | PL(["Dear Finn,", "I'm at the bridge.", "I come here", "every Thursday."], c="#fce8a0") | | at 0,1.45,-1 2.8 | chime ; heartbeat@bridge
"You fixed everything. ^Except us." | PL(["You fixed", "everything.", "", "Except us."], c="#fce8a0") | | at 0,1.45,-1 2.7 | heartbeat ; sting@Except
"Please stop writing. Come ^outside." | PL(["Please stop", "writing.", "", "Come outside."], c="#fce8a0") | | at 0,1.45,-1 2.7 | heartbeat ; chime@outside
He didn't say ^anything. He just took off his glasses. | ROOM() | vf cry | cl | heartbeat ; tick@glasses

And that's when all the letters started to ^shake. | ROOM(n=90) | | at 0,2.8,-2.6 4.2 | thud ; shake@shake
"The chair can't stay ^empty," he said. "If nobody writes, everything I fixed comes back." | ROOM() | vf scared * | up | sting@empty ; heartbeat@back
The flood. The fire. The ^bridge. | BRG(broken=1)/OVERCAST | | at 0,1.0,-2.0 5.0 | thud@flood ; thud@fire ; sting@bridge
So I ^sat down. | ROOM() | moi@0,-2.6 y.25 determined | up | thud@sat ; heartbeat
The pen jumped into my hand. It was ^cold. And it started to pull. | PEN(glow(0, -1.4, 1.6, 1.6, 0.02, 0.6, "#2a5ab8", 0.4)) | | at 0,1.35,-1 1.9 | magic@jumped ; heartbeat@cold ; shake@pull
I forgot my birthday. I forgot the ^smell of my house. | ROOM() | moi@0,-2.6 y.25 confused | cl | heartbeat@birthday ; heartbeat@smell ; flash@forgot
Somebody was shouting my name. A girl. With ^pigtails. | ROOM(desk=False) | zoe@0,-2.0 shocked cheer * | up | heartbeat ; heartbeat@girl
Who was ^she? | ROOM() | moi@0,-2.6 y.25 sad | cl .85 | sting@she
"One sentence!" shouted the old man. "Write ^one sentence! And make it a good one!" | ROOM(desk=False) | vf@0,-2.0 determined * point | up | thud ; sting@one ; heartbeat@good
''', '''
I ^wrote it. | PEN(glow(0, -1.4, 1.6, 1.6, 0.02, 0.6, "#ffc84a", 0.5)) | | at 0,1.35,-1 2.0 | tick ; magic@wrote
"From now on, everybody writes their ^own letter." | PL(["From now on,", "everybody writes", "THEIR OWN", "letter."]) | | at 0,1.45,-1 2.8 | chime ; ding@own
The pen ^broke. | CL(B(-0.3, -1.0, 0.09, 0.45, 0.09, 0.9, "#1a1a2a", rz=-60), B(0.3, -1.0, 0.09, 0.45, 0.09, 1.1, "#1a1a2a", rz=20), B(0.35, -1.0, 0.2, 0.35, 0.05, 1.35, TURQ, rz=20)) | | at 0,1.35,-1 2.0 | sting@broke ; shake@broke ; flash@broke
And all the letters came down. Slowly. Like ^snow. | FALL() | moi@-.9,-1.2 amazed ; zoe@0,-1.2 amazed ; vf@1.0,-1.2 amazed | two 1.25 | magic ; snow@snow ; chime@snow
"^Zoe," I said. "Your name is Zoe." | FALL(desk=False) | moi@0,-2.0 cry * | cl | chime@Zoe ; hearts@Zoe
She punched me in the arm. And then she ^hugged me. | FALL(desk=False) | zoe@-.3,-2.0 cry hug r30 ; moi@.4,-2.0 happy hug r-30 | two | thud@punched ; hearts@hugged
Behind the chair, there was a little ^door. It opened. | EXIT() | vf@0,-2.6 r180 idle | full | creak@door ; chime@opened
And on the other side, it was his time. It was Thursday. And there was a ^bridge. | BRG()/GOLDEN | vz@0.2,-2.4 y1.12 smile | at 0,1.9,-2.4 5.2 | chime ; heartbeat@Thursday ; magic@bridge
An old lady with a yellow star was sitting ^there. She looked at him. | BRG()/GOLDEN | vz@0,-2.4 y1.12 amazed | cl 1.1 | heartbeat@there
"You're ^late," she said. | BRG()/GOLDEN | vz@0,-2.4 y1.12 smile * | cl | tick@late
"Sixty years," he said. "I got ^stuck at work." | BRG()/GOLDEN | vz@-.5,-2.4 y1.12 laugh r15 ; vf@.5,-2.4 y1.12 cry r-15 * | two 1.1 | chime ; boing@stuck ; hearts@work

The next morning, everybody in town woke up with a ^blank page. And a pencil. | rue(P("stall", 0, -2.0), B(-0.3, 0.45, 0.4, 0.5, 0.03, 1.0, "#ffffff")) | boulanger@-.9 confused ; mamie@0 amazed ; prof@.9 think | two | tick ; ding@blank
The baker wrote for three ^hours. He sent it to himself. It says: "Call your brother." | SHOP() | boulanger love bow | up | tick ; chime@brother ; hearts@brother
There was a storm that week. Nobody had been ^warned. | rue()/OVERCAST | mamie worried | up | rain ; thud@storm ; heartbeat@warned
But the baker knocked on Grandma Rose's door. "How did you ^know?" she asked. | rue(P("door", 0, -2.4))/OVERCAST | boulanger@-.5 smile r15 ; mamie@.5 surprised r-15 * | two | rain ; thud@knocked
"I didn't," he said. "I just ^came." | rue()/OVERCAST | boulanger smile * | cl | rain ; chime@came ; hearts@came
I wrote mine last night. Three words. "Dear me: ^surprise me." | PL(["Dear me,", "", "SURPRISE ME."]) | | at 0,1.45,-1 2.6 | tick ; ding@surprise
And then, at midnight, the slot ^moved. | SLOT(*env(0, 1.18, -3.85, 0.9, c="#2a2230", seal="#d8b040")) | | at 0,1.4,-4 2.6 | bell@midnight ; creak@moved
It wasn't my handwriting. It wasn't ^Zoe's. | SLOT() | moi@0,-2.4 worried h=letter | cl 1.1 | heartbeat ; heartbeat@Zoe's
"Thank you for leaving the chair ^empty." It was signed: the mayor. | PL(["Thank you for", "leaving the chair", "EMPTY.", "- The Mayor"], c="#2a2230", ink="#f0d8a0", bg="#140f1a") | | at 0,1.45,-1 2.8 | heartbeat ; sting@empty ; thud@mayor
What would you ^write to yourself? Tell me in the comments. And subscribe. Before he writes to you. | ROOM() | maire@0,-2.9 smug bow | up | sting ; "DEAR ME..."@write ; heartbeat@Before
''']
run = chapters("letters", CH, "In this town, you get a letter from the future 💌 | Full Story")
