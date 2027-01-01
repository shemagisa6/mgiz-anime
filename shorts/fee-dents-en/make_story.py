import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f4d0b0", "shirt": "#8ad0c0", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#4a5a8a", "shoes": "#ffffff", "hair": {"style": "messy", "color": "#d8b060"}}, ("#d8b060", "bun", "#c86a5a"))
TTH = lambda s=1.0, y=1.0, c="#fdfbf0", *p: VIDE(glow(0, -1.6, 2.2 * s, 2.2 * s, 0.04, y - 0.5 * s, "#3a4a7a", 0.3), B(0, -1.0, 0.9 * s, 0.7 * s, 0.6 * s, y + 0.3 * s, c), *[B(a * s, -1.0, 0.3 * s, 0.4 * s, 0.4 * s, y - 0.05 * s, c) for a in (-0.27, 0.27)], *p)
LITD = dict(LIT(), night=False)
go('''
In this town, the tooth fairy gives ^change. | TTH() | | at 0,1.4,-1 4.6 | hook "$1 PER TOOTH" ; magic ; ding@change
You leave a tooth. You get a ^dollar. There's a little receipt. She's very professional. | LITH() | moi happy | up | tick@tooth ; ding@dollar ; boing@professional
She doesn't take ^baby carrots. We've tried. | LITH() | moi embarrassed shrug | up | boing@carrots
My cousin tried ^popcorn. He got a warning letter. | LITH() | moi laugh | up | pop@popcorn ; boing@warning
And she never, ever makes a ^mistake. | LITD/INDOOR_WARM | maman smile | up | chime@mistake
She's got a little badge. She's got a ^clipboard. | LITD/INDOOR_WARM | maman smile * | cl | ding@badge ; ding@clipboard

Last night, I lost my front ^tooth. | LITH() | moi laugh | cl | pop@tooth
I put it under my pillow. I went to ^sleep. | LIT()/NIGHT | moi@0,-2.7 y.55 sleepy lie | bed | tick@pillow ; heartbeat@sleep
I had a ^dream about somebody chewing. | LIT()/NIGHT | moi@0,-2.7 y.55 worried lie | bed | heartbeat@dream ; creak@chewing
And in the morning, there wasn't a ^dollar. | LITD/INDOOR_WARM | moi confused | up | chime@morning ; boing@dollar
There were two ^teeth. | VIDE(*TTH(0.6, 1.3)["pieces"], B(-1.0, -1.0, 0.01, 0.01, 0.01, 0, "#000000")) | | at 0,1.5,-1 4 | heartbeat@two ; sting@teeth
One was mine. The other one was ^bigger. | TTH(1.2, 0.9) | | at 0,1.4,-1 4 | tick@mine ; sting@bigger
And it was ^sharp. | TTH(1.2, 0.9) | | at 0,1.4,-1 2.8 | sting@sharp
There was a note, in really neat ^handwriting. | LITD/INDOOR_WARM | moi worried hold | up | tick@note ; heartbeat@handwriting
"Dear Sam. Please ^stop. I can't take these." | paper(["DEAR SAM,", "PLEASE STOP.", "I CAN'T TAKE", "THESE."], size=0.32) | | at 0,1.5,-1 4.6 | heartbeat@Dear ; sting@stop
"They're not ^yours." | paper(["THEY'RE", "NOT YOURS."], size=0.32) | | at 0,1.5,-1 3.8 | sting@yours
I've lost three teeth. I ^counted. | LITD/INDOOR_WARM | moi scared | cl | tick@three ; heartbeat@counted
I checked with my tongue. ^Twice. | LITD/INDOOR_WARM | moi worried | up | tick@checked ; heartbeat@Twice
I looked under my ^pillow. | LITD/INDOOR_WARM | moi scared reach | up | creak@looked ; heartbeat@pillow
There were ^eleven. | VIDE(glow(0, -1.7, 3, 2.4, 0.04, 0.4, "#3a4a7a", 0.3), *[B(-0.75 + 0.5 * (i % 4), -1.0, 0.3, 0.34, 0.3, 0.7 + 0.55 * (i // 4), "#fdfbf0") for i in range(11)]) | | at 0,1.4,-1 4.6 | tick ; tick ; sting@eleven ; shake@eleven
None of them were from a ^person. | LITD/INDOOR_WARM | moi shocked | extreme | heartbeat ; sting@person
And my dog was sitting by the ^door. And he was smiling. | HAL(*cat(0, -1.4, 0, 1.3, "#a8703a", "#e8c8a0"), *[B(-0.15 + 0.1 * i, -0.86, 0.085, 0.1, 0.03, 0.46, "#fdfbf0") for i in range(4)]) | | at 0,0.6,-1.4 3.2 | boing@dog ; heartbeat@door ; sting@smiling
I don't have a ^dog. | LITD/INDOOR_WARM | moi shocked | cl | heartbeat ; sting@dog
Subscribe for ^part two! | HAL(*eyes(0, -3.4, 0.9, "#ffe040", 1.2))/DARK | | at 0,1.2,-3.4 4.6 | "PART 2?" ; heartbeat ; creak
''', "Here, the tooth fairy left a note 🦷 (Part 1)")
