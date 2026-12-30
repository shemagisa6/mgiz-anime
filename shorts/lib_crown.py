import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
from lib_story import pframe
star({"skin": "#8a5634", "shirt": "#e8503a", "shirt_detail": "hoodie", "pants": "#2f3a56", "shoes": "#f4f4f4", "hair": {"style": "messy", "color": "#8a4a1c", "color2": "#a8602a"}}, ("#5a2e14", "bun", "#d89a3a"),
     maya={"skin": "#f7dcc0", "shirt": "#7a5ad8", "shirt_detail": "star", "shirt2": "#ffe060", "pants": "#3a3a4a", "shoes": "#f06aa0", "hair": {"style": "ponytail", "color": "#e8b84a", "color2": "#f4cc6a"}, "kid": True},
     vieux={"skin": "#e8d0c0", "shirt": "#5a3a6a", "shirt_detail": "buttons", "shirt2": "#d8b23a", "pants": "#4a2f5a", "cape": "#7a1f2e", "hair": {"style": "long", "color": "#f0f0f0"}, "beard": "#f0f0f0", "mustache": "#f0f0f0"},
     henry={"skin": "#f0d4c0", "shirt": "#5a3a6a", "shirt_detail": "buttons", "shirt2": "#d8b23a", "pants": "#4a2f5a", "hair": {"style": "swoop", "color": "#a8622a"}, "kid": True, "freckles": True},
     k1={"skin": "#c68a5a", "shirt": "#d8a83a", "pants": "#33415c", "hair": {"style": "curly", "color": "#1a1a1a"}, "kid": True},
     k2={"skin": "#f7d8b8", "shirt": "#7ab05a", "shirt_detail": "stripes", "pants": "#4a3a5a", "hair": {"style": "bob", "color": "#8a4a2a"}, "kid": True})
GOLD, BLACK = "#f0c030", "#1d1926"
def cr(n, who, c=GOLD): d = dict(CAST[who], hat={"type": "crown", "color": c}); CAST[n] = d
for n, w in (("rbak", "boulanger"), ("rmam", "mamie"), ("rmaya", "maya"), ("rmai", "maire"), ("rprof", "prof"), ("reli", "moi"), ("rhen", "henry")): cr(n, w)
cr("noir", "moi", BLACK)
CAST["ombre"] = {"skin": "#0c0a12", "shirt": "#15121c", "pants": "#15121c", "shoes": "#0c0a12", "hands": "#0c0a12", "hair": {"style": "short", "color": "#0c0a12"}, "hat": {"type": "hood", "color": "#15121c"}, "cape": "#15121c"}
TOW = dict(type="tower", at=[0, -14], w=3.2, h=12, color="#9a8a7a", roof=False)
def CASD(*p): return dict(type="castle", gate_open=0, pieces=[TOW, *p])
def CASN(*p): return dict(type="castle", night=True, gate_glow="#ffd84a", pieces=[TOW, dict(type="window", at=[0, -12.3], y_offset=9, glow="#ffd84a")] + [glow(x, -9.1, 0.7, 1.0, 0.1, 2.3, "#ffd84a", 1.0) for x in (-7.4, -5.6, 5.6, 7.4)] + list(p))
CASO = lambda *p: dict(CASN(*p), gate_open=0.8)
def GAL(*p, **k): return dict(type="room", style="castle_hall" if False else "hall", furnish=False, night=True, wall="#5a3a4a", wall_texture="plaster", floor="#4a2f2a", window_x=30, pieces=[P("candle", -2.8, -3.9), P("candle", 2.8, -3.9), B(0, -2.6, 1.6, 0.02, 4.0, 0, "#8a1f2e"), *p], **k)
def PIC(*p, wall="#6a4a3a"): return dict(type="room", style="home", furnish=False, night=True, wall=wall, window_x=30, pieces=pframe(wood="#a87a1a", mat="#f0d070", hw=0.585, hh=0.315) + list(p))
MC = PCAM
def SHEET(o=0): return [B(0, -4.3, 2.5, 3.1, 0.1, 0.35, "#e0b030"), B(0, -4.2, 2.2, 2.85, 0.1, 0.45, "#1d1a26"), *[B(i * 0.42, -4.13, 0.2, 2.8, 0.06, 0.45, "#2e2a3a") for i in (-2, -1, 0, 1, 2)]]
def THR(z=-3.2, c="#8a8692", w=1.5): return [B(0, z, w, 0.55, 0.9, 0, c), B(0, z - 0.4, w + 0.2, 2.6, 0.2, 0, "#77737f"), B(0, z - 0.4, w * 0.6, 0.4, 0.2, 2.6, "#77737f"), B(-w / 2, z, 0.16, 0.95, 0.9, 0, "#77737f"), B(w / 2, z, 0.16, 0.95, 0.9, 0, "#77737f")]
def TR(*p, night=True, **k): return dict(type="room", style="cave", furnish=False, night=night, window_x=30, pieces=[P("candle", -2.2, -3.8), P("candle", 2.2, -3.8), *p], **k)  # the little room at the top of the tower
def DAWN(*p): return dict(type="room", style="cave", furnish=False, window_x=30, pieces=[B(0, -4.3, 1.9, 2.1, 0.1, 0.8, "#4a4450"), glow(0, -4.22, 1.6, 1.8, 0.04, 0.95, "#ffc48a", 0.8), glow(0, -4.19, 0.7, 0.35, 0.03, 0.95, "#fff0b0", 1.1), *p])
def STEP(*p): return dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=[B(0, -2.0 - 0.3 * i, 2.4, 0.24 * (i + 1), 0.3, 0, "#6a6672" if i % 2 else "#5e5a66") for i in range(10)] + [P("candle", -1.5, -2.4), P("candle", 1.5, -2.4)] + list(p))
def CROWN(c, half=False, y=1.0, x=0, z=-1.6, s=1.0, g=None):  # a big crown, close
    k = {"glow": g} if g else {}; b = lambda dx, w, h, yy, col=c, dz=0.0, d=0.5: dict(type="box", at=[x + dx * s, z + dz * s], w=w * s, h=h * s, d=d * s, y=y + yy * s, color=col, **k)
    r = [b(0, 1.2, 0.28, 0)] + [b(i * 0.24, 0.14, 0.26 if i % 2 else 0.4, 0.28) for i in (-2, -1, 0, 1, 2)] + [b(i * 0.36, 0.12, 0.12, 0.08, "#e8323c" if c != BLACK else "#5a2a6a", 0.26, 0.04) for i in (-1, 0, 1)]
    return r
def HALF(x, y=1.0, s=1.0, z=-1.6): return [dict(type="box", at=[x + a * s, z], w=w * s, h=h * s, d=0.5 * s, y=y + yy * s, color=GOLD, glow=0.25) for a, w, h, yy in ((0, 0.6, 0.28, 0), (-0.2, 0.14, 0.4, 0.28), (0.04, 0.14, 0.26, 0.28), (0.22, 0.12, 0.4, 0.28))]
LITD = dict(LIT(), night=False)
def CLOSE(*p, wall="#2a2438"): return dict(type="room", style="hall", furnish=False, night=True, wall=wall, floor="#3a3a44", window_x=30, pieces=list(p))
LOOKS = {"CASD": "OVERCAST", "CASN": "NIGHT", "CASO": "NIGHT", "GAL": "INDOOR_WARM", "PIC": "INDOOR_WARM", "TR": "DARK", "DAWN": "INDOOR_COOL", "STEP": "DARK", "CLOSE": "INDOOR_COOL"}
ZS = {"GAL": -1.8, "PIC": -2.6, "TR": -2.0, "DAWN": -2.0, "STEP": -1.2, "CASD": 0.0, "CASN": 0.0, "CASO": 0.0, "CLOSE": -2.4}
CASC = {"size": "establishing", "on": [0, -10], "move": "crane_up"}
CH = ['''
In this town, every morning, somebody wakes up with a ^crown on their head. | LITD/INDOOR_WARM | rmam@0,-2.7 y.55 surprised lie | bed | hook "KING FOR A DAY" ; chime ; ding@crown
And for one day, they're the king. Whatever they say is the ^law. | place() | rmam proud point_up | up | chime@king ; thud@law
On Monday, it was the baker. "^Free donuts for everybody!" | place(P("stall", 0, -2.4)) | rbak happy cheer * | up | ding@baker ; pop@Free ; confetti@donuts
On Tuesday, Grandma Rose made alarm clocks ^illegal. The whole town slept until noon. | LIT() | rmam@0,-2.7 y.55 sleepy lie | bed | bell@clocks ; thud@illegal ; boing@noon
On Wednesday, it was my best friend, Maya. No more homework. ^Ever. | ECO() | rmaya@0 proud hands_hips | up | chime@Maya ; pop@Ever ; confetti@Ever
And once, it was Biscuit. He's a ^cat. | place(*cat(0, 0.2, 0, 1.6, hat=GOLD)) | | at 0,0.75,0.2 3.6 | tick ; boing@cat
Everybody had to take a nap. In a ^box. | place(P("crate", -0.9, 0.0), P("crate", 0.9, 0.0)) | maire@-.9,-0.1 y.3 sleepy ; prof@.9,-0.1 y.3 sleepy | two | tick ; boing@box

There's only one rule. You can't take it off before ^sunset. | place() | rprof@0 worried reach | up | tick ; heartbeat@sunset
And the crown is always gold. ^Always. | CLOSE(*CROWN(GOLD, g=0.25)) | | at 0,1.25,-1.6 2.0 | chime@gold ; heartbeat@Always
My name is Eli. And it had never picked ^me. | rue() | moi sad | cl | tick@Eli ; thud@me
Not once. In ten ^years. | LITD/INDOOR_WARM | moi@0,-2.4 y.42 bored sit | up | tick ; tick@years
Every night, I went to bed early. I left lots of room on my ^pillow. | LIT() | moi@.3,-2.7 y.55 sleepy lie | bed | tick ; boing@pillow
And this morning, I woke up. And there was something ^heavy on my head. | LITD/INDOOR_WARM | noir@0,-2.4 y.42 surprised sit | up | heartbeat ; sting@heavy
"Mom! Mom! It's ^me! I'm the king!" | KI() | noir happy cheer * | up | chime ; ding@me
Mom dropped her ^cup. | KI() | maman shocked | cl | thud ; shake@cup
She wasn't looking at me. She was looking at the ^crown. | KI() | maman scared | cl .9 | heartbeat ; sting@crown
I ran to the ^mirror. | dict(PIC(wall="#6a8aa0"), pieces=pframe(wood="#8a4a24", mat="#e8e8f0", hw=0.585, hh=0.315)) | noir@0,-2.4 happy | MC | thud ; heartbeat@mirror
It wasn't gold. It was ^black. | CLOSE(*CROWN(BLACK), wall="#b8b0d0") | | at 0,1.25,-1.6 1.9 | sting@black ; shake@black
''', '''
I went outside anyway. I was the ^king! | rue() | noir proud hands_hips | up | chime
Nobody ^clapped. | rue() | boulanger@-.9 scared ; mamie@0 scared ; prof@.9 scared | two | tick ; heartbeat
The baker closed his shop. The mayor closed his ^shutters. | rue(P("window", 0, -2.4)) | maire scared | up | thud@shop ; thud@shutters
Even Maya took one step ^back. | rue() | maya scared | cl | heartbeat ; sting@back
"Stop ^looking at me like that!" I said. | rue() | noir angry * | cl | sting ; shake@looking
And everybody closed their eyes. All at the same ^time. | rue() | boulanger@-.9 sleepy ; mamie@0 sleepy ; prof@.9 sleepy | two .9 | click ; heartbeat@time
"What? No! Open your ^eyes!" | rue() | noir shocked * | cl | heartbeat
Click. Every eye. ^Open. | rue() | boulanger@-.9 shocked ; mamie@0 shocked ; prof@.9 shocked | two .9 | click ; sting@Open
"Is this a joke? ^Laugh, then!" | rue() | noir worried * shrug | up | tick
And they laughed. And they couldn't ^stop. | rue() | boulanger@-.9 laugh laugh ; mamie@0 laugh laugh ; prof@.9 laugh laugh | two .9 | boing ; boing@laughed ; heartbeat@stop
Their mouths were laughing. Their eyes were ^crying. | rue() | mamie laugh laugh | cl .85 | boing ; heartbeat ; sting@crying
"^STOP!" | rue() | noir scared * | cl .9 | sting ; shake
And the whole street ^stopped. A bird fell out of the sky. It was fine. Just very surprised. | rue(P("hen", 0.0, 0.1)) | boulanger@-1.0,-0.6 shocked ; mamie@1.0,-0.6 shocked | at 0,1.0,-0.2 3.8 | thud@stopped ; thud@fell ; boing@fine

With a gold crown, people listen because it's ^fun. | place() | rmaya@0 happy point_up | up | chime
With mine, they didn't have a ^choice. | rue() | noir scared | cl | heartbeat ; sting@choice
Grandpa was waiting on our ^bench. He took off his glasses. | rue(P("bench", 0, -1.4, rot=180)) | papi@.4,-0.8 worried r-20 ; noir@-.45,-0.8 worried r20 | two | tick
"The black ^crown," he whispered. "My grandpa told me about it." | rue() | papi worried * | cl | heartbeat@crown
"It doesn't choose a ^king. It chooses somebody to wake up the castle." | rue() | papi scared * | cl .9 | heartbeat ; sting@castle ; thud@castle
The castle. On the hill. Closed for a ^hundred years. | CASD() | | CASC | thud ; thud@hill ; sting@hundred
''', '''
I waited for sunset. I sat on my bed. I didn't say one ^word. | LIT() | noir@0,-2.4 y.42 worried sit | up | tick ; heartbeat@word
I was too ^scared of what I could say. | LIT() | noir@0,-2.4 y.42 scared sit | cl | heartbeat
At seven, the sun went down. I pulled on the ^crown. | LIT() | noir@0,-1.7 determined reach | up | bell@seven ; creak@pulled
It didn't ^move. | LIT() | noir@0,-1.7 shocked | cl | thud ; sting@move
I pulled ^harder. Mom pulled, too. She lifted me right off the floor. | LIT() | noir@-.3,-1.6 y.35 shocked dangle ; maman@.4,-1.8 determined r-20 reach | two | creak ; creak@pulled ; boing@lifted
^Nothing. | LIT() | noir@0,-1.7 sad | cl | thud
And then, a light came in through my ^window. | wall("#3a4a7a", B(0, -4.3, 1.9, 1.9, 0.1, 0.9, "#4a2a18"), glow(0, -4.24, 1.6, 1.6, 0.04, 1.05, "#ffd84a", 0.7), night=True)/DARK | noir@-1.0,-2.8 r140 surprised | at 0,1.7,-3.8 3.4 | magic ; heartbeat@window
The castle was turning ^on. | CASN() | | CASC | thud ; magic@on
One window. Then two. Then ^all of them. | = | | CASC | ding ; ding@two ; magic@all
And at the top of the highest tower, somebody was ^waving at me. | TR(*THR()) | ombre@0,-2.0 faceless wave | up | heartbeat ; sting@waving

My feet started to ^walk. | nrue() | noir@-1.2,0 >0.8,0 scared walk | up | thud ; thud@walk
I wasn't ^doing it. My feet were. | nrue() | noir@-1.2,0 >0.8,0 shocked walk | at 0,0.6,0 2.6 | thud ; heartbeat@doing ; boing@feet
^"Wait!" | nrue() | maya@-1.4,0 >0.4,0 determined run | up | ding
It was Maya. She was all out of ^breath. "I'm sorry about this morning. I got scared. I'm not scared now." | nrue() | maya@.45 worried * r-15 ; noir@-.45 surprised r15 | two | tick ; heartbeat@sorry
She was shaking like a ^leaf. | nrue() | maya@0 scared shiver | up | boing ; tick
"Go home, Maya!" I said. "It's ^dangerous!" | nrue() | noir angry * | cl | sting@home ; heartbeat@dangerous
And then I covered my mouth. Because that was an ^order. | nrue() | noir shocked | cl .9 | thud ; heartbeat@order
Maya looked at me. She crossed her ^arms. | nrue() | maya@0 determined cross_arms | up | tick ; heartbeat@arms
"^No," she said. | nrue() | maya@0 smug * cross_arms | cl | ding ; chime
''', '''
The big doors opened before we even ^touched them. | CASO() | noir@-.5,0.6 r170 ; maya@.5,0.6 r-170 | at 0,1.7,-1.0 5.0 | creak ; sting@touched
Inside, there was dust ^everywhere. | GAL() | noir@-.45 scared r10 ; maya@.45 scared r-10 | two | dust ; tick
Except for one thing. A long hall of ^paintings. Clean. Shiny. Like somebody dusted them every morning. | GAL(*[B(x, -4.3, 1.1, 1.5, 0.08, 1.2, "#c8a030") for x in (-2.2, -0.75, 0.75, 2.2)], *[B(x, -4.24, 0.9, 1.3, 0.04, 1.3, c) for x, c in ((-2.2, "#7a9ab8"), (-0.75, "#a87a6a"), (0.75, "#7aa88a"), (2.2, "#9a8ab8"))]) | maya@0,-2.6 r180 amazed | at 0,1.7,-3.4 4.6 | ding@one ; chime@paintings
The first one was the ^baker. With his gold crown. | PIC() | rbak@0,-2.9 y-.15 proud | MC | tick ; chime@gold
Then Grandma ^Rose. | PIC(wall="#4a5a7a") | rmam@0,-2.9 y-.15 smile | MC | tick ; chime
Then Biscuit. In a ^box. | PIC(P("crate", 0, -2.8), *cat(0, -2.6, 0.72, 1.3, hat=GOLD), wall="#5a7a5a") | | MC | tick ; boing@box
Every king and queen we ever ^had. | GAL() | noir amazed look_around | up | chime
"Look," said Maya. "It's ^me!" | PIC(wall="#7a4a6a") | rmaya@0,-2.6 proud hands_hips | MC | ding@me
And then she read the ^date. | GAL() | maya@0 worried | cl | tick ; heartbeat@date
"Eli. This was painted a ^hundred years ago." | GAL() | maya@0 scared * | cl .9 | heartbeat ; sting@hundred
The castle ^knew. It always knew. Who. And when. | GAL() | noir@-.45 scared r10 ; maya@.45 scared r-10 | two .9 | heartbeat ; heartbeat@always ; sting@when
At the end of the hall, there was one more painting. Under a black ^sheet. | GAL(*SHEET()) | | at 0,1.8,-4.2 4.6 | thud ; heartbeat@sheet
I put out my ^hand. | GAL(*SHEET()) | noir@0,-3.3 r170 reach | at 0,1.7,-3.6 3.0 | heartbeat
And from the top of the stairs, a voice said: "Not ^yet." | STEP() | | at 0,1.8,-3.4 4.4 | heartbeat ; sting@yet
''', '''
We went up. And up. We climbed all ^night. | STEP() | noir@-.45,-1.8 y.24 scared walk r170 ; maya@.45,-1.5 worried walk r-170 | at 0,1.5,-2.2 4.2 | thud ; thud@up ; thud@night
At step four hundred, Maya sat down. "I hate ^kings," she said. | STEP() | maya@0,-1.6 y-.2 bored sit * | up | thud ; boing@kings
At the top, there was a tiny room. And a big stone ^chair. | TR(*THR()) | | at 0,1.6,-3.2 4.4 | creak ; thud@chair
And in the chair, somebody with a ^hood. | TR(*THR()) | ombre@0,-2.7 y.12 faceless sit | full | heartbeat ; sting@hood
He took it ^off. | TR(*THR()) | vieux@0,-2.7 y.12 sleepy sit | up | tick ; heartbeat
He was old. ^So old. His beard went all the way down to the floor. | TR(*THR(), B(0, -2.05, 0.4, 1.3, 0.1, 0.02, "#f0f0f0"), B(0, -1.85, 0.4, 0.06, 0.5, 0, "#f0f0f0")) | vieux@0,-2.7 y.12 smile sit | full .95 | heartbeat ; boing@floor
"Finally," he said. "I'm the king. The ^real one." | TR(*THR()) | vieux@0,-2.7 y.12 smile sit * | cl | heartbeat ; chime@real
"I've been asleep for a hundred years. The gold crowns are my ^dreams. I send them down every night. So the town can have some fun." | = | vieux@0,-2.7 y.12 happy sit * | cl .95 | chime@gold ; magic@dreams
Then he ^coughed. For a long time. | = | vieux@0,-2.7 y.12 sad sit | cl | thud ; thud@long
"But I'm too tired now. And when I stop dreaming, the whole town stops ^waking up." | = | vieux@0,-2.7 y.12 sad sit * | cl .9 | heartbeat ; sting@waking
"So the black crown has to find the next ^one." | CLOSE(*CROWN(BLACK), wall="#b8b0d0") | | at 0,1.25,-1.6 1.9 | heartbeat ; thud
"The next ^what?" I said. | TR() | noir worried * | cl | tick
He pointed at the ^chair. | TR(*THR()) | vieux@.95,-2.4 sad point r-30 | full .9 | thud ; heartbeat@chair
"^Forever." | TR(*THR()) | vieux@.0,-2.4 sad * | cl .85 | sting ; shake

"No. No! ^No!" I ran to the window. | TR() | noir@-1.0,-2.0 >0.8,-2.0 scared run | up | thud ; sting ; thud@window
The sun was coming up. And there was no ^sound. | DAWN() | noir@-.8,-3.0 r150 scared | at 0,1.7,-3.8 3.6 | heartbeat ; heartbeat@sound
No alarm clocks. No baker. No birds. ^Nobody. | rue()/MORNING | | at 0,1.8,-3 6 | tick ; tick@baker ; tick@birds ; sting@Nobody
"This morning, nobody got a ^crown," said the old king. "And nobody will ever wake up. Until you sit down." | DAWN() | vieux@0 sad * | cl | heartbeat@crown ; sting@ever ; thud@sit
''', '''
I ran all the way ^home. | rue()/MORNING | noir@-1.2,0 >0.8,0 scared run | up | thud ; thud@home
The baker was asleep on his ^bread. | SHOP() | boulanger@0 sleepy h=bread bow | up | heartbeat ; tick@bread
Biscuit was asleep in the middle of the ^road. | rue(*cat(0, 0.2, 0, 1.5, sleep=True))/MORNING | | at 0,0.65,0.2 3.4 | heartbeat
Mom was in her bed. I shook her ^arm. | LITD/INDOOR_COOL | maman@0,-2.7 y.55 sleepy lie | bed | tick ; heartbeat@arm
"Wake up," I said. "I'm the king! That's an ^order! Wake up!" | LITD/INDOOR_COOL | noir angry * | cl | heartbeat@king ; sting@order ; shake@order
She just smiled. In her ^sleep. | LITD/INDOOR_COOL | maman@0,-2.7 y.55 sleepy lie | bed .85 | heartbeat
I cried a little. Then I wiped my face. And I went ^back. | LITD/INDOOR_COOL | noir cry | cl | heartbeat ; tick@wiped ; thud@back

"I'll do it," I ^said. | DAWN() | noir determined * | cl | heartbeat ; thud
The old king didn't smile. He looked like he wanted to say he was ^sorry. | DAWN() | vieux@0 sad | cl | heartbeat
"What's your name?" asked ^Maya. | DAWN() | maya@0 worried * | cl | tick
Nobody had asked him that in a very long ^time. | DAWN() | vieux@0 surprised | cl .9 | heartbeat ; ding@time
"^Henry," he said. "I was ten. I had a red kite. The crown was black. And I was all alone." | DAWN() | vieux@0 cry * | cl .85 | chime@Henry ; heartbeat@ten ; heartbeat@alone
"You're ^ten?" | DAWN() | noir@-.45 shocked * ; maya@.45 shocked | two | ding ; boing
"I'm ten," said the old man. "I just look ^terrible." | DAWN() | vieux@0 sad * shrug | up | tick ; boing@terrible

I sat on the edge of the big stone ^chair. | TR(*THR()) | noir@0,-2.6 y.12 scared sit | full | thud ; heartbeat@chair
It was so ^cold. | TR(*THR()) | noir@0,-2.6 y.12 scared sit | cl | heartbeat ; dust@cold
I closed my ^eyes. | TR(*THR()) | noir@0,-2.6 y.12 sleepy sit | cl .9 | heartbeat
And Maya said: ^"Wait." | TR() | maya determined * | cl .9 | sting
"The whole town is asleep. ^Everybody. So why am I awake?" | TR() | maya surprised * | cl .85 | tick ; heartbeat@Everybody ; ding@awake
''', '''
Henry opened his mouth. And he closed it ^again. | TR() | vieux surprised | cl | tick ; boing@again
He didn't ^know. | TR() | noir@-.9 surprised ; vieux@0 confused ; maya@.9 surprised | two | heartbeat
"The ^painting!" | TR() | maya shocked * point_up | up | ding ; sting
We ran down four hundred steps. Henry came down ^sitting. One step at a time. Bump. Bump. Bump. | STEP() | vieux@0,-1.7 y.1 surprised sit | full .85 | thud@ran ; boing@sitting ; thud ; thud@Bump
I grabbed the black sheet. And I ^pulled. | GAL(*SHEET()) | noir@-.4,-3.3 r160 determined reach | at 0,1.7,-3.6 3.2 | tick ; creak@pulled ; dust@pulled
It was the big stone chair. But there wasn't ^one kid on it. | PIC(*THR(-3.6, w=2.2), wall="#4a3a5a") | reli@-.42,-3.1 y.1 smile sit ; rmaya@.42,-3.1 y.1 smile sit | MC | magic ; heartbeat@one
There were ^two. | = | reli@-.42,-3.1 y.1 happy sit ; rmaya@.42,-3.1 y.1 happy sit | MC | chime
And at the bottom, in tiny gold ^letters: | PIC(*THR(-3.6, w=2.2), B(0, 0.98, 0.5, 0.05, 0.02, 0.9, "#3a2a1a"), TXT("THE LAST KING", 0, 1.0, 0.925, 0.4, 0.035, "#f0d070"), wall="#4a3a5a") | reli@-.42,-3.1 y.1 happy sit ; rmaya@.42,-3.1 y.1 happy sit | MC | tick ; chime@letters
"The last king is not ^alone." | paper(["THE LAST KING", "IS NOT ALONE."], c="#3a2a4a", ink="#f0d070", bg="#1a1420") | | at 0,1.45,-1 2.4 | chime ; heartbeat@alone
Henry touched the painting. He did it very ^softly. | GAL() | vieux cry | cl | heartbeat
"I pulled this sheet over it," he said. "I thought it was a ^joke. Nobody ever stayed with me." | GAL() | vieux cry * | cl .9 | heartbeat ; heartbeat@joke ; heartbeat@stayed

"But why ^her?" I asked. | GAL() | noir confused * | cl | tick
And then I ^remembered. "Go home, Maya." "No." | nrue() | maya smug cross_arms | cl | ding ; chime@No
Everybody else had to obey the crown. ^She didn't. | GAL() | noir amazed | cl | heartbeat ; chime@She
"A king doesn't need people who say ^yes," said Henry. "He needs one friend who says no." | GAL() | vieux smile * | cl | tick@yes ; chime@friend ; hearts@no
"^No," said Maya. | GAL() | maya smug * | cl .9 | ding ; boing
"See?" said ^Henry. | GAL() | vieux@.0 happy * | cl | boing ; chime

I took her hands. I put them on the ^crown. "On three." | GAL() | noir@-.4 determined r15 ; maya@.4 determined reach r-15 | two .9 | heartbeat@crown ; tick@three
One. Two. ^Three! | CLOSE(*CROWN(BLACK), wall="#b8b0d0") | | at 0,1.25,-1.6 1.7 | thud ; thud@Two ; sting@Three ; shake@Three
''', '''
^Crack. | CLOSE(*HALF(-0.5), *HALF(0.5)) | | at 0,1.25,-1.6 2.0 | thud ; shake ; flash
It broke right down the middle. And both pieces turned ^gold. | = | | at 0,1.25,-1.6 1.7 | creak ; magic@gold ; sparkles@gold
There was room for two on that ^chair. Just enough. | TR(*THR(w=2.2)) | reli@-.42,-2.7 y.1 smile sit ; rmaya@.42,-2.7 y.1 smile sit | two 1.2 | chime ; tick@enough
We sat down. At the same ^time. | = | reli@-.42,-2.7 y.1 determined sit ; rmaya@.42,-2.7 y.1 determined sit | two 1.0 | thud ; heartbeat@time
And way down in the town, a bell ^rang. | place(hour=7, minute=0) | | X([1.2, 3.4, 3.0], [0, 4.6, -9], [0.9, 3.5, 1.6]) | bell ; bell@rang
Then an alarm clock. Then a hundred alarm ^clocks. Then somebody yelled: "My bread!" | SHOP() | boulanger shocked cheer * | up | bell ; bell@hundred ; boing@bread
I looked at ^Henry. His beard was falling off. | TR() | vieux surprised | cl | magic ; boing@falling
His back got straight. His hands got ^small. | TR(*orb_(0)) | henry surprised | cl 1.1 | magic ; sparkles ; flash@small
And there, in a coat that was way too ^big, was a ten-year-old boy. | TR() | henry@0 amazed | full .9 | chime ; boing@big
He looked at his hands. He looked at the ^door. | TR() | henry surprised | cl | heartbeat ; tick@door
"Can I…" he said. "Can I go ^outside?" | TR() | henry worried * | cl .9 | heartbeat ; chime@outside

Henry's in our class now. He's a hundred years behind in ^math. | ECO() | henry confused think | up | tick ; boing@math
And he has a new ^kite. | champ(B(1.1, -1.6, 0.8, 0.8, 0.05, 3.0, "#e8323c", rz=45), B(0.62, -1.0, 0.02, 1.6, 0.02, 1.5, "#ffffff", rz=-22)) | henry@0,0 happy run | X([0.6, 1.7, 5.0], [0.4, 1.75, -0.5], [0.5, 1.7, 4.2]) | chime
There's a new rule, too. Every morning, ^two people wake up with half a crown. And they have to agree. | place() | rbak@-.5 proud ; rmai@.5 proud | two | ding@two ; heartbeat@agree
Yesterday, it was the baker and the mayor. They fought about the price of a donut for eleven ^hours. | place() | rbak@-.5 angry * r25 ; rmai@.5 angry * r-25 | two .9 | thud ; boing@donut ; boing@hours
It was the best day we ever ^had. | place() | maya@-.9 laugh laugh ; moi@0 laugh laugh ; henry@.9 laugh laugh | two | chime ; confetti

But this morning, I went back to the ^castle. To dust the paintings. Somebody has to. | GAL() | moi smile sweep | up | tick ; tick@dust
And at the end of the hall, there was a new ^sheet. | GAL(*SHEET()) | | at 0,1.8,-4.2 4.6 | heartbeat ; sting@sheet
I lifted one ^corner. | GAL(*SHEET()) | moi@-.4,-3.3 r160 worried reach | at 0,1.7,-3.6 3.0 | creak ; heartbeat
It was somebody I'd never seen before. Somebody looking at a ^screen. | GAL() | moi surprised | cl | heartbeat ; sting@screen
And under it, there was tomorrow's ^date. | GAL() | moi amazed * | cl .9 | heartbeat ; sting@date
So. Tomorrow, you're the ^king. | CLOSE(*CROWN(GOLD, g=0.25)) | | at 0,1.25,-1.6 1.8 | chime ; ding@king ; sparkles
What's your first ^rule? Subscribe. And tell me. | = | | at 0,1.25,-1.6 1.5 | chime ; "YOUR FIRST RULE?"@What's ; heartbeat@tell
''']
def orb_(x): return [glow(x + 0.5 * k, -1.5, 0.08, 0.08, 0.08, 1.2 + 0.25 * k, "#ffd860", 1.4) for k in (-1, 0, 1)]
run = chapters("crown", CH, "In this town, every morning somebody wakes up king 👑 | Full Story")
