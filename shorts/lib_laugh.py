import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#f4c8a0", "shirt": "#ffd23a", "shirt_detail": "stripes", "shirt2": "#3a3a4a", "pants": "#3a5ac8", "shoes": "#e8433a", "hair": {"style": "spiky", "color": "#4a2a14"}, "freckles": True}, ("#4a2a14", "bun", "#5ab08a"),
     bea={"skin": "#8a5838", "shirt": "#ff7ab8", "shirt_detail": "heart", "shirt2": "#ffffff", "pants": "#4a3a7a", "shoes": "#ffffff", "hair": {"style": "pigtails", "color": "#1a0e08"}, "kid": True},
     otto={"skin": "#eec0a0", "shirt": "#5a5a64", "shirt_detail": "buttons", "shirt2": "#8a8a94", "pants": "#3a3a44", "shoes": "#1a1a20", "hair": {"style": "sidepart", "color": "#d8d8dc"}, "glasses": True},
     ottok={"skin": "#f4c8a0", "shirt": "#7a7a84", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#4a4a54", "shoes": "#1a1a20", "hair": {"style": "sidepart", "color": "#6a4a2a"}, "kid": True, "scale": .74, "fscale": .82},
     barn={"skin": "#f0c4a0", "shirt": "#c8283a", "shirt_detail": "tie", "shirt2": "#ffd23a", "pants": "#1a1a24", "shoes": "#0a0a10", "hair": {"style": "sidepart", "color": "#3a2010"}, "mustache": True, "hat": {"type": "tophat", "color": "#1a1a24"}},
     butt={"skin": "#f0d0b8", "shirt": "#7a8a9a", "shirt_detail": "tie", "shirt2": "#3a4a5a", "pants": "#4a4a54", "shoes": "#e8433a", "hair": {"style": "curly", "color": "#e8602a"}, "glasses": True})
CAST["otth"] = dict(CAST["otto"], hat={"type": "tophat", "color": "#1a1a24"})
HAL = lambda *p, **k: R("home", *p, bare=True, wall="#b8a88a", window_x=-3.0, **k)
HOLE = lambda z=-1.6, s=1.0: [B(0, z, 3.6 * s, 0.03, 1.9 * s, 0.01, "#050508"), *[B(x * s, z + dz * s, 0.5 * s, h, 0.4 * s, 0, "#8a8078", rz=r) for x, dz, h, r in ((-1.8, 0.2, 0.3, 8), (-1.5, -0.8, 0.44, -10), (-0.5, -1.0, 0.34, 6), (0.6, -1.0, 0.5, -6), (1.6, -0.8, 0.36, 10), (1.85, 0.1, 0.28, -8))]]
STG = lambda *p, **k: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#5a2030", wall_texture="plaster", floor="#7a5234", pieces=[B(-3.0, -3.6, 1.7, 4.2, 0.5, 0, "#a81e30"), B(3.0, -3.6, 1.7, 4.2, 0.5, 0, "#a81e30"), B(0, -3.6, 8, 0.6, 0.55, 3.5, "#c8283a"), B(0, -3.55, 8, 0.1, 0.6, 3.42, "#e8b83a"), *p], **k)
def MO(y=0.0, mouth="o", z=-4.2, c="#2a3a6a"):
    m = {"o": [B(0, z + 1.12, 0.7, 0.55, 0.06, y + 0.55, "#0a0a14")], "-": [B(0, z + 1.12, 1.2, 0.1, 0.06, y + 0.8, "#0a0a14")],
         "h": [B(0, z + 1.12, 2.2, 0.75, 0.06, y + 0.35, "#0a0a14"), B(0, z + 1.16, 1.9, 0.2, 0.06, y + 0.9, "#ffffff"), B(0, z + 1.16, 1.1, 0.22, 0.06, y + 0.37, "#ff6a8a")]}[mouth]
    return [B(0, z, 4.6, 2.9, 2.2, y, c), B(0, z, 3.8, 0.5, 1.9, y + 2.9, c), B(-1.5, z, 0.5, 0.6, 0.5, y + 3.3, "#1e2a50", rz=14), B(1.5, z, 0.5, 0.6, 0.5, y + 3.3, "#1e2a50", rz=-14),
            *[B(k * 0.95, z + 1.1, 0.95, 0.95, 0.06, y + 1.6, "#fff8d8") for k in (-1, 1)], *[B(k * 0.88, z + 1.15, 0.42, 0.5, 0.06, y + 1.78, "#14141c") for k in (-1, 1)], *m]
SEAT = [B(x, z, 0.75, h, 0.2, 0, "#8a2434") for z, h in ((-1.4, 0.9), (-2.2, 1.05)) for x in (-2.7, -1.8, -0.9, 0, 0.9, 1.8, 2.7)]
CAVE = lambda *p, **k: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#3a3444", wall_texture="plaster", floor="#4a3a34", pieces=list(p), **k)
THEA = lambda m="-", *p: CAVE(*MO(0, m), *p)
NOTE = lambda *l: paper(list(l), w=1.8)
HATT = lambda *p: CL(B(0, -1.0, 2.2, 0.1, 1.2, 0.72, "#8a5a34"), B(0, -1.0, 1.3, 0.08, 1.0, 0.82, "#1a1a24"), B(0, -1.0, 0.8, 0.75, 0.7, 0.88, "#22222e"), B(0, -1.0, 0.83, 0.16, 0.73, 0.95, "#c8283a"), *p)
LOOKS = {"HAL": "INDOOR_WARM", "STG": "INDOOR_WARM", "CAVE": "DARK", "THEA": "INDOOR_COOL", "HATT": "INDOOR_COOL"}
ZS = dict(HAL=-1.8, STG=-1.8, CAVE=-1.6, THEA=-1.6)
CH = ['''
In this town, nobody's allowed to ^laugh. | rue() | moi scared * | up | hook "DON'T LAUGH." ; sting@laugh
Not a chuckle. Not a giggle. You can smile, but only on one ^side. | rue() | prof smug | cl | tick@chuckle ; tick@giggle ; boing@side
On Monday, the mayor slipped on a banana ^peel. | place(B(0.5, 0.4, 0.4, 0.08, 0.16, 0, "#ffd83a", rz=12), B(0.7, 0.4, 0.3, 0.08, 0.14, 0, "#ffd83a", rz=-16)) | maire shocked dangle | full | boing@slipped ; thud@peel
He went up. He did a full turn. He landed in a wedding ^cake. | place(*cake(0, 0.55, 0.0, 1.3, 0)) | maire@0,0 shocked sit | full | boing@up ; magic@turn ; thud@cake
Forty people saw it. Nobody made a ^sound. | place() | boulanger@-.5 worried ; mamie@.5 worried | two | tick@Forty ; heartbeat@sound
Three of them had to go to the ^hospital. | rue() | papi embarrassed | cl | ding@Three ; boing@hospital

Because if you laugh, the ground ^shakes. | rue() | lea scared look_around | up | thud@ground ; shake@shakes ; sting
A giggle, and your cups ^rattle. | KI(B(-0.4, -1.8, 0.2, 0.24, 0.2, 0.94, "#ffffff"), B(0, -1.8, 0.2, 0.24, 0.2, 0.94, "#5ab0ff"), B(0.4, -1.8, 0.2, 0.24, 0.2, 0.94, "#ff8a8a")) | | at 0,1.1,-1.8 2.6 | tick@giggle ; click@cups ; shake@rattle
A real laugh, a big one from the belly? You lose a ^street. | rue(*HOLE(-1.2)) | | at 0,0.8,-1.2 5.4 | thud@belly ; shake@lose ; thud@street
In nineteen twenty-six, somebody told a joke, and the theater fell into the ^ground. The whole theater. | rue(*HOLE(-1.6, 1.3), B(0, -1.8, 1.8, 0.5, 0.12, 0.25, "#c8283a", rz=14), TXT("THEATER", 0, -1.72, 0.5, 1.5, 0.3, "#ffe08a")) | | at 0,0.8,-1.6 5 | bell@joke ; thud@fell ; shake@ground
So now, there's a ^siren. | rue() | maire worried point_up | up | bell@siren ; bell
Tickling is a crime. And Mister Buttons, the clown? He does people's ^taxes. | rue() | butt sad | up | tick@crime ; boing@taxes

I'm Gil. I'm ten. And I've got a ^condition. | rue() | moi embarrassed | up | chime@Gil ; sting@condition
I'm ^funny. | rue() | moi embarrassed shrug | cl | heartbeat ; boing@funny
I don't do it on ^purpose. | ECO() | moi worried * | cl | tick@purpose
''', '''
At school, I sit in the ^hallway. It's safer. | HAL() | moi sad sit | full | tick@hallway
We've got a class for it. It's called Straight ^Face. My teacher shows us a duck in a hat, and we've got to look at it for an hour. | ECO() | prof neutral point_up * | up | ding@Straight ; boing@duck ; tick@hour
And then there's ^Bea. | ECO() | bea happy wave | up | chime@Bea
Bea's my best friend. She laughs at ^everything. She laughed at a spoon. | ECO() | bea laugh | cl | hearts@friend ; boing@spoon
So she's always got a pillow. She laughs in the ^pillow. | ECO(B(0, -1.75, 0.56, 0.4, 0.16, 0.85, "#ffffff")) | bea@0,-2.3 happy hold | up | pop@pillow ; click

On Tuesday, it was peas for ^lunch. | KI() | moi bored | up | bell@Tuesday ; tick@lunch
I sneezed. And a pea came out of my ^nose. | KI() | moi shocked | cl | pop@sneezed ; ding@nose
It landed on the principal. On his head. It ^stayed there. | rue(B(0, 0.28, 0.12, 0.12, 0.12, 2.18, "#5ac83a")) | papa bored | cl 1.25 | pop@landed ; boing@stayed
He didn't know. He gave a whole speech. About ^dignity. | rue(B(0, 0.28, 0.12, 0.12, 0.12, 2.18, "#5ac83a")) | papa determined point_up * | up | tick@speech ; boing@dignity
I looked at Bea. Bea looked at me. She'd left her pillow in ^math. | ECO() | bea scared | cl | heartbeat@looked ; sting@math
She held it. Her whole face was shaking. A tear came ^out. | ECO() | bea embarrassed | cl .85 | heartbeat@held ; heartbeat@face ; tick@tear
And then, she ^snorted. | ECO() | bea laugh | cl .75 | pop@snorted ; boing ; shake@snorted

The cups shook. The windows shook. And the whole gym went down into the ^ground, like an elevator. | rue(*HOLE(-1.4, 1.2)) | | at 0,0.9,-1.4 5.4 | click@cups ; thud@windows ; shake@gym ; thud@ground
Nobody was in it. There was just a big, black ^hole. | rue(*HOLE(-1.2, 1.2)) | | at 0,0.6,-1.2 4.2 | tick@Nobody ; heartbeat@hole
And we all stood there. And it was very, very ^quiet. | rue() | moi@-.45 scared ; bea@.45 scared | two | heartbeat@stood ; heartbeat@quiet
And from the bottom of the hole, somebody ^talked. | rue(*HOLE(-1.0, 1.3)) | | at 0,0.5,-1.0 3 | heartbeat@bottom ; sting@talked
"^And then?" | VIDE(*eyes(0, -3.4, 1.3, "#fff0b0", 2.6)) | | at 0,1.4,-3.4 4.4 | thud@then ; shake@then ; sting
''', '''
They gave me ^tape. For my mouth. | rue(B(0, 0.36, 0.42, 0.16, 0.03, 1.27, "#c8c8d0")) | moi sad | cl | click@tape
The mayor signed the paper. "This boy is not to say anything, to anybody, until he's ^boring." | rue() | maire determined point * | up | tick@signed ; thud@boring
And that night, the whole town heard ^it. | nrue() | lea@-.5 scared ; papi@.5 scared | two | bell ; heartbeat@it
"And then?" Every ^hour. "And then?" | nrue(*HOLE(-1.2, 1.2)) | | at 0,0.6,-1.2 4.4 | thud ; shake ; bell@hour ; sting
It wasn't angry. That was the worst part. It was ^polite. | LIT() | moi scared | up | heartbeat@angry ; boing@polite

"On Friday, we fill the hole with ^concrete," said the mayor. "All of it. To the top." | place() | maire determined * | up | bell@Friday ; thud@concrete
Everybody ^clapped. On one side. | place() | boulanger@-.5 smug ; prof@.5 smug | two | click@clapped ; boing@side
But my grandpa didn't ^clap. | rue() | otto worried | up | tick ; heartbeat@clap
My grandpa's name is Otto. He's the most serious man in ^town. He irons his socks. | HAL() | otto bored cross_arms | up | tick@serious ; boing@socks
I've never seen him smile. Not even on one ^side. | HAL() | otto bored | cl | tick@smile ; heartbeat@side
And when that voice said "And then?", all the color went out of his ^face. | HAL() | otto shocked | cl .85 | thud@voice ; sting@face
"It's still ^waiting," he said. | HAL() | otto scared * | cl .8 | heartbeat ; sting@waiting
I pulled off my tape. "What's still waiting? Waiting for ^what?" | HAL() | moi shocked * | cl | pop@tape ; heartbeat@what
Grandpa looked up at the ^ceiling. At the door to the attic. | HAL() | otto sad | up | creak@ceiling ; heartbeat@attic
"The ^end," he said. | HAL() | otto sad * | cl .8 | thud@end ; heartbeat
''', '''
There was a ^trunk in the attic. With gold letters on it. | CAVE(B(0, -2.6, 2.0, 1.0, 1.0, 0, "#6a2434"), B(0, -2.6, 2.06, 0.26, 1.06, 0.95, "#8a3444"), B(0, -2.06, 0.3, 0.3, 0.06, 0.8, "#e8b83a"), TXT("BARNABY", 0, -2.05, 0.45, 1.5, 0.3, "#ffd23a")) | | at 0,0.9,-2.4 3.4 | creak@trunk ; chime@gold
"The Great ^Barnaby. The funniest man alive." | paper(["THE GREAT", "BARNABY", "FUNNIEST", "MAN ALIVE"], w=2.0, first="#c8283a") | | at 0,1.4,-1.0 2.7 | chime@Great ; magic@funniest
"He was my ^dad," said Grandpa. | HAL() | otto sad * | cl | heartbeat@dad
On my grandpa's face, that was the ^weirdest sentence I'd ever heard. | HAL() | moi shocked | cl | boing@weirdest

"That night, in twenty-six, he was trying out a new ^joke," he said. "His best one. He'd worked on it for a year." | STG() | barn happy hands_hips | full | chime@night ; ding@joke
"And something was ^listening. Under the floor." | STG() | barn confused look_around | up | heartbeat@listening ; sting@floor
"It'd been alone down there since the beginning of the ^world. Nobody'd ever told it a joke." | CAVE(*eyes(0, -3.4, 1.3, "#fff0b0", 2.6)) | | at 0,1.4,-3.4 5 | heartbeat@alone ; heartbeat@joke
"It ^laughed. Just once. At the first half." | STG() | barn shocked | cl | boing@laughed ; shake@laughed ; thud@half
"And that's what brought the theater ^down." | CAVE(B(-1.2, -2.6, 0.8, 0.5, 0.6, 0, "#8a2434", rz=18), B(0.9, -2.4, 1.6, 0.2, 0.3, 0.3, "#c8283a", rz=-14), B(0, -3, 2.6, 0.3, 0.4, 1.0, "#6a5a4a", rz=22)) | | at 0,1.0,-2.6 4.6 | thud@brought ; shake@down
Everybody got out. My great-grandpa too. He ^ran. Right in the middle of the joke. | nrue() | barn scared run | full | thud@out ; thud@ran
And he never told anybody the ^ending. | nrue() | barn sad | up | heartbeat ; sting@ending

"So it isn't angry when we ^laugh," I said. | HAL() | moi amazed * | cl | heartbeat@angry ; ding@laugh
"No. It hears somebody laughing, and it ^wakes up." Grandpa took off his glasses. "It thinks that the show's back on." | HAL() | otto cry * | cl | heartbeat@hears ; heartbeat@wakes ; hearts
A hundred ^years. It had been waiting for the end of a joke for a hundred years. | CAVE(*eyes(0, -3.4, 1.3, "#fff0b0", 2.6)) | | at 0,1.4,-3.4 3.8 | heartbeat@years ; sting@joke
I can't even wait for ^toast. | HAL() | moi worried * | cl | boing@toast

There was a notebook in the trunk. And on the last page, there it ^was. | CAVE() | moi amazed hold h=book | up | tick@notebook ; ding@was
"The One About the ^Duck. Ending: see hat." | NOTE("THE DUCK JOKE", "ENDING:", "SEE HAT") | | at 0,1.4,-1.0 2.5 | chime@Duck ; sting@hat
"Where's the ^hat?" I asked. | CAVE() | moi confused * | cl | tick@hat
Grandpa pointed at the ^floor. | CAVE() | otto worried point | up | thud@floor ; sting
''', '''
It was Thursday night. The concrete was coming at ^six. | nplace(hour=9, minute=0) | | HORL | bell@Thursday ; thud@six
"This is the dumbest thing we've ever done," said Bea. She'd brought two ^pillows. | nrue() | bea worried hold * | up | boing@dumbest ; pop@pillows
We took a rope. And we went down the ^hole. | nrue(*HOLE(-1.2, 1.2), B(0.2, -1.2, 0.07, 3.4, 0.07, 0, "#d8b878")) | moi@-.6,0.2 determined ; bea@.75,0.2 scared | full 1.15 | creak@rope ; thud@hole
It was really dark, and it smelled like ^popcorn. Very, very old popcorn. | CAVE() | moi@-.45 scared look_around ; bea@.45 scared look_around | two | heartbeat@dark ; boing@popcorn
And then, there was red ^velvet. | CAVE(*SEAT) | | at 0,1.0,-1.8 4.4 | chime@velvet
It was the theater. All of it. The seats, the curtain, the ^lights. A hundred years of dust, and nothing was broken. | STG() | moi@-.45 amazed ; bea@.45 amazed | two | magic@theater ; chime@lights ; dust@dust
Somebody had ^cleaned it. | STG() | bea confused look_around | cl | tick ; sting@cleaned
There was one bulb left on the stage. I stepped into the ^light. | STG(glow(0, -2.6, 0.2, 0.26, 0.2, 2.6, "#fff0b0", 1.6)) | moi worried walk | full | thud@bulb ; click@light

And in the dark, the front ^row leaned forward. | THEA("-") | | at 0,1.6,-4 6.4 | creak@row ; sting@forward ; shake@forward
It wasn't a ^row. | THEA("-") | | at 0,1.3,-3.4 5.3 | heartbeat ; sting@row
It was as big as a house. It had its hands on its ^knees. It was sitting very, very straight. Like you do when you want them to pick you. | THEA("-") | | at 0,1.3,-3.4 4.8 | thud@big ; heartbeat@knees ; hearts@pick
"And ^then?" it said. | THEA("o") | | at 0,1.3,-3.2 3.9 | thud@then ; shake@then
Bea put both pillows on her ^face. | CAVE(B(0, -0.92, 0.56, 0.4, 0.16, 1.28, "#ffffff")) | bea@0,-1.3 scared | cl | pop@pillows ; boing@face
And I looked at it, and I saw that it had a ^ticket. It was holding it in two fingers. So it wouldn't get crumpled. | CL(B(0, -1.0, 1.8, 0.85, 0.04, 1.0, "#f4d890"), TXT("ADMIT ONE", 0, -0.96, 1.55, 1.5, 0.3, "#8a2434"), TXT("1926", 0, -0.96, 1.2, 0.9, 0.26, "#8a2434")) | | at 0,1.4,-1.0 2.4 | heartbeat@looked ; ding@ticket ; hearts@crumpled
It had ^paid. | THEA("-") | | at 0,1.3,-3.2 3.9 | heartbeat ; hearts@paid
''', '''
"Good ^evening," I said. My voice went up at the end. | STG() | moi scared * | up | chime@evening ; boing@voice
"Good evening!" it said. The ceiling ^moved. | THEA("h") | | at 0,1.3,-3.4 5.0 | thud@Good ; shake@moved ; dust@moved
"So. There's this duck," I said. "And he walks into a ^bakery." | STG() | moi worried * | cl | tick@duck ; ding@bakery
"Yes," it whispered. "I ^know. I know this part." | THEA("-") | | at 0,1.3,-3.4 4.1 | heartbeat@whispered ; hearts@know
"He orders a hundred cakes. And the baker says, wow, a hundred cakes! How are you going to ^pay for that?" | STG() | moi determined point * | up | tick@hundred ; ding@pay
It put its hands over its mouth. This was as far as it had ever ^gotten. | THEA("o") | | at 0,1.3,-3.4 4.1 | heartbeat@hands ; heartbeat@gotten
"And the duck ^says…" | STG() | moi scared * | cl | heartbeat@duck ; sting@says
I didn't know what the duck ^says. | STG() | moi scared | cl .8 | heartbeat ; boing@says

Bea was looking for the hat. Under the stage. Behind the ^curtain. | STG() | bea worried run | full | thud@hat ; tick@stage ; tick@curtain
"He says, I left my wallet at ^home?" I tried. | STG() | moi embarrassed * | cl | boing@home
"No," it said, really ^kindly. "I've thought about that one. In nineteen fifty-three." | THEA("-") | | at 0,1.3,-3.4 4.1 | tick@No ; hearts@kindly ; boing
"He says, ^quack?" | STG() | moi embarrassed shrug * | cl | boing@quack
"Every ^Tuesday, I think of quack," it said. "It isn't quack." | THEA("-") | | at 0,1.3,-3.4 3.9 | heartbeat@Tuesday ; boing@quack
"Got it!" yelled Bea. She had the ^hat! | STG() | bea happy hold | up | ding@Got ; chime@hat
There was a little paper inside. She opened ^it. | HATT(B(0.35, -0.5, 0.5, 0.03, 0.34, 0.84, "#f8f4e0")) | | at 0,1.1,-0.9 2.9 | tick@paper ; heartbeat@it
Mice had eaten ^it. | paper(["AND THE", "DUCK SAYS:"], w=1.6) | | at 0,1.4,-1.0 2.6 | pop@Mice ; sting@it
And above us, I heard the ^trucks. | STG() | moi@-.45 scared ; bea@.45 scared | two | thud@trucks ; shake@trucks ; creak
They were ^early. | nrue(B(0, -1.6, 3.2, 1.3, 1.4, 0.4, "#e8b83a"), B(-0.5, -1.6, 1.8, 1.2, 1.3, 1.6, "#c8ccd4", rz=12), *[B(x, -0.85, 0.6, 0.6, 0.15, 0, "#1a1a20") for x in (-1, 1)]) | | at 0,1.4,-1.6 5 | thud ; bell@early ; sting
''', '''
The first concrete came through the ^roof. It landed on seat fourteen. | STG(B(1.2, -2.4, 0.9, 0.4, 0.8, 0, "#a8a8b0"), B(1.2, -2.4, 0.5, 2.6, 0.4, 0.4, "#b8b8c0")) | moi@-.3 scared | full 1.1 | thud@concrete ; shake@roof ; thud@fourteen
It didn't even look up. "And then?" it said. "And the duck ^says?" | THEA("o") | | at 0,1.3,-3.4 4.3 | heartbeat@look ; thud@then ; heartbeat@says
"I don't ^know," I said. "I'm sorry. I don't know the end." | STG() | moi cry * | cl | heartbeat@know ; heartbeat@end
I've never seen anything so big look so ^small. | THEA("-") | | at 0,1.6,-3.8 6.4 | heartbeat@big ; heartbeat@small
"^I do," said somebody. | STG() | moi@-.45 shocked look_around ; bea@.45 shocked look_around | two | sting ; thud@somebody
It was my grandpa. He'd come down the rope. In his ironed ^socks. | STG() | otto determined walk | full | thud@grandpa ; creak@rope ; boing@socks

He walked up to the light. He was holding his hat, really ^tight. | STG() | otto worried hold | up | tick@light ; heartbeat@tight
"I was seven," he said. "My dad came into my room. And he told me the whole joke. With the ^ending." | LITH() | barn@.4 smile ; ottok@-.45 bored | two | heartbeat@seven ; chime@ending
"I was the only person he ever told. He was so ^nervous." | LITH() | barn worried | cl | heartbeat@only ; heartbeat@nervous
"And I didn't ^laugh." | LITH() | ottok bored | cl | thud ; sting@laugh
"It was the rule. I was trying to be ^good. I made my straight face. The best one I ever did." | LITH() | ottok bored | cl .85 | tick@rule ; heartbeat@good
"And he said, well. Good night, Otto. And he closed the ^door." | LITH() | barn sad | cl | heartbeat@well ; creak@door
"He never told another ^joke in his life. He thought that it wasn't funny." | STG() | otto cry * | cl | heartbeat@never ; heartbeat@funny
"And then I had to laugh ^alone. In my pillow. For seventy-seven years." | STG() | otto cry * | cl .85 | heartbeat@alone ; hearts@pillow

More concrete came down. The curtain ^fell. | STG(B(1.2, -2.4, 0.9, 0.7, 0.8, 0, "#a8a8b0"), B(-1.4, -2.6, 1.0, 0.5, 0.8, 0, "#a8a8b0")) | bea scared look_around | up | thud@concrete ; shake@curtain
Grandpa put on the ^hat. He fixed his tie. | STG() | otth determined | up | click@hat ; tick@tie
"Ladies and gentlemen," he said. "The One About the ^Duck." | STG() | otth determined point_up * | cl | chime@Ladies ; magic@Duck
''', '''
"So a duck walks into a ^bakery. He orders a hundred cakes." | STG() | otth determined * | up | tick@duck ; ding@bakery
"And the baker says, how are you going to ^pay for that?" | STG() | otth determined point * | cl | tick@baker ; ding@pay
It stopped breathing. Bea stopped breathing. I think that the ^concrete stopped. | THEA("o") | | at 0,1.3,-3.4 4.1 | heartbeat@stopped ; heartbeat@breathing ; heartbeat@concrete
"And the duck says…" Grandpa looked at the ceiling. He was looking for his ^dad. | STG() | otth cry | cl | heartbeat@duck ; hearts@dad
"Just put it on my ^bill." | STG() | otth smile * | cl .8 | tick ; ding@bill

^Nothing. | THEA("-") | | at 0,1.3,-3.4 4.1 | tick ; heartbeat
"His… ^bill," it said, very slowly. | THEA("-") | | at 0,1.3,-3.4 3.9 | tick@bill ; heartbeat@slowly
"Yes," said ^Grandpa. | STG() | otth worried * | cl .85 | heartbeat@Grandpa
"Because he's a duck. And they've got ^bills." | THEA("o") | | at 0,1.3,-3.4 3.9 | tick@duck ; ding@bills
"That's the ^joke. Yes." | STG() | otth worried nod * | cl .85 | tick@joke
And it started in its feet. I could see it coming ^up. | THEA("h") | | at 0,1.3,-3.4 5.3 | heartbeat@feet ; creak@up ; shake@up
It ^laughed. It laughed like a mountain falling down the stairs. | THEA("h") | | at 0,1.3,-3.2 3.9 | boing@laughed ; thud@mountain ; shake@laughed ; shake@stairs ; confetti@laughed
And Bea laughed. No ^pillow. And I laughed. | STG() | bea@.45 laugh ; moi@-.45 laugh | two | boing@Bea ; ding@pillow
And my grandpa, who irons his socks, laughed so hard that he had to ^sit down. | STG() | otth laugh sit | full | boing@socks ; hearts@hard ; confetti@sit

Up there, the mayor heard ^it. The whole town did. And you know how it is. You can't hear somebody laugh like that, and just stand there. | place() | maire laugh | up | boing@heard ; ding@laugh
The baker went first. Then ^everybody. A hundred years of it. All at once. | place() | boulanger@-.5 laugh ; mamie@.5 laugh | two | boing@first ; confetti@everybody ; chime@hundred
And the ground didn't fall. It went ^up. | rue(*HOLE(-1.2, 1.2)) | | at 0,0.9,-1.2 4.8 | creak@ground ; magic@up ; shake@up
It was carrying the theater on its shoulders. It put it back on the square. It said, "^Sorry about that." | dict(type="field", pieces=[*MO(0, "h", -4.6), B(0, -4.6, 5.0, 0.3, 2.6, 3.4, "#8a5a34"), B(0, -4.6, 4.6, 1.7, 2.2, 3.7, "#c8283a"), B(0, -3.44, 3.0, 0.6, 0.06, 4.3, "#ffd23a")]) | | at 0,2.5,-4 8 | thud@theater ; ding@square ; hearts@Sorry
Now, there's a show every Friday. The first four rows are ^reserved. | paper(["RESERVED", "ROWS 1 TO 4"], w=1.9, first="#c8283a") | | at 0,1.4,-1.0 2.5 | bell@Friday ; boing@reserved
Mister Buttons quit taxes. The mayor slips on a banana every ^night. On purpose. He gets a standing ovation. | STG() | butt@.5 happy cheer ; maire@-.5 happy bow | two | confetti@Buttons ; boing@night ; ding@ovation
And my grandpa opens. He's got one joke. He tells it to a photo ^first. In a tophat. | STG() | otth smile hold | up | chime@opens ; hearts@photo

Our friend's started writing its own jokes. They're ^terrible. They last for a week. | dict(type="field", pieces=MO(0, "h", -4.2)) | | at 0,1.8,-3.4 5 | boing@terrible ; tick@week
Last night, everybody was asleep, and I heard it, way down under my bed. "Knock ^knock." | LIT() | moi happy | up | thud@Knock ; thud@knock ; heartbeat@bed
I was about to ^answer. | LIT() | moi smile | cl | tick@answer
But from much, much ^deeper, somebody else said: "Who's there?" | VIDE(*eyes(-0.4, -3.6, 1.1, "#ff9a5a", 1.8), *eyes(0.9, -4.0, 2.3, "#8affc0", 1.1)) | | at 0,1.6,-3.6 5 | heartbeat@deeper ; sting@somebody ; thud@there
Subscribe. And tell me your worst joke. ^Somebody's waiting. | rue() | moi@-.45 happy wave ; bea@.45 laugh | two | "YOUR WORST JOKE?"@worst ; ding@joke ; sting@waiting
''']
run = chapters("laugh", CH, "In this town, laughing is forbidden 🤫 | Full Story")
