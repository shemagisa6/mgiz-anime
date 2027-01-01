import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f2c79b", "shirt": "#8a5ac8", "shirt_detail": "star", "shirt2": "#ffe060", "pants": "#3a5a4a", "shoes": "#ffffff", "hair": {"style": "spiky", "color": "#c8702a"}}, ("#c8702a", "bob", "#4a9a6a"),
     nina={"skin": "#a86a40", "shirt": "#f0c040", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#4a4a6a", "hair": {"style": "pigtails", "color": "#14100c"}, "kid": True},
     cuis={"skin": "#e0b090", "shirt": "#f4f4f8", "shirt_detail": "buttons", "shirt2": "#8a8a9a", "pants": "#4a4a54", "hair": {"style": "bun", "color": "#a8a8b0"}, "hat": {"type": "chef", "color": "#ffffff"}})
def FC(*l, w=1.36, k="#2a2a3a"):   # the fortune: a strip of paper between two halves of a cookie
    return CL(B(0, -1.0, w, 0.2 * len(l) + 0.24, 0.03, 1.38 - 0.1 * len(l) - 0.12, "#fdf8ea"), *[TXT(t, 0, -0.97, 1.38 + 0.1 * (len(l) - 1) - 0.2 * i, w - 0.2, 0.17, k) for i, t in enumerate(l)], *[B(s * 0.34, -0.95, 0.44, 0.2, 0.24, 0.72, "#d89a4a") for s in (-1, 1)], *[B(s * 0.4, -0.95, 0.26, 0.12, 0.2, 0.9, "#e0a85a") for s in (-1, 1)])
TR = [B(0, -1.5, 0.9, 0.05, 0.5, 0.86, "#3a7ac8"), B(0, -1.5, 0.3, 0.14, 0.2, 0.92, "#d89a4a"), B(-0.1, -1.5, 0.12, 0.08, 0.16, 1.04, "#e0a85a"), B(0.1, -1.5, 0.12, 0.08, 0.16, 1.04, "#e0a85a")]
go('''
In this town, the lunch lady's cookies are never ^wrong. | ECO(*TR) | cuis smile | at 0,1.45,-2.0 4.0 | hook "READ YOUR COOKIE" ; ding@cookies ; sting@wrong
There's a little paper ^inside. And it always happens. | FC("YOU WILL", "DROP THIS.") | | at 0,1.32,-1 3.5 | tick@paper ; magic@happens
Mine said: you will drop ^this. | ECO() | moi confused hold | up | tick@drop ; boing@this
I ^did. | ECO() | moi sad | cl | thud@did ; boing
Kevin's said: it's not your ^chair. | FC("THAT'S NOT", "YOUR CHAIR.") | | at 0,1.32,-1 3.3 | tick ; boing@chair
He checked. It was full of ^pudding. | ECO() | lea laugh point | up | pop@pudding ; boing
Our teacher got one that said: he's going to ^propose. She put on lipstick. | ECO() | prof love | up 1.1 | chime@propose ; hearts ; boing@lipstick

Everybody loves the ^cookies. | ECO() | moi@-.45 happy ; nina@.45 happy | two | chime
On Friday, I sat down with ^Nina. We opened them together. | ECO() | moi@-.45 smile hold ; nina@.45 smile hold | two | tick@Nina ; pop@opened
Hers said: ^switch seats. | FC("SWITCH", "SEATS.") | | at 0,1.32,-1 3.3 | tick ; sting@seats
"With ^who?" she said. | ECO() | nina confused * | cl | heartbeat
I looked at mine. It said: ^don't. | FC("DON'T.", k="#c8202e") | | at 0,1.38,-1 3.0 | heartbeat@mine ; sting
We didn't ^laugh. | ECO() | moi@-.45 worried ; nina@.45 worried | two | heartbeat
So we got two more. Hers said: ^now. | FC("NOW.", k="#c8202e") | | at 0,1.38,-1 2.9 | tick@more ; sting
Mine said: don't let her ^up. | FC("DON'T LET", "HER UP.", k="#c8202e") | | at 0,1.32,-1 3.1 | heartbeat@let ; sting@up ; shake
"One of them's ^lying," said Nina. | ECO() | nina scared * | cl | heartbeat@them's ; sting@lying
The lunch lady was standing right behind us. "They're never ^wrong," she said. "But there's two kinds of cookies." | ECO() | cuis smile * | cl 1.2 | heartbeat@behind ; sting@wrong ; heartbeat@kinds
"Which one's ^mine?" I asked. | ECO() | moi scared * | cl .9 | heartbeat
She gave me another one. It was ^warm. | ECO() | cuis smug hold | up 1.1 | tick@another ; heartbeat@warm
Three, two, ^one. | FC("3, 2, 1...", k="#c8202e") | | at 0,1.38,-1 2.7 | tick@Three ; tick@two ; thud@one ; shake@one
Subscribe for ^part two! | ECO() | moi@-.45 shocked ; nina@.45 shocked | two | "PART 2?" ; thud
''', "Here, the cafeteria cookies are never wrong 🥠 (Part 1)")
