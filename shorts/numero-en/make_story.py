import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f7dcc0", "shirt": "#3a6ad0", "shirt_detail": "hoodie", "pants": "#4a4a5a", "shoes": "#f4c030", "hair": {"style": "swoop", "color": "#a86a2a"}}, ("#a86a2a", "bob", "#c85a8a"))
PH = lambda *l, c="#1a1a24", ink="#ffffff": CL(B(0, -1.0, 1.15, 2.1, 0.12, 0.45, "#101018"), B(0, -0.92, 1.02, 1.9, 0.04, 0.55, c), *[TXT(t, 0, -0.88, 2.05 - 0.36 * i, 0.94, 0.2, ink) for i, t in enumerate(l) if t], *([B(-0.25, -0.88, 0.24, 0.24, 0.04, 0.72, "#e03a3a"), B(0.25, -0.88, 0.24, 0.24, 0.04, 0.72, "#3ac85a")]))
go('''
In this town, you can call your ^future self. | PH("CALLING", "ME (AGE 40)") | | at 0,1.45,-1 2.6 | hook "ONE CALL" ; bell ; magic@future
Once. For one ^minute. On your tenth birthday. | LIT(*cake(0, -1.0, 0.0, 1.5, 10)) | moi@0,-1.7 happy | full | ding@minute ; chime@birthday
Everybody asks ^something different. | rue() | moi smile think | up | tick@something
My sister asked if she'd be ^rich. The other end just laughed for a minute. | rue() | lea embarrassed cross_arms | up | ding@rich ; boing@laughed
My cousin asked for the lottery ^numbers. They hung up. | rue() | boulanger bored shrug | up | tick@numbers ; boing@hung
The mayor asked: "Am I still the mayor?" And somebody said: "^Who's this?" | place() | maire sad phone | up | heartbeat ; boing@Who's

This morning, I turned ^ten. | LIT() | moi happy | up | chime@ten
I had my question ready. I pressed ^call. | PH("CALLING", "ME (AGE 40)") | | at 0,1.4,-1 2.2 | tick ; ding@call
It rang once. Twice. Three ^times. | LIT() | moi worried phone | cl | bell ; bell@Twice ; bell@Three
Nobody picked ^up. | LIT() | moi scared phone | cl | heartbeat ; sting@up
Do you know what that ^means? Everybody in this town knows what that means. | KI() | maman scared | cl | heartbeat ; sting@means
Mom hugged me. Dad had to go ^outside. | KI() | maman@-.35 cry hug r25 ; moi@.4 sad hug r-25 | two | heartbeat ; heartbeat@outside
I didn't sleep. And then, at midnight, my phone ^lit up. | LIT(glow(0.45, -1.8, 0.2, 0.34, 0.04, 0.72, "#a8d8ff", 1.8)) | moi@0,-2.4 y.42 surprised sit | up | heartbeat ; bell@lit
"One missed call. ^Me, age ninety-one." | PH("1 MISSED CALL", "ME (AGE 91)") | | at 0,1.45,-1 2.4 | ding ; sting@Me ; magic@ninety-one
I called ^back. | LIT() | moi shocked phone | cl | bell@back
"Sorry, kid," said a really old voice. "Forty was a ^bad year. I never answered the phone." | LIT() | papi smile * phone | up | chime ; heartbeat@bad
"But I didn't want you to ^worry." | LIT() | papi love * phone | cl | chime ; hearts@worry
"Oh. And be nice to your ^sister. She's sitting right next to me." | LIT() | moi cry phone | cl | heartbeat@sister ; hearts@right
Subscribe. And tell me: what would you ^ask? | rue() | moi happy phone | up | "WHAT WOULD YOU ASK?"@ask ; ding
''', "Here, you can call your future self 📞")
