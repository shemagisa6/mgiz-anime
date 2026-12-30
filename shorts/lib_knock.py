import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#e0a878", "shirt": "#e8433a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#2a3a6a", "shoes": "#ffd23a", "hair": {"style": "ponytail", "color": "#5a2a1a"}, "hat": {"type": "headband", "color": "#ffd23a"}}, ("#5a2a1a", "long", "#5a9ac8"))
CAST["boo"] = {"skin": "#e0a878", "shirt": "#4a9ad8", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#7a5a3a", "shoes": "#e8433a", "hair": {"style": "messy", "color": "#5a2a1a"}, "kid": True, "scale": .74, "fscale": .84}
CAST["dot"] = {"skin": "#c8c4d4", "shirt": "#7a5a9a", "shirt_detail": "overalls", "shirt2": "#4a4060", "pants": "#4a4060", "shoes": "#e88ab0", "hair": {"style": "bob", "color": "#e8e4f0"}, "hat": {"type": "cap", "color": "#ffc83a"}, "kid": True}
CAST["umb"] = {"skin": "#c0bccc", "shirt": "#5a6a5a", "shirt_detail": "vest", "shirt2": "#3a4a3a", "pants": "#4a4440", "shoes": "#c86a8a", "hair": {"style": "bald"}, "beard": "#f0f0f4", "hat": {"type": "cap", "color": "#ffc83a"}}
CAST["una"] = {"skin": "#ccc4d0", "shirt": "#a85a7a", "shirt_detail": "apron", "shirt2": "#e8dce4", "pants": "#4a4060", "shoes": "#8ab8e8", "hair": {"style": "bun", "color": "#dcd8e4"}}
CAST["moih"] = dict(CAST["moi"], hat={"type": "helmet", "color": "#8a94a4"})
DRUM = lambda x=0, z=0: [B(x, z, .9, .8, .5, .05, "#e8433a"), B(x, z + .26, .74, .64, .03, .13, "#f8f4ea"), B(x - .62, z + .1, .46, .3, .4, .55, "#ffd23a"), B(x - .62, z + .1, .48, .04, .42, .85, "#f8f4ea"), B(x + .62, z + .1, .46, .3, .4, .55, "#3a9ae8"), B(x + .62, z + .1, .48, .04, .42, .85, "#f8f4ea"), B(x - 1.0, z - .1, .05, 1.3, .05, 0, "#8a8a92"), B(x - 1.0, z - .1, .6, .04, .5, 1.3, "#e8c040"), B(x - .62, z + .1, .06, .55, .06, 0, "#8a8a92"), B(x + .62, z + .1, .06, .55, .06, 0, "#8a8a92")]
POT = lambda x, z=-2.4: [B(x, z, .26, 3.0, .26, 0, "#7a5230"), B(x, z, .7, .2, .4, 2.75, "#5a3a20")]
def UND(*p, posts=(-2.1, -.8, .8, 2.1)):
    return wall("#5a4438", B(0, -2.4, 7.5, .3, 1.6, 2.95, "#4a3426"), *[q for x in posts for q in POT(x)], *[glow(x, -2.2, .2, .26, .2, 2.0, "#ffc860", .9) for x in (-1.45, 1.45)], *p, night=True)
def BAL(x, z=0, rz=0): return [B(x, z, .07, 1.5, .07, .5, "#c89a5a", rz=rz), B(x, z, .5, .22, .18, 1.95, "#e8c04a", rz=rz)]
TRAP = lambda *p: wall("#6a7aa8", B(0, -.9, 1.3, .03, 1.0, .005, "#0a0a10"), B(0, -1.55, 1.3, 1.0, .08, 0, "#8a5a32"), *p, night=True)
SQL = lambda *p: nplace(*[B(-3 + .62 * i, .4 + .16 * (i % 2), .66, .02, .13, .005, "#0a0a10", ry=(18 if i % 2 else -18)) for i in range(11)], *p)
TAP = lambda *p: wall("#7a3a3a", B(0, -1.8, 3.6, .04, 2.0, .0, "#c8323a"), B(0, -1.8, 3.2, .045, 1.6, .0, "#e8c04a"), *p)
LET = lambda *p: wall("#7a3a3a", *[B(-1.7 + .38 * (i % 10), -2.4 + .34 * (i // 10), .32, .03, .22, .01 + .02 * (i % 3), ("#f8f4e0", "#f0e4c8", "#fffaf0")[i % 3], ry=(i * 37) % 50 - 25) for i in range(50)], *p)
LTR = lambda *l: paper(list(l), size=.28)
VAL = lambda x, z, c="#8a5a3a": [B(x, z, .7, .5, .25, 0, c), B(x, z, .24, .1, .06, .5, "#3a2a1a"), B(x, z + .13, .7, .06, .02, .22, "#e8c04a")]
DOG = lambda x, z: [B(x, z, .36, .3, .7, .22, "#c8925a"), B(x, z + .42, .36, .34, .32, .42, "#c8925a"), B(x, z + .62, .18, .14, .12, .46, "#f0dcc0"), B(x, z + .69, .08, .06, .03, .54, "#16161c"), *[B(x + a, z + .59, .06, .07, .02, .62, "#16161c") for a in (-.09, .09)], *[B(x + a, z + .4, .08, .26, .16, .48, "#8a5a32") for a in (-.22, .22)], *[B(x + a, z + b, .1, .24, .1, 0, "#a8743f") for a in (-.12, .12) for b in (-.26, .26)]]
LOOKS = {"UND": "INDOOR_WARM", "TRAP": "INDOOR_COOL", "SQL": "NIGHT", "TAP": "INDOOR_WARM", "LET": "INDOOR_WARM", "LTR": "INDOOR_WARM", "FLO": "INDOOR_COOL", "RUL": "INDOOR_WARM"}
ZS = {"UND": -1.2, "TRAP": -.9, "SQL": -.2, "TAP": -1.8, "LET": -1.0}
FLO = lambda *p: wall("#5a6a98", *p, night=True)
def RUL(): return wall("#c8d8b8", B(0, -1.0, 2.6, 1.5, .06, .8, "#c8323a"), B(0, -.98, 2.4, 1.3, .05, .9, "#fff8f0"), TXT("DON'T", 0, -.93, 1.75, 2.0, .42, "#c8323a"), TXT("KNOCK BACK", 0, -.93, 1.25, 2.2, .36, "#2a2a3a"))
CH = ['''
In this town, something knocks on the floor. From ^underneath. | FLO() | moi scared | up | hook "KNOCK. KNOCK." ; thud@something ; thud@floor ; sting@underneath ; shake@underneath
It's every night, at ^nine. It's always been every night, at nine. | nplace(hour=9, minute=0) | | HORL | bell@night ; heartbeat@nine ; thud@always
We've got one rule about it. It's painted on the wall at school. ^Don't knock back. | RUL() | | at 0,1.5,-1 3.2 | tick@rule ; sting@knock
And we've got a lot of ^carpets. | HAL(*[B(0, -1.6, 3.0 - .1 * i, .07, 1.9 - .05 * i, .07 * i, ("#c8323a", "#3a6ab8", "#e8b03a", "#4a9a5a", "#9a4ab8")[i % 5]) for i in range(7)]) | | at 0,.6,-1.4 3.2 | boing@carpets
Nobody knows what it is. My grandpa says that it's ^pipes. He says it very, very quickly. | HAL() | papi worried * | cl | heartbeat@Nobody ; boing@pipes ; tick@quickly
And it was only ever a few knocks. You'd get used to it. You'd turn the ^TV up. | HAL() | papa bored | up | thud@few ; click@TV
But last Monday, it was ten. It was exactly ten. And they were ^angry. | FLO(B(.9, -2.0, .5, .9, .5, 0, "#a86a3a"), glow(.9, -2.0, .22, .3, .22, .95, "#ffe0a0", .8)) | | at .3,.7,-1.6 2.8 | thud@Monday ; thud@ten ; thud@exactly ; shake@angry
My brother counted them on his fingers. And then he looked at his toes, just in ^case. | LITH() | boo worried | up | thud@counted ; boing@toes ; heartbeat@case
On Tuesday, it was ^nine. | LITH() | moi worried | up | thud@Tuesday ; thud ; heartbeat@nine
And on Wednesday, it was ^eight. | LITH() | moi scared | cl | thud@Wednesday ; sting@eight
I'm not very good at math. But I know what a ^countdown is. | rue() | moi scared * | cl | boing@math ; sting@countdown ; heartbeat

I'm Nell. I'm twelve. I play the drums. I'm really good. I'm also really, really ^loud. | rue(*DRUM(0, .75)) | moi happy cheer | full | thud@drums ; thud@good ; thud@loud ; shake@loud
This is my brother, Boone. He's seven. He isn't scared of anything, except ^soup. | rue() | boo smug hands_hips | up | ding@Boone ; boing@soup
''', '''
So there was a big ^meeting. | place() | maire@0,0 worried talk ; mamie@-1.6,-1.5 worried ; boulanger@-.85,-2.0 worried ; prof@.85,-2.0 worried ; lea@1.6,-1.5 worried | full:maire 1.15 | bell@meeting ; pop
"It's pipes," said the ^mayor. | rue() | maire embarrassed * | cl | boing@pipes
"Pipes can't ^count," I said. | rue() | moi angry * | cl | sting@count
And everybody went very quiet. And then everybody went very ^mad. | rue() | boulanger@-.5 scared ; prof@.5 scared | two | heartbeat@quiet ; boing@mad
The baker nailed his floor down. It was already a ^floor. | SHOP() | boulanger determined sweep | up | thud@nailed ; thud@down ; boing@already
My best friend said that it was giant ^moles. She'd made a very big mousetrap. | rue() | lea amazed * | cl | sting@giant ; boing@mousetrap
My teacher slept in a ^tree. | foret()/MORNING | prof@0,-.4 sleepy | full | creak@slept ; boing@tree
And a man on our street was selling ^floor helmets. I don't know what they do. I've got two. | rue() | moih embarrassed | up | ding@selling ; boing@helmets ; tick@two

And then the mayor had an ^idea. "It's trying to scare us," he said. "So we'll scare it ^back." | rue() | maire proud point_up * | up | ding@idea ; sting@scare
So on Thursday, at nine o'clock, the whole town came out, and we ^stamped. | nplace() | moi@0,0 determined stomp ; mamie@-1.6,-1.5 angry stomp ; boulanger@-.85,-2.0 angry stomp ; prof@.85,-2.0 angry stomp ; lea@1.6,-1.5 angry stomp | full:moi 1.15 | thud@Thursday ; thud@town ; thud@stamped ; shake@stamped
We had pans. We had a tuba. I did my best ever ^solo. | nrue(*DRUM(0, .75)) | moi laugh cheer | full | ding@pans ; boing@tuba ; thud@best ; thud@solo ; shake@solo
We were so loud that a ^window broke. | nrue() | maire laugh cheer | up | shake@loud ; click@broke
And then we stopped. And we ^listened. | nrue() | moi@-.5 worried ; boo@.5 worried | two | heartbeat@stopped ; heartbeat@listened
^Seven. | SQL() | | at 0,.5,.3 3.4 | thud ; shake ; thud@Seven
And then a crack went all the way across the ^square. | SQL() | | at 0,.3,.4 2.6 | creak@crack ; sting@square ; shake@across
It went right between the mayor's ^feet. He's never been so still in his life. | nrue() | maire shocked | full | creak@right ; heartbeat@feet ; boing@still
''', '''
On Friday, it was six. And the clock tower was ^leaning. | nplace(hour=9, minute=1, rz=6) | | HORL | thud@Friday ; creak@tower ; sting@leaning
And I found Boone lying on the kitchen floor. He had a glass against his ^ear. | KIN() | boo surprised | cl | boing@lying ; tick@ear
"It's ^talking," he said. | KIN() | boo amazed * | cl .85 | sting@talking
"What's it ^saying?" I said. | KIN() | moi scared * | cl | heartbeat@saying
"It's saying a ^bad word," he said. | KIN() | boo happy * | cl | boing@bad
So I put my ear on the floor, too. And I heard ^somebody. | KIN() | moi confused | cl | heartbeat@ear ; heartbeat@somebody
They were ^sighing. | KIN() | moi surprised | cl .8 | sting@sighing
And I thought: monsters don't sigh like ^that. My mom sighs like that. | KIN() | maman bored cross_arms | up | tick@monsters ; boing@mom

So that night, I did the thing that you ^can't do. | LITH() | moi determined | up | heartbeat@night ; sting@thing
I ^knocked back. Just once. | FLO() | moi scared knock | up | thud@knocked ; heartbeat@once
And there was nothing. There was just my heart. And ^then, very softly, there was this. | LITH() | moi scared | cl | heartbeat@nothing ; heartbeat@heart ; tick@softly
^Knock. Knock, knock, knock. Knock. | FLO(B(0, -1.4, 1.6, .02, 1.0, .005, "#6a4a30")) | | at 0,.3,-1.2 2.2 | thud ; thud ; thud ; tick ; thud
And it ^stopped. You know the one. There's two more. It just left them off. | LITH() | moi confused | up | heartbeat@stopped ; tick@two ; boing@left
And I'm a drummer. I ^can't leave that. Nobody could leave that. | LITH() | moi worried | cl .85 | heartbeat@drummer ; tick@leave
Knock, ^knock. | FLO() | moi determined knock | up | thud ; thud@knock
And a voice under my bed said, "Oh, for goodness' ^sake. So you ^can hear us." | LITH() | moi shocked | cl | sting@voice ; heartbeat@sake ; shake@hear
''', '''
And a square of my floor went ^up. | TRAP() | | at 0,.5,-1.0 2.6 | creak@square ; sting@up
And a girl climbed out. She had a yellow cap, and she was wearing ^slippers. | TRAP() | dot bored | full | thud@climbed ; tick@cap ; boing@slippers
"Are you the one with the ^drums?" she said. | TRAP() | dot angry * | cl | sting@drums
"^Maybe," I said. | FLO() | moi embarrassed * | cl | boing@Maybe
"I'm Dot," she said. "I live downstairs. I've got a ^list." | TRAP() | dot bored * | up | ding@Dot ; tick@list
And she let go of the end of it, and it rolled out of the ^door. | TRAP(B(.0, .1, .42, .02, 2.4, .02, "#f8f4e0"), B(0, 1.3, .42, .16, .16, .02, "#fffaf0")) | dot@0,-1.0 smug hold | full | pop@let ; creak@rolled ; boing@door
Moving the couch. Moving the couch ^back. The parade. | LTR("THE COUCH.", "THE COUCH, AGAIN.", "THE PARADE.") | | at 0,1.5,-1 3.7 | tick@couch ; tick@back ; thud@parade
Nineteen seventy-four. The ^elephant. | LTR("1974.", "THE ELEPHANT.", "WHY?") | | at 0,1.5,-1 3.7 | thud ; boing@elephant ; shake@elephant
The drums. The drums. The drums. The ^drums. | LTR("THE DRUMS.", "THE DRUMS.", "THE DRUMS.", "THE DRUMS.") | | at 0,1.5,-1 3.5 | thud ; thud ; thud ; thud@drums

"I haven't slept," said Dot, "since you were ^nine." | TRAP() | dot sleepy * | cl | heartbeat@slept ; sting@nine
"So you're not a ^monster?" said Boone. He looked really disappointed. | FLO() | boo sad * | cl | boing@monster
"I'm your ^neighbor," said Dot. "We've been banging on the ceiling. For a hundred years." | TRAP() | dot angry * | cl .85 | thud@neighbor ; thud@banging ; sting@hundred
"What did you ^think it was?" she said. | TRAP() | dot confused * | cl | tick@think
Behind her, a very small voice said, "Ask them about the ^tuba." | TRAP() | dot sleepy | full | tick@small ; boing@tuba
"^Pipes," I said. | FLO() | moi embarrassed * | cl | boing@Pipes
''', '''
And we went ^down. | TRAP() | moi@-.45,-.4 amazed ; boo@.45,-.3 happy | two | creak@went ; magic@down
There's a whole town under our town. It's got streets. It's got a bakery. It's all lit with tiny little ^lamps. | UND(*[glow(-3 + .6 * i, -2.85, .16, .16, .05, 1.1 + .5 * (i % 3), "#ffd880", 1.0) for i in range(11)]) | | at 0,1.6,-1.8 4.4 | magic@whole ; chime@bakery ; magic@lamps
"Mind your ^head," said Dot. "That's the swimming pool." | UND(B(0, -2.0, 2.6, .5, 1.4, 2.5, "#4aa8e0")) | dot smug point_up * | full | tick@head ; boing@pool
And everybody ^whispers. And everybody's in slippers. | UND() | una@-.45 worried ; umb@.45 sleepy | two | tick@whispers ; boing@slippers
And every single one of them was carrying a ^broom. | UND(*BAL(-1.05, -1.0), *BAL(.0, -1.5), *BAL(1.05, -1.0)) | una@-.5 bored ; umb@.5 bored | two 1.75 | sting@single ; boing@broom
"So ^that's the knocking," I said. | UND() | moi amazed * | cl | ding@knocking
"We ask nicely," said Dot. "Every night, at nine. That's ^bedtime." | UND() | dot sleepy * | cl | thud@ask ; tick@bedtime
"But why's it a ^countdown?" I said. "What happens at zero?" | UND() | moi worried * | cl | heartbeat@countdown ; sting@zero
And Dot looked at her slippers. "We're ^leaving," she said. "We've found a place under a library." | UND(*VAL(-.9, -.9), *VAL(1.0, -.8, "#4a6a8a")) | dot sad | up | heartbeat@slippers ; sting@leaving ; chime@library

And I'm really sorry, but I thought: ^good. | UND() | moi smile | cl | ding@good
And then I looked ^up. | UND() | moi surprised | cl .85 | heartbeat@up
And there were posts. There were hundreds of ^posts. And there was somebody leaning on every one. | UND(posts=(-2.6, -1.7, -.8, .8, 1.7, 2.6)) | umb@0,-1.6 determined hold_up | full 1.1 | creak@posts ; sting@hundreds ; heartbeat@leaning
"That's your ^bakery, dear," said an old man. "She's heavy on a Sunday." | UND() | umb smile hold_up * | up | creak@bakery ; boing@Sunday
"Who holds it up when you ^leave?" I said. | UND() | moi scared * | cl | heartbeat@holds ; sting@leave
And nobody said ^anything. They're very polite. | UND() | una@-.45 embarrassed ; umb@.45 embarrassed | two | heartbeat@nobody ; creak@polite
''', '''
I ran back up, and I told ^everybody. | place() | moi@0,0 scared talk ; mamie@-1.6,-1.5 confused ; boulanger@-.85,-2.0 confused ; prof@.85,-2.0 confused ; lea@1.6,-1.5 confused | full:moi 1.15 | thud@ran ; heartbeat@everybody
"There's nobody ^down there," said the mayor. "And if there was, they should've ^written." | rue() | maire smug cross_arms * | up | boing@nobody ; tick@written
"There's a hundred and six," I said. "And one of them's holding up your ^bathtub." | rue() | moi angry * | cl | tick@hundred ; boing@bathtub
"They ^did write," said a little voice. It was Boone. He was lifting up the mayor's carpet. | TAP() | boo surprised | full | sting@write ; creak@lifting
I told you about the carpets. The mayor's got ^eleven. | TAP(*[B(0, -1.8, 3.0 - .1 * i, .05, 1.5 - .05 * i, .04 + .05 * i, ("#3a6ab8", "#e8b03a", "#4a9a5a", "#9a4ab8")[i % 4]) for i in range(8)]) | | at 0,.5,-1.5 3.2 | tick@carpets ; boing@eleven
And under them, there were letters. There were hundreds and hundreds of ^letters. They'd been pushing them up through the cracks. | LET() | | at 0,.4,-1.7 3.0 | pop@under ; sting@letters ; heartbeat@cracks
The first one was from ^1923. | LTR("DEAR UPSTAIRS,", "SO SORRY", "TO BOTHER YOU.") | | at 0,1.5,-1 3.7 | magic@first ; tick@1923
"Dear ^Upstairs," it said. "So sorry to bother you." | LET() | moi sad * | cl | hearts@Dear ; heartbeat@sorry
"Dear Upstairs. We loved the song. Is it a very ^long song?" | LTR("DEAR UPSTAIRS,", "WE LOVED THE SONG.", "IS IT LONG?") | | at 0,1.5,-1 3.7 | chime@song ; boing@long
"Dear Upstairs. Is the ^elephant all right?" | LTR("DEAR UPSTAIRS,", "IS THE ELEPHANT", "ALL RIGHT?") | | at 0,1.5,-1 3.7 | thud@elephant ; hearts@right
"Dear Upstairs. Happy New Year. Please ^stop." | LTR("DEAR UPSTAIRS,", "HAPPY NEW YEAR.", "PLEASE STOP.") | | at 0,1.5,-1 3.7 | chime@Happy ; boing@stop

And the last one was from that ^morning. It only had two words on it. | LET() | boo sad | up | heartbeat@last ; sting@words
"Goodbye, ^Upstairs." | LTR("GOODBYE,", "UPSTAIRS.") | | at 0,1.5,-1 3.2 | heartbeat ; sting@Upstairs
The mayor sat down on the ^floor. And then he got up again, very quickly, and he said "sorry" to it. | LET() | maire cry | up | thud@sat ; boing@quickly ; hearts@sorry
And that night, there was only ^one knock left to go. | nplace(hour=9, minute=2, rz=9) | | HORL | thud@night ; sting@one ; creak
''', '''
So how do you make a whole town ^quiet? | rue() | moi determined * | cl | tick@town ; heartbeat@quiet
You start with ^socks. | rue() | boo proud | up | ding@socks
Grandma knitted four hundred pairs in a day. She did the ^horse. | HAL() | mamie determined | up | tick@knitted ; ding@hundred ; boing@horse
We put a pillow in the ^bell. We put butter on every door. | KI() | boulanger smile hold h=bread | up | pop@pillow ; tick@bell ; boing@butter
The baby next door went to stay with her aunt. We had a long talk with the ^dog. | rue(*DOG(.55, .2)) | moi@-.4 determined talk | full | pop@baby ; boing@dog
And the tuba went into the ^lake. Everybody felt a lot better after that. | champ(B(0, -4, 14, .04, 6, .01, "#3a8ad8"), B(.6, -2.2, .5, .7, .5, .0, "#e8c04a"), B(.6, -2.2, .8, .16, .8, .7, "#f0d060")) | maire@-.8,-.6 happy wave | full | boing@tuba ; pop@lake ; chime@better
And then there was only ^me. | rue(*DRUM(0, .75)) | moi sad | full | heartbeat@only ; sting@me
I carried them out to the shed, one drum at a time. And I shut the ^door. | rue() | moi cry | up | thud@carried ; creak@shut ; heartbeat@door
And my fingers wouldn't stop ^tapping. I had to sit on them. | HAL() | moi sad sit | full | tick@fingers ; tick@stop ; tick@tapping ; boing@sit

And then it was nearly ^nine. | nplace(hour=8, minute=59) | | HORL | tick@then ; heartbeat@nine
We all stood in the square, in our socks. There were four hundred people. And there wasn't a ^sound. | nplace() | moi@-.4,0 worried ; boo@.4,.1 worried ; mamie@-1.6,-1.5 worried ; boulanger@-.85,-2.0 worried ; prof@.85,-2.0 worried ; lea@1.6,-1.5 worried | full:moi 1.2 | heartbeat@square ; heartbeat@people ; heartbeat@sound
Nobody moved. Nobody coughed. The horse held its ^breath. | nrue() | maire scared | cl | heartbeat@moved ; boing@horse ; heartbeat@breath
A leaf fell off a tree. And everybody ^glared at it. | nrue() | mamie angry | cl | tick@leaf ; boing@glared
Nine o'clock. And there was ^nothing. | nplace(hour=9, minute=0) | | HORL | heartbeat@Nine ; heartbeat@nothing
One minute past. There was still nothing. I thought: we ^did it. | nrue() | moi happy | cl | tick@minute ; ding@did
And then, very, very softly. ^Knock. | SQL() | | at 0,.4,.3 3.0 | heartbeat@softly ; thud@Knock ; sting ; shake@Knock
And the whole town ^dropped. | nrue() | moi@-.45 shocked ; boo@.45 shocked | two | thud@town ; shake@dropped ; creak@dropped ; dust@dropped
''', '''
I went down that hole so fast that I lost a ^sock. | TRAP() | moi scared | full | creak@hole ; boing@sock
And there was nobody on the ^posts. They were all standing there, holding their brooms, looking up. | UND(*BAL(-1.0, -1.0), *BAL(1.0, -1.0)) | una@-.5 scared ; umb@.5 scared | two 1.75 | heartbeat@nobody ; sting@posts ; creak@looking
"We were ^quiet!" I said. "We were so quiet! We did it for you!" | UND() | moi cry * | cl | heartbeat@quiet ; thud@you
And Dot ran at me, and she ^hugged me. | UND() | dot@-.4 cry hug ; moi@.4 shocked | two | thud@ran ; hearts@hugged
"There wasn't a ^sound," she said. "There's always a sound. There's been a sound for a hundred years." | UND() | dot cry * | cl | heartbeat@sound ; heartbeat@hundred
"We thought that something had ^happened to you." | UND() | dot cry * | cl .85 | sting@happened ; hearts
They'd all let go of the posts at the same time. They'd run to get their ^brooms. | UND(*BAL(0, -1.0, 8)) | umb scared run | full | creak@go ; thud@run ; boing@brooms
It wasn't the last knock. It was, "Are you all ^right?" | UND() | umb worried * | cl | heartbeat@last ; hearts@right ; chime

And then the ceiling went ^crack. And I shouted. I'm really, really good at shouting. | UND() | moi angry * | cl | creak@ceiling ; sting@crack ; shake@crack ; shake@shouted
And four hundred people in socks came down that ^hole. | UND() | maire@-.45 determined ; boulanger@.45 determined | two | thud@people ; thud@socks ; boing@hole
And there was somebody on every ^post. There was one of theirs, and one of ours. | UND(posts=(-2.6, -1.7, 1.7, 2.6)) | umb@-.5 determined hold_up ; maire@.5 determined hold_up | full 1.15 | thud@somebody ; ding@post ; hearts@ours
"Oh," said the mayor. "It ^is heavy on a Sunday." | UND() | maire surprised hold_up * | up | creak@mayor ; boing@Sunday
We've put in ^stone ones now. The mayor paid. He sold ten carpets. | UND(*[B(x, -2.35, .5, 2.95, .5, 0, "#a8a8b4") for x in (-2.1, -.8, .8, 2.1)]) | maire proud | full | thud@stone ; ding@paid ; boing@carpets
And they come up on Sundays, for lunch. They bring their own ^slippers. | place() | dot@-.5 amazed ; una@.5 happy | two | ding@lunch ; boing@slippers
And Dot's learning the drums. She's ^terrible. It's the best sound in the world. | rue(*DRUM(0, .75)) | dot laugh cheer | full | thud@drums ; boing@terrible ; thud@best ; hearts@world

And every night, at nine, there's a ^knock. There's just one. It means good night. | LITH() | moi smile | up | thud@knock ; hearts@good ; chime
And we changed the ^rule. | wall("#c8d8b8", B(0, -1.0, 2.6, 1.5, .06, .8, "#3a9a5a"), B(0, -.98, 2.4, 1.3, .05, .9, "#fff8f0"), TXT("ALWAYS", 0, -.93, 1.75, 2.0, .42, "#3a9a5a"), TXT("KNOCK BACK", 0, -.93, 1.25, 2.2, .36, "#2a2a3a"))/INDOOR_WARM | | at 0,1.5,-1 3.2 | ding@changed ; thud@rule ; thud
But this morning, Dot came up early. She looked really ^tired. | TRAP() | dot worried | up | creak@early ; heartbeat@tired
"Nell," she said. "Have you ever heard any ^knocking?" | TRAP() | dot scared * | cl | heartbeat@heard ; sting@knocking
"From under ^us?" | TRAP() | dot shocked * | cl .8 | thud ; thud@under ; sting@us ; shake@us
Subscribe. And tell me: what's the ^loudest thing that you've ever heard your neighbors do? | rue() | moi worried point | up | "KNOCK KNOCK"@loudest ; thud@loudest ; thud ; chime
''']
run = chapters("knock", CH, "In this town, something knocks on the floor from underneath 🚪 | Full Story")
