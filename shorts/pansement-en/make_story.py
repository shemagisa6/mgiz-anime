import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f2c79b", "shirt": "#e84a4a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#3a5a8a", "shoes": "#ffe060", "hair": {"style": "messy", "color": "#5a3820"}}, ("#5a3820", "ponytail", "#6a9ad8"))
def BA(x=0, z=-1.0, y=1.0, s=1.0, c="#e8b888"):   # a big bandage
    return [B(x, z, 1.1 * s, 0.34 * s, 0.05, y, c), B(x, z + 0.005, 0.36 * s, 0.34 * s, 0.055, y, "#f8ecd8")] + [B(x + sx * (0.28 + 0.1 * i) * s, z + 0.03, 0.03 * s, 0.03 * s, 0.01, y + dy * s, "#c89868") for sx in (-1, 1) for i in range(3) for dy in (0.08, 0.2)]
MB = lambda n, x=0, z=0.0, y=0.9, s=1.0: [o for i in range(n) for o in BA(x + [-0.14, 0.16, -0.05, 0.1, -0.17, 0.15, 0.0][i], z + 0.26 + 0.01 * i, y + 0.11 * i, 0.3 * s)]
go('''
In this town, a bandage takes the pain ^away. | rue(*BA(0, 0.3, 0.98, 0.42)) | moi happy | up | hook "WHERE DOES IT GO?" ; chime@bandage ; sting@away
All of it. Right ^away. You could fall off a roof. | rue() | moi laugh hands_hips | up | magic@All ; boing@roof
I did. It was ^awesome. | rue() | moi happy jump | full | boing@did ; confetti@awesome
Skinned knee? Bandage. Bee sting? ^Bandage. | CL(*BA(0, -1.0, 1.2, 1.1)) | | at 0,1.38,-1 3.4 | pop@knee ; pop@sting ; ding
Got dumped by Lily in the lunch line? ^Two bandages. | ECO() | moi sad | cl | thud@dumped ; pop@Two
The mayor wears one on his ^ego. | place(*BA(0, 0.3, 1.25, 0.6)) | maire embarrassed | up 1.1 | boing@ego
I've used a hundred and ^six. I never asked where it all goes. | LIT() | moi proud | up | ding@six ; heartbeat@goes

Then I read the back of the ^box. | LIT() | moi bored hold | up | tick@box
It had really small ^writing. | CL(B(0, -1.0, 1.3, 1.0, 0.04, 0.9, "#f4f4f8"), B(0, -0.975, 1.3, 0.2, 0.01, 1.7, "#e84a4a"), TXT("BANDAGES", 0, -0.96, 1.8, 0.9, 0.14, "#ffffff"), TXT("PAIN GOES TO:", 0, -0.96, 1.48, 0.9, 0.15, "#2a2a3a"), TXT("MOM", 0, -0.96, 1.18, 0.7, 0.28, "#c8204a")) | | at 0,1.38,-1 3.8 | tick@small ; sting@writing
It said: pain goes ^to. And then, in pen, my mom's name. | = | | at 0,1.3,-1 2.5 | heartbeat@to ; sting@pen ; heartbeat@name
I ran ^downstairs. | LIT() | moi shocked | cl .9 | tick
She was making my lunch. She was ^limping. | KI() | maman smile | up | tick@lunch ; heartbeat@limping
"Mom. Did you fall off a ^roof?" | KI() | moi cry * | up | heartbeat@roof
"Maybe," she ^said. "Was it awesome?" | KI() | maman happy * | cl 1.1 | heartbeat@Maybe ; chime@awesome
She rolled up her sleeve. A hundred and ^six. | SAL(*MB(7, 0, -2.0, 0.55, 1.5)) | maman embarrassed | at 0,1.3,-2 3.6 | tick@sleeve ; sting@six

So I threw away the ^box. I'd rather have the bee. | rue() | moi determined | up | thud@box ; boing@bee
But last night, I stubbed my toe. And it didn't ^hurt. | LIT() | moi confused | cl | thud@toe ; heartbeat@hurt
I looked at the trash. The box was ^gone. And my mom had a new one, behind her back. | KIN() | maman embarrassed | up | tick@trash ; sting@gone ; boing@behind
Subscribe. And tell me: who takes ^your pain? | SAL() | maman@.42 love hug ; moi@-.42 happy hug | two 1.2 | "WHO?"@who ; hearts ; chime
''', "Here, a bandage takes the pain away 🩹")
