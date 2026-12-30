import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#f7d8b8", "shirt": "#6a4ad8", "shirt_detail": "star", "shirt2": "#ffd23a", "pants": "#3a4a6a", "shoes": "#ff7ab0", "hair": {"style": "long", "color": "#e8c050"}, "freckles": True}, ("#e8c050", "short", "#c84a6a"))
CAST["hal"] = {"skin": "#7a4a2a", "shirt": "#e8433a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#3a3a4a", "shoes": "#ffffff", "hair": {"style": "curly", "color": "#1a120e"}, "kid": True}
CAST["moih"] = dict(CAST["moi"], hat={"type": "helmet", "color": "#4ad84a"})
CAST["otto"] = {"skin": "#e8c0a0", "shirt": "#3a7a8a", "shirt_detail": "vest", "shirt2": "#2a4a5a", "pants": "#5a4a3a", "shoes": "#2a2018", "hair": {"style": "bald"}, "beard": "#f0f0f0", "hat": {"type": "beanie", "color": "#e8a83a"}}
CAST["moib"] = dict(CAST["moi"], shirt="#4ab8d8", hair={"style": "ponytail", "color": "#e8c050"})
PORT = lambda c="#4ad8c8", *p: wall("#c8a888", B(0, -2.95, 1.35, 2.5, .08, 0, "#fff0b0"), B(0, -2.9, 1.1, 2.3, .1, 0, c), B(.38, -2.82, .11, .11, .1, 1.05, "#ffd23a"), *p, night=True)
CH_ = lambda c, *p: wall(c, *p, night=True)
LAS = lambda *p: CH_("#8a9a7a", *[q for i in range(18) for q in (B(-1.9 + .76 * (i % 6), -2.6, .62, .16, .5, .1 + .62 * (i // 6), "#c8ccd4"), B(-1.9 + .76 * (i % 6), -2.6, .56, .07, .44, .24 + .62 * (i // 6), "#e8a83a"), B(-1.9 + .76 * (i % 6), -2.42, .2, .03, .08, .31 + .62 * (i // 6), "#c8322a"))], *[B(0, -2.6, 4.7, .06, .6, .04 + .62 * k, "#6a4a30") for k in range(3)], *p)
BAN = lambda *p: CH_("#a8c8e0", *[q for i in range(15) for q in (B(-1.9 + .95 * (i % 5), -2.7, .8, .55, .4, .58 * (i // 5), "#ffffff"), B(-1.9 + .95 * (i % 5), -2.48, .1, .34, .03, .1 + .58 * (i // 5), "#e8322a"), B(-1.9 + .95 * (i % 5), -2.48, .34, .1, .03, .22 + .58 * (i // 5), "#e8322a"))], *p)
CHA = [B(0, -2.0, .8, .1, .75, .62, "#c8864a"), B(0, -2.35, .8, .9, .08, .7, "#c8864a"), *[B(a, b, .09, .62, .09, 0, "#a86a34") for a in (-.34, .34) for b in (-1.68, -2.32)]]
EMP = lambda *p: CH_("#e8e8ea", *CHA, *p)
FUL = lambda *p: CH_("#e8e8ea", *CHA, B(-1.5, -2.5, .9, .6, .6, 0, "#e8433a"), B(-1.5, -2.5, .7, .5, .5, .6, "#4a8ae8"), B(1.5, -2.6, 1.0, 1.2, .1, .4, "#ffd23a"), B(1.5, -2.53, .8, .9, .02, .55, "#8ad0f0"), B(1.2, -2.0, .5, .4, .4, 0, "#9ad84a"), B(-1.0, -1.9, .34, .34, .34, 0, "#ff7ab0"), B(-2.2, -2.4, .3, 1.6, .3, 0, "#8a5a34"), *p)
LIN = lambda t, *l: paper([t, *l], size=.28)
LOOKS = {"PORT": "INDOOR_WARM", "LAS": "INDOOR_WARM", "BAN": "INDOOR_COOL", "EMP": "INDOOR_COOL", "FUL": "INDOOR_WARM", "CH_": "INDOOR_WARM"}; ZS = {k: -1.6 for k in ("PORT", "LAS", "BAN", "EMP", "FUL", "CH_")}
CH = ['''
In this town, on your birthday, your house grows a new ^room. | PORT() | | at 0,1.35,-2.6 4.4 | hook "A NEW ROOM" ; creak@grows ; sting@room
It happens at midnight. There's a creak. And there's a ^door, where there wasn't a door. | PORT("#e85a9a") | | at 0,1.3,-2.8 3.4 | bell@midnight ; creak@creak ; magic@door
Hal's got a kayak room. Hal can't swim. He's really ^worried about May. | rue() | hal worried | cl | boing@kayak ; heartbeat@worried
And whatever's in there, you're going to ^need it. This year. | PORT("#ffb02a") | moi@.0 amazed | full | heartbeat@going ; sting@need
When I turned six, it was a room full of ^boxes. In March, we moved my grandma in. | CH_("#d8b88a", *[B(-1.8 + .72 * (i % 6), -2.6 + .1 * (i % 2), .62, .55, .55, .56 * (i // 6), ("#c89a5a", "#b8864a")[i % 2]) for i in range(18)]) | | at 0,1.0,-2.5 4.4 | pop@boxes ; ding@grandma
When I turned eight, it was a room full of ^Band-Aids. In June, I got a bike. | BAN() | moi@0 worried | full | boing@full ; thud@bike
And when I turned nine, it was a room full of ^lasagna. | LAS() | | at 0,1.0,-2.5 4 | pop@nine ; boing@lasagna
We ^laughed. We didn't get it. We put them all in the freezer. | LAS() | moi@-.45 laugh ; papa@.45 laugh | two | hearts@laughed ; tick@freezer
And in October, my grandpa ^died. And for three weeks, nobody in my house could cook. | KI() | papa sad | cl | heartbeat@October ; heartbeat@died ; heartbeat@cook
And there was ^lasagna. | KI(*[B(0, -1.8, .8, .16, .6, .95, "#c8ccd4"), B(0, -1.8, .72, .07, .52, 1.1, "#e8a83a"), B(0, -1.55, .3, .03, .1, 1.17, "#c8322a")]) | | at 0,1.15,-1.8 2.4 | heartbeat ; hearts@lasagna

So people here take it really ^seriously. | rue() | maire determined | cl | tick@people ; ding@seriously
I'm Wren. And last night, I turned ^eleven. | PORT() | moi@0 happy | up | chime@Wren ; pop@eleven
Midnight. Creak. ^Door. | PORT("#f4f4f8") | | at 0,1.3,-2.8 3.4 | bell@Midnight ; creak@Creak ; magic@Door
And I opened it. And there was ^nothing in there. | EMP() | | at 0,1.2,-2.2 4.4 | creak@opened ; sting@nothing
Just one ^chair. | EMP() | | at 0,.8,-2.1 2.5 | heartbeat@Just ; sting@chair
''', '''
"Maybe it's a room for ^sitting," said my dad. But his voice was all wrong. | EMP() | papa scared * | cl | tick@sitting ; heartbeat@voice
My mom didn't say anything. She just ^hugged me. She hugged me like I was going somewhere. | EMP() | maman cry hug | up | hearts@hugged ; heartbeat@somewhere
And that's when I remembered the ^Bell boy. | HAL() | moi worried | cl | sting@remembered ; bell@Bell
Two streets over. Four years ago. He got an ^empty room. Everybody knows about it. | nrue() | | at 0,1.8,-2 6 | tick@streets ; heartbeat@empty ; sting@knows
And by the summer, he was ^gone. | rue()/OVERCAST | hal sad | cl | heartbeat@summer ; sting@gone
Because it gives you what you'll need. And if you don't need ^anything, then... | EMP() | | at 0,1.2,-2.2 3.6 | heartbeat@need ; sting@anything
"It doesn't mean ^that," said my mom. I hadn't said anything. | HAL() | maman cry * | cl | heartbeat@that ; sting

By breakfast, the whole town ^knew. | rue() | mamie shocked | cl | bell@breakfast ; sting@knew
The baker gave me a free ^cake. He couldn't look at me. | SHOP(*cake(.7, -1.8, .95, .7, 0)) | boulanger sad | up | ding@cake ; heartbeat@look
The bus driver made me wear three ^seat belts. | rue() | moih worried | up | click@three ; click@seat ; click@belts
My teacher said that I didn't have to do my ^homework. Ever. | ECO() | prof cry * | cl | tick@homework ; sting@Ever
And honestly? That one was pretty ^good. | ECO() | moi smug | cl | ding@good
And my dad put a ^helmet on me. For soup. | KI() | moih bored | up | pop@helmet ; boing@soup
My mom cut up my peas. ^Peas. | KI() | moih bored | cl | boing@cut ; sting@Peas
''', '''
There were new ^rules. | HAL() | papa determined * | cl | tick@new ; ding@rules
No bikes. No stairs. No swimming. No grapes. ^No outside. | LIN("WREN'S YEAR", "NO BIKES. NO STAIRS.", "NO GRAPES.", "NO OUTSIDE.") | | at 0,1.5,-1 3.7 | tick@bikes ; tick@stairs ; tick@swimming ; boing@grapes ; sting@outside
I spent the first two weeks of being eleven on the ^couch. | HAL(B(0, -2.0, 2.4, .5, .9, 0, "#4a7a5a"), B(0, -2.4, 2.4, 1.1, .2, 0, "#3a6a4a")) | moih@0,-1.7 y.3 bored sit | full | tick@weeks ; heartbeat@couch
I watched the wall. My dad watched ^me watching the wall. | HAL() | papa scared | cl | tick@wall ; heartbeat@me
I got really good at naming the ^crumbs. That one's Kevin. | HAL() | moih bored | cl | tick@good ; boing@Kevin
My best friend Hal came over. They checked him for ^sharp things. They took his pencil. | HAL() | hal confused | up | ding@Hal ; boing@sharp ; pop@pencil
"You look really ^safe," said Hal. | HAL() | hal worried * | cl | boing@safe
"I haven't done ^anything," I said. "Hal, I haven't done anything for sixteen days. I counted the ceiling." | HAL() | moih sad * | cl | heartbeat@anything ; tick@days ; boing@ceiling
"How many ^was it?" said Hal. "One," I said. | HAL() | hal confused * | cl | tick@many ; boing@One

And I thought: this is ^it. This is what the empty room is. | HAL() | moih shocked | cl | heartbeat@thought ; sting@it
It's a whole year, with ^nothing in it. And I'm already in it. | EMP() | moih@0 sad | full | heartbeat@nothing ; sting@already
"Hal," I said. "Is there ^anybody else? Who ever got an empty one?" | HAL() | moi determined * | cl | tick@Is ; heartbeat@anybody
And Hal looked at the door. He whispered it. "There's Mr. ^Otto." | HAL() | hal scared * | cl .85 | heartbeat@door ; sting@Otto
''', '''
We went out of the ^window. I kept the helmet on. I'm not stupid. | nrue() | moih@-.4 determined walk ; hal@.4 worried walk | two | creak@window ; boing@helmet
Mr. Otto lives at the very end of the last ^street. He's ninety-four. | nrue() | | at 0,1.8,-2 6 | heartbeat@street ; tick@lives
He had the door open before we ^knocked. "Which one of you got the chair?" he said. | HAL() | otto surprised * | up | creak@door ; sting@chair
I put my ^hand up. | HAL() | moih worried hold_up | up | pop@hand
"Take that ^thing off your head," he said. "There's nothing in here but cats." | HAL(*cat(.95, -1.9, 0, .7, "#e8a04a", "#fff0d8"), *cat(-1.1, -2.1, 0, .6, "#5a5a62", "#d8d8dc")) | otto smile * | full | boing@thing ; ding@cats
So I took it off. A cat got into it, straight ^away. He looked great. | HAL(*cat(0, -1.7, .0, 1.1, "#e8a04a", "#fff0d8"), B(0, -1.62, .62, .3, .62, .98, "#4ad84a")) | | at 0,.8,-1.7 2.8 | pop@off ; boing@great
"I was ^eleven," he said. "It was 1943. There was one chair." | HAL() | otto sad * | cl | tick@eleven ; heartbeat@chair
"And what ^happened?" I said. | HAL() | moi scared * | cl | heartbeat@happened
And he laughed so much that a cat fell ^off him. | HAL() | otto laugh | cl | boing@laughed ; pop@off
"^Everything," said Mr. Otto. | HAL() | otto happy * | cl .85 | magic@Everything ; chime

"I fell in a river. I learned the ^trumpet. I met a girl called Pearl, who bit me." | HAL() | otto happy * | cl | boing@river ; ding@trumpet ; hearts@Pearl
"I was ^married to her for sixty years," he said. | HAL() | otto love | cl | hearts@married ; heartbeat@years
"It was the best year I ever had. And ^nothing warned me." | HAL() | otto smile * | cl | chime@best ; heartbeat@warned
"People get a room full of umbrellas," he said, "and they spend the whole year looking at the ^sky." | HAL() | otto sad * | cl | tick@umbrellas ; heartbeat@sky
"So why was it ^empty?" I said. "If all that was coming? Why not a towel? Why not a trumpet?" | HAL() | moi confused * | cl | sting@empty ; boing@towel ; tick@trumpet
And he leaned in, really close. "Did you look ^under the chair?" he said. | HAL() | otto smug * | cl .75 | heartbeat@close ; sting@under
''', '''
I ran all the way ^home. | nrue() | moi determined run | full | thud@ran ; thud@home
The room was still there. The chair was still ^there. | EMP() | | at 0,1.0,-2.1 3.8 | creak@room ; heartbeat@there
And I got down on the floor. And there was a piece of ^paper. It was taped on, underneath. | EMP(B(0, -1.7, .4, .02, .3, .58, "#ffe88a")) | moi@-.9 surprised sit | at -.2,.9,-1.8 3.4 | thud@floor ; magic@paper ; tick@taped
It was four words. "You're going to ^love it." | LIN("YOU'RE", "GOING TO", "LOVE IT.") | | at 0,1.5,-1 3.4 | tick@words ; hearts@love
And I didn't understand. Because I ^know that handwriting. It does the Y's all wrong. | EMP() | moi confused hold | up | heartbeat@understand ; sting@handwriting
It's ^mine. | EMP() | moi shocked | cl .8 | sting@mine ; heartbeat

My mom found me in ^there. She'd been crying. | EMP() | maman sad | cl | creak@found ; heartbeat@crying
And I said, "I'm going ^outside." | EMP() | moi determined * | cl | sting@outside
And she looked at the chair. And she looked at the ^helmet, in my hand. | EMP() | maman worried | cl | heartbeat@chair ; heartbeat@helmet
"Wear a ^coat," she said. | EMP() | maman smile * | cl | hearts@coat
She only cried a ^little bit. My dad cried a lot. My dad had to go and stand in the lasagna. | LAS() | papa cry | full | heartbeat@little ; boing@lasagna
And that was the bravest thing that anybody in my family's ever ^done. | HAL() | maman@-.4 cry hug ; moi@.4 smile hug | two | heartbeat@bravest ; hearts@done
''', '''
So I went ^outside. | champ()/MORNING | moi laugh run | full | chime@outside ; confetti
I fell off my bike. ^Twice. We've still got loads of Band-Aids. | champ()/MORNING | moi embarrassed sit | full | thud@bike ; thud@Twice ; boing@loads
I ate a ^grape. I just want everybody to know that I was fine. | rue() | moi smug eat | cl | pop@grape ; ding@fine
Me and Hal built a boat. It floated for about nine ^seconds. | champ(B(0, -4, 14, .06, 5, 0, "#3a9ad8"), B(0, -2.8, 1.8, .4, .9, .05, "#a8683a"), B(0, -2.8, .08, 1.5, .08, .4, "#7a4a24"), B(.35, -2.8, .6, .8, .05, .9, "#ffffff")) | hal@-.9,-1.4 laugh ; moi@.9,-1.4 laugh | at 0,1.1,-1.8 5 | thud@boat ; boing@floated ; pop@seconds
And it turns out that the Bell boy's ^fine. He moved to Ohio. He sent Hal a postcard. It had a potato on it. | rue() | hal embarrassed hold | up | ding@fine ; boing@potato
In April, I got lost in the ^woods. And I found a waterfall that isn't on the map. | foret(glow(0, -3.4, 1.4, 3.4, .1, 0, "#bfe8ff", .3), B(0, -3.0, 2.4, .1, 1.4, 0, "#4aa8d8"), B(-1.0, -3.3, .7, 3.5, .5, 0, "#6a6a72"), B(1.0, -3.3, .7, 3.5, .5, 0, "#6a6a72"))/MORNING | moi@-.9,-1.4 amazed | at 0,1.6,-2 5.4 | heartbeat@lost ; magic@waterfall
In July, I was sick. I was really ^sick. There were three days that I don't remember. | LITH() | moi sleepy | up | heartbeat@July ; heartbeat@sick ; sting@remember
And my dad looked at the ^empty room, every single one of those nights. | EMP() | papa@0 cry | full | heartbeat@empty ; heartbeat@nights
And on the fourth day, I sat up. And I asked for ^lasagna. | LITH()/MORNING | moi smile | up | chime@fourth ; ding@lasagna

And I learned the ^trumpet. | HAL() | moi happy | up | ding@learned ; boing@trumpet
Everybody was ^really sad about that. | HAL() | papa scared | cl | boing@really ; sting@sad
And in October, a new kid came to our school. She was tiny. She was furious. She threw a ^shoe at me. | ECO() | lea angry | cl | bell@school ; pop@shoe
Her name's Marigold. She's my ^favorite person in the whole world. | rue() | moi@-.45 laugh ; lea@.45 smug | two | hearts@favorite ; ding@Marigold
''', '''
And then it was one minute to ^midnight. It was the last minute of being eleven. | EMP() | moi@-.9 smile | at 0,1.2,-2 4 | tick@minute ; heartbeat@midnight
I was sitting in the room. I'd put ^everything in there. The boat. The map. The shoe. | FUL() | moi@0,-1.7 happy | at 0,1.1,-2 4.4 | pop@everything ; pop@boat ; pop@map ; pop@shoe
And there was a ^creak. And there was a door, on the other side. | FUL(B(0, -2.95, 1.25, 2.4, .08, 0, "#fff0b0"), B(0, -2.9, 1.0, 2.2, .1, 0, "#4ad8c8")) | | at 0,1.3,-2.6 4 | creak@creak ; sting@door
And I could hear somebody, behind ^it. She was asking her dad if she could stay up. | PORT() | moi@0 surprised | cl | heartbeat@hear ; tick@asking
And I know that voice. It's got a ^cold. I had a cold on my eleventh birthday. | PORT() | moi shocked | cl .85 | heartbeat@voice ; sting@cold
It was ^me. It was last year. | PORT() | moib@0 smile wave | up | sting@me ; magic@year
And I looked around, at all of my ^stuff. And I got it. | FUL() | moi amazed | cl | heartbeat@stuff ; ding@got

We're the ones who ^fill the rooms. | FUL() | | at 0,1.1,-2.2 4.4 | magic@ones ; sting@fill
It's always been ^us. It's you, at the end of the year, packing a bag for you at the start of it. | FUL() | moi love | cl | hearts@us ; tick@packing ; chime@start
When I was nine, I stood in here, and I'd just lost my grandpa. And I thought: she's going to need ^lasagna. | LAS() | moi@0 cry | full | heartbeat@grandpa ; hearts@lasagna
And I must have carried every single one of them, all by ^myself. | LAS() | moi@0 sad hold | full | heartbeat@single ; hearts@myself
I don't remember it. You never do. The door closes, and it just ^goes. | PORT() | | at 0,1.3,-2.8 3.4 | heartbeat@remember ; creak@closes ; magic@goes
So I had about forty ^seconds. | FUL() | moi scared | cl | tick@had ; tick@forty ; tick@seconds
''', '''
I picked up the boat. I could leave it here. She'd know about the ^boat. | FUL() | moi@0 worried hold | full | tick@boat ; heartbeat@know
I could leave her some ^medicine, for July. I could leave a map. I could draw a really big arrow at Marigold. | FUL() | moi confused think | up | heartbeat@medicine ; tick@map ; boing@arrow
And then I thought about ^Hal's face, when the boat went down. | rue() | hal laugh | cl | boing@face ; hearts@boat
I thought about the ^waterfall. I came round a corner, and it was just there. | foret(glow(0, -3.4, 1.4, 3.4, .1, 0, "#bfe8ff", .3), B(0, -3.0, 2.4, .1, 1.4, 0, "#4aa8d8"), B(-1.0, -3.3, .7, 3.5, .5, 0, "#6a6a72"), B(1.0, -3.3, .7, 3.5, .5, 0, "#6a6a72"))/MORNING | | at 0,1.7,-2.4 5 | magic@waterfall ; chime@corner
I didn't want to ^take that away from her. | FUL() | moi cry | cl | heartbeat@take
And I thought about those three days. My dad's hand was on my head, the whole ^time. She'll be okay. | LITH() | papa smile | up | heartbeat@days ; hearts@time
Thirty seconds. I dragged it all out. The boat, the map, and the ^shoe. | FUL() | moi determined run | full | tick@Thirty ; thud@dragged ; thud@shoe
I left the ^chair. She's going to want to sit down. | EMP() | moi@-.9 laugh | at 0,1.2,-2 4 | tick@left ; boing@chair
And I got the tape. And I wrote four words. I did the Y's all ^wrong. | EMP(B(0, -1.7, .4, .02, .3, .58, "#ffe88a")) | | at 0,.75,-1.9 2.6 | tick@tape ; hearts@words ; ding@wrong

And the door closed. And it was ^midnight. And I was twelve. | PORT("#f4f4f8") | moi@0 happy | full | thud@closed ; bell@midnight ; pop@twelve
"So what's in this ^year's?" said Hal. He was asleep on our stairs. He'd brought a towel, just in case. | HAL() | hal sleepy * | cl | tick@this ; boing@towel
^Creak. | PORT("#ff8a4a") | | at 0,1.3,-2.8 3.2 | creak@Creak ; magic
I opened it. It was a room full of ^umbrellas. | CH_("#6a8ab8", *[q for i in range(10) for q in (B(-2 + i % 5, -2.6 + .5 * (i // 5), .06, .9, .06, .1, "#3a2a1a"), B(-2 + i % 5, -2.6 + .5 * (i // 5), .86, .12, .6, 1.0, ("#e8433a", "#ffd23a", "#4a8ae8", "#9ad84a", "#ff7ab0")[(i + i // 5) % 5]), B(-2 + i % 5, -2.6 + .5 * (i // 5), .3, .1, .3, 1.24, "#ffffff"), B(-2 + i % 5, -2.6 + .5 * (i // 5), .55, .12, .55, 1.12, ("#e8433a", "#ffd23a", "#4a8ae8", "#9ad84a", "#ff7ab0")[(i + i // 5) % 5]))]) | | at 0,1.0,-2.4 4.4 | creak@opened ; pop@umbrellas ; boing
"Oh, ^no," said Hal. | HAL() | hal worried * | cl | sting@no
"Oh, ^yes," I said. | HAL() | moi laugh * | cl | ding@yes ; confetti@yes
Subscribe. And tell me: what would you put in the ^room for the you from last year? | rue() | moi happy point | up | "WHAT'S IN THE ROOM?"@room ; magic ; hearts@year
''']
run = chapters("room", CH, "In this town, your house grows a room on your birthday 🚪 | Full Story")
