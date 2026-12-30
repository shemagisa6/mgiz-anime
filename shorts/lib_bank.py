import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#e8b88a", "shirt": "#5a8af0", "shirt_detail": "star", "shirt2": "#ffe070", "pants": "#4a3a5a", "shoes": "#e8503a", "hair": {"style": "ponytail", "color": "#3a2016"}}, ("#3a2016", "long", "#c86a4a"),
     finn={"skin": "#e8b88a", "shirt": "#ffb03a", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#3a6a4a", "shoes": "#f4f4f4", "hair": {"style": "messy", "color": "#3a2016"}, "kid": True, "scale": .68, "fscale": .78},
     emp={"skin": "#d8dce8", "shirt": "#3a4a6a", "shirt_detail": "tie", "shirt2": "#c8a040", "pants": "#22304a", "hair": {"style": "sidepart", "color": "#6a7080"}, "glasses": True},
     vane={"skin": "#f0e4d8", "shirt": "#3a1a3a", "shirt_detail": "tie", "shirt2": "#e0b040", "pants": "#241024", "shoes": "#141014", "hair": {"style": "sidepart", "color": "#e8e0d0"}, "hat": {"type": "tophat", "color": "#3a1a3a"}})
def dim(n, src): d = dict(CAST[src]); d.update(skin="#c4beba", hair=dict(d.get("hair", {}), color="#77757c"), shirt="#8a8c98", shirt2="#a8aab4", pants="#6a6c78", shirt_detail="plain"); CAST[n] = d
dim("lost1", "prof"); dim("lost2", "boulanger"); dim("finng", "finn")
ORB = lambda x, z, y, c="#ffd070", s=1.0: [glow(x, z, 0.3 * s, 0.3 * s, 0.3 * s, y, c, 1.0), B(x, z, 0.4 * s, 0.06 * s, 0.4 * s, y - 0.07 * s, "#5a4a3a")]
BANK = lambda *p, **k: dict(type="room", style="school", furnish=False, wall="#b8c4d8", floor="#a8a8b4", window_x=30, pieces=[B(0, -4.1, 3.4, 0.7, 0.08, 2.35, "#2a3a5a"), TXT("MEMORY BANK", 0, -4.0, 2.7, 2.6, 0.36, "#ffe070"), B(0, -1.7, 3.0, 1.0, 0.6, 0, "#6a5238"), B(0, -1.7, 3.1, 0.06, 0.7, 1.0, "#8a6a48"), *p], **k)
CO = ("#ffd070", "#8ab0ff", "#ff9ac0", "#9ae0a0", "#c8a0ff")
VAULT = lambda *p, **k: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#2a3048", wall_texture="plaster", floor="#3a3a48", pieces=[B(x, -4.0, 1.7, 0.08, 0.5, y, "#5a6078") for x in (-1.9, 0, 1.9) for y in (0.5, 1.2, 1.9, 2.6)] + [o for i in range(20) for o in ORB(-2.5 + 0.26 * i, -3.95, 0.64 + 0.7 * (i % 4), CO[i % 5], .8)] + list(p), **k)
HOUSE = lambda *p, **k: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#5a2a3a", wall_texture="plaster", floor="#3a1e1a", pieces=[B(-2.2, -4.0, 0.9, 1.2, 0.08, 1.2, "#c8a040"), B(-2.2, -3.95, 0.76, 1.06, 0.04, 1.27, "#4a5a7a"), B(2.2, -4.0, 0.9, 1.2, 0.08, 1.2, "#c8a040"), B(2.2, -3.95, 0.76, 1.06, 0.04, 1.27, "#6a4a3a"), *p], **k)
def O1(c="#ffd070", s=2.4, *p): return CL(*ORB(0, -1.0, 1.05, c, s), *p)
def TAG(*l, c="#ffd070"): return CL(*ORB(-0.75, -1.0, 1.15, c, 1.9), B(0.6, -1.0, 1.5, 1.0, 0.05, 0.95, "#f8f4e0"), *[TXT(t, 0.6, -0.96, 1.7 - 0.3 * i, 1.3, 0.22, "#2a2a3a" if i < len(l) - 1 else "#c83a2a") for i, t in enumerate(l)])
LOOKS = {"BANK": "INDOOR_WARM", "VAULT": "INDOOR_COOL", "HOUSE": "INDOOR_WARM", "O1": "INDOOR_COOL", "TAG": "INDOOR_COOL"}
ZS = {"BANK": -2.5, "VAULT": -2.2, "HOUSE": -2.2}
CH = ['''
In this town, you can sell your ^memories. | BANK(*ORB(-1.0, -1.6, 1.12), *ORB(1.0, -1.6, 1.12, "#8ab0ff")) | emp@0,-2.5 smile * | up | hook "WE BUY MEMORIES" ; ding ; magic@memories
A boring Tuesday, one ^dollar. Your first bike, fifty. | O1("#8ab0ff") | | at 0,1.4,-1 2.8 | ding@dollar ; ding@fifty
You put your hands on the ^glass. It gets warm. And then, it gets quiet. | BANK(*ORB(0, -1.6, 1.12, "#ff9ac0", 1.3)) | papi@0,-2.5 smile | up | magic@glass ; heartbeat@quiet
You don't miss it. That's the thing. You ^can't miss it. | rue() | papi bored | cl | tick ; heartbeat@can't
Rich people ^buy them. They wear them for the weekend. | place() | maire love | up | ding@buy ; chime@weekend
The mayor bought somebody's first ^kiss. He cried for two days. | place() | maire cry | cl | hearts@kiss ; boing@cried
The baker sold his fear of ^spiders. Then he sold his fear of ovens. | SHOP() | boulanger smile wave | up | ding@spiders ; sting@ovens
Don't sell your fear of ^ovens. | SHOP() | boulanger shocked shiver | cl | thud@ovens ; boing

I'm Nell. I'm ten. And I've never sold ^anything. | rue() | moi proud * | up | chime@Nell ; ding@anything
My mom says memories are like ^teeth. You only get one good set. | KI() | maman smile point_up * | up | tick ; boing@teeth
We live over the laundry. There's two of us. There's always been two of ^us. | nrue() | moi@-.4 happy ; maman@.4 smile | two | chime@laundry ; hearts@us
We've got two chairs, two forks, and two ^toothbrushes. | KIN() | moi@-.45 happy ; maman@.45 happy | two | tick ; tick@forks ; tick@toothbrushes
And one ^drawer that doesn't open. Mom says it's stuck. | CL(B(0, -1.0, 1.8, 0.7, 0.4, 1.0, "#8a5a34"), B(0, -0.78, 1.6, 0.5, 0.04, 1.1, "#a8703f"), B(0, -0.74, 0.3, 0.07, 0.06, 1.32, "#e0b040")) | | at 0,1.35,-1 2.8 | creak@drawer ; heartbeat@stuck
Last Sunday, I came home. And I ^laughed at something. | KI() | moi laugh | up | chime@laughed
And my mom looked at me. Like somebody was ^ringing the wrong doorbell. | KI() | maman confused | cl | bell@ringing ; sting@wrong
"That's a nice ^laugh," she said. "Is it new?" | KI() | maman smile * | cl .9 | heartbeat@laugh ; sting@new
''', '''
I found the receipts in her ^coat. | KIN() | moi worried hold h=book | up | tick ; tick@coat
"The smell of rain at Grandpa's house. ^Thirty dollars." | TAG("RAIN AT", "GRANDPA'S", "$30", c="#8ab0ff") | | at 0,1.4,-1 2.9 | tick@rain ; ding@Thirty
"How to whistle. ^Ten." | TAG("HOW TO", "WHISTLE", "$10", c="#9ae0a0") | | at 0,1.4,-1 2.9 | tick@whistle ; ding@Ten
"The day Nell learned to walk. Four ^hundred." | TAG("NELL'S", "FIRST STEPS", "$400", c="#ff9ac0") | | at 0,1.4,-1 2.7 | heartbeat@walk ; sting@hundred
"Mom singing in the kitchen. Fifty." I'd never heard Mom sing in the ^kitchen. | KI() | maman happy dance | up | chime@singing ; heartbeat@never ; sting@kitchen
"The end of my favorite movie. ^Three dollars." Okay. That one, I understand. | KIN() | moi embarrassed shrug | up | ding@Three ; boing@understand
There were forty of ^them. One every week. | KIN() | moi shocked | cl | thud@forty ; heartbeat@week
And the last one was from ^Saturday. | KIN() | moi scared | cl .95 | tick ; sting@Saturday
"My daughter's ^laugh. Nine hundred dollars." | TAG("MY DAUGHTER'S", "LAUGH", "$900", c="#ffd070") | | at 0,1.4,-1 2.5 | thud@laugh ; sting@Nine
She'd sold my ^laugh. | KIN() | moi cry | cl | heartbeat ; heartbeat@laugh

I wasn't angry. We're not rich. I know what ^rent is. | nrue() | moi sad * | cl | heartbeat ; tick@rent
But then I counted. Forty weeks. That's eleven thousand ^dollars. | paper(["40 WEEKS", "$11,000"]) | | at 0,1.3,-1.0 2.7 | tick@counted ; ding@dollars
And we still eat ^noodles. | KIN() | moi bored eat | up | boing@noodles
So where was all the ^money going? | KIN() | moi think | cl | tick ; heartbeat@money
On Monday, I ^followed her. | rue() | maman@.9,-0.8 >1.8,-0.8 worried walk ; moi@-1.0,0 worried tiptoe | at 0,1.3,0 5.0 | heartbeat@followed
She went to the Memory ^Bank. She sold how to ride a bike. Sixty dollars. | BANK() | maman@0,-2.5 sad | up | tick@Bank ; ding@Sixty
And she gave the sixty dollars right ^back. To the same man. | BANK() | emp@-.45,-2.5 worried ; maman@.45,-2.5 sad give | two | thud@back ; sting@same
"Same ^box?" he asked. | BANK() | emp@0,-2.5 sad * | cl | heartbeat@box
"Same box," she said. "One more ^week. Please." | BANK() | maman@0,-2.5 cry * | cl | heartbeat ; sting@Please
''', '''
I waited until she ^left. Then I went up to the window. | BANK() | moi@0,-1.0 determined | up | tick@left ; thud@window
"What's in the ^box?" I asked. | BANK() | moi@0,-1.0 determined * | cl | heartbeat@box
The man looked at me. He pushed up his ^glasses. He looked really tired. | BANK() | emp@0,-2.5 sad | cl | tick@glasses ; heartbeat
"Hello, ^Nell," he said. | BANK() | emp@0,-2.5 sad * | cl .9 | sting@Nell
I'd never been there in my ^life. | BANK() | moi@0,-1.0 shocked | cl | heartbeat@life
"You come every month," he said. "You ask me that ^question. And I open the door." | BANK() | emp@0,-2.5 sad * nod | cl | heartbeat@month ; heartbeat@question ; creak@door
"I don't ^remember that." | BANK() | moi@0,-1.0 scared * | cl | heartbeat@remember
"No," he said. "You ^sell it to me on your way out." | BANK() | emp@0,-2.5 sad * | cl .85 | thud@No ; sting@sell ; shake@sell

He took me ^downstairs. | VAULT() | emp@-.5 neutral walk ; moi@.45 scared walk | two | creak@downstairs ; heartbeat
There were thousands of ^them. All the memories of the whole town. Glowing in the dark. | VAULT() | | at 0,1.6,-3.9 5.0 | magic@them ; sparkles@Glowing
Somebody's wedding was humming. Somebody's dog was still ^barking. | VAULT() | | at 0.4,1.5,-3.9 2.8 | chime@wedding ; boing@barking
At the very back, there was one ^box. With our name on it. | VAULT(B(0, -2.6, 0.9, 0.6, 0.6, 0.75, "#8a5a34"), B(0, -2.6, 1.1, 0.75, 0.7, 0, "#3a3e50"), B(0, -2.28, 0.6, 0.2, 0.03, 0.95, "#f8f4e0")) | | at 0,1.1,-2.6 2.8 | thud@box ; heartbeat@name
"Your mom pays to keep it ^here," he said. "If she stops, it goes to auction." | VAULT() | emp worried * | cl | tick@here ; sting@auction
I put my hands on the ^lid. It was warm. | VAULT(B(0, -1.7, 0.9, 0.5, 0.6, 0.45, "#8a5a34"), B(0, -1.7, 1.1, 0.45, 0.7, 0, "#3a3e50")) | moi@0,-2.3 scared | at 0,1.35,-2.0 3.2 | magic@lid ; heartbeat@warm
And I heard a voice. A little ^voice. | VAULT() | moi shocked | cl | heartbeat ; sting@voice
"Nell! Nell! Do the ^monster!" | O1("#ffb03a", 2.8) | | at 0,1.45,-1 2.2 | magic ; chime@monster
''', '''
I had a ^brother. | O1("#ffb03a", 2.8) | | at 0,1.45,-1 1.7 | thud ; sting@brother
His name was Finn. He was ^five. He had a crooked tooth. | rue() | finn happy wave | up | chime@Finn ; ding@five ; tick@tooth
He put ketchup on ^cereal. He was scared of the vacuum. He called it "Kevin." | KI() | finn@0,-2.8 y.35 happy eat | up | boing@cereal ; boing@Kevin
And every night, I did the ^monster. And he laughed until he got the hiccups. | LIT() | finn@.4 laugh ; moi@-.4 happy reach r30 | two | pop@monster ; hearts@hiccups
I had all of it back. All at ^once. It was like being hit by a wave. | VAULT() | moi cry | cl | flash ; magic@once ; heartbeat@wave
"What ^happened to him?" I asked. | VAULT() | moi cry * | cl | heartbeat@happened
I thought he'd say he was ^dead. | VAULT() | moi scared | cl .9 | heartbeat@dead
"I don't know," said the man. "Nobody knows. One day, he just ^wasn't there." | VAULT() | emp sad * | cl | heartbeat ; sting@wasn't
"And two days later, a man came in with a big ^hat. And he bought." | nrue() | vane smile walk | full | thud@hat ; sting@bought
"He bought your teacher's memory of Finn. The baker's. And the ^neighbors." | O1("#ffb03a", 2.2) | | at 0,1.4,-1 2.8 | tick@teacher's ; tick@baker's ; heartbeat@neighbors
"He paid them ^double. They were just little memories. A kid in a yellow shirt." | VAULT() | emp sad * | cl | ding@double ; heartbeat@yellow
"And every time somebody ^sold, Finn got harder to see. In the photos. In the street." | CL(B(0, -1.0, 1.9, 1.4, 0.06, 0.7, "#c8a040"), B(0, -0.98, 1.7, 1.2, 0.06, 0.8, "#a8d0e8"), B(-0.35, -0.94, 0.4, 0.5, 0.03, 0.8, "#5a8af0"), B(-0.35, -0.93, 0.3, 0.3, 0.04, 1.3, "#e8b88a"), B(-0.35, -0.92, 0.34, 0.1, 0.06, 1.56, "#3a2016"), dict(B(0.35, -0.94, 0.32, 0.36, 0.03, 0.8, "#c8d8e0")), B(0.35, -0.93, 0.26, 0.26, 0.04, 1.16, "#c0dcec")) | | at 0,1.4,-1 2.6 | heartbeat@sold ; sting@photos
"Because that's how it works. If nobody remembers you, you belong to whoever ^does." | VAULT() | emp scared * | cl .9 | heartbeat ; thud@belong ; sting@does
There was only one box the man in the hat couldn't ^buy. | VAULT(B(0, -2.6, 0.9, 0.6, 0.6, 0.75, "#8a5a34"), B(0, -2.6, 1.1, 0.75, 0.7, 0, "#3a3e50"), B(0, -2.28, 0.6, 0.2, 0.03, 0.95, "#f8f4e0")) | | at 0,1.1,-2.6 2.4 | tick ; ding@buy
''', '''
"So why do I ^sell it back?" I asked. "Every month?" | VAULT() | moi cry * | cl | heartbeat@sell
"Because he can smell ^it," said the man. "If you walk around with Finn in your head, he'll come for you." | VAULT() | emp scared * | cl | heartbeat ; sting@it ; heartbeat@head
"So you hide it here. You forget. And you go home for ^noodles." | VAULT() | emp sad * | cl | tick@here ; heartbeat@noodles
He held out the glass. ^Ready for me. | VAULT(*ORB(0, -1.4, 1.1, "#ffffff", 1.6)) | emp reach sad | up | magic@glass ; heartbeat@Ready
Eleven months. Eleven times, I'd put my little brother back in a ^box. | VAULT() | moi sad | cl | heartbeat@months ; thud@box
"Not ^today," I said. | VAULT() | moi determined * | cl | thud@today ; ding
And I walked out. With my whole ^head full of him. | rue()/SUNSET | moi determined walk | full | heartbeat@out ; hearts@head

It took four ^minutes. | nplace(hour=8, minute=4) | | HORL | tick ; tick@minutes
"What a beautiful thing you've got ^there," said a voice. | nrue() | vane smile * | up | sting@there
He was very tall. He smelled like other people's ^birthdays. | nrue() | vane smile | cl | heartbeat@tall ; bell@birthdays
"Mister Vane," he said. "I ^collect." | nrue() | vane smug bow * | up | thud@Vane ; sting@collect
"The monster game. The hiccups. ^Kevin." He closed his eyes. "Oh, that's a good one." | nrue() | vane love * | cl .9 | heartbeat@hiccups ; sting@Kevin
"A million dollars," he said. "Your mom could ^stop. She'd never forget anything again." | nrue() | vane smile * give | up | ding@million ; heartbeat@stop
I thought about it. I'm not going to ^lie. | nrue() | moi worried | cl | heartbeat ; heartbeat@lie
"Can I see your house ^first?" I asked. | nrue() | moi smug * | cl | tick@house ; ding@first
Collectors can never say ^no to that. | nrue() | vane amazed | cl | chime ; boing@no
''', '''
His house was full of ^people. | HOUSE() | vane@0 proud hold_up | up | creak ; sting@people
They were dusting. They were pouring tea. They didn't make a ^sound. | HOUSE() | lost1@-.55 sleepy sweep ; lost2@.55 bored hold h=cup | two | tick@dusting ; tick@tea ; heartbeat@sound
You could almost see ^through them. | HOUSE() | lost1 sleepy | cl | heartbeat@through
"The opera singer," he said. "Nobody remembers her ^songs. Only me." | HOUSE() | vane proud * point | up | chime@singer ; sting@me
"The man who invented the ^sandwich slicer. Mine." | HOUSE() | lost2 bored | cl | ding@slicer ; boing@Mine
"This gentleman was the ^mayor. Before the mayor. Before that mayor." | HOUSE() | lost1@-.55 sleepy ; lost2@.55 bored | two | tick@mayor ; heartbeat@that
"Do they ever ^leave?" I asked. | HOUSE() | moi worried * | cl | heartbeat@leave
"They're not ^prisoners. They just have nowhere else to be." | HOUSE() | vane smile * | cl | thud@prisoners ; heartbeat@nowhere
And in the corner, there was a little boy. All ^grey. Building a tower. | HOUSE(B(0.5, -2.0, 0.22, 0.22, 0.22, 0, "#8a8c98"), B(0.5, -2.0, 0.2, 0.2, 0.2, 0.22, "#a8aab4"), B(0.5, -2.0, 0.18, 0.18, 0.18, 0.42, "#8a8c98")) | finng@-.1,-2.3 bored | full | heartbeat@boy ; sting@grey
"^Finn," I said. | HOUSE() | moi cry * | cl | heartbeat@Finn
He looked at me. He was very ^polite. "Hello, miss," he said. | HOUSE() | finng sleepy * | cl | tick@polite ; sting@miss
"He doesn't know who he ^is," said Mister Vane. "How could he? You're the last one who does." | HOUSE() | vane smug * | cl | heartbeat ; sting@is ; thud@last
"So. A ^million?" | HOUSE() | vane smile * give | up .95 | ding@million ; heartbeat
I looked at Finn. I looked at the little tower. He'd put a red block on ^top. The only red thing in the whole house. | HOUSE(B(0, -2.0, 0.42, 0.42, 0.42, 0.5, "#8a8c98"), B(0, -2.0, 0.38, 0.38, 0.38, 0.92, "#a8aab4"), B(0, -2.0, 0.34, 0.34, 0.34, 1.3, "#e8303a"), B(0, -2.0, 0.8, 0.5, 0.8, 0, "#3a1e1a")) | | at 0,1.2,-2 3.0 | heartbeat ; ding@top ; sparkles@red
Something in there was still ^him. | HOUSE() | moi cry | cl | heartbeat ; hearts@him
And that's when I understood what he was ^afraid of. | HOUSE() | moi determined | cl | heartbeat ; ding@afraid
He'd bought it from everybody. One by one. Very ^quietly. | HOUSE() | vane worried | cl | tick@everybody ; heartbeat@quietly
Because if you sell a memory, it's ^gone. | O1("#ffb03a", 2.4) | | at 0,1.4,-1 2.6 | thud@gone
But if you ^tell it, there's two. | CL(*ORB(-0.5, -1.0, 1.15, "#ffb03a", 1.9), *ORB(0.5, -1.0, 1.15, "#ffb03a", 1.9)) | | at 0,1.4,-1 2.8 | magic@tell ; chime@two ; sparkles@two
''', '''
I ran to the window. I opened it. The whole town was in the ^street. | HOUSE() | moi determined run | up | thud@ran ; creak@opened ; heartbeat@street
And I ^yelled. | HOUSE() | moi determined reach * | cl .95 | thud@yelled ; shake@yelled
"My brother is called Finn! He puts ketchup on his ^cereal!" | nrue() | boulanger@-1.0 surprised ; prof@0 surprised ; papi@1.0 surprised | two | heartbeat@Finn ; boing@cereal
"Stop that," said Mister ^Vane. | HOUSE() | vane worried * | cl | sting@Vane
"He's scared of the vacuum! He calls it ^Kevin!" | nrue() | moi determined * | cl | boing@Kevin
Down in the street, somebody ^laughed. It was the baker. | nrue() | boulanger laugh | up | chime@laughed ; ding@baker
"Kevin!" he said. "I ^know that kid!" He didn't. But he did now. | nrue() | boulanger happy * | cl | magic@know ; sparkles@now
"Stop ^that!" said Mister Vane. | HOUSE() | vane scared * | cl | sting@that ; shake@that
Behind me, a grey little shoe turned ^white. | HOUSE() | finng surprised bow | up | magic@white ; chime
"He's got a crooked ^tooth! And if you do the monster, he gets the hiccups!" | nrue() | moi happy * | cl | tick@tooth ; hearts@hiccups
Now the whole street was ^saying it. Finn. Finn. Finn. | nrue() | mamie@-1.0 happy * ; boulanger@0 happy * ; maman@1.0 cry * | two | heartbeat ; chime@saying ; magic@Finn
My mom was standing there. In the middle of the street. She'd dropped her ^bag. | nrue() | maman cry | cl | thud@bag ; heartbeat
"He takes his bath with his socks ^on," she whispered. | nrue() | maman cry * | cl .9 | heartbeat ; hearts@on
She'd never ^sold that one. She'd kept it. She didn't even know. | nrue() | maman cry | cl | magic@sold ; hearts@kept
I turned around. I put my hands up. I did the ^monster. | HOUSE() | moi happy reach | up | tick@around ; boing@monster
And a kid in a yellow shirt looked at me. And he said, ^"Hic." | HOUSE() | finn amazed * | cl | heartbeat@yellow ; pop@Hic ; confetti@Hic
''', '''
After that, nobody could ^stop. | place() | mamie@-1.0 happy * ; papi@0 laugh * ; prof@1.0 happy * | two | chime ; confetti@stop
Everybody was at their window. Telling ^everything. | nrue() | papi happy wave | up | chime ; hearts@everything
Somebody started humming the opera singer's ^song. Badly. | nrue() | boulanger happy dance | full | chime@song ; boing@Badly
And her dress turned ^red. In the middle of Mister Vane's living room. | HOUSE() | prof amazed cheer | up | magic@red ; sparkles@red
They all walked out of the front ^door. One after the other. In color. | nrue(P("house", 0, -4.0, w=4, d=2)) | prof@-1.0 happy walk ; boulanger@0 happy walk ; papi@1.0 happy walk | two | creak@door ; magic@color ; confetti@color
The bank closed on ^Friday. You can't sell something everybody's already got. | BANK() | emp@0,-2.5 happy shrug | up | click@closed ; ding@got
The man with the glasses teaches ^whistling now. My mom goes on Thursdays. | rue() | emp@-.45 happy ; maman@.45 happy | two | chime@whistling
She doesn't have it all back. Some of it's just ^gone. | KI() | maman smile | cl | heartbeat@gone
So we tell her. Every night. The rain. My first ^steps. | KIN() | moi@-.9,-2.7 happy * ; maman@0,-2.8 love ; finn@.8,-2.7 y.35 happy * | two | chime@rain ; hearts@steps
And we've got three chairs. Three ^forks. And one vacuum. | KIN() | finn@0,-2.8 y.35 scared | up | ding@chairs ; ding@forks ; boing@vacuum

I went to see Mister Vane, ^once. | HOUSE() | moi worried | up | creak ; heartbeat@once
He was sitting in his big house. All alone. All ^grey. | HOUSE(P("chair", 0, -2.4)) | vane@0,-2.2 sad | up | heartbeat@alone ; sting@grey
Nobody remembered ^him. He'd spent so long collecting, he'd never given anybody one. | HOUSE() | vane sad | cl | heartbeat@him ; heartbeat@given
So I sat down. And I said: "Tell me ^something." | HOUSE() | moi@-.45 smile * r20 ; vane@.45 surprised r-20 | two | tick@down ; chime@something
He thought about it for a long ^time. | HOUSE() | vane think | cl | tick ; heartbeat@time
"I like ^soup," he said. | HOUSE() | vane smile * | cl | ding@soup ; hearts@soup
It's not much. But now, ^you know it too. | HOUSE() | moi smile * | cl | chime@you ; sparkles@too
So don't sell yours. ^Tell them. | rue() | moi happy * | up | ding@Tell ; hearts@them
What's the one memory you would ^never sell? | = | moi smile point * | cl | "TELL ME ONE"@never ; ding ; heartbeat
Tell me. Then there's ^two. | CL(*ORB(-0.5, -1.0, 1.15, "#ffd070", 1.9), *ORB(0.5, -1.0, 1.15, "#ffb03a", 1.9)) | | at 0,1.4,-1 2.6 | magic@Tell ; chime@two ; sparkles@two
''']
run = chapters("bank", CH, "In this town, you can sell your memories 🧠 | Full Story")
