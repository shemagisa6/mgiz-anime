import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f4d0b0", "shirt": "#e0a030", "shirt_detail": "stripes", "shirt2": "#6a3a1a", "pants": "#3a5a4a", "shoes": "#8a4a2a", "hair": {"style": "bob", "color": "#6a3418"}}, ("#6a3418", "bun", "#7a9ac8"))
WO = lambda *p, **k: foret(*p, night=True, **k)
LOOKS = {"WO": "NIGHT"}; ZS = {"WO": 0.0}
go('''
In this town, something in the woods does ^voices. | WO(*eyes(0, -3, 1.8, "#fff0b0", 1.5)) | | at 0,1.7,-3 5 | hook "DON'T ANSWER" ; heartbeat ; sting@voices
It started with birds. Then it did ^dogs. | WO() | | at 0,1.8,-3 6 | tick@birds ; boing@dogs
Then it did a ^phone. Three people went to answer it. | WO() | lea confused look_around | up | bell@phone ; sting@answer
Now, it does ^us. | rue()/OVERCAST | boulanger@-.5 scared ; papi@.5 scared | two | thud ; heartbeat@us
So we've got a rule. If somebody calls you from outside, you ask for the ^word. | rue()/OVERCAST | prof worried point_up * | up | thud@rule ; ding@word
Every family has a secret word. Ours is ^pancake. | KIN() | maman@-.45 smile ; moi@.45 happy | two | chime@secret ; boing@pancake
No word? You close the ^door. | CL(B(0, -1.05, 1.8, 2.75, 0.1, 0, "#c8b898"), B(0, -1.0, 1.5, 2.6, 0.1, 0, "#7a4a2a"), B(0.6, -0.9, 0.14, 0.14, 0.12, 1.2, "#e0b040")) | | at 0,1.3,-1 4.8 | thud@door ; click

Last night, I was doing my ^homework. | KIN() | moi bored | up | tick@homework
"Honey? Can you help me with the bags?" It was my mom. She was in the ^yard. | KIN() | moi happy look_around | cl | chime@Honey ; heartbeat@yard
I got up. I had my hand on the door. "What's the ^word?" I yelled. | CL(B(0, -2.05, 1.8, 2.75, 0.1, 0, "#c8b898"), B(0, -2.0, 1.5, 2.6, 0.1, 0, "#7a4a2a")) | moi@0,-1.4 r180 neutral reach | full | creak@door ; tick@word
It didn't say anything for a ^second. | KIN() | moi worried | cl | heartbeat ; heartbeat@second
"The bags are really ^heavy," it said. | KIN() | moi scared | cl .85 | sting@heavy
I locked the door. I ran to the ^kitchen. | HAL() | moi scared run | full | click@locked ; thud@ran
And my mom was there. She was making ^dinner. | KIN() | maman smile | up | heartbeat ; chime@dinner
"Mom! It did your voice! It was right outside!" She held me really ^tight. | KIN() | maman@.35 worried hug ; moi@-.35 cry | two | heartbeat@voice ; hearts@tight
"It's okay, honey," she said. "You did ^great." | KIN() | maman smile * | cl | chime@okay ; tick@great
And then, from the yard, it yelled: | KIN() | moi worried | cl | heartbeat@yard
"^PANCAKE! Pancake! Please, open the door!" | WO() | maman scared run | up | thud@PANCAKE ; thud@door ; sting ; shake
Subscribe for ^part two! | KIN() | maman smile | cl .75 | "PART 2?" ; heartbeat ; sting
''', "Here, something in the woods copies voices 🌲 (Part 1)")
