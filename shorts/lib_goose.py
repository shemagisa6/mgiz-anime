import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#4a9ad8", "shirt_detail": "overalls", "shirt2": "#c8483a", "pants": "#4a6ab8", "shoes": "#e8c02a", "hair": {"style": "pigtails", "color": "#a85a2a"}, "hat": {"type": "straw", "color": "#e8c86a"}, "freckles": True}, ("#a85a2a", "bun", "#4a9a5a"))
CAST["finch"] = {"skin": "#e8c0a0", "shirt": "#2a7a4a", "shirt_detail": "tie", "shirt2": "#e8c02a", "pants": "#1a4a2e", "shoes": "#14101c", "hair": {"style": "side", "color": "#1a1410"}, "mustache": "#1a1410"}
CAST["gran"] = dict(CAST["mamie"], shirt="#c88a4a", dress="#c88a4a", shirt2="#f4e8d0", hat={"type": "straw", "color": "#c8a04a"})
def OIE(x=0, z=-1.6, y=0, s=1.0, hat=True, mad=False):
    o = [B(x, z, .62 * s, .5 * s, .8 * s, y + .22 * s, "#f8f8f4"), B(x, z - .45 * s, .4 * s, .25 * s, .25 * s, y + .45 * s, "#f0f0ea"),
         B(x, z + .34 * s, .24 * s, .75 * s, .24 * s, y + .55 * s, "#f8f8f4"), B(x, z + .38 * s, .34 * s, .3 * s, .36 * s, y + 1.25 * s, "#f8f8f4"),
         B(x, z + .64 * s, .2 * s, .1 * s, .22 * s, y + 1.32 * s, "#ff8a1a"), B(x, z + .62 * s, .18 * s, .05 * s, .18 * s, y + 1.27 * s, "#e8701a"),
         *[B(x + a * s, z + .565 * s, .06 * s, .08 * s, .02, y + 1.42 * s, "#14141c") for a in (-.1, .1)],
         *[B(x + a * s, z + .02, .08 * s, .1 * s, .16 * s, y, "#ff8a1a") for a in (-.16, .16)], *[B(x + a * s, z + .02, .07 * s, .24 * s, .07 * s, y, "#ff8a1a") for a in (-.16, .16)],
         *[B(x + a * s, z - .02, .08 * s, .34 * s, .6 * s, y + .3 * s, "#e6e8ea") for a in (-.35, .35)]]
    if hat: o += [B(x, z + .4 * s, .5 * s, .05 * s, .5 * s, y + 1.55 * s, "#1a1a22"), B(x, z + .4 * s, .3 * s, .3 * s, .3 * s, y + 1.6 * s, "#1a1a22"), B(x, z + .4 * s, .31 * s, .06 * s, .31 * s, y + 1.62 * s, "#c8323a"), B(x, z + .47 * s, .3 * s, .07 * s, .02, y + .82 * s, "#ffd23a"), B(x, z + .485 * s, .14 * s, .14 * s, .03, y + .7 * s, "#ffd23a")]
    if mad: o += [B(x + a * s, z + .57 * s, .11 * s, .035 * s, .02, y + 1.51 * s, "#14141c", rz=r) for a, r in ((-.1, -25), (.1, 25))]
    return o
MAI = lambda *p, night=False: wall("#7a3a3a", B(0, -2.5, 1.5, .9, 1.0, 0, "#a8323a"), B(0, -2.95, 1.5, 2.4, .14, 0, "#c83a42"), *[B(a, -2.45, .16, 1.3, 1.0, 0, "#e8c02a") for a in (-.82, .82)], B(0, -2.9, 1.7, .14, .2, 2.4, "#e8c02a"), B(-2.4, -2.9, .5, 2.2, .1, .6, "#2a4a8a"), B(2.4, -2.9, .5, 2.2, .1, .6, "#2a4a8a"), *p, night=night)
GO = lambda night=False, **k: MAI(*OIE(0, -2.35, .9, 1.0, **k), night=night)
MAR = lambda *p, **k: champ(B(0, -4.2, 9, .06, 5, 0, "#3a9ad8"), *[B(a, b, .06, .9 + .2 * (i % 3), .06, 0, "#5a8a3a") for i, (a, b) in enumerate(((-3.2, -2.2), (-3.0, -2.5), (3.1, -2.2), (3.3, -2.6), (2.9, -2.4)))], *p, **k)
PAR = lambda *p, **k: champ(B(0, -4.0, 9, .07, 5, 0, "#4a4c54"), *[B(-3 + 1.5 * i, -3.6, .08, .08, 2.2, .01, "#f4f4f0") for i in range(5)], B(1.5, -4.2, 1.2, .5, 2.0, .3, "#c83a3a"), B(1.5, -4.3, 1.0, .45, 1.1, .8, "#bfe0f4"), *p, **k)
HON = lambda t="HONK!", *p: CL(B(0, -1.0, 2.6, 1.5, .05, .7, "#ffffff"), B(-.7, -1.0, .3, .3, .05, .45, "#ffffff"), TXT(t, 0, -.96, 1.42, 2.3, .62, "#e8433a"), *p)
LIN = lambda t, *l: paper([t, *l], size=.28)
LOOKS = {"MAI": "INDOOR_WARM", "GO": "INDOOR_WARM", "HON": "INDOOR_WARM", "MAR": "DAY_SUN", "PAR": "DAY_SUN"}; ZS = {"MAI": -1.0, "MAR": -.6, "PAR": -.6}
CH = ['''
In this town, the mayor is a ^goose. | GO() | | at 0,1.5,-2.3 4 | hook "OUR MAYOR" ; ding@mayor ; boing@goose
He's got a hat. He's got a chain. He's got a ^car. He can't drive it. | GO() | | at 0,2.0,-2.1 2.2 | tick@hat ; ding@chain ; boing@car
It's because of the ^law. It's a really old one. "Whoever sits in the big chair, at noon, on New Year's Day, is the mayor." | LIN("THE LAW", "WHOEVER SITS", "IN THE CHAIR", "AT NOON.") | | at 0,1.5,-1 3.7 | tick@law ; bell@noon ; ding@mayor
It says "^whoever." It doesn't say "person." | HAL() | maire worried hold | up | sting@whoever ; boing@person
And last New Year's Day, somebody left the ^window open. | MAI() | | at 0,1.4,-2.4 5 | tick@Day ; creak@window ; sting@open
There was a flap. And there was a bell. And that was ^that. | place(hour=12, minute=0) | | HORL | boing@flap ; bell@bell ; bell ; sting@that
His name's ^Gerald. He's got the job until next year. You can't fire him. People have tried. He bites. | GO(mad=True) | | at 0,2.1,-2.1 1.9 | ding@Gerald ; tick@job ; boing@tried ; sting@bites
He's been to two weddings. He's opened a hospital. He was sick in a ^tuba. | place(*OIE(-.6, .4, 0, 1.0)) | maire@.6 embarrassed | full | hearts@weddings ; ding@hospital ; boing@tuba

I'm Tess. I'm ^ten. I live at the pond, with my gran. | MAR() | moi smile wave | up | chime@Tess ; hearts@gran
And nobody listens to me. And that's a real ^shame. | rue() | moi sad | cl | heartbeat@listens ; sting@shame
Because I'm the only person in this town who speaks ^Goose. | MAR(*OIE(.8, -1.4, 0, .8, hat=False), *OIE(1.7, -1.9, 0, .7, hat=False)) | moi@-.4 happy | full | magic@only ; ding@Goose
My gran taught me. She learned it from a goose called ^Barbara. It was a hard winter. | MAR(*OIE(.9, -1.4, 0, .8, hat=False)) | gran@-.3 happy | full | hearts@gran ; ding@Barbara
''', '''
It's not even ^hard. There's only one word. It's how you say it. | MAR(*OIE(.8, -1.4, 0, .8, hat=False)) | moi@-.4 smug | full | tick@hard ; boing@word
"^Honk" means hello. | HON("HONK.") | | at 0,1.35,-1 3 | boing@Honk ; ding@hello
"^HONK" means move. | HON("HONK!") | | at 0,1.35,-1 2.7 | boing@HONK ; shake@HONK
And "honk honk" means, "I've been thinking about ^death." You don't hear that one a lot. | HON("HONK HONK") | | at 0,1.35,-1 3 | boing ; heartbeat@thinking ; sting@death
And if one of them does it really ^quietly, right next to your ear, you should run. | rue(*OIE(.62, -.1, .55, .7, hat=False)) | papa@-.1 scared | cl | heartbeat@quietly ; boing@run
So the town hired somebody to ^translate. His name's Mr. Finch. | MAI(*OIE(-.6, -1.6, 0, 1.0)) | finch@.5 smug | full | ding@hired ; sting@Finch
Mr. Finch says that he studied Goose for ^six years. In Paris. | rue() | finch smug * | cl | tick@Goose ; boing@Paris
And every morning, he comes out on the steps. And Gerald honks. And Mr. Finch tells us what he ^wants. | place(*OIE(-.9, .4, 0, 1.0)) | finch@.3 happy point | full | bell@morning ; boing@honks ; tick@wants

On Monday, Gerald said, "^Honk." | HON("HONK.") | | at 0,1.35,-1 2.8 | boing@Honk
"The mayor says that everybody has to pay ten dollars," said Mr. Finch. "For ^bread." | place() | finch happy * | up | ding@ten ; sting@bread
I looked at Gran. Gran looked at ^me. | rue() | moi@-.4 confused ; gran@.4 confused | two | tick@looked ; heartbeat@me
"That's not what he ^said," I said. | rue() | moi confused * | cl | sting@said
"I ^know it's not," said Gran. | rue() | gran worried * | cl | heartbeat@know
"What did he ^say?" said the baker. Nobody ever asks. I was so excited. | SHOP() | boulanger confused * | up | tick@say ; ding@excited
"He said that he wants to know where the ^water is." | SHOP() | moi worried * | cl | heartbeat@said ; sting@water
And the baker laughed until he had to sit ^down. | SHOP() | boulanger laugh | cl | boing@laughed ; thud@down
''', '''
On Tuesday, the mayor wanted all of the ^bikes. | place() | finch happy point * | up | tick@Tuesday ; sting@bikes
On Wednesday, he wanted the ^playground. | rue()/OVERCAST | lea cry | cl | sting@playground ; heartbeat
On Thursday, it was against the law to have a ^sandwich, unless you gave half of it to Mr. Finch. "He's very clear about that," said Mr. Finch. | place() | finch smug eat | up | tick@Thursday ; boing@sandwich ; ding@clear
And everybody was so angry at ^Gerald. | rue() | papa angry | cl | sting@angry ; heartbeat@Gerald
They threw cabbages at his car. He ate them. He thought that it was a ^parade. | rue(*OIE(.4, .1, 0, 1.0), *[B(-.6 + .5 * i, .3, .26, .24, .26, 0, "#7ac84a") for i in range(4)]) | | at .2,.8,.1 3.4 | thud@cabbages ; boing@ate ; confetti@parade
Somebody painted "BAD GOOSE" on the town hall. Gerald can't read. He stood next to it for a ^photo. | CL(B(0, -1.4, 5, 3, .05, 0, "#c8b8a0"), TXT("BAD GOOSE", -.35, -1.35, 1.75, 3.0, .55, "#c8202a"), *OIE(1.55, -1.0, 0, 1.0)) | | at .3,1.2,-1 3.9 | sting@painted ; boing@read ; pop@photo
And I was at the back, every single morning. And I was the only one who could ^hear him. | place() | moi sad | cl | heartbeat@single ; heartbeat@hear
"^Honk." Excuse me. "Honk." I'd like to go home now. | GO() | | at 0,2.05,-2.1 2.2 | boing@Honk ; heartbeat@home
"Honk ^honk." | GO() | | at 0,2.1,-2.1 1.7 | boing ; heartbeat ; sting

So I went to see ^Mr. Finch. | MAI() | moi determined walk | full | thud@went ; sting@Finch
He was in the mayor's office. He had his feet on the desk. He had ^nineteen bikes. | MAI(*[q for i in range(4) for q in (B(-1.9 + 1.2 * i, -1.5, .4, .4, .06, 0, "#2a2a34"), B(-1.4 + 1.2 * i, -1.5, .4, .4, .06, 0, "#2a2a34"), B(-1.65 + 1.2 * i, -1.5, .6, .07, .06, .42, ("#ff5a9a", "#4ab8ff", "#9ad84a", "#ffb02a")[i]))]) | finch@0,-.9 smug | full | creak@office ; boing@bikes
"You don't speak ^Goose," I said. | MAI() | moi angry * | cl | sting@Goose
And he smiled. "Of course I don't," he said. "Nobody ^does. It's a goose." | MAI() | finch smile * | cl | heartbeat@smiled ; sting@does
"^I do," I said. | MAI() | moi determined * | cl | heartbeat@do
"Well," said Mr. Finch. "Who are they going to ^believe?" | MAI() | finch evil * | cl .85 | heartbeat@Well ; sting@believe
''', '''
He was right. I told ^everybody. | rue() | moi worried * | cl | heartbeat@right ; tick@told
I told my teacher. She gave me a ^sticker. | ECO() | prof happy give | up | ding@sticker ; boing
I told the man at the newspaper. He wrote a story about my ^hat. | rue() | papi smile hold | up | tick@newspaper ; boing@hat
I told the police. They wrote down, "Girl. Hat. ^Goose." | LIN("POLICE", "GIRL.", "HAT.", "GOOSE.") | | at 0,1.5,-1 3.7 | tick@Girl ; tick@Hat ; boing@Goose
"What does he want?" said Gran. "Not Finch. ^Gerald." | KI() | gran worried * | cl | heartbeat@want ; ding@Gerald
And I realized that nobody'd ever ^asked him that. Not even me. | KI() | moi surprised | cl | sting@asked ; heartbeat@me

So that night, I climbed up the drainpipe. The window was ^open. It's always open. You'd think that they'd learn. | nrue() | moi determined climb | up | creak@drainpipe ; tick@open ; boing@learn
And Gerald was on the big chair, in the dark. He had his head under his ^wing. | GO(night=True)/DARK | | at 0,1.5,-2.3 3.8 | heartbeat@dark ; heartbeat@wing
"^Honk?" I said. | MAI(night=True)/NIGHT | moi worried * | cl | boing@Honk
He looked up so fast that his hat fell ^off. | GO(hat=False, night=True)/NIGHT | | at 0,2.0,-2.1 2.2 | sting@fast ; pop@off
Nobody'd said a word to him in ^eleven months. | GO(hat=False, night=True)/NIGHT | | at 0,2.05,-2.1 1.7 | heartbeat@word ; heartbeat@months
And he told me. It took ^two hours. It was all honks. I had to ask him to slow down. | MAI(*OIE(.6, -1.2, 0, 1.0, hat=False), night=True)/NIGHT | moi@-.5 sad sit | full | boing@told ; tick@hours ; boing@slow
He didn't fly in there to be the ^mayor. He was lost. | GO(hat=False, night=True)/NIGHT | | at 0,2.0,-2.1 2 | heartbeat@mayor ; sting@lost
He'd come home from the south, like he does every year. And his pond wasn't ^there. | PAR(*OIE(-.6, -1.2, 0, 1.0, hat=False)) | | at -.2,1.0,-1.6 4.8 | chime@home ; sting@there
He'd only gone in through that window to ask somebody for ^directions. And then there was a bell, and everybody was screaming, and he got a hat. | GO(night=True)/NIGHT | | at 0,2.0,-2.1 2.4 | tick@window ; heartbeat@directions ; bell@bell ; pop@hat
''', '''
It was a ^parking lot. | PAR()/OVERCAST | | at 0,1.0,-2.6 5.4 | thud@parking ; sting@lot
There used to be ^two ponds. There was ours. And there was the big one, on the other side of town. | MAR() | | at 0,1.2,-2.6 5.6 | tick@two ; magic@big
And one day, there were trucks. And there was a sign. It said, "Finch ^Parking." | PAR(B(-1.6, -1.6, 1.6, .8, .06, .8, "#2a7a4a"), B(-1.6, -1.6, .1, .8, .1, 0, "#5a4a3a"), TXT("FINCH", -1.6, -1.54, 1.32, 1.4, .3, "#ffd23a"), TXT("PARKING", -1.6, -1.54, 1.0, 1.4, .26, "#ffffff")) | | at -1.0,1.0,-1.7 3.8 | thud@trucks ; sting@Finch
"He's got ^kids," I told Gran. "Six of them. He doesn't know where they landed." | KI() | moi cry * | cl | heartbeat@kids ; sting@landed
And Gran got up. And she put on her ^big boots. | KI() | gran determined | cl | thud@up ; thud@boots
"There's a town meeting on ^Friday," she said. "You're going to talk." | KI() | gran determined * | cl .85 | ding@Friday ; sting@talk
"They won't ^listen," I said. | KI() | moi worried * | cl | heartbeat@listen
"When I was your age," said Gran, "I told them that the bridge was going to fall down. They gave me a ^sticker, too." | KI() | gran sad * | cl | creak@bridge ; ding@sticker
"Then we'll bring somebody who's ^louder," said Gran. | KI() | gran smug * | cl | boing@louder ; sting

The hall was full. Everybody was there. They wanted to get rid of the ^goose. | rue() | papa@-.45 angry ; maman@.45 angry | two | tick@hall ; sting@goose
"Good news!" said Mr. Finch. "The mayor has decided to ^quit. He'd like me to do it instead." | MAI(*OIE(-.9, -1.4, 0, 1.0)) | finch@.4 happy cheer | full | ding@news ; heartbeat@quit ; sting@instead
And everybody ^clapped. | rue() | mamie@-.45 happy cheer ; boulanger@.45 happy cheer | two | pop@clapped ; confetti@clapped
And Gerald looked out at all of those people, clapping. And he was so ^happy. He thought that they liked him. | GO() | | at 0,2.1,-2.1 1.9 | heartbeat@looked ; hearts@happy ; heartbeat@liked
''', '''
"^STOP!" I said. | MAI() | moi angry cheer * | up | sting@STOP ; shake@STOP
It was ^really quiet. My voice went all small. | MAI() | moi scared | cl | heartbeat@quiet ; heartbeat@small
"He never said ^any of it," I said. "Not the bread. Not the bikes. Mr. Finch can't speak Goose." | MAI() | moi worried * | cl | heartbeat@never ; sting@any ; ding@Goose
"And ^you can?" said Mr. Finch. And everybody laughed. It wasn't a nice one. | MAI() | finch laugh * | cl | sting@can ; boing@laughed
"^Prove it," said the old mayor. | rue() | maire bored * | cl | tick@Prove ; sting
So I asked Gerald a ^question. I did it properly. I put my arms out. "HONK. Honk honk HONK?" | MAI() | moi determined tpose * | up | boing@question ; boing@HONK
I've never been so ^embarrassed in my life. | MAI() | moi embarrassed | cl | boing@embarrassed
Somebody at the back said, "Oh, that ^poor girl." | rue() | mamie worried * | cl | tick@back ; heartbeat@poor
And Gerald ^stood up. | GO(mad=True) | | at 0,1.7,-2.3 3.2 | sting@stood ; heartbeat

"I asked him who sold his ^house," I said. | MAI() | moi determined * | cl | heartbeat@asked ; sting@house
And Gerald got down off the chair. He walked. ^Slap, slap, slap. All the way across the stage. | MAI(*OIE(0, -.6, 0, 1.1, mad=True)) | | at 0,1.0,-.6 3.8 | thud@Slap ; thud@slap ; heartbeat@across
He went past the old mayor. He went past the ^baker. He went past me. | MAI(*OIE(0, -.6, 0, 1.1, mad=True)) | | at 0,1.3,-.4 2.4 | thud@mayor ; thud@baker ; thud@me
And he stopped, right in front of Mr. ^Finch. | MAI(*OIE(-.7, -.8, 0, 1.0, mad=True)) | finch@.5 scared | full | sting@stopped ; heartbeat@Finch
"What's he ^saying?" said Mr. Finch. He was sweating. "What's he saying?" | MAI() | finch scared * | cl .85 | heartbeat@saying ; sting@sweating
"You ^tell us," said my gran. "Six years. In Paris." | rue() | gran smug * | cl | ding@tell ; boing@Paris
And Gerald ^bit him. | MAI() | finch shocked jump | up | pop@bit ; shake@bit ; sting@bit
''', '''
I won't tell you ^where. He couldn't sit down until March. | MAI() | finch cry | cl | boing@where ; heartbeat@March
"^FINE!" said Mr. Finch. "I made it up! I made it all up! It's just a goose! Get it off!" | MAI() | finch scared * | cl | sting@FINE ; shake@FINE ; confetti@up
And nobody ^clapped. It was really, really quiet. | rue() | papa@-.45 shocked ; maman@.45 shocked | two | heartbeat@clapped ; heartbeat@quiet
And the baker took his hat off. And he looked at me. "So what does he ^want?" he said. | rue() | boulanger sad * | cl | heartbeat@hat ; hearts@want
That's all. That's the only thing that I'd ever wanted anybody to ^ask. | MAI() | moi cry | cl | hearts@ask ; chime
So I ^told them. | MAI(*OIE(.7, -1.0, 0, 1.0)) | moi@-.4 sad * | full | heartbeat@told

It took nine days. The whole town ^dug. | PAR(B(-1.5, -1.8, 1.2, .5, 1.0, 0, "#6a4a2e"), B(-1.5, -1.8, .7, .35, .6, .5, "#5a3e26")) | papa@-.3 determined sweep ; boulanger@.7 determined sweep | full | tick@nine ; thud@dug ; dust@dug
Mr. Finch had to give back all nineteen bikes. He had to ^ride them back. One at a time. | rue(B(-.4, -.3, .5, .5, .06, 0, "#2a2a34"), B(.6, -.3, .5, .5, .06, 0, "#2a2a34"), B(.1, -.3, .9, .08, .07, .5, "#ff5a9a")) | finch@.1,-.6 y.3 sad | full | tick@nineteen ; boing@ride
People who'd never said hello were carrying the same ^bucket. | PAR() | mamie@-.45 happy hold ; maire@.45 happy hold | two | boing@hello ; hearts@bucket
And on the tenth day, it ^rained. | MAR()/OVERCAST | | at 0,1.2,-2.6 5.4 | chime@rained ; rain
And Gerald stood at the edge. He looked at the water. He didn't get ^in. | MAR(*OIE(0, -1.3, 0, 1.0, hat=False))/OVERCAST | | at 0,.9,-1.3 3.4 | heartbeat@edge ; heartbeat@in
He looked at the ^sky. | MAR(*OIE(0, -1.3, 0, 1.0, hat=False))/OVERCAST | | at 0,1.2,-1.2 2 | heartbeat@looked ; heartbeat@sky
"^HONK!" he said. And I'd never heard that one before. | HON("HONK!") | | at 0,1.35,-1 2.6 | boing@HONK ; shake@HONK ; heartbeat@before
But I knew what it meant. It's what my gran yells, every night, off the back ^step. "Dinner!" | MAR() | moi cry | cl | hearts@gran ; bell@Dinner
''', '''
And way up, on the ^wind, something went, "Honk." | champ(*[q for i in range(6) for q in (B(-2.2 + .85 * i, -5, .3, .16, .5, 4.2 + .35 * (2.5 - abs(2.5 - i)), "#f8f8f4"), B(-2.2 + .85 * i, -5, .85, .06, .22, 4.3 + .35 * (2.5 - abs(2.5 - i)), "#d8dce0"), B(-2.2 + .85 * i, -4.6, .12, .12, .4, 4.25 + .35 * (2.5 - abs(2.5 - i)), "#f8f8f4"), B(-2.2 + .85 * i, -4.35, .1, .06, .12, 4.27 + .35 * (2.5 - abs(2.5 - i)), "#ff8a1a"))]) | | at 0,3.4,-4.5 6 | heartbeat@up ; magic@wind ; boing@Honk
There were ^six of them. They came down really badly. One of them hit a tree. | MAR(*[q for i in range(6) for q in OIE(-2.0 + .8 * i, -1.6 - .3 * (i % 2), 0, .55, hat=False)]) | | at 0,.8,-1.7 4.6 | ding@six ; boing@badly ; thud@tree
They were all talking at once. It was mostly about ^sandwiches. | MAR(*[q for i in range(3) for q in OIE(-.9 + .9 * i, -1.3, 0, .8, hat=False)]) | | at 0,.9,-1.3 2.8 | boing@talking ; boing@once ; ding@sandwiches
And Gerald counted them. He counted them ^twice. | MAR(*OIE(0, -1.3, 0, 1.0, hat=False)) | | at 0,1.2,-1.2 2.2 | tick@counted ; hearts@twice
And then he got in the ^water. | MAR(*OIE(0, -3.2, -.2, 1.0, hat=False), *[q for i in range(6) for q in OIE(-2.2 + .88 * i, -4.0 + .5 * (i % 2), -.1, .5, hat=False)]) | | at 0,.7,-3 4.6 | magic@water ; hearts

So that was ^that. We needed a new mayor. And on New Year's Day, we all stood around the chair. | MAI() | | at 0,1.4,-2.4 4.8 | tick@that ; ding@mayor ; heartbeat@chair
And nobody sat ^down. | rue() | maire@-.45 embarrassed ; boulanger@.45 embarrassed | two | heartbeat@sat ; tick@down
"He did open a ^pond," said the baker. "What did you ever open?" he asked the old mayor. | rue() | boulanger smug * | cl | ding@pond ; boing@open
And it was eleven fifty-nine. And I went over to the ^window. And I opened it. | MAI() | moi smug reach | up | tick@eleven ; tick@went ; creak@window
There was a ^flap. | GO() | | at 0,1.5,-2.3 3.8 | boing@flap ; bell ; confetti@flap
I'm the official translator now. It's a really easy ^job. On the first day, he had just one thing to say. | MAI(*OIE(-.6, -1.4, 0, 1.0)) | moi@.5 proud | full | ding@official ; tick@job
"^Honk honk." | HON("HONK HONK") | | at 0,1.35,-1 2.8 | boing ; heartbeat
"The mayor says thank you for the ^bread," I said. | place() | moi embarrassed * | cl | boing@says ; hearts@bread
Subscribe. And tell me: which animal would be a better ^mayor? | rue() | moi happy point | up | "WHICH ANIMAL?"@which ; boing ; confetti@mayor
''']
run = chapters("goose", CH, "In this town, the mayor is a goose 🦢 | Full Story")
