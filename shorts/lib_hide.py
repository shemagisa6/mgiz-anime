import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#d8a078", "shirt": "#e8c02a", "shirt_detail": "hoodie", "shirt2": "#ffffff", "pants": "#4a6a3a", "shoes": "#ffffff", "hair": {"style": "spiky", "color": "#2a1a12"}}, ("#2a1a12", "ponytail", "#7a5ac8"))
CAST["june"] = {"skin": "#7a4a2a", "shirt": "#4ad8c8", "shirt_detail": "star", "shirt2": "#ffffff", "pants": "#3a3a5a", "shoes": "#e8433a", "hair": {"style": "pigtails", "color": "#140e0a"}, "kid": True}
CAST["hat"] = {"skin": "#f0c8a4", "shirt": "#c8f02a", "shirt_detail": "vest", "shirt2": "#ff8a1a", "pants": "#3a4a6a", "shoes": "#2a2a2a", "hair": {"style": "long", "color": "#b05a2a"}}
CAST["hatk"] = {"skin": "#f0c8a4", "shirt": "#ff5aa0", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#4a7ac8", "shoes": "#ffffff", "hair": {"style": "pigtails", "color": "#b05a2a"}, "kid": True}
CAST["dan"] = {"skin": "#f4d4b8", "shirt": "#4a8ae8", "shirt_detail": "stripes", "shirt2": "#e8433a", "pants": "#8a6a4a", "shoes": "#ffffff", "hair": {"style": "bowl", "color": "#d8a84a"}, "kid": True, "freckles": True}
CAST["blo"] = dict(CAST["mamie"], shirt="#6a9a7a", dress="#6a9a7a", shirt2="#f4f0e0")
ARB = lambda *p: foret(B(0, -3.0, 2.3, 5.5, 1.4, 0, "#6a4a2e"), B(-1.3, -2.7, .7, .5, .8, 0, "#5a3e26"), B(1.3, -2.7, .7, .5, .8, 0, "#5a3e26"), B(0, -2.28, .85, .95, .04, .05, "#08060a"), B(0, -2.27, .55, .2, .04, 1.0, "#08060a"), *p)
DED = lambda *p: CL(*[B(-2.3 + .45 * i, -2.8 + .1 * (i % 2), .5, 3.4, .4, 0, ("#5a3e26", "#4e3520", "#634628")[i % 3]) for i in range(11)], B(0, -1.5, 6, .06, 3, 0, "#3a2818"), *p)
BOI = lambda *p: CL(*[B(-2.3 + .45 * i, -2.8 + .1 * (i % 2), .5, 3.4, .4, 0, ("#5a3e26", "#4e3520", "#634628")[i % 3]) for i in range(11)], B(0, -1.5, 6, .06, 3, 0, "#3a2818"), *p)
AFF = lambda *p: CL(B(0, -1.0, 1.7, 2.1, .04, .5, "#f4ecd8"), TXT("STILL", 0, -.97, 2.15, 1.4, .3, "#c8202a"), TXT("PLAYING", 0, -.97, 1.8, 1.5, .3, "#c8202a"), B(0, -.97, .6, .55, .02, 1.0, "#f4d4b8"), B(0, -.96, .66, .2, .02, 1.45, "#d8a84a"), B(-.13, -.95, .07, .09, .02, 1.24, "#14141c"), B(.13, -.95, .07, .09, .02, 1.24, "#14141c"), B(0, -.95, .2, .04, .02, 1.1, "#14141c"), TXT("DANNY, 9", 0, -.97, .75, 1.4, .24, "#22304a"), *p)
NEI = B(0, -4, 40, .06, 16, .0, "#f4f8ff")
LIN = lambda t, *l: paper([t, *l], size=.28)
LOOKS = {"ARB": "MORNING", "DED": "DARK", "BOI": "INDOOR_WARM", "AFF": "INDOOR_WARM"}; ZS = {"ARB": -.9, "DED": -1.4, "BOI": -1.4}
CH = ['''
In this town, there's a game of hide and seek that never ^ended. | ARB() | | at 0,1.5,-2.4 6 | hook "IT NEVER ENDED" ; tick@game ; sting@ended
It started in 1989. There were nine kids. And one of them's ^still hiding. | AFF() | | at 0,1.45,-1 3.6 | tick@nine ; heartbeat@kids ; sting@still
Every night, at six o'clock, the bell ^rings. And the whole town goes out to look. | place(hour=6, minute=0)/SUNSET | | HORL | bell@bell ; bell ; tick@look
It's the ^law. You've got to look for ten minutes. | rue()/GOLDEN | maire determined * | up | ding@law ; tick@ten
You check your shed. You check your ^bins. You say, "Danny? Are you in there?" | rue(B(.9, -1.2, .6, .9, .6, 0, "#4a6a5a"), B(.9, -1.2, .66, .1, .66, .9, "#3a5a4a"))/GOLDEN | papa@-.2 worried look_around | full | creak@shed ; boing@bins ; heartbeat@Danny
And he's never in there. And then everybody goes in for ^dinner. | HAL() | maman bored | cl | heartbeat@never ; ding@dinner

I'm Milo. I'm ^nine. I'm really bad at looking. | rue()/GOLDEN | moi smile wave | up | chime@Milo ; boing@looking
I mostly check places that have got ^snacks in them. | KI(B(0, -1.8, .5, .6, .5, .95, "#d8a878"), TXT("CHIPS", 0, -1.53, 1.25, .5, .16, "#5a2a1a")) | moi@-.6,-2.4 smug | at 0,1.3,-2 3.2 | tick@places ; ding@snacks
"He's not in the ^fridge, Milo," says my mom. Every night. | KI() | maman bored * | cl | boing@fridge
There's only one person who really, really looks. That's Hattie. She's our ^crossing guard. | rue() | hat smile wave | up | heartbeat@really ; ding@guard
She's forty-six. She was nine, once. And she was ^it. | rue() | hat sad | cl | tick@nine ; sting@it
She was the one who was ^counting. And she's never stopped looking. | champ()/SUNSET | hatk@0 sad | full | tick@counting ; heartbeat@stopped ; heartbeat@looking
''', '''
Hattie's got a map. It's got every single house on it. She's crossed them all out ^four times. | HAL() | hat determined hold | up | tick@map ; tick@single ; sting@four
She's never moved away. She's never been on a ^plane. "What if I find him on a Tuesday," she says, "and I'm in Spain?" | rue() | hat worried * | cl | heartbeat@moved ; boing@Spain
She's got a whistle, and a flask, and a really good flashlight. She's got one ^rule. "You never say that he's gone," she says. "You say that he's winning." | rue() | hat determined * | cl .9 | tick@whistle ; ding@rule ; heartbeat@gone ; hearts@winning
And there's Danny's mom. Mrs. ^Bloom. She's seventy-nine. | HAL() | blo smile | cl | chime@Bloom ; heartbeat
Her porch light's been on since 1989. And every night, she makes dinner for ^two. | KI(*[q for a in (-.45, .45) for q in (B(a, -1.8, .55, .05, .45, .95, "#ffffff"), B(a, -1.8, .3, .1, .25, 1.0, "#e8a04a"), B(a + .1, -1.72, .15, .08, .15, 1.05, "#5aa84a"))]) | blo@0 smile | at 0,1.4,-1.9 3.6 | magic@since ; heartbeat@dinner ; hearts@two
And every night, she washes ^two plates. One of them's still clean. | KI(B(0, -1.8, .75, .05, .6, .95, "#ffffff"), B(0, -1.8, .5, .02, .4, 1.0, "#e8ecf0")) | | at 0,1.05,-1.8 2 | heartbeat@washes ; sting@clean
So. That's my town. And last October, I dropped my ^sandwich. | foret()/MORNING | moi shocked | cl | tick@October ; sting@sandwich ; boing

It rolled down a hill. It was a really good sandwich. So I went ^after it. | foret()/MORNING | moi determined run | full | boing@rolled ; thud@after
And it stopped, right next to the big ^oak. We've all checked the big oak. | ARB(B(.6, -1.6, .35, .12, .3, 0, "#e8c88a"), B(.6, -1.6, .37, .05, .32, .12, "#9ad84a"), B(.6, -1.6, .35, .12, .3, .17, "#e8c88a")) | | at 0,1.0,-2.2 4.6 | tick@stopped ; heartbeat@oak
And something in the tree went, "Hee hee ^hee." | ARB() | | at 0,.7,-2.3 2.6 | heartbeat@tree ; sting@hee ; magic
"^Danny?" I said. I didn't even mean it. You just say it. It's a habit. | ARB() | moi@.8 confused * | cl | heartbeat@Danny ; boing@habit
And a really small voice said, "No." And then it said, "^Shh!" | ARB() | | at 0,.7,-2.3 2.2 | heartbeat@voice ; boing@No ; sting@Shh ; shake@Shh
''', '''
There was a hole. I'd swear that it wasn't there ^before. | ARB() | moi@1.1 shocked | at .4,1.0,-1.8 4 | sting@hole ; heartbeat@before
It was so small. You'd have to really, really want to ^fit in it. | ARB() | | at 0,.6,-2.3 1.9 | tick@small ; heartbeat@want ; magic@fit
I put my arm in. And then I put my ^head in. And then I was in. | DED() | moi shocked | cl | creak@arm ; creak@head ; magic ; sting
And it was ^huge in there. It was warm. It smelled like pencils. | BOI() | moi amazed look_around | full | magic@huge ; hearts@warm ; ding@pencils
And there was a boy, sitting on the ^floor. He had his hand over his mouth. He was trying so hard not to laugh. | BOI() | dan happy sit | full | heartbeat@boy ; boing@floor ; hearts@laugh
He was nine. He had stripes. He had the exact ^same freckles. | BOI() | dan happy | cl | tick@nine ; sting@same
"Is she ^close?" he whispered. | BOI() | dan amazed * | cl .8 | heartbeat@close

"Who?" I said. "^Hattie!" said Danny. "Is she close? I can hear her. She's been going on and on." | BOI() | dan laugh * | cl | ding@Hattie ; heartbeat@hear
"How long have you been in here?" I ^said. | BOI() | moi scared * | cl | heartbeat@long
And he thought about it. "^Ten minutes," he said. "This is my best one ever." | BOI() | dan smug * | cl | sting@Ten ; ding@best
And I didn't know what to ^say. What would you say? | BOI() | moi sad | cl | heartbeat@know ; heartbeat@say
So I said, "It's a really good ^spot." | BOI() | moi smile * | cl | hearts@spot
"I ^know!" said Danny. "I'm going to win. There's a chocolate bar." | BOI() | dan laugh * | cl | ding@know ; confetti@win ; pop@chocolate
He showed me his ^stuff. He had a pencil, half a cracker, and a snail called Gary. "Gary's asleep," he said. | BOI(B(.7, -1.5, .22, .2, .2, .06, "#a8703a"), B(.88, -1.5, .2, .1, .16, .06, "#d8c8a0"), B(.96, -1.45, .03, .12, .03, .16, "#d8c8a0")) | | at .6,.45,-1.4 1.8 | tick@pencil ; boing@snail ; heartbeat@asleep
''', '''
"Wait here," I said. And he looked at me like I was ^stupid. "Obviously," he said. | BOI() | dan bored * | cl | tick@Wait ; boing@stupid
I was in there for five ^minutes. Maybe six. | BOI() | moi@0 walk | full | tick@five ; tick@six
I crawled out. And it was ^snowing. | ARB(NEI)/OVERCAST | moi@.8 confused | full | creak@crawled ; sting@snowing ; snow
It was October. I was in a ^T-shirt kind of October. | ARB(NEI)/OVERCAST | moi@.8 shocked shiver | cl | tick@October ; sting ; snow@October
I ran home. And there was a ^poster, on my own front door. | rue(NEI)/OVERCAST | moi worried run | full | thud@ran ; sting@poster ; snow@home
It was ^me. | CL(B(0, -1.0, 1.7, 2.1, .04, .5, "#f4ecd8"), TXT("MISSING", 0, -.97, 2.05, 1.5, .34, "#c8202a"), B(0, -.97, .6, .55, .02, 1.1, "#d8a078"), B(0, -.96, .66, .2, .02, 1.55, "#2a1a12"), B(-.13, -.95, .07, .09, .02, 1.34, "#14141c"), B(.13, -.95, .07, .09, .02, 1.34, "#14141c"), B(0, -.95, .2, .04, .02, 1.2, "#14141c"), TXT("MILO, 9", 0, -.97, .8, 1.4, .26, "#22304a")) | | at 0,1.45,-1 3.5 | sting@me ; shake@me ; heartbeat

I'd been gone for four ^months. | rue(NEI)/OVERCAST | moi shocked | cl | heartbeat@gone ; sting@months ; snow@gone
I'd missed Christmas. I'd missed my own ^birthday. I was ten, and nobody'd told me. | rue(NEI)/OVERCAST | moi sad | cl .9 | chime@Christmas ; sting@birthday
My mom opened the door. She had a ^map. It had every house on it. She'd crossed them all out. | HAL() | maman shocked hold | up | creak@door ; sting@map ; heartbeat@crossed
She didn't yell. I thought that she'd ^yell. | HAL() | maman cry | cl | heartbeat ; heartbeat@yell
She just held on to my ^sleeve. She held on to it for about two days. She held it when I was in the bath. | HAL() | maman@-.4 cry hug ; moi@.4 sad hug | two | hearts@sleeve ; boing@bath
And there were four plates, in the ^sink. They were clean. | KI(*[B(0, -1.8, .75, .05, .6, .95 + .06 * i, "#ffffff") for i in range(4)]) | | at 0,1.1,-1.8 2.2 | heartbeat@plates ; sting@clean
And I thought about Mrs. Bloom. Because I'd done four ^months. | HAL() | moi cry | cl | heartbeat@Bloom ; heartbeat@four
And Danny'd done thirty-^seven years. | AFF() | | at 0,1.4,-1 3.7 | heartbeat@done ; sting@years
''', '''
I told June first. June's my best friend. She punched me. And then she ^hugged me. And then she punched me again. | rue(NEI) | june angry * | up | thud@punched ; hearts@hugged ; thud@again
"So he doesn't ^know?" said June. | rue(NEI) | june shocked * | cl | heartbeat@know
"He thinks that it's ten ^minutes," I said. "He thinks there's a chocolate bar." | rue(NEI) | moi sad * | cl | tick@minutes ; heartbeat@bar
"So go and pull him ^out!" said June. | rue(NEI) | june angry * | cl | sting@out
And I'd thought about that. I'd thought about it for ^two days. | HAL() | moi sad think | up | heartbeat@thought ; tick@two
My mom was still holding my ^sleeve, by the way. She was reading a magazine with her other hand. | HAL() | maman smile | cl | boing@sleeve ; tick@magazine
If I pull him out, he ^loses. And he walks home. And his mom's old, and his dog's gone. And nobody told him. | nrue() | dan@0 scared | full | heartbeat@loses ; sting@old ; heartbeat@gone
"It can't be ^us," I said. "We're not it." | HAL() | moi determined * | cl | heartbeat@us ; sting@it

Hattie was on the crossing. She had her big ^sign. She was looking behind a mailbox. | rue(NEI, B(1.0, -1.0, .5, 1.1, .4, 0, "#3a5ac8")) | hat worried look_around | full | ding@sign ; tick@mailbox
"Hattie," I said. "I found the ^spot." | rue(NEI) | moi worried * | cl | heartbeat@found ; sting@spot
She didn't say anything. She put down her sign. There were cars ^coming. She just put it down. | rue(NEI) | hat shocked | cl | heartbeat ; thud@down ; heartbeat@coming
And she said, "Is he ^cold?" | rue(NEI) | hat cry * | cl .8 | hearts@cold
''', '''
She stopped at her house. She came out with something in her ^pocket. She wouldn't say what. | rue(NEI) | hat determined walk | full | creak@house ; ding@pocket
And we stood in front of the oak. And there was no ^hole. | ARB(B(0, -2.24, 1.0, 1.3, .06, 0, "#6a4a2e"), NEI)/OVERCAST | | at 0,1.0,-2.2 4 | heartbeat@oak ; sting@hole
"I've checked this tree ^two hundred times," said Hattie. | ARB(B(0, -2.24, 1.0, 1.3, .06, 0, "#6a4a2e"), NEI)/OVERCAST | hat@.0 sad * | cl | heartbeat@tree ; tick@two
"You've got to want to ^hide," I said. "I think that's how it works." | ARB(B(0, -2.24, 1.0, 1.3, .06, 0, "#6a4a2e"), NEI)/OVERCAST | moi@0 worried * | cl | magic@hide
"I don't want to hide," said Hattie. "I've been standing in the middle of the road for thirty ^years, so that he can see me." | ARB(B(0, -2.24, 1.0, 1.3, .06, 0, "#6a4a2e"), NEI)/OVERCAST | hat@0 cry * | cl .85 | heartbeat@standing ; hearts@years
And that's when June had her ^idea. June's ideas are usually about frogs. This one was good. | ARB(B(0, -2.24, 1.0, 1.3, .06, 0, "#6a4a2e"), NEI)/OVERCAST | june@0 amazed * | cl | ding@idea ; boing@frogs

"Hattie," she said. "Finish ^counting." | ARB(B(0, -2.24, 1.0, 1.3, .06, 0, "#6a4a2e"), NEI)/OVERCAST | june@0 determined * | cl | sting@counting
Because she never did. She got to ninety-one. And she heard a noise. And she ^peeked. | champ()/SUNSET | hatk@0 embarrassed | cl | tick@got ; heartbeat@noise ; sting@peeked
She'd never told ^anybody that. Not in thirty-seven years. | ARB(B(0, -2.24, 1.0, 1.3, .06, 0, "#6a4a2e"), NEI)/OVERCAST | hat@0 embarrassed | cl | heartbeat@anybody
So Hattie put her hands over her eyes. And she leaned on the tree. And her voice was all ^shaky. | ARB(B(0, -2.24, 1.0, 1.3, .06, 0, "#6a4a2e"), NEI)/OVERCAST | hat@0 r180 sad reach | full | tick@hands ; heartbeat@shaky
"Ninety-two. Ninety-three. Ninety-^four." | ARB(B(0, -2.24, 1.0, 1.3, .06, 0, "#6a4a2e"), NEI)/OVERCAST | hat@0 r180 sad reach | at 0,1.4,-1 2.8 | tick ; tick ; tick
''', '''
All over town, people came out of their houses. Because the ^bell was ringing. And it wasn't six o'clock. | place() | | HORL | creak@houses ; bell@bell ; bell@ringing
"Ninety-^eight. Ninety-nine." | ARB(B(0, -2.24, 1.0, 1.3, .06, 0, "#6a4a2e"), NEI)/OVERCAST | hat@0 r180 sad reach | at 0,1.4,-1 2.6 | tick ; heartbeat
"One ^hundred." | ARB(B(0, -2.24, 1.0, 1.3, .06, 0, "#6a4a2e"), NEI)/OVERCAST | hat@0 determined | cl | sting@hundred ; magic
And she turned round. And she yelled it. She yelled it so loud that the snow fell off the ^trees. "READY OR NOT, HERE I COME!" | ARB(NEI) | hat@0 determined cheer | full | heartbeat@round ; shake@snow ; thud@trees ; bell@READY ; snow@snow
And the tree went, "Hee hee ^hee." | ARB(NEI) | | at 0,.7,-2.3 2.6 | heartbeat@tree ; magic@hee
And there it ^was. | ARB(NEI) | | at 0,.6,-2.3 1.8 | sting@was ; magic
She got down on her hands and knees. She's got a ^bad knee. She didn't care. | ARB(NEI) | hat@0,-1.6 r180 sit | at 0,1.0,-1.8 3.8 | thud@down ; creak@bad

And I heard Danny ^breathe in. | BOI() | dan shocked | cl | heartbeat@breathe ; sting
And Hattie said it. She'd been waiting to say it since she was nine years old. "^Found you." | BOI() | hat@0 cry * | cl | heartbeat@waiting ; hearts@Found ; chime
And Danny looked at her. He looked at her for a really long ^time. | BOI() | dan confused | cl | heartbeat@looked ; heartbeat@time
"Hattie?" he said. "Why are you ^old?" | BOI() | dan scared * | cl .85 | heartbeat@Hattie ; sting@old
And she laughed. And she was crying. And she said, "Because you're really, really ^good at this." | BOI() | hat laugh * | cl | hearts@crying ; ding@good
''', '''
She told him. She told him all of it. She held his hand the whole ^time. | BOI() | hat@-.4 sad hug ; dan@.4 sad | two | heartbeat@all ; hearts@time
He cried a lot. And then he wiped his nose. "But I ^won, though," he said. "Right?" | BOI() | dan cry * | cl | heartbeat@cried ; boing@nose ; ding@won
And Hattie put her hand in her ^pocket. | BOI() | hat smile hold | up | tick@pocket ; magic
It was a chocolate bar. It was from ^1989. It was gray. | CL(B(0, -1.0, 1.9, .8, .2, .9, "#7a4a2a"), B(-.5, -.95, .9, .86, .24, .87, "#c83a5a"), TXT("CHOC", -.5, -.8, 1.3, .8, .26, "#ffffff")) | | at 0,1.3,-1 2.6 | pop@chocolate ; heartbeat@gray
"^Disgusting," said Danny. He ate the whole thing. | BOI() | dan happy eat | cl | boing@Disgusting ; hearts@whole
And then we walked him ^home. The whole town was in the street. Nobody said a word. They just took their hats off. | rue(NEI)/GOLDEN | papi@-.45 cry ; maman@.45 cry | two | thud@walked ; heartbeat@word ; hearts@hats
There was one ^light on, at the end. | nrue(glow(0, -2.2, .3, .3, .2, 2.5, "#ffd76a", .5), B(0, -2.6, 1.1, 2.2, .1, 0, "#a8583a")) | | at 0,1.5,-2.4 4.6 | magic@light ; heartbeat
And the door opened. And Mrs. Bloom looked at ^him. And she looked at his shoes. | HAL() | blo shocked | cl | creak@door ; heartbeat@him ; heartbeat@shoes
"You're ^late," she said. "Wash your hands." | HAL() | blo cry * | cl .85 | hearts@late ; hearts
And that night, there were two dirty ^plates. | KI(*[q for a in (-.45, .45) for q in (B(a, -1.8, .55, .05, .45, .95, "#ffffff"), B(a, -1.75, .2, .02, .1, 1.0, "#a8683a"))]) | blo@-.45 happy ; dan@.45 happy | at 0,1.3,-2.1 3.6 | ding@dirty ; hearts@plates

Danny's in my class now. He's fifty percent better than me at ^everything, and he's never heard of the internet. | ECO() | dan@-.42 smug ; moi@.42 bored | two | ding@better ; boing@internet
Hattie went to ^Spain. She sent us a postcard. She'd looked behind everything. | champ(B(0, -4, 14, .06, 5, 0, "#3a9ad8"))/GOLDEN | hat happy wave | up | chime@Spain ; boing@behind
And the bell doesn't ring at six any more. There's just one ^thing. | place(hour=6, minute=0)/SUNSET | | HORL | tick@six ; heartbeat@thing
I asked Danny what it was like in there, all on his ^own. | rue() | moi smile * | cl | heartbeat@own
And he said, "I wasn't on my own. There's a boy at the ^back. He's really good. He was there before me." | rue() | dan smile * | cl | sting@own ; heartbeat@back ; sting@before
"He told me not to ^tell." | DED(*eyes(0, -1.9, 1.2, "#ffffff", 1.0)) | | at 0,1.2,-1.9 2.6 | heartbeat@told ; sting@tell ; shake@tell
Subscribe. And tell me: where's the best place that you ever ^hid? | rue() | moi worried point | up | "WHERE DID YOU HIDE?"@best ; magic@hid
''']
run = chapters("hide", CH, "In this town, one game of hide and seek never ended 🌳 | Full Story")
