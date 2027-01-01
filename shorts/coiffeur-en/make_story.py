import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e8b88c", "shirt": "#e84a6a", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#3a4a5a", "shoes": "#4ae0a0", "hair": {"style": "messy", "color": "#a8501a"}}, ("#a8501a", "long", "#4a7ac8"),
     otto={"skin": "#f0dcc8", "shirt": "#f4f4f8", "shirt_detail": "buttons", "shirt2": "#3a6ac8", "pants": "#2a2a3a", "hair": {"style": "bald"}, "mustache": "#14141c"})
CAST["ras"] = dict(CAST["moi"], hair={"style": "short", "color": "#a8501a"}); CAST["clone"] = dict(CAST["moi"], skin="#d8d0c4", shirt="#5a5a64", shirt2="#4a4a52")
JC = ["#a8501a", "#1a100a", "#e0b040", "#c8c8c8", "#5a3820", "#d8402a", "#3a2414", "#f0d890"]
JAR = lambda x, z, y, c, s=1.0: [B(x, z, 0.24 * s, 0.3 * s, 0.24 * s, y, "#a8d0e0"), B(x, z + 0.125 * s, 0.17 * s, 0.18 * s, 0.01, y + 0.03 * s, c), B(x, z, 0.26 * s, 0.05 * s, 0.26 * s, y + 0.3 * s, "#8a8a94")]
def BAR(*p, jars=True, shelf=-3.55, **k):
    o = []
    for r in range(3):
        yy = 1.0 + 0.62 * r; o += [B(0, shelf, 3.0, 0.06, 0.34, yy - 0.06, "#8a5a34")]
        if jars:
            for i in range(7): o += JAR(-1.2 + 0.4 * i, shelf, yy, JC[(i + 3 * r) % 8])
    return R("home", *o, *p, bare=True, wall="#8ab0b8", window_x=-3.4, **k)
Z0["BAR"] = -2.0; LOOKS = {"BAR": "INDOOR_WARM"}
go('''
In this town, the barber keeps your ^hair. | BAR() | otto smile | at 0,1.6,-2.3 4.2 | hook "WHY DOES HE KEEP IT?" ; click@barber ; sting@hair
All of it. In little jars. With your ^name on them. | BAR() | | at 0,1.7,-3.5 3.4 | tick@jars ; heartbeat@name
Otto's really good. And it's free. So nobody ^asks. | BAR() | otto happy bow | up 1.1 | ding@free ; heartbeat@asks
"It's for a ^project," he says. | BAR() | otto smile * | cl 1.1 | heartbeat@project
He's been working on it for twenty ^years. | BAR() | otto proud hands_hips | up 1.1 | tick@twenty ; heartbeat@years
My dad has nine jars. My grandpa has ^one. It's really old. | rue() | papi embarrassed | up | tick@nine ; boing@one

Yesterday, it was ^my turn. | BAR(B(0, -2.0, 0.9, 0.5, 0.8, 0.0, "#c8303a")) | moi@0,-2.0 y.25 worried | at 0,1.45,-2.0 3.6 | bell@turn
Snip. Snip. ^Snip. | BAR() | ras bored | at 0,1.4,-2.0 3.0 | click@Snip ; click
He picked up my hair. He counted it. He ^smiled. | BAR(*JAR(0.3, -1.6, 1.05, "#a8501a", 1.3)) | otto happy hold | at 0,1.5,-2.0 3.4 | tick@picked ; tick@counted ; sting@smiled
"That's the last ^one," he said. "I'm finally done." | BAR() | otto amazed * | cl 1.1 | heartbeat@last ; sting@done

I forgot my ^hat. So I went back. | nrue() | ras worried walk | full | tick@hat
The lights were off. But there was a door ^open, in the back. | NOIR(P("door", 0, -3.6, color="#5a3a22"), glow(0.0, -3.3, 0.16, 1.9, 0.04, 0.1, "#ffd98a", 0.9)) | | at 0,1.2,-3.0 4.4 | click@lights ; creak@open
There were people in there. They were all standing ^still. | NOIR() | papa@-.85,-3.0 bored ; maman@0,-3.2 bored ; lea@.85,-3.0 bored | at 0,1.4,-2.8 5.0 | heartbeat@people ; sting@still
There was my dad. There was my ^grandpa, but he was young. | NOIR() | papa@-.5,-2.6 bored ; papi@.5,-2.6 bored | at 0,1.6,-2.5 4.2 | heartbeat@dad ; heartbeat@grandpa ; sting@young
And at the end, there was ^me. | NOIR() | clone bored | up | heartbeat@end ; sting@me
With my old ^hair. | NOIR() | clone bored | cl | heartbeat@hair
I wanted to run. But I couldn't look ^away. | NOIR() | ras scared | cl | heartbeat@run ; heartbeat@away
And then it ^blinked. | NOIR() | clone smile | cl .85 | sting@blinked ; shake@blinked
Behind me, Otto locked the ^door. "Good," he said. "Now there's two. We only need one." | NOIR() | otto smile * | cl 1.1 | click@locked ; thud@door ; heartbeat@two ; sting@one
Subscribe for ^part two! | NOIR() | clone@-.45 smug ; ras@.45 scared | two | "PART 2?" ; thud
''', "Here, the barber keeps your hair ✂️ (Part 1)")
