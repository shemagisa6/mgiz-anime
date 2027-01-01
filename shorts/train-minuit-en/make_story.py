import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#8a5a38", "shirt": "#d84a5a", "shirt_detail": "scarf", "shirt2": "#f0c040", "pants": "#3a3a5a", "shoes": "#f4f4f4", "hair": {"style": "pigtails", "color": "#1a100a"}}, ("#1a100a", "bun", "#4a9a9a"),
     vieux={"skin": "#7a4e30", "shirt": "#5a6a8a", "shirt_detail": "vest", "shirt2": "#3a4258", "pants": "#4a4a4a", "hair": {"style": "bald"}, "beard": "#e8e8e4", "glasses": True},
     chef={"skin": "#e8dcd0", "shirt": "#2a3458", "shirt_detail": "buttons", "shirt2": "#e8c84a", "pants": "#2a3458", "hair": {"style": "short", "color": "#c8c8c8"}, "hat": {"type": "tophat", "color": "#1a2240"}, "mustache": "#c8c8c8"})
SKN = ["#f0c8a0", "#8a5a38", "#e0a878", "#f7d8b8", "#a86a40"]; HR = ["#3a2414", "#1a100a", "#c8c8c8", "#8a4a1a", "#e8e8ee"]
def TR(z=-3.6, door=False, ppl=True, sad=False, hole=None):   # the night train: a long wagon with lit windows and people in them
    o = [B(0, z, 11, 2.5, 1.6, 0.5, "#3a5090"), B(0, z, 11, 0.16, 1.7, 3.0, "#1a2444"), B(0, z + 0.81, 11, 0.12, 0.03, 1.1, "#e8c84a"), B(0, z, 11, 0.5, 1.3, 0.02, "#14141c"), B(0, z + 1.1, 14, 0.06, 0.1, 0, "#8a8a92")]
    for i in range(-3, 4):
        if door and i == 0: continue
        x = i * 1.25; o += [glow(x, z + 0.81, 0.86, 0.95, 0.03, 1.5, "#ffd98a", 0.45)]
        if ppl and i != hole:
            j = i % 5; o += [glow(x, z + 0.84, 0.34, 0.34, 0.04, 1.86, SKN[j], 0.22), B(x, z + 0.85, 0.38, 0.12, 0.05, 2.14, HR[j]), B(x, z + 0.84, 0.5, 0.36, 0.04, 1.5, ["#c84a4a", "#4a8a5a", "#8a5ac8", "#4a7ac8", "#d89a3a"][j], glow=0.15), B(x - 0.07, z + 0.87, 0.04, 0.06, 0.02, 2.0, "#14141c"), B(x + 0.07, z + 0.87, 0.04, 0.06, 0.02, 2.0, "#14141c"), B(x, z + 0.87, 0.1, 0.02, 0.02, 1.93, "#6a2a2a")]
            if not sad: o += [glow(x + 0.3, z + 0.86, 0.1, 0.3, 0.05, 1.8, SKN[j], 0.22)]
    if door: o += [glow(0, z + 0.81, 1.05, 2.1, 0.03, 0.55, "#ffe0a0", 0.6), B(0, z + 1.1, 1.2, 0.3, 0.6, 0.0, "#3a3a44"), B(0.6, z + 0.84, 0.1, 2.2, 0.06, 0.5, "#1a2444"), B(-0.6, z + 0.84, 0.1, 2.2, 0.06, 0.5, "#1a2444")]
    return o
GA = lambda *p, **k: champ(*p, night=True, **k); Z0["GA"] = 0.0; LOOKS = {"GA": "NIGHT"}
go('''
In this town, there's a train at ^midnight. And you have to wave. | GA(*TR()) | | at 0,1.6,-2.6 6.2 | hook "WAVE AT THE TRAIN" ; bell@midnight ; sting@wave
Everybody. Every night. In your ^pajamas. | GA() | moi sleepy wave | full | tick@Everybody ; boing@pajamas
There's people in the windows. They wave ^back. Then you can go to bed. | GA(*TR()) | | at 0,1.8,-2.8 3.8 | tick@windows ; chime@back
Nobody knows where it ^goes. It's never stopped here. Not once. | GA() | prof worried shrug | up | heartbeat@goes ; thud@once
"Why do we ^wave?" I asked my grandpa. | GA() | vieux@.45 smile ; moi@-.45 confused * | two 1.25 | tick
"So it knows nobody's getting ^on," he said. | GA() | vieux smile * | cl 1.2 | heartbeat ; sting@on
He always waves with ^both hands. Just to be sure. | GA() | vieux happy cheer | up 1.15 | boing@both

Last night, I had a ^cold. | GA() | moi sleepy shiver | up | tick
The train came. I put my hand up. And I… ^achoo! | GA() | moi shocked | cl | bell@train ; heartbeat@up ; pop@achoo ; shake@achoo
I missed one window. ^One. | GA(*TR(sad=True)) | | at 0,1.9,-2.8 2.7 | heartbeat@window ; sting@One
The train ^stopped. | GA(*TR(sad=True)) | | at 0,1.6,-2.6 5.6 | creak ; thud@stopped ; shake
Nobody in the windows was ^waving anymore. | GA(*TR(sad=True)) | | at 0.4,1.8,-2.8 4.6 | heartbeat ; sting@waving
And a door ^opened. | GA(*TR(door=True, sad=True)) | | at 0,1.5,-2.7 4.4 | creak@opened ; magic

A man came out. He had a ^list. "One passenger," he said. | GA(*TR(door=True, sad=True)) | chef@0,-1.6 bored hold * | up 1.2 | thud@man ; tick@list ; heartbeat@passenger
"No!" I said. "I just ^sneezed!" | GA() | moi scared * | cl | thud@No ; boing@sneezed
He looked at me. He almost smiled. "It's not ^you," he said. | GA(*TR(door=True, sad=True)) | chef@0,-1.6 smile * | cl 1.2 | heartbeat@smiled ; sting@you
And behind me, I heard my grandpa pick up his ^suitcase. | GA() | moi shocked | cl .9 | heartbeat ; tick@suitcase
It was already ^packed. | GA(B(0.72, 0.15, 0.62, 0.46, 0.24, 0.02, "#8a5a34"), B(0.72, 0.15, 0.2, 0.06, 0.06, 0.48, "#5a3a22"), B(0.72, 0.28, 0.62, 0.05, 0.02, 0.22, "#e8c84a")) | vieux@-.15 smile | full 1.1 | heartbeat ; sting@packed
Subscribe for ^part two! | GA(*TR(door=True, sad=True)) | vieux@.5,-.9 smile r160 ; moi@-.5,-.9 scared | at 0,1.3,-1.8 4.8 | "PART 2?" ; bell
''', "Here, you have to wave at the midnight train 🚂 (Part 1)")
