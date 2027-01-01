import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#4a8ae0", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#5a4a3a", "shoes": "#e8433a", "hair": {"style": "curly", "color": "#c86a2a"}, "freckles": True}, ("#c86a2a", "bun", "#8a6ac8"))
TV = lambda *p, on=1: VIDE(B(0, -1.8, 2.4, 1.9, 0.6, 0.8, "#4a3426"), glow(0, -1.48, 2.0, 1.5, 0.04, 1.0, "#cfe0ea" if on else "#10141c", 0.7 if on else 0.02), B(0, -1.8, 1.4, 0.8, 0.5, 0, "#3a281c"), *p)
CAST["dad2"] = {"skin": "#d8d4cc", "shirt": "#6a7a70", "shirt_detail": "collar", "shirt2": "#e8e8e8", "pants": "#4a4a50", "shoes": "#2a2a2e", "hair": {"style": "curly", "color": "#8a7468"}, "scale": 1.0}
CAST["mom2"] = {"skin": "#d8d4cc", "shirt": "#8a7a92", "shirt_detail": "plain", "shirt2": "#e8e8e8", "pants": "#4a4a50", "shoes": "#2a2a2e", "hair": {"style": "long", "color": "#8a7468"}, "scale": .96, "fscale": .96}
CAST["boy2"] = {"skin": "#d8d4cc", "shirt": "#7a8aa0", "shirt_detail": "stripes", "shirt2": "#e8e8e8", "pants": "#4a4a50", "shoes": "#2a2a2e", "hair": {"style": "curly", "color": "#8a7468"}, "kid": True, "scale": .8}
FAM = lambda *p: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#8a9aa8", wall_texture="plaster", floor="#5a646e", pieces=[B(0, -3.0, 3.4, 1.3, 0.5, 0, "#6a747e"), B(-1.16, -0.9, 0.34, 2.5, 0.4, 0.35, "#4a3020"), B(1.16, -0.9, 0.34, 2.5, 0.4, 0.35, "#4a3020"), B(0, -0.9, 2.66, 0.3, 0.42, 2.35, "#4a3020"), B(0, -0.9, 2.66, 0.55, 0.42, 0.1, "#4a3020"), *[B(-0.7 + 0.35 * i, -0.68, 0.16, 0.16, 0.05, 0.3, "#c8a040") for i in range(3)], *p])
LOOKS = {"FAM": "INDOOR_COOL"}; ZS = {"FAM": -2.0}
go('''
In this town, never watch channel ^thirteen. | FAM() | dad2@-.45 bored ; mom2@.45 bored | at 0,1.45,-1 7 | hook "CHANNEL 13" ; click ; sting@thirteen
There's nothing wrong with it. It's just a ^family. | FAM() | dad2@-.45 bored ; mom2@.45 bored | at 0,1.45,-1 6.4 | tick@wrong ; heartbeat@family
They sit on a couch. They're watching ^TV. That's the whole show. | FAM() | dad2@-.45 bored ; mom2@.45 bored | at 0,1.45,-1 6.4 | tick@couch ; boing@show
No music. No commercials. They never get ^up. | FAM() | dad2@-.45 bored ; mom2@.45 bored | at 0,1.45,-1 5.6 | tick@music ; tick@commercials ; heartbeat@up
My mom put tape over the ^button. | HAL() | maman worried headshake | up | click@tape ; heartbeat@button
She said it was ^broken. She said it really fast. | HAL() | maman worried * | cl | tick@broken ; heartbeat@fast
On Saturday, I was home alone. I took off the ^tape. | HAL()/NIGHT | moi smug reach | up | bell@Saturday ; creak@tape
^Click. | FAM() | dad2@-.45 sad ; mom2@.45 sad | at 0,1.45,-1 6.4 | click@Click
There was a mom and a dad on a couch. They looked really ^sad. | FAM() | dad2@-.45 sad ; mom2@.45 sad | at 0,1.45,-1 6.4 | heartbeat@couch ; heartbeat@sad
They had a couch just like ^ours. | HAL()/NIGHT | moi confused | cl | heartbeat ; sting@ours

"^Hey," said the dad. "He's watching." | FAM() | dad2@0 shocked * | at 0,1.55,-1.4 4.8 | thud@Hey ; sting@watching
I dropped my ^popcorn. | HAL()/NIGHT | moi shocked | cl | pop@popcorn ; heartbeat
"Oh, honey," said the mom. She put her ^hand on the glass. "He's gotten so big." | FAM() | mom2@0 cry hold_up * | at 0,1.55,-1.4 4.8 | heartbeat@honey ; thud@glass ; sting@big
"Do I know ^you?" I said. | HAL()/NIGHT | moi scared * | cl | heartbeat@know
"You did," said the dad. "Until you were ^four." | FAM() | dad2@0 sad * | at 0,1.6,-1.4 4.4 | heartbeat@did ; sting@four
And I heard a key in the front ^door. | HAL()/DARK | moi shocked look_around | up | click@key ; creak@door
"Listen to me," said the mom on TV, really ^fast. "Those people are very nice. They're very good actors." | FAM() | mom2@0 scared * | at 0,1.6,-1.4 4.2 | thud@Listen ; heartbeat@nice ; sting@actors
"We're ^home!" said my mom. | HAL()/NIGHT | maman@.45 smile ; papa@-.45 smile | two | chime@home ; heartbeat ; sting
"What are you watching, ^sweetie?" | HAL()/NIGHT | maman smile * | cl .85 | heartbeat@watching ; sting@sweetie
Subscribe for ^part two! | FAM() | dad2@-.55 smile ; mom2@.55 smile ; boy2@0,-1.6 sad | at 0,1.45,-1 6.4 | "PART 2?" ; click ; sting
''', "Here, never watch channel 13 📺 (Part 1)")
