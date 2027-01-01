import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f2c79b", "shirt": "#d8483a", "shirt_detail": "scarf", "shirt2": "#3a6ab8", "pants": "#3a4a6a", "shoes": "#6a4a2a", "hair": {"style": "spiky", "color": "#c8702a"}, "freckles": True}, ("#c8702a", "long", "#3a8a6a"))
SN = "#cdd8e6"
def HOG(x=0, z=-1.5, y=0.0, s=1.0, hat=True, lst=False):
    b = lambda dx, dz, w, h, d, yy, c: B(x + dx * s, z + dz * s, w * s, h * s, d * s, y + yy * s, c)
    o = [b(0, 0, 0.56, 0.6, 0.44, 0, "#8a5a34"), b(0, 0.23, 0.36, 0.44, 0.02, 0.06, "#c89a6a"), b(0, 0.04, 0.5, 0.4, 0.42, 0.58, "#8a5a34"), b(-0.2, 0.0, 0.12, 0.12, 0.08, 0.95, "#6a4224"), b(0.2, 0.0, 0.12, 0.12, 0.08, 0.95, "#6a4224"), b(0, 0.27, 0.26, 0.16, 0.06, 0.62, "#d8b08a"), b(0, 0.31, 0.1, 0.07, 0.03, 0.72, "#2a1a14"), b(0, 0.31, 0.1, 0.09, 0.02, 0.56, "#ffffff"), b(-0.12, 0.26, 0.07, 0.11, 0.02, 0.79, "#14141c"), b(0.12, 0.26, 0.07, 0.11, 0.02, 0.79, "#14141c"), b(-0.3, 0.16, 0.12, 0.3, 0.14, 0.2, "#6a4224"), b(0.3, 0.16, 0.12, 0.3, 0.14, 0.2, "#6a4224")]
    if hat: o += [b(0, 0.02, 0.56, 0.05, 0.46, 0.97, "#1a1a22"), b(0, 0.02, 0.36, 0.28, 0.32, 1.0, "#1a1a22"), b(0, 0.02, 0.37, 0.07, 0.33, 1.02, "#c8323a")]
    if lst: o += [b(0.14, 0.36, 0.34, 0.44, 0.02, 0.1, "#f8f4e0")] + [b(0.14, 0.375, 0.24, 0.03, 0.01, 0.2 + 0.08 * i, "#5a5a6a") for i in range(4)]
    return o
HOLE = lambda x=0, z=-1.5, g=None: [B(x, z, 1.5, 0.14, 1.2, 0, "#7a5a3a"), (glow(x, z + 0.05, 1.05, 0.03, 0.8, 0.13, g, 0.9) if g else B(x, z + 0.05, 1.05, 0.03, 0.8, 0.13, "#0a0806"))]
NG = lambda *p, **k: champ(B(0, -3, 22, 0.05, 20, 0, SN), *p, **k); Z0["NG"] = 0.0; LOOKS = {"NG": "DAY_SUN"}
OM = lambda x=0, z=0.9, l=1.5: [B(x, z, 0.5, 0.012, l, 0.055, "#5a6a88"), B(x, z + l / 2 + 0.2, 0.42, 0.012, 0.42, 0.055, "#5a6a88")]
go('''
In this town, the groundhog doesn't just look for his own ^shadow. | NG(*HOLE(), *HOG(0, -1.5, 0.12)) | | at 0,0.75,-1.5 3.2 | hook "GROUNDHOG DAY" ; boing ; sting@shadow
If he sees his, it's six more weeks of ^winter. | NG(*HOLE(), *HOG(0, -1.5, 0.12), *OM(0, -0.4, 0.8)) | | at 0,0.7,-1.3 3.6 | tick@his ; snow ; thud@winter
If he sees ^yours… you go down the hole. For six weeks. | NG(*HOLE()) | | at 0,0.3,-1.5 2.6 | heartbeat@yours ; creak@hole ; sting@six
So every year, on February second, we ^hide. | NG(P("tree", -0.5, -0.6), P("tree", 0.6, -0.8)) | moi@0.05,-1.6 scared shiver | at 0,1.1,-1.2 4.0 | bell@February ; boing@hide
One time, he got the ^baker. We had no bread until spring. | SHOP() | boulanger shocked | up | pop@baker ; thud@bread
He came back with a ^tan. He won't talk about it. | rue() | boulanger smug cross_arms | up | ding@tan ; boing@talk

This morning, it was ^cloudy. No sun. No shadows. | NG()/OVERCAST | moi smile | up | tick@cloudy ; chime@sun
So the whole town came ^out to watch. There was a band. | NG(P("crowd", 0, -4.5, n=14, w=8))/OVERCAST | maire@0,-1.6 happy cheer | full 1.2 | bell@town ; ding@band
And he came ^up. He looked left. He looked right. | NG(*HOLE(), *HOG(0, -1.5, 0.12))/OVERCAST | | at 0,0.75,-1.5 2.9 | pop@up ; tick@left ; tick@right
And then the clouds ^opened. | NG(P("sun", 3, -18, y=9)) | moi shocked | cl | sting@opened ; flash@opened
Everybody ran! Everybody jumped! I ^tripped. | NG() | papa scared run >2.2,0.6 | up 1.2 | thud@ran ; thud@jumped ; boing@tripped
And there it was, right in front of him. My ^shadow. | NG(*HOLE(0, 1.6), *HOG(0, 1.6, 0.12), *OM(0, 0.5, 0.7)) | moi@0,-.5 shocked | at 0,0.9,0.4 4.4 | heartbeat@front ; sting@shadow

He looked at it. He looked at ^me. | NG(*HOLE(), *HOG(0, -1.5, 0.12)) | | at 0,0.85,-1.3 1.9 | heartbeat ; heartbeat@me
He pulled out a tiny ^list. | NG(*HOLE(), *HOG(0, -1.5, 0.12, lst=True)) | | at 0,0.7,-1.3 2.3 | boing@tiny ; tick@list
"Finally," he said. "We've been ^waiting for you." | = | | at 0,0.85,-1.3 1.8 | heartbeat ; sting@waiting
"Who's… ^we?" I said. | NG() | moi scared * | cl | heartbeat@we
And at the bottom of the hole, somebody turned on the ^lights. | NG(*HOLE(0, -1.5, "#ffd070"))/NIGHT | | at 0,0.3,-1.5 2.4 | click@lights ; magic ; sting@somebody
Subscribe for ^part two! | NG(*HOLE(0, -1.5, "#ffd070"), *HOG(0.72, -1.2, 0.05))/NIGHT | moi@-.62,-1.0 scared | at 0,0.95,-1.3 4.8 | "PART 2?" ; thud
''', "Here, the groundhog looks for YOUR shadow 🦫 (Part 1)")
