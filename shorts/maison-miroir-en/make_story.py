import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f2c79b", "shirt": "#3a7ac8", "shirt_detail": "star", "shirt2": "#ffe060", "pants": "#4a4a5a", "shoes": "#e84a4a", "hair": {"style": "side", "color": "#3a2414"}}, ("#3a2414", "bob", "#c85a5a"))
CAST["faux"] = dict(CAST["moi"]); CAST["fmam"] = dict(CAST["maman"])
def WI(z=-3.0, lit=True, sign=None, curt=False, dark=False):   # the big window of the house across the street
    o = [B(0, z - 1.6, 6.5, 4.4, 0.1, 0, "#3a4a70"), B(-2.2, z, 2.6, 4.6, 0.24, 0, "#b0bcc8"), B(2.2, z, 2.6, 4.6, 0.24, 0, "#b0bcc8"), B(0, z, 1.9, 0.75, 0.24, 0, "#b0bcc8"), B(0, z, 1.9, 1.8, 0.24, 2.8, "#b0bcc8")]
    o += [B(x, z + 0.14, 0.1, 2.2, 0.08, 0.7, "#f4f0e8") for x in (-0.95, 0.95)] + [B(0, z + 0.14, 2.0, 0.1, 0.1, y, "#f4f0e8") for y in (0.68, 2.8)]
    if lit: o += [glow(0, z - 1.5, 1.9, 2.1, 0.04, 0.75, "#ffd98a", 0.35)]
    else: o += [glow(0, z - 1.5, 1.9, 2.1, 0.04, 0.75, "#4a6aa8", 0.25)]
    if curt: o += [B(-0.5, z - 0.05, 0.92, 2.1, 0.06, 0.75, "#a83a4a"), B(0.5, z - 0.05, 0.92, 2.1, 0.06, 0.75, "#a83a4a")]
    if sign: o += [B(0, z + 0.06, 1.1, 0.6, 0.04, 0.95, "#f8f4e8"), TXT(sign, 0, z + 0.1, 1.25, 0.86, 0.3, "#c8202e")]
    return o
VI = lambda *p, **k: dict(champ(*p, night=True), look="NIGHT"); Z0["VI"] = -3.7; LOOKS = {"VI": "NIGHT"}
go('''
In this town, the house across the street ^copies us. | VI(*WI()) | faux smile wave | at 0,1.6,-3.2 5.4 | hook "DON'T WAVE BACK" ; heartbeat@house ; sting@copies
I wave. He ^waves. | LIT() | moi smile wave | up | tick@wave ; tick@waves
I eat cereal. He eats ^cereal. | VI(*WI()) | faux bored eat | at 0,1.5,-3.2 3.6 | tick@eat ; tick@cereal
I do a stupid dance. He does it ^better. | VI(*WI()) | faux happy dance | at 0,1.4,-3.2 4.4 | chime@dance ; boing@better
There's a mom who looks like my mom. There's a dog who looks like our ^dog. | VI(*WI()) | fmam smile | at 0,1.6,-3.2 3.8 | heartbeat@mom ; boing@dog
Every house in town has ^one. You just close your curtains. | rue() | maman smile | up | tick@one ; click@curtains
And there's one rule. If they ever stop copying, you call the ^mayor. | nrue() | maire scared | up 1.1 | thud@rule ; sting@stop ; bell@mayor

Last Monday, I ^waved. | LIT() | moi smile wave | up | tick@waved
He ^didn't. | VI(*WI()) | faux worried | at 0,1.5,-3.2 3.8 | heartbeat ; sting
He just stood there. He looked ^scared. | VI(*WI()) | faux scared | at 0,1.6,-3.2 2.8 | heartbeat@stood ; heartbeat@scared
On Tuesday, his family was putting everything in ^boxes. | VI(*WI(), B(0.52, -3.4, 0.6, 0.5, 0.4, 0.75, "#c89860"), B(0.5, -3.4, 0.5, 0.4, 0.4, 1.25, "#b88850")) | fmam@-.3 scared | at 0,1.5,-3.2 4.0 | tick@Tuesday ; thud@boxes
On Wednesday, they turned off all the ^lights. | VI(*WI(lit=False)) | | at 0,1.6,-3.2 5.4 | click@lights ; thud@lights
I told my dad. He said it's probably just ^broken. | KIN() | papa worried shrug * | up | tick@dad ; heartbeat@broken

Last night, I couldn't ^sleep. I looked out the window. | LIT() | moi worried | up | heartbeat@sleep ; tick@window
He was ^there. He was holding a sign. | VI(*WI(lit=False, sign="RUN")) | faux scared | at 0,1.5,-3.2 4.4 | sting@there ; heartbeat@sign
It said: ^run. | = | faux scared | at 0,1.3,-2.9 2.3 | sting ; shake
And then he ^pointed. Not at me. | VI(*WI(lit=False)) | faux shocked point | at 0,1.6,-3.2 3.0 | heartbeat@pointed ; sting@Not
At the window right ^above mine. | nrue() | moi shocked | cl | heartbeat@window ; sting@above
We don't ^have a window above mine. | VI(*WI(z=-3.0, lit=False), *eyes(0, -3.6, 1.7, "#ff5a3a", 1.0)) | | at 0,1.6,-3.2 4.6 | thud@have ; heartbeat ; shake@above
Subscribe for ^part two! | LITH() | moi scared shiver | up | "PART 2?" ; thud
''', "Here, the house across the street copies us 🏠 (Part 1)")
