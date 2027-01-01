import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#8a5a3c", "shirt": "#4a8af0", "shirt_detail": "star", "shirt2": "#ffe04a", "pants": "#2a2a4a", "shoes": "#c84a3a", "hair": {"style": "afro", "color": "#140c08"}}, ("#140c08", "long", "#e0a04a"))
MOON = lambda c="#fff0b0", g=1.2, *p: dict(type="field", night=True, pieces=[glow(0, -5.0, 1.4, 1.4, 0.5, 2.9, c, g), glow(0, -5.0, 1.8, 0.8, 0.46, 3.2, c, g), glow(0, -5.0, 0.8, 1.8, 0.46, 2.7, c, g), *p])
LAD = lambda h=6, x=0, z=-2.2: [B(x + k * 0.32, z, 0.1, h, 0.1, 0, "#a8743f") for k in (-1, 1)] + [B(x, z, 0.64, 0.09, 0.1, 0.35 + 0.42 * i, "#c89a5a") for i in range(int(h / 0.42))]
LOOKS = {"MOON": "NIGHT"}; ZS = {"MOON": -1.0}
go('''
In this town, somebody has to change the ^moon. | MOON() | | at 0,3.2,-5 7.0 | hook "WHO'S NEXT?" ; magic ; sting@moon
It's a light bulb. A really, really ^big one. | CL(glow(0, -1.0, 0.9, 0.9, 0.7, 1.35, "#fff0b0", 1.2), B(0, -1.0, 0.44, 0.4, 0.44, 0.96, "#a0a4b0"), B(0, -1.0, 0.24, 0.12, 0.24, 0.85, "#4a4a54")) | | at 0,1.5,-1 3.6 | ding@bulb ; boing@big
It's up there with two screws and some ^tape. | MOON() | | at 0,3.2,-5 6.2 | tick@screws ; boing@tape
It lasts about a hundred ^years. Then it starts to flicker. | MOON("#c8b880", 0.6) | | at 0,3.2,-5 6.6 | tick@years ; click@flicker ; click
And they pull a ^name. One kid. Nobody over ten. The ladder won't hold. | place() | maire worried hold | up | tick@name ; boing@ladder
You get a ^helmet, a sandwich, and a whistle. | rue() | lea happy hold | up | ding@helmet ; pop@sandwich ; ding@whistle
And everybody says the same thing. "It's an ^honor." They don't look at you. | place() | maire embarrassed * | up | tick ; chime@honor ; heartbeat@look

On Tuesday, the moon went ^out. | MOON("#4a4a5e", 0.3) | | at 0,3.2,-5 6.6 | click@out ; thud
And I heard my ^name. | nrue() | moi shocked | cl | heartbeat ; sting@name
My mom packed the ^sandwich. She was crying into the mustard. | KIN() | maman cry | up | pop@sandwich ; boing@mustard
"What's the ^whistle for?" I asked. | KIN() | moi confused * | cl | tick@whistle
Nobody looked at ^me. | nrue() | papi@-.5 worried ; boulanger@.5 worried | two | heartbeat@me
So I climbed. Four hours. The town got ^tiny. | MOON("#3a3a4a", 0.05, *LAD()) | moi@0,-1.9 r180 determined climb y1.4 | at 0,2.5,-2 5.0 | creak@climbed ; creak ; heartbeat@tiny
I ate half the ^sandwich. I was saving the rest. | MOON("#3a3a4a", 0.05) | moi@0,-3.0 sad eat y1.4 | at 0,2.9,-3.1 3.6 | tick@sandwich ; heartbeat@rest
I put my hand on the ^glass. It was cold. | MOON("#3a3a4a", 0.05) | moi@0,-3.6 worried reach y1.6 | at 0,3.1,-3.8 4.0 | heartbeat@glass ; tick@cold
I unscrewed it. And there was something ^inside. | VIDE() | moi@0,-1.8 shocked | cl | creak@unscrewed ; sting@inside
A ^helmet. A sandwich. And a whistle. | CL(B(-0.4, -1.0, 0.5, 0.36, 0.5, 0.9, "#ffb02a"), B(0.18, -1.0, 0.36, 0.14, 0.34, 0.9, "#d8a860"), B(0.55, -1.0, 0.2, 0.14, 0.14, 0.9, "#c0c6d0"), B(0, -1.1, 1.7, 0.08, 0.9, 0.82, "#6a6a7a")) | | at 0,1.1,-1 3.6 | thud@helmet ; tick@sandwich ; sting@whistle
They were a hundred years ^old. | VIDE() | moi@0,-1.8 scared | cl | heartbeat@old
And behind the moon, in the dark, somebody ^whistled. | VIDE(*eyes(0, -3.4, 1.8, "#9ae0ff", 1.4)) | | at 0,1.7,-3.4 3.8 | heartbeat@dark ; bell@whistled ; sting@whistled
Subscribe for ^part two! | VIDE() | moi@0,-1.8 shocked | cl .85 | "PART 2?" ; bell
''', "Here, somebody has to change the moon 🌕 (Part 1)")
