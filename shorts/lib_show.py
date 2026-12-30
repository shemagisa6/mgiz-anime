import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#e8b48a", "shirt": "#3ab86a", "shirt_detail": "star", "shirt2": "#ffe23a", "pants": "#3a3a5a", "shoes": "#ffffff", "hair": {"style": "bun", "color": "#8a2a1a"}, "glasses": "#22222a", "freckles": True}, ("#8a2a1a", "long", "#4a8ac8"))
CAST["host"] = {"skin": "#f4d4b8", "shirt": "#7a2ac8", "shirt_detail": "tie", "shirt2": "#ffd23a", "pants": "#3a1a6a", "shoes": "#14101c", "hair": {"style": "short", "color": "#ffd76a"}}
CAST["ben"] = {"skin": "#e8b48a", "shirt": "#ff9a3a", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#4a5a7a", "shoes": "#ffffff", "hair": {"style": "bowl", "color": "#8a2a1a"}, "kid": True, "scale": .7, "fscale": .8}
CAST["pop"] = {"skin": "#e0a880", "shirt": "#8a6a4a", "shirt_detail": "pocket", "shirt2": "#e8d8b8", "pants": "#4a4a4a", "shoes": "#2a2018", "hair": {"style": "short", "color": "#e8e8ec"}, "mustache": "#e8e8ec"}
DC = ("#e8433a", "#ffc81a", "#2a8ae8")
def DOOR(x, n, z=-2.6, s=1.0):
    c = DC[n - 1]
    return [B(x, z - .06, 1.12 * s, 2.35 * s, .08, 0, "#ffe9a8"), B(x, z, .92 * s, 2.2 * s, .1, 0, c), B(x + .3 * s, z + .08, .09, .09, .08, 1.0 * s, "#ffe23a"), TXT(str(n), x, z + .08, 1.62 * s, .7, .55 * s, "#ffffff")]
BUL = [glow(-2.7 + .45 * i, -2.55, .13, .13, .1, 2.78, ("#ffd23a", "#ff5a9a")[i % 2], .35) for i in range(13)]
STU = lambda *p: VIDE(B(0, -1.9, 7, .06, 3.4, 0, "#5a2a8a"), B(0, -2.75, 7, 3.2, .06, 0, "#3a1a6a"), *BUL, *DOOR(-1.7, 1), *DOOR(0, 2), *DOOR(1.7, 3), *p)
DR = lambda n, *p: VIDE(B(0, -2.0, 7, .06, 3.4, 0, "#5a2a8a"), B(0, -2.2, 7, 3.2, .06, 0, "#3a1a6a"), *DOOR(0, n, -2.05), *p)
OPN = lambda *p: VIDE(B(0, -2.0, 7, .06, 3.4, 0, "#5a2a8a"), B(0, -2.2, 7, 3.2, .06, 0, "#3a1a6a"), B(0, -2.1, 1.5, 2.6, .06, 0, "#ffe9a8"), B(0, -2.05, 1.25, 2.4, .06, 0.04, "#0c0a16"), *p)
TV = lambda *p: SAL(*p)
SAL = lambda *p: wall("#4a5a7a", B(0, -1.9, 1.7, .5, .5, 0, "#6a4a30"), B(0, -1.9, 1.9, 1.3, .12, .55, "#14141c"), glow(0, -1.83, 1.7, 1.1, .04, .65, "#7a4ad8", .22), TXT("SATURDAY", 0, -1.78, 1.38, 1.5, .24, "#ffe23a"), TXT("NIGHT", 0, -1.78, 1.02, 1.5, .3, "#ffffff"), *p)
ENV = lambda *p: CL(B(0, -1.0, 2.2, 1.4, .05, .7, "#ffd23a"), B(0, -.97, 2.0, .06, .03, 1.75, "#c89a1a"), TXT("YOU'RE", 0, -.96, 1.5, 1.7, .3, "#5a1a8a"), TXT("PLAYING!", 0, -.96, 1.08, 1.9, .4, "#5a1a8a"), *p)
LIN = lambda t, *l: paper([t, *l], size=.28)
FOU = lambda *p: champ(*[B(-3 + .55 * (i % 12) + .1 * (i % 3), -3.2 + .5 * (i // 12), .3, .22 + .05 * (i % 3), .26, 0, ("#e8433a", "#ffd23a", "#4a8ae8", "#9ad84a", "#ff7ab0", "#ffffff", "#8a5a3a")[i % 7]) for i in range(48)], *p)
OP3 = lambda *p: VIDE(B(0, -1.9, 7, .06, 3.4, 0, "#5a2a8a"), B(0, -2.75, 7, 3.2, .06, 0, "#3a1a6a"), *BUL, *[q for x, c in ((-1.7, 0), (0, 1), (1.7, 2)) for q in (B(x, -2.66, 1.12, 2.35, .08, 0, "#ffe9a8"), glow(x, -2.6, .92, 2.2, .04, 0, "#fff0b0", .5), B(x - .5, -2.2, .06, 2.2, .85, 0, DC[c]))], *p)
LOOKS = {"OP3": "INDOOR_WARM", "STU": "INDOOR_WARM", "DR": "INDOOR_WARM", "OPN": "INDOOR_WARM", "TV": "INDOOR_COOL", "SAL": "INDOOR_COOL", "ENV": "INDOOR_WARM", "FOU": "MORNING"}; ZS = {"STU": -1.2, "DR": -1.0, "OPN": -1.0, "SAL": -.6, "TV": -.6, "FOU": -.6}
CH = ['''
In this town, every Saturday night, one family has to ^play. | STU() | host@0 laugh wave | at 0,1.5,-1.6 5.6 | hook "ONE FAMILY HAS TO PLAY" ; ding@family ; sting@play
You don't sign up. You just get an ^envelope. It's gold. It's warm. | ENV() | | at 0,1.35,-1 3.4 | tick@sign ; magic@envelope ; heartbeat@warm
There are three doors. Behind one of them is something that you ^lost. | STU() | | at 0,1.4,-2.4 5 | ding@three ; heartbeat@Behind ; magic@lost
Anything. A tooth. A teddy bear. A ^friend. | OPN(*cat(0, -1.7, 0, 1.1, "#a8703a", "#e8c8a0")) | | at 0,1.0,-1.9 4 | pop@tooth ; pop@teddy ; hearts@friend
And if you pick the ^wrong door? You lose something else. | DR(1) | | at 0,1.3,-2 3.8 | thud@wrong ; sting@else
And you'll never know what it ^was. | rue() | papa confused | cl | heartbeat@never ; heartbeat@was
My neighbor played last year. He came out smiling. And he's got a ^leash. | rue() | papi happy hold | up | tick@neighbor ; ding@smiling ; heartbeat@leash
He takes it for a walk, every morning. He doesn't know ^why. | rue() | papi smile walk | full | tick@walk ; sting@why

I'm Bea. I'm eleven. And that's my grandpa. We call him ^Pop. | HAL() | pop@-.45 smile ; moi@.45 happy | two | chime@Bea ; hearts@Pop
Pop doesn't ^talk. He used to. He used to do all the voices when he read to us. | HAL() | pop smile | cl | heartbeat@talk ; boing@voices
He did the bear. He did the ^goose. He did a really good goose. | HAL() | pop happy | cl .9 | boing@bear ; boing@goose
And then he went on the show, for my ^grandma. And he picked door two. | DR(2) | pop@0 worried | full | heartbeat@show ; sting@two
He came home with a sandwich that he didn't remember buying. And he opened his mouth, and there was just ^air. | HAL() | pop surprised | cl | tick@sandwich ; heartbeat@mouth ; sting@air
And this morning, there was something on our ^doormat. It was gold. | ENV() | | at 0,1.35,-1 2.8 | tick@morning ; sting@doormat
It was ^warm. | HAL() | moi scared | cl | heartbeat ; heartbeat@warm
''', '''
"We're not going," said my mom. She put it in the ^trash. | KI() | maman angry * | up | tick@going ; thud@trash
It was in the ^fridge. | KI() | maman shocked | cl | creak ; sting@fridge
She put it down the toilet. It came out of the ^toaster. | KI(B(0, -1.8, .7, .5, .4, .95, "#c8ccd4"), B(0, -1.8, .5, .45, .03, 1.35, "#ffd23a")) | | at 0,1.3,-1.8 2.6 | boing@toilet ; pop@toaster ; ding
My little brother Ben ate a ^corner of it. He said that it tasted like clapping. | KI() | ben happy | up | boing@corner ; ding@clapping
And there are ^rules. They're on the back. | HAL() | moi worried hold | up | tick@rules ; heartbeat@back
You can't say no. You can't ask what's behind the ^doors. | LIN("THE RULES", "1. NO SAYING NO.", "2. NO ASKING.", "3. SMILE.") | | at 0,1.5,-1 3.7 | tick@no ; tick@ask ; sting@doors
And you've got to ^smile. The whole time. | HAL() | ben laugh | cl | ding@smile ; heartbeat@whole
"It can't ^make us," said my mom. | HAL() | maman determined * | cl | tick@make
And at seven o'clock, our front door opened. And there wasn't a street ^behind it. | OPN() | | at 0,1.3,-2 4 | bell@seven ; creak@opened ; sting@behind
There was a ^stage. | STU() | | at 0,1.5,-2 6 | ding@stage ; shake@stage

"HELLOOO, ^everybody!" | STU() | host laugh cheer | up | confetti@HELLOOO ; ding@everybody
That's the host. I've never seen him ^off the TV. He was a lot taller. | STU() | host laugh | cl | tick@host ; boing@taller
His face was laughing. It was laughing the ^whole time. Even when he breathed in. | STU() | host laugh | cl .8 | heartbeat@laughing ; heartbeat@whole ; sting@breathed
"Do you want some water?" Ben asked him. And the host said, "HA. HA. HA." He looked really ^thirsty. | STU() | ben confused * | cl | tick@water ; boing@thirsty
There were people in the ^seats. They clapped. They all clapped at exactly the same time. | VIDE(*[q for i in range(10) for q in (B(-2 + i % 5, -2 + (i // 5) * .9, .6, .8, .4, .2 - .2 * (i // 5), "#2a2440"), B(-2 + i % 5, -2 + (i // 5) * .9, .42, .42, .4, 1.02 - .2 * (i // 5), "#4a4468"))]) | | at 0,1.1,-1.6 4.4 | pop@clapped ; pop@exactly ; sting@same
None of them had ^faces. | VIDE(*[q for i in range(3) for q in (B(-1 + i, -1.4, .7, .9, .4, .1, "#2a2440"), B(-1 + i, -1.4, .5, .5, .45, 1.02, "#6a648a"))]) | | at 0,1.15,-1.4 2.8 | heartbeat ; sting@faces
''', '''
"Tonight's family is the ^Bakers!" said the host. "And what have you lost, Bakers?" | STU() | host laugh * | cl | ding@family ; confetti@Bakers ; heartbeat@lost
My mom was squeezing my hand really ^hard. | STU() | maman@-.4 worried ; moi@.4 scared | two | heartbeat@hand ; heartbeat@hard
"My ^keys," she said. | STU() | maman smile * | cl | tick@keys ; boing
That's my mom. She's really ^smart. If you only lose your keys, you can only win your keys. | STU() | moi amazed | cl | ding@smart ; chime@win
"HA. HA. HA," said the host. "^No." | STU() | host laugh * | cl | tick@HA ; sting@No ; heartbeat
And he looked at ^Pop. | STU() | host laugh | cl .75 | heartbeat@looked ; sting@Pop
"Here's a ^big one!" he said. "He used to do voices! Who wants to hear the goose?" | STU() | host laugh point * | up | ding@big ; boing@goose
Ben put his hand ^up. Ben's five. | STU() | ben happy hold_up | full | pop@up ; boing@five
"Ben, ^no," said my mom. | STU() | maman scared * | cl | sting@no
And a light went ^red. That's rule one. | STU(glow(0, -2.4, .8, .5, .1, 2.2, "#ff2a1a", .4))/DARK | host laugh | up | thud@light ; sting@red ; heartbeat@rule

"Oh ^dear," said the host. "That's a no! And that's a penalty!" | STU() | host laugh shrug * | up | boing@dear ; sting@penalty
The lights went out. And they came back ^on. | VIDE()/DARK | | at 0,1.4,-2 4 | click@out ; heartbeat ; click@on
And everything was fine. We all looked ^fine. | STU() | maman@-.45 confused ; moi@.45 confused | two | tick@fine ; heartbeat@looked
"What did it ^take?" I said. | STU() | moi scared * | cl | heartbeat@take
And my mom said, "I don't know, ^sweetie." | STU() | maman confused * | cl | heartbeat@know ; tick@sweetie
And she looked at me, for a bit too long. "What's your ^name again?" | STU() | maman worried * | cl .85 | heartbeat@long ; sting@name ; shake@again
''', '''
I didn't cry. You've got to ^smile. That's rule three. | STU() | moi cry | cl | heartbeat@cry ; sting@smile
"It's ^Bea," I said. "It's short for Beatrice. You named me after a boat." | STU() | moi smile * | cl | heartbeat@Bea ; boing@boat
"That's a nice ^name," said my mom. | STU() | maman smile * | cl | heartbeat ; heartbeat@name
"So!" said the host. "Three doors! Which door is it ^going to be?" | STU() | host@0 laugh cheer | full | ding@Three ; tick@Which ; tick@going
And I looked at the doors. And I ^looked at them. | STU() | | at 0,1.4,-2.4 4.6 | heartbeat@doors ; heartbeat@looked
There was one thing I knew. My whole life, every Saturday, I've ^watched this show. | TV() | moi@0 bored r180 | full | tick@knew ; ding@Saturday
I've got a ^notebook. I write down who played. I write down which door. | LIN("DOORS", "SMITH: 1. WRONG.", "LEE: 3. WRONG.", "PATEL: 2. WRONG.") | | at 0,1.5,-1 3.7 | tick@notebook ; tick@played ; tick@which
And nobody's ever ^won. Not once. Not in nine years. | STU() | moi angry | cl | heartbeat@won ; heartbeat@once ; sting@nine

"You ^cheat," I said. | STU() | moi angry * | cl | sting@cheat
Everybody ^gasped, at exactly the same time. | VIDE(*[q for i in range(3) for q in (B(-1 + i, -1.4, .7, .9, .4, .1, "#2a2440"), B(-1 + i, -1.4, .5, .5, .45, 1.02, "#6a648a"))]) | | at 0,1.15,-1.4 2.6 | sting@gasped ; tick@same
"I do ^not," said the host. And his voice was different. It was small. "It's in there. It's always in there. They just pick wrong." | STU() | host laugh * | cl | heartbeat@not ; heartbeat@small ; tick@wrong
"^Why?" I said. | STU() | moi confused * | cl | tick@Why
"That's a ^question," said the host. "That's rule two." | STU() | host laugh * | cl .85 | sting@question ; heartbeat@two
The light went ^red. | STU(glow(0, -2.4, .8, .5, .1, 2.2, "#ff2a1a", .4))/DARK | moi shocked | up | thud@light ; sting@red
Click. ^Click. | VIDE()/DARK | | at 0,1.4,-2 4 | click@Click ; click
And I was standing on a stage. And there was a little boy, holding my hand. And I thought: ^who's that? | STU() | ben sad | up | heartbeat@stage ; heartbeat@hand ; sting@that
''', '''
"^Bea," said the little boy. "You're squeezing me." | STU() | ben worried * | cl | heartbeat@Bea
"Sorry," I said. "Do I ^know you?" | STU() | moi confused * | cl | heartbeat@Sorry ; sting@know
His chin went all ^wobbly. But he smiled. He smiled as hard as he could. | STU() | ben cry | cl | heartbeat@wobbly ; hearts@smiled
And I felt ^awful. And I didn't know why. | STU() | moi sad | cl | heartbeat@awful
And I looked down. And there was ink, all over my ^hand. | STU() | moi surprised hold | up | tick@down ; ding@ink ; magic@hand
I write on my hand. I always ^have. It said: "Ben. Brother. Bites." | CL(B(0, -1.0, 1.5, 1.7, .3, .3, "#e8b48a"), *[B(-.56 + .37 * i, -1.0, .3, .5, .28, 2.0, "#e8b48a") for i in range(4)], TXT("BEN.", 0, -.83, 1.62, 1.3, .3, "#22306a"), TXT("BROTHER.", 0, -.83, 1.22, 1.35, .26, "#22306a"), TXT("BITES.", 0, -.83, .85, 1.3, .3, "#22306a")) | | at 0,1.4,-1 3.6 | tick@write ; ding@Ben ; hearts@Brother ; boing@Bites
"You're my ^brother," I said. | STU() | moi happy * | cl | hearts@brother
"^Yeah," said Ben. And he bit me. Just a little bit. | STU() | ben happy * | cl | ding@Yeah ; boing@bit

Okay. So I couldn't ask anything. I couldn't say ^no. | STU() | moi determined | cl | tick@ask ; tick@no
But nobody said that I couldn't ^look. | STU() | moi smug look_around | up | ding@look ; magic
My teacher says that I look at people too much. She says that it's ^weird. I say that it's homework. | ECO() | prof worried | cl | tick@teacher ; boing@weird ; ding@homework
I looked at the host. I looked at that big, laughing ^face. | STU() | host laugh | cl .8 | heartbeat@host ; heartbeat@face
And I saw his ^eyes. They weren't on us. They weren't on the camera. | STU() | host scared | extreme | heartbeat@eyes ; sting@camera
They were on door ^two. | DR(2) | | at 0,1.3,-2 3.4 | heartbeat@door ; sting@two
He looked at it, and he looked away. And then he looked at it ^again. | STU() | host laugh look_around | cl | tick@away ; heartbeat@again
I do that. I do that when there are ^cookies. | KI(B(0, -1.8, .5, .6, .5, .95, "#d8a878"), TXT("COOKIES", 0, -1.53, 1.25, .5, .12, "#5a2a1a")) | moi@-.6,-2.4 smug | at 0,1.3,-2 3.2 | ding@that ; boing@cookies
''', '''
"What are ^you looking for?" I nearly said. But that's a question. | STU() | moi embarrassed | cl | tick@looking ; sting@question
So I said, "You've ^lost something, too." | STU() | moi smile * | cl | heartbeat@lost ; sting@too
And the clapping ^stopped. | VIDE(*[q for i in range(10) for q in (B(-2 + i % 5, -2 + (i // 5) * .9, .6, .8, .4, .2 - .2 * (i // 5), "#2a2440"), B(-2 + i % 5, -2 + (i // 5) * .9, .42, .42, .4, 1.02 - .2 * (i // 5), "#4a4468"))]) | | at 0,1.1,-1.6 4.4 | pop ; heartbeat@stopped
The host was still laughing. But there was a ^tear. It went all the way down to his gold tie. | STU(B(.12, -.72, .05, .12, .02, 1.52, "#6ac8ff")) | host laugh | cl | heartbeat@laughing ; hearts@tear
"I was the ^first one," he said. "I was the first one who ever played." | STU() | host laugh * | cl | heartbeat@first ; magic@played
"I picked wrong," he said. "It took something. And it said that I could keep on looking for it. I just had to do the ^show." | STU() | host laugh * | cl .85 | thud@wrong ; heartbeat@looking ; sting@show
"Nine ^years," he said. "I don't even know what it is." | STU() | host laugh * | cl | heartbeat@Nine ; heartbeat@know

And I got ^it. I got why nobody ever wins. | STU() | moi amazed | cl | ding@it ; magic@wins
They all go for ^theirs. They all want theirs back so much that they can't see straight. | STU() | papa sad | cl | heartbeat@theirs ; tick@straight
Pop went in for Grandma. He didn't even look at the doors. He just ^ran. | DR(2) | pop@0 cry run | full | hearts@Grandma ; thud@ran
"Miss Baker," said the host. "I ^need a door." | STU() | host laugh * | cl | tick@door ; heartbeat
"I'm not playing for ^me," I said. | STU() | moi determined * | cl | heartbeat@me
"I'm playing for ^you." | STU() | moi determined point * | up | sting@you ; shake ; magic@you
''', '''
The lights ^buzzed. The floor shook. There's no rule about that. I checked. | STU(glow(0, -2.4, .8, .5, .1, 2.2, "#4aff6a", .3)) | moi determined | up | shake@buzzed ; thud@floor ; ding@checked
"Nobody's ever ^done that," said the host. | STU() | host laugh * | cl | heartbeat@done
"Which door are ^you scared of?" I said. | STU() | moi determined * | cl | heartbeat@scared
I know. I ^know. It's a question. It just came out. | STU() | moi embarrassed | cl | boing@know ; sting@question
And the red light came on. And the host looked up at it. And he ^unplugged it. | STU(glow(0, -2.4, .8, .5, .1, 2.2, "#ff2a1a", .4))/DARK | host laugh hold_up | up | sting@red ; heartbeat@looked ; click@unplugged
"^Two," he said. | STU() | host laugh * | cl | heartbeat@Two
So we walked over there. Me, and Ben, and my mom, and Pop. And the host was holding my ^sleeve. | DR(2) | ben@-1.35 worried ; moi@-.55 determined ; host@.45 laugh | at -.4,1.2,-1 4.8 | thud@walked ; hearts@sleeve
I opened the ^door. | OPN() | | at 0,1.3,-2 3.4 | creak@opened ; heartbeat@door ; magic

And there was a lady, sitting in a kitchen. She was looking at her ^watch. | KI() | mamie bored | up | tick@lady ; tick@watch
"^Finally," she said. "Your dinner's cold, Walter." | KI() | mamie angry * | cl | ding@Finally ; boing@cold
"^Walter," said the host. | STU() | host surprised * | cl | heartbeat@Walter ; magic@Walter
And his face ^moved. | STU() | host amazed | cl .75 | sting ; heartbeat@moved
It stopped laughing. It did about ^six different things. And then it cried. And I think that it felt really good. | STU() | host cry | cl | heartbeat@stopped ; boing@six ; hearts@good
"I'm ^Walter," he said. "I've got a mom. And I'm late." | STU() | host cry * | cl .85 | hearts@mom ; boing@late
And he ran ^in. And he didn't close the door. | OPN() | host@0,-1.4 r180 happy run | full | thud@ran ; magic@in ; heartbeat@close
''', '''
And then all the doors came ^open. All of them. All at once. | OP3() | | at 0,1.4,-2.4 5 | creak@doors ; shake@open ; thud@once
And everything came ^out. | FOU() | | at 0,1.2,-2.4 5.4 | confetti@everything ; pop@out ; pop ; pop
There were nine years of it. There were umbrellas. There were forty thousand left ^socks. | FOU() | ben@0 laugh jump | full | boing@umbrellas ; pop@socks
There was a small brown dog. And he ran straight down our street, to the man with the ^leash. | rue(*cat(.8, .2, 0, .8, "#a8703a", "#e8c8a0")) | papi@-.3 cry | full | hearts@dog ; thud@ran ; hearts@leash
"^There you are," said my neighbor. And then he said his name about a hundred times. | rue() | papi cry * | cl | hearts@There ; ding@name
My mom looked at ^me. She looked at me for a long, long time. | rue() | maman surprised | cl | heartbeat@me ; magic@long
"^Beatrice," she said. "Like the boat." | rue() | maman cry * | cl | hearts@Beatrice ; chime@boat
I'm not going to tell you what we did then. It was a lot of ^hugging. Ben bit everybody. | rue() | maman@-.4 cry hug ; moi@.4 laugh hug | two | hearts@hugging ; boing@bit

And Pop was sitting on the front step. He had a little box in his ^hands. | rue() | pop smile hold | up | tick@step ; heartbeat@box
He opened it. He ^coughed. | rue() | pop surprised | cl | creak@opened ; pop@coughed
And he said, "^HONK." | rue() | pop laugh * | cl .85 | boing@HONK ; confetti@HONK ; shake@HONK
It's a really good ^goose. | rue() | moi@-.45 laugh ; ben@.4 laugh | two | hearts@goose ; boing
The show's still on, by the way. Walter ^does it from his mom's kitchen. | KI() | host happy wave | up | ding@still ; boing@kitchen
People bring in things that they've found. And they try to work out whose they ^are. | SHOP() | lea happy hold | up | tick@found ; chime@are
Nobody loses. It's a ^terrible game. Everybody watches it. | TV() | moi@-.5 r180 ; ben@.4 r180 | full | ding@loses ; boing@terrible ; hearts@watches
But last night, I found one more gold ^envelope. It was in the toaster. | ENV() | | at 0,1.35,-1 3 | tick@night ; sting@envelope ; pop@toaster
It wasn't for us. It's got ^your name on it. | ENV() | | at 0,1.35,-1 2.5 | heartbeat@us ; sting@your ; shake@name
Subscribe. And tell me: what's the one thing you lost that you'd ^play for? | rue() | moi smile point | up | "WHAT DID YOU LOSE?"@lost ; magic@play ; hearts
''']
run = chapters("show", CH, "In this town, one family has to play every Saturday 📺 | Full Story")
