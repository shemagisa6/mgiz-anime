import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f2c79b", "shirt": "#4a7ad8", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#8a6a4a", "shoes": "#e84a4a", "hair": {"style": "spiky", "color": "#2a1a10"}}, ("#2a1a10", "long", "#e8a03a"),
     megan={"skin": "#f7d8b8", "shirt": "#f07ab0", "shirt_detail": "heart", "shirt2": "#ffffff", "pants": "#5a4a8a", "shoes": "#ffffff", "hair": {"style": "pigtails", "color": "#e0b040"}, "kid": True, "freckles": True},
     bell={"skin": "#c68a5a", "shirt": "#8a4a6a", "shirt_detail": "scarf", "shirt2": "#e8d0a0", "pants": "#4a3a3a", "hair": {"style": "bun", "color": "#d8d8e0"}, "glasses": True})
def YS(*p, **k): return champ(B(0, -1.1, 2.4, 0.08, 0.8, 0.82, "#a87848"), *[B(x, -1.1, 0.08, 0.82, 0.08, 0, "#8a5a34") for x in (-1.1, 1.1)], B(0, -4.0, 2.4, 0.6, 0.06, 2.3, "#f4ecd0"), TXT("YARD SALE", 0, -3.95, 2.6, 2.0, 0.36, "#c8323a"), *[B(s * 1.1, -4.0, 0.08, 2.4, 0.08, 0, "#6b4226") for s in (-1, 1)], *p, **k)
Z0["YS"] = -1.9; LOOKS = {"YS": "DAY_SUN"}
BX = lambda n, x=0, z=-0.95: [B(x, z, 0.78, 0.4, 0.46, 0.9, "#c89860"), B(x, z + 0.24, 0.66, 0.24, 0.02, 0.98, "#f4f0e0"), TXT(n, x, z + 0.26, 1.1, 0.54, 0.18, "#2a2a3a")]
go('''
In this town, there's a yard sale that sells your ^future. | YS(*BX("YOU")) | bell smile wave | at 0,1.6,-1.8 4.6 | hook "YOUR FUTURE: $1" ; magic ; sting@future
Everything's one ^dollar. You just look for the box with your name on it. | YS(*BX("LEO", -0.5), *BX("MIA", 0.5)) | | at 0,1.1,-0.9 3.6 | ding@dollar ; tick@box
My dad found a ^cane. He put it back. | YS(B(0.45, -0.9, 0.07, 0.95, 0.07, 0.9, "#6a4224"), B(0.36, -0.9, 0.24, 0.07, 0.07, 1.8, "#6a4224")) | papa shocked | up 1.15 | tick@cane ; boing@back
My sister found a ^trophy. She won't shut up about it. | YS(B(0, -0.9, 0.3, 0.1, 0.24, 0.9, "#5a3a22"), B(0, -0.9, 0.09, 0.2, 0.09, 1.0, "#f0c030"), B(0, -0.9, 0.36, 0.34, 0.26, 1.18, "#f0c030")) | lea proud cheer | at 0,1.5,-1.6 3.6 | chime@trophy ; boing@shut
The mayor found a mug that said: ^Ex-Mayor. He bought it, and he buried it. | YS(B(0, -0.9, 0.5, 0.42, 0.34, 0.9, "#f4f4fa"), B(0.3, -0.9, 0.12, 0.24, 0.1, 0.98, "#f4f4fa"), TXT("EX-MAYOR", 0, -0.7, 1.12, 0.42, 0.13, "#c8202e")) | maire angry | at 0,1.6,-1.6 3.4 | sting@Ex-Mayor ; thud@buried

Yesterday, I found ^mine. | YS(*BX("LEO")) | moi amazed | at 0,1.12,-1.6 3.9 | magic@mine
A pair of glasses. A key to a house. A ^leash! | YS(B(-0.5, -0.9, 0.18, 0.12, 0.03, 0.92, "#1a1a22"), B(-0.28, -0.9, 0.18, 0.12, 0.03, 0.92, "#1a1a22"), B(-0.39, -0.9, 0.08, 0.03, 0.03, 0.99, "#1a1a22"), B(0.02, -0.85, 0.24, 0.05, 0.05, 0.93, "#f0c030"), B(0.14, -0.85, 0.05, 0.1, 0.05, 0.9, "#f0c030"), B(0.5, -0.9, 0.4, 0.06, 0.3, 0.91, "#e84a4a"), B(0.5, -0.9, 0.24, 0.07, 0.16, 0.91, "#a87848")) | | X([0.1, 2.6, 2.0], [0, 0.85, -0.9], [0.05, 2.45, 1.6]) | tick@glasses ; ding@key ; boing@leash
I'm getting a ^dog! | YS() | moi happy jump | up 1.1 | confetti ; chime@dog
And under all that, there was a little ring ^box. | YS(B(0, -0.9, 0.3, 0.2, 0.26, 0.9, "#8a2a4a"), B(0, -0.98, 0.3, 0.24, 0.05, 1.08, "#a83a5a"), glow(0, -0.85, 0.08, 0.08, 0.05, 1.12, "#fff0a0", 1.0)) | | at 0,1.1,-0.9 2.0 | heartbeat@ring ; magic@box
It said: for ^Megan. | CL(B(0, -1.0, 1.3, 0.8, 0.04, 1.0, "#fff0f4"), TXT("FOR MEGAN", 0, -0.96, 1.42, 1.0, 0.26, "#c8204a")) | | at 0,1.35,-1 3.4 | sting@Megan
Megan ^Potts? She put gum in my hair. On Tuesday! | YS() | moi shocked * | cl | thud@Potts ; boing@gum
I closed the box ^really fast. | YS(*BX("LEO")) | moi embarrassed | at 0,1.12,-1.6 3.7 | thud@closed

Then I saw her. She was at the next ^table. | YS(*BX("MEGAN")) | megan surprised | at 0,1.12,-1.6 3.9 | sting@her ; heartbeat@table
She was holding a photo. She looked at it. She looked at ^me. | YS() | megan shocked hold | cl | tick@photo ; heartbeat@it ; heartbeat@me
"^Ew," she said. "Ew," I said. | champ() | megan@-.45 angry cross_arms ; moi@.45 angry cross_arms | two | boing@Ew ; boing@said
And then she gave Miss Bell a dollar. And she put it in her ^pocket. | champ() | megan embarrassed | cl | ding@dollar ; heartbeat@pocket ; hearts@pocket
Subscribe. And tell me: what's in ^your box? | YS(*BX("YOU")) | | at 0,1.05,-0.9 2.7 | "OPEN IT?"@what's ; magic@your
''', "Here, a yard sale sells your future 📦")
