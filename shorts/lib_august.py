import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#8a5a3a", "shirt": "#ffffff", "shirt_detail": "stripes", "shirt2": "#e8433a", "pants": "#3a7ab8", "shoes": "#e8433a", "hair": {"style": "short", "color": "#14100c"}, "hat": {"type": "cap", "color": "#3a7ab8"}}, ("#14100c", "long", "#e8a83a"))
CAST["mia"] = {"skin": "#f0c8a4", "shirt": "#ffd23a", "shirt_detail": "flower", "shirt2": "#ff7ab0", "pants": "#5a9a5a", "shoes": "#ffffff", "hair": {"style": "pigtails", "color": "#6a3a1a"}, "freckles": True, "kid": True}
CAST["miad"] = {"skin": "#f0c8a4", "shirt": "#6a8a5a", "shirt_detail": "pocket", "shirt2": "#ffffff", "pants": "#4a4a5a", "shoes": "#3a2a1a", "hair": {"style": "short", "color": "#6a3a1a"}, "beard": True}
CAST["tim"] = {"skin": "#d8a078", "shirt": "#4ab8a8", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#4a4a6a", "shoes": "#ffffff", "hair": {"style": "bowl", "color": "#2a1a12"}, "kid": True, "scale": .7, "fscale": .8}
CAL = lambda d="31", m="AUGUST", *p, red=1: dict(CL(B(0, -1.0, 1.9, 2.1, 0.06, 0.6, "#fffaf0"), B(0, -0.98, 1.9, 0.5, 0.06, 2.2, "#e8433a" if red else "#e8903a"), TXT(m, 0, -0.93, 2.45, 1.7, 0.34, "#ffffff"), TXT(d, 0, -0.95, 1.45, 1.7, 1.1, "#22304a"), *[B(x, -0.95, 0.08, 0.2, 0.08, 2.62, "#8a8a92") for x in (-0.5, 0.5)], *p), wall="#7a9ab8", night=False)
LAK = lambda *p, **k: champ(B(0, -5.5, 14, 0.06, 6, 0.0, "#3a9ad8"), B(0, -2.6, 1.3, 0.12, 3.2, 0.22, "#a8784a"), *[B(a, -1.2 - 1.3 * i, 0.12, 0.3, 0.12, 0, "#7a5030") for a in (-0.55, 0.55) for i in range(3)], *p, **k)
TRU = lambda *p, **k: rue(B(1.5, -2.4, 3.4, 2.3, 1.9, 0.35, "#f4f0e8"), B(1.5, -1.43, 2.2, 0.6, 0.03, 1.3, "#e8903a"), TXT("MOVING", 1.5, -1.4, 1.6, 1.9, 0.4, "#ffffff"), B(-0.7, -2.4, 1.0, 1.5, 1.8, 0.35, "#e8903a"), B(-0.8, -1.49, 0.6, 0.5, 0.03, 1.1, "#bfe0f4"), *[B(x, -1.45, 0.6, 0.6, 0.15, 0, "#16161c") for x in (-0.6, 2.4)], *p, **k)
SAN = lambda *p: KI(B(0, -1.8, 0.7, 0.05, 0.5, 0.96, "#ffffff"), B(0, -1.8, 0.45, 0.09, 0.36, 1.0, "#e8c88a"), B(0, -1.8, 0.47, 0.05, 0.38, 1.09, "#e87a8a"), B(0, -1.8, 0.45, 0.09, 0.36, 1.14, "#e8c88a"), *p)
def FW(x, y, s, c, c2="#ffffff"):
    import math
    o = [glow(x, -4, .16 * s, .16 * s, .06, y, c2, 0.5)]
    for k in range(10):
        a = math.radians(36 * k)
        for r, w in ((.42, .1), (.78, .13), (1.12, .16)):
            o.append(glow(x + r * s * math.cos(a), -4, w * s, w * s, .05, y + r * s * math.sin(a), c, 0.35))
    return o
SKY = lambda *b: champ(*[q for f in b for q in FW(*f)], night=True)
FLO = [q for i in range(5) for q in (B(-1 + .5 * i, -1, .05, .5, .05, 0, "#8a8a4a"), B(-1 + .5 * i + .09, -1, .22, .05, .05, .47, "#8a8a4a"), B(-1 + .5 * i + .19, -1, .17, .2, .17, .28, "#7a5a3a"), B(-1 + .5 * i + .06, -.8, .12, .03, .1, 0.01, "#6a4a2a"))]
BIRD = [B(0, -1.4, .7, .14, .5, .95, "#7a5a30"), B(0, -1.4, .3, .3, .34, 1.09, "#3a8ae0"), B(0, -1.3, .22, .2, .22, 1.36, "#3a8ae0"), B(0, -1.16, .08, .06, .1, 1.42, "#ffb020"), B(-.06, -1.185, .04, .05, .01, 1.48, "#14141c"), B(.06, -1.185, .04, .05, .01, 1.48, "#14141c"), B(0, -1.24, .2, .14, .02, 1.14, "#f8f4e8")]
CAST["lil"] = {"skin": "#f4d0b0", "shirt": "#a86ad8", "shirt_detail": "flower", "shirt2": "#ffffff", "pants": "#4a4a5a", "shoes": "#ffffff", "hair": {"style": "bun", "color": "#e8b850"}}
JAR = lambda n, *p, cs=("#ffa010", "#ff7a1a", "#ffc83a"): VIDE(B(0, -1.0, 1.1, 0.06, 1.0, 0.55, "#8a5a34"), *[glow(-0.28 + 0.19 * (i % 4), -1.0 + 0.1 * (i % 3), 0.13, 0.13, 0.13, 0.66 + 0.17 * (i // 4), cs[i % 3], 0.22) for i in range(n)], B(-0.42, -0.72, 0.03, 1.1, 0.03, 0.6, "#bfe0f0"), B(0.42, -0.72, 0.03, 1.1, 0.03, 0.6, "#bfe0f0"), B(0, -1.0, 0.95, 0.12, 0.7, 1.7, "#c8a040"), B(0, -1.4, 0.84, 1.1, 0.02, 0.6, "#34465a"), B(-0.3, -0.7, 0.05, 0.6, 0.01, 0.95, "#e8f6ff"), *p)
LOOKS = {"SKY": "NIGHT", "CAL": "INDOOR_WARM", "LAK": "GOLDEN", "JAR": "DARK"}; ZS = {"LAK": -0.6, "TRU": 0.1}
CH = ['''
In this town, it's been August thirty-^first for four hundred and twelve days. | CAL() | | at 0,1.6,-1 3.8 | hook "DAY 412" ; tick ; sting@days
Every morning, we wake up. We look at the calendar. "^Yes!" | CAL() | | at 0,1.65,-1 3.7 | bell@morning ; tick@calendar ; confetti@Yes
It's the last day of summer ^vacation. Again. | place() | tim@-.45 laugh jump ; moi@.45 laugh jump | two | confetti@summer ; chime@Again
Nobody goes to ^school. The school's got a bird living in it now. | ECO(*BIRD) | | at 0,1.35,-1.4 3 | tick@school ; boing@bird
The ice cream man's been out of vanilla since day ^nine. | rue() | boulanger sad shrug | up | ding@ice ; boing@nine
And at nine o'clock at night, there's the fireworks. The ^same fireworks. | SKY((-1.9, 4.5, .8, "#ff3a7a", "#ffd23a"), (1.7, 4.8, .95, "#2ab8ff"), (0.0, 3.9, .6, "#ff9a1a", "#ffe88a")) | | at 0,3.5,-4 7.4 | bell@nine ; pop@fireworks ; pop ; pop@same
And then you go to sleep. And it's August thirty-^first. | CAL() | | at 0,1.65,-1 3.7 | tick@sleep ; magic

I'm Eli. I'm ^ten. I've been ten for a while. | rue() | moi smile wave | up | chime@Eli ; boing@while
I know every single thing that's going to happen ^today. | rue() | moi smug hands_hips | up | tick@single ; ding@today
A dog's going to steal that man's ^hat. Three. Two. One. | rue(*cat(0.9, 0.2, 0, .9, "#a8703a", "#e8c8a0")) | papi@-.3 shocked | full | tick@Three ; tick@Two ; pop@One ; boing
That lady's going to say, "Hot enough for ^you?" | rue() | mamie happy * | cl | tick@say ; boing@you
My mom's going to make me a jam sandwich. I've had four hundred and twelve jam ^sandwiches. | SAN() | maman happy | up | tick@jam ; boing@sandwiches
And at four o'clock, I'm going to jump in the ^lake. With Mia. | LAK() | moi@-.45,-1.4 laugh ; mia@.45,-1.4 laugh | at 0,1.4,-1.4 5 | bell@four ; hearts@Mia
Mia's my best friend. She lives next ^door. | LAK() | mia happy wave | up | hearts@friend ; chime@door
It's the best day in the world. It's the ^best day every day. | LAK() | moi love | cl | chime@best ; hearts@every
And yesterday, for the first time in four hundred and twelve days, something ^changed. | LAK()/OVERCAST | moi confused | cl | heartbeat@first ; sting@changed
''', '''
It was the ^dog. | rue(*cat(0, 0, 0, 1.2, "#a8703a", "#e8c8a0")) | | at 0,0.7,0 3 | tick ; heartbeat@dog
He walked up to the man. He looked at the hat. And he ^didn't steal it. | rue(*cat(0.9, 0.2, 0, .9, "#a8703a", "#e8c8a0")) | papi@-.3 confused | full | tick@hat ; sting@steal
He sat down. He looked ^tired. | rue(*cat(0, 0, 0, 1.2, "#a8703a", "#e8c8a0")) | | at 0,0.7,0 2.4 | heartbeat@sat ; heartbeat@tired
Then I saw the ^flowers. The ones in front of Mia's house. | champ(*FLO)/OVERCAST | | at 0,0.5,-1 2.8 | tick@flowers ; heartbeat@front
They were all ^brown. | champ(*FLO)/OVERCAST | | at 0,0.5,-1 2 | sting@brown
"Hot enough for you?" said the lady. And she stopped. "I'm so ^bored of saying that," she said. | rue() | mamie sad * | cl | tick@Hot ; heartbeat@stopped ; boing@bored
And there was a baby. Her name's ^Lily. Everybody loves Lily. | HAL() | lil happy hug | up | chime@baby ; hearts@Lily
She's been about to say her first word for four hundred and twelve ^days. | HAL() | lil sad | cl | heartbeat@word ; sting@days
"She's so ^close," said her mom. "She does this. Mmm. Mmm. And then it's bedtime." | HAL() | lil cry * | cl | heartbeat@close ; tick@bedtime

I'd never thought about ^that. | HAL() | moi worried | cl | heartbeat@that
My birthday's in ^September. I'm not going to turn eleven. | CAL() | | at 0,1.6,-1 2.4 | tick@September ; sting@eleven
There's a movie that's coming out in ^October. It's got robots. | rue() | tim sad * | cl | boing@October ; heartbeat@robots
My brother Tim's got a loose tooth. He's wiggled it for over a ^year. | rue() | tim worried | cl .9 | tick@loose ; boing@year
"Eli," he said. "What if it never falls ^out?" | rue() | tim sad * | cl | heartbeat@Eli ; heartbeat@out
And that's when I thought: somebody's ^doing this. | rue() | moi determined | cl | sting@thought ; ding
''', '''
So I made a list. I know everybody's day by ^heart. All of it. | HAL() | moi determined hold | up | tick@list ; ding@heart
And I started ^watching. | rue() | moi determined look_around | up | tick@started ; heartbeat@watching
The mayor? Nope. He's in the bath until ^noon. He sings. | HAL() | maire embarrassed | up | boing@bath ; ding@noon
The clock man? He's ^asleep. He's got nothing to do. | HAL() | papi sleepy | cl | tick@clock ; creak@asleep
The teachers? The teachers were having a really good ^time. | LAK() | prof laugh jump | full | boing@teachers ; confetti@time
I watched everybody in this town. For eleven days. It was the ^same day, so it's hard to say. | rue() | moi bored | cl | tick@eleven ; boing@same
There was only one person that I hadn't ^checked. | rue() | moi confused | cl | heartbeat@only ; sting@checked
Because I was ^with her. The whole time. | LAK() | moi@-.45,-1.4 smile ; mia@.45,-1.4 smile | at 0,1.4,-1.4 5 | heartbeat ; heartbeat@whole

Every night, after the fireworks, Mia says, "I forgot my ^towel." | LAK()/NIGHT | mia smile * | cl | tick@night ; heartbeat@towel
Every single night. Four hundred and twelve ^towels. | LAK()/NIGHT | moi confused | cl | heartbeat@single ; sting@towels
So last night, I ^followed her. | LAK()/NIGHT | moi worried tiptoe | full | tick@night ; heartbeat@followed
She went back to the lake. She got down on her knees at the end of the ^dock. | LAK()/NIGHT | mia@0,-1.8 r180 sit | at 0,1.0,-1.8 5 | heartbeat@lake ; creak@dock
She pulled something up, out of the water. It was a ^jar. | JAR(9) | | at 0,1.15,-1 3 | creak@pulled ; magic@jar
It was full of ^light. It was orange, like the end of a day. | JAR(16) | | at 0,1.15,-1 2.4 | magic@light ; chime@orange
And she reached up, and she caught the last little bit of the ^sun. And she put it in. | LAK(glow(0, -3.0, 0.5, 0.5, 0.2, 2.1, "#ffb03a", 1.2))/NIGHT | mia@0,-1.8 sad hold_up | at 0,1.6,-1.8 4.6 | magic@reached ; magic@sun ; click@put
She closed the ^lid. | JAR(18) | | at 0,1.15,-1 2 | click@closed ; thud@lid
And I heard the ^whole town go: click. | nplace(hour=12, minute=0) | | HORL | heartbeat ; click@click ; sting
''', '''
"^Mia?" I said. | LAK()/NIGHT | moi worried * | cl | heartbeat@Mia
She jumped so high that she nearly fell ^in. | LAK()/NIGHT | mia shocked jump | full | sting@jumped ; boing@in
"I forgot my ^towel," she said. | LAK()/NIGHT | mia worried * | cl | heartbeat@towel
"You're ^wearing it," I said. | LAK()/NIGHT | moi bored * | cl | boing@wearing
And she sat down on the dock. She put the jar on her ^lap. | LAK()/NIGHT | mia@0,-1.2 sad sit | at 0,1.0,-1.2 3.6 | heartbeat@sat ; heartbeat@lap
"How ^long?" I said. | LAK()/NIGHT | moi sad * | cl | heartbeat@long
The fireworks were still smoking, up there. A frog went by. It goes by every night. I'd never ^noticed the frog. | LAK(B(0, -1.2, .4, .25, .4, .34, "#4a9a4a"), B(-.12, -1.05, .12, .12, .12, .56, "#6aba5a"), B(.12, -1.05, .12, .12, .12, .56, "#6aba5a"), B(-.12, -.98, .06, .06, .02, .59, "#14141c"), B(.12, -.98, .06, .06, .02, .59, "#14141c"))/NIGHT | | at 0,0.6,-1.2 2.4 | heartbeat@smoking ; boing@frog
"Since the ^first one," she said. | LAK()/NIGHT | mia sad * | cl | heartbeat@first
"I just wanted one more ^day," she said. "And then I wanted one more." | LAK()/NIGHT | mia cry * | cl | heartbeat@day ; heartbeat@more

"But ^why?" I said. "It's just school." | LAK()/NIGHT | moi confused * | cl | tick@school
She didn't say ^anything. | LAK()/NIGHT | mia cry | cl .9 | heartbeat ; heartbeat@anything
"Come to my house," she said. "At seven in the ^morning. You've never been there at seven in the morning." | LAK()/NIGHT | mia sad * | cl | tick@seven ; sting@morning
And that's true. I always get up at ^eight. | LAK()/NIGHT | moi worried | cl | tick@eight ; heartbeat
Think about it. I knew that day better than anybody in the ^world. And there was one hour that I'd never seen. | LAK()/NIGHT | moi confused | cl .9 | tick@anybody ; sting@hour
So I set my ^alarm. | LITH() | moi determined | up | click@alarm
And in the morning, on the same day, one hour ^early, I looked out of my window. | LITH()/MORNING | moi confused | up | bell@morning ; heartbeat@early
And there was a ^truck. | TRU() | | at 0.6,1.5,-2 7 | sting@truck ; shake
''', '''
Her dad was carrying boxes. He was putting them ^in. | TRU() | miad@-0.4 smile | full | thud@boxes ; thud@in
There was her bed. There was her ^bike. | TRU(*[B(x + a, -0.6, 0.2 if a else 0.44, 0.44 if a == 0 else 0.2, 0.06, y, "#2a2a34") for x in (-1.95, -1.0) for a, y in ((0, 0.05), (-0.22, 0.17), (0.22, 0.17))], B(-1.5, -0.6, 0.9, 0.08, 0.07, 0.55, "#ff5a9a"), B(-1.95, -0.6, 0.07, 0.5, 0.07, 0.4, "#ff5a9a"), B(-1.05, -0.6, 0.07, 0.7, 0.07, 0.4, "#ff5a9a"), B(-1.05, -0.6, 0.12, 0.06, 0.6, 1.08, "#ffffff"), B(-1.95, -0.6, 0.35, 0.08, 0.2, 0.9, "#2a2a34")) | | at -0.6,1.1,-1.4 5 | thud@bed ; heartbeat@bike
"We ^leave at eight," said Mia. "Every morning, my dad packs the truck. And every morning, at a quarter to eight, he says, let's go tomorrow." | rue() | mia sad * | cl | heartbeat@leave ; tick@packs ; magic@tomorrow
"He doesn't know why he ^says it. He just gets this feeling." | rue() | mia sad * | cl .9 | heartbeat@says ; magic@feeling
"Leaving for ^where?" I said. | rue() | moi worried * | cl | heartbeat@where
"It's ^far," said Mia. "It's got a different ocean." | rue() | mia cry * | cl | heartbeat@far ; sting@ocean

I looked at that truck. I'd had four hundred and twelve ^extra days with her. | TRU() | moi@-0.2 sad | full | heartbeat@truck ; heartbeat@extra
And I didn't even know that they were ^extra. | rue() | moi cry | cl | heartbeat ; sting
"Why didn't you ^tell me?" | rue() | moi cry * | cl .9 | heartbeat@tell
"Because then it'd be the last ^day," she said. "You'd be sad at the lake. I wanted you to be normal at the lake." | rue() | mia cry * | cl | heartbeat@last ; hearts@normal
And her dad came out. He rubbed his ^eyes. "You know what?" he said. "Let's go tomorrow." | TRU() | miad@-0.4 sleepy * | up | creak@rubbed ; magic@tomorrow
He'd been packing that truck for over a ^year. He didn't even know why his back hurt. | TRU() | miad@-0.4 sad | cl | heartbeat@year ; boing@back
And I thought about Lily. Mmm. ^Mmm. | HAL() | lil sad | cl | heartbeat@Lily ; heartbeat@Mmm
"Mia," I said. "How many are ^in there?" | rue() | moi worried * | cl | heartbeat@many
"All of ^them," she said. | JAR(20) | | at 0,1.15,-1 2.2 | magic@All ; sting
''', '''
We sat on the dock all ^afternoon. We didn't jump in. | LAK() | moi@-.45,-1.2 sad sit ; mia@.45,-1.2 sad sit | at 0,1.1,-1.2 4.6 | heartbeat@dock ; tick@jump
"I could keep it going," she said. "I could keep it going ^forever." | LAK() | mia sad * | cl | heartbeat@keep ; magic
And I wanted to say ^yes. I really, really wanted to say yes. | LAK() | moi cry | cl | heartbeat@yes ; heartbeat@really
I thought about the lake. I thought about the robots. I thought about being the oldest ten-year-old who ever ^lived. | LAK() | moi sad look_around | up | chime@lake ; boing@robots ; tick@lived
"What's your favorite day?" I said. "Out of ^all of them." | LAK() | moi smile * | cl | tick@favorite ; chime@all
She thought about it. "Day ^six," she said. "You laughed so hard that jam came out of your nose." | LAK() | mia laugh * | cl | ding@six ; boing@jam ; hearts@nose
"What about day two hundred and ^thirty?" I said. | LAK() | moi smile * | cl | tick@thirty
She opened her ^mouth. And she closed it. | LAK() | mia confused | cl | heartbeat@mouth ; heartbeat@closed
"I don't ^know," she said. "They're all the same one." | LAK() | mia sad * | cl .9 | heartbeat@know ; sting@same

"You're not keeping ^them," I said. "You've only got one. You've just been wearing it out." | LAK() | moi sad * | cl | heartbeat@keeping ; hearts@one ; heartbeat@wearing
The jar was in her hands. The light inside was going ^brown. Like the flowers. | JAR(16, cs=("#7a5a34", "#5a4028", "#8a6a3a")) | | at 0,1.15,-1 2.6 | heartbeat@light ; sting@brown
"If I open it," she said, "it's ^September." | LAK() | mia scared * | cl | heartbeat@open ; sting@September
"I ^know," I said. | LAK() | moi cry * | cl | heartbeat@know
"Will you hold the ^other side?" | LAK() | mia cry * | cl .9 | hearts@other
''', '''
We waited for the fireworks. I'd never really ^looked at them before. | SKY((-1.9, 4.5, .8, "#ff3a7a", "#ffd23a"), (1.7, 4.8, .95, "#2ab8ff"), (0.0, 3.9, .6, "#ff9a1a", "#ffe88a")) | | at 0,3.5,-4 7.4 | pop@fireworks ; pop ; pop@looked
There's a ^green one at the end. Four hundred and twelve times, and I never saw the green one. | SKY((0, 4.3, 1.25, "#2ae84a", "#d8ffb0")) | | at 0,3.6,-4 6.4 | pop@green ; chime@never
"One," said Mia. "^Two." | LAK()/NIGHT | mia@.42,-1.2 sad ; moi@-.42,-1.2 sad | at 0,1.3,-1.2 4.4 | tick@One ; tick@Two
"^Three." | JAR(18) | | at 0,1.15,-1 2 | click@Three ; magic@Three
And all of it came out. All the ^suns. All at once. | LAK(*[glow(-2.6 + 1.3 * (i % 5), -3.2 - (i % 2), .45, .45, .2, .9 + .85 * (i // 5) + .3 * (i % 2), "#ffb03a", 0.9) for i in range(20)])/NIGHT | | at 0,2,-3 7 | magic@out ; magic@suns ; confetti@once ; shake
It was so bright that the birds woke ^up. It was warm on my face. | LAK()/GOLDEN | moi@-.45,-1.2 amazed ; mia@.45,-1.2 amazed | at 0,1.4,-1.2 4 | magic@bright ; chime@birds ; hearts@warm
And then it was just a normal ^night. It was a little bit cold. | LAK()/NIGHT | moi@-.45,-1.2 sad ; mia@.45,-1.2 sad | at 0,1.4,-1.2 4.6 | heartbeat@normal ; heartbeat@cold

I woke up at seven. I looked at the ^calendar. | CAL("1", "SEPTEMBER") | | at 0,1.6,-1 3.4 | bell@seven ; sting@calendar ; tick
I ^ran. | TRU() | moi@-0.3 determined run | full | thud@ran
She was already in the truck. She rolled down the ^window. | TRU() | mia@-0.75,-0.9 cry | at -0.7,1.4,-0.9 3.2 | heartbeat@truck ; creak@window
"Hot enough for ^you?" I said. | rue() | moi cry * | cl | boing@you ; heartbeat
She laughed so hard that she ^snorted. It was a new laugh. I'd never heard that one. | rue() | mia laugh | cl | boing@snorted ; hearts@new
She gave me the jar. It was ^empty. | JAR(0) | | at 0,1.15,-1 2.6 | tick@jar ; heartbeat@empty
And the truck went round the ^corner. | rue() | moi sad wave | full | creak@truck ; heartbeat@corner
And it was September. And I felt ^awful. | rue()/OVERCAST | moi cry | cl | heartbeat@September ; heartbeat@awful
''', '''
And then I heard somebody ^scream. | rue() | moi shocked | cl | sting@scream
It was Lily's ^mom. | HAL() | lil shocked cheer | up | shake ; confetti@mom
"She ^said it!" she yelled. "She said it! She said ^more!" | HAL() | lil laugh * | cl | confetti@said ; hearts@yelled
And Tim ran out of the house, with blood on his chin, and the biggest ^smile. | rue() | tim laugh cheer | full | thud@ran ; ding@smile
"It fell ^OUT!" | rue() | tim laugh * | cl | pop@OUT ; confetti@OUT ; shake
The dog stole a completely different ^hat. | rue(*cat(0.9, 0.2, 0, .9, "#a8703a", "#e8c8a0")) | maire@-.3 shocked | full | pop@stole ; boing@hat
My mom made me a sandwich. It was ^cheese. I nearly cried. | SAN(B(0, -1.78, 0.52, 0.06, 0.42, 1.085, "#ffc81a")) | maman happy | up | tick@sandwich ; ding@cheese ; hearts@cried
And at school, there was a girl sitting next to me that I'd never ^seen before. She'd just moved here. | ECO() | lea worried | up | bell@school ; tick@girl ; heartbeat@moved
She looked really ^sad. | ECO() | lea sad | cl | heartbeat@sad
"Did you just ^leave somebody?" I said. | ECO() | moi smile * | cl | heartbeat@leave
She nodded. So I gave her half of my ^cheese. | ECO() | moi@-.42 smile ; lea@.42 smile | two | hearts@half ; ding@cheese

I turned ^eleven. It's pretty good. You get taller. | KI(*cake(0, -1.8, 0.95, 1.2, 11)) | moi@0,-2.4 y.12 happy | at 0,1.5,-1.9 4 | pop@eleven ; boing@taller
And in October, I got a box in the ^mail. It was from a different ocean. | HAL() | moi surprised hold | up | tick@box ; chime@ocean
There was a jar in it. It had just one little ^light. | JAR(1) | | at 0,1.0,-1 2.4 | magic@jar ; magic@light
And there was a ^note. "October ninth. I saw a whale. I'm only sending you the good ones." | LITH(glow(0.75, -1.6, 0.2, 0.2, 0.2, 0.9, "#ffd23a", 0.8)) | moi cry hold | cl | tick@note ; hearts@whale ; chime@good
So I caught one, too. I sent her the day we saw the robot ^movie. | LAK() | moi@0,-1.2 happy hold_up | at 0,1.5,-1.2 4.4 | magic@caught ; boing@robot
We've got a whole ^shelf of them now. And they're all different. | VIDE(B(0, -1.4, 3.2, 0.1, 0.5, 0.9, "#8a5a34"), *[q for i, c in enumerate(("#ffd23a", "#ff7ab0", "#4ad8ff", "#9aff5a", "#ff9a3a")) for q in (glow(-1.2 + .6 * i, -1.4, .24, .24, .24, 1.1, c, 0.6), B(-1.2 + .6 * i, -1.4, .42, .08, .4, 1.5, "#c8a040"), B(-1.4 + .6 * i, -1.2, .02, .5, .02, 1.0, "#bfe0f0"), B(-1.0 + .6 * i, -1.2, .02, .5, .02, 1.0, "#bfe0f0"))]) | | at 0,1.2,-1.4 3.6 | magic@shelf ; chime@different
Subscribe. And tell me: if you could keep just one ^day in a jar, which one is it? | rue() | moi happy point | up | "WHICH DAY?"@which ; magic@jar ; hearts@day
''']
run = chapters("august", CH, "In this town, it's been August 31st for 412 days ☀️ | Full Story")
