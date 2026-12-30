import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#f2c79b", "shirt": "#e8503a", "shirt_detail": "scarf", "shirt2": "#ffe08a", "pants": "#3a4a6a", "shoes": "#7a4a2a", "hair": {"style": "ponytail", "color": "#5a3018"}, "hat": {"type": "beanie", "color": "#ffd84a"}}, ("#5a3018", "bob", "#5a9a8a"),
     otis={"skin": "#7a4a2c", "shirt": "#3aa85a", "shirt_detail": "hoodie", "pants": "#4a3a6a", "shoes": "#f4f4f4", "hair": {"style": "curly", "color": "#1a120e"}, "kid": True, "glasses": True},
     teddy={"skin": "#f0d0b0", "shirt": "#4a78c8", "shirt_detail": "buttons", "shirt2": "#f4f4f4", "pants": "#6a5238", "shoes": "#5a3a22", "hair": {"style": "short", "color": "#c87a3a"}, "hat": {"type": "beanie", "color": "#c8323a"}, "kid": True, "freckles": True},
     fils={"skin": "#f0d0b0", "shirt": "#6a4a8a", "pants": "#4a3a2a", "hair": {"style": "messy", "color": "#4a3018"}, "kid": True, "scale": .8})
ST = "#9ba0ac"; ST2 = "#878c98"
def stone(n, src, **k):
    d = dict(CAST[src]); d.update(skin=ST, shirt=ST2, shirt2=ST, pants=ST2, shoes=ST2, hands=ST); d["hair"] = dict(d.get("hair", {}), color=ST2, color2=ST2)
    for a in ("beard", "mustache", "dress", "scarf", "cape"):
        if d.get(a): d[a] = ST2
    if d.get("hat"): d["hat"] = {"type": d["hat"]["type"], "color": ST2}
    d.pop("freckles", 0); d.update(k); CAST[n] = d
stone("fond", "maire"); stone("steddy", "teddy"); stone("sfils", "fils"); stone("general", "papi", hat={"type": "helmet", "color": ST2}); stone("dame", "mamie", hat={"type": "crown", "color": ST2}); stone("smoi", "moi"); stone("skid", "otis"); stone("scuis", "boulanger"); stone("sprof", "prof")
CAST["gmoi"] = dict(CAST["moi"], hands=ST); CAST["gmoi2"] = dict(CAST["moi"], hands=ST, pants=ST2, shoes=ST2)
SNO = "#eef2fb"
GR = lambda: [B(0, 0, 26, 0.04, 26, 0, SNO)]
def heaps(n=9, seed=2, z0=-1.8, z1=-0.8): r = random.Random(seed); return [B(r.uniform(-4, 4), r.uniform(z0, z1), r.uniform(.5, 1.2), r.uniform(.08, .22), r.uniform(.4, .8), 0, "#ffffff") for _ in range(n)]
def SR(*p, **k): return rue(*GR(), *heaps(), *p, **k)          # the street under the snow, by day
def SN(*p, **k): return nrue(*GR(), *heaps(), *p, **k)         # by night
def SP(*p, **k): return place(*GR(), *p, **k)
def SPN(*p, **k): return nplace(*GR(), *p, **k)
def SOC(x, z, t=None, w=1.2, h=0.6): return [B(x, z, w, h, 1.0, 0, "#7a7f8a"), B(x, z, w + 0.16, 0.1, 1.12, 0, "#6a6f7a"), B(x, z, w + 0.12, 0.08, 1.08, h - 0.08, "#8a8f9a")] + ([B(x, z + 0.51, w * 0.8, h * 0.5, 0.03, h * 0.24, "#c8a850"), TXT(t, x, z + 0.55, h * 0.49, w * 0.74, h * 0.3, "#2a2a34")] if t else [])
def PLATE(*ls, c="#c8a850", ink="#2a2a34", size=0.24): n = len(ls); return CL(B(0, -1.1, 3.4, 2.4, 0.1, 0.25, "#7a7f8a"), B(0, -1.0, 2.2, 0.5 + 0.34 * n, 0.05, 1.45 - (0.5 + 0.34 * n) / 2, c), *[TXT(t, 0, -0.95, 1.45 + 0.17 * (n - 1) - 0.34 * i, 1.95, size, ink) for i, t in enumerate(ls) if t], *[B(s * 1.0, -0.96, 0.08, 0.08, 0.04, 1.4, "#8a7030") for s in (-1, 1)])
def KEYH(*p, **k):  # what you see through the keyhole
    a = "#050507"; m = [B(s * 1.35, 0.5, 1.7, 4, 0.05, -0.4, a) for s in (-1, 1)] + [B(0, 0.5, 3, 1.2, 0.05, 2.12, a), B(0, 0.5, 3, 0.9, 0.05, -0.4, a), B(-0.42, 0.51, 0.4, 0.75, 0.05, 0.45, a), B(0.42, 0.51, 0.4, 0.75, 0.05, 0.45, a)]
    return SN(*m, *p, **k)
def ENT(*p, **k): return dict(type="room", style="hall", furnish=False, night=True, wall="#5a4a5a", wall_texture="plaster", floor="#5a3a28", window_x=30, pieces=[P("door", 0, -4.1), B(-2.0, -4.1, 0.9, 1.5, 0.3, 0, "#6a4a30"), B(-2.0, -4.0, 0.6, 0.5, 0.1, 1.8, "#d8c8a0"), *p], **k)
def CAVE(*p, wall=True, **k): # the cellar of our house, an old brick wall
    o = [B(-2.6, -3.9, 1.0, 1.0, 0.8, 0, "#7a5230"), B(2.6, -3.8, 0.9, 1.5, 0.7, 0, "#6a4628"), P("candle", -1.8, -2.8), P("candle", 1.8, -2.8)]
    if wall: o += [B(-0.86 + 0.44 * (i % 5) + (0.22 if (i // 5) % 2 else 0), -4.2, 0.41, 0.26, 0.2, 0.29 * (i // 5), "#a8503a" if i % 3 else "#8a3f2e") for i in range(45)]
    return dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=o + list(p), **k)
def NICHE(*p, **k): return CAVE(B(0, -4.3, 1.9, 2.5, 0.1, 0, "#0a0a10"), *[B(x, -3.9 + 0.2 * (i % 2), 0.4, 0.22, 0.24, 0, "#a8503a", ry=i * 25) for i, x in enumerate((-1.3, -0.9, 1.0, 1.4, 0.7))], *p, wall=False, **k)
def SLED(x, z): return [B(x, z, 1.1, 0.08, 0.7, 0.24, "#a8602a"), B(x, z - 0.26, 1.3, 0.07, 0.08, 0.04, "#c8323a"), B(x, z + 0.26, 1.3, 0.07, 0.08, 0.04, "#c8323a"), B(x - 0.4, z, 0.06, 0.2, 0.6, 0.08, "#7a4420"), B(x + 0.4, z, 0.06, 0.2, 0.6, 0.08, "#7a4420")]
HAND = lambda g=3, *p: CL(B(0, -1.0, 1.0, 0.9, 0.3, 0.6, ST if g > 1 else "#f2c79b"), *[B(-0.36 + 0.24 * i, -1.0, 0.2, 0.62, 0.26, 1.5, ST if i < g else "#f2c79b") for i in range(4)], B(0.66, -1.0, 0.3, 0.4, 0.26, 0.95, ST if g > 3 else "#f2c79b", rz=-30), *p)
LOOKS = {"SR": "OVERCAST", "SN": "NIGHT", "SP": "OVERCAST", "SPN": "NIGHT", "KEYH": "NIGHT", "ENT": "INDOOR_COOL", "CAVE": "INDOOR_WARM", "NICHE": "INDOOR_WARM", "HAND": "INDOOR_COOL", "PLATE": "INDOOR_COOL"}
ZS = {"SR": 0.0, "SN": 0.0, "SP": 0.0, "SPN": 0.0, "KEYH": -1.0, "ENT": -2.0, "CAVE": -2.2, "NICHE": -2.2}
CH = ['''
In this town, the statues ^move when it snows. | SPN(*SOC(0, -1.0)) | fond@0,-1.0 y.6 bored point | at 0,1.9,-1.0 5.0 | snow ; hook "DON'T LOOK" ; creak@move ; thud@snows
Not fast. One step at a time. For as long as the snow is ^falling. | SN() | general@0,-0.6 bored walk | full | snow ; thud ; thud@step ; tick@falling
And when it stops, they stop. Wherever they ^are. | SR() | general@-1.2,0 bored tiptoe ; papi@.9,0 confused shrug | two | snow ; creak@stop ; boing@are
Last winter, we found the lion inside the ^bakery. | SHOP(B(0, -1.5, 1.0, 0.7, 1.4, 0.35, ST), B(0, -0.75, 0.95, 0.95, 0.35, 0.75, ST2), B(0, -0.55, 0.62, 0.62, 0.4, 0.9, ST), B(0, -0.34, 0.2, 0.14, 0.06, 1.12, "#5a5f6a"), B(-0.16, -0.34, 0.08, 0.1, 0.04, 1.32, "#2a2a34"), B(0.16, -0.34, 0.08, 0.1, 0.04, 1.32, "#2a2a34"), *[B(x, z, 0.24, 0.36, 0.24, 0, ST2) for x in (-0.34, 0.34) for z in (-0.95, -2.0)]) | boulanger@1.3,-2.2 scared | at 0.3,1.0,-1.2 4.4 | tick ; sting@lion ; boing@bakery
We found the general in the school ^bathroom. | ECO() | general@0 embarrassed bow | up | thud@general ; boing@bathroom
And the statue of the mayor? He's always at the ^buffet. | SHOP() | maire proud * | up | tick ; boing@buffet
There's only one rule. When it snows, you close your curtains. And you never ^look. | LIT(P("window", 0, -4.2)) | moi@0,-2.0 r180 reach | full | snow ; click@curtains ; sting@look
"Will they hurt us?" I asked my ^grandpa. | KI() | moi@.45 worried * r-15 ; papi@-.45 bored r15 | two | heartbeat@hurt
"No," he said. "But if you look at them, they have to stop. And they ^hate that." | KI() | papi worried * | cl | heartbeat@stop ; sting@hate

My name is Wren. And there's one statue that everybody ^knows. | SR() | moi@0,0 smile | up | snow ; tick@Wren ; heartbeat@knows
The Founder. He built this town. Big hat. Long coat. And a finger, always ^pointing. | SP(*SOC(0, -1.0, "THE FOUNDER"))/DAY_SUN | fond@0,-1.0 y.6 bored point r-10 | at 0,1.8,-1.0 4.4 | thud@Founder ; tick@hat ; sting@pointing
In a hundred and fifty years, he's walked around the square four ^times. | SPN() | fond@-1.6 >1.6,0 bored walk | at 0,1.4,0 5.0 | snow ; thud ; thud@walked ; thud@times
"He's looking for something," says the ^baker. | SHOP() | boulanger think * | cl | tick ; heartbeat@something
"He's bored," says Grandma ^Rose. | KI() | mamie bored * shrug | cl | boing@bored
I always thought he was ^funny. | SR() | moi@0 laugh | cl | snow ; chime@funny
Until this ^morning. | SR() | moi@0 worried | cl .9 | snow ; heartbeat@morning
It snowed all night. And his pedestal was ^empty. | SP(*SOC(0, -1.0, "THE FOUNDER")) | | at 0,0.7,-1.0 3.4 | snow ; heartbeat ; sting@empty
He was in my street. In front of my ^house. | SR() | fond@0,-0.5 bored point | full | snow ; thud@street ; sting@house
And his finger was pointing at my ^window. | SR() | fond@0,-0.5 bored point | cl | heartbeat ; sting@window ; shake@window
''', '''
Mom closed all the shutters. "Don't go near the ^door," she said. | ENT() | maman scared * | up | thud@shutters ; click@door
Grandpa didn't touch his ^soup. He was looking at his hands. | KIN() | papi sad bow | up | tick ; heartbeat@hands
"When I was your age," he said, "I had a best friend. ^Teddy." | KIN() | papi sad * | cl | heartbeat@friend ; chime@Teddy
"Red hat. Big ears. The loudest ^laugh in town." | SR()/GOLDEN | teddy laugh laugh | up | snow ; boing@laugh
"One night, it snowed. And the Founder walked to ^his house." | SN() | fond@-1.2 >0.6,-0.4 bored walk | at 0,1.4,0 4.8 | snow ; thud ; thud@walked ; sting@his
"In the morning, Teddy was ^gone." | SR() | papi sad * | cl | snow ; heartbeat ; sting@gone
"And on the square, there was a new statue. A little ^boy." | SP(*SOC(0, -1.0)) | steddy@0,-1.0 y.6 surprised | at 0,1.6,-1.0 4.0 | snow ; thud@statue ; sting@boy
I know that statue. I pass it every ^day. | SR() | moi@0 shocked | cl | snow ; heartbeat ; heartbeat@day
"And you never went to ^see him?" I asked. | KIN() | moi sad * | cl | tick
"Every Sunday," said Grandpa. "But I never ^dared to look at him." | KIN() | papi cry * | cl .9 | heartbeat@Sunday ; heartbeat@dared

That night, the snow came ^back. | SN() | | at 0,1.6,-1 5.6 | snow ; heartbeat@back
I was in bed. Curtains ^closed. And I heard it. | LIT() | moi@0,-2.7 y.55 scared lie | bed | tick@closed ; heartbeat ; creak@heard
Stone, on the ^road. Scrape. Step. Scrape. Step. | SN(*[B(-1.0 + 0.6 * i, 0.4 + 0.24 * (i % 2), 0.3, 0.02, 0.5, 0.04, "#c0c8dc") for i in range(5)]) | | at 0,0.5,0.4 3.4 | snow ; creak@Scrape ; thud@Step ; creak
I put my blanket over my head. I counted. A hundred and ^twelve steps. | LIT(B(0, -2.4, 1.5, 0.6, 1.4, 0.55, "#3a6ad0")) | | at 0,0.9,-2.4 3.2 | thud ; thud@counted ; heartbeat@twelve
Then, ^nothing. | LIT() | moi@0,-2.4 y.42 scared sit | cl 1.1 | heartbeat
And then, three ^knocks. | ENT() | | at 0,1.4,-4 3.4 | thud ; thud ; thud@knocks
Everybody was asleep. I went ^down. I put my eye to the keyhole. | ENT() | moi@0,-2.8 r180 tiptoe | full .95 | creak@down ; heartbeat@keyhole
He was right ^there. With snow on his shoulders. | KEYH() | fond@0,-1.2 bored | at 0,1.4,-1.2 3.6 | sting@there ; snow
There was something carved on his chest. ^Fresh. Four letters. | KEYH() | fond@0,-1.2 bored | at 0,1.3,-1.2 2.6 | heartbeat@carved ; heartbeat@Four
"^WREN." | PLATE("WREN", c="#8a8f9c", ink="#22242c", size=0.5) | | at 0,1.45,-1 2.4 | thud ; sting@WREN ; shake@WREN
''', '''
Everybody knows what you do when a statue knocks. You ^hide. | ENT() | maman scared | up | thud@knocks ; heartbeat@hide
But I kept thinking about ^Teddy. | ENT() | moi sad | cl | heartbeat@Teddy
So I ^opened the door. | ENT(glow(0, -4.0, 1.0, 2.2, 0.05, 0, "#a8c0f0", 0.6)) | moi@0,-2.8 determined | up | creak@opened ; sting
He didn't move. Not even a ^finger. | SN() | fond@0,-0.4 bored point | cl | snow ; heartbeat@finger
And then I got it. When you look at them, they ^can't. | SN() | moi@0 amazed | cl | snow ; ding@can't
So I closed my ^eyes. | SN() | moi@0 sleepy | cl .9 | snow ; heartbeat@eyes
Scrape. Step. I ^opened them. | SN() | fond@0,0.2 bored | cl .85 | creak ; thud@Step ; sting@opened
He'd turned around. And his finger was pointing the ^other way. At the square. | SN() | fond@0,0 r180 bored point | up | snow ; heartbeat@finger ; sting@square
He didn't want to take me. He wanted to ^show me something. | SN() | moi@0 surprised | cl | snow ; chime@show

You can't follow a statue if you ^look at it. That's a problem. So I called Otis. | SN() | moi@0 worried phone | up | snow ; tick@problem ; bell@Otis
"It's three in the morning," said ^Otis. | LIT() | otis@0,-2.4 y.42 sleepy sit phone * | up | tick ; boing@Otis
"I need somebody to hold my hand while I walk with my eyes ^closed." | SN() | moi@0 smile phone * | cl | snow ; tick@closed
He thought about it. "I'll bring ^cookies," he said. | LIT() | otis@0,-2.4 y.42 smile sit * | cl | ding@cookies
Eyes closed. Step. Step. Eyes open. We were at the ^corner. | SN() | moi@-.5 sleepy walk ; otis@.5 sleepy walk ; fond@0,-1.6 bored | two 1.15 | snow ; thud ; thud ; sting@corner
Eyes closed. Step. Step. Otis walked into a ^mailbox. | SN(B(0.95, 0.2, 0.5, 1.2, 0.5, 0, "#c8323a"), B(0.95, 0.46, 0.34, 0.06, 0.03, 0.85, "#1a1a20")) | otis@.35,0.2 surprised r70 ; moi@-.7,0 sleepy | two | snow ; thud ; thud@mailbox ; boing@mailbox
Eyes ^open. We were on the square. | SPN() | moi@-.4 amazed ; otis@.4 amazed | two | snow ; heartbeat ; sting@square
And they were all there. The general. The lady with the crown. The ^cook. | SPN() | general@-1.1,-0.5 bored ; dame@0,-0.7 bored ; scuis@1.1,-0.5 bored | two 1.1 | snow ; thud@general ; thud@crown ; thud@cook
Every statue in town. In a circle. Around the little ^boy. | SPN(*SOC(0, -1.0)) | steddy@0,-1.0 y.6 surprised ; general@-1.7,-1.2 bored r40 ; dame@1.7,-1.2 bored r-40 | at 0,1.6,-1.0 4.8 | snow ; heartbeat ; sting@boy
They weren't ^guarding him. They were waiting for somebody to come. | SPN(*SOC(0, -1.0)) | steddy@0,-1.0 y.6 sad | at 0,2.0,-1.0 2.8 | snow ; heartbeat@guarding ; chime@come
''', '''
I ran to wake up ^Grandpa. | SN() | moi@-1.6 >1.6,0 determined run | at 0,1.2,0 4.6 | snow ; thud ; thud@Grandpa
He came in his slippers. In the ^snow. He didn't even take his coat. | SN() | papi@-1.0 >1.0,0 worried walk | at 0,1.4,0 4.6 | snow ; tick@slippers ; heartbeat@coat
He stopped in front of the little stone boy. And for the first time in sixty years, he ^looked up. | SPN(*SOC(0.7, -1.0)) | steddy@.7,-1.0 y.6 sad ; papi@-.6,-0.6 cry r60 | at 0,1.6,-0.9 4.4 | snow ; heartbeat ; heartbeat@looked
"I'm sorry, Teddy," he said. "I got ^old. And I didn't know how to tell you." | SPN() | papi cry * | cl | snow ; heartbeat@Teddy ; heartbeat@old
A tear fell on the ^stone. | SPN() | steddy@0,0 sad | cl | snow ; ding@tear ; bubbles@stone
And the stone went ^crack. | SPN(*[B(0.02 + (0.07 if i % 2 else -0.05), 0.3, 0.05, 0.2, 0.03, 0.5 + 0.17 * i, "#1a1a22", rz=25 if i % 2 else -25) for i in range(8)]) | steddy@0,0 surprised | cl 1.2 | creak ; thud@crack ; shake@crack ; dust@crack
There was a real boy under there. Red hat. Big ears. ^Ten years old. | SPN() | teddy@0,0 amazed | up | flash ; chime@real ; pop@hat ; ding@Ten
He looked at my grandpa for a long time. "^Walter?" he said. "What happened to your hair?" | SPN() | teddy@-.45 confused * r20 ; papi@.45 cry laugh r-20 | two | tick ; heartbeat@Walter ; boing@hair
I've never seen Grandpa laugh like ^that. | SPN() | papi laugh laugh | cl | chime@laugh ; hearts@that

We took him home. He ate eleven ^pancakes. | KIN(*[B(0.62, -1.8, 0.5, 0.06, 0.45, 0.94 + 0.07 * i, "#d89a4a" if i % 2 else "#e8b060") for i in range(8)]) | teddy happy eat | up | pop ; boing@pancakes
"What's it like, being a ^statue?" asked Otis. | KIN() | otis amazed * | cl | tick@statue
"Boring," said Teddy. "And ^loud. You hear everything." | KIN() | teddy bored * | cl | boing@Boring ; tick@loud
He looked at Grandpa. "You came every Sunday. You smell like ^soap." | KIN() | teddy love * | cl .9 | heartbeat@Sunday ; hearts@soap
We laughed. We all cried a little bit, ^too. | KIN() | moi@-.9 laugh laugh ; teddy@0 laugh laugh ; papi@.9 cry laugh | two | chime ; hearts@too
Then Teddy looked out the window. He saw his pedestal. It was ^empty. | KIN(P("window", 1.6, -4.2)) | teddy worried | up | tick ; heartbeat@pedestal ; sting@empty
And he stopped ^laughing. | KIN() | teddy shocked | cl .9 | thud@laughing
"A pedestal never stays empty," he said. "It's already picked ^somebody." | KIN() | teddy scared * | cl .85 | heartbeat ; sting@somebody
I wanted to ask who. But my fingers were ^cold. | KIN() | moi worried | cl | heartbeat@who ; sting@cold
I looked at my hand. It was ^grey. | HAND(3) | | at 0.1,1.5,-1 3.2 | heartbeat ; sting@grey ; shake@grey
''', '''
First my fingers. Then my hand. Then my ^whole arm. | HAND(4) | | at 0.1,1.5,-1 3.0 | creak@fingers ; creak@hand ; sting@whole
"How long do I ^have?" I asked. | KIN() | gmoi scared * | cl | heartbeat
"Until the snow stops," said Teddy. "What's stone when it stops, stays ^stone." | KIN() | teddy sad * | cl | heartbeat@stops ; sting@stays
On the radio, they said it would stop at ^dawn. | KIN(B(0, -1.8, 0.8, 0.5, 0.3, 0.94, "#8a4a2a"), B(-0.18, -1.63, 0.3, 0.3, 0.03, 1.04, "#3a2010"), B(0.22, -1.63, 0.2, 0.2, 0.03, 1.12, "#f0d890")) | | at 0,1.15,-1.8 2.4 | tick ; heartbeat ; sting@dawn
So the whole town woke up. And everybody had an ^idea. | SN(P("window", 0, -2.4, glow="#ffd080")) | boulanger@-1.0 determined ; mamie@0 determined ; maire@1.0 determined | two | snow ; bell ; ding@idea
The baker put me next to the ^oven. I smelled like bread. | SHOP() | gmoi@.4 bored ; boulanger@-.6 worried | two | tick@oven ; boing@bread
My teacher read me a very long ^book. I don't know why. | ECO() | prof smile * h=book | up | tick ; boing@why
Grandma Rose knitted me a sweater. For my ^hand. | KIN(*[B(0.55, -1.6, 0.4, 0.5, 0.4, 0.95, "#e85a9a"), B(0.55, -1.38, 0.4, 0.08, 0.02, 1.1, "#ffe08a")]) | gmoi confused | up | tick@sweater ; boing@hand
And the mayor hit the pedestal with a ^hammer. | SPN(*SOC(0.5, -0.6), B(0.0, -0.2, 0.08, 0.9, 0.08, 1.0, "#a8703a", rz=-40), B(0.3, -0.2, 0.5, 0.26, 0.26, 1.6, "#5a5f6a", rz=-40)) | maire@-.7,-0.3 angry reach r40 | two 1.1 | snow ; thud@hammer ; shake@hammer
The hammer broke. The pedestal ^didn't. | SPN(*SOC(0.5, -0.6)) | maire@-.7,-0.3 sad | two 1.1 | snow ; creak@broke ; boing@didn't
Four in the morning. I couldn't feel my ^knees. | KIN() | gmoi2 scared | up | bell ; heartbeat@knees
And out in the street, I could still hear ^him. | KIN() | gmoi2 worried | cl | heartbeat ; creak@hear
Scrape. ^Step. Scrape. Step. | SN() | fond@-1.4 >0.6,0 bored walk | at 0,1.4,0 4.6 | snow ; creak ; thud ; creak ; thud
The Founder was coming back. With his finger ^out. | SN() | fond@0 bored point | cl | snow ; thud@back ; sting@out
"Why won't he leave her ^alone?" shouted Mom. | ENT() | maman angry * | cl | sting@alone
But Grandpa was looking at the ^finger. For a long time. | ENT() | papi think | cl | heartbeat@finger ; tick
"He's not pointing at Wren," he said. "Look. He's pointing at the ^floor." | ENT() | papi shocked * point | up | heartbeat ; sting@floor ; shake@floor
''', '''
This is the oldest house in town. It was the ^Founder's house. | SN(P("house", 0, -3.4, w=5, d=2)) | | at 0,1.8,-2.6 6.4 | snow ; heartbeat ; ding@Founder's
We ran down to the ^cellar. Well, they ran. They carried me. | CAVE() | papi@-.9 determined ; gmoi2@0 bored ; otis@.9 determined | two | thud ; thud@cellar ; boing@carried
There was an old brick wall. "I've never liked that wall," said ^Grandpa. | CAVE() | papi@0 think * | up | tick@brick ; heartbeat@wall
Teddy brushed off the dust. There was a sentence ^behind it. | CAVE() | teddy@0,-3.0 r180 reach | up | dust@dust ; heartbeat@behind
"For my son Wren. Lost in the ^snow. 1874." | PLATE("FOR MY SON WREN", "LOST IN THE SNOW", "1874") | | at 0,1.45,-1 2.7 | thud ; heartbeat ; sting@snow
^Wren. | PLATE("FOR MY SON WREN", "LOST IN THE SNOW", "1874") | | at 0,1.7,-1 1.7 | sting@Wren
It wasn't my name on his chest. It was his little ^boy's. | CAVE() | gmoi2@0 shocked | cl | heartbeat@name ; heartbeat@boy's
A hundred and fifty years ago, they were playing ^hide and seek. | rue(*GR())/GOLDEN | fils@-.5 laugh jump ; maire@.5 laugh | two | chime ; pop@seek
Wren went to hide. And then, it started to ^snow. | rue(*GR(), *heaps())/OVERCAST | fils@-1.2 >1.2,0 laugh run | at 0,1.2,0 4.4 | snow ; tick@hide ; heartbeat@snow
His father looked for him all night. All winter. He never went back ^inside. | SN() | maire@-1.0 >1.0,0 cry walk | at 0,1.4,0 4.6 | snow ; heartbeat@night ; heartbeat@inside
He looked for so long that he turned to ^stone. And he kept looking. | SN() | fond@0 sad point | cl | snow ; creak ; thud@stone ; heartbeat@kept
"He never wanted to hurt ^anybody," said Teddy. "He just thought he'd found him." | CAVE() | teddy@0 cry * | cl | heartbeat ; chime@found
Otis put his ear on the ^bricks. | CAVE() | otis@0,-3.0 r150 think | up | tick@ear ; heartbeat@bricks
"Guys," he said. "This wall is ^hollow." | CAVE() | otis@0 shocked * | cl | thud ; sting@hollow
Grandpa took the mayor's ^other hammer. | CAVE() | papi@.4 determined ; maire@-.6 proud | two | boing@other
One. Two. ^Three. | CAVE(*[B(-0.3 + 0.3 * i, -3.4 + 0.1 * i, 0.4, 0.24, 0.22, 0.8 + 0.5 * i, "#a8503a", rz=20 * i, ry=30) for i in range(4)]) | | at 0,1.4,-4 3.6 | thud ; thud@Two ; thud@Three ; dust@Three ; shake@Three
Behind the wall, there was a tiny room. And in the tiny room, there was a little stone ^boy. | NICHE() | sfils@0,-3.6 smile | at 0,1.1,-3.6 3.4 | dust ; heartbeat ; sting@boy
He was crouching. He had a finger on his lips. And he was ^smiling. | NICHE() | sfils@0,-3.6 happy think | at 0,1.25,-3.6 2.2 | heartbeat@lips ; chime@smiling
He was still ^hiding. Nobody ever told him the game was over. | NICHE() | sfils@0,-3.6 happy think | at 0,1.3,-3.6 1.7 | sting@hiding ; heartbeat@over
''', '''
We had to bring him to his ^father. Before dawn. | CAVE() | papi@-.5 determined * ; teddy@.5 determined | two | heartbeat@father ; sting@dawn
Six forty. The snow was getting ^thin. | SPN(hour=6, minute=40) | | HORL | snow ; tick ; sting@thin
Teddy found an old sled. They put both of us on ^it. | SN(*SLED(0, 0)) | gmoi2@.25,0 y.3 scared sit ; sfils@-.35,0 y.3 happy ; teddy@-1.4,0 determined r60 | at -0.3,1.0,0 4.4 | snow ; thud@sled ; tick@it
I couldn't turn my ^head anymore. | SN() | smoi@0 scared | cl | snow ; creak@head ; heartbeat
"Faster!" yelled ^Otis. He'd dropped the cookies. That's how serious it was. | SN() | otis@-1.6 >1.6,0 scared run | at 0,1.2,0 4.4 | snow ; thud@Faster ; boing@cookies
The Founder was at the end of the street. He was only ten ^steps away. | SN() | fond@0,-3.0 bored reach | at 0,1.4,-3 4.6 | snow ; heartbeat ; heartbeat@steps
And he wasn't ^moving. | SN() | fond@0,-1.0 bored reach | up | snow ; sting@moving
"Come on!" shouted Teddy. "He's here! Your boy is ^here!" | SN() | teddy@0 cry * wave | up | snow ; heartbeat ; heartbeat@here
^Nothing. | SN() | fond@0,-1.0 bored reach | cl | heartbeat
The whole town was watching from their windows. Everybody was holding their ^breath. | SN(P("window", -1.5, -2.4, glow="#ffd080"), P("window", 1.5, -2.4, glow="#ffd080")) | boulanger@-1.0 scared ; mamie@0 scared ; prof@1.0 scared | two | snow ; heartbeat ; heartbeat@breath
Everybody was ^watching. | SN() | mamie@0 scared | cl .85 | heartbeat ; sting@watching
I couldn't move my arms. I couldn't move my legs. But I could still ^talk. | SN() | smoi@0 determined | cl | snow ; heartbeat@arms ; heartbeat@legs ; ding@talk
"CLOSE YOUR ^EYES!" I screamed. "Everybody! Don't look at him!" | SN() | smoi@0 angry * | cl .85 | sting@CLOSE ; shake@EYES
The baker closed his eyes. Grandma Rose closed her eyes. The mayor closed his ^eyes. | SN() | boulanger@-1.0 sleepy ; mamie@0 sleepy ; maire@1.0 sleepy | two | snow ; click ; click@Rose ; click@mayor
Every eye in ^town. | SPN() | prof@-1.0 sleepy ; otis@0 sleepy ; teddy@1.0 sleepy | two | click@eye ; heartbeat
Everything went ^dark. | VIDE()/DARK | | at 0,1.4,-3 4 | thud@dark
^Scrape. | VIDE()/DARK | | at 0,1.4,-3 3.8 | creak
^Step. | VIDE()/DARK | | at 0,1.4,-3 3.6 | thud
Scrape. ^Step. | VIDE()/DARK | | at 0,1.4,-3 3.4 | creak ; thud@Step
And then, in the dark, a tiny ^voice. | VIDE()/DARK | | at 0,1.4,-3 3.2 | heartbeat ; chime@voice
"You ^found me." | VIDE(glow(0, -3, 0.12, 0.12, 0.05, 1.4, "#ffe0a0", 1.2))/DARK | | at 0,1.4,-3 2.6 | chime@found ; hearts@found
''', '''
When we opened our eyes, the snow had ^stopped. | SR()/MORNING | boulanger@-1.0 amazed ; mamie@0 amazed ; prof@1.0 amazed | two | chime ; heartbeat@stopped
The Founder was on his ^knees. | SR()/MORNING | fond@0,-0.3 y-.55 happy | at 0,1.1,-0.3 3.6 | thud@knees ; heartbeat
And his arms were around his little ^boy. | SR()/MORNING | fond@.42,-0.3 y-.5 happy r-30 ; sfils@-.42,-0.1 happy hug r35 | at 0,1.1,-0.2 3.7 | hearts ; chime@boy
He wasn't pointing at ^anything anymore. | SR()/MORNING | fond@.42,-0.3 y-.5 happy r-30 ; sfils@-.42,-0.1 happy hug r35 | at 0,1.2,-0.2 3.0 | heartbeat ; chime@anything
Something ^warm was running down my face. | SR()/MORNING | moi@0 cry | cl | ding@warm
I could feel my nose. I could feel my hand. I could ^move! | SR()/MORNING | moi@0 happy cheer | up | pop@nose ; pop@hand ; confetti@move ; chime@move
Mom hugged me so hard, I almost missed being ^stone. | SR()/MORNING | maman@-.35 cry hug r25 ; moi@.4 laugh hug r-25 | two | hearts@hugged ; boing@stone

We never put them back on the ^pedestal. | SP(*SOC(0, -1.0, "FOUND")) /DAY_SUN | | at 0,0.6,-1.0 3.0 | tick ; ding@pedestal
They stayed right there. In the middle of our ^street. Cars go around. | SR()/DAY_SUN | fond@.42,-0.3 y-.5 happy r-30 ; sfils@-.42,-0.1 happy hug r35 | at 0,1.2,-0.2 5.0 | tick ; boing@Cars
Teddy goes to school with me now. He's ten. And he's ^seventy. | ECO() | teddy@.45 happy wave ; moi@-.45 laugh | two | chime@school ; boing@seventy
He's really good at history. And very bad at ^computers. | ECO() | teddy confused shrug | up | ding@history ; boing@computers
On Sundays, he plays checkers with my grandpa. They ^cheat. Both of them. | place(P("table", 0, -0.4, w=1.1, d=0.7), B(0, -0.4, 0.6, 0.04, 0.5, 0.9, "#c8323a")) | teddy@-.9,-0.6 smug sit y.2 r40 ; papi@.9,-0.6 smug sit y.2 r-40 | two 1.1 | tick ; boing@cheat ; hearts
And when it snows, the statues don't walk anymore. They ^dance. | SPN() | general@-1.0 happy dance ; dame@0 happy dance ; scuis@1.0 happy dance | two | snow ; chime@dance ; confetti@dance
And now, we're allowed to ^look. | SPN() | moi@-.5 amazed ; otis@.5 amazed | two | snow ; chime@look

But last night, I counted ^them. | SPN() | moi@0 confused point | up | snow ; tick@counted
There are eleven statues in this town. There have always been ^eleven. | SPN() | general@-1.0 bored ; dame@0 bored ; scuis@1.0 bored | two | snow ; tick ; heartbeat@eleven
Last night, there were ^twelve. | SPN() | moi@0 shocked | cl | snow ; sting@twelve
The new one is a kid. He's looking down. He's holding a ^phone. | SPN(*SOC(0, -0.6)) | skid@0,-0.6 y.6 bored phone | at 0,1.7,-0.6 3.8 | snow ; heartbeat@kid ; sting@phone
And on the pedestal, it ^says: | SPN(*SOC(0, -0.6)) | skid@0,-0.6 y.6 bored phone | at 0,0.8,-0.6 3.0 | snow ; heartbeat@says
"He forgot to ^subscribe." | PLATE("HE FORGOT TO", "SUBSCRIBE") | | at 0,1.45,-1 2.5 | thud ; boing@subscribe ; "SUBSCRIBE?"@subscribe
''']
run = chapters("statues", CH, "In this town, the statues move when it snows ❄️ | Full Story")
