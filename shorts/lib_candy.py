import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
from lib_pets import DOG
star({"skin": "#d8a070", "shirt": "#c8a878", "shirt_detail": "buttons", "shirt2": "#6a4a2a", "pants": "#3a3a4a", "shoes": "#8a4a2a", "hair": {"style": "bob", "color": "#1a1210"}, "hat": {"type": "straw", "color": "#8a6a48"}}, ("#1a1210", "bun", "#5a8ab0"),
     moose={"skin": "#8a5838", "shirt": "#e8433a", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#3a6ad8", "shoes": "#ffe04a", "hair": {"style": "afro", "color": "#1a100a"}, "kid": True, "scale": .7, "fscale": .8},
     crisp={"skin": "#f0c8a8", "shirt": "#3a5a3a", "shirt_detail": "tie", "shirt2": "#e8c83a", "pants": "#2a3a2a", "shoes": "#1a1a1a", "hair": {"style": "short", "color": "#c86a2a"}, "mustache": True, "hat": {"type": "cap", "color": "#3a5a3a"}},
     lib={"skin": "#f0c098", "shirt": "#6a4a8a", "shirt_detail": "collar", "shirt2": "#ffffff", "dress": "#6a4a8a", "hair": {"style": "bun", "color": "#3a2418"}, "glasses": True},
     libk={"skin": "#f0c098", "shirt": "#ff8ac0", "shirt_detail": "heart", "shirt2": "#ffffff", "pants": "#6a4a8a", "hair": {"style": "pigtails", "color": "#3a2418"}, "kid": True, "scale": .7, "fscale": .8})
CAST["ana"] = {"skin": "#a86a42", "shirt": "#4ac8a8", "shirt_detail": "heart", "shirt2": "#ffffff", "pants": "#e8a03a", "hair": {"style": "curly", "color": "#2a1810"}, "kid": True}
LBW = [B(x, -4.0, 1.9, 2.7, .5, 0, "#6a4426") for x in (-2.5, 2.5)] + [B(x + dx * .22, -3.72, .17, .5 + .07 * ((i + dx) % 3), .1, .3 + .8 * i, ("#c8433a", "#3a6ad8", "#e8b83a", "#4a9a5a", "#8a5ab0")[(dx + i * 2 + 9) % 5]) for x in (-2.5, 2.5) for i in range(3) for dx in range(-3, 4)]
LBR = lambda *p, **k: R("home", *LBW, *p, bare=True, wall="#8a9a8a", window_x=0, **k)
LBN = lambda *p: LBR(*p, night=True)
CC = ("#ff5a8a", "#5ac8ff", "#ffd83a", "#8ae05a", "#b87aff", "#ff8a3a")
def LOL(x, z, h, k, s=1.0): return [B(x, z, .07, h, .07, 0, "#ffffff"), B(x, z, .56 * s, .56 * s, .12, h, k), B(x, z + .07, .36 * s, .36 * s, .02, h + .1 * s, "#ffffff"), B(x, z + .085, .18 * s, .18 * s, .02, h + .19 * s, k)]
SWEET = sum([LOL(-2.6 + 1.04 * i, -3.9 + .15 * (i % 2), 1.25 + .45 * ((i * 2) % 3), CC[i % 6], 1.25) for i in range(6)], []) + [B(-2.4 + .5 * i, -3.45, .42, .3 + .22 * ((i * 7) % 4), .4, 0, CC[(i + 2) % 6]) for i in range(10)] + [B(-2.4 + .5 * i, -3.23, .3, .08, .02, .12, "#ffffff") for i in range(10)] + [B(-2.2 + .62 * i, -2.95, .28, .28, .28, 0, CC[(i * 5) % 6]) for i in range(8) if i not in (3, 4)]
SWR = lambda *p: R("home", *SWEET, *p, bare=True, wall="#7a3a6a", window_x=30, night=True)
LAMP = [B(0, -1.55, 2.4, .9, .7, 0, "#5a3a22"), B(-.95, -1.5, .1, .5, .1, .9, "#c8a03a"), glow(-.95, -1.5, .4, .24, .4, 1.36, "#4ac87a", .9)]
def CASE(x, z, y=0, s=1.0, o=False): return [B(x, z, .8 * s, .52 * s, .26 * s, y, "#7a4a28"), B(x, z + .135 * s, .82 * s, .06 * s, .02, y + .24 * s, "#4a2a16"), B(x, z, .24 * s, .08 * s, .08 * s, y + .52 * s, "#3a2010"), B(x, z + .15 * s, .1 * s, .1 * s, .03, y + .22 * s, "#e8c03a")]
def BAR(x, z, y, s=1.0, open_=False): return [B(x, z, .9 * s, .4 * s, .08 * s, y, "#c8323a"), B(x, z + .045 * s, .92 * s, .1 * s, .02, y + .15 * s, "#ffd83a")] + ([B(x + .55 * s, z, .3 * s, .36 * s, .07 * s, y + .02 * s, "#5a3018")] if open_ else [])
def CAR(x, z, y, s=1.0): return [B(x, z, .16 * s, .5 * s, .14 * s, y, "#ff8a2a"), *[B(x + a * s, z, .06 * s, .22 * s, .06 * s, y + .48 * s, "#4ab83a") for a in (-.05, .05)]]
def BRO(x, z, y, s=1.0): return [B(x, z, .14 * s, .28 * s, .14 * s, y, "#8ac85a"), B(x, z, .42 * s, .24 * s, .36 * s, y + .26 * s, "#2a8a3a"), B(x, z, .26 * s, .14 * s, .24 * s, y + .48 * s, "#3a9a4a")]
MAN = lambda *p: R("home", B(0, -4.0, 3.0, .1, .3, 1.5, "#6a4426"), *p, bare=True, wall="#6a2a34", window_x=-3.2, night=True)
BIS = lambda x=0, z=0, y=0, s=1.6, m=False: DOG(x, z, y, s, "#e8c890", "#b8864a", mouth=m)
SGN = lambda *l: CL(B(0, -1.0, 2.2, 1.45, .05, .78, "#ffffff"), B(0, -.98, 2.2, .36, .05, 1.87, "#d8323a"), TXT(l[0], 0, -.94, 2.05, 1.9, .28, "#ffffff"), *[TXT(t, 0, -.96, 1.7 - .27 * i, 2.0, .24, "#2a2a3a") for i, t in enumerate(l[1:])])
NOTE = lambda *l: CL(B(0, -1.0, 2.2, 1.2, .04, .85, "#e8d8b0"), B(0, -.99, 2.24, .16, .04, 1.95, "#c8323a"), *[TXT(t, 0, -.96, 1.62 - .4 * i, 2.0, .34, "#5a3018") for i, t in enumerate(l)])
LOOKS = {"LBR": "INDOOR_WARM", "LBN": "INDOOR_COOL", "SWR": "INDOOR_WARM", "MAN": "INDOOR_WARM", "SGN": "INDOOR_COOL", "NOTE": "INDOOR_WARM"}
ZS = dict(LBR=-1.8, LBN=-1.8, SWR=-1.6, MAN=-1.8)
CH = ['''
In this town, candy is ^illegal. | nrue() | crisp angry point * | up | hook "HANDS UP" ; sting ; thud@illegal
All of it. Chocolate. Gummy bears. The little ^mints that they give you at restaurants. | SGN("BANNED", "CHOCOLATE", "GUMMIES", "TINY MINTS") | | at 0,1.4,-1 2.7 | thud@Chocolate ; thud@Gummy ; boing@mints
It's been illegal for ^ten years. On your birthday, you get to blow out a carrot. | KI(*CAR(.62, -1.9, .95, .9), glow(.62, -1.9, .05, .1, .05, 1.6, "#ffb03a", 1.2)) | lea sad | up | thud@ten ; boing@carrot
There's a candy ^cop. His name's Officer Crisp. He eats celery. He eats it at you. | rue(B(.36, .42, .1, .42, .1, 1.28, "#8ad05a"), B(.36, .42, .16, .1, .14, 1.68, "#5ab83a")) | crisp smug eat | up | thud@cop ; tick@Crisp ; boing@at
And he's got a dog that can smell a jelly bean from two streets ^away. The dog's name is Biscuit. It's the only legal one in town. | rue(*BIS(.85, -.75, 0, 1.4)) | crisp@-.6 smug | at .15,1.2,0 3.3 | sting@smell ; boing@Biscuit ; ding@legal

And then there's ^me. | nrue() | moi smug | cl | heartbeat ; sting@me
My name's Birdie. I'm eleven. And I can get you ^anything. | nrue() | moi smug * | up | tick@Birdie ; ding@anything
You want a toffee? Two dollars. You want sour worms? That's ^five. I've got kids of my own to feed. That's a lie. I've got a hamster. | nrue() | moi@-.45 smug give ; lea@.45 amazed | two | ding@toffee ; ding@five ; boing@hamster
This is my partner. He's called Moose. He's ^six. He's very good at crying. | nrue() | moose cry | up | thud@Moose ; boing@six ; hearts@crying
"Please, officer, I've lost my ^mommy." You see? It's beautiful. | nrue() | moose cry * | cl | boing@mommy ; hearts@beautiful
We'd never been caught. We'd never even been ^close. | nrue() | moi@-.4 smug cross_arms ; moose@.45 happy | two | ding@never ; tick@close
And then, one Tuesday, somebody left a ^suitcase on my desk. | ECO(B(0, -2.0, 1.5, .08, .8, .8, "#c89a5a"), *[B(a, -2.0, .1, .8, .6, 0, "#8a6a3a") for a in (-.6, .6)], *CASE(0, -1.95, .88, 1.0)) | | at 0,1.1,-2.0 2.7 | thud@suitcase ; heartbeat
''', '''
There was a note on it. It said, "Come to the library. After it's closed. The password's ^broccoli." | NOTE("LIBRARY.", "AFTER DARK.") | | at 0,1.4,-1 2.7 | heartbeat@note ; tick@library ; boing@broccoli
Now, I'd heard about this place. Everybody had. Nobody'd ever ^been. | nrue() | moi worried | cl | heartbeat@place ; sting@been
So that night, we went. It's a really boring ^library. It's got four hundred books about soil. | LBN() | moi@-.45 worried look_around ; moose@.45 scared | two | creak@went ; boing@soil
"Broccoli," I said, to ^nobody. | LBN() | moi embarrassed * | cl | tick@Broccoli ; boing@nobody
And a bookcase ^opened. | LBN(B(0, -3.7, 1.5, 2.6, .1, 0, "#140a10"), glow(0, -3.64, .9, 2.3, .04, 0, "#ff8ac0", .5)) | | at 0,1.3,-2.6 3.4 | creak@bookcase ; magic@opened
And there was music. It was really quiet. And there was this ^smell. It was like every birthday that I'd ever had, all at once. | LBN() | moi amazed | cl | chime@music ; magic@smell

Oh, ^man. | SWR() | moi amazed | cl | chime ; magic
There was chocolate up to the ^ceiling. There was a pond of caramel. There was a whole wall of the green ones that nobody likes. | SWR(B(1.7, -1.4, 1.6, .08, 1.2, 0, "#d8882a")) | moi@-.5 amazed ; moose@.35 love | full 1.05 | magic@chocolate ; ding@caramel ; boing@green
And there were people in there. There was my dentist. There was my ^gym teacher. He looked at me, and he shook his head, very slowly. | SWR() | papa@-.5 embarrassed eat ; prof@.5 embarrassed eat | two | tick@people ; boing@dentist ; boing@gym
Moose ^fainted. He was only down for a second. But it was a good one. | SWR() | moose love fall | full | thud@fainted ; boing@good
"You must be ^Birdie," said a voice. | SWR(*LAMP) | | at 0,1.3,-1.6 3.0 | heartbeat ; sting@Birdie
There was somebody in a big chair, with her back to ^us. | SWR(*LAMP, B(0, -2.4, 1.3, 2.0, .3, 0, "#5a1a2a"), B(0, -2.4, .5, .3, .34, 2.0, "#3a2418")) | | at 0,1.4,-1.6 3.2 | creak@chair ; heartbeat@us
Everybody calls her the ^Gumdrop. She runs all of it. Nobody's ever seen her face. | SWR(*LAMP, B(0, -2.4, 1.3, 2.0, .3, 0, "#5a1a2a"), B(0, -2.4, .5, .3, .34, 2.0, "#3a2418")) | | at 0,1.6,-2.0 2.2 | sting@Gumdrop ; heartbeat@face
"Inside that suitcase," she said, "is the ^last one ever made." | CL(*CASE(0, -1.0, .95, 1.8)) | | at 0,1.4,-1 2.6 | heartbeat@suitcase ; sting@last ; magic
''', '''
It was a Golden ^Crunch. | CL(*BAR(-.05, -1.0, 1.05, 2.0)) | | at 0,1.4,-1 2.6 | magic@Golden ; chime
They stopped making those before I was born. My mom still ^talks about them. She talks about them more than she talks about my dad. | KI() | maman love * | up | ding@born ; hearts@talks ; boing@dad
There's a museum in the city that's got one wrapper. People line up for ^hours, just to smell it. | CL(*BAR(0, -1.0, 1.15, 1.3)) | | at 0,1.4,-1 2.6 | tick@museum ; boing@hours
"You take it to the top of the hill," said the Gumdrop. "Tonight. Before ^midnight." | SWR(*LAMP) | moi worried | up | tick@hill ; heartbeat@midnight
"Three rules," she said. "Don't open it. Don't eat it. And don't ask me who it's ^for." | paper(["1. DON'T OPEN IT.", "2. DON'T EAT IT.", "3. DON'T ASK."], size=.28) | | at 0,1.5,-1 3.7 | tick@open ; tick@eat ; sting@for
"What if he ^licks it?" said Moose. He was pointing at himself. | SWR() | moose worried point * | cl | boing@licks ; boing@himself
"Then you'll be eating ^turnips," she said, "until you're thirty." | SWR() | moose scared | cl | sting@turnips ; boing@thirty
And she gave us a hundred dollars. I'd never seen that much money. Moose asked if he could ^lick that instead. | SWR(*[B(.0, -1.35, .5, .04, .24, 1.0 + .05 * i, "#7ac07a") for i in range(5)]) | moi@-.5 amazed ; moose@.45 love | two | ding@hundred ; boing@lick

So we went. It was eleven at ^night. It was really cold. The streets were empty. | nrue(*CASE(-.95, .15, .5, .62)) | moi@-.4 determined walk ; moose@.45 scared walk | full 1.05 | heartbeat@went ; bell@eleven ; tick@empty
And then we heard this ^sound. | nrue() | moi scared | cl | creak ; heartbeat ; sting@sound
^Crunch. | nrue() | crisp smug eat | cl | thud ; sting
Crunch. ^Crunch. | nrue() | crisp smug eat | cl .85 | thud ; thud@Crunch ; sting
"Evening, kids," said Officer Crisp. "That's a very big suitcase for a very small ^girl." | nrue() | crisp smug * | up | thud@Evening ; heartbeat@suitcase ; sting@girl
And Biscuit started to ^growl. | nrue(*BIS(0, 0, 0, 1.8)) | | at 0,1.0,0 3.3 | creak@growl ; sting@growl ; shake@growl
''', '''
I looked at Moose. "^Now," I said. | nrue() | moi@-.4 determined ; moose@.45 determined | two | tick@Now
And he was ^brilliant. | nrue() | moose cry * | cl | ding ; hearts@brilliant
"My granny's in there!" he sobbed. "She's really ^tiny!" | nrue() | moose cry reach * | up | boing@there ; boing@tiny
And Officer Crisp took off his hat. "I'm so sorry for your ^loss," he said. | nrue() | crisp sad * | up | hearts@sorry ; boing@loss
But you can't trick a dog. Biscuit put his nose on the suitcase. And he sat ^down. | nrue(*CASE(-.75, .5, 0, 1.0), *BIS(.4, -.2, 0, 1.7)) | | at 0,.95,0 3.3 | heartbeat@nose ; thud@sat
He wiped its nose. He told it that it was a good boy. He's not a bad man, really. He just doesn't like ^fun. | nrue(*BIS(.85, -.75, 0, 1.4)) | crisp@-.6 smile | at .15,1.2,0 3.3 | hearts@good ; boing@fun
"That means it's ^chocolate," said Officer Crisp, very slowly. | nrue() | crisp angry * | cl | heartbeat ; sting@chocolate
And I said the only thing that you ^can say. I said, "Run." | nrue() | moi scared * | cl | heartbeat@only ; sting@Run

We went through the park. We went through a wedding. I'm not ^proud of that. | nplace() | moi@-.45 scared run ; moose@.45 laugh run | full 1.05 | thud@park ; boing@wedding ; thud@proud
Behind us, there was whistling, and barking, and a man shouting about ^cavities. | nrue(*BIS(.9, -.75, 0, 1.4)) | crisp@-.55 angry run | at .15,1.2,0 3.4 | creak@whistling ; thud@barking ; boing@cavities
Moose threw everything that he had. He'd got forty gummy bears down his ^pants. I didn't ask. | nrue(*[B(-1.2 + .3 * i, .5 - .2 * (i % 3), .1, .14, .1, .1 + .3 * ((i * 5) % 4), ("#ff5a5a", "#5ae05a", "#ffd83a")[i % 3]) for i in range(9)]) | moose laugh run | full 1.1 | pop@threw ; boing@pants ; pop@ask
And Biscuit stopped. And he looked at the bears. And he looked at Officer ^Crisp. | nrue(*BIS(0, 0, 0, 1.8), *[B(-.7 + .28 * i, .9, .1, .14, .1, 0, ("#ff5a5a", "#5ae05a", "#ffd83a")[i % 3]) for i in range(6)]) | | at 0,1.0,0 3.3 | tick@stopped ; heartbeat@bears ; tick@Crisp
And that dog made his ^choice. | nrue(*BIS(0, 0, 0, 1.8, True)) | | at 0,1.0,0 3.1 | ding@choice ; hearts@choice ; chime
"^Biscuit!" shouted Officer Crisp. "You're a professional!" | nrue() | crisp shocked reach * | up | sting ; boing@professional
''', '''
We got to the top of the hill at two minutes to ^midnight. | nplace(hour=11, minute=58) | | HORL | bell@top ; heartbeat@midnight
My legs hurt. Moose was asking if we could stop and eat a ^shoe. | nrue() | moi@-.4 bored ; moose@.45 cry | two | creak@legs ; boing@shoe
There was only one house up ^there. It was huge. It had gates. | nrue(*[B(-1.5 + .3 * i, .2, .06, 2.4, .06, 0, "#1a1a22") for i in range(11)], B(0, .2, 3.2, .08, .08, 2.1, "#1a1a22"), B(0, .2, 3.2, .08, .08, .3, "#1a1a22")) | | at 0,1.4,0 3.6 | creak@house ; thud@gates
And I knew that house. Everybody does. It's on the ^stamps. | nrue() | moi shocked | cl | heartbeat@knew ; sting@stamps
It was the ^mayor's. | nrue() | maire angry | up | sting ; shake
The same mayor who'd banned ^candy. | SGN("BANNED", "BY ORDER OF", "THE MAYOR") | | at 0,1.4,-1 2.7 | thud@banned ; sting@candy
"It's a ^trap," said Moose. "I'm too young for turnips." | nrue() | moose scared * | cl | sting@trap ; boing@turnips
And then the door ^opened. | nrue() | moi@-.4 scared ; moose@.45 scared | two | creak ; sting@opened

He was in his pajamas. He had a ^napkin round his neck. | MAN() | mayj sad | up | boing@pajamas ; boing@napkin
He looked so much smaller than he does on the ^stamps. | MAN() | mayj worried | cl | boing@stamps
And his hands were ^shaking. "Is that it?" he said. "Did she send it?" | MAN() | mayj worried reach * | up | heartbeat@shaking ; sting@send
And I said, "You ^banned it." | MAN() | moi angry * | cl | thud@banned
"I know I ^did," said the mayor. And he started to cry. | MAN() | mayj cry * | cl | heartbeat@did ; hearts@cry
"Every year," he said. "On the same night. Somebody sends me one ^bar. And I don't know who it is." | MAN(*BAR(.55, -1.35, 1.0, .5)) | mayj@-.1 sad * | up | chime@Every ; heartbeat@bar ; sting@know
"And I don't know if it's a present," he said. "Or a ^punishment." | MAN() | mayj cry * | cl .85 | hearts@present ; sting@punishment
"I sit in the dark," he said. "And I eat it, all by myself. And then I feel ^terrible for a year." | LITH() | mayj sad sit | up | heartbeat@dark ; hearts@terrible
''', '''
So we sat down on his very expensive ^floor. And he told us. | MAN() | mayj@0,-2.0 sad sit ; moi@-1.0,-1.7 worried sit ; moose@.95,-1.7 worried sit | at 0,.9,-1.8 3.0 | thud@floor ; heartbeat@told
"I had a little girl," he said. "She was ^six. And it was Halloween." | LITH() | libk happy | up | chime@girl ; ding@six ; magic@Halloween
"She'd got a whole bucket. She'd walked to every ^house. She counted them all. And she went to bed." | wall("#5a4a7a", *[B(-.5 + .2 * (i % 6), -1.1 + .18 * (i // 6), .14, .12, .12, 0, ("#ff5a8a", "#5ac8ff", "#ffd83a", "#8ae05a")[i % 4]) for i in range(18)], night=True) | libk happy sit | up | hearts@bucket ; tick@counted ; chime@bed
"And I thought, I'll just have ^one." | MAN() | mayj embarrassed * | cl | tick@just ; sting@one
Nobody said ^anything. Moose put his hand over his mouth. | MAN() | moose shocked | cl | heartbeat ; heartbeat@anything
"I ate the whole ^bucket," said the mayor. "I ate the raisins." | MAN() | mayj cry * | cl .85 | sting@bucket ; boing@raisins
"Even the ^green ones?" I said. "Especially the green ones," said the mayor. | MAN() | moi shocked * | cl | boing@green ; boing@Especially
"The ^raisins?" whispered Moose. | MAN() | moose scared * | cl .85 | boing@raisins ; heartbeat

"And in the morning, she looked in the bucket. And then she looked at ^me. And I could have said sorry." | LITH() | libk sad | cl | heartbeat@bucket ; sting@me ; hearts@sorry
"But I was the ^mayor. So I said that candy was bad for you. And I banned it." | place() | maire proud point_up * | up | thud@mayor ; sting@banned
"For ^everyone?" I said. "You banned it for everyone? So that you didn't have to say one word?" | MAN() | moi shocked * | cl | sting@everyone ; heartbeat@one
"It was a very ^hard word," said the mayor. | MAN() | mayj sad * | cl | heartbeat ; hearts@hard
"She's all grown up now," he said. "She doesn't really ^talk to me. She works at the library." | LBR() | lib sad | up | heartbeat@grown ; hearts@talk ; sting@library
''', '''
Me and Moose looked at each ^other. | MAN() | moi@-.4 shocked r30 ; moose@.45 shocked r-30 | two | sting ; heartbeat@other
"Oh, you big ^potato," said Moose. | MAN() | moose bored * | cl | boing@potato
"Ten years," I said. "Did you ever look on the inside of the ^wrapper?" | MAN() | moi determined * | cl | tick@Ten ; sting@wrapper

He'd never looked. He'd always been in too much of a ^hurry. | MAN() | mayj embarrassed | cl | boing@hurry
So he opened it. He did it really carefully. And there was some ^writing. | CL(*BAR(-.25, -1.0, 1.05, 1.8, True)) | | at 0,1.4,-1 2.6 | creak@opened ; magic@writing
He'd got the other nine in a drawer. He'd kept them all. They were ^flat, and they were clean, like letters. And every one of them said the same thing. | MAN(*[B(-.7 + .35 * i, -1.3, .3, .02, .2, 1.0, "#c8323a") for i in range(5)], B(0, -1.35, 2.0, .06, .6, .94, "#4a2a16"), *[B(a, -1.35, .1, .94, .4, 0, "#4a2a16") for a in (-.9, .9)]) | mayj shocked | up | creak@drawer ; heartbeat@letters ; hearts@same
It just said, "^Half?" | NOTE("HALF?", "LOVE, POPPY") | | at 0,1.4,-1 2.3 | chime ; hearts@Half
She'd written it ^every single year. | MAN() | mayj shocked | cl .85 | heartbeat ; sting@every
Her name's Poppy. She's a librarian. She's the most wanted ^criminal in the state. | SWR() | lib smug | up | ding@Poppy ; tick@librarian ; sting@criminal
She wasn't punishing him. She'd been waiting for him to ^share. | MAN() | mayj cry | cl .8 | hearts@waiting ; hearts@share ; chime

I've never seen a mayor ^run before. He went down that hill in his slippers. | nrue() | mayj cry run | full 1.05 | thud@run ; boing@slippers ; thud@hill
He ran right past Officer Crisp. "^Evening, sir," said Officer Crisp. "Is that chocolate?" | nrue() | crisp confused * | up | thud@past ; tick@Evening ; sting@chocolate
We ran after him. Biscuit ran after us. I think he just wanted to be ^included. | nrue(*BIS(-1.0, .3, 0, 1.4)) | moi@-.2 happy run ; moose@.55 laugh run | full 1.05 | thud@after ; hearts@included
And he ran into the library, and he stood there, all out of ^breath. | LBN() | mayj worried | up | thud@library ; heartbeat@breath
"^Broccoli," said the mayor. | LBN() | mayj cry * | cl | heartbeat ; magic
''', '''
And the chair turned ^round. | SWR() | lib shocked | up | creak@chair ; sting@round
And he broke the bar in two. And he gave her the big ^half. | SWR(*BAR(-.12, -1.3, 1.0, .3), *BAR(.18, -1.3, 1.02, .36)) | mayj@-.6 cry ; lib@.6 cry | two | tick@broke ; hearts@big ; chime
"I'm ^sorry," said the mayor. "I ate the raisins." | SWR() | mayj cry * | cl | hearts@sorry ; boing@raisins
"I know," she said. "I ^counted them." | SWR() | lib sad * | cl | heartbeat ; hearts@counted
"Nobody eats the ^raisins, Dad," she said. And she hugged him so hard that his napkin fell off. | SWR() | mayj@-.35 cry hug r30 ; lib@.35 laugh hug r-30 | two | boing@Nobody ; hearts@hugged
Moose was crying. For ^free. I'd never seen that before. | SWR() | moose cry | cl | hearts@crying ; ding@free ; boing@before

So the next morning, candy was ^legal. | place() | mamie@-1.35,-.3 happy cheer ; boulanger@-.45,-.4 amazed cheer ; lea@.5,-.3 happy cheer ; papi@1.4,-.3 laugh cheer | at 0,1.3,-.3 3.9 | confetti ; bell@morning ; ding@legal
There was a parade. It was amazing. By four o'clock, everybody in this town was ^sick. | rue() | papi@-1.1 sad sit ; lea@0,.1 bored sit ; mamie@1.1 embarrassed sit | at 0,.95,0 3.3 | confetti@parade ; boing@sick
Officer Crisp opened a bakery. Biscuit's on the ^sign. | SHOP() | crisp happy * | up | ding@bakery ; hearts@sign
And I was out of a ^job. I was eleven years old. I was finished. | rue() | moi sad sit | up | thud@job ; heartbeat@finished
And that's when Moose had his big ^idea. He whispered it to the mayor. | rue() | moose smug | cl | ding@idea ; tick@whispered
And the next day, there was a new law. In this town, ^vegetables are illegal. | SGN("BANNED", "CARROTS", "PEAS", "BROCCOLI") | | at 0,1.4,-1 2.7 | thud@law ; sting@vegetables ; boing
And the kids can't get ^enough of them. | nrue(*BRO(-.42, .5, .95, .6), *BRO(.45, .5, .85, .6)) | lea@-.45 love eat ; ana@.45 love eat | two | hearts@kids ; boing@enough
So, do you want a sprout? It's fresh. That's ^five dollars. | nrue(*CAR(-.55, .35, .75, .8), *BRO(.55, .35, .8, .8)) | moi smug * | up | tick@sprout ; ding@five
Subscribe. And tell me: what's the one candy that you could never, ever ^give up? I won't tell anybody. | nrue() | moi@-.4 smug point * ; moose@.45 smug | two | "WHICH ONE?"@candy ; ding@give ; heartbeat@anybody
''']
CAST["mayj"] = dict(CAST["maire"], shirt="#a8c8e8", shirt_detail="stripes", shirt2="#ffffff", pants="#a8c8e8", shoes="#c8433a", hat=None)
CAST["mayj"].pop("hat")
run = chapters("candy", CH, "In this town, candy is illegal 🍬 | Full Story")
