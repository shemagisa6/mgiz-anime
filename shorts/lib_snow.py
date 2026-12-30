import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#f4d0b0", "shirt": "#c8a868", "shirt_detail": "collar", "shirt2": "#fff4d8", "pants": "#4a3a5a", "shoes": "#6a3a2a", "hair": {"style": "bob", "color": "#c86a2a"}, "hat": {"type": "bow", "color": "#3a8a6a"}, "glasses": "#3a2a2a"}, ("#c86a2a", "long", "#4a8a9a"))
CAST["oll"] = {"skin": "#8a5a3a", "shirt": "#4ab8c8", "shirt_detail": "scarf", "shirt2": "#e8433a", "pants": "#5a5a6a", "shoes": "#ffd23a", "hair": {"style": "afro", "color": "#1a100c"}, "kid": True}
CAST["cra"] = {"skin": "#ecd4bc", "shirt": "#5a4a6a", "shirt_detail": "vest", "shirt2": "#8a7a9a", "pants": "#3a3a3a", "shoes": "#2a2a2a", "hair": {"style": "messy", "color": "#b8b8c0"}, "beard": "#b8b8c0"}
W_ = "#cdd8e6"
def NG(h=.12, *p):   # snow on the ground + drifts against the houses
    return [B(0, -3, 40, h, 14, .0, W_), *[B(-5.5 + 2.2 * i, -3.9 - .2 * (i % 2), 2.4, h * 2.2 + .25 * ((i * 7) % 3), 1.0, 0, "#bccadd", ry=6 * (i % 3) - 6) for i in range(6)], *p]
RN = lambda h=.12, *p: rue(*NG(h), *p)
NN = lambda h=.12, *p: nrue(*NG(h), *p)
PN = lambda h=.12, *p: place(*NG(h), *p)
REG = lambda x, z, n: [B(x, z, .16, 3.0, .06, 0, "#ffd23a"), *[B(x - .03, z + .035, .1, .03, .01, .25 * i, "#2a2a3a") for i in range(12)], TXT(n, x + .5, z, 1.75, .8, .42, "#e8433a")]
CAR = lambda: [B(0, 0, 3.0, 2.0, .05, .5, "#f8f0d8"), *[B(-1.2 + .6 * i, .03, .03, 1.8, .02, .6, "#b8a888") for i in range(5)], *[B(0, .03, 2.8, .03, .02, .8 + .45 * i, "#b8a888") for i in range(4)]]
CTE = lambda *p: CL(*CAR(), *p)
LAC = lambda *p: champ(B(0, -5, 16, .05, 6, .02, "#a8d0e8"), *[B(-6 + 2.4 * i, -1.8, 2.5, .22 + .1 * (i % 2), .8, 0, W_) for i in range(6)], B(0, .8, 16, .1, 5, 0, W_), *p)
BAN = lambda z=-.6: [B(0, z, 1.7, .1, .5, .5, "#8a5a32"), B(0, z - .25, 1.7, .5, .08, .65, "#8a5a32"), *[B(a, z, .1, .5, .4, 0, "#4a4a52") for a in (-.7, .7)]]
LST = lambda *l: paper(list(l), size=.28)
SGN = lambda *l: CL(B(0, -.1, 2.7, 1.5, .06, .8, "#7a5230"), B(0, -.05, 2.5, 1.3, .05, .9, "#fff4d8"), *[TXT(t, 0, 0, 1.85 - .42 * i, 2.2, .3, "#3a2a1a") for i, t in enumerate(l)])
CUI = lambda *p: KI(*[B(-1.1 + .55 * i, -1.7 + .2 * (i % 2), .3, .05, .22, .95, W_) for i in range(5)], *p)
SOL = lambda *p: rue(*[B(-3 + 1.5 * i, -1.6 - .5 * (i % 2), 1.0, .03, .6, .005, "#8ac8f0") for i in range(5)], *p)
LOOKS = {"RN": "OVERCAST", "NN": "NIGHT", "PN": "OVERCAST", "CTE": "INDOOR_WARM", "LAC": "OVERCAST", "LST": "INDOOR_WARM", "SGN": "INDOOR_WARM", "CUI": "INDOOR_WARM", "SOL": "DAY_SUN"}
ZS = {"RN": 0, "NN": 0, "PN": 0, "LAC": -.3, "CUI": -2.9, "SOL": 0}
CR = ""
CH = ['''
In this town, it snows every time that somebody ^lies. | RN() | moi worried | up | hook "SNOW = LIES" ; snow ; chime@snows ; sting@lies
It doesn't matter if it's ^summer. | rue() | moi smug shrug | up | snow ; boing@summer
If it's a little lie, you get one flake. "I ^love your haircut." | rue(B(.55, .4, .1, .1, .03, 1.75, W_, rz=45)) | lea happy * | cl | chime@flake ; boing@love
"I've brushed my ^teeth." | HAL() | oll smile * | cl | snow ; tick@brushed ; boing@teeth
"The dog ^ate it." | ECO() | oll embarrassed * | cl | snow ; thud@dog ; boing@ate
The year that we had an election, we lost a ^bus. | RN(1.0, B(.75, -.7, 2.6, .7, 1.2, .95, "#ffc02a"), *[B(-.25 + .5 * i, -.09, .36, .3, .03, 1.2, "#bfe0f4") for i in range(5)], B(.75, -.7, 2.4, .12, 1.1, 1.65, W_)) | maire@-1.15,.1 proud wave | at 0,1.35,-.2 4.3 | snow ; thud@election ; sting@bus

So everybody here's really, really ^honest. | rue() | mamie bored | up | ding@honest
We don't do birthday surprises. We don't play poker. And nobody ever, ever says "I'm nearly ^there." | RN(.15) | papa embarrassed phone | up | snow ; pop@birthday ; tick@poker ; boing@there
That's our bakery. That's what it says on the ^sign. | SGN("BREAD.", "IT'S OKAY.") | | at 0,1.5,0 3.1 | bell@bakery ; boing@sign
And that's our nicest Valentine's ^card. | SGN("YOU'RE", "ALL RIGHT.") | | at 0,1.5,0 3.1 | hearts@nicest ; boing@card
I'm Penny. I'm twelve. I'm a ^detective. That's not a lie. Look. There's no snow. | rue() | moi proud hands_hips | up | ding@Penny ; magic@detective ; tick@Look
I've solved four cases. Three of them were the same ^duck. | rue() | moi embarrassed * | cl | ding@four ; boing@duck
And then, on Tuesday night, in the middle of July, it started to ^snow. | NN(.08) | | HORLN | snow ; chime@Tuesday ; sting@snow
And on Wednesday morning, it was still snowing. And on ^Thursday. | RN(.4) | moi worried | full | snow ; tick@Wednesday ; heartbeat@Thursday
It never does that. A lie's over when you've ^said it. | HAL() | moi confused * | cl | tick@never ; heartbeat@said
So this wasn't somebody who'd told a lie. This was somebody who was still ^telling it. | NN(.4) | moi scared | cl | snow ; sting@telling ; heartbeat
''', '''
By Friday, the snow was up to the ^windows. | RN(.95) | moi@0,.9 worried | full | snow ; thud@snow ; sting@windows
So the mayor called a ^meeting. | PN(.3) | maire@0,0 worried talk ; mamie@-1.6,-1.2 worried ; boulanger@-.85,-1.7 worried ; prof@.85,-1.7 worried ; lea@1.6,-1.2 worried | full:maire 1.15 | snow ; bell@meeting
"Somebody here is telling a very big ^lie," he said. "Who is it?" | RN(.3) | maire angry point * | up | snow ; sting@lie ; heartbeat@Who
"It isn't ^me," said everybody. | PN(.3) | mamie@-.9 embarrassed ; boulanger@0 embarrassed ; prof@.9 embarrassed | full:boulanger | snow ; tick@said ; boing@everybody
Because everybody here's got ^something. | PN(.3) | maire@-.5 embarrassed ; prof@.5 embarrassed | two | snow ; heartbeat@something
And three big lumps came down on the ^crowd. | PN(.3, *[B(a, .1, .6, .4, .5, 1.95, W_) for a in (-.9, 0, .9)]) | mamie@-.9 shocked ; boulanger@0 shocked ; prof@.9 shocked | full:boulanger | thud@three ; thud@lumps ; thud@crowd ; shake@lumps

So then everybody had to ^confess. There was a line. | PN(.3) | boulanger@-.9 sad ; prof@0 sad ; mamie@.9 sad | full:prof | snow ; heartbeat@confess ; tick@line
"They're not blueberries," said the ^baker. | SHOP() | boulanger cry * | cl | sting@blueberries
"I don't know what a semicolon's ^for," said my teacher. "Nobody does." | ECO() | prof cry * | cl | sting@know ; boing@Nobody
"I've been to your concerts, sweetheart," said Grandma. "All of them. I wore ^earplugs." | HAL() | mamie sad * | cl | heartbeat@concerts ; boing@earplugs
"It wasn't a ^shark," said my grandpa. "It was a bicycle." | HAL() | papi embarrassed * | cl | sting@shark ; boing@bicycle
And the mayor went bright red. "I can't ^swim," he said. "I've been standing up." | RN(.3) | maire embarrassed * | cl | sting@swim ; boing@standing
It went on until ^midnight. I'll never look at Mrs. Lund the same way. | nplace(hour=12, minute=0) | | HORL | snow ; bell@midnight ; boing@Lund
And everybody felt so much better. And everybody looked ^up. | NN(.3) | maire@-.9 happy ; boulanger@0 happy ; prof@.9 happy | full:boulanger | snow ; magic@better ; heartbeat@up
And it was snowing ^harder. | NN(.5) | moi shocked | cl | snow ; sting@harder ; shake@harder
It had been four days. And whoever it was, they still weren't ^sorry. That's what I thought. | HAL() | moi angry | cl | heartbeat@days ; sting@sorry
''', '''
"I'll take the ^case," I said. | RN(.4) | moi determined * | up | snow ; ding@case
Nobody had ^asked me. | RN(.4) | maire bored | cl | snow ; boing@asked
This is my assistant. His name's Ollie. He can't lie at ^all. | RN(.4) | oll happy wave | up | snow ; ding@Ollie ; tick@all
He tried it once. He got hit by a ^snowball the size of a dog. He's never been the same. | RN(.2, B(.7, .1, 1.1, 1.0, 1.0, .1, W_)) | oll@-.5 scared | full | thud@snowball ; shake@snowball ; boing@same
"You're not a very good detective," said Ollie. "But I like your ^hat." | RN(.4) | oll smile * | cl | heartbeat@good ; ding@hat

Now, here's a thing that hardly anybody ^knows. | RN(.4) | moi smug point_up | up | snow ; magic@knows
The snow isn't the same ^everywhere. It's deeper when you get close to the liar. | RN(.5, *REG(.9, .2, "2")) | moi@-.2 determined | full | snow ; tick@same ; sting@liar
So all we needed was a ^ruler. | RN(.5, *REG(.6, .2, "?")) | oll@-.4 proud | up | snow ; ding@ruler
It was two feet deep at the ^mayor's house. He was so relieved that he hugged a tree. | RN(.6, *REG(.9, .2, "2")) | maire@-.3 happy cheer | full | snow ; tick@two ; boing@tree
It was three feet at the ^school. | RN(.8, *REG(.9, .2, "3")) | oll@-.3 worried | full | snow ; tick@three ; heartbeat@school
It was four feet at the bank. We were all a bit ^surprised by that. | RN(.95, *REG(.9, .2, "4")) | moi@-.3,.7 confused | full | snow ; tick@four ; boing@surprised
And I drew it all on a map. And it made ^rings. They got smaller and smaller. | CTE(*[B(.45, .05 + .01 * i, 1.7 - .4 * i, 1.5 - .36 * i, .02, .72 + .18 * i, ("#c8dcf4", "#8ab4e8", "#4a82d0", "#e8433a")[i]) for i in range(4)]) | | at 0,1.5,0 2.9 | tick@map ; sting@rings ; heartbeat@smaller
And right in the middle of them, there was a street. It was ^Maple Street. | CTE(*[B(.45, .05 + .01 * i, 1.7 - .4 * i, 1.5 - .36 * i, .02, .72 + .18 * i, ("#c8dcf4", "#8ab4e8", "#4a82d0", "#e8433a")[i]) for i in range(4)]) | | at .4,1.45,0 1.7 | heartbeat@middle ; sting@Maple
"That's ^your street," said Ollie. | RN(.5) | oll worried * | cl .85 | sting@your ; heartbeat
''', '''
There are nine houses on Maple Street. So I had nine ^suspects. | RN(.7) | moi determined | up | snow ; tick@nine ; sting@suspects
Mrs. Lund always says that she's got one ^cat. | HAL(*cat(.8, -1.8, 0, 1.2)) | mamie@-.3 smile | up | ding@Lund ; boing@cat
We looked through her ^window. | HAL(*cat(-1.6, -2.4, 0, 1.0), *cat(-.8, -1.6, 0, 1.0, "#5a5a62"), *cat(0, -2.4, 0, 1.0, "#f4f4f4", "#ffffff"), *cat(.8, -1.6, 0, 1.0, "#c89a5a"), *cat(1.6, -2.4, 0, 1.0, "#2a2a32")) | | at 0,.8,-1.8 4.0 | tick@looked ; pop@window ; boing
"They're ^visiting," she said. A lump of snow hit her in the face. | RN(.6, B(0, .4, .5, .4, .3, 1.35, W_)) | mamie shocked | cl | thud@lump ; boing@visiting ; shake@face
But that's just a cat-sized lie. It wasn't ^her. | RN(.6) | moi bored * | cl | tick@just ; tick@her
And then there was Mr. Crane. He never comes ^out. His curtains are always shut. | NN(.7, B(0, -3.3, 1.2, 1.2, .1, 1.2, "#5a2a3a")) | | at 0,1.6,-3.0 4.0 | snow ; heartbeat@Crane ; sting@out ; creak@shut
We knocked. And the door opened just a ^crack. | RN(.7) | cra worried | cl | thud@knocked ; creak@opened ; sting@crack

"What's in your living ^room, Mr. Crane?" I said. | RN(.7) | moi determined * | cl | heartbeat@living ; sting@room
And he went very quiet. "It's a ^boat," he said. | RN(.7) | cra embarrassed * | cl | heartbeat@quiet ; sting@boat
And it ^was. It was a whole boat. It didn't fit out of the door. He'd only just worked that out. | HAL(B(.2, -2.6, 3.2, .8, 1.1, .3, "#3a7ac8"), B(.2, -2.6, 3.4, .12, 1.3, 1.1, "#f4f4f8"), B(.2, -2.6, .1, 1.7, .1, 1.2, "#8a5a32"), B(.65, -2.6, .8, 1.1, .04, 1.5, "#f8f4e8")) | cra@-1.3,-1.4 sad | at 0,1.3,-2.2 4.2 | ding@boat ; boing@door
There wasn't one single ^flake. He was telling the truth. | RN(.7) | oll sad * | cl | tick@flake ; heartbeat@truth
So we measured all the houses. Five feet. Six feet. Seven ^feet. | RN(1.0, *REG(.9, .6, "7")) | moi@-.3,.8 scared | full | thud@Five ; thud@Six ; thud@Seven
And then, there was a crack like thunder. And the roof of the store fell ^in. | RN(1.0) | oll shocked | cl | snow ; creak@crack ; thud@roof ; shake@fell
"The other roofs won't last ^tonight," said the mayor. | RN(.9) | maire scared * | up | snow ; heartbeat@roofs ; sting@tonight
There was only one house that we hadn't measured. The snow there was ^nine feet deep. | NN(1.0, *REG(.0, -.4, "9")) | | at .1,1.7,-.2 3.4 | snow ; heartbeat@measured ; sting@nine
It was ^mine. | NN(.8) | moi shocked | cl .85 | snow ; heartbeat ; sting@mine ; shake@mine
''', '''
So I went home, and I made a list of everybody who lives in my ^house. | HAL() | moi worried | up | tick@list ; heartbeat@house
It was a really short ^list. | LST("ME.", "MOM.") | | at 0,1.5,-1 3.2 | tick@really ; sting@list
It's just the two of us. It's been just the two of us for a ^while. | HAL() | moi@-.4 smile ; maman@.4 smile | two | hearts@two ; heartbeat@while
I started with ^me. A good detective's got to be fair. | HAL() | moi determined * | cl | tick@started ; ding@fair
I asked myself some very hard ^questions, in the mirror. I cried at one point. | wall("#8ab8c8", B(0, -3.0, 1.5, 1.8, .06, .9, "#e8c04a"), B(0, -2.95, 1.3, 1.6, .05, 1.0, "#c8e4f0")) | moi@0,-1.6 cry | up | boing@questions ; heartbeat@cried
It ^wasn't me. | HAL() | moi sad * | cl | tick
So I went into the kitchen. My mom was making ^toast. | KI(B(.5, -1.8, .4, .3, .3, .95, "#b8b8c4")) | maman smile | up | heartbeat@kitchen ; click@toast
"Mom," I said. "Have you told anybody a ^lie?" | KI() | moi worried * | cl | heartbeat@Mom ; sting@lie
"^Me?" said my mom. "No. I don't think so, honey." | KI() | maman happy * | cl | tick@Me
And nothing ^happened. She really didn't think so. | KI() | moi confused | cl | tick@nothing ; heartbeat@really

And I was so happy that I nearly ^missed it. | KI() | moi happy | up | ding@happy ; heartbeat@missed
I just said, "Okay. How ^are you, anyway?" | KI() | moi smile * | cl | tick@Okay
And she said, "I'm ^fine." | KI() | maman smile * | cl .85 | sting@fine ; heartbeat
And one flake came ^down. It came down inside. It landed on the butter. | CUI(B(0, -1.7, .4, .12, .26, .95, "#ffe06a"), B(0, -1.65, .1, .1, .03, 1.35, "#ffffff", rz=45)) | | at 0,1.1,-1.7 1.6 | chime@flake ; sting@inside ; tick@butter
"I'm ^fine," she said again. "I'm just tired. I'm absolutely fine." | CUI() | maman smile * | cl | snow ; sting@fine ; heartbeat@tired ; sting@absolutely
And it snowed all over the ^kitchen. | CUI() | maman@-.5 smile ; moi@.6 shocked | two | snow ; thud@snowed ; shake@kitchen ; chime
''', '''
And the phone rang. "Oh, hi! No, no. We're ^fine!" she said. And the whole house groaned. | CUI() | maman happy phone | up | snow ; bell@phone ; sting@fine ; creak@groaned ; shake@groaned
She says it to ^everybody. I'd just never listened. | CUI() | moi sad | cl | snow ; heartbeat@everybody ; heartbeat@listened
So the next morning, I did some real detective ^work. | RN(.9) | moi@0,.7 determined tiptoe | full | snow ; tick@real ; ding@work
My mom leaves at eight. She's got her work bag, and her work ^shoes. I followed her footprints. It's quite easy, in the snow. | RN(.3, *[B(.14 * (-1) ** i, 1.0 - .45 * i, .14, .02, .26, .305, "#a8bcd8") for i in range(8)]) | | at 0,.6,.2 2.8 | bell@eight ; tick@shoes ; tick@footprints ; boing@easy
And she didn't go to ^work. | RN(.4) | moi confused | cl | snow ; sting@work
She walked right past it. Her name wasn't on the ^door anymore. | RN(.4) | maman sad walk | full | heartbeat@past ; sting@door ; heartbeat
She went to the lake. And she sat down on a ^bench. | LAC(*BAN()) | maman@0,-.55 sad sit | full | snow ; heartbeat@lake ; thud@bench
And she ate her sandwich. And she looked at the ^ice. And at five o'clock, she got up, and she practiced her smile. | LAC() | maman smile | cl | snow ; heartbeat@sandwich ; heartbeat@ice ; bell@five ; sting@smile
And she came ^home. | LAC() | moi cry | cl | snow ; heartbeat@home

She'd lost her job on ^Tuesday. | LAC() | moi cry * | cl .85 | heartbeat@lost ; sting@Tuesday
She'd been doing that all ^week. She'd been out there in the snow, all by herself, being fine. | LAC(*BAN()) | maman@0,-.55 cry sit | full .85 | snow ; heartbeat@week ; heartbeat@herself ; sting@fine
And she hadn't told me. She hadn't even told ^herself. | LAC() | moi sad * | cl | heartbeat@told ; hearts@herself
I'd solved the ^case. | LAC() | moi sad | up | snow ; ding@case ; heartbeat
It's the worst that I've ^ever felt. | LAC() | moi cry | cl | heartbeat@worst ; heartbeat@ever
''', '''
The mayor was waiting for me on the ^corner. The whole town was waiting. | PN(.5) | maire@0,0 worried ; mamie@-1.6,-1.2 worried ; boulanger@-.85,-1.7 worried ; prof@.85,-1.7 worried ; oll@1.6,-1.2 worried | full:maire 1.15 | snow ; heartbeat@corner ; heartbeat@waiting
"Well?" he said. "Who ^is it?" | RN(.5) | maire worried * | cl | snow ; heartbeat@Well ; sting@is
And I looked at all of them. And they were cold, and they were really, really ^angry. | PN(.5) | boulanger@-.9 angry ; mamie@0 angry ; prof@.9 angry | full:mamie | snow ; heartbeat@cold ; sting@angry
And I said, "I don't ^know." | RN(.5) | moi scared * | cl | sting@know ; heartbeat
And one flake came down, very slowly. And it landed on my ^nose. | RN(.5, B(.0, .38, .09, .09, .02, 1.5, "#ffffff", rz=45)) | moi shocked | cl .85 | chime@flake ; sting@nose ; shake@nose
The mayor looked at the flake. And he looked at me. And I thought: here we ^go. | RN(.5) | maire surprised | cl | heartbeat@flake ; heartbeat@go
And Ollie said, "Are ^you all right, Mr. Mayor?" | RN(.5) | oll worried * | cl | hearts@right
"I'm ^fine," said the mayor. | RN(.5) | maire smile * | cl | heartbeat ; sting@fine

And it just ^dumped on him. | RN(.5, B(0, .1, .9, .6, .7, 2.0, W_)) | maire shocked | up | thud@dumped ; shake@dumped ; snow

And I looked at Ollie. And I got out my ^map. | RN(.5) | moi amazed | cl | sting@map ; tick
Because I'd only looked at the ^deepest bit. I'd never asked why there was snow everywhere else. | CTE(*[B(.45, .05 + .01 * i, 1.7 - .4 * i, 1.5 - .36 * i, .02, .72 + .18 * i, ("#c8dcf4", "#8ab4e8", "#4a82d0", "#e8433a")[i]) for i in range(4)]) | | at 0,1.5,0 2.6 | tick@deepest ; sting@everywhere
"How are you?" I said to the ^baker. | RN(.5) | moi determined * | cl | heartbeat@How ; tick@baker
"Fine," said the baker. ^Thud. | RN(.5, B(0, .1, .8, .5, .6, 2.15, W_)) | boulanger shocked | up | heartbeat@Fine ; thud@Thud ; shake@Thud
"Not too bad," said my teacher. ^Thud. | RN(.5, B(0, .1, .8, .5, .6, 2.05, W_)) | prof shocked | up | heartbeat@bad ; thud@Thud ; shake@Thud
"Can't complain," said Grandpa. And that one took his ^hat off. | RN(.5, B(0, .1, .8, .6, .6, 2.0, W_)) | papi shocked | up | heartbeat@complain ; thud@hat ; shake@hat
It wasn't my mom. I mean, it ^was my mom. But it was everybody. | PN(.6) | maire@0,0 sad ; mamie@-1.6,-1.2 sad ; boulanger@-.85,-1.7 sad ; prof@.85,-1.7 sad ; oll@1.6,-1.2 sad | full:maire 1.15 | snow ; heartbeat@was ; sting@everybody
''', '''
I ran all the way to the ^lake. | LAC() | moi scared run | full | snow ; thud@ran ; heartbeat@lake
She saw me. And she got her smile out. She's so ^fast with it. | LAC(*BAN()) | maman smile | up | heartbeat@saw ; sting@fast
"Mom," I said. "How ^are you?" | LAC() | moi cry * | cl | heartbeat@How ; hearts@are
"I'm ^f..." she said. | LAC() | maman smile * | cl | heartbeat ; sting
"Mom," I said. "Look ^up." | LAC() | moi cry * | cl .85 | heartbeat@Look ; sting@up
And she looked at the sky. And she looked at it for a really long ^time. | LAC() | maman surprised | cl | snow ; heartbeat@sky ; heartbeat@time
"I'm not ^fine," said my mom. | LAC() | maman cry * | cl .8 | heartbeat@not ; hearts@fine
And it ^stopped. | LAC()/DAY_SUN | maman amazed | up | magic@stopped ; chime ; chime

It just stopped. And the sun came out. And it was ^July. | LAC(glow(2.2, -9, 1.8, 1.8, .1, 4.4, "#ffd23a", .8))/DAY_SUN | moi@-.4 happy hug ; maman@.4 cry | two | magic@sun ; hearts@July ; chime
"I didn't want you to ^worry," she said. "I ^was worried," I said. "I just didn't know what about." | LAC()/DAY_SUN | moi smile * | cl | hearts@worry ; heartbeat@worried
And back in town, people were asking each other. And then they did something ^weird. They waited for the answer. | SOL() | boulanger@-.5 worried talk ; mamie@.5 worried | two | tick@asking ; sting@weird ; hearts@waited
Mr. Crane said that he was lonely. He's got forty people coming ^sailing. They took the wall down. | rue(B(.3, -1.2, 3.2, .8, 1.1, .3, "#3a7ac8"), B(.3, -1.2, 3.4, .12, 1.3, 1.1, "#f4f4f8"), B(.3, -1.2, .1, 1.7, .1, 1.2, "#8a5a32"), B(.75, -1.2, .8, 1.1, .04, 1.5, "#f8f4e8")) | cra@-1.3,.2 happy wave | at 0,1.3,-.6 4.2 | heartbeat@lonely ; ding@sailing ; thud@wall
The baker said that he was ^exhausted. So now my mom works there. | SHOP() | maman@-.5 happy ; boulanger@.5 sleepy | two | heartbeat@exhausted ; ding@works
They've changed the ^sign. | SGN("BREAD.", "IT'S BETTER.") | | at 0,1.5,0 3.1 | bell@changed ; ding@sign ; confetti
And we've got a new rule. You don't ask somebody how they are, unless you've got ten ^minutes. | rue() | moi smile * | up | ding@rule ; tick@minutes

That was a month ago. We haven't had a single ^flake. | rue() | oll@-.45 happy ; moi@.45 happy | two | chime@month ; ding@flake
And then this morning, the mayor was on the ^radio. | KI(B(.6, -1.8, .7, .4, .25, .95, "#8a4a2a"), B(.45, -1.66, .24, .24, .02, 1.03, "#e8d8a8"), glow(.8, -1.66, .2, .08, .02, 1.17, "#ffd23a", .6)) | moi@-.5 bored | up | click@radio ; bell@morning
"Good morning, everybody," he said. "There is absolutely ^nothing in the lake." | KI(B(0, -1.8, .7, .4, .25, .95, "#8a4a2a"), B(-.15, -1.66, .24, .24, .02, 1.03, "#e8d8a8"), glow(.2, -1.66, .2, .08, .02, 1.17, "#ffd23a", .6)) | | at 0,1.15,-1.7 1.7 | ding@Good ; heartbeat@absolutely ; sting@lake
And I looked out of the ^window. | KI() | moi shocked | cl | snow ; heartbeat@looked ; sting@window ; shake
Subscribe. And tell me, honestly: how ^are you? I've got ten minutes. | rue() | moi smile * | up | "HOW ARE YOU?"@how ; hearts@are ; ding@ten ; chime
''']
HORLN = "at 0,1.6,-2 5"
run = chapters("snow", CH, "In this town, it snows every time somebody lies ❄️ | Full Story")
