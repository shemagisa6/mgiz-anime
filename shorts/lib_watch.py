import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#a8704a", "shirt": "#c8433a", "shirt_detail": "jacket", "shirt2": "#f4e8d0", "pants": "#3a4a6a", "shoes": "#e8e8e8", "hair": {"style": "curly", "color": "#1a1210"}}, ("#1a1210", "curly", "#e8a03a"),
     odell={"skin": "#7a4a30", "shirt": "#4a5a3a", "shirt_detail": "vest", "shirt2": "#c8b890", "pants": "#4a4038", "shoes": "#2a2018", "hair": {"style": "short", "color": "#c8c8cc"}, "beard": "#c8c8cc", "glasses": True},
     sam={"skin": "#f0c8a0", "shirt": "#4a8ae8", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#3a3a4a", "shoes": "#e8c83a", "hair": {"style": "spiky", "color": "#d89a3a"}, "kid": True})
def MANN(x, z, s=1.0, y=0, k="#2a2c3a", face=False, arm=False):   # the man on the hill: a long coat, a hat, no face
    f = lambda dx, dz, w, h, d, dy, c, **q: B(x + dx * s, z + dz * s, w * s, h * s, d * s, y + dy * s, c, **q)
    return [f(0, 0, .56, 1.25, .34, .5, k), *[f(a, 0, .2, .52, .22, 0, k) for a in (-.15, .15)], f(0, 0, .36, .36, .32, 1.77, "#4a4c5c"), f(0, 0, .72, .06, .6, 2.1, k), f(0, 0, .42, .26, .38, 2.14, k), f(0, 0, .44, .06, .4, 2.15, "#5a2a30"), f(0, .175, .1, 1.2, .01, .52, "#1a1a24"),
            *([f(a, 0, .16, 1.2, .2, .55, k) for a in (-.37, .37)] if not arm else [f(-.37, 0, .16, 1.2, .2, .55, k), f(.72, 0, .85, .16, .2, 1.56, k)]), *(eyes(x, z + .17 * s, y + 1.92 * s, "#e8f0ff", .55 * s) if face else [])]
HGT = [B(0, -8.5, 9, .8, 5, 0, "#3a6a3a"), B(0, -8.9, 6, .8, 3.6, .8, "#427242"), B(0, -9.2, 3.4, .7, 2.4, 1.6, "#4a7a4a")]
HIL = lambda *p: champ(*HGT, *p)
HILN = lambda *p: champ(*HGT, *p, night=True)
FAR = lambda *p, **k: HIL(*MANN(0, -9.0, .95, 2.3, **k), *p)
FARN = lambda *p, **k: HILN(*MANN(0, -9.0, .95, 2.3, **k), *p)
BEN = [B(0, -.35, 2.2, .1, .6, .55, "#8a5a32"), B(0, -.62, 2.2, .5, .1, .75, "#8a5a32"), *[B(a, -.35, .12, .55, .5, 0, "#5a3a22") for a in (-.9, .9)]]
HUT = lambda *p, **k: R("home", B(0, -4.0, 2.4, 1.3, .06, 1.1, "#1a2a4a" if k.get("night", True) else "#9ac8f0"), *[B(a, -3.95, .1, 1.5, .08, 1.0, "#6a4426") for a in (-1.2, 0, 1.2)], *[B(0, -3.95, 2.5, .1, .08, b, "#6a4426") for b in (1.0, 2.4)], *p, bare=True, wall="#8a6a4a", window_x=30, **dict(dict(night=True), **k))
BOK = lambda *l: CL(B(0, -1.0, 2.3, 1.6, .06, .62, "#7a4a28"), B(0, -.96, 2.1, 1.45, .04, .7, "#f0e4c0"), *[TXT(t, 0, -.92, 1.92 - .24 * i, 1.8, .2, "#3a2a1a") for i, t in enumerate(l)])
TRE = [B(x, -4.6 - .3 * (i % 2), .42, 5.2, .42, 0, "#3a2a22") for i, x in enumerate((-3.4, -2.2, 2.2, 3.4))] + [B(x, -4.7, 1.7, 1.5, 1.5, 3.4, "#1c3a28") for x in (-3.3, -2.3, 2.3, 3.3)]
def IT(x, z, s=1.0, y=0): return [B(x, z, 1.5 * s, 3.4 * s, .7 * s, y, "#08080c"), *[B(x + a * s, z + .1, .22 * s, 2.6 * s, .24 * s, y + .3 * s, "#0c0c12") for a in (-1.0, -.7, .7, 1.0)], *sum([eyes(x + a * s, z + .37 * s, y + b * s, "#ff5a3a", .9 * s) for a, b in ((-.3, 2.9), (.32, 2.6), (0, 2.2), (-.35, 1.7), (.3, 1.4))], [])]
LOOKS = {"HIL": "DAY_SUN", "HILN": "NIGHT", "FAR": "DAY_SUN", "FARN": "NIGHT", "HUT": "DARK", "BOK": "INDOOR_WARM"}
ZS = dict(HIL=0, HILN=0, FAR=0, FARN=0, HUT=-1.8)
CH = ['''
In this town, there's a man on the ^hill. | FARN() | | at 0,3.0,-8.5 6.0 | hook "DON'T BLINK" ; heartbeat ; sting@hill
And somebody always has to be ^watching him. | HILN(*BEN) | moi scared | up | heartbeat@always ; sting@watching
He only moves when nobody's ^looking. | FARN() | | at 0,3.5,-8.8 4.0 | heartbeat@moves ; sting@looking ; shake@looking
So we take turns. There's a bench, and a ^clock, and a list. It's been going for a hundred and eleven years. | HIL(*BEN) | mamie@-.5 smile sit ; papi@.5 smile sit | two 1.1 | tick@bench ; tick@clock ; sting@hundred
It's every minute, of every day. It's birthdays. It's snow. Once, there was a wedding, and the whole thing happened on the ^bench. | HIL(*BEN) | boulanger@-.45 love sit ; prof@.45 love sit | two 1.1 | tick@birthdays ; hearts@wedding ; boing@bench
My mom does Mondays. My ^dentist does Thursdays. The mayor does Christmas, because nobody else wants to. | FAR(*BEN) | maire bored sit | up | tick@Mondays ; tick@dentist ; boing@Christmas
Nobody knows who he is. Nobody knows what he ^wants. | FARN() | | at 0,3.2,-8.8 4.6 | heartbeat@knows ; sting@wants
But everybody knows how ^close he is. There used to be four hills. | HIL() | odell worried * | up | heartbeat@close ; sting@four

I'm Desmond. I'm eleven. And tonight's my first ^watch. | HILN(*BEN) | moi worried sit | up | ding@Desmond ; heartbeat@first
You get two hours. You get a blanket. And you get a cup of ^cocoa. And you're not allowed to look down at it. | HILN(*BEN) | moi scared sit h=cup | up | tick@hours ; tick@blanket ; boing@cocoa
And there's always two of you. So that one of you can ^blink. | HILN(*BEN) | moi@-.45 worried sit ; sam@.45 happy sit | two | tick@two ; sting@blink
My partner was Sam. Sam's my best friend. He once fell asleep at a ^fire drill. | HILN(*BEN) | sam sleepy sit | cl | ding@Sam ; boing@drill
"This is going to be so ^easy," said Sam. | HILN(*BEN) | sam happy * | cl | boing ; heartbeat ; sting@easy
''', '''
There's a man who runs it all. He's called Mr. Odell. He's got one good eye, and he's very proud of ^it. | HILN() | odell proud | up | tick@runs ; boing@eye
"There are four ^rules," he said. | HUT() | odell determined point_up * | up | thud@rules
"Never both look away. Say it out loud, before you blink. Never run. And never, ever ^wave at him." | BOK("1. NEVER BOTH LOOK AWAY.", "2. SAY 'BLINK' FIRST.", "3. NEVER RUN.", "4. NEVER WAVE.") | | at 0,1.4,-1 2.5 | tick@both ; tick@loud ; tick@run ; sting@wave
"What happens if you ^wave?" said Sam. | HILN() | sam worried * | cl | heartbeat@happens
"In 1962," said Mr. Odell, "somebody ^did." | HILN() | odell sad * | cl | heartbeat ; sting@did
And we waited. But that was all that he ^said. | HILN() | moi@-.45 worried ; sam@.45 worried | two | heartbeat@waited ; boing@said

And he left us there. It was ten o'clock. It was really ^dark. | nplace(hour=10, minute=0) | | HORL | bell@left ; heartbeat@dark
And he was up there. He was standing really ^still. He had his hat on. You couldn't see any face. | FARN() | | at 0,3.6,-8.8 3.6 | heartbeat@up ; heartbeat@still ; sting@face
"Blink," I said. And Sam looked. And I ^blinked. | HILN(*BEN) | moi worried sit * | cl | tick@Blink ; heartbeat
"Blink," said Sam. And I looked. And Sam ^blinked. | HILN(*BEN) | sam worried sit * | cl | tick@Blink ; heartbeat
And it's fine. It's actually quite boring. You start to ^talk about stuff. We talked about sharks. | HILN(*BEN) | moi@-.45 happy sit ; sam@.45 laugh sit | two | ding@fine ; boing@sharks
And then something flew right into my ^face. | HILN(*BEN, B(.05, .55, .24, .12, .1, 1.62, "#e8e0c8"), B(.05, .6, .05, .16, .05, 1.6, "#6a5a3a")) | moi shocked sit | cl | sting@flew ; shake@face
It was a ^moth. It was just a moth. | HILN(*BEN) | moi embarrassed sit | cl | boing@moth
But I'd yelled. So Sam had looked at ^me. | HILN(*BEN) | sam shocked sit r-35 | cl | heartbeat@yelled ; sting@me
It was half a second. We both looked ^back. | HILN(*BEN) | moi@-.45 scared sit ; sam@.45 scared sit | two | heartbeat ; heartbeat@half ; sting@back
And the hill was ^empty. | HILN() | | at 0,3.2,-8.8 5.0 | heartbeat ; sting@empty ; shake@empty
''', '''
"Where is he?" said Sam. "Dez. Where ^is he?" | HILN(*BEN) | sam scared * | cl | heartbeat ; sting@is
He was at the ^gate. | HILN(*[B(-2.2 + .4 * i, -3.0, .1, 1.1, .08, 0, "#d8d0c0") for i in range(12) if i not in (5, 6)], *MANN(0, -3.1, 1.0)) | | at 0,1.4,-2.6 3.6 | sting@gate ; shake@gate ; heartbeat
That's two hundred steps. He'd done it in half a ^second. | HILN(*MANN(0, -3.1, 1.0)) | | at 0,1.7,-2.8 2.9 | heartbeat@hundred ; sting@second
He was so much bigger than I'd ^thought. His coat was all wet, and it didn't move in the wind. | HILN(*MANN(0, -2.6, 1.15)) | | at 0,1.6,-2.4 3.2 | heartbeat@bigger ; creak@wet ; sting@wind
And he had one arm ^up. | HILN(*MANN(-.25, -2.6, 1.0, arm=True)) | | at .1,1.5,-2.4 2.9 | creak@arm ; sting@up
He was pointing. He was pointing right at ^us. | HILN(*BEN) | moi@-.45 scared ; sam@.45 scared | two | heartbeat@pointing ; sting@us
"Don't ^run," I said. "Rule three." | HILN() | moi scared * | cl | thud@run ; heartbeat@three
"I'm not running," said Sam. "My legs are ^running. I'm staying here." | HILN() | sam scared * | cl | boing@legs ; boing@staying

So there's a bell, under the bench. You ring it if there's ^trouble. And nobody's rung it since 1962. | HILN(*BEN, B(.55, -.1, .3, .28, .3, .1, "#e8b83a"), B(.55, -.1, .12, .1, .12, .38, "#8a6a1a")) | | at .25,.6,-.2 2.2 | tick@bell ; heartbeat@trouble ; sting@since

I rang it. And I kept on ^looking. | HILN() | moi determined | cl | bell ; bell@kept ; heartbeat@looking
You don't know how hard that is. Your eyes start to ^burn. They fill right up. And he goes all blurry. | HILN() | moi cry | cl .8 | heartbeat@hard ; heartbeat@burn ; creak@blurry
And everybody ^came. They came in their pajamas. They all stood in a line, and they all looked at him. | HILN() | mamie@-1.4,-.2 scared ; maire@-.5,-.3 worried ; prof@.5,-.3 scared ; papi@1.4,-.2 worried | at 0,1.3,-.2 3.8 | thud@came ; boing@pajamas ; heartbeat@line
Two hundred people. And nobody said a ^word. | HILN(*MANN(-.25, -3.1, 1.0, arm=True)) | | at .1,1.5,-2.8 3.4 | heartbeat ; heartbeat@nobody ; sting@word
''', '''
They stayed there all night. They took it in ^turns, in rows. And by the morning, everybody hated me. | HIL()/MORNING | moi sad | up | heartbeat@night ; hearts@hated
"A ^moth," said my dentist. | HIL() | papa angry * | up | boing@moth
It was on the front page. They'd even drawn the ^moth. | paper(["MOTH BOY", "LOSES THE MAN"], size=.3) | | at 0,1.45,-1 3.2 | thud@front ; boing@moth
Now he was at the gate, so they moved the ^bench back. They'd done it before. There's a mark for every time. | HIL(*[B(-1.4 + .7 * i, .3, .4, .02, .3, 0, "#e8e0d0") for i in range(5)], *BEN) | | at 0,.8,-.1 3.6 | thud@moved ; tick@mark ; heartbeat
But I'd been looking at him for longer than ^anybody. And I'd seen something. | HIL() | moi worried | cl | heartbeat@longer ; sting@something
"Mr. Odell," I said. "He wasn't pointing at ^us." | HUT(night=False) | moi determined * | cl | heartbeat ; sting@us
"He was pointing a bit to the ^left." | HUT(night=False) | odell worried | cl | creak ; sting@left
And Mr. Odell went very quiet. And he got out the big ^book. | BOK("1913  THE OLD MILL", "1931  THE CHURCH", "1947  THE BRIDGE", "1962  THE SCHOOL") | | at 0,1.4,-1 2.5 | thud@book ; heartbeat@quiet
"There's nothing on the left," he said. "It's only ^trees." | HUT(night=False) | odell scared * | cl .85 | heartbeat@nothing ; creak@trees

It's every single place that he's ever ^moved to. | BOK("1913  THE OLD MILL", "1931  THE CHURCH", "1947  THE BRIDGE", "1962  THE SCHOOL") | | at 0,1.45,-1 2.2 | tick@single ; heartbeat@moved
And I got a map, and I got a ^pencil. And I drew them all in. | HUT(P("table", 0, -2.0, w=2.0, d=.9), night=False) | moi@0,-2.8 determined | up | tick@map ; tick@pencil
And everybody'd always said that he was coming closer to the ^town. | place() | maire scared point * | up | heartbeat@coming ; sting@town
But he ^wasn't. He was going around it. | CL(B(0, -1.0, 2.2, 1.6, .04, .65, "#e8dcb8"), B(0, -.97, .6, .4, .02, 1.2, "#c87a5a"), *[B(a, -.96, .12, .12, .02, b, "#d8323a") for a, b in ((-.8, 1.5), (-.42, 1.8), (.3, 1.85), (.75, 1.6), (.85, 1.2))]) | | at 0,1.4,-1 2.3 | sting@going ; heartbeat@around
He'd always kept the same distance. It was like he was walking round a ^fence. | HILN(*MANN(0, -3.4, 1.0)) | | at 0,1.5,-3.0 3.4 | heartbeat@distance ; sting@fence
Now, who walks round and round a ^fence? | HUT(night=False) | moi shocked | cl .85 | tick@Now ; heartbeat ; sting@fence
A ^guard does. | HILN(*MANN(0, -3.0, 1.0)) | | at 0,1.85,-2.8 2.4 | heartbeat ; sting@guard ; shake@guard
''', '''
"He isn't watching us," I said. "He's watching something ^else." | HUT(night=False) | moi scared * | cl | heartbeat@us ; sting@else
And Mr. Odell sat down. "In 1962," he said. "The girl who waved. She was ^happy." | HUT(night=False) | odell sad sit * | up | thud@sat ; heartbeat@waved ; sting@happy
"She said that he waved ^back." | HUT(night=False) | odell sad * | cl .85 | heartbeat ; sting@back ; hearts@back
"She went right up the hill," he said. "She was seven. She came back with a ^flower. And everybody screamed at her." | HIL(B(.46, .3, .04, .35, .04, .75, "#4ab83a"), B(.46, .3, .18, .18, .08, 1.08, "#ffd83a")) | gir happy | up | hearts@seven ; ding@flower ; sting@screamed
"Who ^was she?" I said. | HUT(night=False) | moi worried * | cl | heartbeat
"She's my ^sister," said Mr. Odell. "We never let her do it again." | HUT(night=False) | odell embarrassed * | cl | hearts@sister ; heartbeat@never
So I looked at the map again. And I looked where he was ^pointing. | HUT(P("table", 0, -2.0, w=2.0, d=.9), night=False) | moi@0,-2.8 worried think | up | tick@map ; sting@pointing
It was the woods. It was the bit behind our ^school. | foret(*TRE)/NIGHT | | at 0,1.8,-2.6 5.0 | creak@woods ; sting@school
Nobody goes in there. There isn't a rule about it. You just ^don't. Even the birds don't. | foret(*TRE)/NIGHT | | at 0,2.4,-2.6 4.0 | heartbeat@rule ; creak@birds

And that night, the whole town was out there, on the grass, watching the ^man. | HILN() | mamie@-1.4,-.2 worried ; boulanger@-.5,-.3 scared ; prof@.5,-.3 worried ; maire@1.4,-.2 scared | at 0,1.3,-.2 3.8 | heartbeat@town ; sting@man
Every single person. All two hundred of ^them. They all had their backs to the trees. | HILN(*TRE, *[B(x, -2.4 - .2 * (i % 2), .44, 1.0, .3, .55, c) for i, (x, c) in enumerate(((-1.6, "#5a3a7a"), (-.8, "#7a2a3a"), (0, "#2a5a4a"), (.8, "#3a4a8a"), (1.6, "#6a5a2a")))], *[B(x, -2.4 - .2 * (i % 2), .34, .36, .3, 1.55, "#3a2a22") for i, x in enumerate((-1.6, -.8, 0, .8, 1.6))]) | | at 0,1.6,-2.2 4.2 | heartbeat@hundred ; creak@backs ; sting@trees
They'd got lamps. They'd got chairs. Somebody'd brought ^sandwiches. They were all so careful to never look away. | HILN(glow(-1.1, .2, .2, .3, .2, .5, "#ffc860", 1.2), glow(1.1, .2, .2, .3, .2, .5, "#ffc860", 1.2)) | papi@-.5 determined eat ; papa@.5 determined | two 1.1 | tick@lamps ; boing@sandwiches ; heartbeat@careful
And I ^thought, oh no. | HILN() | moi shocked | cl | heartbeat ; sting@thought
And I turned ^round. | HILN() | moi scared r150 | cl | creak ; heartbeat ; sting@round
''', '''
There was nothing there. It was just ^trees. | foret(*TRE)/NIGHT | | at 0,1.8,-2.6 4.6 | heartbeat@nothing ; creak@trees
And then one of the trees ^breathed. | foret(*TRE, *IT(0, -4.4, 1.0))/NIGHT | | at 0,1.9,-3.6 4.6 | heartbeat ; sting@breathed ; shake@breathed
I can't really tell you what it ^looked like. It had too many arms. It had too many of everything. | foret(*TRE, *IT(0, -3.9, 1.0))/NIGHT | | at 0,2.0,-3.4 4.0 | sting@looked ; heartbeat@arms ; creak@everything
And it was ^smiling. | foret(*TRE, *IT(0, -3.6, 1.0), B(0, -3.2, .8, .1, .04, 2.05, "#ffffff"), *[B(-.32 + .13 * i, -3.18, .06, .12, .04, 2.0, "#ffffff") for i in range(6)])/NIGHT | | at 0,2.1,-3.2 2.4 | sting@smiling ; shake@smiling ; heartbeat
"Sam," I said. "Don't look at the man. Look at ^me. Look behind me." | HILN() | moi scared * | cl | heartbeat@Sam ; sting@behind
And Sam looked. And he made a ^noise like a kettle. | HILN() | sam shocked | cl .85 | sting@looked ; boing@kettle

And I got it. I finally got it. The man can only move when nobody's ^looking at him. | HILN(*MANN(0, -3.0, 1.0)) | | at 0,1.6,-2.8 3.0 | ding@finally ; heartbeat@move ; sting@looking
He's been trying to do his job, for a hundred and eleven ^years. And we wouldn't let him. | HILN(*MANN(-.25, -3.0, 1.0, arm=True)) | | at .1,1.5,-2.8 3.0 | heartbeat@job ; hearts@let
He's never once taken a step toward us. We'd only ever measured it ^wrong. | HUT() | odell shocked | cl | heartbeat@step ; sting@wrong
We'd ^frozen him. We'd frozen the only one who was keeping us safe. We'd given him a bench, and a list. | HILN(*BEN) | moi cry | cl | sting@frozen ; hearts@safe ; heartbeat@bench
So I did the stupidest thing that I've ever ^done. I got up on the bench. | HILN(*BEN) | moi@0,-.35 determined y.65 | at 0,2.0,-.3 3.2 | heartbeat@stupidest ; thud@bench
And I shouted, "Everybody! ^Close your eyes!" | HILN(*BEN) | moi@0,-.35 angry * y.65 | at 0,2.3,-.3 2.0 | sting@Everybody ; bell@Close ; shake@Close
''', '''
Nobody did it. Of course ^nobody did it. | HILN() | mamie@-1.4,-.2 shocked ; boulanger@-.5,-.3 shocked ; prof@.5,-.3 shocked ; maire@1.4,-.2 angry | at 0,1.3,-.2 3.8 | heartbeat ; boing@nobody
"He's gone mad!" shouted my ^dentist. "It's the moth boy! Don't listen to him!" | HILN() | papa angry point * | up | sting@mad ; boing@moth
And behind them, that thing took a ^step. | foret(*TRE, *IT(0, -3.4, 1.0))/NIGHT | | at 0,1.9,-3.2 4.6 | thud@step ; shake@step ; heartbeat
And then this tiny old lady came out to the front. She'd got a ^walking stick, and a really big smile. | HILN(B(.42, .25, .06, 1.0, .06, 0, "#6a4426")) | rosie happy | up | tick@lady ; hearts@smile
It was Mr. Odell's ^sister. She was eighty-one. | HILN() | odell@-.5 shocked ; rosie@.45 happy | two | ding@sister ; hearts
And she looked up at the man. And she ^waved. | HILN() | rosie happy wave | up | heartbeat ; magic@waved ; hearts@waved
"Hello, ^you," she said. "I'm so sorry about all this." | HILN() | rosie love * | cl | hearts@Hello ; chime@sorry
"He's never hurt ^anybody," she said to us. "He gave me a daisy. What did you lot ever give him?" | HILN() | rosie angry * | cl | heartbeat@hurt ; hearts@daisy ; sting@lot
And she put her hands over her ^eyes. | HILN() | rosie smile | cl | heartbeat@hands ; tick@eyes

And then Mr. Odell shut his one good ^eye. | HILN() | odell sleepy | cl | heartbeat ; tick@eye
And then my mom did. And then Sam. And then the ^mayor. One at a time, all along the line, they all closed their eyes. | HILN() | maman@-1.4,-.2 sleepy ; maire@-.5,-.3 sleepy ; prof@.5,-.3 sleepy ; papa@1.4,-.2 sleepy | at 0,1.3,-.2 3.8 | tick@mom ; tick@Sam ; tick@mayor ; heartbeat@line
And I looked at him, one last time. And I said, "^Go." | HILN(*MANN(0, -3.0, 1.0, face=True)) | | at 0,1.8,-2.8 2.2 | heartbeat@last ; sting@Go
And I ^blinked. | HILN() | moi sleepy | cl .85 | heartbeat ; thud ; sting@blinked
''', '''
I've never heard anything like it. It was like a ^train going past, really close to your face. | NOIR() | | at 0,1.4,-2 3 | thud ; shake@train ; sting@train ; thud@face
And then there was this scream. And it wasn't a ^person's. | NOIR() | | at 0,1.4,-2 2.6 | sting@scream ; shake@scream ; heartbeat
Somebody grabbed my hand. I think it was my ^dentist. | NOIR() | | at 0,1.4,-2 2.8 | thud@grabbed ; boing@dentist
And then it was quiet. You could hear the ^crickets. | HILN(*BEN) | | at 0,1.0,-.2 4.0 | heartbeat ; tick@quiet ; tick@crickets
"Can we ^look?" whispered Sam. "I've got an itchy eye." | HILN() | sam sleepy * | cl | heartbeat ; boing@itchy
Nobody moved. We all stood there with our eyes shut, like we were waiting for a ^cake. | HILN() | mamie@-1.4,-.2 sleepy ; maire@-.5,-.3 sleepy ; prof@.5,-.3 sleepy ; papi@1.4,-.2 sleepy | at 0,1.3,-.2 3.8 | heartbeat@shut ; boing@cake

And we looked. And the trees were just ^trees. | foret(*TRE)/MORNING | | at 0,1.8,-2.6 5.0 | chime@looked ; magic@trees
And there was a hat, on the ^grass. | HILN(B(0, .2, .72, .05, .6, 0, "#121218"), B(0, .2, .42, .26, .38, .05, "#121218")) | | at 0,.35,.2 2.0 | heartbeat ; hearts@grass
We put it back up on the hill. We put it on a ^post, so he can find it. | HIL(B(0, -9.0, .16, 1.8, .16, 2.3, "#8a5a32"), B(0, -9.0, .8, .06, .7, 4.1, "#121218"), B(0, -9.0, .46, .3, .42, 4.16, "#121218")) | | at 0,3.4,-8.8 4.0 | tick@back ; hearts@find

So we don't watch him ^anymore. But there's still a bench. And there's still a list. | HIL(*BEN) | mamie@-.5 happy sit ; papi@.5 happy sit | two 1.1 | ding@anymore ; tick@list
Because now, we face the ^other way. | HILN(*BEN, *TRE) | moi@-.45 determined sit ; sam@.45 determined sit | two | thud@other ; sting@way
Two hours each. You get a blanket. And you get a cup of cocoa. And there's always an ^extra cup. | HILN(*BEN, B(1.35, .1, .5, .5, .5, 0, "#8a5a32"), B(1.35, .15, .16, .18, .16, .5, "#f4f4f4")) | moi smile sit | at .55,1.0,0 2.8 | tick@blanket ; hearts@extra
And every morning, it's ^empty. | HIL(B(0, 0, .6, .7, .6, 0, "#8a5a32"), B(0, .05, .22, .26, .22, .7, "#f4f4f4"), B(0, .05, .17, .02, .17, .95, "#3a2a22")) | | at 0,.85,0 1.6 | chime ; hearts@empty
And last night, when it was my turn to blink, I ^waved. | HILN() | moi happy wave | up | heartbeat@blink ; hearts@waved
And I felt somebody pat me on the ^head. | HILN(*MANN(.35, -1.1, 1.1)) | moi shocked | up | thud@pat ; hearts@head ; heartbeat
Subscribe. And tell me: if you had to stay awake for two whole hours, all ^alone, in the dark, who would you want on the bench? | HILN(*BEN) | moi smile sit point * | up | "WHO'S YOUR PARTNER?"@awake ; heartbeat@alone ; ding@bench
''']
CAST["gir"] = {"skin": "#7a4a30", "shirt": "#ffd04a", "shirt_detail": "heart", "shirt2": "#ffffff", "pants": "#5a7ac8", "hair": {"style": "pigtails", "color": "#1a100a"}, "kid": True, "scale": .74, "fscale": .84}
CAST["rosie"] = dict(CAST["mamie"], skin="#7a4a30", shirt="#ffd04a", dress="#ffd04a", hat={"type": "flower", "color": "#ff5a8a"})
run = chapters("watch", CH, "In this town, somebody always has to watch the man on the hill 👁️ | Full Story")
