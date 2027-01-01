import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#d8a074", "shirt": "#e8c84a", "shirt_detail": "buttons", "shirt2": "#ffffff", "pants": "#5a7a4a", "shoes": "#7a4a2a", "hair": {"style": "ponytail", "color": "#5a2a1a"}}, ("#5a2a1a", "curly", "#4a6ac0"))
def SGN(*l, c="#3a8a4a", x=0, z=-0.6): n = len(l); return [B(x, z - 0.08, 0.14, 2.2, 0.1, 0, "#7a5a3a"), B(x, z, 1.7, 0.3 + 0.34 * n, 0.08, 1.2, c), *[TXT(t, x, z + 0.06, 1.2 + 0.34 * (n - i) - 0.06, 1.5, 0.24, "#ffffff") for i, t in enumerate(l)]]
go('''
In this town, the sign tells you how many people live ^here. | champ(*SGN("WELCOME", "POP. 412")) | | at 0,1.4,-0.6 3.4 | hook "POP. 412" ; tick ; ding@here
It changes by ^itself. A baby's born, it goes up. | champ(*SGN("WELCOME", "POP. 413")) | | at 0,1.5,-0.6 2.6 | magic@itself ; ding@born ; chime@up
Somebody moves away, it goes ^down. | champ(*SGN("WELCOME", "POP. 412")) | | at 0,1.5,-0.6 2.6 | tick@away ; thud@down
It's never ^wrong. Not once in two hundred years. | rue() | papi proud * | up | heartbeat@wrong
When Grandpa's sister ran away, the sign knew ^first. | champ(*SGN("WELCOME", "POP. 411")) | | at 0,1.5,-0.6 2.6 | tick ; heartbeat@first
My job is to read it every ^morning. I'm nine. It's a good job. | champ() | moi proud wave | up | chime@morning ; boing@nine

On Monday, it said four hundred and ^thirteen. | champ(*SGN("WELCOME", "POP. 413", x=-0.35)) | moi@0.72,0.1 confused r-30 | at 0,1.35,-0.3 5.4 | tick@Monday ; ding@thirteen
"Who had a baby?" asked the mayor. ^Nobody did. | place() | maire confused * shrug | up | tick@baby ; heartbeat@Nobody
On Tuesday, four hundred and ^fourteen. | champ(*SGN("WELCOME", "POP. 414")) | | at 0,1.5,-0.6 2.6 | tick ; sting@fourteen
On Wednesday, ^fifteen. | champ(*SGN("WELCOME", "POP. 415")) | | at 0,1.5,-0.6 2.3 | thud ; sting@fifteen
So the mayor counted everybody. Twice. We were four hundred and ^twelve. | place() | maire@0 worried point | up | tick ; tick@Twice ; heartbeat@twelve
Three people were living here. And we'd never ^seen them. | KI() | maman scared * | cl | heartbeat ; sting@seen
That night, everybody locked their ^doors. | nrue() | | at 0,1.6,-2 5.4 | click ; click@locked ; thud@doors
We put chairs against the windows. Nobody ^slept. | KI() | maman scared look_around | up | thud@chairs ; heartbeat@slept
But that's not what ^scares me. | LIT() | moi worried | cl | heartbeat@scares
What scares me is this morning. The sign's back to four hundred and ^twelve. | champ(*SGN("WELCOME", "POP. 412")) /OVERCAST | | at 0,1.5,-0.6 2.6 | tick ; sting@twelve
"Great!" said the mayor. "They're ^gone!" | place() | maire happy * cheer | up | chime ; confetti@gone
So I counted us ^again. | place() | moi worried point | up | tick ; tick@counted ; tick@again
We're four hundred and ^nine. | place() | moi shocked | cl | heartbeat ; sting@nine ; shake@nine
And this morning, the baker didn't know my ^name. | SHOP() | boulanger@0 smile wave | up | tick ; heartbeat ; sting@name
Subscribe for ^part two! | SHOP() | boulanger@0 smile | cl .85 | "PART 2?" ; thud
''', "Here, the town sign counts everybody 🪧 (Part 1)")
