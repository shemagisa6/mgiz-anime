import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#d8a078", "shirt": "#e87a3a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#3a4a5a", "shoes": "#ffffff", "hair": {"style": "messy", "color": "#1a1210"}}, ("#1a1210", "ponytail", "#5ab0a0"))
def TL(on, x=0, z=-1.0, y=0.0): return [B(x, z, 0.16, 1.4, 0.16, y, "#2a2a34"), B(x, z, 0.8, 2.0 if on != "b4" else 2.55, 0.4, y + 1.2, "#1a1a22"), *[(glow(x, z + 0.22, 0.46, 0.44, 0.05, y + 1.35 + 0.58 * i, c, 0.22) if k == on else B(x, z + 0.22, 0.46, 0.44, 0.05, y + 1.35 + 0.58 * i, d)) for i, (k, c, d) in enumerate((("g", "#18d840", "#123a1c"), ("y", "#ffb800", "#3a3010"), ("r", "#ff1818", "#3a1010")))], *([glow(x, z + 0.22, 0.46, 0.44, 0.05, y + 3.09, "#2a5aff", 0.3)] if on == "b4" else [])]
FEU = lambda on, *p: rue(*TL(on), *p); NFEU = lambda on, *p: nrue(*TL(on), *p); LOOKS = {"NFEU": "NIGHT"}
CARX = lambda x=0, z=-0.4, c="#4a9ae0": [B(x, z, 2.2, 0.55, 1.1, 0.25, c), B(x, z, 1.2, 0.5, 1.0, 0.8, "#bfe0f4"), *[B(x + s * 0.7, z + 0.5, 0.42, 0.42, 0.14, 0.05, "#16161c") for s in (-1, 1)]]
go('''
In this town, the traffic light has a fourth ^color. | FEU("r") | | at 0,1.7,-1 6.6 | hook "RED. YELLOW. GREEN. ..." ; click ; sting@color
Red means stop. Green means go. Yellow means go, but ^guilty. | FEU("y") | | at 0,1.9,-1 5.4 | thud@stop ; ding@go ; boing@guilty
And blue means: turn off your engine, and close your ^eyes. | NFEU("b4") | | at 0,2.25,-1 6 | magic@blue ; click@engine ; sting@eyes
It lasts for one ^minute. Everybody does it. Even the police. | nrue() | papa sleepy | up | tick@minute ; tick@police
You hear something cross the ^street. It takes a while. It's big. | nrue() | maman sleepy | cl | thud@something ; thud@street ; thud@big
Then it goes ding. It's green. And you drive ^home. | FEU("g") | | at 0,1.8,-1 5.6 | ding@ding ; chime@green ; tick@home
Nobody talks about ^it. | rue() | prof worried headshake | up | heartbeat@it

I'm ten. I sit in the ^back. And I've got a phone. | VIDE() | moi smug phone | up | tick@ten ; boing@phone
So on Friday night, it went ^blue. | NFEU("b4") | | at 0,2.25,-1 6 | bell@Friday ; magic@blue
My dad turned off the car. He closed his ^eyes. | VIDE() | papa sleepy | cl | click@car ; heartbeat@eyes
I closed mine, too. But I held up my phone, and I pressed ^record. | VIDE() | moi sleepy hold_up | up | heartbeat@closed ; click@record
Thud. Thud. ^Thud. | nrue(*CARX()) | | at 0,0.9,-0.4 6 | thud@Thud ; shake ; thud ; thud ; shake
It ^stopped. It was right next to my window. | VIDE() | moi sleepy | cl | heartbeat@stopped ; sting@window
I could feel it, ^breathing on the glass. | VIDE() | moi sleepy | cl .85 | creak@breathing ; heartbeat ; heartbeat
And then: ding. ^Green. | NFEU("g") | | at 0,1.8,-1 5.4 | ding@ding ; chime@Green
I watched the video in my ^bed. It was really dark. | LITH() | moi worried phone | up | heartbeat@video ; tick@dark
There was a big ^eye. Right up against the window. It was looking at the phone. | VIDE(glow(0, -1.4, 2.4, 1.7, 0.1, 0.9, "#ffe040", 1.0), B(0, -1.33, 0.5, 1.5, 0.05, 1.0, "#0a0a10")) | | at 0,1.5,-1.4 7.4 | sting@eye ; shake@window ; heartbeat@looking
And under my window, on ^my street, something was glowing. Blue. | LITH(glow(0, -3.3, 2.0, 0.05, 1.0, 0.03, "#5a8aff", 1.6)) | moi shocked | cl | heartbeat@under ; magic@glowing ; sting@Blue
Subscribe for ^part two! | NFEU("b4", *eyes(1.6, -3.4, 3.2, "#ffe040", 1.6)) | | at 0.2,2.0,-1 6.4 | "PART 2?" ; thud ; shake
''', "Here, the traffic light turns blue 🚦 (Part 1)")
