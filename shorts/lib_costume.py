import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
JAS = {"skin": "#c88a5a", "shirt": "#5a4ab8", "shirt_detail": "hoodie", "shirt2": "#ffffff", "pants": "#3a3a4a", "shoes": "#3ab88a", "hair": {"style": "curly", "color": "#2a1a10"}}
star(JAS, ("#2a1a10", "bun", "#c85a6a"))
CAST["gho"] = {"skin": "#eef2fa", "shirt": "#eef2fa", "pants": "#eef2fa", "shoes": "#eef2fa", "dress": "#eef2fa", "hair": {"style": "bald"}, "hat": {"type": "hood", "color": "#eef2fa"}, "kid": True}
CAST["mae"] = {"skin": "#f0c8a4", "shirt": "#f0f0f6", "shirt_detail": "number", "shirt2": "#e8733a", "pants": "#f0f0f6", "shoes": "#e8733a", "hair": {"style": "short", "color": "#e8c05a"}, "hat": {"type": "headphones", "color": "#e8733a"}, "kid": True}
CAST["boy"] = {"skin": "#d8b89a", "shirt": "#e8c84a", "shirt_detail": "buttons", "shirt2": "#e8433a", "pants": "#3a6ab8", "shoes": "#e8433a", "hair": {"style": "bowl", "color": "#6a4a2a"}, "hat": {"type": "cap", "color": "#3ab8c8"}, "kid": True}
CAST["mon"] = {"skin": "#7a5ac8", "shirt": "#e8c84a", "shirt_detail": "buttons", "shirt2": "#e8433a", "pants": "#3a6ab8", "shoes": "#7a5ac8", "hair": {"style": "spiky", "color": "#4ae0b8"}, "hat": {"type": "horns", "color": "#f0e4c8"}, "kid": True}
CAST["mum"] = {"skin": "#6a4ab8", "shirt": "#e87a9a", "shirt_detail": "apron", "shirt2": "#fff4d8", "dress": "#e87a9a", "hair": {"style": "long", "color": "#4ae0b8"}, "hat": {"type": "horns", "color": "#f0e4c8"}, "scale": 1.35}
CAST["hunt"] = dict(CAST["maire"], shirt="#6a5a3a", shirt_detail="vest", shirt2="#3a2a1a", pants="#4a3a2a", hat={"type": "straw", "color": "#8a7a4a"})
CAST["wit"] = dict(CAST["prof"], shirt="#3a2a5a", dress="#3a2a5a", hat={"type": "wizard", "color": "#2a1a4a"})
CAST["pir"] = {"skin": "#d8a078", "shirt": "#c8323a", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#2a2a3a", "shoes": "#1a1a1a", "hair": {"style": "long", "color": "#2a1a14"}, "beard": "#2a1a14", "hat": {"type": "tophat", "color": "#1a1a22"}}
CAST["dent"] = {"skin": "#f0c8a4", "shirt": "#f4f8ff", "shirt_detail": "buttons", "shirt2": "#4ab8e8", "pants": "#4ab8e8", "shoes": "#ffffff", "hair": {"style": "side", "color": "#c8883a"}, "hat": {"type": "headband", "color": "#c8d8e8"}, "kid": True}
CIT = lambda x, z, s=1.0, f=True: [B(x, z, .6 * s, .44 * s, .54 * s, 0, "#f08a2a"), B(x, z, .1 * s, .14 * s, .1 * s, .44 * s, "#4a8a3a"), *([glow(x + a * s, z + .28 * s, .1 * s, .1 * s, .02, .24 * s, "#ffe06a", .9) for a in (-.14, .14)] + [glow(x, z + .28 * s, .3 * s, .07 * s, .02, .1 * s, "#ffe06a", .9)] if f else [])]
N1 = lambda *p: nrue(*CIT(-1.9, -.9, 1.1), *CIT(2.0, -1.0, .9), *p)
NP = lambda *p: nplace(*CIT(-2.4, -.6, 1.1), *CIT(2.4, -.7, 1.0), *p)
def CHV(x, z): return [B(x, z, 1.4, .6, .55, .7, "#a86a3a"), B(x + .75, z, .36, .8, .34, 1.05, "#a86a3a"), B(x + .98, z, .7, .34, .34, 1.6, "#b87a4a"), B(x + .6, z, .16, .9, .14, 1.2, "#3a2414"), B(x - .75, z, .14, .6, .14, .6, "#3a2414"), B(x + .95, z + .18, .09, .1, .02, 1.75, "#101014"), B(x + 1.2, z + .18, .05, .05, .02, 1.68, "#101014"), *[B(x + d, z + e, .18, .72, .18, 0, k) for (d, e, k) in ((.5, .16, "#e8433a"), (.5, -.16, "#3a7ae8"), (-.5, .16, "#4ab85a"), (-.5, -.16, "#e8c84a"))]]
ARB_ = lambda x, z: [B(x, z, .5, 1.6, .5, 0, "#7a5230"), B(x, z, 1.7, 1.2, 1.4, 1.5, "#4a9a4a"), *[B(x + a, z + .26, .09, .12, .03, 1.12, "#16161c") for a in (-.12, .12)], B(x, z + .26, .22, .05, .03, .9, "#16161c")]
GRE = lambda x, z, s=1.0: [B(x, z, .34 * s, .22 * s, .3 * s, 0, "#4ab85a"), *[B(x + a * s, z + .08 * s, .1 * s, .12 * s, .1 * s, .2 * s, "#4ab85a") for a in (-.1, .1)], *[B(x + a * s, z + .14 * s, .05 * s, .06 * s, .02, .24 * s, "#101014") for a in (-.1, .1)]]
TAG = lambda *l: CL(B(0, -.1, 2.7, 1.7, .06, .7, "#e8433a"), B(0, -.05, 2.5, 1.1, .05, .8, "#ffffff"), TXT("HELLO", 0, 0, 2.15, 2.2, .3, "#ffffff"), *[TXT(t, 0, 0, 1.65 - .45 * i, 2.3, .34, "#2a2a4a") for i, t in enumerate(l)])
RUL = lambda *l: paper(list(l), size=.28)
FIL = [B(-.5 + .2 * i, .45, .03, 1.6, .03, .5, "#e8dcc0") for i in range(6)] + [B(0, .45, 1.1, .03, .03, .6 + .25 * i, "#e8dcc0") for i in range(6)]
LOOKS = {"N1": "NIGHT", "NP": "NIGHT", "TAG": "INDOOR_WARM", "RUL": "INDOOR_WARM"}; ZS = {"N1": 0, "NP": 0}
CH = ['''
In this town, there's one night a year when your costume turns ^real. | NP() | wit@-.85,-.3 happy ; pir@.0,-.1 determined ; dent@.85,-.2 smug | full:pir 1.1 | hook "COSTUME NIGHT" ; magic@costume ; sting@real
It starts when it gets dark. It stops at ^midnight. | nplace(hour=6, minute=0) | | HORL | bell@dark ; tick@stops ; bell@midnight
So you've got to think about it quite ^carefully. | N1() | moi worried | up | heartbeat@think ; tick@carefully
Last year, my teacher came as a ^witch. We were all frogs for an hour. | N1(*GRE(-.8, .4), *GRE(.8, .3), *GRE(1.2, .7, .8)) | wit@0,-.4 laugh cheer | full | magic@witch ; boing@frogs ; pop
Three boys in my class came as a ^horse. They still don't like to talk about it. | N1(*CHV(-.1, -.2)) | | at .1,1.05,-.1 3.6 | thud@horse ; boing@talk
And my grandpa came as a ^tree. He said it was the best night of his life. | NP(*ARB_(0, -.3)) | | at 0,1.5,0 4.2 | magic@tree ; boing@best

There's only one ^rule. | RUL("BE HOME", "BEFORE", "MIDNIGHT.") | | at 0,1.5,-1 3.5 | sting@rule
Whatever you're wearing at midnight, you take it ^off. | N1() | maman worried * | cl | heartbeat@midnight ; tick@off
Because if you've still got it on, you ^keep it. | N1() | moi scared | cl | sting@keep ; heartbeat
That's why this town's got a ^pirate. He used to be an accountant. | rue() | pir smug hands_hips | up | thud@pirate ; boing@accountant
He says that he's never been ^happier. | rue() | pir laugh * | cl | ding@happier

My name's Jasper. I'm eleven. And this year, I ^forgot. | N1() | moi embarrassed | up | ding@Jasper ; boing@forgot
So my mom got a bedsheet, and she cut two ^holes in it. | KIN(B(0, -1.7, 1.6, .06, .8, .95, "#eef2fa"), *[B(a, -1.6, .16, .07, .16, .955, "#1a1a22") for a in (-.2, .2)]) | maman@0 smile | up | tick@bedsheet ; pop@holes
"There," she said. "You're a ^ghost." | KIN() | maman happy * | cl | ding@There ; magic@ghost
And it got dark. And I went straight through the ^floor. | KIN() | gho surprised | up | magic@dark ; pop@straight ; boing@floor ; shake@floor
''', '''
Being a ghost is really ^hard, actually. | N1() | gho worried float | full | boing@hard
You can't pick anything up. You can't ring a ^doorbell. I got no candy at all. | N1() | gho sad * | cl | tick@pick ; pop@doorbell ; heartbeat@candy
My best friend's called Mae. She'd come as an ^astronaut. | N1() | mae happy wave | up | ding@Mae ; magic@astronaut
She'd tied herself to a ^mailbox. "It's fine," she said. "I just keep going up." | N1(B(-.75, .1, .5, 1.1, .4, 0, "#3a5ac8"), B(-.35, .1, .75, .03, .03, 1.0, "#e8e8e8", rz=30)) | mae@.2 embarrassed float | full | boing@mailbox ; creak@up
There were ^superheroes. There was a dentist. Nobody'd opened the door to the dentist. | N1() | dent sad | up | ding@superheroes ; boing@dentist ; heartbeat@opened
And there was a baby, dressed as a bee. We could ^hear her. We couldn't find her. | nplace(hour=7, minute=10) | | HORL | boing@bee ; tick@hear ; boing@find
And that's when I saw the new ^kid. | N1() | boy happy wave | full | heartbeat@when ; sting@kid
He was just standing there, under the street lamp, waving at ^everybody. | N1() | boy laugh wave | up | tick@lamp ; ding@everybody

He was wearing a cap, and a yellow shirt. The buttons were all done up ^wrong. | N1() | boy happy | cl | tick@cap ; boing@wrong
And he had one of those name ^stickers on. | TAG("I'M A", "NORMAL BOY") | | at 0,1.45,0 3.2 | tick@name ; boing@stickers
"Hi," said Mae. "What've you come ^as?" | N1() | mae smile * | cl | ding@Hi ; tick@as
And he looked really, really ^pleased. | N1() | boy proud | cl | heartbeat ; ding@pleased
"I've come as a ^boy," he said. | N1() | boy happy * | cl .85 | sting@boy ; heartbeat
And we laughed. And then we stopped ^laughing. Because he didn't. | N1() | gho@-.45 worried float ; mae@.45 confused | two | boing@laughed ; heartbeat@stopped ; sting@Because
''', '''
So think about it. Everybody in this town was wearing something that they ^weren't. | N1() | moi worried | cl | heartbeat@think ; tick@wearing ; sting@something
So if he was dressed up as a ^boy... | N1() | boy smile | cl .85 | heartbeat@dressed ; heartbeat@boy
"What are you when it's ^not Costume Night?" I said. | N1() | gho scared * | cl | heartbeat@What ; sting@not
And he looked over his shoulder. And he ^whispered it. | N1() | boy worried look_around | up | tick@shoulder ; heartbeat@whispered
"I'm a ^monster," he said. "I live in the storm drain. Please don't tell. I've only got until midnight." | N1() | boy sad * | cl | sting@monster ; creak@drain ; heartbeat@midnight
And Mae said, "Oh, that's so ^cool." | N1() | mae amazed * | cl | ding@cool
And I said, "What do you want to ^do?" | N1() | gho smile * | cl | hearts@do
And he got out a list. It was a bit ^damp. | RUL("1. BE CALLED A NAME.", "2. CANDY.", "3. A SEESAW.") | | at 0,1.5,-1 3.7 | tick@list ; boing@damp

He'd been waiting for this all ^year. He'd made the costume himself. He'd copied it off a cereal box. | N1() | boy proud hands_hips | up | hearts@year ; tick@costume ; boing@cereal
"What's your ^name?" I said. | N1() | gho smile * | cl | tick@name
"I haven't got one," he said. "People mostly just ^scream." | N1() | boy sad * | cl | heartbeat@got ; sting@scream
So Mae had a think. And she said, "You look like a ^Kevin." | N1() | mae smug * | cl | tick@think ; ding@Kevin
And he didn't say anything for a really long time. "^Kevin," he said. | N1() | boy cry * | cl .85 | heartbeat@anything ; hearts@Kevin
And he crossed off number ^one. | N1() | boy love hold | up | tick@crossed ; chime@one
''', '''
So we did the ^list. | NP() | gho@-.85,-.2 happy float ; boy@0,0 happy ; mae@.85,-.2 happy | full:boy | ding@list ; chime
We got him candy. He ate the ^wrapper. He said that it was the best bit. | N1() | boy happy eat | up | pop@candy ; boing@wrapper ; ding@best
We went on the seesaw. I don't ^weigh anything, and Mae floats. So he just sort of sat there. | NP(B(0, -.3, 2.6, .1, .4, .55, "#e8433a", rz=14), B(0, -.3, .3, .5, .4, 0, "#8a8a92")) | gho@1.15,-.3 worried float ; boy@-1.0,-.1 happy sit | at 0,1.0,0 3.4 | creak@seesaw ; boing@weigh ; boing@sat
He ^loved it. | NP() | boy laugh | cl | hearts@loved
And he asked us everything. "Why do you ^wave? What's a Wednesday? Is it true about baths?" | N1() | boy amazed * | cl | tick@wave ; tick@Wednesday ; boing@baths
"What's it like, down in the ^drain?" I said. | N1() | gho worried * | cl | heartbeat@drain
"It's all ^right," said Kevin. "You hear everybody go past. You hear them laughing. You get quite good at guessing the jokes." | N1() | boy smile * | cl | heartbeat@right ; heartbeat@laughing ; heartbeat@jokes
And I didn't have anything ^clever to say to that. | N1() | gho sad | cl | heartbeat@clever

And then we heard a ^horn. | NP() | gho@-.45 shocked float ; mae@.45 scared | two | boing@horn ; sting@horn
And everybody in the street turned ^round. | N1() | wit@-.45 scared ; pir@.45 worried | two | heartbeat@turned
And the mayor was standing on the fountain. He'd got big boots on. He'd got a ^net. | NP(B(1.0, 0, .06, 1.6, .06, .6, "#8a5a32"), B(1.0, 0, .7, .06, .5, 2.2, "#c8c8d0"), B(1.0, 0, .5, .5, .4, 1.7, "#e8e8f0")) | hunt@.2,0 determined | full | thud@boots ; sting@net
"What've you come as, Mr. Mayor?" said ^somebody. | N1() | lea confused * | cl | tick@come
"I," said the mayor, "am a monster ^hunter." | NP() | hunt proud point_up * | up | sting@monster ; sting@hunter ; shake@hunter
And it was Costume Night. So he ^was. | NP() | hunt determined | cl .85 | magic@Costume ; heartbeat ; sting@was
''', '''
And the mayor ^sniffed. He's never done that before. | NP() | hunt angry | cl | creak@sniffed ; boing@before
"There's one ^here," he said. "I can smell it. It smells like rain." | NP() | hunt determined point * | up | sting@here ; heartbeat@smell ; chime@rain
And Kevin's hand went very ^cold. I couldn't feel it. I'm a ghost. But Mae told me later. | N1() | boy scared | cl | heartbeat@hand ; sting@cold ; boing@ghost
"^Run," said Mae. | N1() | mae scared * | cl | sting@Run
"Which ^way?" said Kevin. "The way that he isn't," said Mae. She's very practical. | N1() | mae determined point * | up | tick@way ; ding@practical
And we ran. Well, he ran. I went through a ^wall, and Mae went over the bank. | N1() | boy scared run | full | thud@ran ; pop@wall ; boing@bank

I'm going to be honest with you. The mayor's normally ^terrible at everything. | rue() | maire confused | up | tick@honest ; boing@terrible
But that night, he was ^amazing. He could track a footprint. He could hear a heartbeat. | N1() | hunt@0,-.3 determined tiptoe | full | sting@amazing ; tick@footprint ; heartbeat@heartbeat ; heartbeat
He licked a wall. "It went ^left," he said. And we had. | NP() | hunt smug * | cl | boing@licked ; sting@left ; heartbeat
And he had ^helpers. He'd got the superheroes. He'd got the pirate. He'd got the horse. | NP(*CHV(-1.5, -1.0)) | hunt@0,-.1 determined ; pir@1.0,-.5 angry | full:hunt 1.15 | thud@helpers ; thud@pirate ; boing@horse
"^Monster!" they were shouting. "Monster!" | NP() | pir@-.5 angry cheer ; wit@.5 angry | two | sting@Monster ; thud@shouting ; shake@shouting
And the thing is, I looked round at them all. There was a vampire. There was a werewolf. There was a man with an ^ax in his head. | NP() | pir angry | cl | tick@looked ; heartbeat@vampire ; boing@ax
And they were all ^terrified of a boy in a cap. | N1() | boy cry | cl | heartbeat ; sting@terrified ; hearts@cap
He'd lost a shoe. He had odd ^socks on. He'd been so proud of the socks. | N1() | boy sad | cl | tick@shoe ; heartbeat@socks
''', '''
We hid in the school, under the ^stairs. | wall("#4a4a5a", *[B(-1.6 + .5 * i, -2.4, .5, .3 * (i + 1), 1.0, 0, "#6a5a4a") for i in range(7)], night=True) | boy@-.6,-1.0 scared sit | full | creak@school ; heartbeat@stairs
It was twenty to ^twelve. | nplace(hour=11, minute=40) | | HORL | tick@twenty ; heartbeat@twelve
You could hear them outside. You could hear the horse, going up and down the ^road. It was arguing with itself. | wall("#4a4a5a", night=True) | mae worried | up | thud@horse ; boing@arguing
"I should go home," said Kevin. "I've got ^nearly everything on the list." | wall("#4a4a5a", night=True) | boy smile * | cl | heartbeat@home ; tick@nearly
And I looked at his list. There was only one thing ^left. | RUL("4. HAVE A FRIEND", "WHO KNOWS.") | | at 0,1.5,-1 3.2 | heartbeat@list ; sting@left ; hearts
"You could ^stay," said Mae. "Just don't take it off. Midnight comes, and you keep it. You'd be a boy. You'd be a boy forever." | wall("#4a4a5a", night=True) | mae amazed * | cl | sting@stay ; magic@Midnight ; magic@forever
And his whole face lit ^up. | wall("#4a4a5a", night=True) | boy amazed | cl .85 | magic@lit ; hearts@up
And then it ^stopped. | wall("#4a4a5a", night=True) | boy sad | cl .85 | heartbeat@stopped
"My mom's making ^soup," he said. | wall("#4a4a5a", night=True) | boy cry * | cl | heartbeat ; hearts@soup
"She waits up," he said. "She doesn't like me coming up here. She says that people aren't very ^nice." | wall("#4a4a5a", night=True) | boy sad * | cl | heartbeat@waits ; sting@nice

And nobody said ^anything after that. | wall("#4a4a5a", night=True) | gho sad | cl | heartbeat@anything
"She'd never find me," said Kevin. "She'd be looking for a ^monster." | wall("#4a4a5a", night=True) | boy cry * | cl | heartbeat@find ; sting@monster
And right then, the door came off its ^hinges. | wall("#4a4a5a", B(0, -2.4, 1.5, 2.6, .1, 0, "#101018"), B(.9, -1.6, 1.3, .1, 2.2, .02, "#7a4a2a", ry=20), night=True) | hunt@0,-1.9 determined | full | thud@door ; shake@hinges ; dust@hinges ; sting
"^Got you," said the mayor. | NP(*FIL) | hunt happy * | cl | sting@Got ; thud@you
''', '''
They took him to the middle of the ^square. | NP(*FIL) | boy@0,0 scared | full .9 | thud@took ; heartbeat@square
The whole town was there. It was five to ^midnight. | nplace(hour=11, minute=55) | | HORL | tick@five ; heartbeat@midnight
I tried to pull the net off him. My hands went right ^through it. | NP(*FIL) | gho cry reach | up | heartbeat@pull ; pop@through
And Mae had floated up past the ^clock. She was throwing her shoes at him. | NP(B(.55, .4, .16, .1, .26, 1.0, "#e8733a", rz=30)) | mae angry float | up | boing@floated ; pop@throwing ; boing@shoes
I've never hated a bedsheet so ^much. | NP() | gho angry | cl | heartbeat@hated ; sting@much
"Now," said the mayor. "Let's see what you ^really are. Take off the costume." | NP() | hunt determined point * | up | heartbeat@Now ; sting@really ; heartbeat@costume
And Kevin looked at ^me. And he looked at Mae. | NP() | boy sad | cl | heartbeat@me ; hearts@Mae
And he took off his ^cap. | NP() | boy cry | cl .85 | heartbeat ; creak@cap
And there were ^horns. | NP() | mon sad | up | magic ; sting@horns ; shake@horns
"Oh, ^no," said somebody. "Oh, no, no." | NP() | mamie shocked * | cl | sting@no ; heartbeat
And he was purple, all over. And he had about forty ^teeth. And he was trying very hard not to cry. | NP() | mon cry | cl | sting@purple ; boing@teeth ; heartbeat@cry

Nobody ^breathed. | NP() | wit@-.9 shocked ; hunt@0 shocked ; pir@.9 shocked | full:hunt 1.1 | heartbeat ; heartbeat@breathed
And the mayor lifted up his big, terrible ^stick. | NP(B(.55, .1, .08, 1.7, .08, .9, "#6a4a2a", rz=-15)) | hunt angry | up | creak@lifted ; sting@stick
And I didn't have a plan. I just opened my ^mouth. | NP() | gho scared | cl | heartbeat@plan ; tick@mouth
"Oh, wow," I said, really loudly. "That's a ^great costume." | NP() | gho amazed * | cl .85 | ding@wow ; sting@great ; heartbeat
''', '''
And there was this really, really long ^silence. | NP() | hunt confused | cl | heartbeat@really ; heartbeat@silence
And then Mae started to ^clap. | NP() | mae determined cheer | up | tick@Mae ; pop@clap ; pop
And then the pirate said, "How'd he do the ^teeth?" | NP() | pir amazed * | cl | boing@teeth
It's hard to clap in space ^gloves. It just goes "pff." | NP() | mae smug | cl | boing@gloves ; pop
And then the ^whole town was clapping. | NP() | wit@-.9 happy cheer ; dent@0 happy cheer ; pir@.9 happy cheer | full:pir 1.1 | pop@whole ; confetti@town ; shake@clapping ; chime
"That's the best one that I've ^ever seen!" said my teacher. "It was a costume, ^under a costume!" | NP() | wit amazed * | cl | ding@best ; magic@under
And the clock went ^twelve. | nplace(hour=12, minute=0) | | HORL | bell@clock ; bell@twelve ; bell
And I got my hands back. And the first thing that I did was ^hug him. | NP() | moi@-.4 happy hug ; mon@.4 cry | two | magic@hands ; hearts@hug
And everybody took their costumes off. And the mayor looked at the net in his hand. And he went back to being ^useless. | NP() | maire confused | up | pop@costumes ; magic@net ; boing@useless
"What a lovely evening," he said. And he gave Kevin first ^prize. It was a toaster. | NP(B(.75, .1, .5, .36, .3, .95, "#c8d0dc")) | maire@-.6 happy give ; mon@.45 amazed | two | ding@lovely ; confetti@prize ; boing@toaster

And he's got it in the drain. They haven't got any ^electricity. He just likes to look at it. | wall("#3a4a4a", B(0, -1.8, 1.4, .8, .8, 0, "#5a6a5a"), B(0, -1.8, .5, .36, .3, .8, "#c8d0dc"), glow(1.4, -2.6, .2, .3, .2, 1.4, "#4ae0b8", .8), night=True) | mon@.95,-1.9 love | up | creak@drain ; boing@electricity ; hearts@look
I met his mom. She's nine feet tall. She made me ^soup. Don't ask what's in it. | wall("#3a4a4a", glow(1.6, -2.6, .2, .3, .2, 1.4, "#4ae0b8", .8), night=True) | mum@.35,-1.8 happy ; moi@-.75,-1.5 worried | full:mum .95 | thud@nine ; hearts@soup ; boing@ask
And he comes to our ^school now. He comes every day. | ECO() | mon happy wave | up | bell@school ; ding@day
Everybody just thinks that he's really, really into ^costumes. | ECO() | prof proud * | cl | tick@thinks ; boing@costumes
And he crossed off the last thing on his ^list. | RUL("4. HAVE A FRIEND", "WHO KNOWS.") | | at 0,1.5,-1 2.8 | tick@crossed ; hearts@list ; chime

But yesterday, at lunch, the quiet girl from the back row sat down next to ^us. | ECO() | lea smile | up | heartbeat@quiet ; tick@us
She looked at Kevin. And she looked at his horns. And she ^whispered something. | ECO() | lea worried look_around | up | heartbeat@looked ; heartbeat@horns ; sting@whispered
"Mine's not a costume, ^either." | ECO() | lea smug * | cl .8 | sting ; heartbeat ; sting@either ; shake@either
Subscribe. And tell me: if your costume turned real, what would you go ^as? | rue() | moi happy point | up | "WHAT WOULD YOU BE?"@costume ; magic@real ; ding@as ; chime
''']
run = chapters("costume", CH, "In this town, your costume turns real for one night 🎃 | Full Story")
