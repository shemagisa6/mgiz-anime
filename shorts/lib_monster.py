import sys, os, random, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#e8b48a", "shirt": "#ff9ac0", "shirt_detail": "stripes", "shirt2": "#fff4f8", "pants": "#6ab0e8", "shoes": "#f4f4f4", "hair": {"style": "bob", "color": "#a8482a"}, "freckles": True}, ("#a8482a", "ponytail", "#4a8ac0"),
     abe={"skin": "#6a4028", "shirt": "#ff7a2a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#2a3a5a", "shoes": "#e8e8f0", "hair": {"style": "short", "color": "#140e0a"}, "kid": True, "glasses": True},
     nor={"skin": "#8a5ad8", "shirt": "#7a4ac8", "pants": "#6a3eb4", "shoes": "#5a329c", "hands": "#a87af0", "hair": {"style": "messy", "color": "#5a329c"}, "hat": {"type": "horns", "color": "#ffe0a0"}},
     nortie={"skin": "#8a5ad8", "shirt": "#f4f4f4", "shirt_detail": "tie", "shirt2": "#d83a3a", "pants": "#6a3eb4", "shoes": "#5a329c", "hands": "#a87af0", "hair": {"style": "messy", "color": "#5a329c"}, "hat": {"type": "horns", "color": "#ffe0a0"}},
     insp={"skin": "#5aa85a", "shirt": "#2a2a34", "shirt_detail": "tie", "shirt2": "#e8c040", "pants": "#22222a", "shoes": "#14141a", "hands": "#6ac06a", "hat": {"type": "horns", "color": "#e8e0c0"}, "glasses": True, "hair": {"style": "sidepart", "color": "#2a5a2a"}},
     mon1={"skin": "#e85a4a", "shirt": "#c8402e", "pants": "#a83222", "shoes": "#7a2014", "hands": "#ff7a6a", "hat": {"type": "horns", "color": "#fff0d0"}, "hair": {"style": "spiky", "color": "#8a2014"}},
     mon2={"skin": "#4ab8c8", "shirt": "#3a98a8", "pants": "#2a7888", "shoes": "#1a5866", "hands": "#6ad8e8", "hat": {"type": "horns", "color": "#fff0d0"}, "hair": {"style": "long", "color": "#1a6878"}},
     mon3={"skin": "#a8c83a", "shirt": "#88a82a", "pants": "#6a861e", "shoes": "#4a6014", "hands": "#c8e85a", "hat": {"type": "horns", "color": "#fff0d0"}, "hair": {"style": "messy", "color": "#4a6014"}})
def QT(x=0, z=-3.0, s=1.0, y=0.0, mouth=False):  # the Quiet: a black shape with two white eyes
    b = lambda dx, dy, w, h, d, c="#04040a": B(x + dx * s, z, w * s, h * s, d * s, y + dy * s, c)
    r = [b(0, 0, 1.0, 1.5, .6), b(0, 1.45, .8, .5, .5), b(-.62, .1, .3, 1.2, .3), b(.62, .1, .3, 1.2, .3)]
    r += [glow(x + k * .19 * s, z + .28 * s, .13 * s, .13 * s, .04, y + 1.62 * s, "#ffffff", 1.3) for k in (-1, 1)]
    return r + ([B(x, z + .28 * s, .4 * s, .05 * s, .04, y + 1.45 * s, "#3a3a4a")] if mouth else [])
def BED(*p, **k): return LIT(*p, **k)
def UB(*p, eyes_=True):  # low camera, under a bed
    return dict(type="room", style="hall", furnish=False, night=True, wall="#33405e", floor="#5a3a28", window_x=30, pieces=[B(0, -2.8, 2.4, 0.22, 2.4, 0.75, "#6a4228"), B(0, -2.8, 2.3, 0.35, 2.3, 0.97, "#3a6ad0"), B(-1.1, -1.75, 0.16, 0.8, 0.16, 0, "#5a3620"), B(1.1, -1.75, 0.16, 0.8, 0.16, 0, "#5a3620"), B(0, -3.9, 2.4, 0.75, 0.1, 0, "#07070c")] + ([glow(k * 0.16, -2.6, 0.13, 0.13, 0.04, 0.36, "#ffffff", 1.3) for k in (-1, 1)] if eyes_ else []) + list(p))
def OFF(*p, **k): return dict(type="room", style="school", furnish=False, night=True, wall="#6a7a5a", floor="#5a5a4a", window_x=30, pieces=[B(0, -4.1, 5.4, 0.7, 0.08, 2.5, "#2a3a2a"), TXT("MONSTER JOB CENTER", 0, -4.0, 2.85, 4.4, 0.42, "#ffe070"), *p], **k)
def BOX(x=0, z=-1.4, o=False): return [B(x, z, 1.3, 1.3, 0.9, 0, "#b07a42"), B(x, z + 0.46, 1.3, 0.12, 0.03, 0.6, "#e8d8b0"), TXT("MONSTER", x, z + 0.49, 1.02, 1.1, 0.26, "#5a2a1a"), TXT("KEEP AWAY FROM LIGHT", x, z + 0.49, 0.32, 1.1, 0.12, "#5a2a1a")] + ([] if o else [B(x, z, 1.34, 0.06, 0.94, 1.3, "#8a5a2c")])
FORM = lambda *ls, **k: paper(list(ls), **k)
LOOKS = {"UB": "NIGHT", "OFF": "INDOOR_COOL", "BED": "DARK", "VIDE": "DARK"}
ZS = {"UB": -0.9, "OFF": -2.0, "BED": -1.7}
CH = ['''
In this town, when you turn seven, you get a ^monster. | LIT(*BOX(0, -1.2, True)) | nor@0,-1.95 y.08 happy | at 0,1.25,-1.4 4.2 | hook "IT'S A MONSTER!" ; pop@monster ; confetti@monster
It comes in a box. It goes under your ^bed. | UB() | | at 0,0.6,-2.2 3.4 | tick@box ; sting@bed
And every night, at nine, it has to ^scare you. That's its job. | LIT() | mon1@0,-1.7 angry reach | up | bell@nine ; sting@scare ; shake@scare
One scare. One scream. You sign the ^paper. Good night. | FORM("1 SCARE", "1 SCREAM", "SIGN HERE") | | at 0,1.3,-1.0 2.7 | tick ; tick@scream ; ding@paper
My friend Abe has a ^great one. It drips. | LIT(P("bed", 0, -3)) | abe@-.55 proud ; mon2@.55 angry | two | ding@great ; boing@drips
The mayor's still got his. He's ^fifty-four. | LIT() | maire embarrassed * | up | tick ; boing@He's
There's only one ^rule. | LIT() | maman worried * point_up | up | heartbeat@rule
You can never be not scared. Not three nights in a ^row. | FORM("NOT SCARED", "x3", "= FIRED", ink="#c82a2a") | | at 0,1.3,-1.0 2.7 | thud ; thud@scared ; sting@row

I'm Lou. On Monday, I turned ^seven. | LIT(*cake(0, -1.0, 0.0, 1.5, 7)) | moi@0,-1.7 happy cheer | full | chime ; confetti@seven
And there was a box in my room. With little holes. It was ^sneezing. | LIT(*BOX()) | moi@1.15,-1.6 amazed r-40 | at 0.2,1.1,-1.4 3.8 | tick@box ; boing@sneezing
I opened ^it. | LIT(*BOX(0, -1.2, True)) | nor@0,-1.95 y.08 scared | at 0,1.4,-1.2 3.0 | creak ; pop@it
"Sorry," said the monster. "Could you maybe leave the ^light on?" | LIT(*BOX(0, -1.2, True)) | nor@0,-1.95 y.08 worried * | at 0,1.5,-1.2 2.4 | tick ; boing@light
His name was ^Norbert. | LIT() | nor embarrassed wave | up | chime@Norbert
He was six feet tall. He had horns. And he was ^scared of the dark. | LIT() | nor scared shiver | up | thud@tall ; thud@horns ; boing@scared
And of spoons. And balloons. And ^me, a little bit. | LIT() | nor@-.5 worried ; moi@.45 confused | two | tick@spoons ; pop@balloons ; boing@me
"It's my first ^job," he said. | LIT() | nor smile * | cl | ding@job ; hearts@job
Then the clock said ^nine. | LIT() | moi worried | cl | bell@nine ; heartbeat
"Okay," said Norbert. "Here we go. Get ^ready." | LIT() | nor determined * | cl | heartbeat@go ; heartbeat@ready
"^Boo. Please." | LIT() | nor embarrassed reach | up | boing@Boo ; "BOO (PLEASE)"@Boo
''', '''
I laughed so hard, I fell off the ^bed. | LIT() | moi laugh laugh | cl | chime ; boing@bed
Norbert took out a little paper. He wrote: "Not scared. ^One." | FORM("NOT SCARED", "1") | | at 0,1.3,-1.0 2.6 | tick@paper ; thud@One
"It's fine," he said. "I've got two more ^nights." | LIT() | nor worried * | cl | heartbeat@nights
So on Tuesday, we ^trained. | LIT() | moi@-.6 determined point ; nor@.55 determined | two | ding@trained
"Show me your ^teeth," I said. | LIT() | moi determined * | cl | tick
He showed me. He'd just ^brushed them. They were beautiful. | LIT() | nor happy | cl .85 | chime@brushed ; sparkles@brushed ; boing@beautiful
"Say something ^horrible." | LIT() | moi smug * | cl | tick@horrible
He thought about it for a long time. "^Homework," he whispered. | LIT() | nor scared * | cl .9 | heartbeat ; sting@Homework
Okay. That one was pretty ^good. | LIT() | moi surprised nod | up | boing@good
But at nine o'clock, he hid in my closet, and he got ^stuck. | LIT(B(0, -2.6, 1.5, 2.3, 0.5, 0, "#6a4228")) | nor@0,-2.2 sad | full | bell@nine ; thud@closet ; boing@stuck
"Not scared," he wrote. "^Two." | FORM("NOT SCARED", "2") | | at 0,1.3,-1.0 2.6 | tick ; thud@Two

On Wednesday, I made a ^plan. | LIT() | moi smug think | up | ding@plan
"You say boo. I scream. I'll ^fake it. Nobody will know." | LIT() | moi@-.55 smug * ; nor@.55 worried | two | tick@boo ; tick@scream ; heartbeat@fake
Nine o'clock. "^Boo," said Norbert. | LIT() | nor worried reach | up | bell@Nine ; boing@Boo
"AAAAH!" I ^yelled. I was amazing. | LIT() | moi scared reach | up | sting@yelled ; shake@yelled ; ding@amazing
And from under the bed, somebody started ^clapping. Slowly. | UB() | | at 0,0.6,-2.2 3.0 | thud ; thud@clapping ; thud@Slowly
It was the ^Inspector. | LIT() | insp@0,-1.7 bored | up | thud@Inspector ; sting
"I've heard forty thousand ^screams," he said. "That was a sneeze." | LIT() | insp bored * | cl | heartbeat ; boing@sneeze
He took Norbert's paper. And he stamped ^it. | FORM("NOT SCARED", "3", "FIRED", ink="#c82a2a") | | at 0,1.3,-1.0 2.6 | tick ; thud@it ; shake@it
Norbert picked up his little ^suitcase. | LIT(B(0.62, -1.4, 0.5, 0.4, 0.2, 0.3, "#a8683a")) | nor sad | full | heartbeat@suitcase
"You were my favorite kid," he said. "You were my only ^kid." | LIT() | nor cry * | cl | heartbeat@favorite ; heartbeat@kid
And he was ^gone. | LIT() | moi cry | cl | heartbeat ; sting@gone
''', '''
That night, there was nobody under my ^bed. | UB(eyes_=False) | | at 0,0.6,-2.2 3.4 | heartbeat@bed
I'd never slept so ^badly. | LIT() | moi@0,-2.7 y.55 worried lie | bed | tick ; heartbeat@badly
And at three in the morning, I heard ^breathing. | LIT() | moi@0,-2.7 y.55 scared lie | bed | heartbeat ; heartbeat ; sting@breathing
"^Norbert?" I said. | LIT() | moi@0,-2.4 y.42 surprised sit | up | chime@Norbert
I looked under the ^bed. | UB() | | at 0,0.5,-2.4 2.4 | heartbeat ; sting@bed
It wasn't ^Norbert. | UB() | | at 0,0.45,-2.6 1.5 | sting@Norbert ; shake@Norbert
In the morning, one of my socks was ^missing. | LIT() | moi confused | up | tick@socks ; thud@missing
The next night, my slippers. The night after, my night ^light. | LIT() | moi worried look_around | up | tick@slippers ; click@light
Then it took the smell of my ^pillow. Then the end of my favorite song. | LIT() | moi sad | cl | magic@pillow ; heartbeat ; sting@song
I tried to hum it for Abe. I got to the middle, and there was just... ^nothing. | rue() | moi@-.5 worried ; abe@.5 confused | two | chime@hum ; heartbeat ; sting@nothing
And every time, the thing under my bed was a little bit ^bigger. | UB(*QT(0, -2.5, 0.42), eyes_=False) | | at 0,0.5,-2.6 2.0 | heartbeat ; heartbeat@time ; sting@bigger

I told ^Grandpa. He put down his coffee. | KI() | papi shocked | up | tick ; thud@coffee
"You ^lost your monster?" he said. | KI() | papi scared * | cl | sting@lost
"They're not there to ^scare you, Lou. That's just how they keep you in bed." | KI() | papi worried * | cl | heartbeat ; heartbeat@bed
"Under every bed in this town, there's a ^door." | UB(B(0, -3.8, 1.3, 0.7, 0.05, 0, "#8a2a2a"), B(0.45, -3.75, 0.1, 0.1, 0.05, 0.3, "#e8c050"), eyes_=False) | | at 0,0.5,-2.6 2.4 | creak ; sting@door
"And the monsters ^stand in front of it." | UB(B(0, -3.8, 1.3, 0.7, 0.05, 0, "#8a2a2a"), eyes_=False) | nor@0,-3.2 y-1.0 determined | at 0,0.5,-2.6 2.6 | thud@stand
"What's behind the ^door?" I asked. | KI() | moi worried * | cl | heartbeat@door
He looked at the window. He talked very ^low. | KI() | papi scared | cl .9 | heartbeat@window ; heartbeat@low
"We call it the ^Quiet." | VIDE(*QT(0, -3.0, 1.0)) | | at 0,1.3,-3 3.6 | thud@Quiet ; sting
"It's made of all the times somebody said they weren't ^scared. And it wasn't true." | VIDE(*QT(0, -3.0, 1.0)) | | at 0,1.6,-3 2.2 | heartbeat ; heartbeat@scared ; sting@true
''', '''
I had to get Norbert ^back. | LIT() | moi determined | up | thud@back
Abe asked his monster where the fired ones ^go. | LIT() | abe@-.55 worried * r20 ; mon2@.55 confused | two | tick ; tick@fired
It dripped for a while. Then it pointed at the ^sewer. | rue(B(0, 0.1, 1.2, 0.04, 1.0, 0, "#2a2a30"), *[B(-0.4 + 0.2 * i, 0.1, 0.06, 0.05, 0.9, 0.02, "#5a5a64") for i in range(5)])/NIGHT | | at 0,0.4,0 3.2 | tick ; creak@sewer
The Monster Job Center is under the ^bank. | OFF() | mon1@-1.2 bored ; mon3@0 sad ; mon2@1.2 bored | two 1.1 | bell ; ding@bank
There was a line. There was a really ^long line. | OFF() | mon3@-.55 sleepy ; mon1@.55 bored cross_arms | two | tick@line ; boing@long
"What did you do before?" asked the lady. "I lived in a ^closet," said a red one. | OFF() | mon1 sad * | cl | tick ; boing@closet
And at the end of the line, there was ^Norbert. In a tie. | OFF() | nortie@0 embarrassed wave | up | chime@Norbert ; boing@tie
"They gave me a new job," he said. "I'm a ^rug." | SHOP(B(0, -0.9, 2.0, 0.08, 1.2, 0, "#7a4ac8")) | nortie@0,-1.6 sad * | full | tick ; boing@rug
"Come ^home," I said. | OFF() | moi worried * | cl | heartbeat@home
"I can't. I'm a bad ^monster. I'm scared of everything." | OFF() | nortie sad * | cl | heartbeat@bad ; heartbeat@everything
"I ^know," I said. "It's my favorite thing about you." | OFF() | moi smile * | cl | chime ; hearts@favorite

We were almost at the door when the TV turned ^on. | OFF(B(0, -3.6, 1.6, 1.0, 0.12, 1.2, "#14141a"), B(0, -3.52, 1.4, 0.8, 0.04, 1.3, "#6a9ad0")) | | at 0,1.6,-3.6 3.0 | click@on
It was the ^mayor. | place() | maire proud * | up | ding@mayor
"My monster made me cry last night," he said. "In front of my ^wife." | place() | maire angry * | cl | tick ; boing@wife
"So, starting tonight, this town is not afraid of ^anything! All monsters are fired!" | place() | maire proud * cheer | up | sting@anything ; confetti@fired
Every monster in the room stood ^up. | OFF() | mon1@-1.0 shocked ; mon2@0 shocked ; mon3@1.0 shocked | two | thud@up
"All of ^them?" said Norbert. | OFF() | nortie scared * | cl | heartbeat@them
"But who's going to watch the ^doors?" | OFF() | nortie scared * | cl .85 | heartbeat ; sting@doors ; shake@doors
''', '''
Nine o'clock. For the first time in two hundred years, nobody ^screamed. | nplace(hour=9, minute=0) | | HORL | bell ; heartbeat ; sting@screamed
It was so ^quiet. | nrue() | | at 0,1.8,-2 5.4 | heartbeat@quiet
"See?" said the mayor. "Nobody's ^afraid here!" | nrue() | maire proud * hands_hips | up | tick ; heartbeat@afraid
Under his bed, a door ^opened. | UB(B(0, -3.8, 1.3, 0.7, 0.05, 0, "#020206"), B(0.95, -3.7, 0.1, 0.7, 0.5, 0, "#8a2a2a"), eyes_=False) | | at 0,0.5,-2.6 2.4 | creak@opened ; sting
And under the baker's bed. And under my ^teacher's bed. | UB(*QT(0, -2.5, 0.36), eyes_=False) | | at 0,0.5,-2.6 2.2 | creak ; creak@teacher's ; heartbeat
Every single ^one. | VIDE(*QT(-1.6, -3.4, .8), *QT(0, -3.2, .9), *QT(1.6, -3.4, .8)) | | at 0,1.3,-3 4.2 | creak ; sting@one
First, the lights went ^out. | nrue() /DARK | | at 0,1.8,-2 5.0 | click@lights ; thud@out
Then the ^sounds. The clocks. The dogs. The wind. | nplace(hour=9, minute=5)/DARK | | HORL | tick@clocks ; heartbeat@wind
I ^yelled, and nothing came out. | nrue() | moi scared reach | up | heartbeat@nothing
And in the middle of the square, all those little shadows walked into ^each other. | nplace(*QT(-1.2, -1.2, .7), *QT(0, -1.0, .8), *QT(1.2, -1.2, .7)) | | at 0,1.1,-1 4.4 | thud ; thud@shadows ; thud@each
You know when you turn off the TV, and the room feels ^bigger? It looked like that. | nplace(*QT(0, -1.0, 1.1)) | | at 0,1.2,-1 3.6 | click ; heartbeat@bigger
And they stood ^up. | nplace(*QT(0, -3.0, 2.6)) | | at 0,2.9,-2 7.6 | thud@up ; sting ; shake@up
It was taller than the ^clock tower. | nplace(*QT(0, -3.0, 2.6)) | | at 0,4.2,-3 3.6 | heartbeat ; sting@tower
"I'm not afraid of ^you!" shouted the mayor. | nplace() | maire scared * | cl | heartbeat ; sting@you
He'd never been more scared in his whole ^life. You could see it from the bakery. | nplace() | maire scared shiver | full | heartbeat ; boing@bakery
And it ^grew. | nplace(*QT(0, -3.4, 3.4)) | | at 0,3.7,-2 9.6 | thud@grew ; shake@grew
"Me neither!" yelled the ^baker. It grew again. | nplace() | boulanger scared * | cl | thud@baker ; thud@again ; shake@again
The whole town was being brave. And it was eating ^all of it. | nplace(*QT(0, -3.4, 3.6, mouth=True)) | | at 0,5.4,-3 4.0 | heartbeat@brave ; sting@all
"Stop ^talking!" yelled Grandpa. But nobody ever listens to Grandpa. | nrue() | papi scared * wave | up | sting@talking ; boing@listens
It bent down. It opened its hand. And it picked up the ^mayor like a potato. | nplace(*QT(0, -3.4, 3.2), B(0.9, -1.4, 0.9, 0.5, 0.7, 2.1, "#04040a")) | maire@.9,-1.3 y2.4 scared | at 0.4,3.4,-1.6 4.6 | thud@hand ; thud@mayor ; boing@potato
''', '''
"^Run!" said Abe. Well, his mouth said it. | nrue() | abe scared * run | up | thud@Run ; tick
We hid behind the fountain. Me, Abe, Norbert, and ^one drippy guy. | nplace() | moi@-1.2 scared ; abe@-.4 scared ; nor@.5 scared ; mon2@1.4 scared | two 1.15 | tick ; boing@drippy
"You have to scare ^it," I said. "You're a monster." | nplace() | moi@-.55 determined * r20 ; nor@.55 scared | two | heartbeat ; ding@monster
"I can't even scare a ^spoon," said Norbert. | nplace() | nor scared * | cl | boing@spoon
"Then who's going to do it?" Everybody looked at everybody's ^shoes. | nplace() | abe@-1.0 embarrassed bow ; moi@0 worried ; mon2@1.0 embarrassed bow | two | tick ; boing@shoes
So I went ^myself. | nplace() | moi determined | up | thud@myself
I stood in front of it. I made ^fists. "I'M NOT SCARED OF YOU!" | nplace() | moi angry * | cl | thud@fists ; sting@SCARED ; shake@SCARED
It got so big, I couldn't see its ^eyes anymore. | nplace(*QT(0, -3.6, 4.6)) | | at 0,3.0,-2 7.0 | thud ; thud@big ; sting@eyes
A hand came down. As big as a ^house. | nplace(B(0, -1.6, 3.4, 0.7, 2.2, 2.4, "#04040a"), *[B(-1.3 + 0.86 * i, -0.2, 0.6, 0.6, 1.0, 2.3, "#04040a") for i in range(4)]) | moi@0,-0.6 scared | full 1.05 | heartbeat ; sting@house
And then, behind me, a very small voice said: "^Excuse me." | nplace() | nor scared * wave | up | heartbeat ; boing@Excuse
It was ^Norbert. His knees were shaking. | nplace() | nor scared shiver | full | tick ; tick@knees
The worst monster in the history of ^monsters. In a tie. Walking toward it. | nplace(*QT(1.6, -3.0, 2.6)) | nortie@-1.4 >0.2,0 scared tiptoe | at 0.2,1.8,-0.6 5.4 | thud ; boing@tie ; heartbeat@toward
"I'm ^scared," he said. | nplace() | nor scared * | cl | heartbeat@scared
The hand ^stopped. | nplace(*QT(0, -3.4, 3.6)) | | at 0,5.4,-3 4.0 | thud@stopped ; heartbeat
"I'm scared of the dark. I'm scared of spoons. I'm scared you're going to ^eat me." | nplace() | nor scared * | cl .9 | tick@dark ; boing@spoons ; heartbeat@eat
And the Quiet got... ^smaller. | nplace(*QT(0, -3.2, 2.8)) | | at 0,3.0,-2 8.0 | pop@smaller ; chime
Just a little. But I ^saw it. | nplace() | moi amazed | cl | heartbeat ; ding@saw
"Norbert," I whispered. "Do the ^balloons." | nplace() | moi happy * | cl | chime ; pop@balloons
"I am SO scared of ^balloons!" he screamed. | nplace() | nor scared * reach | up | pop ; pop@balloons ; shake@balloons
^Pop. It lost a whole floor. | nplace(*QT(0, -3.0, 2.0)) | | at 0,1.9,-2 6.0 | pop@Pop ; chime@floor
''', '''
It's not made of ^fear. It's made of fear nobody said out loud. | nplace(*QT(0, -3.0, 2.0)) | | at 0,2.8,-3 3.8 | heartbeat@fear ; chime@loud
So I turned around. The whole town was hiding behind the ^bakery. | nrue() | boulanger@-1.0 scared ; mamie@0 scared ; prof@1.0 scared | two | tick ; tick@bakery
"Tell it what you're ^scared of!" I yelled. "For real!" | nplace() | moi determined * wave | up | sting@scared ; ding@real
Nobody ^moved. | nrue() | boulanger@-1.0 embarrassed ; mamie@0 worried ; prof@1.0 embarrassed | two | heartbeat
It's really hard to say, when everybody's ^looking. | nrue() | prof embarrassed | cl | heartbeat@looking
Then Grandpa put his ^hand up. | nrue() | papi sad point_up | up | chime@hand
"I'm scared I'll forget your ^names," he said. | nrue() | papi cry * | cl | heartbeat ; hearts@names
^Pop. | nplace(*QT(0, -2.8, 1.6)) | | at 0,1.6,-2 5.2 | pop ; chime
"I'm scared my bread isn't that ^good," said the baker. | nrue() | boulanger sad * | cl | heartbeat@good
"I'm scared of ^recess," said my teacher. | nrue() | prof scared * | cl | boing@recess
"I'm scared nobody likes me," said Abe. "I just ^talk a lot." | nrue() | abe sad * | cl | heartbeat@likes ; hearts@talk
Pop. Pop. ^Pop. | nplace(*QT(0, -2.4, 1.1)) | | at 0,1.1,-2 4.0 | pop ; pop ; pop
"I'm scared of losing Lou," said ^Mom. | nrue() | maman cry * | cl | heartbeat@losing ; hearts@Mom
I didn't know that. I thought moms weren't scared of ^anything. | nrue() | moi cry | cl | heartbeat@that ; chime@anything
And up in the air, a tiny voice said: "I'm scared of my ^mother." | nplace() | maire@0,0 scared * | cl | heartbeat ; boing@mother
"I can ^hear you, Gerald," said his mother. | nrue() | mamie bored * hands_hips | up | thud@hear ; boing@Gerald
^POP. | nplace(*QT(0, -1.0, 0.3)) | | at 0,0.5,-1 2.4 | pop@POP ; flash@POP ; chime
And there it was. On the ground. As big as a ^mouse. | nplace(*QT(0, -0.6, 0.2)) | | at 0,0.25,-0.6 1.3 | tick@ground ; boing@mouse
It looked at us. All of us. And it started to ^cry. | nplace(*QT(0, -0.6, 0.2), B(-0.05, -0.53, 0.02, 0.06, 0.01, 0.26, "#8ad0ff"), B(0.05, -0.53, 0.02, 0.06, 0.01, 0.26, "#8ad0ff")) | | at 0,0.27,-0.6 0.9 | heartbeat@us ; ding@cry
''', '''
Norbert sat down next to ^it. | nplace(*QT(-0.75, 0.1, 0.24)) | nor@.1,-0.2 y-.35 sad | at 0,0.9,0 3.4 | tick ; heartbeat@it
"First time out?" he asked. "Me too. It's ^horrible, right?" | nplace() | nor smile * | cl | chime ; boing@horrible
He gave it his ^night light. | nplace(*QT(0, -0.6, 0.24), glow(0.3, -0.5, 0.12, 0.18, 0.12, 0.02, "#ffd080", 1.8)) | | at 0,0.35,-0.6 1.6 | click@night ; magic@light ; hearts@light
And the clocks started again. And the dogs. And the ^wind. | nplace(hour=9, minute=30) | | HORL | tick ; tick@dogs ; chime@wind

The mayor signed a new ^law. "Monsters are back. And everybody's allowed to be scared." | place() | maire embarrassed * point_up | up | bell@law ; ding@back ; chime@scared
He was still holding his mom's ^hand. | place() | maire@-.5 embarrassed ; mamie@.5 proud | two | boing@hand
The Inspector came back to my ^room. He had a paper for Norbert. | LIT() | insp@-.6 bored * ; nor@.6 worried | two | thud@Inspector ; tick@paper
"Head of ^Monsters," it said. | FORM("NORBERT", "HEAD OF", "MONSTERS") | | at 0,1.3,-1.0 2.6 | ding@Head ; confetti@Monsters
Norbert read it twice. Then he gave it ^back. | LIT() | nor smile headshake | up | heartbeat ; tick@back
"No, thank you," he said. "I've already got a ^kid." | LIT() | nor love * | cl | chime ; hearts@kid
We wrote our own ^contract. One boo. One hug. No spoons. | FORM("1 BOO", "1 HUG", "NO SPOONS") | | at 0,1.3,-1.0 2.7 | ding@contract ; hearts@hug ; boing@spoons
And under my bed, there's a ^shoebox now. | UB(B(0, -2.2, 0.8, 0.3, 0.5, 0, "#e8a04a"), *QT(0, -2.2, 0.2, y=0.26), eyes_=False) | | at 0,0.45,-2.2 2.0 | tick ; chime@shoebox
With holes in it. It's still a bit scared of ^people. | UB(B(0, -2.2, 0.8, 0.3, 0.5, 0, "#e8a04a"), *QT(0, -2.2, 0.2, y=0.26), eyes_=False) | | at 0,0.5,-2.2 1.3 | boing@people
Every night, at nine, Norbert leans over it, very ^gently. | LIT() | nor love bow | up | bell@nine ; hearts@gently
"^Boo," he says. "Please." | LIT() | nor happy * | cl | boing@Boo ; hearts@Please

So, tonight, before you sleep, say it out ^loud. | VIDE() | moi@0,-2.4 smile * | up | heartbeat ; ding@loud
Or write it in the ^comments. What are you scared of? | VIDE() | moi@0,-2.4 worried * | cl | ding@comments ; "WHAT SCARES YOU?"@scared
It gets smaller. I ^promise. | VIDE() | moi@0,-2.4 happy * | cl | pop@smaller ; chime@promise
And if you hear something under your bed... be ^nice. | UB() | | at 0,0.6,-2.2 3.2 | heartbeat ; sting@nice
It's probably his first ^day. | UB(*BOX(0, -1.0, True)) | mon3@0,-1.75 y.08 embarrassed wave | at 0,1.3,-1.0 3.6 | pop@first ; boing@day
''']
run = chapters("monster", CH, "In this town, every kid gets a monster 👹 | Full Story")
