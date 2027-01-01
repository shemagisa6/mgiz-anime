import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#a86a40", "shirt": "#f07a3a", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#3a4a7a", "shoes": "#ffffff", "hair": {"style": "afro", "color": "#1a100a"}}, ("#1a100a", "long", "#5a8ad8"),
     kevin={"skin": "#f0c8a0", "shirt": "#6a9a4a", "shirt_detail": "vest", "shirt2": "#8a6a3a", "pants": "#5a5a5a", "hair": {"style": "bald"}, "beard": "#f0f0ec", "glasses": True, "kid": True},
     mprof={"skin": "#8a5634", "shirt": "#2a9a8a", "shirt_detail": "collar", "shirt2": "#f4f4f4", "dress": "#2a9a8a", "hair": {"style": "bun", "color": "#1a1210"}, "glasses": True, "kid": True, "scale": 0.78},
     ami={"skin": "#f0c8a0", "shirt": "#e84a8a", "pants": "#4a4a6a", "hair": {"style": "ponytail", "color": "#8a4a1a"}, "kid": True})
TAB = lambda *l, y=2.25: [TXT(t, 0, -3.96, y - 0.36 * i, 1.7, 0.3, "#f4f4e8") for i, t in enumerate(l)]
go('''
In this town, on the hundredth day of school, somebody turns a ^hundred. | ECO() | kevin confused | up | hook "100 DAYS = 100 YEARS" ; bell ; sting@hundred
In other towns, kids just dress ^up. Little canes. Little glasses. | ECO() | lea happy laugh | up | tick@canes ; boing@glasses
We don't ^have to. | ECO() | moi worried headshake | cl | heartbeat
At nine, the bell rings a hundred times. And one kid gets really, really ^old. | CL(B(0, -1.0, 1.7, 1.5, 0.05, 0.85, "#2a5a3a"), TXT("DAY 100", 0, -0.96, 1.68, 1.25, 0.4, "#f4f4e8"), TXT("GOOD LUCK", 0, -0.96, 1.25, 1.0, 0.22, "#ffd84a")) | | at 0,1.5,-1 3.6 | bell@bell ; bell@hundred ; creak@old
It's only for a day. Last year, it was ^Kevin. | rue() | kevin angry hands_hips | up | tick@day ; boing@Kevin
He yelled at a ^cloud. He took three naps. | rue() | kevin angry point_up * | up | thud@cloud ; tick@naps
He had candy in his pocket. Nobody knows how ^old it was. | ECO() | kevin smile hold | cl | ding@candy ; boing@old

This morning, the bell ^rang. | ECO() | moi@-.45 scared ; ami@.45 scared | two | bell@bell ; heartbeat
Ninety-eight. Ninety-nine. A ^hundred. | ECO() | moi scared | cl | bell@Ninety-eight ; bell@Ninety-nine ; bell@hundred
We all looked at each other. Nobody had ^changed. | ECO() | ami@-.45 confused look_around ; moi@.45 confused look_around | two | heartbeat@looked ; tick@changed
Then we looked at our ^teacher. | ECO() | moi shocked point | up | sting@teacher
She was ^six. | ECO() | mprof scared | at 0,1.05,-2.6 4.3 | boing@six ; pop
"Where's my ^mommy?" she said. | ECO() | mprof cry * | cl 1.1 | heartbeat@mommy
She looked at the math on the board. She started to ^cry. | ECO(*TAB("48 x 12 = ?", "7 x 96 = ?", y=2.75)) | mprof cry | at 0,1.6,-2.8 4.8 | thud@math ; heartbeat@cry

So for one day, ^we were the teachers. | ECO() | moi@-.45 determined ; ami@.45 happy | two | ding@we ; chime
We gave her a ^snack. We let her pick the story. She wanted the duck one. Twice. | ECO() | ami@-.5 happy ; mprof@.45 happy laugh | two 1.25 | pop@snack ; chime@story ; boing@Twice
At three, the bell rang. She was ^tall again. She didn't say a word. | ECO() | prof embarrassed | up 1.1 | bell@bell ; magic@tall
But there was no ^homework. And there was a duck on the board. | ECO(*TAB("NO HOMEWORK"), B(0, -3.97, 0.5, 0.3, 0.02, 1.35, "#ffe060"), B(0.2, -3.96, 0.26, 0.24, 0.02, 1.58, "#ffe060"), B(0.36, -3.95, 0.12, 0.06, 0.02, 1.64, "#ff8a2a"), B(0.22, -3.94, 0.04, 0.04, 0.02, 1.71, "#1a1a1a")) | | at 0,1.8,-3.9 3.8 | chime@homework ; boing@duck
Subscribe. And tell me: what were you like when you were ^six? | ECO() | moi@-.4 happy wave ; mprof@.45 happy wave | two 1.25 | "AT SIX?"@six ; chime
''', "Here, on day 100 of school, someone turns 100 👵")
