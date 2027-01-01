import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e8c0a0", "shirt": "#5a6ac8", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#3a3a4a", "shoes": "#ffffff", "hair": {"style": "long", "color": "#5a2a1a"}}, ("#5a2a1a", "bun", "#c87a4a"),
     fre={"skin": "#e8c0a0", "shirt": "#ffd23a", "shirt_detail": "star", "shirt2": "#e8433a", "pants": "#4a6a8a", "shoes": "#ffffff", "hair": {"style": "short", "color": "#5a2a1a"}, "kid": True, "scale": .66, "fscale": .78})
MOON = lambda *p: LITH(*p)
go('''
In this town, never answer a question ^twice. | nrue() | moi scared | up | hook "ONCE ONLY" ; heartbeat ; sting@twice
The first time, it's a ^person asking. | rue() | papi smile * | up | tick@person
The second time, it's ^not. | nrue(*eyes(0, -3.4, 1.8, "#ffe040", 1.4)) | | at 0,1.6,-3.4 5 | heartbeat ; sting@not
Nobody knows what it ^is. But it's really good at voices. | nrue() | papa worried | up | heartbeat@is ; sting@voices
So if your mom says, "Are you hungry?" You say ^yes. Once. | KI() | moi happy * | cl | tick@hungry ; ding@yes
And if she says it ^again, you go really quiet. And you don't look at her. | KI()/DARK | maman smile * | cl | heartbeat@again ; sting@quiet
It just wants to have a ^conversation. That's how it gets in. | nrue() | papa scared * | cl | heartbeat@conversation ; sting@in
Everybody's very good at ^listening here. | rue() | mamie smile nod | up | chime@listening ; boing
Our teacher says everything ^once. Our grades are really bad. | rue() | prof embarrassed shrug | up | ding@once ; boing@bad

But my little brother's ^three. | HAL() | fre happy | full | tick@little ; boing@three
He asks ^everything twice. | HAL() | fre confused * | cl | boing@everything ; boing@twice
"Why's the sky blue?" Because of the air. "Why's the sky ^blue?" | HAL() | fre smile * | cl .9 | tick@air ; heartbeat ; tick@blue
We're ^used to it. | HAL() | moi bored | cl | boing@used
Last night, I put him to ^bed. | LITH() | fre@.35 happy ; moi@-.45 smile | two | bell@night ; chime@bed
Pajamas. Teeth. One story. ^Once. | LITH() | fre happy | up | tick@Teeth ; tick@story ; ding@Once
"Is there a monster in my ^closet?" he said. | LITH() | fre worried * | cl | heartbeat@monster ; tick@closet
"No," I said. "There ^isn't." | LITH() | moi smile * | cl | tick@isn't
"Is there a monster in my ^closet?" | NOIR() | | at 0,1.4,-3.2 4.4 | heartbeat ; heartbeat@monster ; sting@closet
"No," I ^laughed. "I told you. There's no monster." | LITH() | moi laugh * | cl | chime@laughed ; heartbeat@monster
And I looked down. My brother was already ^asleep. | LITH() | fre sleepy | cl | thud@down ; sting@asleep
"Oh, good," said the ^closet. "You talk." | NOIR(*eyes(0, -3.4, 1.7, "#ffe040", 1.4)) | | at 0,1.6,-3.4 4.4 | creak@closet ; thud ; sting@talk ; shake@talk
Subscribe for ^part two! | NOIR(*eyes(0, -3.4, 1.7, "#ffe040", 1.8)) | | at 0,1.6,-3.4 3.4 | "PART 2?" ; heartbeat ; thud
''', "Here, never answer a question twice 🤐 (Part 1)")
