import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#9a6440", "shirt": "#5ac070", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#3a3a5a", "shoes": "#e8e8e8", "hair": {"style": "short", "color": "#140c08"}, "glasses": True}, ("#140c08", "bun", "#8a5ad0"),
     gus_={"skin": "#f8dcc4", "shirt": "#e8703a", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#4a4a3a", "hair": {"style": "bowl", "color": "#8a4a20"}, "kid": True},
     dir={"skin": "#d0d4dc", "shirt": "#2a2a34", "shirt_detail": "tie", "shirt2": "#a83030", "pants": "#1c1c24", "hair": {"style": "sidepart", "color": "#3a3a44"}, "glasses": True})
ECN = lambda *p: ECO(*p, night=True)
LOOKS = {"ECN": "DARK"}; ZS = {"ECN": -2.6}
go('''
In this town, the school takes attendance at ^midnight. | nplace(hour=0, minute=0) | | HORL | hook "ROLL CALL" ; bell@school ; bell@midnight
You're in bed. You hear your ^name. In your head. | LITH() | moi@0,-2.7 y.55 shocked lie | bed | heartbeat@name ; sting@head
And you have to say, "^Here." | LITH() | moi scared * | cl | tick ; ding@Here
That's it. Then you go back to ^sleep. | LITH() | moi@0,-2.7 y.55 sleepy lie | bed | chime@sleep
It's a little like a ^phone call. Except nobody's holding a phone. | LITH() | moi sleepy shrug | up | bell@phone ; heartbeat@holding
There are twenty-two kids in my class. I hear all of ^them. Every night. | nrue() | | at 0,2.0,-3 6 | tick@kids ; heartbeat@them
The voice sounds like our principal. But our principal's ^asleep, too. | ECN() | dir@0 neutral * | up | heartbeat@voice ; sting@asleep
"^Adam." Here. "Bella." Here. "Chris." Chris snores. | LIT() | lea@0,-2.7 y.55 sleepy lie | bed | tick@Adam ; tick@Bella ; boing@snores
He answers in his ^sleep. It counts. | LIT() | lea@0,-2.7 y.55 sleepy lie | bed | ding@counts

There's one ^rule. You have to answer before the third time. | rue() | prof worried * point_up | up | thud@rule ; sting@third
Because if you don't… something else ^will. | ECN(*eyes(0, -3.6, 1.6, "#ff5040", 1.1)) | | at 0,1.5,-3.6 3.2 | heartbeat@else ; sting@will
In March, Danny had the ^flu. He slept right through it. | LIT() | gus_@0,-2.7 y.55 sleepy lie | bed | tick@flu ; heartbeat@slept
"Danny." ^Nothing. "Danny." Nothing. | LITH() | moi worried | cl | heartbeat@Nothing ; heartbeat
"^Danny." | ECN() | dir@0 angry * | cl | sting@Danny
And a voice said, "^Here." It wasn't his. | LITH() | moi shocked | cl .9 | sting@Here ; shake@Here
Danny was at school the next ^day. He's really good at math now. | ECO() | gus_ smile | up | ding@day ; boing@math
He never ^blinks. | ECO() | gus_ smile | extreme | heartbeat ; sting@blinks
And at lunch, he just ^watches us eat. | ECO() | gus_ smile | cl | heartbeat@lunch ; sting@watches

Last night, I was ^ready. "Adam." Here. "Bella." Here. | LITH() | moi determined | up | tick@Adam ; tick@Bella
Then the voice stopped. And it read a new ^name. | LITH() | moi worried | cl | heartbeat@stopped ; sting@name
"^Mom." | KIN() | maman confused look_around | up | thud@Mom ; heartbeat
Subscribe for ^part two! | LITH() | moi scared | cl .85 | "PART 2?" ; bell
''', "Here, the school takes attendance at midnight 🔔 (Part 1)")
