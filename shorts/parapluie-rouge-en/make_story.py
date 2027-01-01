import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#d8a078", "shirt": "#e8b83a", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#3a5a6a", "shoes": "#3a6a4a", "hair": {"style": "bob", "color": "#2a1a14"}}, ("#2a1a14", "long", "#8a5ab8"),
     omb={"skin": "#2a2a34", "shirt": "#1a1a22", "shirt_detail": "jacket", "shirt2": "#2a2a34", "pants": "#1a1a22", "shoes": "#0e0e14", "hair": {"style": "bald", "color": "#1a1a22"}, "faceless": True})
UMB = lambda x=0.0, z=0.0, c="#e8202e", y=2.1: [B(x, z, 1.5, 0.1, 1.5, y, c), B(x, z, 1.1, 0.12, 1.1, y + 0.1, c), B(x, z, 0.6, 0.12, 0.6, y + 0.22, c), B(x, z, 0.06, 0.2, 0.06, y + 0.32, "#14141c"), B(x + 0.52, z + 0.05, 0.05, 1.2, 0.05, y - 1.18, "#3a3a44")]
RF = [B(0, -2.9, 3.0, 4.4, 0.05, 1.0, "#7a9ab8"), *[B(-1.4 + 0.35 * i, -2.86, 0.14, 0.7 + 0.5 * (i % 3), 0.04, 0.5, "#7a9ab8") for i in range(9)], *[B(a, -2.84, 0.62, 0.8, 0.04, 3.5, "#eaf6ff") for a in (-0.75, 0.75)], *[B(a, -2.8, 0.26, 0.34, 0.04, 3.6, "#1a2a3a") for a in (-0.7, 0.8)], B(0, -2.84, 1.3, 0.16, 0.04, 2.6, "#1a2a3a")]
RUE = lambda *p, **k: rue(*p, **k); LOOKS = {"RUE": "OVERCAST"}
go('''
In this town, never share a red ^umbrella. | RUE(*UMB()) | omb idle | full 1.55 | hook "GET WET INSTEAD" ; rain ; sting@umbrella
Black ones are fine. Blue ones are ^fine. | RUE(*UMB(c="#3a6ad8")) | papi smile | full 1.55 | rain ; tick@Black ; ding@fine
But if it's raining, and somebody holds out a red one, you say, "No, thank you. I ^like the rain." | RUE() | maman worried * | cl | rain ; heartbeat@red ; tick@like
And you ^walk. You don't run. It's rude to run. | RUE() | prof scared walk | up | rain ; heartbeat@walk ; tick@rude
Half this town's got a ^cold. | RUE() | boulanger sad | cl | rain ; boing@cold
My grandma's had the same cold since ^March. | KI() | mamie sad | up | tick ; boing@March

I was waiting for the ^bus. It was pouring. | RUE() | moi sad | up | rain ; tick@bus ; thud@pouring
I was so ^cold. I couldn't feel my fingers. | RUE() | moi sad shiver | up | rain ; heartbeat@cold
And then I wasn't getting ^wet anymore. | RUE(*UMB(y=1.62)) | moi confused | up 1.2 | heartbeat ; sting@wet
There was something red over my ^head. | RUE(*UMB(y=1.62)) | moi scared | cl 1.1 | heartbeat@red ; sting@head
I looked ^down. I could see his shoes. | RUE() | omb@0 idle | at 0,0.3,0.1 2.4 | rain ; heartbeat@down ; sting@shoes
They were ^dry. In all that rain. | RUE() | omb@0 idle | at 0,0.25,0.1 1.9 | rain ; sting@dry
"No, thank you," I said. "I like the ^rain." | RUE(*UMB(y=1.62)) | moi scared * | cl | heartbeat@No ; heartbeat@rain
He didn't ^move. | RUE(*UMB()) | omb idle | up 1.2 | rain ; heartbeat ; sting@move
"I ^said," I said. "I like the rain." | RUE(*UMB(y=1.62)) | moi scared * | cl .9 | heartbeat@said
And he leaned down. And he ^whispered: "I know. I don't." | RUE(*UMB()) | omb idle | cl | rain ; creak@leaned ; sting@whispered ; heartbeat@know
And that's when I looked across the ^street. | RUE() | moi shocked | cl | rain ; heartbeat@looked
The rain had a ^face. It was as tall as the houses. And it was looking for him. | RUE(*RF) | | at 0,2.6,-3 10 | rain ; thud ; sting@face ; shake@tall ; heartbeat@looking
Subscribe for ^part two! | RUE(*UMB(), *RF) | omb@-.1 idle | full 2.3 | "PART 2?" ; rain ; thud ; shake
''', "Here, never share a red umbrella ☂️ (Part 1)")
