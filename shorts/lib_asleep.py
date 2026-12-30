import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#e8b890", "shirt": "#e8433a", "shirt_detail": "star", "shirt2": "#ffd23a", "pants": "#3a5a8a", "shoes": "#ffffff", "hair": {"style": "ponytail", "color": "#8a3a1a"}, "freckles": True}, ("#8a3a1a", "long", "#5aa88a"),
     gus={"skin": "#e8b890", "shirt": "#6ac8e8", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#e8a03a", "shoes": "#ffffff", "hair": {"style": "messy", "color": "#8a3a1a"}, "kid": True, "scale": .64, "fscale": .78},
     mar={"skin": "#a87048", "shirt": "#4a4a66", "shirt_detail": "tie", "shirt2": "#e8c23a", "pants": "#2a2a3a", "shoes": "#0e0e14", "hair": {"style": "fade", "color": "#14100c"}, "kid": True},
     marh={"skin": "#a87048", "shirt": "#4a4a66", "shirt_detail": "tie", "shirt2": "#e8c23a", "pants": "#2a2a3a", "shoes": "#0e0e14", "hair": {"style": "fade", "color": "#14100c"}, "kid": True, "hat": {"type": "tophat", "color": "#22222e"}},
     lucas={"skin": "#f4cba4", "shirt": "#e8903a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#4a4a5a", "shoes": "#ffffff", "hair": {"style": "spiky", "color": "#e8c060"}, "kid": True},
     pim={"skin": "#f4d0b0", "shirt": "#8ad04a", "shirt_detail": "overalls", "shirt2": "#3a5a9a", "pants": "#3a5a9a", "shoes": "#e8433a", "hair": {"style": "bob", "color": "#1a1420"}, "glasses": True, "kid": True})
def WOR(x=0, z=-2.6, s=1.0, y=0, look=0, c="#8088a8", c2="#646b8c", n=5):  # the Worry: a huge, tired, shaggy animal
    o = [B(x, z, 2.6 * s, 1.9 * s, 1.6 * s, y + 0.5 * s, c), B(x, z + 0.5 * s, 1.7 * s, 1.35 * s, 1.0 * s, y + 1.9 * s, c), B(x - 0.7 * s, z + 0.3 * s, 0.34 * s, 0.7 * s, 0.3 * s, y + 3.1 * s, c2, rz=14), B(x + 0.7 * s, z + 0.3 * s, 0.34 * s, 0.7 * s, 0.3 * s, y + 3.1 * s, c2, rz=-14)]
    o += [B(x + dx * s, z + 0.5 * s, 0.5 * s, 0.7 * s, 0.6 * s, y, c2) for dx in (-0.95, 0.95)] + [B(x + (-1.15 + 0.46 * i) * s, z + 0.82 * s, 0.34 * s, (0.5 + 0.2 * (i % 2)) * s, 0.1 * s, y + 0.35 * s, c2) for i in range(6)]
    for i, (dx, dy, e) in enumerate(((-0.38, 2.55, 1.0), (0.38, 2.55, 1.0), (-0.02, 2.95, 0.6), (-0.7, 2.95, 0.5), (0.7, 2.95, 0.5))[:n]):
        o += [B(x + dx * s, z + 1.01 * s, 0.42 * e * s, 0.42 * e * s, 0.04, y + dy * s - 0.1 * s, "#f4f4ff"), B(x + dx * s + look * 0.08 * s, z + 1.04 * s, 0.18 * e * s, 0.2 * e * s, 0.04, y + dy * s - 0.02 * s, "#14141c")]
    return o + [B(x, z + 1.02 * s, 0.7 * s, 0.1 * s, 0.04, y + 2.12 * s, "#1a1a28")]
W1 = lambda x=0, z=-0.6, s=0.3, y=0: WOR(x, z, s, y, c="#a0abd4", c2="#8691bd", n=2)
GOAT = lambda x=0, z=-0.6, s=1.0: [B(x, z - 0.35 * s, 0.75 * s, 0.6 * s, 1.0 * s, 0.45 * s, "#f0ece4"), *[B(x + a * s, z + b * s, 0.18 * s, 0.48 * s, 0.18 * s, 0, "#d8d2c6") for a in (-0.25, 0.25) for b in (-0.7, 0.05)], B(x, z + 0.3 * s, 0.5 * s, 0.62 * s, 0.5 * s, 0.95 * s, "#f8f5ee"), B(x, z + 0.62 * s, 0.34 * s, 0.28 * s, 0.2 * s, 0.98 * s, "#e8dccb"), B(x, z + 0.6 * s, 0.14 * s, 0.26 * s, 0.1 * s, 0.74 * s, "#d8d2c6"), B(x - 0.42 * s, z + 0.3 * s, 0.36 * s, 0.14 * s, 0.1 * s, 1.3 * s, "#e8dccb", rz=-18), B(x + 0.42 * s, z + 0.3 * s, 0.36 * s, 0.14 * s, 0.1 * s, 1.3 * s, "#e8dccb", rz=18), *[B(x + a * 0.15 * s, z + 0.2 * s, 0.11 * s, 0.4 * s, 0.11 * s, 1.55 * s, "#6a5a4a", rz=-a * 12) for a in (-1, 1)], *[q for a in (-1, 1) for q in (B(x + a * 0.14 * s, z + 0.56 * s, 0.13 * s, 0.13 * s, 0.02, 1.34 * s, "#e8c04a"), B(x + a * 0.14 * s, z + 0.575 * s, 0.13 * s, 0.045 * s, 0.02, 1.385 * s, "#14141c"))], B(x, z + 0.73 * s, 0.14 * s, 0.05 * s, 0.02, 1.12 * s, "#c88a84")]
GAT = lambda *p, op=0: nrue(B(-1.5, -1.6, 0.6, 3.4, 0.7, 0, "#5a5a66"), B(1.5, -1.6, 0.6, 3.4, 0.7, 0, "#5a5a66"), B(0, -1.6, 3.6, 0.5, 0.8, 3.3, "#4a4a56"), *([B(0, -1.9, 2.4, 3.3, 0.05, 0, "#05050a"), B(-1.3, -1.0, 0.16, 3.0, 1.1, 0.1, "#6a4a34"), B(1.3, -1.0, 0.16, 3.0, 1.1, 0.1, "#6a4a34")] if op else [B(-0.6, -1.5, 1.18, 3.1, 0.2, 0.05, "#7a5638"), B(0.6, -1.5, 1.18, 3.1, 0.2, 0.05, "#7a5638"), B(0, -1.36, 2.2, 0.24, 0.12, 1.4, "#3a3a44")]), *p)
NOT = lambda *l, red=(): CL(B(0, -1.0, 2.4, 2.1, 0.06, 0.45, "#f8f0dc"), B(-1.12, -0.96, 0.12, 2.1, 0.04, 0.45, "#a8683a"), *[TXT(t, 0.05, -0.95, 2.18 - 0.36 * i, 2.1, 0.26, "#c8202e" if i in red else "#2a3a6a") for i, t in enumerate(l)])
TR = lambda *p: rue(*[B(x, z, .5, .55, .5, 0, c) for x, z, c in ((-1.9, -.6, "#2a2a34"), (-1.4, -.9, "#3a3a44"), (1.6, -.7, "#2a2a34"), (2.0, -.2, "#34343e"), (-2.3, 0, "#34343e"))], *[B(x, z, .7, .1, .7, 0, "#e8d0a0") for x, z in ((-.9, .2), (1.2, .3))], *p)
CAST["momm"] = dict(CAST["maman"], mustache="#14141c")
LOOKS = {"GAT": "NIGHT", "NOT": "INDOOR_WARM", "TR": "OVERCAST"}; ZS = {"GAT": 0.2, "TR": 0}
CH = ['''
In this town, all the grown-ups fell ^asleep. | rue() | papi@-.45 sleepy ; boulanger@.45 sleepy | two | hook "MONDAY, 4:12 P.M." ; thud ; sting@asleep
All of them. At the exact same ^time. Monday, four twelve. | place(hour=4, minute=12) | | HORL | tick@same ; bell@Monday
The baker fell asleep in the ^bread. | SHOP() | boulanger sleepy | up | thud@bread ; boing
The mayor was giving a speech. He got to the word "^and." | place() | maire sleepy point_up | up | tick@speech ; thud@and
My teacher was yelling at me. That was actually ^great. | ECO() | prof sleepy point | up | boing@yelling ; chime@great
My mom fell asleep standing up, in the kitchen, holding a ^carrot. | KI() | maman sleepy hold | up | tick@standing ; boing@carrot
The dentist fell asleep, too. There was a kid in the ^chair. He says it was a miracle. | wall("#bfe0e8") | lucas amazed * | cl | tick@dentist ; magic@miracle
"^Mom?" I said. I poked her. "Mom?" | KI() | moi confused * | cl | tick@Mom ; pop@poked
She just ^snored. | KI() | maman sleepy | cl | creak@snored
I looked out the window. The mailman was asleep on his ^bike. It was still rolling. | rue() | papa@0 y.15 sleepy sit | full | tick@window ; boing@bike ; thud@rolling

I'm Ivy. I'm ten. This is my brother, ^Gus. He's five. He bites. | rue() | moi@-.4 smile ; gus@.45 happy | two | chime@Ivy ; boing@bites
We ran outside. There were kids ^everywhere. They were all looking at each other. | rue() | lea@-.45 shocked look_around ; pim@.45 shocked look_around | two | thud@ran ; tick@everywhere
Nobody said a ^word. | rue() | mar shocked | cl | tick ; heartbeat@word
And then Gus, very quietly, said: "So… no ^bedtime?" | rue() | gus amazed * | cl | tick@quietly ; ding@bedtime
^YEAAAAH! | place() | moi@-.5 laugh cheer ; gus@.5 laugh cheer | full | confetti@YEAAAAH ; shake@YEAAAAH ; magic
''', '''
Day one was the best day in ^history. | place() | pim@-.45 laugh jump ; lea@.45 laugh jump | two | confetti@best ; chime@history
We had ice cream for dinner. We had dinner for ^breakfast. | KI(*cake(0, -1.8, 0.95, 1.2, 5)) | moi@.55,-2.4 laugh ; gus@-.55,-2.4 laugh y.25 | at 0,1.4,-1.9 4 | pop@cream ; boing@breakfast
We turned the school into a ^trampoline. | ECO() | pim laugh jump | full 1.2 | boing@school ; boing@trampoline
We had a pillow fight in the bank. We had a bank fight in the pillow ^store. | wall("#d8c0e8") | lucas@-.45 laugh ; lea@.45 laugh | two | pop@fight ; boing@store
We drove a shopping cart down the ^hill. Twice. The second time, there were nine of us in it. | rue() | gus laugh cheer | up | tick@cart ; thud@hill ; boing@nine
A kid called Marcus took the mayor's ^hat. "I'm the mayor now," he said. | place() | marh proud hands_hips * | up | pop@Marcus ; ding@hat
"^Why you?" I said. | place() | moi angry * | cl | boing@Why
"I've got the ^hat," said Marcus. | place() | marh smug * | cl | tick@hat
Nobody could argue with ^that. | place() | moi confused | cl | boing@that

Law number one: homework's ^illegal. | place() | marh determined point_up * | up | thud@one ; confetti@illegal
Law number two: everybody gets a ^goat. | champ() | marh proud * | cl | thud@two ; boing@goat
We only had one goat. It was a very busy ^goat. | champ(*GOAT()) | | at 0,0.95,-0.4 3.2 | tick@only ; boing@busy
Law number three: if you're under five, you can bite ^people. That one was Gus's idea. | place() | gus proud hands_hips * | full | thud@three ; boing@bite
We drew mustaches on the ^grown-ups. The baker already had one. We gave him another one. | SHOP() | boulanger sleepy | cl .9 | pop@mustaches ; boing@another
And at midnight, we were all still ^awake. All of us. In the street. | nrue() | lea@-.45 happy dance ; pim@.45 happy dance | two | bell@midnight ; confetti@awake
And Gus looked down to the end of the ^road. "What's that noise?" he said. | nrue() | gus worried * | cl | heartbeat@end ; creak@noise
Knock. ^Knock. | GAT() | | at 0,1.7,-1.6 6 | thud@Knock ; thud ; sting
"It's just the ^wind," I said. | nrue() | moi smile * | cl | heartbeat@wind
''', '''
Day two was still pretty ^good. | TR() | pim smile | up | tick@good
Day three wasn't. We ran out of clean ^spoons. | KI() | moi worried look_around | up | thud@three ; boing@spoons
Then plates. Then ^socks. There was garbage in the street. | TR() | | at 0,0.7,-0.3 5 | tick@plates ; tick@socks ; boing@garbage
The goat ate the ^laws. | TR(*GOAT(0, 0), B(0.05, 0.76, 0.42, 0.3, 0.03, 0.78, "#ffffff", rz=10)) | | at 0,0.95,0.2 3.2 | pop@goat ; boing@laws
Somebody tried to cook. Now there's no more ^microwave. There's no more table, either. | KI()/OVERCAST | lucas embarrassed | up | tick@cook ; thud@microwave ; boing@table
A little girl couldn't find her cat. A little boy couldn't tie his ^shoes. And they all came to me, because I was ten. | rue() | pim@-.45 sad ; gus@.45 sad | two | heartbeat@cat ; tick@shoes ; heartbeat@ten
Four hundred kids had a stomachache. And nobody knew where the medicine ^was. | TR() | lea@-.45 sad ; pim@.45 sad | two | thud@stomachache ; heartbeat@medicine
"You're the ^mayor," I said to Marcus. "Do something!" | place() | moi angry point * | cl | thud@mayor
"I've got a ^stomachache," said Marcus. | place() | marh sad * | cl | boing@stomachache

And Gus fell down. It was just his ^knee. | rue() | gus cry sit | full | thud@fell ; heartbeat@knee
But he didn't want me. He wanted ^Mom. | rue() | gus cry | cl | heartbeat@want ; hearts@Mom
So I took him home. She was still in the ^kitchen. She was still holding the carrot. | KI() | maman sleepy hold | up | heartbeat@home ; tick@carrot
Gus put his arms around her ^leg. And he stayed there all night. | KI() | gus@-.35,-1.3 sad hug ; maman@.2 sleepy | two | hearts@leg ; heartbeat@night
And I looked at my mom's ^face. I looked at it for a really long time. | KI() | moi sad | cl | heartbeat@face
She had these dark lines, under her ^eyes. I'd never seen them before. | KI(*[B(d, -2.47, .07, .016, .02, 1.745, "#b08070") for d in (-.078, .072)]) | maman sleepy | cl .85 | heartbeat@dark ; sting@eyes
How ^tired was she? | KI() | moi worried | cl .9 | heartbeat@tired
Knock. Knock. ^Knock. | GAT() | | at 0,1.7,-1.6 5 | thud@Knock ; thud ; thud ; shake
That ^wasn't the wind. | KI()/DARK | moi scared | cl | heartbeat ; sting
''', '''
There was a little book in my dad's ^pocket. | HAL()/NIGHT | papa sleepy | up | tick@book ; heartbeat@pocket
It said "Night Watch" on the ^front. | NOT("NIGHT WATCH") | | at 0,1.62,-1 3.5 | thud@Night ; sting@front
There was a list in it. With everybody's name. Everybody's ^parents. | NOT("MON: IVY'S MOM", "TUE: THE BAKER", "WED: THE MAYOR", "THU: IVY'S DAD") | | at 0,1.62,-1 3.5 | tick@list ; tick@name ; heartbeat@parents
"Every night, one of us holds the ^gate," it said. | GAT() | papa@0,-0.9 r180 determined reach | full 1.3 | heartbeat@night ; creak@gate
"All night long. We push. We don't let it see the ^kids." | GAT() | maman@0,-0.9 r180 determined reach | full 1.3 | thud@push ; sting@kids
"And we don't tell ^them." | NOT("WE DON'T", "TELL THE KIDS.", red=(0, 1)) | | at 0,1.62,-1 3.5 | heartbeat@tell
I turned to the last ^page. It was my mom's handwriting. | HAL()/NIGHT | moi worried hold | up | tick@page ; heartbeat@handwriting
"I haven't slept in nine ^days," it said. "None of us have. I think we're all going to…" | NOT("I HAVEN'T SLEPT", "IN 9 DAYS.", "I THINK WE'RE ALL", "GOING TO...") | | at 0,1.62,-1 3.5 | heartbeat@slept ; heartbeat@nine ; sting@all
And then there was just a ^line. All the way down the page. | CL(B(0, -1.0, 2.4, 2.1, 0.06, 0.45, "#f8f0dc"), TXT("GOING TO", -0.3, -0.95, 2.18, 1.4, 0.26, "#2a3a6a"), B(0.5, -0.95, 0.04, 1.5, 0.03, 0.55, "#2a3a6a", rz=16)) | | at 0,1.62,-1 3.5 | creak@line ; thud@down

"What's behind the ^gate?" said Gus. | HAL()/NIGHT | gus scared * | cl | heartbeat@gate
I looked at the list. Tonight, it was ^nobody. | NOT("MON: ASLEEP", "TUE: ASLEEP", "WED: ASLEEP", "TONIGHT: ...", red=(3,)) | | at 0,1.62,-1 3.5 | tick@list ; sting@nobody
I took Gus's hand. We ^ran. | nrue() | moi@-.4 determined run ; gus@.45 scared run | two | thud@ran ; heartbeat
Everybody was already ^there. Everybody was looking up at it. | nrue() | pim@-.45 scared ; mar@.45 scared | two | heartbeat@there ; sting@up
Knock. ^Crack. | GAT() | | at 0,1.7,-1.6 4.6 | thud@Knock ; shake@Crack ; creak@Crack
"^PUSH!" I yelled. | GAT() | moi@-.6,-0.9 r180 determined reach ; mar@.5,-0.9 r180 determined reach | full 1.4 | thud@PUSH ; shake@PUSH
Four hundred kids. We pushed as hard as we ^could. | GAT() | pim@-.9,-0.8 r180 reach ; moi@0,-0.9 r180 reach ; lea@.9,-0.8 r180 reach | full 1.4 | thud@pushed ; creak@could
And the gate ^opened. | GAT(op=1) | | at 0,1.7,-1.6 5.4 | creak@opened ; shake@opened ; sting@opened
''', '''
It was as big as a ^house. | nrue(*WOR(0, -3.2, 1.5)) | | at 0,2.4,-2.6 8 | thud@big ; shake@house ; sting
It was grey. It had way too many ^eyes. And it looked really, really tired. | nrue(*WOR(0, -2.6, 1.3)) | | at 0,3.2,-1.6 4.6 | heartbeat@grey ; sting@eyes ; creak@tired
Nobody ^moved. | nrue() | mar@-.45 shocked ; pim@.45 shocked | two | heartbeat ; heartbeat@moved
It bent down. It got really close to ^Marcus. | nrue(*WOR(0.6, -2.2, 0.9)) | mar@-.9,-0.2 r150 scared | at 0,1.7,-1.2 5 | creak@bent ; heartbeat@close
And it ^whispered. "Did you lock the door?" | nrue(*WOR(0, -2.4, 1.1)) | | at 0,2.8,-1.4 3.2 | sting@whispered ; heartbeat@lock ; creak@door
Marcus went ^white. "I… I don't know," he said. "Did I?" | nrue() | mar scared * | cl | heartbeat@white ; heartbeat@know
And he sat down on the ground. And he ^couldn't get up. | nrue() | mar scared sit | full | thud@ground ; sting@get
It went to a big kid called Lucas. He wasn't scared of ^anything. He'd eaten a bug once. | nrue() | lucas smug cross_arms | up | tick@Lucas ; boing@bug
"What if nobody ^really likes you?" it whispered. | nrue(*WOR(0, -2.4, 1.1, look=1)) | | at 0,2.8,-1.4 2.9 | heartbeat@nobody ; sting@likes
And he sat down, ^too. | nrue() | lucas cry sit | full | thud@sat ; heartbeat@too
"What if there's a ^fire?" it whispered to Pim. | nrue(*WOR(0, -2.4, 1.1, look=1)) | | at 0,2.8,-1.4 3 | heartbeat@fire ; creak@whispered
"What if they never wake ^up?" | nrue(*WOR(0, -2.4, 1.1, look=-1)) | | at 0,2.8,-1.4 2.8 | heartbeat@never ; sting@up
"What if it's your ^fault?" | nrue() | lea cry sit | full | thud@fault ; heartbeat
One by one, all the kids sat ^down. | nrue() | pim@-.45 cry sit ; mar@.45 scared sit | two | thud@One ; thud@sat ; heartbeat@down
That's when I ^knew what it was. | nrue() | moi shocked | cl | heartbeat ; ding@knew

It's ^the Worry. | nrue(*WOR(0, -2.8, 1.3)) | | at 0,2.4,-2 6 | thud@Worry ; sting@Worry
It's every "what if" in the whole ^town. The bills. The brakes. The weird noise that the heater makes. | nrue(*WOR(0, -2.6, 1.2)) | | at 0,2.4,-1.6 4.6 | heartbeat@every ; tick@bills ; tick@brakes ; creak@heater
Our parents had been holding it back every single night. So that we could ^sleep. | GAT() | maman@-.5,-0.9 r180 reach ; papa@.5,-0.9 r180 reach | full 1.3 | heartbeat@parents ; hearts@sleep
And I thought that my mom was tired because she was ^old. | nrue() | moi cry | cl .9 | heartbeat@tired ; hearts@old
And then it turned ^around. And it looked at Gus. | nrue(*WOR(0, -2.4, 1.1, look=-1)) | | at 0,2.8,-1.4 3.4 | creak@turned ; sting@Gus ; shake@Gus
''', '''
"^HEY!" I yelled. | nrue() | moi angry * | up | thud@HEY ; shake@HEY
I got in front of him. It came down, all the way to my ^face. | nrue(*WOR(0.5, -2.2, 1.0)) | moi@-.8,-0.2 r150 determined ; gus@-1.4,0.1 scared | at -0.1,1.7,-1.2 5 | creak@down ; heartbeat@face
"What if you can't take care of ^him?" it whispered. | nrue(*WOR(0, -2.4, 1.1)) | | at 0,2.8,-1.4 2.8 | heartbeat@care ; sting@him
My knees went ^funny. | nrue() | moi scared | cl | heartbeat@knees ; boing@funny
"Well," I said. "I ^might not." | nrue() | moi scared * | cl .9 | heartbeat@Well ; tick@might
It ^blinked. With all of them. | nrue(*WOR(0, -2.4, 1.1, n=5)) | | at 0,3.0,-1.4 2.8 | tick@blinked ; boing@all
Nobody had ever ^answered it before. They'd just pushed. | nrue(*WOR(0, -2.6, 1.2)) | | at 0,2.4,-1.6 4.8 | heartbeat@answered ; creak@pushed
"I burned his toast today," I said. "I lost his other shoe. But I'm still ^here." | nrue() | moi cry * | cl | tick@toast ; tick@shoe ; hearts@here
"And I'm ten," I said. "I don't know how to do my own hair. And I'm really, really ^tired." | nrue() | moi cry * | cl .9 | boing@hair ; heartbeat@tired

And a little piece of it fell ^off. | nrue(*WOR(0.4, -2.8, 1.0), *W1(-1.0, 0.1, 0.32)) | | at -0.3,1.3,-0.8 5 | pop@piece ; pop@off
It was about as big as a cat. It had ^two eyes. It was shaking. | nrue(*W1(0, 0, 0.34)) | | at 0,0.6,0.1 2.2 | chime@cat ; heartbeat@shaking
"Did you… lock the ^door?" it squeaked. | nrue(*W1(0, 0, 0.34)) | | at 0,0.7,0.1 1.7 | boing@door ; boing@squeaked
"Let's go and ^check," said Gus. And he picked it up. | nrue(*W1(0.1, 0.2, 0.2, 0.75)) | gus@0,0 smile hug * | cl 1.2 | chime@check ; hearts@picked
And it ^stopped shaking. | nrue(*W1(0, 0, 0.34)) | | at 0,0.7,0.1 1.8 | chime@stopped ; hearts@shaking
We all looked at each ^other. | nrue() | pim@-.45 amazed ; mar@.45 amazed | two | tick ; ding@other
You can't hold back the Worry. It's too ^big. | nrue(*WOR(0, -3.0, 1.4)) | | at 0,2.4,-2 7 | heartbeat@back ; thud@big
But there were four hundred of ^us. | nrue() | moi determined | cl | ding@But ; chime@us
''', '''
"What if there's a ^fire?" it whispered to Pim. | nrue(*WOR(0, -2.4, 1.1)) | | at 0,2.8,-1.4 3 | heartbeat@fire
"We've got an extinguisher," said Pim. Her voice was ^shaking. "It's under the sink. I know how to use it." | nrue() | pim scared * | cl | tick@extinguisher ; heartbeat@shaking ; ding@sink
^Pop. | nrue(*W1(0, 0, 0.34)) | | at 0,0.6,0.1 2.4 | pop@Pop ; chime
"What if the brakes ^break?" "We'll walk," said Lucy. Pop. | nrue() | lea determined * | cl | heartbeat@brakes ; pop@Pop
It turned to Lucas. "What if nobody ^really likes you?" | nrue(*WOR(0, -2.4, 0.95, look=1)) | | at 0,2.4,-1.4 3.2 | creak@turned ; heartbeat@nobody
"^We do," said Gus. "You ate a bug." | nrue() | gus happy * | cl | chime@We ; boing@bug
Lucas laughed so hard that he ^cried. Pop. Pop. | nrue() | lucas laugh | cl | hearts@laughed ; pop@Pop ; pop
"What if you're a bad ^mayor?" | nrue(*WOR(0, -2.4, 0.95)) | | at 0,2.4,-1.4 3 | heartbeat@bad ; sting@mayor
Marcus took off the ^hat. | nrue() | mar sad | cl | tick@hat ; heartbeat
"I'm a ^terrible mayor," he said. "I gave everybody a goat." | nrue() | mar cry * | cl | boing@terrible ; boing@goat
Pop. Pop. Pop. ^Pop. | nrue(*W1(-1.1, 0.2, 0.3), *W1(0, -0.2, 0.34), *W1(1.1, 0.2, 0.3)) | | at 0,0.7,0 4 | pop@Pop ; pop ; pop ; pop

By four in the morning, the street was full of ^them. Every kid had one. | nrue(*W1(-0.95, 0.35, 0.22), *W1(0.98, 0.35, 0.22)) | pim@-.45 happy ; mar@.45 smile | two 1.1 | bell@four ; hearts@Every
And the Worry wasn't as big as a house ^anymore. | nrue(*WOR(0, -1.2, 0.55)) | | at 0,1.0,-0.8 3.6 | chime@house ; boing@anymore
It was about as big as a ^dog. It lay down on my feet. | nrue(*WOR(0.35, 0.1, 0.34)) | moi@-.45 smile | full | pop@dog ; hearts@feet
"What ^if…" it said. And it yawned. | nrue(*WOR(0, -0.4, 0.4)) | | at 0,0.9,0 2 | heartbeat@if ; creak@yawned
"I know," I said. "We'll see ^tomorrow." | nrue() | moi love * | cl | hearts@know ; chime@tomorrow
And it fell ^asleep. I don't think it had ever done that before. | nrue(*WOR(0, -0.4, 0.4, n=0), *[B(dx, 0.02, 0.17, 0.03, 0.03, 0.98, "#14141c") for dx in (-0.15, 0.15)]) | | at 0,0.8,0 2 | hearts@asleep ; chime
''', '''
And in the kitchen, at six o'clock, somebody bit a ^carrot. | KI()/MORNING | maman amazed eat | up | bell@six ; pop@carrot
"Ivy?" said my mom. "Why's there a mustache on my ^face?" | KI()/MORNING | momm confused * | cl | chime@Ivy ; boing@mustache
Gus hit her like a ^train. | KI()/MORNING | gus@-.35,-1.3 laugh hug ; maman@.2 love hug | two | thud@Gus ; hearts@train ; confetti
And then she remembered. And she ^ran to the window. | KI()/MORNING | maman scared run | up | heartbeat@remembered ; thud@ran
"The gate," she said. "Who held the ^gate?" | KI()/MORNING | maman scared * | cl | heartbeat@gate ; sting
"Nobody," I ^said. "It's on my bed." | KI()/MORNING | moi smile * | cl | tick@Nobody ; boing@bed
She sat down on the floor, and she ^cried. She'd slept for four days. She said it was the best thing that had ever happened to her. | KI()/MORNING | maman cry | cl | heartbeat@floor ; hearts@cried ; chime@best
"You should've ^told us," I said. | KI()/MORNING | moi cry * | cl .9 | heartbeat@told
"I didn't want you to ^worry," said my mom. | KI()/MORNING | maman cry * | cl .9 | heartbeat ; hearts@worry
And the little thing on my shoulder said, "^Yes?" | KI(*W1(0.42, -2.8, 0.11, 1.28))/MORNING | moi laugh | cl | boing@Yes ; pop

There's no gate now. We made it into a ^swing. | champ(B(-1.2, -0.8, 0.14, 2.6, 0.14, 0, "#7a5638"), B(1.2, -0.8, 0.14, 2.6, 0.14, 0, "#7a5638"), B(0, -0.8, 2.6, 0.14, 0.14, 2.55, "#7a5638"), B(-0.35, -0.8, 0.04, 2.0, 0.04, 0.55, "#d8d0c0"), B(0.35, -0.8, 0.04, 2.0, 0.04, 0.55, "#d8d0c0"), B(0, -0.8, 0.9, 0.08, 0.4, 0.5, "#a8784a")) | gus@0,-0.75 y.3 laugh sit | at 0,1.3,-0.8 4.4 | creak@gate ; chime@swing
Everybody in town takes care of one. You feed it. You ^answer it. You put it to bed. | rue(*W1(0.98, 0.35, 0.22)) | papi@-.45 happy ; mamie@.4 happy | two | tick@feed ; ding@answer ; hearts@bed
And on Sundays, the grown-ups sleep in. That's the ^law. | place() | mar proud point_up * | up | bell@Sundays ; thud@law
It's the only one the goat didn't ^eat. | champ(*GOAT()) | | at 0,0.95,-0.4 3.2 | pop@goat ; boing@eat

But last night, we counted them. There's one ^missing. | nrue() | moi worried | up | heartbeat@counted ; sting@missing
It's a really small one. It's really quiet. It goes home with ^people. | nrue(*W1(0, -0.4, 0.3)) | | at 0,0.6,-0.3 2.6 | heartbeat@small ; creak@quiet ; sting@people
If you hear something tonight, under your bed, don't be ^scared. It's only got one question. | LITH() | moi worried | cl | heartbeat@tonight ; heartbeat@scared ; tick@question
"Did ^you lock the door?" | LITH(*W1(0, -1.6, 0.34)) | | at 0,0.7,-1.5 1.9 | heartbeat ; sting@lock ; creak@door
Subscribe. And tell me: ^did you? | nrue(*W1(0.55, 0.3, 0.26)) | moi@-.3 happy wave | up | "DID YOU LOCK IT?"@did ; hearts ; boing
''']
run = chapters("asleep", CH, "In this town, all the grown-ups fell asleep 😴 | Full Story")
