import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#8a5a3a", "shirt": "#5ac8a0", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#3a3a5a", "shoes": "#ffffff", "hair": {"style": "curly", "color": "#1a100a"}}, ("#1a100a", "bun", "#e8a03a"))
CAST["papk"] = dict(CAST["papa"], hat={"type": "cap", "color": "#e8433a"}, shirt="#ffd23a", shirt_detail="star")
PAP = lambda *l, red=(): CL(B(0, -1.0, 2.0, 2.3, 0.05, 0.4, "#ffffff"), *[TXT(t, 0, -0.95, 2.3 - 0.38 * i, 1.75, 0.3, "#d8202e" if i in red else "#2a2a3a") for i, t in enumerate(l)])
DRG = lambda kid=0, x=0, y=0.75: [B(x - 0.35 + a, -0.93 + 0.004 * n, w, h, 0.03, y + b, c, rz=r) for n, (a, b, w, h, c, r) in enumerate([(-0.1, 0.12, 0.8, 0.34, "#3aa84a", 0), (0.36, 0.3, 0.2, 0.36, "#3aa84a", 0), (0.5, 0.56, 0.42, 0.22, "#3aa84a", 0), (-0.6, 0.2, 0.36, 0.12, "#3aa84a", -20), (-0.3, 0, 0.12, 0.16, "#2a7a36", 0), (0.12, 0, 0.12, 0.16, "#2a7a36", 0), (-0.12, 0.42, 0.34, 0.26, "#e8833a", 30), (0.52, 0.66, 0.06, 0.06, "#14141c", 0), (0.82, 0.58, 0.2, 0.12, "#ff8a2a", 0), (1.0, 0.6, 0.16, 0.18, "#ffd23a", 0)] + ([(0.08, 0.46, 0.16, 0.24, "#5ac8a0", 0), (0.08, 0.7, 0.18, 0.17, "#8a5a3a", 0), (0.08, 0.83, 0.2, 0.07, "#1a100a", 0)] if kid else []))]
PAD = lambda kid, *l: CL(*PAP(*l)["pieces"], *DRG(kid))
go('''
In this town, you've got to pass a test to be a ^grown-up. | PAP("GROWN-UP", "TEST") | | at 0,1.4,-1 5 | hook "PASS OR FAIL" ; ding@test ; sting
You take it when you're ^eighteen. And then every ten years, just to check. | rue() | prof determined | up | tick@eighteen ; tick@check
If you fail, you're a kid ^again. | ECO() | boulanger embarrassed sit | full | boing@again
The mayor failed in ^March. We had recess for a month. | ECO() | maire laugh | up | boing@March ; confetti@recess
On Tuesday, it was my ^dad's turn. | KI() | papa worried | up | bell@Tuesday ; heartbeat@turn
Question one. What's a ^mortgage? | PAP("1. WHAT IS", "A MORTGAGE?") | | at 0,1.4,-1 5 | tick@one ; thud@mortgage
He drew a ^dragon. | PAD(0, "1. WHAT IS", "A MORTGAGE?") | | at 0,1.4,-1 5 | boing@dragon
^F. | PAP("F", red=(0,)) | | at 0,1.6,-1 4 | thud@F ; sting

So now he's in my ^class. | ECO() | papk@.45 happy ; moi@-.45 embarrassed | two | bell@class ; boing
He sits next to me. He eats my ^glue. | ECO() | papk smug | cl | boing@glue
He's got a bedtime. My mom ^loves it. | KI() | maman laugh | up | tick@bedtime ; hearts@loves
And you know ^what? He's really good at being a kid. | rue() | papk laugh jump | full | chime@what ; pop@kid
We built a ^fort. We were late for dinner, on purpose. | HAL() | papk@.45 laugh ; moi@-.45 laugh | two | pop@fort ; boing@late ; confetti@purpose
He never used to be home for ^dinner. | KI() | moi sad | cl | heartbeat@dinner ; hearts@home
On Friday, he could take the test ^again. | ECO() | prof smile give | up | bell@Friday ; tick@test
I helped him study. He knew all of ^it. Every answer. | HAL() | moi worried | cl | tick@study ; heartbeat@Every
Question one. What's a ^mortgage? | PAP("1. WHAT IS", "A MORTGAGE?") | | at 0,1.4,-1 5 | tick@one ; heartbeat@mortgage
I looked at his ^paper. | ECO() | moi shocked | cl | heartbeat@paper
It was a ^dragon. And it had a little kid riding on it. | PAD(1, "1. WHAT IS", "A MORTGAGE?") | | at 0,1.4,-1 5 | ding@dragon ; hearts@kid
"Oh no," said my ^dad. "I failed again." And he winked. | ECO() | papk wink * | cl | boing@failed ; hearts@winked
Subscribe. And tell me: would your dad ^pass? | ECO() | papk@.45 laugh ; moi@-.45 laugh | two | "PASS OR FAIL?"@would ; confetti@pass
''', "Here, grown-ups have to pass a test 📝")
