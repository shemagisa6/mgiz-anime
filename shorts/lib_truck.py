import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#a8683a", "shirt": "#e8e8f0", "shirt_detail": "stripes", "shirt2": "#e84a8a", "pants": "#4a3a8a", "shoes": "#ffd23a", "hair": {"style": "curly", "color": "#1a100c"}, "glasses": "#e84a8a"}, ("#1a100c", "bun", "#e8a83a"))
CAST["fig"] = {"skin": "#a8683a", "shirt": "#8ad84a", "shirt_detail": "star", "shirt2": "#ffffff", "pants": "#6a8ad8", "shoes": "#ffffff", "hair": {"style": "short", "color": "#1a100c"}, "kid": True, "scale": .7, "fscale": .8}
CAST["max"] = {"skin": "#f0c8a4", "shirt": "#e87a2a", "shirt_detail": "hoodie", "shirt2": "#ffffff", "pants": "#3a3a4a", "shoes": "#e8433a", "hair": {"style": "spiky", "color": "#e8d05a"}, "kid": True}
CAST["man"] = {"skin": "#e4ecf4", "shirt": "#f4f8ff", "shirt_detail": "buttons", "shirt2": "#e84a8a", "pants": "#f4f8ff", "shoes": "#e84a8a", "hair": {"style": "short", "color": "#c8e4f4"}, "hat": {"type": "cap", "color": "#e84a8a"}}
CAST["sal"] = {"skin": "#d8a880", "shirt": "#6a7a8a", "shirt_detail": "vest", "shirt2": "#4a5a6a", "pants": "#4a4a4a", "shoes": "#2a2a2a", "hair": {"style": "bald"}, "beard": "#e8e8e8", "glasses": "#22222a"}
GLACE = lambda x, z, y, s, c, c2="#d8a05a": [B(x, z, .22 * s, .3 * s, .22 * s, y, c2), B(x, z, .34 * s, .22 * s, .34 * s, y + .3 * s, c), B(x, z, .24 * s, .16 * s, .24 * s, y + .52 * s, c), B(x, z, .1 * s, .1 * s, .1 * s, y + .68 * s, "#e8323a")]
def CAM(x=0, z=-2.6, *p):
    return [B(x, z, 4.4, 2.3, 1.7, .4, "#f8f0f4"), B(x, z, 4.42, .5, 1.72, .4, "#e84a8a"), B(x - 2.6, z, 1.0, 1.5, 1.6, .4, "#e84a8a"), B(x - 2.75, z + .82, .6, .55, .03, 1.15, "#bfe0f4"),
            *[B(x + a, z + .9, .6, .6, .1, 0, "#16161c") for a in (-2.3, 1.5)], glow(x + .3, z + .86, 2.3, 1.1, .03, 1.35, "#ffd8e8", .28), B(x + .3, z + 1.05, 2.6, .1, .5, 1.27, "#e8e8f0"),
            *[B(x - .85 + .46 * i, z + 1.0, .46, .08, .5, 2.5, ("#e84a8a", "#ffffff")[i % 2]) for i in range(6)], *GLACE(x + 1.0, z, 2.7, 1.5, "#fff4d8"), *p]
TRK = lambda *p: nrue(*CAM(), *p)
GUI = lambda *p: wall("#f4c8d8", B(0, -2.95, 5, 1.2, .1, 1.0, "#e8a8c0"), *[q for i in range(5) for q in GLACE(-1.9 + .95 * i, -2.75, 1.15, .7, ("#8ad8ff", "#ff9ac8", "#b8f08a", "#c89aff", "#ffc05a")[i])], B(0, -.95, 5, .1, .6, .82, "#f4f4fa"), *p, night=True)
FRI = lambda *p: CL(B(0, -1.8, 3.6, .9, 1.4, 0, "#dfeaf4"), B(0, -2.45, 3.6, 1.6, .1, .9, "#c8d8e8"), *[q for i in range(6) for q in (B(-1.35 + .54 * i, -1.6, .34, .55, .16, 1.0, ("#8ad84a", "#ff7a5a", "#4ab8ff", "#ffd23a", "#c86aff", "#ff8ac0")[i]), B(-1.35 + .54 * i, -1.6, .08, .22, .06, .8, "#e8c890"), *[B(-1.35 + .54 * i + a, -1.51, .05, .06, .02, 1.32, "#14141c") for a in (-.07, .07)], B(-1.35 + .54 * i, -1.51, .06, .06, .02, 1.18, "#14141c"))], *p)
MEN = lambda *l: CL(B(0, -1.0, 2.5, 2.1, .06, .5, "#e84a8a"), B(0, -.98, 2.3, 1.9, .05, .6, "#fff4f8"), TXT("FLAVORS", 0, -.93, 2.18, 2.0, .3, "#e84a8a"), *[TXT(t, 0, -.93, 1.8 - .3 * i, 2.1, .24, "#3a2a5a") for i, t in enumerate(l)])
LIN = lambda t, *l: paper([t, *l], size=.28)
LOOKS = {"TRK": "NIGHT", "GUI": "INDOOR_COOL", "FRI": "INDOOR_COOL", "MEN": "INDOOR_WARM"}; ZS = {"TRK": -.2, "GUI": -1.7, "FRI": -1.0}
CH = ['''
In this town, the ice cream truck comes at three in the ^morning. | TRK() | | at 0,1.6,-1.8 6 | hook "3:00 AM" ; bell@truck ; chime@three ; sting@morning
You'll hear the ^music first. It's a bit too slow. | LITH() | moi worried | up | chime@music ; chime ; heartbeat@slow
And there's a man in the window. He's got a really nice ^smile. | GUI() | man smile | up | heartbeat@man ; ding@smile
He's got every flavor in the ^world. And he'll let you pick. | MEN("WET DOG", "THUNDER", "LAST DAY OF SCHOOL", "GRANDMA'S HOUSE") | | at 0,1.5,-1 3.6 | ding@every ; boing@world ; tick@pick
He's got "wet dog." He's got "thunder." He's got the last day of school, with ^sprinkles. | GUI(*GLACE(-.5, -.8, .95, .8, "#8a6a4a"), *GLACE(.1, -.8, .95, .8, "#5a5a8a"), *GLACE(.7, -.8, .95, .8, "#ffd23a")) | man happy | up | boing@dog ; thud@thunder ; ding@sprinkles
And if you can think of one that he ^hasn't got, you win the whole truck. | GUI() | man happy * | cl | sting@think ; confetti@win
And if you ^can't? | GUI() | man smile | cl .8 | heartbeat ; sting
Then there's a new ^flavor. | FRI() | | at 0,1.15,-1.6 3.2 | thud@new ; sting@flavor ; shake@flavor

I'm Cleo. I'm eleven. I'm really, really ^clever. Ask anybody. | rue() | moi smug hands_hips | up | chime@Cleo ; ding@clever
This is my brother. He's six. His name's Figaro. We call him ^Fig. He eats sand. | rue() | fig happy eat | up | boing@Fig ; boing@sand
He's got one ^favorite flavor. It's vanilla. It's always vanilla. | rue() | fig happy * | cl | ding@favorite ; tick@vanilla
"That's so ^boring, Fig," I always say. | rue() | moi bored * | cl | boing@boring
And he says, "It's not boring. It's ^first." | rue() | fig smile * | cl | tick@boring ; hearts@first
And on Sunday night, at three in the morning, I heard the ^music. | LITH() | moi sleepy | up | bell@night ; chime@music ; heartbeat
And his bed was ^empty. | LITH() | moi shocked | cl | sting@empty ; heartbeat
''', '''
I ran out in my ^socks. | nrue() | moi scared run | full | thud@ran ; heartbeat@socks
And there it was, at the end of our street. It was all ^lit up. | TRK() | | at 0,1.6,-1.8 6 | heartbeat@street ; magic@lit ; chime
And my friend Max was standing there. He's got a ^skateboard. He isn't scared of anything. | TRK() | max@-.3 smug hands_hips | full | tick@Max ; boing@skateboard
"I've got this," said Max. "He ^can't have mine." | nrue() | max smug * | cl | ding@got ; tick@have
"What'll it be?" said the ^man. | GUI() | man smile * | up | bell@said ; heartbeat@man
"I'd like," said Max, "the flavor of when you ^sneeze, and it nearly comes, and then it doesn't." | nrue() | max happy * | cl | boing@sneeze ; boing@nearly
And I thought: oh, that's ^good. That's really good. | nrue() | moi amazed | cl | ding@good
And the man didn't even blink. He opened a ^drawer. "One scoop, or two?" he said. | GUI(*GLACE(0, -.8, .95, .9, "#d8f0a0")) | man happy * | up | creak@drawer ; sting@scoop

And Max took one ^lick. | nrue(*GLACE(.62, .1, 1.05, .6, "#d8f0a0")) | max@0 surprised hold | up | tick@took ; heartbeat@lick
And he went, "Ah... ^ah..." | nrue() | max confused | cl | heartbeat ; heartbeat@ah
And I swear that I saw his ^hoodie go orange. And then his hands. And then his face. | nrue() | max scared | cl .85 | magic@hoodie ; heartbeat@hands ; sting@face
And there wasn't a Max any ^more. There was just a skateboard. It rolled a little bit. | nrue(B(0, .2, 1.0, .06, .3, .14, "#e8433a"), *[B(a, .2, .12, .12, .3, .02, "#f4f4f4") for a in (-.32, .32)]) | | at 0,.4,.2 2.4 | pop@Max ; sting@more ; creak@rolled
And the man wrote something on the ^menu. It was at the bottom. He's got lovely handwriting. | MEN("THUNDER", "GRANDMA'S HOUSE", "FIG", "MAX") | | at 0,1.4,-1 3.4 | tick@wrote ; sting@menu ; heartbeat@bottom
"Max." And right above that, it said, "^Fig." | MEN("THUNDER", "GRANDMA'S HOUSE", "FIG", "MAX") | | at 0,1.15,-1 2.2 | heartbeat@Max ; sting@Fig ; shake@Fig
''', '''
"Give me my ^brother," I said. | nrue() | moi angry * | cl | sting@brother
"That's a flavor," said the man. "It's ^mostly sand. Would you like to try some?" | GUI() | man smile * | cl | heartbeat@flavor ; boing@mostly ; sting@try
"^No!" I said. | nrue() | moi scared * | cl | sting@No
"Then what'll it ^be?" he said. | GUI() | man happy * | cl .85 | heartbeat@be
And I opened my mouth. I had about nine really clever ones. And I looked at that ^drawer. | nrue() | moi worried | cl | tick@clever ; heartbeat@drawer
And I ^closed it again. | nrue() | moi scared | cl .9 | thud@closed
"I need to ^think about it," I said. | nrue() | moi worried * | cl | tick@think
And he stopped smiling. Just for a ^second. I don't think that anybody'd ever said that before. | GUI() | man confused | cl | sting@stopped ; heartbeat@second
"Take your time," he said. "Everybody else ^does it so fast." | GUI() | man smile * | cl | heartbeat@time ; tick@fast
"You've got until ^tomorrow," he said. "They don't keep." | GUI() | man smile * | cl .85 | heartbeat@tomorrow ; sting@keep

And the truck drove away. And it left a trail, all the way down the road. It was ^melting. | nrue(*[B(-2.4 + .5 * i, -.4 + .12 * (i % 2), .36, .02, .24, .01, "#ff9ac8") for i in range(11)]) | | at 0,.8,-.6 4.4 | creak@truck ; chime@away ; sting@melting
And in the morning, my mom put out ^one bowl. | KI(B(0, -1.8, .5, .2, .45, .95, "#4a9ad8"), B(0, -1.8, .4, .03, .36, 1.13, "#fff4d8")) | maman smile | up | tick@morning ; sting@one
"Mom," I said. "Where's ^Fig?" | KI() | moi worried * | cl | heartbeat@Fig
"Is that a kind of ^cereal?" said my mom. | KI() | maman confused * | cl | boing@cereal ; sting ; heartbeat
His coat was gone. His drawings were gone. There was just a clean, white square on the fridge, where a really bad ^horse used to be. | KI() | moi cry | cl | heartbeat@coat ; heartbeat@drawings ; sting@horse
''', '''
So I had one day. And I did what I'm ^good at. I made a list. | HAL() | moi determined * | cl | tick@day ; ding@good
I went to everybody in town. I said, "What's the weirdest thing that you've ever ^tasted?" | rue() | moi determined * | up | tick@everybody ; boing@tasted
The baker said ^chalk. The mayor said his own mustache. | SHOP() | boulanger embarrassed * | up | boing@chalk ; boing@mustache
The twins next door said "each ^other." I didn't ask. | rue() | lea smug | cl | boing@other ; tick@ask
My teacher said, "^Regret." And then she looked out of the window for a while. | ECO() | prof sad * | cl | sting@Regret ; heartbeat@window
By four o'clock, I had four hundred and ^twelve flavors. | LIN("LIST", "CHALK.", "MUSTACHE.", "REGRET.") | | at 0,1.5,-1 3.7 | bell@four ; ding@twelve
And I had this horrible feeling that he'd got ^all of them. | HAL() | moi worried | cl | heartbeat@feeling ; sting@all

And then I heard about ^Sal. He used to drive the truck. The normal one. The one in the daytime. | rue() | sal sad | up | ding@Sal ; bell@truck
Sal's eighty. He's got a freezer in his living room. He won't let anybody ^open it. | HAL(B(1.2, -2.3, 1.2, 1.0, .8, 0, "#e8f0f8"), B(1.2, -2.3, 1.24, .08, .84, 1.0, "#c8d4e0")) | sal@-.3 worried | full | tick@freezer ; sting@open
"I ^met him," said Sal. "When I was your age. I was with my brother." | HAL() | sal sad * | cl | sting@met ; heartbeat@brother
"What did you ^ask for?" I said. | HAL() | moi worried * | cl | heartbeat@ask
"The smell of rain, on a ^Tuesday," he said. "I thought that I was so clever." | HAL() | sal cry * | cl | chime@rain ; heartbeat@clever
"He had it in ^chocolate." | HAL() | sal cry * | cl .85 | sting@chocolate
''', '''
"Everybody's clever," said Sal. "That's how he ^gets you. Clever's what he collects." | HAL() | sal sad * | cl | heartbeat@clever ; sting@gets
"There were three smart kids in my class," he said. "He's got all ^three. The one who ate glue is a dentist in Ohio." | HAL() | sal smug * | cl | tick@smart ; sting@three ; boing@glue
"One of them asked for the flavor of ^nothing," said Sal. "He'd got it. It came in a cone." | HAL() | sal sad * | cl | sting@nothing ; boing@cone
"So ^how do I win?" I said. | HAL() | moi scared * | cl | tick@how
"You ^don't," said Sal. "Sixty-nine years, I've been thinking about it." | HAL() | sal sad * | cl | heartbeat ; heartbeat@thinking
And he gave me a ^spoon. "It was my brother's," he said. "He only ever liked the one kind." | HAL() | sal smile give * | up | ding@spoon ; hearts@liked ; tick@kind
I didn't really ^listen to that bit. I should've. I was being clever. | nrue() | moi determined walk | full | sting@listen ; heartbeat@clever

I went home, and I sat on Fig's ^bed. It was already dusty. | LITH(B(-.7, -2.0, .2, .2, .2, .62, "#d8b88a")) | moi sad | up | heartbeat@bed ; heartbeat@dusty
There was a little pile of ^sand under the pillow. | LITH() | moi cry | cl | heartbeat@sand
I'd have given ^anything to hear him say something boring. | LITH() | moi cry | cl .85 | hearts@anything ; heartbeat@boring
And I read my list. I read it over and over, until the words went ^funny. | LIN("LIST", "THE COLOR BLUE.", "MONDAYS.", "A WET SOCK.") | | at 0,1.5,-1 3.7 | tick@list ; tick@over ; boing@funny
And then it was ^three. | nplace(hour=3, minute=0) | | HORL | bell@three ; bell ; bell
And I heard the ^music. | LITH() | moi scared | cl | chime@music ; chime ; heartbeat
''', '''
He was already leaning on the ^counter. He'd put on a clean hat. | GUI() | man smile | up | heartbeat@counter ; ding@hat
"Cleo," he said. "I've been looking ^forward to this." | GUI() | man happy * | cl | sting@Cleo ; heartbeat@forward
And behind him, I could see right into the ^freezer. | FRI() | | at 0,1.2,-1.6 3.4 | creak@behind ; heartbeat@freezer
There must have been hundreds of them. They were all in ^rows. And there was a little green one, at the end. | FRI() | | at -.8,1.2,-1.6 1.9 | heartbeat@hundreds ; sting@rows ; heartbeat@green
He was ^dripping. | FRI(*[B(-1.35, -1.5, .04, .05, .02, .8 - .18 * i, "#8ad84a") for i in range(3)]) | | at -1.2,1.12,-1.5 1.3 | sting@dripping ; heartbeat
"So," said the man. "What'll it ^be?" | GUI() | man smile * | cl .8 | heartbeat@be

I got my list out. My hands were ^shaking. | nrue() | moi scared hold shiver | up | tick@list ; heartbeat@shaking
"The color blue," I read. And he opened a ^drawer. | GUI(*GLACE(0, -.8, .95, .9, "#3a7ae8")) | man happy | up | creak@drawer ; sting
"I haven't ^ordered!" I said. "I'm just reading!" | nrue() | moi shocked * | cl | sting@ordered
"Of course," he said. "Take your ^time." And he left the drawer open. | GUI(*GLACE(0, -.8, .95, .9, "#3a7ae8")) | man smug * | cl | heartbeat@time
Mondays. He had Mondays. A wet sock. He had it in ^two sizes. | GUI(*GLACE(-.4, -.8, .95, .8, "#8a8a92"), *GLACE(.35, -.8, .95, .55, "#6a6a72"), *GLACE(.8, -.8, .95, .8, "#6a6a72")) | man happy | up | creak@Mondays ; creak@sock ; ding@two
I got to the bottom. Four hundred and ^twelve. He had every single one. | nrue() | moi cry | cl | thud@bottom ; sting@twelve ; heartbeat@single
He even had "chalk." He looked really ^proud of that one. | GUI(*GLACE(0, -.8, .95, .9, "#f4f4f4")) | man proud | up | creak@chalk ; ding@proud
''', '''
"It's nearly ^morning," said the man. "It's time to pick, clever girl." | GUI() | man smile * | cl .8 | heartbeat@morning ; sting@pick
And I couldn't think of ^anything. My head was completely empty. | nrue() | moi scared | cl | heartbeat@anything ; heartbeat@empty
And I put my hands in my pockets. And I felt the ^spoon. | nrue() | moi confused | up | heartbeat@pockets ; magic@spoon
"He only ever liked the ^one kind." | HAL() | sal smile * | cl | heartbeat@only ; magic@one
And I looked at Fig. And I thought about what he ^always says. | rue() | fig smile * | cl | hearts@Fig ; magic@always
"It's not boring. It's ^first." | rue() | fig happy * | cl .85 | heartbeat@boring ; ding@first
And I looked up at that menu. I read the ^whole thing. All of it. Every single line. | MEN("WET DOG", "THUNDER", "MONDAYS", "A WET SOCK") | | at 0,1.4,-1 3 | tick@menu ; tick@whole ; magic@line

"Can I have," I said. And I'd stopped ^shaking. | nrue() | moi determined * | cl | heartbeat@stopped
"Can I please have one scoop of ^vanilla?" | nrue() | moi smile * | cl .85 | sting@vanilla ; heartbeat
And the man ^smiled. And he opened a drawer. | GUI() | man happy | up | ding@smiled ; creak@drawer
And he closed it. And he opened ^another one. | GUI() | man confused | cl | thud@closed ; creak@another
And he opened another one. And he looked ^under the counter. | GUI() | man worried look_around | up | creak@opened ; tick@under ; heartbeat@counter
"I've got vanilla ^thunder," he said. | GUI() | man worried * | cl | boing@thunder
"No, thank you," I said. "Just ^vanilla." | nrue() | moi smug * | cl | ding@vanilla
He looked in the freezer. He looked in his ^hat. He looked at the wheels. I don't know why he looked at the wheels. | GUI() | man scared look_around | up | creak@freezer ; pop@hat ; boing@wheels
''', '''
Nobody'd ^asked him. Not in seventy-five years. They'd all been so busy being clever. | GUI() | man scared | cl | heartbeat@asked ; sting@years ; tick@clever
He ran out in ^1951. And he'd never noticed. | GUI() | man shocked | cl .8 | sting@1951 ; heartbeat@noticed
"I can ^make some," he said. "It'll take a minute." And the sun came up. | nrue(glow(1.9, -9, 1.7, 1.7, .1, 4.4, "#ffb03a", .7))/GOLDEN | moi happy | full | heartbeat@make ; magic@sun ; chime
And every drawer in that truck came ^open. | FRI() | | at 0,1.2,-1.6 3.4 | creak@drawer ; shake@open ; confetti@open
There was a lot of ^coughing. There were kids everywhere. They were all sticky. | rue() | max@-.45 confused ; lea@.45 confused | two | boing@coughing ; pop@kids ; boing@sticky
Some of them had really old ^shoes. One of them had a hoop. | rue(B(.9, .1, .9, .08, .08, .1, "#c8a040"), B(.9, .1, .9, .08, .08, .92, "#c8a040"), B(.49, .1, .08, .9, .08, .1, "#c8a040"), B(1.31, .1, .08, .9, .08, .1, "#c8a040")) | dan@-.2 confused | full | tick@shoes ; boing@hoop
And there was a small, green, sticky boy. "^Cleo," he said. "I was a lolly." | rue() | fig surprised * | cl | hearts@Cleo ; boing@lolly
I didn't let go of him for about ^nine hours. | rue() | moi@-.35 cry hug ; fig@.4 happy | two | hearts@nine

And there was one boy, sitting on the curb. He had really old-fashioned ^hair. He was looking for somebody. | rue() | sam sad sit | full | heartbeat@curb ; heartbeat@somebody
I gave him the ^spoon. | rue() | moi smile give | up | ding@spoon ; magic
And he said, "Where's ^Sal?" | rue() | sam surprised * | cl | hearts@Sal
And at the end of the street, an old, old man dropped his ^shopping. | rue() | sal shocked | cl | thud@shopping ; heartbeat@old
We got the ^truck. It's ours. We only do the one flavor. There's always a line. | rue(*CAM(0, -2.6)) | fig@.2,.0 happy cheer | at 0,1.5,-1.2 6 | bell@truck ; ding@flavor ; confetti@line
But last night, at three in the morning, I heard some ^music. It wasn't ours. | LITH() | moi scared | up | bell@three ; chime@music ; sting@ours
He's got a new truck. It's smaller. And there's just one new ^line on the menu, right at the top. | MEN("VANILLA", "THUNDER", "MONDAYS", "A WET SOCK") | | at 0,1.5,-1 3.4 | creak@truck ; heartbeat@menu ; sting@top
So now he's really got ^everything. | GUI() | man happy | cl .8 | heartbeat@everything ; sting ; shake
Subscribe. And tell me, quick, before three: what flavor are ^you going to ask for? | rue() | moi worried point | up | "WHAT FLAVOR?"@flavor ; heartbeat@quick ; chime
''']
CAST["dan"] = {"skin": "#f4d4b8", "shirt": "#e8dcc0", "shirt_detail": "vest", "shirt2": "#7a5a3a", "pants": "#6a5a3a", "shoes": "#3a2a1a", "hair": {"style": "bowl", "color": "#a86a3a"}, "kid": True}
CAST["sam"] = {"skin": "#d8a880", "shirt": "#a8c8e0", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#5a5a5a", "shoes": "#2a1a10", "hair": {"style": "side", "color": "#2a1a12"}, "kid": True}
run = chapters("truck", CH, "In this town, the ice cream truck comes at 3 AM 🍦 | Full Story")
