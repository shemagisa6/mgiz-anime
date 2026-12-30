import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#7a4a30", "shirt": "#e8c23a", "shirt_detail": "heart", "shirt2": "#e8433a", "pants": "#3a4a7a", "shoes": "#ffffff", "hair": {"style": "pigtails", "color": "#140c08"}}, ("#140c08", "bun", "#5a9ad8"),
     sam={"skin": "#f0c8a8", "shirt": "#bfe0f0", "shirt_detail": "plain", "shirt2": "#ffffff", "pants": "#bfe0f0", "shoes": "#ffffff", "hair": {"style": "none", "color": "#000000"}, "hat": {"type": "beanie", "color": "#e8583a"}, "kid": True})
HIL = lambda on=1, *p: dict(type="field", night=True, pieces=[B(0, -7, 9, 1.4, 4, 0, "#2f6a3a"), B(0, -7, 5.5, 0.9, 3, 1.4, "#357a42"), B(0, -7, 2.6, 2.2, 1.6, 2.3, "#8a94a8"), B(0, -7, 2.9, 0.2, 1.9, 4.5, "#5a6478"), *[glow(x, -6.17, 0.42, 0.42, 0.04, y, "#ffe08a", 1.4) if (on and x == 0.7 and y == 3.7) else B(x, -6.17, 0.42, 0.42, 0.04, y, "#3a4458") for x in (-0.7, 0, 0.7) for y in (2.8, 3.7)], *p])
WI = lambda on: CL(B(0, -1.1, 2.0, 2.0, 0.1, 0.5, "#e8dcc0"), glow(0, -1.04, 1.7, 1.7, 0.04, 0.65, "#ffe08a", 1.0) if on else B(0, -1.04, 1.7, 1.7, 0.04, 0.65, "#1a2238"), B(0, -1.0, 0.08, 1.7, 0.06, 0.65, "#e8dcc0"), B(0, -1.0, 1.7, 0.08, 0.06, 1.46, "#e8dcc0"))
LOOKS = {"HIL": "NIGHT"}
go('''
In this town, at nine o'clock, everybody turns their lights ^off. | nplace(hour=9, minute=0) | | HORL | hook "9:00 P.M." ; bell@nine ; click@off
And on. And off. Three ^times. | WI(1) | | at 0,1.4,-1 4.6 | click@on ; click@off ; click@times
Every house. Every night. Even the ^mayor. | nrue() | maire proud | up | tick@house ; tick@night ; ding@mayor
We do it for ^Sam. | HIL() | | at 0,3.0,-6.5 11 | chime ; hearts@Sam
Sam was sick. He was nine. He lived in the hospital, up on the ^hill. | LITH() | sam smile wave | up | heartbeat@sick ; tick@nine ; heartbeat@hill
He couldn't sleep. He said that at night, it felt like the whole town had ^forgotten him. | LITH() | sam sad * | cl | heartbeat@sleep ; heartbeat@forgotten
So one night, his mom flicked her lights at him. And he flicked his ^back. | HIL() | | at 0.2,3.4,-6.2 6.4 | click@flicked ; click ; hearts@back
The next night, it was her street. By Friday, it was ^everybody. Three blinks. "Good night, Sam." | nrue() | boulanger@-.5 happy ; mamie@.5 love | two | click@street ; click@Friday ; chime@Good
And from the hill, every night, three blinks. "Good night, ^town." | HIL() | | at 0.3,3.4,-6.2 5.6 | click ; click@blinks ; click@night ; hearts@town

I love that story. I do our lights ^myself. | HAL()/NIGHT | moi happy reach | up | click@lights ; chime@myself
Yesterday, a man came into the bakery. He had a little ^girl with him. | SHOP() | papa happy | up | bell@man ; tick@girl
"Hi," he said to the baker. "You probably don't remember me. I'm ^Sam." | SHOP() | papa smile * | cl | chime@Hi ; ding@Sam
The baker cried for ten minutes. He gave him all the ^donuts. | SHOP() | boulanger cry hug | up | hearts@cried ; confetti@donuts
"I got better," said Sam. "I left when I was ^ten. That was thirty years ago." | SHOP() | papa happy * | cl | chime@better ; tick@ten ; heartbeat@thirty
"They closed the hospital right after ^that." | SHOP() | papa smile * | cl .9 | tick@closed ; sting@that
Nobody said ^anything. | SHOP() | boulanger shocked | cl | heartbeat@Nobody ; heartbeat
Because last night, at nine, I did our lights. ^Three times. | WI(0) | | at 0,1.4,-1 4.4 | bell@nine ; click@lights ; click@Three ; click@times
And from the top of the hill, somebody ^answered. | HIL() | | at 0,3.1,-6.2 9 | click ; click@somebody ; click@answered ; sting
Subscribe. And tell me: would ^you go up there? | nrue() | moi scared | cl | "WOULD YOU GO?"@would ; heartbeat ; sting@there
''', "Here, everyone blinks their lights at 9 PM 💡")
