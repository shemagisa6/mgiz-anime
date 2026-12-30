import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
KN = {"skin": "#0c1420", "shirt": "#f0b81e", "shirt_detail": "buttons", "shirt2": "#6a4a10", "pants": "#d89a12", "shoes": "#1a2430", "hair": {"style": "none", "color": "#0c1420"}, "hat": {"type": "hood", "color": "#f0b81e"}, "scale": 1.16, "fscale": 1.16}
star({"skin": "#e8b48c", "shirt": "#e8583a", "shirt_detail": "stripes", "shirt2": "#fff0d8", "pants": "#3a4a6a", "shoes": "#ffffff", "hair": {"style": "messy", "color": "#c8843a"}, "freckles": True}, ("#c8843a", "long", "#6a9ad0"),
     nan={"skin": "#eec4a4", "shirt": "#5a8ab0", "shirt_detail": "buttons", "shirt2": "#ffffff", "pants": "#4a4a6a", "shoes": "#e8a0b0", "hair": {"style": "bun", "color": "#f0f0f0"}, "glasses": True},
     mag={"skin": "#eec4a4", "shirt": "#f4e0a0", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#5a8ab0", "shoes": "#d8222a", "hair": {"style": "pigtails", "color": "#a85a24"}, "kid": True, "scale": .7, "fscale": .8},
     dee={"skin": "#6a4028", "shirt": "#8a4ac8", "shirt_detail": "star", "shirt2": "#ffe04a", "pants": "#2a6a5a", "shoes": "#ffb02a", "hair": {"style": "curly", "color": "#1a0e08"}, "kid": True},
     pell={"skin": "#f0c0a0", "shirt": "#7a8a5a", "shirt_detail": "stripes", "shirt2": "#e8e0c0", "pants": "#5a4a3a", "shoes": "#3a2a1a", "hair": {"style": "bald", "color": "#c8c8c8"}, "mustache": True, "glasses": True},
     kno=dict(KN, faceless=True),
     dad=dict(KN, skin="#eec4a4", hair={"style": "short", "color": "#a85a24"}, hat=None, scale=1.0, fscale=1.0),
     dadh=dict(KN, skin="#eec4a4", hair={"style": "short", "color": "#a85a24"}, scale=1.0, fscale=1.0))
W = lambda y=0.35, o=0.8: P("water", 0, -1, w=40, d=26, y=y, color="#2a78b8", opacity=o)
SEA = lambda *p, y=0.35, **k: nrue(W(y), *p, **k)
UND = lambda *p, **k: nrue(W(5.4, 0.7), *[B(x, z, 0.12, h, 0.12, 0, "#2a8a5a", rz=r) for x, z, h, r in ((-1.9, -2.4, 1.5, 6), (-1.6, -2.6, 1.1, -8), (1.8, -2.5, 1.7, -5), (2.2, -2.2, 1.2, 9))], *p, **k)
FI = lambda x, z, y, c="#ff9a3a", s=1.0: [B(x, z, 0.4 * s, 0.24 * s, 0.14 * s, y, c), B(x - 0.27 * s, z, 0.16 * s, 0.3 * s, 0.08 * s, y - 0.03 * s, c), B(x + 0.12 * s, z + 0.08 * s, 0.05 * s, 0.05 * s, 0.02, y + 0.13 * s, "#14141a")]
LP = lambda x=0.62, z=-1.0, y=0.75: [glow(x, z, 0.24, 0.3, 0.24, y, "#ffe08a", 1.6), B(x, z, 0.3, 0.06, 0.3, y + 0.3, "#3a3a44"), B(x, z, 0.3, 0.06, 0.3, y - 0.06, "#3a3a44")]
SH = lambda x=0, z=-1.0, y=0.9, c="#d8222a", s=1.0: [B(x, z, 0.34 * s, 0.2 * s, 0.62 * s, y, c), B(x, z - 0.17 * s, 0.34 * s, 0.24 * s, 0.28 * s, y + 0.18 * s, c), B(x, z, 0.38 * s, 0.07 * s, 0.68 * s, y - 0.05 * s, "#ffffff"), B(x - 0.09 * s, z + 0.03 * s, 0.17 * s, 0.05 * s, 0.05 * s, y + 0.24 * s, "#ffffff", rz=22), B(x + 0.09 * s, z + 0.03 * s, 0.17 * s, 0.05 * s, 0.05 * s, y + 0.24 * s, "#ffffff", rz=-22)]
SHT = lambda c="#d8222a", *p: CL(B(0, -1.0, 2.2, 0.1, 1.2, 0.72, "#a8784a"), *SH(0, -0.9, 0.9, c, 1.5), *p)
BOXS = lambda: CL(B(0, -1.0, 2.2, 0.1, 1.4, 0.72, "#a8784a"), B(0, -1.35, 1.2, 0.5, 0.06, 0.82, "#c8a878"), B(-0.6, -1.0, 0.06, 0.34, 0.8, 0.82, "#b89868"), B(0.6, -1.0, 0.06, 0.34, 0.8, 0.82, "#b89868"), *SH(0, -0.9, 0.9, "#d8222a", 1.1))
HAL = lambda *p, **k: R("home", *p, bare=True, night=True, wall="#8a9ab8", window_x=30, **k)
DR = lambda z=-3.6: [B(0, z - 0.06, 1.7, 2.7, 0.1, 0, "#e8dcc0"), B(0, z, 1.4, 2.5, 0.1, 0, "#2a6a5a"), B(0.52, z + 0.09, 0.14, 0.14, 0.12, 1.2, "#e0b040")]
OPN = lambda *p, z=-3.4: HAL(B(-1.05, z, 0.4, 2.9, 0.16, 0, "#e8dcc0"), B(1.05, z, 0.4, 2.9, 0.16, 0, "#e8dcc0"), B(0, z, 2.5, 0.3, 0.16, 2.75, "#e8dcc0"), glow(0, z - 0.7, 1.75, 2.75, 0.05, 0, "#1a5a92", 0.35), *FI(-0.6, z - 0.6, 2.2), *p)
DAY = lambda *p, **k: R("home", *p, bare=True, wall="#8a9ab8", window_x=-3.0, **k)
POST = lambda *p: rue(B(0, -1.4, 0.24, 4.4, 0.24, 0, "#4a4a54"), B(0, -1.4, 0.3, 0.22, 0.3, 1.45, "#3ab0ff"), glow(0, -1.23, 0.3, 0.24, 0.02, 1.44, "#3ab0ff", 0.9), *p)
ROOF = lambda *p: dict(type="field", night=True, pieces=[W(0.6, 0.85), B(0, -1.4, 3.4, 0.9, 2.4, 0.0, "#c8b898"), B(0, -1.4, 3.8, 0.22, 2.8, 0.85, "#8a3a2a"), *p])
LOOKS = {"SEA": "NIGHT", "UND": "NIGHT", "HAL": "DARK", "OPN": "DARK", "DAY": "INDOOR_WARM", "POST": "MORNING", "ROOF": "NIGHT", "SHT": "INDOOR_COOL", "BOXS": "INDOOR_COOL"}
ZS = dict(SEA=0.0, UND=0.0, HAL=-1.8, OPN=-1.8, DAY=-1.8, POST=0.0, ROOF=-1.2)
CH = ['''
In this town, the sea comes at ^night. | SEA(*FI(0.95, 0.4, 1.35, "#ff9a3a", 1.5), *FI(-0.9, 0.0, 1.9, "#ff6a9a", 1.2), B(-0.7, -1.4, 2.2, 0.6, 1.1, 0.35, "#d84a4a"), B(-0.7, -1.4, 1.3, 0.5, 1.0, 0.95, "#e87a7a"), y=0.75) | | at 0,1.5,-1 4.6 | hook "2:00 A.M." ; heartbeat ; sting@night
And the nearest beach is two hundred miles ^away. | rue() | maire confused shrug | up | boing@away
At two in the morning, it comes up the ^street. It fills up the gardens. It covers the cars. | SEA(B(-1.3, -1.0, 1.7, 0.5, 0.9, 0.2, "#d84a4a"), B(-1.3, -1.0, 1.0, 0.4, 0.8, 0.7, "#e87a7a"), y=0.6) | | at 0,1.3,-1.5 6 | bell@two ; heartbeat@street ; thud@cars
At five, it's ^gone. There isn't a puddle. | rue() | lea amazed look_around | full | tick@five ; pop@gone
Just a fish in the ^mailbox, now and then. | rue(B(0, -0.6, 0.12, 1.1, 0.12, 0, "#6a4a2a"), B(0, -0.6, 0.8, 0.5, 0.5, 1.05, "#d84a4a"), *FI(0.02, -0.3, 1.2)) | | at 0,1.3,-0.6 3.2 | boing@fish ; pop@mailbox
The mayor kept a ^crab once. He said that it was evidence. | place(B(0.62, 0.3, 0.4, 0.2, 0.3, 0, "#e8432a"), B(0.38, 0.4, 0.14, 0.12, 0.14, 0.16, "#e8432a"), B(0.86, 0.4, 0.14, 0.12, 0.14, 0.16, "#e8432a")) | maire@-.2 proud hands_hips | full | boing@crab ; click@evidence

There are two ^rules. One: at two o'clock, you're upstairs. | LIT() | lea scared | up | thud@rules ; tick@One
Two: when you hear the knocking, you ^don't open. | HAL(*DR()) | | at 0,1.4,-3.6 4.2 | thud@Two ; sting@open
Because every night, something comes in with the ^water. It walks up the street. | UND(*LP(0.75, -3.0, 0.9)) | kno@0,-3 walk | at 0,1.6,-3 6 | heartbeat@something ; sting@water
And it knocks on every ^door. Three knocks. Then it goes to the next one. | HAL(*DR()) | | at 0,1.4,-3.6 3.6 | thud@knocks ; thud@every ; thud@door ; heartbeat@next

I'm Wes. I live with my ^Nan. | rue() | moi@-.45 happy wave ; nan@.45 smile | two | chime@Wes ; hearts@Nan
We're in the last house, at the very top of Hill ^Street. | rue() | nan proud point_up | full | ding@top
The sea's never been up ^here. That's why she bought it. | DAY() | nan smug * | cl | tick@never ; ding@bought
But every year, it climbs a bit ^higher. Mister Pell marks it on the lampposts. With blue paint. | POST() | | at 0,1.6,-1.4 2.9 | creak@climbs ; tick@Pell ; sting@paint
And on Monday morning, there was blue paint on ^ours. | POST() | moi@.75 shocked ; nan@-.8 worried | two 1.1 | thud@Monday ; heartbeat ; sting@ours
''', '''
Nobody knows what's ^knocking. | ECO() | moi worried shrug | up | thud ; sting@knocking
My friend Dee says that it's a ^shark. With manners. | ECO() | dee smug * point_up | up | boing@shark ; ding@manners
But one person's ^seen it. Mister Pell. In nineteen eighty-eight, he opened the door. | rue()/OVERCAST | pell sad | up | tick ; sting@opened
They found him in the morning, on his ^roof. In his pajamas. With seaweed in his pockets. | ROOF(B(0.3, -0.9, 0.12, 0.5, 0.1, 1.5, "#2a8a5a", rz=20)) | pell@0,-1.2 y1.07 shocked sit | at 0,1.9,-1.2 4.8 | thud@roof ; boing@pajamas
He never told anybody what he ^saw. | rue()/OVERCAST | pell scared headshake | cl | heartbeat@never ; sting@saw
He just says, "It asked me a ^question." | rue()/OVERCAST | pell scared * | cl .85 | heartbeat@asked ; sting@question

"Everybody on Hill Street has to ^leave," said the mayor. "Tonight." | rue() | maire worried point_up * | up | bell@Everybody ; thud@Tonight
"I'm ^eighty," said Nan. "I've moved six times. I'm going to finish my crossword." | rue() | nan determined cross_arms * | up | thud@eighty ; boing@crossword
Six ^times? I didn't know about that. | rue() | moi confused | cl | tick@Six ; heartbeat@know
"Why'd you move six ^times?" I asked. She was tying my sneakers. | HAL() | moi@-.45 confused * ; nan@.45 sad | two | tick@tying
"The sea kept getting ^close," she said. | HAL() | nan sad * | cl | heartbeat ; sting@close
She makes a double knot. Then she tucks the little loops ^inside. Nobody else does that. | SHT("#f4f4f4") | | at 0,1.1,-0.9 2.8 | tick@double ; tick@loops ; ding@inside

And that night, I was looking for the flashlight, and I found a ^box. | HAL() | moi worried reach | up | creak@flashlight ; tick@box
There was a shoe in there. A little red ^shoe. For a really small kid. | BOXS() | | at 0,1.1,-0.95 2.9 | chime@shoe ; heartbeat@kid
Just ^one. | BOXS() | | at 0,1.1,-0.95 2.4 | sting@one
"Where's the other one?" I ^asked. | HAL() | moi confused * | cl | tick@other
Nan closed the box. "I ^lost it," she said. And she didn't finish her crossword. | HAL() | nan sad * | cl | thud@closed ; heartbeat@lost
''', '''
At two in the morning, I heard the ^water. | LIT() | moi scared | up | bell@two ; heartbeat@water
It sounds like somebody breathing. Somebody really, really ^big. | LIT() | moi scared look_around | cl | heartbeat@breathing ; heartbeat@big
It came all the way up to our ^gate. And it stopped. | SEA(B(-1.1, 0.2, 0.14, 1.2, 0.14, 0, "#ffffff"), B(1.1, 0.2, 0.14, 1.2, 0.14, 0, "#ffffff"), B(-1.6, 0.2, 0.9, 0.1, 0.08, 0.8, "#ffffff"), B(1.6, 0.2, 0.9, 0.1, 0.08, 0.8, "#ffffff"), y=0.2) | | at 0,1.1,-0.5 5 | heartbeat@way ; thud@stopped
Then I heard the ^knocking. Three knocks. It was next door. | LIT() | moi shocked | cl .85 | thud@knocking ; thud@Three ; thud@knocks ; sting@next
One more night, and it'd be ^us. | LIT() | moi scared | cl .75 | heartbeat ; sting@us

"You need a ^picture," said Dee. "Then the army will come." | ECO() | dee determined point * | up | click@picture ; boing@army
So on Tuesday, I didn't go ^upstairs. I climbed our apple tree, with my phone. | champ(B(0, -1.6, 0.6, 3.4, 0.6, 0, "#7a5230"), B(0, -1.6, 3.2, 1.3, 2.2, 3.1, "#3f8a3a"), B(0.9, -1.3, 1.6, 0.2, 0.3, 1.5, "#7a5230"))/NIGHT | moi@.75,-1.2 y1.7 determined sit | at 0.3,2.2,-1.4 5 | creak@climbed ; click@phone
Two o'clock. The water came through the gate. It went over the grass. It went over the ^swing. | SEA(y=1.1) | | at 0,1.6,-2 6.4 | bell@Two ; creak@gate ; heartbeat@swing
I leaned over to get a better ^shot. | nrue() | moi determined phone | up | click@leaned ; click@shot
I'm not very good at ^leaning. | nrue() | moi shocked dangle | full | boing@good ; thud@leaning
I fell in. I held my breath. I held it, and I held it, until I ^couldn't. | UND() | moi@0,-0.6 y.5 scared float | full | thud@fell ; heartbeat@breath ; heartbeat@until ; bubbles
And nothing ^happened. | UND() | moi confused look_around | up | tick ; pop@happened ; bubbles
It wasn't wet. It was just cold, like when you open the ^fridge. And I could breathe. | UND() | moi amazed | cl | chime@wet ; boing@fridge ; magic@breathe ; bubbles

I was standing at the bottom of the sea. On my own ^street. | UND(*FI(1.0, -0.6, 1.9), *FI(-1.0, -1.2, 2.4, "#5ad0ff", 1.2)) | moi amazed look_around | full 1.1 | magic@bottom ; chime@street ; bubbles
There were fish waiting at the ^traffic light. It was red. | UND(B(0, -1.8, 0.14, 3.0, 0.14, 0, "#2a2a33"), B(0, -1.7, 0.5, 1.2, 0.36, 2.0, "#2a2a33"), glow(0, -1.5, 0.3, 0.3, 0.05, 2.78, "#ff2020", 0.5), *FI(-0.8, -1.2, 1.6), *FI(-1.3, -1.3, 1.1, "#ffd83a"), *FI(-1.5, -1.2, 1.9, "#ff6a9a")) | | at -0.2,1.9,-1.6 4.4 | boing@fish ; ding@red ; bubbles
There was a whale over the parking lot. It was taking up two ^spaces. | UND(B(0.3, -3.4, 4.6, 1.7, 1.8, 2.2, "#4a6a9a"), B(0.3, -3.38, 4.4, 0.6, 1.84, 2.1, "#c8d8e8"), B(-2.4, -3.4, 0.7, 0.4, 2.2, 3.0, "#4a6a9a"), B(1.9, -2.46, 0.16, 0.16, 0.05, 3.0, "#14141a")) | moi@-.2,-1 amazed point_up | at 0,2.0,-2 6.6 | heartbeat@whale ; boing@spaces ; bubbles
And then, all the fish left. All at ^once. | UND() | moi worried look_around | up | pop@left ; heartbeat ; sting@once ; bubbles
''', '''
There was a ^light, at the bottom of the hill. | UND(*LP(0.5, -4.2, 1.0)) | | at 0.2,1.4,-4 6.5 | heartbeat ; sting@light ; bubbles
It was swinging. Left. ^Right. Left. | UND(*LP(-0.1, -3.2, 1.1)) | | at 0,1.4,-3.2 4 | creak@swinging ; creak@Right ; bubbles
Somebody was carrying it. Somebody in a big yellow ^coat. | UND(*LP(0.75, -3.0, 0.9)) | kno@0,-3 walk | at 0,1.6,-3 5.4 | thud@carrying ; sting@coat ; bubbles
He went up to a door. He knocked. ^Three times. And he waited. | UND(*DR(-2.4), *LP(0.8, -1.7, 0.9), B(0, -1.16, 0.62, 0.6, 0.05, 1.8, "#f0b81e")) | kno@0,-1.7 r180 reach | at 0,1.6,-2 4.8 | thud@knocked ; thud@Three ; thud@times ; heartbeat@waited ; bubbles
He waited for a long time. His head was a bit down. Like when you've got the wrong ^number. | UND(*LP(0.75, -1.0, 0.9)) | kno@0,-1 sad | at 0,1.6,-1 4 | heartbeat@long ; heartbeat@wrong ; bubbles
Then he went to the ^next one. | UND(*LP(0.75, -1.6, 0.9)) | kno@0,-1.6 walk | at 0,1.6,-1.6 5 | thud ; thud@next ; bubbles
I took my ^picture. I'd left the flash on. | UND() | moi embarrassed phone | up | click@picture ; flash@flash ; boing@flash
He ^turned around. | UND(*LP(0.75, -1.0, 0.9)) | kno@0,-1 | at 0,1.8,-1 3.2 | sting@turned ; heartbeat ; shake@turned
There was nothing under the hood. No eyes. No mouth. Just ^dark. | UND() | kno@0,-1 | at 0,1.95,-1 1.9 | heartbeat@nothing ; heartbeat@eyes ; sting@dark ; bubbles

I ^ran. | UND() | moi scared run | full | thud@ran ; bubbles
Have you ever tried to run in a ^dream? It's like that. But with fish. | UND(*FI(0.8, 0.2, 1.5)) | moi scared run | up | heartbeat@dream ; boing@fish ; bubbles
And behind me, I heard his ^boots. Boom. Boom. Boom. | UND(*LP(0.75, -2.0, 0.9)) | kno@0,-2 walk | at 0,1.4,-2 4.4 | thud@boots ; thud@Boom ; shake@boots ; bubbles
I lost a sneaker. I didn't ^stop. | UND(*SH(0, -0.6, 0.12, "#f4f4f4", 1.0)) | | at 0,0.4,-0.6 2.4 | pop@sneaker ; heartbeat@stop ; bubbles
I got to our porch. The door was ^locked. Of course it was locked. It was rule number one. | UND(*DR(-1.6)) | moi@0,-1.0 r180 scared reach | full | thud@porch ; click@locked ; boing@rule
So I hid under the ^steps. And I saw the light come up the path. | HAL() | moi scared sit | cl | heartbeat@hid ; heartbeat@light ; sting@path
It stopped. Right in front of ^me. | VIDE(*LP(0.0, -1.6, 0.9)) | | at 0,1.1,-1.6 2.6 | thud@stopped ; heartbeat ; sting@me
I closed my ^eyes. | HAL() | moi sleepy | extreme | heartbeat@closed ; heartbeat
And then, it was ^five. | place(hour=5, minute=0)/MORNING | | HORL | bell@five ; chime
No water. No light. I was lying in the ^flowers. | rue() | moi confused sit | full | tick@water ; pop@flowers
And my sneaker was on the ^doormat. | rue(B(0, -0.8, 1.6, 0.06, 1.0, 0, "#8a6a3a"), *SH(0, -0.7, 0.14, "#f4f4f4", 1.0)) | | at 0,0.4,-0.7 2.7 | ding@sneaker ; sting@doormat
It was dry. And the laces were tied. With a double knot. And the little loops tucked ^inside. | SHT("#f4f4f4") | | at 0,1.1,-0.9 2.6 | tick@dry ; tick@double ; heartbeat@loops ; sting@inside
''', '''
I put the sneaker on the kitchen ^table. Next to the crossword. | KI() | moi worried hold | up | thud@table
"Who taught you how to tie ^shoes?" I asked. | KI() | moi worried * | cl | heartbeat@taught ; tick@shoes
Nan looked at the ^knot. She looked at it for a long time. | KI() | nan shocked | cl | heartbeat@knot ; heartbeat@long
"My ^dad," she said. | KI() | nan cry * | cl .85 | heartbeat ; sting@dad

She was six. They lived right next to the sea. The ^real one. | champ(P("water", 0, -9, w=40, d=12, y=0.1)) | mag happy wave | full | chime@six ; magic@sea
He drove the ^ferry. He had a yellow coat, and a lamp. | champ(P("water", 0, -9, w=40, d=12, y=0.1), *LP(0.7, 0.1, 0.8)) | dadh happy hands_hips | full | bell@ferry ; sting@yellow
Everybody called her ^Maggie. | champ() | mag laugh | up | chime@Maggie
One night, there was a storm, and the sea came into the ^house. | HAL(P("water", 0, -1, w=20, d=12, y=0.4, color="#2a78b8")) | dadh@.35 scared ; mag@-.4 scared | two | thud@storm ; shake@storm ; heartbeat@house
He put her up on the ^roof. | ROOF() | dadh@.45,-1.2 y1.07 worried ; mag@-.35,-1.2 y1.07 scared | at 0,2.3,-1.2 4.4 | thud@roof ; creak
And she was crying. Not because of the storm. Because she'd lost a ^shoe. | ROOF() | mag@0,-1.2 y1.07 cry | at 0,2.3,-1.2 2.8 | heartbeat@crying ; boing@shoe
"They were ^new," said Nan. "They were red. I cried so hard about that shoe." | KI() | nan cry * | cl | heartbeat@new ; heartbeat@hard
So he tied the other one. Double knot. Loops ^inside. | SHT("#d8222a") | | at 0,1.1,-0.9 2.6 | tick@tied ; tick@Double ; ding@inside
And he said, "Don't move, Maggie. I'll be right ^back." | ROOF() | dadh@0,-1.2 y1.07 smile * | at 0,2.4,-1.2 2.8 | heartbeat@move ; heartbeat@back
And he went to get ^it. | ROOF(*LP(0.0, 1.1, 0.75)) | mag@0,-1.2 y1.07 worried | at 0,1.7,-0.8 4.8 | thud@went ; heartbeat@it

I didn't ask. You could see it on her ^face. | KI() | moi sad | cl | heartbeat@ask ; heartbeat@face
"I moved as far away from the sea as I ^could," she said. "And on the very first night, it came up the street." | KI() | nan sad * | cl | tick@far ; sting@first
"It already took him. And it wants the rest of ^us." | KI() | nan scared * | cl .85 | heartbeat@took ; sting@us
But I was looking at my ^sneaker. | KI() | moi worried | cl | tick@looking ; heartbeat@sneaker
The sea doesn't tie ^shoes. | KI() | moi shocked | cl .8 | thud@sea ; sting@shoes
''', '''
I ran all the way to Mister Pell's ^house. With my laces done right, for once. | rue()/SUNSET | moi determined run | full | thud@ran ; boing@laces
"What did it ^ask you?" I said. | rue()/SUNSET | moi determined * | cl | tick ; sting@ask
He tried to close the ^door. I put my foot in it. He saw the knot. | rue()/SUNSET | pell scared | up | creak@close ; thud@foot ; heartbeat@knot
And he sat down, right there on the ^step. | rue(B(0, -0.3, 1.8, 0.4, 0.9, 0, "#b0a898"))/SUNSET | pell@0,0 y.3 sad sit | full | thud@sat ; heartbeat@step
"It was very ^polite," he said. "It said, sorry to bother you so late." | rue()/SUNSET | pell sad * | cl | heartbeat@polite ; tick@bother
"And then, it said, does ^Maggie live here?" | rue()/SUNSET | pell scared * | cl .85 | heartbeat@then ; sting@Maggie

He knew who Maggie was. He'd sold her the ^house. | rue()/SUNSET | pell cry | cl | tick@knew ; heartbeat@sold
"I thought it was ^death," he said. "So I said no. I said that I'd never heard of her." | rue()/SUNSET | pell cry * | cl | sting@death ; thud@no
And he told the mayor. And the mayor told ^everybody. Except for Nan. | place()/SUNSET | maire sad | up | tick@mayor ; heartbeat@Except
That's what the rule was ^for. It wasn't to protect the town. It was to protect my Nan. | place()/SUNSET | boulanger@-.5 sad ; maire@.5 sad | two | thud@rule ; hearts@Nan
Thirty-eight years. The whole town had been lying to a ^dad. | rue()/SUNSET | moi cry | cl | heartbeat@years ; sting@dad

And I thought about him, down there, with his ^lamp. | UND(*LP(0.75, -1.4, 0.9)) | kno@0,-1.4 walk | at 0,1.5,-1.4 4.6 | heartbeat@lamp ; bubbles
Every door in town. Every single ^night. "Does Maggie live here?" | UND(*DR(-2.4), *LP(0.8, -1.7, 0.9), B(0, -1.16, 0.62, 0.6, 0.05, 1.8, "#f0b81e")) | kno@0,-1.7 r180 reach | at 0,1.6,-2 4.4 | thud@Every ; thud@single ; heartbeat@Maggie ; bubbles
And every time she got scared, and she ^moved, he had to start all over again. | UND(*LP(0.75, -3.4, 0.9)) | kno@0,-3.4 walk | at 0,1.4,-3 6.4 | thud@scared ; heartbeat@moved ; heartbeat@start ; bubbles
Six ^times. | UND(*LP(0.0, -4.0, 0.9)) | | at 0,1.2,-4 4.2 | heartbeat ; sting@times ; bubbles

I ran home. It was ten to ^two. | nrue() | moi scared run | full | bell@two ; heartbeat
There was a taxi in front of our ^gate. | nrue(B(0, -1.4, 3.0, 0.8, 1.2, 0.3, "#ffd02a"), B(0.1, -1.4, 1.8, 0.7, 1.1, 1.1, "#ffe07a"), glow(0.1, -1.4, 0.6, 0.22, 0.3, 1.8, "#fff4c0", 1.2), *[B(x, -0.8, 0.55, 0.55, 0.15, 0, "#1a1a20") for x in (-0.95, 0.95)]) | | at 0,1.2,-1.4 5 | thud@taxi ; sting@gate
And Nan was in the hall, with her coat on, and a ^suitcase. | HAL(B(0.7, -1.7, 0.6, 0.5, 0.25, 0, "#7a4a2a")) | nan@-.05 scared | full | heartbeat@Nan ; thud@suitcase
"Get your things," she said. "We're ^moving." | HAL() | nan scared * | cl | thud@things ; sting@moving
''', '''
"No," I said. "Nan. He isn't here to take you. He's ^looking for you." | HAL() | moi cry * | cl | thud@No ; heartbeat@looking
"You don't know ^that." She had her hand on the suitcase. "I'm not waiting for the sea, Wes. I did that. I waited on that roof for two days." | HAL() | nan cry * | cl | heartbeat@that ; heartbeat@roof ; sting@days
Outside, the taxi honked, and it ^left. | HAL() | moi@-.45 worried look_around ; nan@.45 shocked | two | ding@honked ; thud@left
And the light under the door turned ^blue. | HAL(*DR(), glow(0, -3.45, 1.5, 0.2, 0.05, 0.0, "#3a9aff", 1.0), glow(0, -2.9, 1.5, 0.02, 1.0, 0.0, "#2a78d8", 0.5)) | | at 0,1.0,-3.4 4.4 | heartbeat@light ; sting@blue
We heard it come up the path. It went around the ^house. It went over the roof. | HAL() | moi@-.45 scared ; nan@.45 scared | two | heartbeat@path ; creak@house ; creak@roof
Then nothing. And then, ^boots. | HAL(*DR(), glow(0, -3.45, 1.5, 0.2, 0.05, 0.0, "#3a9aff", 1.0), glow(0, -2.9, 1.5, 0.02, 1.0, 0.0, "#2a78d8", 0.5)) | | at 0,1.0,-3.4 3.8 | heartbeat ; thud@boots ; thud
One. Two. ^Three. | HAL(*DR(), glow(0, -3.45, 1.5, 0.2, 0.05, 0.0, "#3a9aff", 1.0), glow(0, -2.9, 1.5, 0.02, 1.0, 0.0, "#2a78d8", 0.5)) | | at 0,1.3,-3.6 2.6 | thud@One ; thud@Two ; thud@Three ; shake@Three

Nan stopped ^breathing. | HAL() | nan scared | cl .8 | heartbeat@stopped ; heartbeat
"Sorry to bother you so late," said a voice, on the other ^side. "Does Maggie live here?" | HAL(*DR(), glow(0, -3.45, 1.5, 0.2, 0.05, 0.0, "#3a9aff", 1.0), glow(0, -2.9, 1.5, 0.02, 1.0, 0.0, "#2a78d8", 0.5)) | | at 0,1.4,-3.6 3 | heartbeat@voice ; sting@Maggie
It wasn't a scary voice. It was a ^tired one. | HAL() | moi sad | cl | heartbeat@scary ; heartbeat@tired
I didn't say anything. I just put my foot ^out. | HAL() | moi worried | up | tick@anything ; heartbeat@foot
And Nan got down, and she touched the ^knot. She found the little loop. | SHT("#f4f4f4") | | at 0,1.1,-0.9 2.4 | heartbeat@touched ; tick@loop ; hearts@loop
"He used to say that it's so the sea can't ^grab it," she whispered. | HAL() | nan cry * | cl .85 | heartbeat@sea ; hearts@grab
She stood up. She fixed her hair. She put her hand on the ^handle. | HAL(*DR()) | nan@0,-2.7 r180 neutral reach | full | tick@hair ; heartbeat@hand ; click@handle
Seventy-four ^years. | HAL() | nan cry | extreme | heartbeat ; heartbeat@years
And she ^opened it. | OPN() | | at 0,1.4,-3.6 4.4 | creak@opened ; magic@opened ; sting

The water didn't come in. It just stood there, in the doorway, like a ^curtain. | OPN() | nan@-.5,-2.2 amazed ; moi@.5,-2.2 amazed | two | magic@water ; chime@curtain
And he was behind ^it. | OPN(*LP(0.62, -3.3, 0.9)) | kno@0,-3.6 | at 0,1.6,-3.6 4 | heartbeat ; sting@it
He didn't look at Nan. He looked over her head. He was looking for somebody ^small. | OPN(*LP(0.62, -3.3, 0.9)) | kno@0,-3.6 look_around | at 0,1.8,-3.6 2.8 | heartbeat@Nan ; heartbeat@small
"I'm looking for my daughter, ma'am," he said. "She's six. She's only got one ^shoe on." | OPN() | kno@0,-3.6 sad | at 0,1.9,-3.6 2.2 | heartbeat@daughter ; heartbeat@six ; hearts@shoe
''', '''
Nan couldn't talk. She held up one ^finger. Like, wait. | HAL() | nan cry point_up | up | heartbeat@talk ; tick@finger
She went to her room, and she came back with the ^box. | BOXS() | | at 0,1.1,-0.95 2.8 | tick@room ; heartbeat@box
She put the little red shoe on the floor. And she put her old foot down, right ^next to it. | HAL(*SH(0.32, -1.5, 0.08, "#d8222a", .9), B(-0.12, -1.5, 0.36, 0.22, 0.62, 0.0, "#e8a0b0")) | | at 0.1,0.45,-1.5 2.4 | tick@shoe ; heartbeat@foot ; hearts@next
He looked at the shoe. He looked at ^her. | OPN() | kno@0,-3.6 | at 0,1.9,-3.6 2.4 | heartbeat@shoe ; heartbeat@her
And he pushed back his ^hood. | OPN() | dadh@0,-3.6 shocked | at 0,1.7,-3.6 2.6 | magic@pushed ; chime@hood
He had a face. He'd always had ^one. He was just looking down. He was thirty. He was younger than my teacher. | OPN() | dad@0,-3.6 worried | at 0,1.7,-3.6 2.4 | chime@face ; heartbeat@thirty ; boing@teacher
"Maggie," he said. "You got ^tall." | OPN() | dad@0,-3.6 cry * | at 0,1.7,-3.6 2.1 | heartbeat@Maggie ; hearts@tall
"You said you'd be right ^back," said Nan. | OPN() | nan@0,-2.2 cry * | cl | heartbeat@said ; hearts@back
"I know," he said. "But I ^found it." | OPN() | dad@0,-3.6 smile * | at 0,1.7,-3.6 2.1 | heartbeat@know ; ding@found ; hearts@found
And he opened his hand. It was a little red shoe. It was dry. He'd kept it dry, at the bottom of the sea, for seventy-four ^years. | SHT("#d8222a") | | at 0,1.1,-0.9 2.5 | magic@hand ; chime@red ; heartbeat@dry ; hearts@years

He tied it for her. It didn't fit. It hung on her big ^toe. Double knot. Loops inside. | OPN() | dad@.4,-2.4 smile sit ; nan@-.45,-2.2 laugh | full | boing@toe ; tick@Double ; hearts@Loops
"There," he said. "Now it's ^bedtime." | OPN() | dad@0,-2.6 smile * | cl | chime@There ; tick@bedtime
"Five more minutes," said my Nan. She was eighty. She was ^six. | OPN() | nan@0,-2.2 happy * | cl | ding@Five ; hearts@six
They sat on the porch, until five in the ^morning. She told him everything. He laughed at the crossword. | SEA(B(0, -0.3, 2.6, 0.5, 1.0, 0, "#c8b898"), *LP(1.0, 0.0, 0.6)) | nan@-.45,0 y.4 happy sit ; dad@.45,0 y.4 laugh sit | full 1.05 | chime@porch ; hearts@everything ; boing@crossword
And when the sun came up, the sea went down the hill. With the fish. And the ^whale. | rue()/MORNING | nan@-.45 smile wave ; moi@.45 smile wave | two | chime@sun ; magic@sea ; boing@whale
It's never come ^back. | POST() | pell@.7 happy cheer | full | tick@never ; confetti@back
Nan doesn't lock the door ^anymore. And there are two red shoes in the hall. | HAL(B(0, -2.0, 1.6, 0.08, 1.0, 0, "#8a6a3a"), *SH(-0.26, -1.9, 0.14, "#d8222a", .9), *SH(0.26, -1.9, 0.14, "#d8222a", .9))/INDOOR_WARM | | at 0,0.5,-1.9 2.6 | click@lock ; hearts@shoes
The mayor let his ^crab go. It came back. It lives there. | place(B(0.62, 0.3, 0.4, 0.2, 0.3, 0, "#e8432a"), B(0.38, 0.4, 0.14, 0.12, 0.14, 0.16, "#e8432a"), B(0.86, 0.4, 0.14, 0.12, 0.14, 0.16, "#e8432a")) | maire@-.2 love | full | boing@crab ; hearts@lives

And last night, at two o'clock, somebody ^knocked. Three times. On my window. | LIT() | moi shocked | up | bell@two ; thud@knocked ; thud@Three ; thud@times ; sting@window
There was nobody ^there. There was just a glove. My blue glove. I lost it in first grade. | CL(B(0, -1.0, 2.2, 0.1, 1.2, 0.72, "#a8784a"), B(0, -0.9, 0.5, 0.56, 0.16, 0.86, "#3a7ae0"), *[B(-0.19 + 0.125 * i, -0.9, 0.1, 0.24, 0.14, 1.4, "#3a7ae0") for i in range(4)], B(0.34, -0.9, 0.12, 0.26, 0.14, 1.0, "#3a7ae0", rz=-35)) | | at 0,1.2,-0.9 2.6 | heartbeat@nobody ; ding@glove ; chime@grade
I think he likes ^finding things. | LIT() | moi happy | cl | hearts@finding ; chime
Subscribe. And tell me: what did you lose, that you'd like to get ^back? | rue() | moi@-.45 happy wave ; nan@.45 happy wave | two | "WHAT DID YOU LOSE?"@what ; ding@lose ; hearts@back
''']
run = chapters("tide", CH, "In this town, the sea comes at night 🌊 | Full Story")
