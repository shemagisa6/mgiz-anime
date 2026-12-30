import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#c68a5a", "shirt": "#e8503a", "shirt_detail": "star", "shirt2": "#ffe060", "pants": "#3a4a6a", "shoes": "#f4f4f4", "hair": {"style": "messy", "color": "#3a2010"}}, ("#3a2010", "ponytail", "#6ab04a"),
     gp={"skin": "#c68a5a", "shirt": "#6a8a5a", "shirt_detail": "vest", "shirt2": "#e8dcc0", "pants": "#5a4a3a", "hair": {"style": "side", "color": "#e8e8e8"}, "beard": "#e8e8e8", "glasses": True})
def un(n, x, z, y=2.4, s=1.0):  # the UNDO counter over somebody's head
    c = "#4ad87a" if n else "#7a7a88"; return [B(x, z, 0.86 * s, 0.34 * s, 0.1, y, "#1a1a2a"), B(x, z + 0.03, 0.8 * s, 0.28 * s, 0.08, y + 0.03 * s, c), TXT(f"UNDO: {n}", x, z + 0.09, y + 0.17 * s, 0.7 * s, 0.2 * s, "#ffffff")]
def CAR(x, z): return [B(x, z, 1.9, 0.55, 1.0, 0.25, "#e8323c"), B(x - 0.1, z, 1.1, 0.45, 0.9, 0.8, "#c82a34"), B(x - 0.1, z + 0.03, 0.95, 0.32, 0.9, 0.85, "#a8d8f0")] + [B(x + k, z + 0.45, 0.36, 0.36, 0.16, 0, "#17171c") for k in (-0.6, 0.6)] + [glow(x + 0.94, z + 0.25, 0.04, 0.14, 0.2, 0.5, "#fff0a0", 1.2)]
go('''
In this town, you get one ^undo. | rue(*un(1, 0, 0, 2.15)) | moi@0,0 smile point_up | at 0,1.35,0 4.3 | hook "ONLY ONE" ; ding@undo
One. For your whole ^life. You say it out loud, and the last minute never happened. | place(hour=3, minute=0) | | HORL | tick ; bell@life ; tick@minute ; magic@never
My cousin used his when he was four. He dropped his ^ice cream. | rue(*un(0, 0, 0, 2.15)) | moi@0,0 bored facepalm | at 0,1.35,0 4.3 | tick ; boing@ice
The mayor used his on a ^haircut. | place(*un(0, 0, 0, 2.75)) | maire@0,0 embarrassed | at 0,1.75,0 4.4 | boing@haircut
Mom still has hers. She's saving ^it. She won't say for what. | KI(*un(1, 0, -2.8, 2.35)) | maman@0,-2.8 smile | at 0,1.7,-2.8 3.8 | ding@hers ; heartbeat@what

And my grandpa has ^zero. | rue(P("bench", 0, -1.4, rot=180), *un(0, 0, -0.6, 2.35)) | gp@0,-0.6 smile | at 0,1.5,-0.6 4.4 | tick ; thud@zero
"What did you use it on, ^Grandpa?" | rue() | moi@-.45 smile * r15 ; gp@.45 smile r-15 | two | tick
"^Soup," he always says. "I spilled my soup." | rue() | gp happy * | cl | boing@Soup ; tick
Everybody laughs at him. I ^laughed, too. For years. | rue() | moi@-.9,0.1 laugh laugh ; boulanger@0,-0.3 laugh laugh ; prof@.9,0 laugh laugh | two 1.5 | boing ; boing@laughed ; heartbeat@years

Yesterday, I found his old ^notebook. | LIT() | moi@0,-1.7 surprised h=book | up | creak@notebook
There was one page about the ^undo. It wasn't about soup. | CL(B(0, -1.0, 1.5, 1.9, 0.04, 0.4, "#f8f0d8"), TXT("MY UNDO", 0, -0.96, 1.95, 1.2, 0.26, "#c82a2a"), TXT("June 4th, 8:15", 0, -0.96, 1.55, 1.2, 0.18, "#2a2a3a")) | | at 0,1.35,-1.0 3.0 | tick ; sting@soup
"June fourth. Eight fifteen. The boy let go of my ^hand." | rue() | moi@.7,0.2 >1.4,-0.6 happy run ; gp@-.6,0 shocked reach r40 | at 0,1.4,0 4.4 | heartbeat ; heartbeat@boy ; sting@hand
"There was a red ^car." | rue(*CAR(-0.2, 0.0)) | | at -0.1,0.9,0 5.6 | sting ; shake@car
"I said the ^word." | rue(*un(1, 0, 0, 2.35)) | gp@0,0 cry * | at 0,1.8,0 3.2 | heartbeat ; flash@word ; magic@word
"June fourth. Eight fourteen. I'm holding his hand so tight, he says ^ouch." | rue() | gp@.4 smile r-15 ; moi@-.4 surprised r15 | two | chime ; tick@tight ; boing@ouch

I remember that ^day. I was so angry at him. | LIT() | moi@0,-1.7 cry | cl | heartbeat ; heartbeat@angry
I ran to his house. And I took his ^hand. | rue() | gp@.32 surprised r-20 ; moi@-.32 cry hug r25 | two | thud@ran ; hearts@hand ; chime@hand
"How was the ^soup, Grandpa?" | rue() | moi cry * | cl | heartbeat@soup
He looked at my fingers. He squeezed them. "^Best soup of my life," he said. | rue() | gp love * | cl | heartbeat ; chime@Best ; hearts@life
Subscribe. And tell me: what would ^you undo? | rue(*un(1, 0, 0, 2.15)) | moi@0,0 smile | at 0,1.35,0 4.3 | "YOUR UNDO?"@what ; ding
''', "Here, you get one undo for your whole life ↩️")
