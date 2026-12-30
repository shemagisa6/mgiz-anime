import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#c68a5a", "shirt": "#e8e8f0", "shirt_detail": "stripes", "shirt2": "#3a5ab0", "pants": "#3a3a5a", "shoes": "#d83a3a", "hair": {"style": "long", "color": "#17100c"}}, ("#17100c", "bun", "#4a9a6a"),
     jumelle={"skin": "#f7dcc0", "shirt": "#f08a3a", "shirt_detail": "hoodie", "pants": "#3a4a3a", "hair": {"style": "short", "color": "#d8a040"}, "kid": True})
def EY(x, z, y, w, h, c): return [B(x + k * w * .62, z, w * .5, h, 0.04, y, c) if c.startswith('#2') else glow(x + k * w * .62, z, w * .5, h, 0.04, y, c, 1.4) for k in (-1, 1)]
go('''
In this town, one minute a day, you can't make a ^sound. | nplace(hour=9, minute=0) | | HORL | hook "SHHH..." ; bell ; sting@sound
Nine o'clock at night. Every TV turns off. Every baby stops ^crying. | rue()/NIGHT | mamie@-.5 scared ; maire@.5 scared | two | click@TV ; heartbeat@baby ; heartbeat@crying
Because that's when it ^listens. | VIDE(*EY(0, -3.0, 1.6, 0.3, 0.14, "#ffe070")) | | at 0,1.5,-3 3.0 | thud ; heartbeat ; sting@listens
We don't know what it is. We only know what it ^takes. | nrue() | papi scared * | cl | heartbeat ; sting@takes
Last year, the mayor ^sneezed. | SHOP() | maire surprised | cl | pop@sneezed ; boing
That's why we have a new ^mayor. | rue() | maman@0 embarrassed wave | up | tick ; boing@mayor

We all have our tricks. I hold my ^breath. | LIT() | moi@0,-2.4 y.42 worried sit | up | tick ; heartbeat@breath
Grandpa takes his ^teeth out. | KIN(B(0.35, -1.7, 0.22, 0.3, 0.22, 0.94, "#a8d8f0"), B(0.35, -1.66, 0.14, 0.07, 0.14, 1.0, "#ffffff")) | papi embarrassed | up | tick ; boing@teeth
But last night, at eight fifty-nine, my friend Theo ^slept over. | LIT() | jumelle@-.45 happy wave ; moi@.45 worried | two | tick ; heartbeat@slept
Theo just moved here. And I forgot to tell him the ^rule. | LIT() | moi shocked | cl | heartbeat ; sting@rule
^Nine o'clock. | nplace(hour=9, minute=0) | | HORL | bell ; thud
The lights went out. I put my hand on his ^mouth. | LIT() /DARK | jumelle@-.3 confused ; moi@.3 scared reach r-60 | two | click@lights ; heartbeat@mouth
Ten seconds. Twenty. Something was breathing behind the ^window. | LIT(B(0, -4.12, 1.15, 1.25, 0.05, 1.18, "#5a3a24"), B(0, -4.09, 1.0, 1.1, 0.05, 1.25, "#02020a"), *EY(0, -4.05, 1.75, 0.4, 0.16, "#ffe070")) /DARK | | at 0,1.6,-4 3.2 | heartbeat ; heartbeat@Twenty ; sting@window
Forty. Fifty. We were almost ^there. | LIT() /DARK | jumelle@-.4 scared ; moi@.4 scared | two | heartbeat ; heartbeat@Fifty
And then, Theo's stomach ^growled. | LIT() /DARK | jumelle@0 embarrassed | cl | thud@growled ; sting ; shake@growled
The window ^opened. | LIT(B(0, -4.1, 1.1, 1.2, 0.05, 1.2, "#02020a"), B(-0.9, -3.9, 0.55, 1.2, 0.05, 1.2, "#5a3a24"), B(0.9, -3.9, 0.55, 1.2, 0.05, 1.2, "#5a3a24")) /DARK | | at 0,1.6,-4 3.2 | creak@opened ; heartbeat
A long grey hand came in. And very slowly, it put down a ^sandwich. | LIT(B(0, -4.1, 1.1, 1.2, 0.05, 1.2, "#02020a"), B(0, -3.0, 0.3, 0.24, 2.2, 1.25, "#8a92a4"), *[B(-0.18 + 0.12 * i, -1.75, 0.08, 0.1, 0.4, 1.28, "#8a92a4") for i in range(4)], B(0, -1.6, 0.44, 0.09, 0.4, 0.98, "#e0b070"), B(0, -1.6, 0.48, 0.05, 0.42, 1.07, "#6ac84a"), B(0, -1.6, 0.44, 0.09, 0.4, 1.12, "#e0b070"))/NIGHT | | at 0,1.35,-2.2 3.4 | creak@hand ; heartbeat@slowly ; ding@sandwich
Oh. It was never ^hunting. It was checking if we were hungry. | LIT() | moi@0 amazed * | cl | chime@hunting ; boing@hungry
So... where's the old ^mayor? | LIT() | jumelle@0 confused * eat | up | tick ; sting@mayor
Subscribe if you want to ^know. Quietly. | nrue(*EY(0, -3.0, 2.2, 0.5, 0.2, "#ffe070")) | maire@0,-0.4 happy eat | full | heartbeat@know ; boing@Quietly
''', "Here, one minute a day, nobody can make a sound 🤫")
