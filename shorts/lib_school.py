import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#f2c8a4", "shirt": "#e84a5a", "shirt_detail": "heart", "shirt2": "#ffffff", "pants": "#3a4a7a", "shoes": "#ffd23a", "hair": {"style": "pigtails", "color": "#7a3a1a"}, "freckles": True}, ("#7a3a1a", "bun", "#4a9a7a"),
     finch={"skin": "#dfe0e6", "shirt": "#4a4a60", "shirt_detail": "collar", "shirt2": "#e8e8f0", "pants": "#2e2e40", "shoes": "#1a1a24", "hair": {"style": "bun", "color": "#4a3a34"}, "glasses": True},
     finchk={"skin": "#f0d0b4", "shirt": "#7a8ac0", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#4a4a6a", "shoes": "#1a1a24", "hair": {"style": "bun", "color": "#4a3a34"}, "glasses": True, "kid": True},
     dot={"skin": "#a06a44", "shirt": "#f08a2a", "shirt_detail": "stripes", "shirt2": "#6a3a1a", "pants": "#7a4a2a", "shoes": "#f0e0c0", "hair": {"style": "afro", "color": "#1a100a"}, "hat": {"type": "headband", "color": "#ffe04a"}, "kid": True},
     kev={"skin": "#f8d8bc", "shirt": "#2ac8b8", "shirt_detail": "star", "shirt2": "#e84ac8", "pants": "#5a5ad0", "shoes": "#ffffff", "hair": {"style": "messy", "color": "#d8b04a"}, "hat": {"type": "cap", "color": "#e84ac8"}, "kid": True},
     otis={"skin": "#8a5a3a", "shirt": "#5a6a4a", "shirt_detail": "buttons", "shirt2": "#d8c890", "pants": "#4a5240", "shoes": "#2a2a20", "hair": {"style": "short", "color": "#d0d0d0"}, "mustache": True},
     old={"skin": "#f4dcc8", "shirt": "#c86a8a", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#6a4a5a", "hair": {"style": "bun", "color": "#f4f4f4"}, "hat": {"type": "bow", "color": "#c83a4a"}},
     dmom={"skin": "#9a6440", "shirt": "#e0b050", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#6a4a2a", "hair": {"style": "short", "color": "#d8d8d8"}},
     kmom={"skin": "#f0d0b4", "shirt": "#8a6ac8", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#4a3a6a", "hair": {"style": "long", "color": "#d8d0c0"}, "glasses": True})
def SF(day=True, open_=False): return [B(0, -4.0, 9, 4.2, 2.0, 0, "#b8604a"), B(0, -3.9, 9.4, 0.3, 2.3, 4.2, "#e8dcc8"), B(0, -2.96, 2.3, 2.6, 0.1, 0, "#e8dcc8"), *([B(0, -2.9, 1.9, 2.4, 0.06, 0, "#0c0a14")] if open_ else [B(x, -2.9, 0.92, 2.4, 0.08, 0, "#3a5a4a") for x in (-0.48, 0.48)] + [B(x, -2.84, 0.08, 0.4, 0.06, 1.0, "#e0b040") for x in (-0.12, 0.12)]), B(0, -2.95, 3.0, 0.6, 0.08, 2.85, "#f8f0e0"), TXT("SCHOOL", 0, -2.89, 3.15, 2.6, 0.46, "#8a2a2a"), *[(glow(x, -2.96, 1.0, 1.2, 0.06, 1.3, "#ffd070", 0.8) if not day else B(x, -2.96, 1.0, 1.2, 0.06, 1.3, "#8ab8d8")) for x in (-2.6, 2.6)]]
SCH = lambda *p: rue(*SF(), *p); NSC = lambda *p: nrue(*SF(False), *p); OSC = lambda *p: nrue(*SF(False, True), *p)
CLK = lambda t, c="#ff5040": CL(B(0, -1.0, 1.9, 0.9, 0.2, 1.0, "#141418"), TXT(t, 0, -0.88, 1.45, 1.6, 0.6, c))
BEN = lambda x=0, z=-0.6: [B(x, z, 1.9, 0.12, 0.6, 0.42, "#8a5a34"), B(x, z - 0.28, 1.9, 0.5, 0.1, 0.55, "#8a5a34"), B(x - 0.8, z, 0.12, 0.42, 0.5, 0, "#3a3a3a"), B(x + 0.8, z, 0.12, 0.42, 0.5, 0, "#3a3a3a")]
DSK = [B(x, z, 0.9, 0.08, 0.5, 0.72, "#a8743f") for x in (-1.9, 1.9) for z in (-2.4, -3.4)] + [B(x, z, 0.08, 0.72, 0.4, 0, "#4a4a52") for x in (-1.9, 1.9) for z in (-2.4, -3.4)]
NCL = lambda *p, t="4:01": dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#4a5a5e", wall_texture="plaster", floor="#4a3e38", pieces=[B(0, -4.1, 3.6, 1.6, 0.08, 1.0, "#1e3a30"), B(0, -4.12, 3.8, 1.8, 0.06, 0.9, "#6a4a30"), B(0, -4.05, 0.9, 0.36, 0.1, 2.85, "#141418"), TXT(t, 0, -3.98, 3.03, 0.8, 0.26, "#ff5040"), *DSK, *p])
COR = lambda *p: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#5a6a70", wall_texture="plaster", floor="#5a5a62", pieces=[*[B(-3.0 + 0.6 * i, -4.1, 0.54, 1.9, 0.3, 0, ("#3a7a8a", "#4a8a9a")[i % 2]) for i in range(11)], *[B(-2.86 + 0.6 * i, -3.92, 0.05, 0.16, 0.05, 1.0, "#d0d0d0") for i in range(11)], glow(0, -3.4, 2.2, 0.06, 0.3, 3.1, "#d8f0ff", 0.9), *p])
def LOG(*l): return paper(list(l), first="#8a2a2a")
LOOKS = {"SCH": "DAY_SUN", "NSC": "NIGHT", "OSC": "NIGHT", "NCL": "INDOOR_COOL", "COR": "INDOOR_COOL", "CLK": "INDOOR_COOL"}
ZS = dict(SCH=-0.8, NSC=-0.8, OSC=-0.8, NCL=-2.0, COR=-2.0)
FS = "at 0,1.9,-2.8 4.8"
CH = ['''
In this town, never be the last kid at ^school. | SCH()/SUNSET | | FS | hook "DON'T BE LAST" ; bell ; sting@school
The bell rings at three thirty. The doors lock at ^four. | CLK("3:30", "#8affa0") | | at 0,1.45,-1 2.6 | bell@bell ; click@lock ; thud@four
If somebody comes to get you, you go ^home. | SCH() | lea@-.45 happy ; papa@.45 happy | two | chime ; hearts@home
If nobody comes by four… you belong to the ^school. | CLK("4:00") | | at 0,1.45,-1 2.4 | heartbeat@nobody ; sting@school
That's why parents here don't walk to school. They ^run. | rue() | papa@-.5 worried run ; boulanger@.5 worried run | two 1.1 | thud@walk ; boing@run
My neighbor once came in a ^towel. | rue() | papi embarrassed run | up | boing@towel
Nobody laughed. ^He was on time. | rue() | prof@-.5 proud ; maire@.5 proud | two | ding@He

I'm Rosie. I'm nine. My mom has never been ^late. Not once. | SCH() | moi happy wave | up | chime@Rosie ; ding@late
She drives a bus. She knows every red light in this ^town. | rue() | maman proud | up | tick@bus ; ding@town
She's always there. By the gate. At three thirty-^one. | SCH() | maman happy wave | up | hearts@there ; tick
There's an old lady there, too. She sits on a bench, across the ^street. | rue(*BEN()) | old@0,-.4 y.1 smile sit | full 1.1 | tick@lady ; chime@bench
Every day. In the snow, even. I always thought she was waiting for the ^bus. | rue(*BEN())/OVERCAST | old@0,-.4 y.1 sad sit | up | snow ; tick@bus
But there's no bus stop ^there. | rue(*BEN())/OVERCAST | old@0,-.4 y.1 sad sit | cl | heartbeat ; sting@there

On Thursday, I was looking for my ^lunchbox. I'd left it in the art room. | COR() | moi worried look_around | up | tick@lunchbox
The hallway was already ^empty. | COR() | | at 0,1.4,-3.6 4.6 | heartbeat@empty
And I looked up at the ^clock. | COR() | moi shocked | cl | heartbeat ; sting@clock
Three fifty-^nine. | CLK("3:59") | | at 0,1.45,-1 2.2 | tick@Three ; tick ; thud
''', '''
I ran. My lunchbox was going bang, bang, ^bang on my leg. | COR() | moi scared run | full | thud@bang ; thud ; thud@leg
I could see the door. I could see the ^sun behind it. | COR() | moi determined run | up | heartbeat@door ; chime@sun
And I heard the ^lock. | CL(B(0, -1.0, 1.6, 2.4, 0.1, 0.1, "#3a5a4a"), B(0, -0.92, 0.5, 0.7, 0.08, 1.0, "#c0c0c8"), B(0, -0.86, 0.1, 0.24, 0.05, 1.2, "#141418")) | | at 0,1.35,-1 2.2 | click@lock ; thud
^Click. | CLK("4:00") | | at 0,1.45,-1 1.9 | click@Click ; shake@Click ; sting
I pulled. I pushed. I kicked ^it. | COR() | moi angry | cl | thud@pulled ; thud@pushed ; thud@kicked ; shake@kicked
"Mom!" I yelled. "I'm right ^here!" | COR() | moi scared * | cl .9 | heartbeat@Mom ; heartbeat@here
I put my face on the glass. There was nobody by the ^gate. | SCH()/SUNSET | | FS | heartbeat@face ; sting@gate
That's not ^possible. | COR() | moi confused headshake | cl | heartbeat@possible
Then the lights changed. They went kind of ^green. | COR() | moi worried look_around | up | click@lights ; magic@green

"Well," said somebody behind me. "You must be the ^new one." | COR() | finch smile | full | heartbeat@behind ; sting@new
I'd never seen her before. She was tall, and very, very ^clean. | COR() | finch smile | up | tick@tall ; ding@clean
"I'm Miss ^Finch. I teach the evening class." | COR() | finch smile * | cl | chime@Finch ; heartbeat@evening
"My mom's coming," I said. "She's never ^late." | COR() | moi worried * | cl | tick ; heartbeat@late
She tilted her head. She looked really sorry for ^me. | COR() | finch sad | cl .9 | creak@tilted ; heartbeat@me
"Oh, honey," she said. "That's what they ^all say." | COR() | finch sad * | cl .85 | heartbeat@honey ; sting@all
And she opened the door to room ^nine. | CL(B(0, -1.0, 1.6, 2.4, 0.1, 0.1, "#7a5a3a"), B(0, -0.92, 0.5, 0.4, 0.05, 1.6, "#f8f0e0"), TXT("9", 0, -0.88, 1.8, 0.4, 0.34, "#2a2a3a")) | | at 0,1.4,-1 2.4 | creak@door ; thud@nine
There's no room nine in our ^school. | COR() | moi scared | cl .85 | heartbeat ; sting@school
''', '''
There were two kids ^inside. They both looked up at the same time. | NCL() | dot@-.5 bored ; kev@.5 bored | two 1.1 | creak ; sting@inside
"Hi," I said. Nobody said hi. I sat ^down. | NCL() | moi@0 worried sit | full | tick@Hi ; boing@down
The girl next to me had an orange sweater, and really big ^hair. | NCL() | dot neutral | up | tick@orange ; ding@hair
"I'm ^Dot," she whispered. "What year is it?" | NCL() | dot worried * | cl | chime@Dot ; sting@year
I thought she was ^joking. So I told her. | NCL() | moi confused * | cl | boing@joking
She counted on her ^fingers. She ran out of fingers. | NCL() | dot sad | cl .9 | tick@counted ; heartbeat@fingers
"My mom was supposed to come after her ^shift," she said. "It was nineteen seventy-four." | NCL() | dot sad * | cl .85 | heartbeat@shift ; sting@nineteen
The boy in the pink cap had a music player. The kind with a ^tape in it. | NCL() | kev neutral | up | tick@cap ; pop@tape
"^Kev," he said. "Ninety-one. My mom was making spaghetti." | NCL() | kev sad * | cl | tick@Kev ; heartbeat@spaghetti

"Good evening, class," said Miss ^Finch. | NCL() | finch smile * | full | bell@evening
"Good evening, Miss ^Finch," they said. All at once. Like a machine. | NCL() | dot@-.45 bored * ; kev@.45 bored * | two | thud@Finch ; heartbeat@machine
She looked out of the window for a long ^time. | NCL() | finch sad | cl | heartbeat@window ; heartbeat@time
Then she wrote the same thing on the board. The same thing as every ^night. | CL(B(0, -1.0, 2.6, 1.5, 0.06, 0.7, "#1e3a30"), TXT("NOBODY CAME.", 0, -0.94, 1.5, 2.3, 0.3, "#f0f0e8")) | | at 0,1.45,-1 2.6 | tick@wrote ; tick@board ; sting@night
"Nobody ^came." | CL(B(0, -1.0, 2.6, 1.5, 0.06, 0.7, "#1e3a30"), TXT("NOBODY CAME.", 0, -0.94, 1.5, 2.3, 0.3, "#f0f0e8")) | | at 0,1.45,-1 2.1 | thud@Nobody ; thud@came
And they had to copy ^it. A hundred times. | NCL() | kev sad | up | tick@copy ; tick@hundred
I looked at the clock on the wall. Four oh ^one. | CLK("4:01") | | at 0,1.45,-1 2.4 | tick@clock ; tick@one
I copied for what felt like an hour. I looked ^again. | NCL() | moi sleepy | cl | tick ; heartbeat@again
Four oh ^one. | CLK("4:01") | | at 0,1.45,-1 1.9 | thud@one ; sting ; heartbeat
''', '''
"It's always four oh one in ^here," said Dot. "You don't get hungry. You don't get older. You just… wait." | NCL() | dot sad * | cl | tick@four ; heartbeat@hungry ; heartbeat@wait
"What if somebody comes for you ^now?" I asked. | NCL() | moi worried * | cl | tick@comes ; heartbeat@now
Kev laughed. It wasn't a happy ^laugh. "Nobody comes, new girl. Read the board." | NCL() | kev angry * | up | boing@laugh ; thud@board
But my mom drives a ^bus. I know about being on time. And something was bugging me. | NCL() | moi think | up | tick@bus ; ding@bugging
When I'd passed the art room, it had its own clock. A little one. Shaped like a ^cat. | CL(B(0, -1.0, 0.9, 0.9, 0.1, 1.0, "#e8923a"), B(-0.34, -1.0, 0.22, 0.24, 0.1, 1.88, "#e8923a"), B(0.34, -1.0, 0.22, 0.24, 0.1, 1.88, "#e8923a"), B(0, -0.94, 0.62, 0.62, 0.04, 1.14, "#f8f4e8"), B(-0.113, -0.9, 0.27, 0.045, 0.03, 1.49, "#2a2a2a", rz=-30), B(0.08, -0.9, 0.19, 0.055, 0.03, 1.39, "#c8323a", rz=-25)) | | at 0,1.45,-1 2.3 | tick@passed ; boing@cat
And the cat said three ^fifty. | CL(B(0, -1.0, 0.9, 0.9, 0.1, 1.0, "#e8923a"), B(-0.34, -1.0, 0.22, 0.24, 0.1, 1.88, "#e8923a"), B(0.34, -1.0, 0.22, 0.24, 0.1, 1.88, "#e8923a"), B(0, -0.94, 0.62, 0.62, 0.04, 1.14, "#f8f4e8"), B(-0.113, -0.9, 0.27, 0.045, 0.03, 1.49, "#2a2a2a", rz=-30), B(0.08, -0.9, 0.19, 0.055, 0.03, 1.39, "#c8323a", rz=-25)) | | at 0,1.45,-1 1.8 | tick ; sting@fifty
The hallway clock was ten minutes ^fast. | CLK("4:00") | | at 0,1.45,-1 2.3 | thud@ten ; sting@fast
My mom wasn't late. The school ^cheated. | NCL() | moi angry | cl .85 | heartbeat@late ; thud@cheated ; shake@cheated

"Miss Finch? Can I go to the ^bathroom?" | NCL() | moi smile point_up * | up | ding ; boing@bathroom
Nobody had asked her that since nineteen ^eighty-two. She didn't know what to say. | NCL() | finch confused | up | tick@asked ; boing@since
So I went. And I didn't go to the ^bathroom. | COR() | moi smug tiptoe | full | tick ; ding@bathroom
Down at the end of the hall, there was a little ^light. | COR() | moi worried | up | heartbeat@hall ; magic@light
It was Mister ^Otis. The janitor. He's always been there. I mean, always. | COR() | otis worried sweep | full | thud@Otis ; heartbeat@always
"You shouldn't be out of ^class," he said. He didn't sound like he meant it. | COR() | otis sad * | cl | tick ; heartbeat@class
"The clock's ^wrong," I said. "Isn't it?" | COR() | moi determined * | cl | thud@wrong ; heartbeat
He stopped ^sweeping. | COR() | otis shocked | cl | heartbeat@stopped ; tick
He looked left. He looked right. And he took a ^book out of his coat. | COR() | otis worried hold h=book | up | tick@left ; tick@right ; sting@book
"I've been waiting forty years," he said, "for somebody to ^ask me that." | COR() | otis cry * | cl .9 | heartbeat@forty ; hearts@ask
''', '''
It was a list. Every page was a ^list. | COR() | moi confused hold h=book | up | tick@list ; tick@page
"I sweep the front steps," he said. "So I see who ^comes." | COR() | otis sad * | cl | tick@sweep ; heartbeat@comes
I found Dot. Nineteen seventy-^four. | LOG("DOT, 1974", "MOTHER CAME", "3:58") | | at 0,1.4,-1.0 2.7 | tick@Dot ; sting@Nineteen
"Mother came. Three ^fifty-eight. She was running. Doors were locked." | LOG("DOT, 1974", "MOTHER CAME", "3:58") | | at 0,1.4,-1.0 2.3 | heartbeat@Mother ; thud@running ; click@locked
And underneath: "Came back the next ^day. Came back the next day." It went on for nine pages. | COR() | moi cry | cl | heartbeat@next ; heartbeat ; sting@nine
I found Kev. "Mother came. Three fifty-five. She had a ^spoon in her hand." | LOG("KEV, 1991", "MOTHER CAME", "3:55") | | at 0,1.4,-1.0 2.5 | tick@Kev ; heartbeat@came ; boing@spoon
Somebody came for every ^one of them. | COR() | moi shocked | cl .9 | heartbeat ; sting@one
They'd all been sitting there, all those years, writing that nobody ^did. | NCL() | dot@-.45 sad ; kev@.45 sad | two | heartbeat@years ; heartbeat@did
"Why didn't you ^tell them?" I said. | COR() | moi angry * | cl | thud@tell
"I tried. Kids don't listen to a ^janitor. And I'm not allowed in room nine." | COR() | otis sad * | cl | heartbeat@tried ; tick@nine

Then I turned to the very first ^page. | LOG("FIRST PAGE") | | at 0,1.4,-1.0 2.4 | tick ; heartbeat@page
It was so old that it was ^brown. "Nineteen fifty-eight. Eleanor. Mother came. Three fifty-nine." | LOG("ELEANOR", "1958", "MOTHER CAME", "3:59") | | at 0,1.4,-1.0 2.6 | tick@brown ; heartbeat@Eleanor ; sting@Three
"Who's ^Eleanor?" I asked. | COR() | moi confused * | cl | tick@Eleanor
Mister Otis looked down the hall. At the door of room ^nine. | COR() | otis sad | cl | heartbeat@hall ; sting@nine
"She was the first one," he said. "She waited so long, she thought somebody ought to look after the ^others." | COR() | otis sad * | cl .9 | heartbeat@first ; heartbeat@others
"So she grew up. All by ^herself. She's the only one who ever did." | COR() | otis cry * | cl .85 | heartbeat@grew ; heartbeat@herself
And I heard the heels in the hallway. Tick. ^Tock. | COR() | finch angry walk | full | thud@heels ; thud@Tick ; thud@Tock
"^Rosie," said Miss Finch. "That is not the bathroom." | COR() | finch angry * | cl .85 | sting@Rosie ; boing@bathroom
''', '''
She walked me back. Her hand was really ^cold. | COR() | finch@-.4 angry walk ; moi@.4 scared walk | two 1.1 | thud@walked ; heartbeat@cold
"You're going to write it two hundred ^times," she said. | NCL() | finch angry * | up | thud@two ; tick@times
So I went to the board. I picked up the ^chalk. | NCL() | moi determined | up | tick@board ; tick@chalk
And I wiped off the word "^nobody." | CL(B(0, -1.0, 2.6, 1.5, 0.06, 0.7, "#1e3a30"), TXT("CAME.", 0.55, -0.94, 1.5, 1.1, 0.3, "#f0f0e8"), B(-0.55, -0.95, 1.1, 0.4, 0.01, 1.3, "#3a5a4c")) | | at 0,1.45,-1 2.6 | thud@wiped ; sting@nobody
"Your mom ^came, Dot," I said. "Three fifty-eight. She was running." | NCL() | moi cry * | cl | heartbeat@came ; hearts@running
Dot's pencil ^stopped. | NCL() | dot shocked | cl .9 | tick ; heartbeat@stopped
"She came back the next day. She came back for ^nine years." | NCL() | moi cry * | cl .9 | heartbeat@next ; hearts@nine
"She was wearing her ^work shoes," said Dot, really quietly. "I heard them. I heard them on the steps. I thought I made it up." | NCL() | dot cry * | cl .85 | heartbeat@shoes ; thud@heard ; thud@steps ; hearts@up
"Kev. Three fifty-five. She had a spoon in her ^hand." | NCL() | moi cry * | cl | tick@Kev ; heartbeat@hand
Kev pulled his cap down over his ^face. | NCL() | kev cry | cl .9 | heartbeat@cap ; hearts@face

"Stop it," said Miss Finch. "That's not ^true. Nobody came. Nobody ever comes." | NCL() | finch scared * | cl | thud@Stop ; sting@true ; heartbeat@comes
And the clock on the wall went ^tick. | CLK("4:02") | | at 0,1.45,-1 2.3 | tick@clock ; thud@tick ; shake@tick
Four oh ^two. | CLK("4:02") | | at 0,1.45,-1 1.9 | ding@two ; magic@two
"Nineteen fifty-eight," I ^said. "Eleanor." | NCL() | moi cry * | cl .85 | heartbeat ; sting@Eleanor
Miss Finch dropped the ^chalk. | NCL() | finch shocked | cl .85 | thud@dropped ; tick@chalk
"Your mom came at three fifty-^nine." | NCL() | moi cry * | cl .8 | heartbeat@mom ; hearts@came
''', '''
She sat down on one of the little ^chairs. She didn't fit. | NCL() | finch@0 cry sit | full | thud@down ; boing@fit
"I heard the bell," she said. "I heard the lock. I was one ^minute late. I'd gone back for my mittens." | NCL() | finch@0 cry sit * | cl | bell@bell ; click@lock ; heartbeat@minute ; hearts@mittens
"You weren't late," I said. "The clock was ^fast." | NCL() | moi sad * | cl | heartbeat ; ding@fast
And for a second, she wasn't tall at ^all. She was nine. | NCL() | finchk@0 cry | up | magic@second ; sparkles@all ; heartbeat@nine

The whole school started to ^shake. | COR() | otis@0 shocked look_around | full | shake@shake ; thud@shake ; creak
Four oh five. Four ^thirty. Six. The numbers were spinning. | CLK("6:47") | | at 0,1.45,-1 2.2 | tick@five ; tick@thirty ; tick@Six ; flash@spinning
"It's catching up!" yelled Mister Otis. "Go! ^Go!" | COR() | otis happy point * | up | thud@up ; bell@Go
We ran. Dot. Kev. Me. The lockers were ^slamming behind us. | COR() | dot@-.85 determined run ; moi@0 determined run ; kev@.85 determined run | two 1.15 | thud@ran ; thud@Dot ; thud@Kev ; shake@slamming
I looked ^back. | COR() | moi worried | cl | heartbeat@back
Miss Finch was standing in the doorway of room nine. She wasn't ^moving. | NCL() | finch sad | full | heartbeat@standing ; heartbeat@moving
"It's been so long," she said. "There's nobody ^out there for me." | NCL() | finch cry * | cl | heartbeat@long ; sting@out
And I thought about a ^bench. | COR() | moi think | cl | tick@thought ; ding@bench
Every day. In the ^snow, even. No bus stop. | rue(*BEN())/OVERCAST | old@0,-.4 y.1 sad sit | up | snow ; heartbeat@snow ; sting@bus
"What did your mom look like?" I ^said. | COR() | moi shocked * | cl .85 | heartbeat@look
"She always wore a red ^bow," said Miss Finch. | NCL() | finch cry * | cl .85 | heartbeat@red ; hearts@bow
I grabbed her ^hand. "Eleanor," I said. "RUN." | COR() | moi determined reach * | cl .85 | thud@hand ; bell@RUN ; shake@RUN
''', '''
The doors blew ^open. It was night. It smelled like rain. | OSC() | | FS | thud@open ; flash@open ; magic@rain
And there was a bus parked right across the ^sidewalk, with its doors open. | nrue(B(0, -2.0, 4.6, 1.9, 1.5, 0.35, "#f0b020"), *[glow(x, -1.22, 0.7, 0.6, 0.04, 1.3, "#fff0c0", 0.7) for x in (-1.7, -0.8, 0.1)], B(1.5, -1.22, 0.8, 1.6, 0.04, 0.45, "#1a1a20"), *[B(x, -1.24, 0.6, 0.6, 0.2, 0, "#16161a") for x in (-1.4, 0.7)]) | | at 0,1.3,-1.4 4.4 | thud@bus ; boing@sidewalk
"I was here at three ^fifty-one!" yelled my mom. She had a crowbar. "I've been hitting that door for five hours!" | nrue() | maman angry * | up | thud@crowbar ; thud@hitting ; hearts@hours
She hugged me so hard that my lunchbox ^broke. | nrue() | maman@-.4 cry hug ; moi@.4 cry hug | two | hearts@hugged ; boing@broke
Dot's mom lives two streets away. She's seventy-nine. She still had her ^work shoes on. | nrue() | dot@-.45 cry hug ; dmom@.45 cry hug | two | heartbeat@streets ; hearts@shoes
Kev's mom opened the door. She looked at him for a really long ^time. | nrue() | kmom@.45 shocked ; kev@-.45 cry | two | creak@door ; heartbeat@time
"It's ^cold," she said. "I'll heat it up." | nrue() | kmom cry * | cl | heartbeat@cold ; hearts@heat
It was ^spaghetti. | KIN() | kev cry eat | up | boing@spaghetti ; hearts@spaghetti

And across the street, there was a ^bench. | nrue(*BEN()) | old@0,-.4 y.1 sad sit | full 1.1 | heartbeat@street ; heartbeat@bench
Miss Finch stopped in the middle of the ^road. | nrue() | finch scared | full | heartbeat@road
The old lady stood up. It took her a ^while. She's ninety-four. | nrue() | old shocked | up | creak@stood ; heartbeat@while ; heartbeat
"You're ^late," she said. | nrue() | old cry * | cl | heartbeat@late
"I forgot my ^mittens, Mama." | nrue() | finch cry * | cl .85 | hearts@mittens ; heartbeat@Mama
And the old lady opened her purse. And she took them ^out. | nrue() | old@-.45 cry give ; finch@.45 cry | two | tick@purse ; hearts@out ; chime

There's a new clock at school now. It's shaped like a ^cat. | ECO() | prof@-.45 smile ; otis@.45 happy | two | tick@clock ; boing@cat
And Mister Otis eats lunch at our ^table. | KI() | otis@-.8 happy ; moi@0 happy ; maman@.8 happy | two 1.1 | hearts@table ; ding
So if you're ever sitting somewhere, thinking that nobody ^came… | SCH()/SUNSET | moi@0,0 sad sit | full | heartbeat@somewhere ; heartbeat@came
Check the ^clock. | CLK("3:50", "#8affa0") | | at 0,1.45,-1 2.3 | tick@Check ; ding@clock
Somebody's on their ^way. | SCH()/GOLDEN | maman happy run | up | hearts@way ; chime
Subscribe. And tell me: who always came to get ^you? | SCH()/GOLDEN | moi@-.4 happy wave ; maman@.4 happy | two | "WHO CAME FOR YOU?"@who ; hearts@you ; bell@Subscribe
''']
CAST["gusx"] = {"skin": "#f8dcc4", "shirt": "#6a7a5a", "shirt_detail": "plain", "shirt2": "#ffffff", "pants": "#4a4a3a", "hair": {"style": "bowl", "color": "#5a4a3a"}, "kid": True}
run = chapters("school", CH, "In this town, never be the last kid at school 🏫 | Full Story")
