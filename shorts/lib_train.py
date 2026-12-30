import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
def FR(skin, shirt, pants, hat, hatc, s=1.0, fs_=None, **k): return dict({"skin": skin, "shirt": shirt, "shirt_detail": "plain", "shirt2": "#ffffff", "pants": pants, "shoes": pants, "hair": {"style": "none", "color": skin}, "scale": s, "fscale": fs_ or s}, **({"hat": {"type": hat, "color": hatc}} if hat else {}), **k)
star({"skin": "#e8b48c", "shirt": "#4ab0e8", "shirt_detail": "heart", "shirt2": "#ffffff", "pants": "#e8703a", "shoes": "#ffffff", "hair": {"style": "bob", "color": "#2a1a14"}}, ("#2a1a14", "bun", "#c86a8a"),
     bix=FR("#9a6ae0", "#9a6ae0", "#8a5ad0", "bear", "#9a6ae0", 1.12, shirt_detail="tie", shirt2="#ffd23a"),
     bixn=FR("#9a6ae0", "#9a6ae0", "#8a5ad0", "bear", "#9a6ae0", 1.12),
     bixc=FR("#9a6ae0", "#8a6a4a", "#8a5ad0", "tophat", "#4a3a2a", 1.12, shirt_detail="tie", shirt2="#ffd23a"),
     gh4=FR("#eae6e0", "#e6e0d8", "#e0dad0", "crown", "#f0ece4", .85), gh5=FR("#e0e6ec", "#dae2ea", "#d4dce6", "bunny", "#e8eef4", .9), gh6=FR("#ece4e4", "#e6dcdc", "#e0d6d6", "wizard", "#f2eaea", 1.05), gh7=FR("#e6ece4", "#e0e8dc", "#dae2d6", "bear", "#eef4ea", 1.0),
     dill=FR("#5aa83a", "#5aa83a", "#4a9830", "tophat", "#22222e", .8, .86, shirt_detail="buttons", shirt2="#2a5a1a"),
     dillf=FR("#c8dcc0", "#ccdcc6", "#c4d4bc", "tophat", "#b8bcc4", .8, .86),
     pop=FR("#ff9ac8", "#ff9ac8", "#f07ab0", "bunny", "#ff9ac8", 1.0, shirt_detail="collar", shirt2="#ffffff"),
     bot=FR("#c8ccd4", "#e8b83a", "#8a909c", "headphones", "#e8433a", .95, shirt_detail="number", shirt2="#3a3a4a"),
     pir=FR("#ff9a3a", "#2a3a6a", "#ff9a3a", "cat", "#ff9a3a", .75, .82, shirt_detail="stripes", shirt2="#ffffff"),
     gh1=FR("#e4e8ee", "#dce2ea", "#d8dee8", "star", "#e8ecf2", .9), gh2=FR("#e8e4ee", "#e2dcea", "#ded8e8", "cat", "#ece8f2", .8, .86), gh3=FR("#e4eee8", "#dceae0", "#d8e8de", "horns", "#e8f2ec", 1.0),
     cal={"skin": "#7a4a30", "shirt": "#5ac83a", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#3a4a6a", "shoes": "#ffffff", "hair": {"style": "curly", "color": "#140c08"}, "kid": True},
     con={"skin": "#e8e0d8", "shirt": "#1e2438", "shirt_detail": "buttons", "shirt2": "#e8c23a", "pants": "#1e2438", "shoes": "#0a0a10", "hair": {"style": "short", "color": "#8a8a94"}, "hat": {"type": "cap", "color": "#1e2438"}, "scale": 1.1, "fscale": 1.1},
     conk={"skin": "#f0c8a8", "shirt": "#1e2438", "shirt_detail": "buttons", "shirt2": "#e8c23a", "pants": "#1e2438", "shoes": "#0a0a10", "hair": {"style": "messy", "color": "#a8642a"}, "freckles": True, "kid": True})
RAIL = [B(0, z, 14, 0.1, 0.12, 0.02, "#8a909c") for z in (-2.2, -1.2)] + [B(x, -1.7, 0.3, 0.06, 1.6, 0, "#5a4030") for x in range(-6, 7)]
def TRN(z=-2.6, lit=1): return [B(0, z, 11, 2.5, 1.6, 0.5, "#16181f"), B(0, z, 11.2, 0.2, 1.8, 3.0, "#2a2e3a"), B(0, z + 0.82, 11, 0.12, 0.04, 1.25, "#c8a030"), *[(glow(x, z + 0.83, 0.85, 0.75, 0.04, 1.75, "#eef4ff", 1.1) if lit else B(x, z + 0.83, 0.85, 0.75, 0.04, 1.75, "#3a4050")) for x in (-4.4, -2.9, -1.4, 1.4, 2.9, 4.4)], B(0, z + 0.83, 0.95, 2.1, 0.05, 0.55, "#2a2e3a"), *[B(x, z + 0.75, 0.75, 0.75, 0.2, 0.05, "#3a3e4a") for x in (-4.5, -3.2, -1.8, 1.8, 3.2, 4.5)]]
STN = lambda *p, **k: nrue(*RAIL, *p, **k)
STT = lambda *p, **k: nrue(*TRN(), *p, **k)
CAR = lambda *p, **k: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#5a2a34", wall_texture="plaster", floor="#6a4a34", pieces=[*[glow(x, -4.1, 1.2, 1.0, 0.05, 1.5, "#dfe8f8", 0.8) for x in (-3.2, -1.1, 1.1, 3.2)], B(0, -4.05, 9, 0.1, 0.1, 1.38, "#c8a030"), *[B(x, -3.3, 1.3, 0.55, 0.8, 0, "#a83a4a") for x in (-3.0, 3.0)], *[B(x, -3.75, 1.3, 1.3, 0.2, 0.3, "#a83a4a") for x in (-3.0, 3.0)], *p], **k)
END = lambda *p, **k: dict(type="room", style="hall", furnish=False, window_x=30, wall="#f4f6fa", wall_texture="plaster", floor="#e8eaf0", pieces=[B(0, -4.35, 16, 7, 0.1, 0, "#f4f6fa"), *p], **k)
HAN = lambda *p, **k: R("home", *p, bare=True, night=True, wall="#8a90a8", window_x=-3.0, **k)
TKT = lambda *l: CL(B(0, -1.0, 2.0, 1.1, 0.05, 0.9, "#f4d890"), B(-0.86, -0.96, 0.1, 1.1, 0.02, 0.9, "#c8a040"), B(0.86, -0.96, 0.1, 1.1, 0.02, 0.9, "#c8a040"), *[TXT(t, 0, -0.95, 1.68 - 0.32 * i, 1.6, 0.26, "#8a2434" if i == 0 else "#2a2a3a") for i, t in enumerate(l)])
PIP = lambda x=0, z=0, y=0: [*cat(x, z, y, 1.1, "#4a9ae8", "#cfe6ff"), B(x + 0.42, z - 0.1, 0.5, 0.3, 0.08, y + 0.62, "#ffffff", rz=24)]
BEN = lambda *p: [B(0, -1.0, 2.2, 0.12, 0.6, 0.45, "#8a5a34"), B(0, -1.28, 2.2, 0.5, 0.1, 0.6, "#8a5a34"), B(-0.9, -1.0, 0.12, 0.45, 0.5, 0, "#5a3a24"), B(0.9, -1.0, 0.12, 0.45, 0.5, 0, "#5a3a24"), *p]
PLT = lambda n: KI(*[x for i in range(n) for x in (B(-0.66 + 0.44 * i, -1.85, 0.36, 0.05, 0.36, 0.92, "#ffffff"), B(-0.66 + 0.44 * i, -1.85, 0.22, 0.04, 0.22, 0.96, "#ff9ac8" if i == 3 else "#e8c23a"))])
LOOKS = {"STN": "NIGHT", "STT": "NIGHT", "CAR": "INDOOR_WARM", "END": "INDOOR_COOL", "HAN": "DARK", "PLT": "INDOOR_WARM", "TKT": "INDOOR_COOL"}
ZS = dict(STN=0.4, STT=0.0, CAR=-1.8, END=-1.2, HAN=-1.8)
CH = ['''
In this town, everybody's born with an imaginary ^friend. | rue() | moi@-.5 happy wave ; bix@.45 happy wave | two | hook "HIS NAME IS BIXBY." ; magic ; chime@friend
And everybody can ^see them. | rue() | pir@-.45 smug hands_hips ; bot@.45 happy wave | two | pop@see
My friend Cal's got Sir Dill. He's a pickle. He's got a lot of ^opinions. | rue() | cal@-.45 happy ; dill@.45 angry point_up | two | ding@Dill ; boing@opinions
There's a cat who's a pirate. There's a robot made of ^cereal boxes. | rue() | pir@-.45 determined ; bot@.45 smile | two | tick@pirate ; boing@cereal
And they go to school with you. They eat with you. They sit on your ^homework. | ECO() | dill proud sit | full | tick@school ; thud@homework

This is Bixby. He's ^mine. | rue() | bix happy hands_hips | full | chime@Bixby ; hearts@mine
He sleeps in the ^bathtub. He's scared of butterflies. | HAL() | bix embarrassed | up | boing@bathtub ; sting@butterflies
And he can't count past ^six. | HAL() | bix think | up | tick@count ; boing@six
"Four, five, six," he says. "And then… six ^again." | HAL() | bix proud * | cl | tick@four ; tick@five ; ding@again
He was there for my first day of school. He was there when I had the chicken ^pox. He had them too. He insisted. | LITH() | bix@.4 sad ; moi@-.45 sad | two | hearts@school ; boing@pox ; tick@insisted

But there's a ^rule. | rue()/OVERCAST | moi worried | up | thud@rule ; sting
On the night you turn ^ten, there's a train. | STT() | | at 0,1.8,-2.5 7 | bell@ten ; thud@train ; creak
It comes at midnight. Your friend gets on. And it ^leaves. | STT() | | at 0,1.9,-2.5 5 | bell@midnight ; creak@on ; thud@leaves
Nobody knows where it ^goes. | STN() | | at 0,1.4,-1.8 6 | heartbeat ; sting@goes
I'm Nora. I'm nine. And on Saturday, I turn ^ten. | rue()/OVERCAST | moi sad * | cl | tick@nine ; heartbeat@Saturday ; sting@ten
''', '''
On Tuesday, it was Cal's ^turn. | STN() | cal@-.45 sad ; dill@.45 sad | two | bell@Tuesday ; heartbeat@turn
Sir Dill had his little ^suitcase. He'd packed four hats. | STN(B(0.75, 0.6, 0.5, 0.4, 0.22, 0, "#8a3a2a")) | dill@.1 proud | full | tick@suitcase ; boing@hats
"Stand up straight," he told Cal. "Wear a scarf. Never trust a ^cucumber." | STN() | dill sad point * | cl | tick@straight ; boing@cucumber
Cal couldn't even ^talk. | STN() | cal cry | cl | heartbeat@talk
And then we heard ^it. It didn't have any lights in front. | STT() | | at 0,1.8,-2.5 7 | creak ; sting@it ; shake
All the windows were ^white. And there was nobody in them. | STT() | | at 1.4,2.0,-1.8 3.2 | heartbeat@white ; sting@nobody
The conductor got off. He's really tall. He never ^smiles. | STT() | con determined | up | thud@off ; heartbeat@smiles
"^Ticket," he said. | STT() | con determined reach * | cl | thud@Ticket
Sir Dill gave him a ticket. The conductor punched it. ^Click. | TKT("ONE WAY", "SIR DILL") | | at 0,1.4,-1.0 2.7 | tick@gave ; click@Click ; sting
And he got on. And he didn't look ^back, because he'd told Cal that he wouldn't. | STT() | dill@0,-1.2 r180 sad walk | full | heartbeat@on ; heartbeat@back

The next day, I took Cal some ^cookies. | rue() | moi@-.45 sad ; cal@.45 smile | two | chime@cookies
"I'm so sorry," I said. "Do you miss Sir ^Dill?" | rue() | moi sad * | cl | heartbeat@sorry
Cal took a cookie. "^Who?" he said. | rue() | cal smile * | cl | pop@cookie ; sting@Who
He wasn't ^joking. | rue() | moi shocked | cl | heartbeat ; sting@joking
I asked everybody. I asked the baker. I asked the mayor. "Did you have one?" "One ^what?" they said. | rue() | boulanger@-.45 confused ; maire@.45 confused | two | tick@baker ; tick@mayor ; sting@what
All the grown-ups. They'd all had one. And they'd all ^forgotten. | place()/OVERCAST | prof@-.45 smile ; papi@.45 smile | two | heartbeat@had ; thud@forgotten
"Mom?" I said. "Did you have an imaginary ^friend?" | KI() | moi worried * | cl | heartbeat@Mom
"Me? No," said my mom. "Never." And she put four plates on the ^table. | KI() | maman smile * | up | tick@No ; tick@plates
There are only three of ^us. | PLT(4) | | at 0,1.0,-1.9 3 | heartbeat ; sting@us
''', '''
I wasn't going to forget ^Bixby. No way. | HAL() | moi determined * | up | thud@Bixby
"We've got four days," I told him. "Six," said ^Bixby. | HAL() | moi@-.5 determined ; bix@.4 smile | two | tick@four ; boing@Six
Plan one. I told everybody that my birthday was in ^June. | rue() | moi smug * | cl | ding@one ; boing@June
My mom was ^there when I was born. So, no. | KI() | maman confused cross_arms | up | boing@there
Plan two. I put a coat on him, and a hat. I said that he was my ^uncle. | rue() | bixc embarrassed | full | ding@two ; boing@uncle
"What do you do for a living?" asked the ^mayor. | rue() | maire confused * | cl | tick@living
"^Bathtub," said Bixby. | rue() | bixc scared * | cl | boing@Bathtub
Plan three. We nailed the windows ^shut. We put the couch in front of the door. | HAL(B(-3.0, -4.0, 1.9, 0.18, 0.1, 1.7, "#a8784a", rz=12), B(-3.0, -4.0, 1.9, 0.18, 0.1, 2.15, "#a8784a", rz=-10)) | moi determined | full | thud@nailed ; thud@shut ; creak@couch

Saturday. Eleven fifty-nine. We were in the ^bathtub. With a flashlight. | wall("#a8d0e0", B(0, -1.6, 2.6, 0.75, 1.1, 0, "#ffffff"), B(0, -1.05, 2.7, 0.12, 0.1, 0.72, "#e8ecf0"), night=True)/DARK | moi@-.45,-1.8 scared ; bix@.45,-1.8 scared | two | bell@Saturday ; heartbeat@bathtub
"I'm not at the station," I said. "So it can't take ^you." | LIT() | moi scared * | cl | heartbeat@station ; tick@you
And then, the floor started to ^shake. | HAN() | moi scared look_around | up | thud ; shake@shake ; thud@shake
I looked out of the window. There were tracks coming up our ^street. All by themselves. | STN() | | at 0,0.9,-1.7 5 | sting@tracks ; creak@street ; tick@themselves
It stopped right in front of our ^house. | STT() | | at 0,1.8,-2.5 5.4 | creak@stopped ; thud@house ; shake@house
Three knocks. "^Ticket," said a voice. | HAN(B(0, -3.06, 1.7, 2.7, 0.1, 0, "#e8dcc0"), B(0, -3.0, 1.4, 2.5, 0.1, 0, "#6a3a2a"), B(0.52, -2.9, 0.14, 0.14, 0.12, 1.2, "#e0b040")) | | at 0,1.4,-3 3.6 | thud@Three ; thud@knocks ; thud ; sting@Ticket
I held on to Bixby's ^arm. I held it with both hands. | HAN() | moi@-.35 cry hug ; bix@.4 sad | two | heartbeat@arm ; heartbeat@hands
"It's okay," he said. "I can't count to ten. But I know what it ^is." | HAN() | bix sad * | cl | heartbeat@okay ; heartbeat@count ; hearts@is
He took off his tie, and he put it in my ^hand. | HAN() | bixn sad give | up | heartbeat@tie ; hearts@hand
And he moved the couch, really gently, and he went ^out. | STT() | bixn@0,-1.0 r180 sad walk | full | creak@couch ; heartbeat ; sting@out
''', '''
The doors ^closed. The train started to move. | STT() | | at 0,1.7,-2.2 4.4 | thud@closed ; creak@move
And I had a really good ^idea. Well, I had an idea. | nrue() | moi shocked | cl | ding@idea ; boing
I ran. I ^jumped. | STT() | moi@-.2,-0.6 determined jump | full 1.15 | thud@ran ; magic@jumped
I was on the ^train. | CAR() | moi worried look_around | full | thud ; sting@train
It wasn't empty at all. It was ^full. | CAR() | pir@-.5 sad ; bot@.5 sad | two | heartbeat@empty ; sting@full
You just can't see them from ^outside. | CAR() | pop@-.5 sad ; dillf@.45 sad | two | heartbeat@see ; tick@outside

And they were all a little bit ^see-through. | CAR() | gh2@-.45 sad sit ; gh1@.45 sad sit | two | magic@little ; sting
"Sir ^Dill!" I said. | CAR() | moi happy point * | up | ding@Dill
You could see the seat right ^through him. | CAR() | dillf sad | up | heartbeat@seat ; sting@through
"Ah, Nora," he said. "Is he wearing his ^scarf?" | CAR() | dillf sad * | cl | heartbeat@Nora ; hearts@scarf
"What's happening to ^you?" | CAR() | moi scared * | cl | heartbeat@happening
"He's forgetting me," said Sir Dill. "It goes quicker when he ^sleeps. It doesn't hurt. It's like being a drawing, and somebody's got an eraser." | CAR() | dillf sad * | cl .9 | heartbeat@forgetting ; heartbeat@sleeps ; sting@eraser
I looked for a purple ^head. | CAR() | moi worried run | up | tick@purple
He was at the back. He was counting the ^windows. "Four. Five. Six." | CAR() | bixn sad point | up | tick@Four ; tick@Five ; heartbeat@Six
"^BIXBY!" | CAR() | moi cry run * | up | shake@BIXBY ; hearts
He wasn't see-through. Not even a bit. Because I was right ^there. | CAR() | moi@-.4 love hug ; bixn@.35 happy hug | two | chime ; hearts@there

And then, somebody turned off the ^lights. | CAR()/DARK | moi@-.45 scared ; bixn@.45 scared | two | click@off ; heartbeat ; sting@lights
"You're ^real," said the conductor. | CAR()/DARK | con shocked * | cl | thud ; sting@real
"There hasn't been a real one in here since…" And he stopped. Like he'd lost the ^word. | CAR()/DARK | con confused * | cl | heartbeat@since ; heartbeat@word
"Next stop," he said. "End of the ^line." | CAR()/DARK | con determined * | cl .85 | bell@Next ; thud@line ; sting
''', '''
The end of the line is ^white. | END() | | at 0,1.6,-4 6 | chime ; heartbeat@white
There's no town. There's no sky. There's a platform, and a ^bench. | END(*BEN()) | | at 0,1.0,-1 5 | heartbeat@town ; tick@bench
And there were thousands of ^them. | END() | gh1@-1.9,-1.8 sad ; gh2@-.65,-1.4 sad ; gh3@.7,-1.7 sad ; pir@1.9,-1.5 sad ; gh4@-2.7,-3.0 sad ; gh5@-1.2,-3.1 sad ; gh6@0.1,-3.2 sad ; gh7@1.4,-3.1 sad ; bot@2.7,-3.0 sad | at 0,1.4,-2 6 | sting@thousands ; heartbeat@them
Dragons. Astronauts. A sock with a ^crown. | END() | gh3@-.45 sad ; bot@.45 sad | two | tick@Dragons ; tick@Astronauts ; boing@crown
They weren't doing ^anything. They were all looking the same way. Down the tracks. | END() | gh1@-.6 r180 neutral ; gh3@.5 r180 neutral | two | heartbeat@doing ; heartbeat@tracks
"They're looking at the ^town," said Sir Dill. "In case somebody remembers." | END() | dillf sad * | up | heartbeat@town ; hearts@remembers
"And if nobody ^does?" | END() | moi worried * | cl | heartbeat
He looked at his hands. "Most of us take about a ^week." | END() | dillf sad * | cl | heartbeat@hands ; sting@week

But one of them wasn't ^white. She was pink. She was as pink as bubble gum. | END() | pop happy | full | ding@pink ; chime@gum
She was a rabbit. She was setting a little ^table. | END(B(0, -1.6, 1.8, 0.08, 0.9, 0.85, "#c89a5a"), *[B(x, -1.6, 0.1, 0.85, 0.1, 0, "#8a5a34") for x in (-0.8, 0.8)], *[B(-0.6 + 0.4 * i, -1.5, 0.32, 0.05, 0.32, 0.93, "#ffffff") for i in range(4)]) | pop@0,-2.5 smile | up | tick@rabbit ; tick@table
"I'm ^Poppy," she said. "I've been here for thirty-one years." | END() | pop happy * | cl | chime@Poppy ; sting@years
"Thirty-one ^years? How come you're not fading?" | END() | moi shocked * | cl | boing@years ; tick@fading
"I don't know. Every night, at dinner time, I feel ^warm." She put out the last plate. "Like somebody's saving me a seat." | END() | pop love * | cl | heartbeat@dinner ; hearts@warm ; hearts@seat
Four plates. She'd put out four ^plates. | PLT(4) | | at 0,1.0,-1.9 2.6 | tick ; tick@Four ; sting@plates
"Does she still put ^salt in her hot chocolate?" asked Poppy. | END() | pop happy * | cl | boing@salt
My mom puts salt in her hot chocolate. She says that she doesn't know ^why. | KI(B(0, -1.8, 0.24, 0.28, 0.24, 0.94, "#e8433a")) | maman confused shrug | up | heartbeat@chocolate ; sting@why
"Yes," I said. "She ^does." | END() | moi cry * | cl .85 | heartbeat ; hearts@does
''', '''
I found the conductor in his ^office. | CAR()/DARK | con sad | up | creak@office
There were drawers. There were drawers up to the ^ceiling. | CAVE(*[B(-2.4 + 0.8 * i, -3.0, 0.74, 0.44, 0.3, 0.1 + 0.5 * j, "#7a5234") for i in range(7) for j in range(6)], *[B(-2.4 + 0.8 * i, -2.83, 0.16, 0.08, 0.06, 0.3 + 0.5 * j, "#e8c23a") for i in range(7) for j in range(6)]) | | at 0,1.5,-3 4.4 | tick@drawers ; sting@ceiling
And in the drawers, there were ^tickets. All of them. Every kid in town. | TKT("TICKET 4412", "SIR DILL", "KID: CAL") | | at 0,1.4,-1.0 2.7 | click@tickets ; heartbeat@kid
"It's not a ^ticket," I said. "Is it?" | CAR()/DARK | moi determined * | cl | thud@ticket
"No," said the conductor. "It's what they ^remember. I punch it, and by breakfast, they don't feel a thing." | CAR()/DARK | con neutral * | cl | heartbeat@remember ; click@punch ; sting@breakfast
"That's ^horrible!" | CAR()/DARK | moi angry * | cl | thud@horrible
"It's ^kind," he said. And he really meant it. "Have you ever seen a kid cry on a platform? I fixed that." | CAR()/DARK | con worried * | cl | heartbeat@kind ; heartbeat@platform ; tick@fixed

He took off his cap. And without the cap, he wasn't that ^tall. | CAR()/DARK | conk sad | full | tick@cap ; sting@tall
He was a ^kid. | CAR()/DARK | conk sad | cl | heartbeat ; sting@kid
"I was the first one," he said. "I had a friend. And I turned ten. And it hurt so much, that I built a ^train." | CAR()/DARK | conk sad * | cl .9 | heartbeat@friend ; heartbeat@hurt ; creak@train
He's been ten for a hundred ^years. | CAR()/DARK | moi shocked | cl | heartbeat ; sting@years
"Who was it?" I asked. "Your ^friend?" | CAR()/DARK | moi sad * | cl | heartbeat@friend
He opened his mouth. And he ^closed it. | CAR()/DARK | conk confused | cl | heartbeat@opened ; heartbeat@closed
"I don't know," said the conductor. "Mine was the first ^ticket." | CAR()/DARK | conk cry * | cl .8 | heartbeat@know ; sting@ticket

And the clock on the wall said ten to ^six. | CL(B(0, -1.0, 1.5, 1.5, 0.1, 0.7, "#f8f4e8"), B(0, -0.93, 0.07, 0.5, 0.03, 0.95, "#1a1a24"), B(-0.2, -0.93, 0.07, 0.62, 0.03, 1.3, "#1a1a24", rz=55), B(0, -0.92, 0.14, 0.14, 0.05, 1.38, "#c8283a")) | | at 0,1.45,-1 2.6 | tick@clock ; tick ; tick@six
"You have to go," he said. "If you're still here when the sun comes up, you'll be ten ^forever. Like me." | CAR()/DARK | conk scared * | cl | thud@go ; heartbeat@sun ; sting@forever
''', '''
I should've ^run. Bixby was already pulling my sleeve. | CAR()/DARK | bixn@.4 scared ; moi@-.4 determined | two | tick@run ; heartbeat@sleeve
But I went to the drawers. I went all the way down, to the very first ^one. | CAVE(*[B(-2.4 + 0.8 * i, -3.0, 0.74, 0.44, 0.3, 0.1 + 0.5 * j, "#7a5234") for i in range(7) for j in range(6)], *[B(-2.4 + 0.8 * i, -2.83, 0.16, 0.08, 0.06, 0.3 + 0.5 * j, "#e8c23a") for i in range(7) for j in range(6)]) | moi@0,-1.8 r180 determined reach | full | creak@drawers ; tick@first
Ticket number ^one. | TKT("TICKET 1", "...") | | at 0,1.4,-1.0 2.5 | sting ; heartbeat@one
"It's ^dusty," I said. "It says… Pip." | TKT("TICKET 1", "PIP") | | at 0,1.4,-1.0 2.3 | tick@dusty ; chime@Pip
"^Pip," said the conductor. Like it was a word in another language. | CAR()/DARK | conk confused * | cl | heartbeat@Pip ; tick@language
"A dog," I read. "Blue. One ^wing. He flies in circles." | CAR()/DARK | moi amazed * | cl | tick@dog ; ding@Blue ; boing@circles
And the conductor put his hand on his ^chest, like something had just kicked him. | CAR()/DARK | conk shocked | cl .85 | thud@chest ; heartbeat ; heartbeat

He ran out on the platform. He ran past the dragons. He ran past the ^astronauts. | END() | conk worried run | full | thud@ran ; tick@dragons ; tick@astronauts
There's one bench, at the end of the ^line. | END(*BEN(*PIP(0, -0.85, 0.5))) | | at 0,1.0,-1 4.6 | heartbeat@bench ; sting@line
And there's always been a dog on it. A little blue one. Nobody ever knew whose he ^was. | END(*BEN(*PIP(0, -0.85, 0.5))) | | at 0,1.0,-1 2.8 | chime@blue ; heartbeat@Nobody ; hearts@was
He'd been sitting there for a hundred years. Ten feet from the ^train. Every single day, the conductor had walked right past him. | END(*BEN(*PIP(0, -0.85, 0.5))) | | at 0,1.1,-0.9 2.1 | heartbeat@hundred ; heartbeat@train ; sting@past
"^Pip?" | END() | conk cry * | cl | heartbeat ; hearts@Pip
And the tail went. Just ^once. Like he wasn't sure he was allowed. | END(*BEN(*PIP(0, -0.85, 0.5))) | | at 0,1.0,-0.9 2.4 | tick@tail ; boing@once ; hearts@allowed
The conductor sat down on the ground, and he cried for a hundred ^years. All at once. | END(*PIP(0.55, -1.0)) | conk@-.2 cry sit | full | heartbeat@ground ; hearts@years ; hearts@once
"It ^hurts," he said. "It hurts. It hurts so much." | END() | conk cry * | cl .85 | heartbeat@hurts ; heartbeat@much
"I know," I said. "That's where he ^was." | END() | moi cry * | cl .85 | heartbeat@know ; hearts@was
''', '''
The conductor stood up. He wiped his ^nose on his sleeve. | END(*PIP(0.6, -1.0)) | conk@-.15 determined | full | boing@nose ; thud@stood
"All ^aboard!" he yelled. "Everybody! We're going back!" | END() | conk happy point_up * | up | bell@aboard ; confetti@Everybody ; shake@back
He opened every single drawer. And he opened the ^windows. | CAR() | conk@-.45 happy cheer ; bixn@.45 happy cheer | two | creak@drawer ; magic@windows

It was six o'clock in the morning. And in town, it started to ^snow. But it was tickets. | nplace(*[B(-2.4 + 0.6 * i, -0.6 + 0.35 * (i % 4), 0.3, 0.15, 0.03, 0.8 + 0.55 * (i % 5), "#f4d890", rz=17 * i) for i in range(9)])/MORNING | | at 0,1.8,-0.6 5 | bell@six ; snow@snow ; magic@tickets
The mayor dropped his ^spoon. "Captain SOCKS!" he screamed. | KI() | maire shocked * | cl | click@spoon ; boing@SOCKS
The baker sat down on the floor of his ^bakery. "He had a cape," he said. "He had a little cape." | SHOP() | boulanger cry * | cl | thud@floor ; hearts@cape
And Cal ran out in the street in his ^pajamas. He was wearing a scarf. | rue()/MORNING | cal cry run | full | thud@ran ; hearts@scarf
And there was the train. The windows weren't ^white anymore. | rue(*TRN())/MORNING | dill@-1.4,-0.9 happy cheer ; pir@0,-0.9 happy cheer ; bot@1.4,-0.9 happy wave | at 0,1.6,-1.6 5.6 | bell@train ; confetti@anymore
My mom was in her bathrobe. She was looking at the train like you look at a word on the tip of your ^tongue. | rue()/MORNING | maman worried | up | heartbeat@bathrobe ; heartbeat@tongue
Poppy got off. She had a plate in her ^hand. | rue()/MORNING | pop smile hold | up | tick@off ; heartbeat@hand
"You saved my seat," said ^Poppy. | rue()/MORNING | pop cry * | cl | hearts@seat
"I didn't know that it was ^yours," said my mom. And she was nine years old, for about an hour. | rue()/MORNING | maman@-.4 cry hug ; pop@.4 love hug | two | heartbeat@know ; hearts@yours ; hearts@hour

There's a new rule ^now. When you turn ten, you still go to the station. And it still hurts. | STT() | moi@-.45 sad ; bix@.45 sad | two | thud@rule ; heartbeat@station ; heartbeat@hurts
But the train comes back. Every ^Sunday. | rue(*TRN())/DAY_SUN | bix@0,-0.6 happy wave | full 1.1 | bell@Sunday ; confetti@back
The conductor's eleven. He's ^thrilled. He lost a tooth. | rue(*PIP(0.6, 0.3)) | conk@-.1 laugh | full | ding@eleven ; boing@tooth
And yesterday, Bixby sat me down. He was very serious. "^Listen," he said. | HAL() | bix determined * | cl | tick@serious ; chime@Listen
"Six. Seven. Eight. Nine. ^Ten." | HAL() | bix proud * | cl .9 | ding@Six ; ding@Seven ; ding@Eight ; ding@Nine ; confetti@Ten
He'd been practicing all ^week. On the train. | HAL() | moi cry | cl .85 | heartbeat@practicing ; hearts@week

Everybody got picked up. ^Almost everybody. | END(*BEN()) | | at 0,1.1,-1 5 | chime ; heartbeat@Almost
There's one friend left, on the bench. He isn't from our ^town. He says that he's waiting for you. | END(*BEN()) | gh1@0,-0.95 y.35 smile sit | at 0,1.3,-1 3.4 | heartbeat@one ; sting@town ; hearts@you
Subscribe. And tell me: what was his ^name? | END(*BEN()) | gh1@0,-0.95 y.35 happy wave | at 0,1.45,-1 3.6 | "WHAT WAS HIS NAME?"@what ; hearts@name ; heartbeat
''']
CAVE = lambda *p, **k: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#4a3a3a", wall_texture="plaster", floor="#5a4234", pieces=list(p), **k); ZS["CAVE"] = -1.6; LOOKS["CAVE"] = "INDOOR_COOL"
run = chapters("train", CH, "In this town, imaginary friends leave when you turn ten 🚂 | Full Story")
