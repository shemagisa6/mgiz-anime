import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
from lib_story import pframe
star({"skin": "#e8b88c", "shirt": "#3a8ad8", "shirt_detail": "stripes", "shirt2": "#e8f0fa", "pants": "#3a3f5a", "shoes": "#f4f4f4", "hair": {"style": "swoop", "color": "#4a2a18", "color2": "#6a4028"}}, ("#4a2a18", "long", "#e8a83a"),
     nina={"skin": "#f7dcc0", "shirt": "#4ab87a", "shirt_detail": "heart", "shirt2": "#ffffff", "pants": "#5a4a7a", "shoes": "#f0b030", "hair": {"style": "ponytail", "color": "#c85a2a"}, "kid": True, "freckles": True},
     k1={"skin": "#8a5634", "shirt": "#f0b030", "pants": "#33415c", "hair": {"style": "curly", "color": "#1a1a1a"}, "kid": True},
     gris={"skin": "#a8a8b0", "shirt": "#6a6a74", "shirt_detail": "stripes", "shirt2": "#d8d8e0", "pants": "#3a3a42", "shoes": "#1a1a1e", "hands": "#d8d8e0", "hair": {"style": "short", "color": "#d8d8e0"}, "faceless": True},
     vieuxtv={"skin": "#f0d4c0", "shirt": "#a8c8f0", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#a8c8f0", "hair": {"style": "side", "color": "#e8e8ee"}, "mustache": "#e8e8ee", "glasses": True})
CAST["jas"] = dict(CAST["moi"], shirt="#d8323c", shirt2="#f4d8d8")
CAST["petit"] = dict(CAST["moi"], scale=.62, fscale=.75); CAST["petitj"] = dict(CAST["jas"], scale=.62, fscale=.75)
CAST["roi"] = dict(CAST["moi"], hat={"type": "crown", "color": "#f0c030"})
CAST["mroi"] = dict(CAST["mamie"], hat={"type": "crown", "color": "#f0c030"})
CAST["slip"] = dict(CAST["maire"], pants=CAST["maire"]["skin"], shirt="#f4f4f4", shirt_detail="hearts" if False else "stripes", shirt2="#f0a8c0")
CAST["dino"] = dict(CAST["prof"], skin="#5ab05a", shirt="#4a9a4a", pants="#4a9a4a", hands="#5ab05a", hat={"type": "hood", "color": "#4a9a4a"})
def TV(base, **k):  # what the whole town sees on the screen: the set, inside a TV
    d = dict(base, **k); d["pieces"] = pframe(wood="#1c1c22", mat="#33333c", hw=0.585, hh=0.315) + list(d.get("pieces", [])); return d
def SALON(c="#0a0a0e", g=0.0, *p, **k):  # the living room, the TV in the middle
    scr = glow(0, -3.86, 2.5, 1.45, 0.05, 1.05, c, g) if g else B(0, -3.86, 2.5, 1.45, 0.05, 1.05, c)
    return dict(type="room", style="home", furnish=False, night=k.pop("night", True), wall="#6a5a7a", window_x=30, pieces=[B(0, -4.0, 2.8, 1.8, 0.24, 0.88, "#1c1c22"), scr, B(0, -4.0, 3.2, 0.7, 0.7, 0, "#7a4a28"), B(-0.5, -4.05, 0.04, 0.6, 0.04, 2.66, "#8a8a94", rz=25), B(0.5, -4.05, 0.04, 0.6, 0.04, 2.66, "#8a8a94", rz=-25), B(1.28, -3.85, 0.09, 0.09, 0.05, 0.94, "#d83a3a"), B(2.5, -3.9, 0.5, 0.45, 0.5, 0, "#c86a3a"), B(2.5, -3.9, 0.8, 0.7, 0.6, 0.45, "#4a9a4a"), B(2.6, -3.85, 0.45, 0.45, 0.4, 1.1, "#5ab05a"), B(-2.5, -3.9, 0.08, 1.7, 0.08, 0, "#5a4a3a"), glow(-2.5, -3.9, 0.6, 0.45, 0.6, 1.7, "#ffd890", 0.7), *p], **k)
def STAT(n=170, x=3.4, z=-3.0, y0=0.0, y1=3.4, seed=5, s=0.16): r = random.Random(seed); return [B(round(r.uniform(-x, x) / s) * s, z, s, s, 0.05, round(r.uniform(y0, y1) / s) * s, r.choice(["#f0f0f4", "#9a9aa4", "#4a4a54", "#1a1a20"])) for _ in range(n)]
CLOUDS = sum([[B(x, -4.1, w, 0.5, 0.5, y, "#ffffff"), B(x + 0.15 * w, -4.05, w * 0.55, 0.35, 0.5, y + 0.4, "#ffffff"), B(x - 0.2 * w, -4.05, w * 0.35, 0.25, 0.5, y + 0.45, "#fbeeff")] for x, w, y in ((-2.2, 1.6, 0.0), (0.3, 2.2, -0.1), (2.7, 1.5, 0.0), (-4.4, 1.6, 0.1), (4.8, 1.8, 0.0), (-0.9, 1.0, 1.9))], []) + [glow(x, -4.2, 0.1, 0.1, 0.04, y, "#fff4a0", 1.2) for x, y in ((-2.6, 2.6), (-0.4, 3.0), (0.9, 2.3), (2.6, 2.9), (1.5, 1.5), (-1.7, 1.3), (4.1, 2.5), (-4.4, 2.2))]
def SKY(*p, c="#b89af0", **k):   # inside a dream: a pink and purple nowhere with floating things
    o = [B(-3.4, -4.0, 1.4, 1.0, 0.9, 2.0, "#e8a04a"), B(-3.4, -4.0, 1.7, 0.4, 1.1, 3.0, "#c8503a"), B(3.2, -4.0, 0.9, 1.2, 0.6, 2.2, "#5ab0f0", rz=14), B(2.0, -4.2, 0.5, 0.5, 0.4, 3.2, "#f0d050", rz=30), B(-1.8, -4.2, 0.45, 0.6, 0.3, 3.3, "#f07ab0", rz=-20)]
    return dict(type="room", style="home", furnish=False, wall=c, wall_texture="plaster", floor="#f4c8e8", window_x=30, pieces=o + CLOUDS + list(p), **k)
def BAG(x, z, y=0, L=2.4, h=0.34, **k): return [B(x, z, L, h, h, y, "#d89a4a", **k), *[B(x + L * i * 0.19, z + h / 2, 0.08, h * 0.8, 0.04, y + h * 0.1, "#f4d8a0") for i in (-2, -1, 0, 1, 2)]]
def BENCH(*p, **k): return SKY(P("bench", 0, -2.6), *p, c="#7a6ad0", **k)
def BED2(*p, night=True): return dict(LIT(P("bed", -1.0, -3.0), P("bed", 1.0, -3.0), *p), furnish=False) if False else dict(type="room", style="home", furnish=False, night=night, wall="#7a8ab0", window_x=30, pieces=[P("bed", -1.0, -3.1), P("bed", 1.0, -3.1), *p])
def SIGN(t, x, z, y=1.0, w=1.5, h=0.6): return [B(x, z, w, h, 0.05, y, "#fff8e0"), TXT(t, x, z + 0.04, y + h * 0.52, w * 0.94, h * 0.5, "#d8323c")]
RING = lambda *p: CL(B(0, -1.0, 0.36, 1.3, 0.3, 0.5, "#e8b88c"), B(-0.42, -1.0, 0.34, 1.05, 0.3, 0.5, "#e8b88c"), B(0.42, -1.0, 0.34, 1.05, 0.3, 0.5, "#e8b88c"), B(0, -0.98, 0.42, 0.14, 0.36, 1.0, "#e8c040"), glow(0, -0.78, 0.26, 0.26, 0.14, 0.94, "#ff2a3a", 0.6), *p)
BTN = lambda *p: CL(B(0, -1.05, 3.0, 2.2, 0.1, 0.3, "#24242c"), B(0, -0.98, 0.8, 0.8, 0.08, 1.05, "#3a3a44"), glow(0, -0.9, 0.5, 0.5, 0.12, 1.2, "#ff2a2a", 0.5), TXT("DO NOT PRESS", 0, -0.96, 2.02, 1.5, 0.22, "#f4f4f4"), *p)
LITD = dict(LIT(), night=False)
LOOKS = {"TV": "DREAM", "SALON": "INDOOR_COOL", "SKY": "DREAM", "BENCH": "DREAM", "BED2": "INDOOR_COOL", "RING": "INDOOR_COOL", "BTN": "INDOOR_COOL"}
ZS = {"TV": -2.6, "SALON": -2.0, "SKY": -2.0, "BENCH": -2.3, "BED2": -2.0}
MC = PCAM
CH = ['''
In this town, your dreams are on ^TV. | SALON("#8ab4ff", 1.0) | moi@0,-1.8 r180 idle ; maman@-1.1,-1.8 r180 idle | full 1.1 | hook "EVERYBODY IS WATCHING" ; click ; chime@TV
Every morning, at seven o'clock, the whole town sits down and ^watches. | place(hour=7, minute=0) | | HORL | bell ; tick@whole
On Monday, the baker dreamed that he was dancing with a ^baguette. | TV(SKY(*BAG(0.75, -2.5, 0.5, 0.34, 2.0))) | boulanger@0,-2.6 love dance | MC | pop ; chime@dancing ; hearts@baguette
People clapped for him in the ^street. All day. | rue() | mamie@-1.0 happy cheer ; papi@0 laugh cheer ; k1@1.0 happy cheer | two | confetti ; boing@street
On Tuesday, my teacher dreamed that she was a ^dinosaur. She ate our homework. | TV(SKY(*[B(-1.4 + 0.4 * i, -2.0, 0.34, 0.02, 0.26, 0.0, "#ffffff", ry=i * 20) for i in range(8)], c="#8ad0a0")) | dino@0,-2.6 angry stomp | MC | thud ; shake@dinosaur ; boing@homework
We got it back on Wednesday. With ^notes. | ECO() | prof embarrassed h=book | up | tick ; boing@notes
And the mayor dreamed he was giving a speech in his ^underwear. | TV(SKY(c="#f0c890")) | slip@0,-2.6 proud point_up | MC | chime ; boing@underwear
He says it wasn't ^him. | place() | maire embarrassed cross_arms | up | tick ; boing@him

There's only one rule. You can never, ever, turn ^off the TV. | BTN() | | at 0,1.3,-1 2.5 | thud ; sting@off
Nobody knows why. It's been on since before Grandma Rose was ^born. | KI() | mamie confused shrug | up | heartbeat@why ; tick@born
And me? My name is Jude. And I don't ^dream. | rue() | moi sad | cl | tick@Jude ; thud@dream
When it's my turn, the screen stays ^black. | SALON() | moi@0,-1.8 r180 idle | full .95 | click@turn ; heartbeat@black
It always has. For ten ^years. | SALON() | moi sad | cl | heartbeat
"Maybe there's nothing in your ^head," says my best friend, Nina. She's joking. I think. | rue() | nina@.5 laugh * r-15 ; moi@-.5 bored r15 | two | boing@head ; tick@think
But this morning, at seven ^fifteen, it was my turn. | SALON() | moi@.4 bored ; maman@-.5 smile | two | bell ; tick@fifteen
And the screen turned ^on. | SALON("#8ab4ff", 1.0) | moi@0,-1.8 r180 idle | full .9 | click@on ; sting@on ; flash@on
You could see a bedroom. At ^night. | TV(LIT(P("bed", 0, -3.0))) | | MC | heartbeat ; tick@night
There was somebody in the ^bed. Sleeping. | = | moi@0,-3.0 y.6 sleepy lie | MC | heartbeat@bed ; tick
The picture moved ^closer. And closer. | SALON("#8ab4ff", 1.0) | moi worried | cl | heartbeat ; heartbeat@closer
It was ^me. | TV(LIT(P("bed", 0, -3.0))) | moi@0,-2.9 y.6 sleepy lie | at 0,1.0,-2.6 2.6 | sting@me ; shake@me
''', '''
Nina called me right ^away. She was laughing. | rue() | nina laugh phone * | cl | bell ; boing@laughing
"You dream that you're ^sleeping? That's the most boring dream ever!" | rue() | nina laugh * | up | boing@sleeping
But Mom wasn't ^laughing. | SALON("#8ab4ff", 1.0) | maman scared | cl | heartbeat ; sting@laughing
Because in a dream, you see things through your own ^eyes. | CL(*eyes(0, -1.0, 1.35, "#8ab4ff", 3.0)) | | at 0,1.4,-1 2.2 | tick ; magic@eyes
So if I was in the bed... then who was standing ^there? | SALON("#8ab4ff", 1.0) | moi scared | cl .9 | heartbeat ; heartbeat@bed ; sting@there
On the screen, a hand came down. Very slowly. It touched my ^hair. | TV(LIT(P("bed", 0, -3.0), B(0.42, -2.6, 0.2, 0.2, 0.9, 1.35, "#e8b88c"), B(0.42, -2.98, 0.24, 0.08, 0.1, 1.42, "#e8c040"), glow(0.42, -2.96, 0.12, 0.12, 0.12, 1.55, "#ff2a3a", 0.6))) | moi@0,-2.9 y.6 sleepy lie | at 0,1.15,-2.6 3.0 | heartbeat@hand ; heartbeat ; sting@hair
There was a ring on it. With a red ^stone. | RING() | | at 0,1.15,-1 2.0 | tick@ring ; sting@stone
Mom put her hand behind her ^back. | SALON("#8ab4ff", 1.0) | maman embarrassed | up | heartbeat@back
Too late. I know that ^ring. | SALON("#8ab4ff", 1.0) | moi shocked | cl | thud ; heartbeat@ring
"Jude," she whispered. "That's not your dream. It's ^mine." | SALON("#8ab4ff", 1.0) | maman sad * | cl | heartbeat ; sting@mine
"And it's not a dream. It's a ^memory." | SALON("#8ab4ff", 1.0) | maman cry * | cl .9 | heartbeat@dream ; sting@memory

And then, the picture went ^wider. | TV(LIT(P("bed", -0.75, -3.0), P("bed", 0.75, -3.0))) | petit@-0.75,-2.9 y.6 sleepy lie ; petitj@0.75,-2.9 y.6 sleepy lie | MC | creak@wider
There were two ^beds. And two little boys. | = | petit@-0.75,-2.9 y.6 sleepy lie ; petitj@0.75,-2.9 y.6 sleepy lie | at 0,1.0,-2.7 3.4 | thud@beds ; sting@boys
With the same ^face. | = | petitj@0.75,-2.9 y.6 sleepy lie | at 0.75,0.95,-2.7 2.0 | sting@face ; shake@face
Every house in town went ^quiet. | nrue() | boulanger@-1.0 shocked ; mamie@0 shocked ; prof@1.0 shocked | two | heartbeat ; heartbeat@quiet
Even the mayor stopped ^talking. That never happens. | place() | maire shocked | up | thud@talking ; boing@happens
"Mom," I said. "Who's the ^other one?" | SALON("#8ab4ff", 1.0) | moi worried * | cl | heartbeat ; heartbeat@other
She turned the ring around her ^finger. Once. Twice. | RING() | | at 0,1.15,-1 2.3 | tick@Once ; tick@Twice
"His name is Jasper," she said. "He's your ^brother." | SALON("#8ab4ff", 1.0) | maman cry * | cl .85 | heartbeat@Jasper ; sting@brother
''', '''
"You were ^four," said Mom. "You did everything together." | LITD/INDOOR_WARM | petit@-.4,-1.8 laugh jump ; petitj@.4,-1.8 laugh jump | two | chime ; pop@together
"Then one night, Jasper had a dream. The most beautiful dream in the ^world." | SKY() | petitj@0,-2.0 amazed | up | magic ; sparkles@world
"It was so beautiful, that he didn't want to wake ^up." | SKY() | petitj@0,-2.0 love float y.3 | up | chime ; heartbeat@up
"In the morning, his bed was ^empty." | LITD/INDOOR_COOL | | at 0,0.8,-3 3.6 | thud@empty
"He's not gone. He just stayed ^inside." | SALON("#8ab4ff", 1.0) | maman sad * | cl | heartbeat ; sting@inside
"Why does nobody ^remember him?" I asked. | SALON("#8ab4ff", 1.0) | moi cry * | cl | heartbeat
"Do you remember your dreams at ^noon?" said Mom. "That's what happened to him." | SALON("#8ab4ff", 1.0) | maman sad * | cl .9 | tick ; heartbeat@noon
"And why don't I ^dream?" | SALON("#8ab4ff", 1.0) | moi sad * | cl .9 | tick
"Because you ^gave him yours," she said. "You were four. You said: so he has more room." | SALON("#8ab4ff", 1.0) | maman love * | cl .85 | heartbeat@gave ; hearts@room

There's a tape of every dream. I watched them all again. All ^night. | SALON("#8ab4ff", 1.0, *[B(-1.5 + 0.34 * i, -2.9 + 0.3 * (i % 2), 0.3, 0.09 * (1 + i % 3), 0.2, 0, "#2a2a32") for i in range(9)]) | moi@0,-1.9 r180 idle | full | click ; tick@all ; tick@night
The baker and his baguette. Pause. Look ^behind him. | TV(SKY(*BAG(0.75, -2.5, 0.5, 0.34, 2.0))) | boulanger@0,-2.6 love ; jas@-1.0,-3.7 bored | MC | click@Pause ; heartbeat ; sting@behind
There was a boy. In a red ^sweater. | TV(SKY()) | jas@0,-2.6 sad | at 0,1.4,-2.6 2.9 | sting@boy ; heartbeat@sweater
The mayor in his underwear. Pause. Who's holding the ^microphone? | TV(SKY(B(-0.1, -2.05, 0.07, 0.5, 0.07, 1.0, "#3a3a44"), B(-0.1, -2.05, 0.18, 0.18, 0.18, 1.45, "#1a1a20"), c="#f0c890")) | slip@-.5,-2.6 proud ; jas@.6,-2.8 smile reach r-20 | MC | click@Pause ; boing@underwear ; sting@microphone
Nina and her math test. Who's whispering the ^answers? | TV(ECO()) | nina@-.35,-2.6 happy ; jas@.35,-2.7 smile r-40 | MC | tick ; sting@answers
He was in every dream. In every single ^one. For six years. | SALON("#8ab4ff", 1.0) | moi shocked | cl | heartbeat ; heartbeat@one ; heartbeat@years
And in all of them, he was looking straight at the ^camera. | TV(SKY()) | jas@0,-2.6 sad | at 0,1.5,-2.6 2.0 | heartbeat ; sting@camera
I put in the last tape. Last night. Grandma Rose's dream. And this time, he was holding a ^sign. | TV(SKY(*SIGN("COME GET ME", 0, -2.05, 0.75, 1.5, 0.5), c="#6a7ad0")) | jas@0,-2.6 sad | at 0,1.3,-2.3 3.1 | click@tape ; heartbeat ; sting@sign
"^Come get me." | = | jas@0,-2.6 cry | at 0,1.3,-2.3 2.4 | heartbeat ; shake@Come
''', '''
There's only one way to get into a ^dream. You have to have one. | LIT() | moi@.4 determined ; maman@-.5 worried | two | tick ; heartbeat@one
Mom gave me her ^ring. "It remembers him," she said. | RING() | | at 0,1.15,-1 2.0 | magic@ring ; hearts@him
I closed my ^eyes. | LIT() | moi@0,-2.7 y.55 sleepy lie | bed | tick ; heartbeat@eyes
And for the first time in ten years... I ^dreamed. | SKY() | moi@0 amazed | full 1.2 | magic@dreamed ; sparkles@dreamed ; flash@dreamed
The sky was purple. The ground was ^soft. And everything smelled like bread. | SKY() | moi@0 amazed look_around | up | chime ; boing@soft ; tick@bread
Because I was in the ^baker's dream. | SKY(*BAG(1.0, -2.0, 0, 0.4, 2.4)) | boulanger@0.2,-2.0 love dance ; moi@-1.0,-1.8 surprised | two 1.1 | pop@baker's ; hearts
"Excuse me," I said. "Have you seen my ^brother?" | SKY() | moi confused * | cl | tick ; heartbeat@brother
"Shh!" he said. "She's about to say ^yes!" | SKY(*BAG(0.75, -2.0, 0, 0.4, 2.4)) | boulanger@0,-2.0 love * | up | tick ; hearts@yes
Then, far away, I heard a ^sound. Ring. Ring. | SKY() | moi worried | cl | bell@sound ; bell@Ring
It was his alarm clock. The baker gets up at ^four. | LIT(P("bed", 0, -3.0)) | boulanger@0,-2.7 y.55 surprised lie | bed | bell ; bell@clock ; shake@four
When a dreamer wakes up, the dream ^ends. | SKY(*STAT(60, 3.4, -3.6)) | moi scared look_around | up | sting@ends ; shake@ends
Everything. The sky. The bread. The ^floor. | SKY(*STAT(230, 3.6, -3.4)) | moi@0 scared run | up | thud@sky ; thud@bread ; sting@floor
So I ^jumped. | dict(type="room", style="hall", furnish=False, night=True, wall="#0a0a12", floor="#0a0a12", window_x=30, pieces=STAT(120, 4, -4.0, 0, 4))/INDOOR_COOL | moi@0,-2.4 y.7 scared fall | at 0,1.7,-2.4 3.6 | magic@jumped ; flash@jumped
And I landed in Grandma ^Rose's dream. It's a bank robbery. | SKY(B(0, -3.6, 2.4, 2.5, 0.4, 0, "#8a8a94"), B(0, -3.38, 1.3, 1.3, 0.1, 0.6, "#c8a030"), c="#5a6ad0") | mroi@.4 smug ; moi@-.6 shocked | two | thud@landed ; boing@robbery
"Hold ^this," she said. It was a bag of diamonds. | SKY(B(0.5, -1.4, 0.5, 0.5, 0.4, 0.75, "#a87a4a"), glow(0.5, -1.4, 0.2, 0.2, 0.2, 1.2, "#a8f0ff", 0.8), c="#5a6ad0") | mroi@0,-2.0 smug * | up | ding@this ; sparkles@diamonds
And behind the diamonds, there was a bench. And on the ^bench, there was a boy. | BENCH() | jas@0,-2.3 y.3 sad sit | full 1.05 | heartbeat@bench ; sting@boy
Same face. Same nose. Red ^sweater. | BENCH() | jas@0,-2.3 y.3 smile sit | cl 1.1 | heartbeat@face ; heartbeat@sweater
"You took your ^time," he said. | BENCH() | jas@0,-2.3 y.3 smile sit * | cl .95 | chime@time ; hearts
''', '''
We had six years to catch ^up on. | BENCH() | moi@-.45,-1.8 cry hug r25 ; jas@.45,-1.8 cry hug r-25 | two | hearts ; chime@up
In a dream, that takes about ten ^minutes. | SKY() | moi@-.5 laugh jump ; jas@.5 laugh jump | two | boing ; pop@minutes
We rode a giant ^croissant. | SKY(*[B(-0.9 + 0.45 * i, -2.0, 0.5, 0.5 + 0.16 * (2 - abs(i - 2)), 0.5, 0.35 + 0.1 * abs(i - 2), "#e0a04a", rz=(2 - i) * 12) for i in range(5)]) | moi@-.35,-2.0 y1.0 laugh sit ; jas@.35,-2.0 y1.0 laugh sit | at 0,1.6,-2.0 4.4 | magic ; boing@croissant ; confetti
We beat the mayor in an arm ^wrestling match. He was still in his underwear. | SKY(P("table", 0, -1.6, w=1.4, d=0.6), c="#f0c890") | slip@-.6,-2.3 angry ; jas@.5,-2.3 laugh ; moi@1.3,-2.4 laugh | two 1.1 | thud@arm ; boing@underwear
He showed me the ^ocean. It was in Nina's dream. Behind the math test. | SKY(B(0, -3.4, 9, 0.3, 2.0, 0, "#3a9ae0"), glow(0, -2.4, 9, 0.06, 0.1, 0.24, "#e8f8ff", 0.5), c="#8ad0f0") | moi@-.45,-1.6 amazed ; jas@.45,-1.6 smile | two 1.1 | bubbles ; chime@ocean
And then he asked me ^questions. | BENCH() | jas@.45,-1.8 smile * r-15 ; moi@-.45,-1.8 smile r15 | two | tick
"What does Mom's ^soup taste like?" | BENCH() | jas@0,-1.8 smile * | cl | heartbeat@soup
"Is rain ^cold? Does it hurt when you fall?" | BENCH() | jas@0,-1.8 confused * | cl | tick@cold ; heartbeat@fall
He'd been four years old when he fell ^asleep. He didn't remember. | BENCH() | moi@0,-1.8 sad | cl | heartbeat ; heartbeat@remember
"Come on," I said. "We're going ^home." | BENCH() | moi@-.45,-1.8 happy reach r20 * ; jas@.45,-1.8 surprised r-20 | two | chime@home

He took me to a door. A white one. With a ^bed behind it. | SKY(B(0, -3.8, 1.5, 2.6, 0.14, 0, "#e8e8f0"), glow(0, -3.7, 1.2, 2.3, 0.05, 0.1, "#ffffff", 0.9)) | moi@-.6,-2.4 amazed ; jas@.6,-2.4 bored | two 1.15 | creak@door ; magic@bed
"That's the way out," he ^said. | SKY() | jas@0 bored * | cl | tick
"But only one of us can wake ^up." | SKY() | jas@0 sad * | cl .9 | heartbeat ; sting@up
"One body. One ^bed. That's the rule." | LIT(P("bed", 0, -3.0)) | moi@0,-2.7 y.55 sleepy lie | bed | thud@body ; thud@bed
I thought about it. I thought about it for a long ^time. | SKY() | moi@0 worried | cl | heartbeat ; heartbeat@time
"We'll find another ^way," I said. "Together." | SKY() | moi@0 determined * | cl | chime@way
Jasper smiled. "I knew you'd say ^that," he said. | SKY() | jas@0 smile * | cl | heartbeat@that
"I'm really ^sorry, Jude." | SKY() | jas@0 cry * | cl .85 | sting@sorry ; shake@sorry
At seven o'clock, the whole town turned to the ^TV. In my bed, a boy opened his eyes. | TV(LIT(P("bed", 0, -3.0))) | jas@0,-2.9 y.6 amazed lie | at 0,1.0,-2.6 2.8 | bell ; heartbeat@TV ; sting@eyes
He was wearing a red ^sweater. | LITD/INDOOR_WARM | jas@0,-2.4 y.42 smile sit | up | sting@sweater ; heartbeat
''', '''
My brother took my bed. My ^bowl. My chair. | KI() | jas smile sit y.25 | up | tick@bed ; tick@bowl ; thud@chair
And nobody ^noticed. | KI() | maman smile | up | heartbeat
Well. He did hug the ^mailman. For eleven minutes. | rue() | jas@-.3 love hug r25 ; papi@.5 confused r-20 | two | hearts ; boing@mailman
And he ate his soup with a ^fork. And he cried when it rained. | rue()/OVERCAST | jas cry | up | rain ; boing@fork ; chime@rained
"You're in a good mood today," said ^Nina. | rue() | nina confused * | cl | tick@Nina
And me? I was on the wrong ^side of the TV. | TV(SKY(*STAT(40, 2.4, -3.6))) | moi@0,-2.6 scared reach | MC | sting ; thud@side ; shake@side
I banged on the ^screen. Nobody could hear me. | TV(SKY(*STAT(40, 2.4, -3.6))) | moi@0,-2.4 cry reach * | at 0,1.4,-2.4 2.6 | thud@banged ; thud@screen ; heartbeat@hear
So I started to ^run. From dream to dream. | SKY() | moi@-1.4,-2.0 >1.4,-2.0 determined run | at 0,1.2,-2 4.6 | magic ; heartbeat@run
"It's me! It's Jude!" I told the ^baker. He gave me a baguette. | SKY(*BAG(0.55, -1.5, 0.95, 1.2, 0.2)) | moi@.2,-1.9 bored ; boulanger@-.7,-2.0 love | two | thud ; boing@baguette
"Help!" I told Grandma Rose. She gave me her ^crown. "You've earned it, partner." | SKY(c="#5a6ad0") | roi@.5 bored ; mamie@-.5 wink * r15 | two | ding@crown ; boing@partner
And at the edge of every dream, there was something ^grey. | SKY(*STAT(110, 3.6, -3.7)) | roi@0 worried | up | heartbeat ; sting@grey
Tiny squares. Like snow. They were eating the ^sky. | dict(type="room", style="hall", furnish=False, night=True, wall="#2a2a34", floor="#1a1a22", window_x=30, pieces=STAT(330, 3.6, -3.4))/INDOOR_COOL | | at 0,1.5,-3.4 4.0 | tick@squares ; heartbeat ; sting@eating
And inside them, somebody was ^walking. | dict(type="room", style="hall", furnish=False, night=True, wall="#2a2a34", floor="#1a1a22", window_x=30, pieces=STAT(260, 3.6, -3.4))/INDOOR_COOL | gris@0,-2.8 >0,-2.0 faceless walk | full | thud ; sting@walking
I had one dream left. ^Nina's. She was at the blackboard. | ECO() | nina@.3,-2.6 happy ; roi@-1.0,-1.8 determined run r40 | two 1.2 | tick ; chime@Nina's
I couldn't make her hear me. But I could ^write. | ECO() | roi@0,-2.8 r160 determined reach | up | tick ; tick@write
The next morning, at seven o'clock, the whole town read the ^same three words. | TV(ECO(TXT("I AM HERE", 0, -3.7, 2.0, 2.0, 0.42, "#ffffff"))) | | at 0,1.9,-3.6 4.4 | bell ; heartbeat ; sting@same
"I am ^here." | = | | at 0,1.95,-3.6 3.3 | heartbeat ; shake@here
''', '''
Nina ran all the way to my ^house. | rue() | nina@-1.6 >1.6,0 determined run | at 0,1.2,0 4.6 | thud ; thud@way
She looked at my brother. She looked at his bowl. She looked at his ^fork. | KI() | nina@-.6 angry point r20 ; jas@.5 worried r-15 | two | tick ; tick@bowl ; sting@fork
"You," she said, "are not ^Jude." | KI() | nina angry * | cl | heartbeat ; sting@Jude
Jasper put down the ^fork. | KI() | jas sad bow | up | thud@fork
"I was in other people's dreams for six years," he said. "I just wanted a ^mom, too." | KI() | jas cry * | cl | heartbeat ; heartbeat@mom
Mom didn't shout. She took him in her ^arms. | KI() | maman@-.35 cry hug r25 ; jas@.45 cry hug r-25 | two | hearts@arms ; chime
"I know," she whispered. "I've known since the ^mailman." | KI() | maman cry * | cl | heartbeat ; boing@mailman
"But only one of us can wake ^up," said Jasper. "It's the rule." | KI() | jas cry * | cl | heartbeat ; sting@rule
And that's when Nina ^screamed. | KI() | nina shocked | cl .9 | sting@screamed ; shake@screamed
On TV, there was no more ^sky. | TV(dict(type="room", style="hall", furnish=False, night=True, wall="#2a2a34", floor="#1a1a22", window_x=30, pieces=STAT(200, 2.6, -3.6))) | roi@0,-2.6 scared look_around | MC | heartbeat ; sting@sky
There was only the snow. And ^me. | = | roi@0,-2.6 scared | at 0,1.4,-2.6 2.6 | heartbeat ; heartbeat@me
And behind me, a grey ^man. | TV(dict(type="room", style="hall", furnish=False, night=True, wall="#2a2a34", floor="#1a1a22", window_x=30, pieces=STAT(200, 2.6, -3.9))) | roi@0,-2.4 scared ; gris@.55,-3.2 faceless | MC | sting@grey ; shake@man
"That's the Static," said Mom. "It eats the dreams that people ^forget." | SALON("#c8c8d4", 0.8) | maman scared * | cl | heartbeat@Static ; sting@forget
"How do we ^stop it?" cried Nina. | SALON("#c8c8d4", 0.8) | nina scared * | cl | heartbeat
Mom looked at the TV. She looked at the little red ^button. | BTN() | | at 0,1.3,-1 2.6 | tick ; heartbeat@button
The one that nobody is ^ever allowed to touch. | BTN() | | at 0,1.35,-1 1.8 | heartbeat ; heartbeat@touch
"What happens if we turn it ^off?" asked Jasper. | SALON("#c8c8d4", 0.8) | jas scared * | cl | heartbeat@off
"I don't know," said Mom. "But it has my ^son." | SALON("#c8c8d4", 0.8) | maman determined * | cl .9 | heartbeat ; chime@son
And she ^pressed it. | BTN(B(0, -0.6, 0.24, 1.0, 0.24, 0.4, "#e8b88c")) | | at 0,1.3,-1 2.2 | click@pressed ; sting@pressed ; flash@pressed
''', '''
^Black. | dict(type="room", style="hall", furnish=False, night=True, wall="#05050a", floor="#05050a", window_x=30, pieces=[])/DARK | | at 0,1.4,-3 4 | thud
In every house. In the whole town. One second. ^Two seconds. | nrue() | boulanger@-1.0 scared ; mamie@0 scared ; prof@1.0 scared | two | heartbeat ; heartbeat@town ; heartbeat@Two
^Three. | dict(type="room", style="hall", furnish=False, night=True, wall="#05050a", floor="#05050a", window_x=30, pieces=eyes(0, -3, 1.5, "#f0f0f4", 1.0))/DARK | | at 0,1.5,-3 3 | heartbeat ; sting
Then somebody sneezed. In our ^living room. | SALON() | maman@-.5 surprised ; nina@.5 surprised | two | boing@sneezed ; tick@room
It was me. I was sitting on the ^carpet. With a crown. And a baguette. | SALON("#0a0a0e", 0.0, *BAG(0.6, -1.5, 0.3, 1.2, 0.2)) | roi@0,-1.9 surprised sit | full | pop@me ; ding@crown ; boing@baguette
Mom held us both so ^tight, that I lost a shoe. | SALON() | moi@-.62 happy hug r30 ; maman@0,-2.2 cry hug ; jas@.62 happy hug r-30 | two | hearts@tight ; boing@shoe
"But the ^rule," said Jasper. "Only one can wake up." | SALON() | jas confused * | cl | tick@rule
"It wasn't a rule," said Nina. "It was the ^TV." | SALON() | nina proud * | cl | chime@TV
And we weren't the only ^ones. | rue() | moi surprised | cl | heartbeat
All over town, doors were opening. People were coming out in their ^pajamas. | rue(P("door", 0, -2.4)) | vieuxtv@0,-0.3 confused look_around ; k1@-1.1 amazed ; papi@1.1 surprised | two | creak@opening ; pop@pajamas
A man with a mustache stretched his ^arms. "What year is it?" he asked. | rue() | vieuxtv sleepy cheer * | up | boing@arms ; tick@year
He was the one who built the ^TV. In 1962. | rue() | mamie shocked | cl | heartbeat ; sting@TV
Grandma Rose walked up to him. "You're ^late for dinner, Dad," she said. | rue() | mamie@-.45 cry hug r20 * ; vieuxtv@.45 surprised r-20 | two | heartbeat ; hearts@Dad ; boing@late

That was a month ago. The TV's been off ever since. Dreams stay in our ^heads now. | SALON() | | at 0,1.6,-3.9 4.0 | tick ; chime@heads
And every morning, in our room, we tell them to each other. The two of ^us. | BED2(night=False)/INDOOR_WARM | moi@-1.0,-2.4 y.42 laugh sit r20 ; jas@1.0,-2.4 y.42 laugh sit r-20 | at 0,1.4,-2.6 4.4 | chime ; hearts@us
Last night, I woke up. There was a blue ^light under the door. | BED2(glow(0, -1.4, 3.0, 0.02, 0.5, 0.01, "#5a8aff", 1.0)) | moi@-1.0,-2.4 y.42 surprised sit | at -0.6,1.4,-2.6 3.8 | heartbeat ; sting@light
The TV was ^on. | SALON("#8ab4ff", 1.0) | moi@0,-1.6 r180 idle | full | click@on ; sting@on
You could see a bedroom. Two beds. Two boys, ^sleeping. | TV(LIT(P("bed", -0.75, -3.0), P("bed", 0.75, -3.0))) | moi@-0.75,-2.9 y.6 sleepy lie ; jas@0.75,-2.9 y.6 sleepy lie | MC | heartbeat ; heartbeat@beds ; sting@sleeping
And in a dream, you see things through your ^own eyes. | SALON("#8ab4ff", 1.0) | moi scared | cl .85 | heartbeat ; heartbeat@own
So who's ^watching us? | = | gris@.0,-3.0 faceless | at 0,1.5,-3 2.4 | sting@watching ; shake@us
Tell me your last dream in the ^comments. And subscribe. Before everybody sees it. | TV(SKY()) | moi@-.45,-2.6 happy wave ; jas@.45,-2.6 happy wave | MC | "YOUR DREAM?"@dream ; pop@comments ; chime
''']
run = chapters("dreams", CH, "In this town, your dreams are on TV 📺 | Full Story")
