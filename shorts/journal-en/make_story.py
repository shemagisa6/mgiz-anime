import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#3a6ab8", "shirt_detail": "stripes", "shirt2": "#ffd23a", "pants": "#5a4a3a", "shoes": "#ffffff", "hair": {"style": "short", "color": "#8a4a1a"}, "freckles": True}, ("#8a4a1a", "bun", "#7ab05a"))
NP = lambda *l, pic=0: CL(B(0, -1.0, 2.0, 2.5, 0.06, 0.35, "#efe9da"), B(0, -0.96, 1.8, 0.03, 0.03, 2.38, "#2a2a30"), TXT("TOMORROW NEWS", 0, -0.95, 2.6, 1.8, 0.24, "#1a1a20"), *[TXT(t, 0, -0.95, 2.12 - 0.34 * i, 1.8, 0.32, "#c8202e" if "MISSING" in t else "#1a1a20") for i, t in enumerate(l)], *([B(0, -0.96, 0.9, 0.85, 0.03, 0.72, "#a8b8c8"), B(0, -0.93, 0.4, 0.36, 0.03, 0.98, "#f0c8a0"), B(0, -0.92, 0.44, 0.13, 0.03, 1.28, "#8a4a1a"), B(0, -0.93, 0.62, 0.26, 0.03, 0.72, "#3a6ab8"), B(-0.08, -0.91, 0.05, 0.07, 0.02, 1.12, "#14141c"), B(0.08, -0.91, 0.05, 0.07, 0.02, 1.12, "#14141c")] if pic else [B(-0.45 + 0.9 * (i % 2), -0.96, 0.75, 0.05, 0.03, 1.25 - 0.13 * (i // 2), "#9a968a") for i in range(12)]))
go('''
In this town, the newspaper comes one day ^early. | NP("CAKE FALLS", "ON MAYOR") | | at 0,1.4,-1 5.2 | hook "TOMORROW'S NEWS" ; thud ; sting@early
So on Monday, you read about ^Tuesday. | rue() | papa happy hold | up | tick@Monday ; ding@Tuesday
It's really ^useful. My dad brings an umbrella before it rains. | rue() | papa proud | cl | chime@useful ; boing@umbrella
My mom only reads the ^sales. | KI() | maman happy | up | ding@sales
Yesterday it said: Cake Falls on ^Mayor. | NP("CAKE FALLS", "ON MAYOR") | | at 0,1.4,-1 5 | tick@Yesterday ; boing@Mayor
So he stayed ^home. All day. In a helmet. | KI() | maire scared look_around | up | thud@home ; boing@helmet
It was his ^birthday. We brought him a cake. | KI(*cake(0, -1.8, 0.95, 1.2, 6)) | maire shocked | at 0,1.5,-1.9 4 | ding@birthday ; thud@cake ; shake@cake
You can't ^change it. Nobody's ever changed it. | rue() | prof worried headshake | up | thud@change ; heartbeat

I'm the one who delivers ^them. I get up at five. I never look. | rue()/MORNING | moi happy walk | full | bell@five ; tick@look
Today, I ^looked. | rue()/MORNING | moi shocked hold | up | heartbeat ; sting@looked
It was right there, on the ^front page. | rue()/MORNING | moi worried | cl | heartbeat@front
Local boy, ^missing. | NP("LOCAL BOY", "MISSING") | | at 0,1.4,-1 5 | thud@Local ; sting@missing
There was a ^picture. | NP("LOCAL BOY", "MISSING", pic=1) | | at 0,1.3,-1 4.6 | heartbeat@picture ; shake@picture
It was ^me. | rue()/MORNING | moi shocked | cl | thud@me ; sting
I read it really fast. "He was last seen at the corner of Mill Street, with a bag of ^newspapers." | rue()/MORNING | moi scared * | cl | heartbeat@seen ; heartbeat@Mill ; sting@newspapers
I looked at the ^sign. | rue(P("sign", 0, -0.6, text="MILL ST."))/MORNING | | at 0,1.5,-0.6 4 | tick@looked ; sting@sign
"Neighbors heard a car," it ^said. "Then nothing." | rue()/MORNING | moi scared look_around | up | heartbeat@car ; heartbeat@nothing
And behind me, very slowly, a car door ^opened. | rue()/MORNING | moi shocked | cl .9 | creak@slowly ; creak@opened ; sting@opened
"Get in," said the driver. He was holding the paper for ^Thursday. "There's still time. You've got to see page two." | VIDE() | papi@0 determined hold * | up | thud@Get ; heartbeat@Thursday ; sting@page
Subscribe for ^part two! | NP("SEE PAGE 2", pic=1) | | at 0,1.3,-1 5 | "PART 2?" ; heartbeat ; thud
''', "Here, the newspaper comes a day early 📰 (Part 1)")
