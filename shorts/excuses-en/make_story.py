import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#c08050", "shirt": "#3a6ad0", "shirt_detail": "plain", "shirt2": "#ffffff", "pants": "#8a6a4a", "shoes": "#2a2a2a", "hair": {"style": "messy", "color": "#1a100a"}}, ("#1a100a", "long", "#d0a040"),
     post={"skin": "#f0cca8", "shirt": "#2a5a9a", "shirt_detail": "buttons", "shirt2": "#ffd23a", "pants": "#22406a", "hair": {"style": "short", "color": "#8a5a2a"}, "hat": {"type": "cap", "color": "#2a5a9a"}})
LET = lambda c="#f8f4e0", *p: [B(0, -1.0, 1.36, 0.95, 0.05, 0.95, c), B(-0.34, -0.96, 0.78, 0.04, 0.02, 1.7, "#c8b890", rz=-25), B(0.34, -0.96, 0.78, 0.04, 0.02, 1.7, "#c8b890", rz=25), B(0, -0.94, 0.24, 0.24, 0.04, 1.28, "#d83a4a"), *p]
go('''
In this town, the mailman delivers every ^sorry you never said. | rue() | post happy hold | up | hook "SORRY." ; ding ; sting@sorry
You kept it in? It comes out. In an ^envelope. | CL(*LET()) | | at 0,1.4,-1 4.1 | tick@in ; pop@envelope
It takes about a ^week. | rue() | post smile walk | up | tick@week
"Sorry I ate your ^yogurt." My sister got eleven of those. | KI() | lea angry cross_arms | up | pop@yogurt ; boing@eleven
"Sorry I said your baby looks like a ^potato." | rue() | mamie shocked | up | tick ; boing@potato
So people here say it ^fast. It's cheaper. | rue() | boulanger@-.5 embarrassed * ; prof@.5 smile | two | chime@fast ; ding@cheaper
My dad says it before he even does ^anything. Just in case. | KI() | papa embarrassed * | up | tick ; boing@anything

We never got any ^big ones. | KI() | maman smile | up | tick@big
Then this morning, there was a ^truck. | rue(B(0, -2.0, 2.6, 1.9, 1.4, 0.3, "#2a5a9a"), B(0, -1.28, 1.6, 0.5, 0.03, 1.2, "#ffd23a"), TXT("MAIL", 0, -1.25, 1.45, 1.2, 0.36, "#22406a"), *[B(x, -1.3, 0.5, 0.5, 0.15, 0, "#1a1a20") for x in (-0.8, 0.8)]) | | at 0,1.3,-1.4 6.6 | thud@truck ; sting@truck
Four thousand ^letters. All for me. | KI(*[B(-0.9 + 0.3 * (i % 7), -1.9 + 0.12 * (i // 7 % 2), 0.36, 0.1, 0.3, 0.94 + 0.11 * (i // 7), ("#f8f4e0", "#f0e4c0", "#e8f0f8")[i % 3]) for i in range(28)]) | moi shocked | up | thud@thousand ; pop@letters
"Sorry I missed your first ^step." | CL(*LET()) | | at 0,1.4,-1 3.8 | tick ; heartbeat@step
"Sorry about your seventh ^birthday. And your eighth." | KI() | moi sad | cl | heartbeat@seventh ; heartbeat@eighth
"Sorry. I didn't know how to come ^back." | KI() | moi cry | cl .9 | heartbeat ; sting@back
There was one for every ^day. For eleven years. | KI() | maman cry | up | heartbeat@day ; hearts@eleven
They all had the same ^handwriting. My mom had to sit down. | KI() | maman@0,-1.2 cry | cl | heartbeat@handwriting ; thud@down
I looked at the ^mailman. He hadn't left. He was just standing there, holding his hat. | rue() | post@0 sad | full | tick@mailman ; heartbeat@left ; sting@hat
"That's all of ^them," he said. | rue() | post cry * | cl | heartbeat@all ; heartbeat@them
He's been our mailman for ^eleven years. | rue() | moi shocked | cl .9 | sting@eleven ; hearts@years
Subscribe. And tell me: who do you owe a ^sorry? | rue() | moi@-.45 cry hug ; post@.45 cry hug | two | "WHO DO YOU OWE?"@who ; hearts@owe
''', "Here, every sorry gets delivered ✉️")
