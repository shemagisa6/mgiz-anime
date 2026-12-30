import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#f4f4f8", "shirt2": "#d84a6a", "pants": "#4a6ab0", "shoes": "#d84a6a", "hair": {"style": "ponytail", "color": "#3a2214"}, "hat": {"type": "bow", "color": "#d84a6a"}}, ("#3a2214", "long", "#d8d0e8"), ami={"skin": "#a86a40", "shirt": "#e8e8d8", "pants": "#3a3a5a", "shoes": "#f0b030", "hair": {"style": "fade", "color": "#17110e"}, "kid": True}, gran={"skin": "#f2d0b0", "shirt": "#e8e0f0", "pants": "#6a5a8a", "hair": {"style": "bun", "color": "#e8e8ee"}, "glasses": True}, bebe={"skin": "#f0c8a0", "shirt": "#e8f0f8", "pants": "#8ab0e0", "hair": {"style": "short", "color": "#3a2214"}, "kid": True, "scale": 0.6})
NO, OR = "#1a1018", "#ffc52a"
def cr(x=0, z=0.0, y=1.0, s=1.0, c=NO, n=1, zf=0.185):  # a crack in the chest (zigzag of small boxes)
    import math
    L1 = [(-0.02, 0.5), (0.08, 0.38), (-0.06, 0.27), (0.07, 0.15), (-0.03, 0.03)]; L2 = [[(0.08, 0.38), (0.17, 0.42), (0.24, 0.33)], [(-0.06, 0.27), (-0.15, 0.32), (-0.22, 0.22)], [(0.07, 0.15), (0.17, 0.12), (0.21, 0.03)]]; o = []
    for P_ in [L1] + (L2 if n > 1 else []):
        for (ax, ay), (bx, by) in zip(P_, P_[1:]):
            l = math.hypot(bx - ax, by - ay) * s + 0.03; mx, my = (ax + bx) / 2, (ay + by) / 2
            o.append(dict(type="box", at=[x + mx * s, z + zf * s], w=(0.04 if c == NO else 0.05) * s, h=l, d=0.02, y=y + my * s * 0.9 - l / 2, rz=math.degrees(math.atan2(by - ay, bx - ax)) - 90, color=c, **({"glow": 0.7} if c == OR else {})))
    return o
kid = lambda x=0, z=0.0, c=NO, n=1: cr(x, z, 0.78, 0.95, c, n, 0.2)
ad = lambda x=0, z=0.0, c=NO, n=2: cr(x, z, 0.98, 1.15, c, n, 0.19)
go('''
In this town, your heart breaks where everybody can ^see. | rue(*kid(0, 0, NO, 2)) | moi sad | up 1.0 | hook "BROKEN HEART" ; creak ; sting@breaks
A real crack. Right on your ^chest. | = | moi cry | at 0,1.1,0 1.9 | creak@crack ; thud@chest
A small one if you lose your ^balloon. | place(*kid()) | moi sad | up | pop@balloon ; creak@small
A big one if you lose your ^dog. | place(*ad(0, 0, NO, 2)) | papi cry | up | creak@big ; heartbeat@dog
You can hear it, too. ^Crack. | NOIR(*ad(0, -2.0)) | maman sad | cl | creak ; thud@Crack ; shake@Crack

My name is June. I had ^none. | rue() | moi proud hands_hips | up | ding@none ; sparkles
I was very careful. I didn't have a ^dog. I didn't have a best friend. | rue() | moi smug cross_arms | cl | tick@dog ; tick@friend
Until ^Sam moved in next door. | rue() | ami@.5 happy wave ; moi@-.5 surprised | two | chime@Sam
Sam had ^eleven cracks. He laughed all the time. | rue(*kid(0, 0, NO, 2), *cr(0.14, 0, 0.7, 0.6, NO, 1, 0.32)) | ami laugh laugh | up | boing@laughed ; creak@eleven
We built a boat. We ate ^nine pizzas. | champ(P("boat", 0, -1.6)) | ami@-.5 happy cheer ; moi@.5 happy cheer | two 1.4 | chime ; confetti
And on Friday, he said: "We're ^moving away." | rue(P("cart", 0.2, -2.6)) | ami sad * | up | heartbeat ; thud@away
^Crack. | rue(*kid()) | moi shocked | up | creak ; thud ; shake

I ran to my grandma. "It ^hurts," I said. "Fix it." | wall("#d8c0d8", *kid(-0.45, -2.0)) | moi@-.45 cry * r0 ; gran@.45 worried | two | heartbeat@hurts
She didn't fix it. She opened her ^coat. | wall("#d8c0d8") | gran smile | up | tick ; creak@coat
She was full of cracks. From her neck to her ^belly. | wall("#d8c0d8", *ad(0, -2.0, OR, 2), *cr(0.2, -2.0, 0.85, 0.8, OR, 1, 0.27), *cr(-0.2, -2.0, 1.2, 0.7, OR, 1, 0.31))/DARK | gran smile | up .95 | magic ; sting@cracks
And every single one was filled with ^gold. | = | gran smile | at 0,1.35,-1.8 1.7 | magic@gold ; chime ; sparkles
"This one is your grandpa," she said. "This one is my first ^cat." | = | gran love * | cl 1.1 | chime ; ding@cat
"How did you get the ^gold?" I asked. | wall("#d8c0d8", *kid(0, -2.0)) | moi amazed * | up | tick
"I ^loved them anyway." | wall("#d8c0d8", *ad(0, -2.0, OR, 2)) | gran happy * | cl | heartbeat ; chime@anyway

On Friday, I helped Sam carry his ^boxes. I hugged him for a long time. | rue(P("crate", 0.9, -1.0))/SUNSET | moi@-.32 cry hug r30 ; ami@.32 cry hug r-30 | two 1.1 | heartbeat ; hearts
And when I got home, I looked in the ^mirror. | wall("#a8c0d8", *kid(0, -2.0, OR)) | moi@0,-2.0 amazed | up | magic ; chime
It was ^shining. | = | moi@0,-2.0 happy | at 0,1.05,-1.8 1.6 | sparkles ; chime
Subscribe if you have a gold one ^too. | rue(*ad(.45, 0, OR), *kid(-.45, 0, OR)) | gran@.45 happy r0 ; moi@-.45 happy r0 | two | "DO YOU?" ; pop
''', "Here, your heart breaks where everyone can see 💔")
