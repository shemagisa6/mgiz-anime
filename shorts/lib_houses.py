import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#2a9a8a", "shirt_detail": "stripes", "shirt2": "#f4e070", "pants": "#4a3a2a", "shoes": "#e8503a", "hair": {"style": "messy", "color": "#2a1a10"}}, ("#2a1a10", "bun", "#d86a4a"),
     mia={"skin": "#f0c8a0", "shirt": "#ff8ac0", "shirt_detail": "heart", "shirt2": "#ffffff", "pants": "#6a4ab0", "shoes": "#ffd23a", "hair": {"style": "pigtails", "color": "#2a1a10"}, "kid": True, "scale": .62, "fscale": .75},
     june={"skin": "#8a5a3a", "shirt": "#7a4aa0", "shirt_detail": "collar", "shirt2": "#f0e0f8", "pants": "#3a2a4a", "hair": {"style": "bun", "color": "#e8e8ec"}, "glasses": True},
     walt={"skin": "#7a4a2e", "shirt": "#c84a3a", "shirt_detail": "buttons", "shirt2": "#f4e0c0", "pants": "#3a3a4a", "hair": {"style": "short", "color": "#d8d8dc"}, "mustache": True})
def HF(c="#e8d8b8", eye=None, mouth=0.0, n="7", *p):   # the front of a house: windows = eyes, door = mouth
    a = [B(0, -3.4, 4.4, 3.5, 1.6, 0, c), B(0, -3.4, 4.9, 0.3, 2.0, 3.5, "#7a3a34"), B(0, -3.4, 3.4, 0.4, 1.8, 3.8, "#7a3a34"), B(0, -3.4, 1.8, 0.4, 1.6, 4.2, "#7a3a34"), B(0, -2.56, 1.24, 2.04, 0.08, 0, "#4a2a1e"), B(0, -2.5, 1.0, 1.9, 0.06, 0, "#12060a" if mouth else "#a8503a"), TXT(n, 0, -2.44, 2.12, 0.6, 0.26, "#2a1a1a")]
    for x in (-1.35, 1.35): a += [B(x, -2.56, 0.96, 0.96, 0.06, 1.75, "#f4ecd8"), glow(x, -2.5, 0.78, 0.78, 0.05, 1.84, eye, 1.1) if eye else B(x, -2.5, 0.78, 0.78, 0.05, 1.84, "#6a9ac0")]
    if eye: a += [B(x, -2.45, 0.2, 0.42, 0.04, 1.98, "#1a0a0a") for x in (-1.35, 1.35)]
    if mouth: a += [B(-0.36 + 0.24 * i, -2.44, 0.16, 0.2, 0.05, 1.7, "#fff8e8") for i in range(4)] + [B(-0.36 + 0.24 * i, -2.44, 0.16, 0.16, 0.05, 0.02, "#fff8e8") for i in range(4)] + [B(0, -1.9, 0.86, 0.05, 1.3, 0.01, "#c8303a")]
    return a + list(p)
H7 = lambda *p: rue(*HF("#e8d8b8", None, 0, "7", *p)); N7 = lambda *p: nrue(*HF("#e8d8b8", "#ffc040", 1, "7", *p)); Q7 = lambda *p: nrue(*HF("#e8d8b8", None, 0, "7", *p))
D13 = lambda *p: rue(*HF("#5a5a6a", None, 0, "13", *[B(0, -2.4, 1.7, 0.2, 0.05, y, "#8a6a44", rz=r) for y, r in ((0.5, .2), (1.0, -.2), (1.5, .15))], *p)); N13 = lambda *p: nrue(*HF("#4a4a5a", "#ff5040", 1, "13", *p))
SOF = lambda x=0, z=-2.6, c="#5a7ab0": [B(x, z, 2.2, 0.45, 0.9, 0, c), B(x, z - 0.4, 2.2, 0.7, 0.25, 0.4, c), B(x - 1.05, z, 0.25, 0.7, 0.9, 0, c), B(x + 1.05, z, 0.25, 0.7, 0.9, 0, c)]
SAL = lambda *p, **k: R("home", *p, bare=True, wall="#d8c8a0", window_x=-3.0, **k); SALN = lambda *p, **k: SAL(*p, night=True, **k)
JUNK = [B(-2.6, -3.8, 0.8, 0.8, 0.7, 0, "#8a6a44"), B(-2.4, -3.7, 0.6, 0.5, 0.5, 0.8, "#c84a3a"), B(2.6, -3.8, 0.9, 1.1, 0.7, 0, "#5a7a5a"), B(2.5, -3.7, 0.5, 0.4, 0.5, 1.1, "#e0b040"), B(-1.7, -4.0, 0.5, 1.4, 0.4, 0, "#6a5a7a"), B(1.7, -4.0, 0.5, 0.7, 0.4, 0, "#4a8ab0"), B(1.7, -4.0, 0.3, 0.5, 0.3, 0.7, "#e8e0d0")]
BEL = lambda *p, **k: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#8a3a44", wall_texture="plaster", floor="#5a2430", pieces=[B(x, -4.3, 0.3, 4.0, 0.3, 0, "#b85a60") for x in (-3.1, -1.05, 1.05, 3.1)] + [glow(x, -4.2, 0.24, 0.24, 0.2, 2.9, "#ffb060", 1.0) for x in (-2.1, 0, 2.1)] + JUNK + list(p), **k)
LOOKS = {"H7": "DAY_SUN", "D13": "OVERCAST", "N7": "NIGHT", "N13": "NIGHT", "Q7": "NIGHT", "SAL": "INDOOR_WARM", "SALN": "DARK", "BEL": "INDOOR_WARM"}
ZS = dict(H7=-0.6, D13=-0.6, N7=-0.6, N13=-0.6, Q7=-0.6, SAL=-1.8, SALN=-1.8, BEL=-1.8)
FR = "at 0,2.0,-2.5 4.6"; MO = "at 0,1.3,-2.5 2.9"
CH = ['''
In this town, the houses get ^hungry. | N7() | | at 0,2.0,-2.5 4.4 | hook "FEED YOUR HOUSE" ; creak ; sting@hungry
You have to feed them. Every ^Sunday, before dark. | H7(B(0.9, -1.4, 0.7, 0.5, 0.5, 0, "#b8895a")) | maman@-.5 smile hold ; moi@.5 smile hold | at 0,1.4,-1 4.6 | tick@feed ; bell@Sunday
You put something on the kitchen floor. You turn off the light. You close the ^door. | KIN() | maman smile point_up * | up | tick@floor ; click@light ; creak@door
And you ^listen. | CL(B(0, -1.0, 1.7, 1.9, 0.1, 0.4, "#a8703f"), B(0.6, -0.92, 0.14, 0.14, 0.1, 1.3, "#e0b040")) | | at 0,1.35,-1 2.4 | heartbeat@listen ; heartbeat
^Crunch. | N7() | | at 0,1.2,-2.5 2.6 | thud@Crunch ; shake@Crunch
A house isn't picky. An old ^chair. A broken lamp. Your uncle's guitar. | rue() | papa@-.4 happy * ; papi@.4 sad | two | thud@chair ; pop@lamp ; boing@guitar
My uncle ^loved that guitar. | rue() | papi cry | cl | heartbeat ; boing@guitar
And in the morning, the floor's clean. And the house is ^warm. | KI() | maman happy | up | chime@clean ; ding@warm

I'm Theo. I live at number ^seven, with my mom, my dad, and my little sister Mia. | H7() | maman@-1.2 smile ; moi@-.4 happy wave ; mia@.35 happy hop ; papa@1.15 smile | at 0,1.4,-.6 4.8 | chime@Theo ; ding@seven
Our house likes ^shoes. It only ever eats the left one. | CL(B(-0.3, -1.0, 0.34, 0.2, 0.7, 1.0, "#e8503a"), B(-0.3, -1.15, 0.32, 0.4, 0.36, 1.0, "#e8503a"), B(0.45, -1.0, 0.9, 0.06, 0.9, 0.94, "#5a4634")) | | at 0,1.25,-1 2.4 | pop@shoes ; boing@left
Nobody's scared. Your house is like a big old ^dog. | H7() | mia@0,-1.6 love reach | full | hearts@dog ; chime
You feed it, it ^loves you. | H7() | moi happy | up | hearts@loves ; ding
You forget… | N7() | | at 0,1.3,-2.5 3.6 | creak@forget ; heartbeat
Nobody ^forgets. | place() | maire worried headshake | cl | thud@forgets ; heartbeat

There was one house that nobody fed. Number ^thirteen, at the end of our street. | D13() | | FR | sting@thirteen ; creak@end
There's boards on the door. The mailbox has been full for eleven ^years. | D13() | | at 0,1.3,-2.5 3.0 | thud@boards ; heartbeat@years
And if you walk past it at night, you can hear its ^stomach. | N13() | moi@-.9,1.0 scared r150 | at 0,1.6,-1 5.2 | heartbeat@night ; sting@stomach ; shake@stomach
''', '''
My dad used to feed the house. Every ^Sunday. He used to sing to it. | KI() | papa happy dance | up | chime@feed ; chime@sing
Then, in the spring, the factory ^closed. | rue() | papa sad | full | thud@closed ; heartbeat
And he sat down on the ^couch. | SAL(*SOF()) | papa@0,-2.3 y.4 sad sit | full 1.05 | thud@couch
The first week, he said he was ^resting. | SAL(*SOF()) | papa@0,-2.3 y.4 sleepy sit | up | tick@resting
The second month, he stopped saying ^anything. | SALN(*SOF()) | papa@0,-2.3 y.4 sad sit | up | heartbeat@stopped ; heartbeat@anything
Mom worked two jobs. I made the ^sandwiches. We were all so tired. | KIN() | maman@-.45 sleepy ; moi@.45 sleepy | two | tick@two ; boing@sandwiches

And one night, I said ^something. | SALN() | moi angry | up | heartbeat ; sting@something
I'd missed the soccer final. He was supposed to drive me. He ^forgot. | SALN() | moi angry * | cl | thud@final ; heartbeat@forgot
I said, "What are you even ^for?" | SALN() | moi angry * | cl .85 | thud@for ; shake@for
He didn't get ^mad. I kind of wanted him to get mad. | SALN(*SOF()) | papa@0,-2.3 y.4 sad sit | cl | heartbeat@mad ; heartbeat
He just nodded. Like I'd told him the ^time. | SALN(*SOF()) | papa@0,-2.3 y.4 sad sit | cl .9 | tick ; heartbeat@time

That was a ^Sunday. | Q7() | | FR | bell@Sunday
And nobody remembered to feed the ^house. | Q7() | | at 0,2.0,-2.5 3.8 | tick ; sting@house
I woke up at three. The floor was ^warm. It was moving. Up, and down. | LIT() | moi scared look_around | up | bell@three ; heartbeat@warm ; heartbeat@down
Then I heard it. Downstairs. ^Slow. Like somebody dragging furniture across a tongue. | LIT() | moi scared | cl | creak@Slow ; thud@furniture ; sting@tongue
I pulled the ^blanket over my head. I counted to a thousand. | NOIR() | moi scared shiver | cl .9 | heartbeat@blanket ; heartbeat@thousand
In the morning, the living room was ^clean. | SAL() | moi@.9 shocked r-30 | at 0,1.4,-2 4.2 | tick ; sting@clean
There was no ^couch. | SAL() | | at 0,0.9,-2.4 3.4 | thud@couch
My dad was ^on the couch. | SAL() | moi shocked | cl .85 | thud@on ; sting ; shake@on
''', '''
I ran into the ^street. I screamed for help. | H7() | moi scared run | full | thud@ran ; shake@screamed
Everybody came out. Everybody took off their ^hats. | rue() | maire@-.5 sad ; boulanger@.5 sad | two | heartbeat@out ; thud@hats
That's not ^helping. That's what you do after. | rue() | moi angry * | cl | thud@helping ; heartbeat@after
"I'm sorry, son," said the mayor. "A house never gives ^back." | rue() | maire sad * | up | heartbeat@sorry ; sting@back
"Never?" I said. "Has anybody ever ^asked?" | rue() | moi confused * | cl | tick ; ding@asked
They all looked at their ^shoes. Well. Their right shoes. | rue() | boulanger@-.5 embarrassed ; prof@.5 embarrassed | two | boing@shoes ; pop@right

My mom didn't cry. She sat on the kitchen floor with her hand flat on the ^tiles. | KIN() | maman@0,-1.2 sad | up | heartbeat ; heartbeat@tiles
"He's in there," she said. "I can feel somebody ^snoring." | KIN() | maman@0,-1.2 cry * | cl | heartbeat@there ; boing@snoring
I put my ear on the floor. Mom was right. It was Dad's snore. The one with the little ^whistle at the end. | KIN() | moi@0,-1.2 amazed | cl | heartbeat@floor ; heartbeat@snore ; chime@whistle
So I decided to make a ^deal. | KIN() | moi determined | cl | thud@deal
I put everything I loved on the kitchen floor. My ^bike. My comics. My soccer ball. | KIN() | moi determined hold h=book | up | thud@bike ; pop@comics ; boing@ball
And Captain. He's a bear. I'm too old for a bear. ^Don't tell anybody. | LIT() | moi embarrassed | cl | chime@Captain ; boing@Don't
"Take it," I said. "Take all of it. Give me my ^dad." | KIN() | moi cry * | cl .9 | heartbeat@Take ; heartbeat@dad
I turned off the light. I closed the ^door. | CL(B(0, -1.0, 1.7, 1.9, 0.1, 0.4, "#a8703f"), B(0.6, -0.92, 0.14, 0.14, 0.1, 1.3, "#e0b040")) | | at 0,1.35,-1 2.4 | click@light ; creak@door
No ^crunch. | KIN() | moi confused | cl | heartbeat ; tick@crunch

In the morning, it was all still ^there. The bike. The comics. The ball. | KI() | moi confused look_around | up | tick@there ; ding
And Captain was sitting up against the wall. With a ^blanket on. | KI() | moi shocked | cl | chime@Captain ; sting@blanket
But my old broken ^toaster was gone. I hadn't even put it out. | KI() | moi think | up | thud@toaster ; boing@out
And that's when I understood what houses ^eat. | N7() | | at 0,2.0,-2.5 3.8 | heartbeat@understood ; sting@eat
''', '''
A house doesn't eat what you ^give it. | N7() | | at 0,1.8,-2.5 3.4 | creak ; thud@give
It eats what nobody ^wants anymore. | N7() | | at 0,1.3,-2.5 2.6 | heartbeat ; sting@wants
Old chairs. Broken lamps. The ^left shoe, when you've lost the right one. | CL(B(-0.4, -1.0, 0.34, 0.2, 0.7, 1.0, "#e8503a"), B(-0.4, -1.15, 0.32, 0.4, 0.36, 1.0, "#e8503a"), B(0.5, -1.0, 0.1, 0.7, 0.1, 1.0, "#c8a040"), B(0.5, -1.0, 0.5, 0.36, 0.5, 1.6, "#e8e0b0")) | | at 0,1.4,-1 2.6 | pop@chairs ; pop@lamps ; boing@left
It never took one single thing that somebody ^loved. | LIT() | moi amazed | cl | chime ; hearts@loved
Except that ^guitar. My uncle got it back a week later. In the bathtub. | rue() | papi happy cheer | up | boing@guitar ; pop@bathtub
So why did it take my ^dad? | KIN() | moi confused | cl | heartbeat ; sting@dad
And I heard my own ^voice. | KIN() | moi worried | cl .92 | heartbeat@voice
"What are you even ^for?" | SALN(*SOF()) | papa@0,-2.3 y.4 sad sit | cl | thud@for ; heartbeat
He'd heard me. And he'd believed ^me. | SALN(*SOF()) | papa@0,-2.3 y.4 cry sit | cl .85 | heartbeat@heard ; sting@believed
I threw up in the ^sink. | KIN() | moi cry facepalm | up | boing@sink ; heartbeat

I told Mia everything. She's ^five. She listened with her whole face. | LIT() | mia shocked | up | tick@five ; boing@face
"But I want Dad," she said. "I want him ^every day." | LIT() | mia cry * | cl | heartbeat ; hearts@every
"I know. Me too. But he doesn't ^know that." | LIT() | moi sad * | cl | heartbeat@know ; heartbeat
"So go ^tell him." | LIT() | mia determined * | cl | ding@tell
"I can't. It only opens for stuff that nobody ^wants." | LIT() | moi sad headshake | cl | tick ; heartbeat@wants
She thought about it for a long ^time. | LIT() | mia think | up | tick@thought ; tick@time
Then she said the smartest thing anybody's ever ^said in this town. | LIT() | mia smug * | cl | ding ; magic@said
"There's a house where nobody wants the ^house." | N13() | | at 0,2.0,-2.5 4.0 | sting@house ; heartbeat ; creak
''', '''
Number ^thirteen. | D13() | | FR | thud@thirteen ; heartbeat
It used to belong to old ^June. She lives across the street now. In a trailer. | rue() | june sad | up | tick@June ; heartbeat@trailer
"My Walt's in there," she said. "He retired on a ^Friday. By Sunday, he was gone." | rue() | june sad * | cl | heartbeat@in ; tick@Friday ; sting@gone
"I nailed it shut. I haven't spoken to it ^since." | rue() | june angry cross_arms | up | thud@nailed ; heartbeat@since
"Do you still ^want him?" I asked. | rue() | moi worried * | cl | heartbeat@want
"Every ^morning," she said. "I still make two coffees." | rue() | june cry * | cl | hearts@morning ; heartbeat@two
And she put a ^key in my hand. | rue() | june@-.45 cry give ; moi@.45 amazed | two | chime@key

That night, I pulled off the ^boards. | N13() | moi@0,-1.2 r180 determined | at 0,1.4,-1.5 4.0 | thud@pulled ; creak@boards
The door ^opened by itself. | N13() | | MO | creak@opened ; sting
The breath that came out was warm. It smelled like ^dust, and birthday candles. | N13() | moi@0,0.2 scared | cl | heartbeat@breath ; magic@candles
"Hi," I said. "I'm ^Theo. I'm not food." | N13() | moi@0,0.2 scared wave * | up | tick@Theo ; boing@food
The hallway ^swallowed. | BEL() | moi shocked | full | thud@swallowed ; shake@swallowed ; flash@swallowed

It was ^bigger inside. A lot bigger. | BEL() | moi amazed look_around | full 1.1 | magic@bigger ; heartbeat
There were ribs where the beams should be. And everywhere, there was ^stuff. | BEL() | | at 0,1.8,-3.6 4.4 | creak@ribs ; tick@stuff
Lamps. Skis. A thousand left ^shoes. | BEL(*[B(-1.4 + 0.4 * (i % 8), -3.4 + 0.5 * (i // 8), 0.22, 0.2, 0.4, 0.2 * (i % 2), ("#e8503a", "#4a8ab0", "#e0b040", "#5aa05a")[i % 4]) for i in range(24)]) | | at 0,0.9,-3.0 3.2 | pop@Lamps ; pop@Skis ; boing@shoes
And between the lamps, there were ^people. | BEL(*SOF(0, -2.8, "#7a6a4a")) | walt@-.5,-2.5 y.4 bored sit ; prof@.5,-2.5 y.4 bored sit | two 1.2 | heartbeat@lamps ; sting@people
They weren't hurt. They weren't scared. They were just ^sitting there, very politely. Like in a waiting room. | BEL(*SOF(0, -2.8, "#7a6a4a")) | walt@0,-2.5 y.4 bored sit | up | tick@hurt ; tick@scared ; heartbeat@politely
''', '''
"Excuse me," I said. "Are you ^Walt?" | BEL() | moi worried * | up | tick ; ding@Walt
He looked at me like I'd turned on a ^light. | BEL(*SOF(0, -2.8, "#7a6a4a")) | walt@0,-2.5 y.4 shocked sit | cl | chime@light
"Somebody ^remembers my name?" | BEL(*SOF(0, -2.8, "#7a6a4a")) | walt@0,-2.5 y.4 amazed sit * | cl .9 | hearts@remembers ; heartbeat
"June makes you a coffee," I said. "Every ^morning. For eleven years." | BEL() | moi smile * | cl | chime@coffee ; hearts@morning
And the wall behind him ^shook. | BEL() | walt shocked look_around | full | thud@shook ; shake@shook

Eleven years. He'd been sitting there for eleven years, and nobody had told him about the ^coffee. | BEL(*SOF(0, -2.8, "#7a6a4a")) | walt@0,-2.5 y.4 cry sit | cl .9 | tick@Eleven ; heartbeat@sitting ; hearts@coffee
"All the houses are joined up," he told me. "Down here, it's one big ^belly. Yours is that way." | BEL() | walt@-.5 determined point * ; moi@.5 amazed | two | tick@joined ; heartbeat@belly
I ran. Past number eleven. Past number ^nine. | BEL() | moi determined run | full | thud@eleven ; thud@nine
And there it was. Our ^couch. | BEL(*SOF(0, -2.6)) | papa@0,-2.3 y.4 sad sit | full 1.15 | chime@couch ; heartbeat
Dad was watching the TV. It wasn't ^plugged in. | BEL(*SOF(0, -2.6)) | papa@0,-2.3 y.4 bored sit | up | tick@TV ; heartbeat@plugged
"Theo?" he said. "You shouldn't be here, ^buddy. You've got school." | BEL(*SOF(0, -2.6)) | papa@0,-2.3 y.4 sad sit * | cl | heartbeat@Theo ; heartbeat@school
"Come ^home," I said. | BEL() | moi cry reach | cl | heartbeat@home

He smiled. It was the ^saddest smile I've ever seen. | BEL(*SOF(0, -2.6)) | papa@0,-2.3 y.4 sad sit | cl .9 | heartbeat@saddest
"It's okay in here," he said. "It's quiet. And you've got one less ^plate to wash." | BEL(*SOF(0, -2.6)) | papa@0,-2.3 y.4 sad sit * | cl .9 | tick@quiet ; sting@plate
"I'm not good for ^anything anymore, Theo. You said it yourself." | BEL(*SOF(0, -2.6)) | papa@0,-2.3 y.4 sad sit * | cl .85 | heartbeat ; heartbeat@yourself
And behind me, the door started to ^close. | BEL(B(0, -4.0, 1.5, 2.3, 0.1, 0, "#2a1018"), B(-0.5, -3.9, 0.6, 2.3, 0.08, 0, "#a8703f")) | | at 0,1.3,-3.9 3.4 | creak@door ; thud@close ; shake@close
''', '''
I had about ten ^seconds. I'm not good at speeches. | BEL() | moi scared | cl | tick@ten ; tick@seconds ; tick
"I was ^wrong," I said. "I was mad about soccer, and I was wrong." | BEL() | moi cry * | cl | thud@wrong ; heartbeat@soccer
"You're not for ^anything, Dad. You're not a toaster." | BEL() | moi cry * | cl .9 | heartbeat@anything ; boing@toaster
"Mia won't sleep without the song. Mom keeps setting ^four plates. She doesn't even notice." | KIN() | maman@-.45 sad hold ; mia@.5 sad | two | chime@song ; heartbeat@four
"I don't need you to have a job. I need you to be ^bad at jokes in the car." | BEL() | moi cry * | cl .85 | boing@bad ; hearts@car
"We don't need you for something. We just ^want you." | BEL() | moi cry * | cl .8 | hearts@want ; magic@want

And the house went really ^still. | BEL() | | at 0,1.8,-3.6 4.0 | heartbeat@still
Then, from far, far above us, we heard a tiny little ^voice. | BEL() | moi@-.45 amazed look_around ; papa@.45 shocked | two | chime@tiny ; heartbeat@voice
"DAD! IT'S ^MIA! COME OUT! I WANT YOU!" | N13() | mia@0,-.4 determined * | up | thud@DAD ; shake@MIA ; hearts@WANT
She was banging on number thirteen with a ^spoon. | N13() | mia@0,-1.5 r180 determined | at 0,1.2,-1.5 3.4 | ding@banging ; ding@spoon
And then, there was another voice. An old one. "^WALT! YOUR COFFEE'S GETTING COLD!" | N13() | june@0,-.4 determined * | up | heartbeat@another ; thud@WALT ; hearts@COLD
Then the baker. Then the teacher. Then the whole ^street. All shouting names. | nrue() | boulanger@-.5 determined point_up * ; prof@.5 determined cheer * | two | thud@baker ; thud@teacher ; shake@street
Down in the belly, one by one, people started to stand ^up. | BEL() | walt@-.5 amazed ; papa@.5 cry | two | chime@one ; chime@stand ; magic@up
"That's my ^name," said somebody. "That's me. They want me." | BEL() | walt cry * | cl | hearts@name ; heartbeat@want
A house can't keep what somebody ^wants. It's the only rule it's got. | N13() | | at 0,2.0,-2.5 3.8 | heartbeat@keep ; sting@wants
The walls squeezed. The floor went ^up. | BEL() | moi@-.45 scared ; papa@.45 scared | two 1.2 | thud@squeezed ; shake@squeezed ; creak@up
"Hold my ^hand," said Dad. | BEL() | papa determined reach * | cl | hearts@hand ; heartbeat
And number thirteen ^sneezed. | N13(*[B(-0.9 + 0.36 * i, -1.6 + 0.2 * (i % 3), 0.24, 0.24, 0.24, 0.6 + 0.4 * (i % 4), ("#e8503a", "#4a8ab0", "#e0b040", "#5aa05a")[i % 4]) for i in range(6)]) | | FR | boing@sneezed ; shake@sneezed ; flash@sneezed ; dust@sneezed
''', '''
Forty-one people landed on the ^street that night. In their slippers. | nrue() | walt@-.5 shocked ; papa@.5 laugh | two | thud@street  ; boing@slippers
And about six thousand left ^shoes. | nrue(*[B(-1.6 + 0.36 * (i % 10), 0.6 + 0.4 * (i // 10), 0.22, 0.2, 0.4, 0.22 * (i % 3), ("#e8503a", "#4a8ab0", "#e0b040", "#5aa05a", "#c86ac0")[i % 5]) for i in range(30)]) | | at 0,0.8,1.2 3.4 | pop ; pop@thousand ; boing@shoes
June didn't say a word. She just gave Walt his ^mug. | nrue() | june@-.45 cry give h=cup ; walt@.45 cry | two | hearts@mug ; heartbeat
"It's cold," he said. "It's ^perfect." | nrue() | walt cry * | cl | heartbeat@cold ; hearts@perfect
Mia climbed my dad like a ^tree. | nrue() | papa love hug | up | boing@climbed ; hearts@tree
And I said the thing you forget to say, because you think people ^know. | nrue() | moi@-.45 smile * ; papa@.45 cry | two | heartbeat@forget ; heartbeat@know
"I'm really glad you're ^here." | nrue() | moi smile * | cl | hearts@here ; chime

We still feed our house. Every ^Sunday. | H7()/GOLDEN | | FR | bell@Sunday ; chime
But now, before we turn off the light, we go around the table. And everybody says one person they'd ^miss. | KI() | maman@-.8 happy ; mia@0 happy ; papa@.8 happy | two 1.1 | tick@table ; hearts@miss
My dad fixes toasters now. He's got a little shop. He's ^terrible at it. | SHOP() | papa happy hold | up | ding@toasters ; boing@terrible
June and Walt moved back into number ^thirteen. It's got new curtains. Its stomach doesn't growl anymore. It hums. | rue(*HF("#a8d0e8", None, 0, "13")) | june@-.6 happy ; walt@.6 happy | at 0,1.7,-1 5.0 | hearts@thirteen ; chime@curtains ; magic@hums

There's just one thing. The town ^hall. | place(hour=6, minute=30)/OVERCAST | | HORL | heartbeat ; sting@hall
It's a really big house, if you think about it. And it's been getting ^bigger. | place(hour=7, minute=10)/SUNSET | | HORL | creak@house ; heartbeat@bigger
Yesterday, my teacher asked if anybody had seen the ^mayor. | rue() | prof worried * | up | tick ; sting@mayor
It got really ^quiet. | rue() | boulanger@-.5 embarrassed ; papi@.5 embarrassed | two | heartbeat@quiet
He's been gone for three ^weeks. | nplace(hour=3, minute=0) | | HORL | thud@weeks ; heartbeat
Nobody'd ^noticed. | rue() | moi shocked | cl | sting@noticed ; heartbeat
So, do me a favor. There's somebody in your house who thinks they're just ^furniture. | SALN(*SOF()) | papa@0,-2.3 y.4 sad sit | up | heartbeat@favor ; heartbeat@furniture
Go ^tell them. Tonight. Before Sunday. | H7()/GOLDEN | moi smile * | cl | "TELL THEM TONIGHT"@Tonight ; hearts@tell ; bell@Sunday
And subscribe. You're ^wanted here. | H7()/GOLDEN | moi@-.4 happy wave ; mia@.45 happy hop | two | hearts@wanted ; ding@subscribe
''']
run = chapters("houses", CH, "In this town, the houses get hungry 🏠 | Full Story")
