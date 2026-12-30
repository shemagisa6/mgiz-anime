import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e8b48a", "shirt": "#d8433a", "shirt_detail": "scarf", "shirt2": "#ffffff", "pants": "#3a4a6a", "shoes": "#5a3a2a", "hair": {"style": "short", "color": "#5a2a14"}, "hat": {"type": "beanie", "color": "#3a7ad8"}}, ("#5a2a14", "ponytail", "#6a8ad8"))
def SM(x=0, z=-1.0, m=0, look=0, s=1.0):
    o = [B(x, z, 1.1 * s, 0.9 * s, 1.0 * s, 0, "#f4f8ff"), B(x, z, 0.85 * s, 0.7 * s, 0.8 * s, 0.88 * s, "#f8fbff"), B(x, z, 0.62 * s, 0.58 * s, 0.6 * s, 1.56 * s, "#ffffff"), B(x, z, 0.7 * s, 0.14 * s, 0.66 * s, 1.5 * s, "#c8323a"), B(x, z, 0.8 * s, 0.06 * s, 0.75 * s, 2.12 * s, "#1a1a22"), B(x, z, 0.5 * s, 0.36 * s, 0.48 * s, 2.16 * s, "#1a1a22")]
    f = z + 0.31 * s
    o += [B(x + (a + look) * s, f, 0.09 * s, 0.1 * s, 0.04, 1.9 * s, "#14141c") for a in (-0.14, 0.14)] + [B(x + look * s, f + 0.08, 0.08 * s, 0.08 * s, 0.22 * s, 1.8 * s, "#ff8a2a")]
    o += [B(x - 0.7 * s, z, 0.6 * s, 0.06 * s, 0.06 * s, 1.3 * s, "#5a3a22", rz=-20), B(x + 0.7 * s, z, 0.6 * s, 0.06 * s, 0.06 * s, 1.3 * s, "#5a3a22", rz=20)]
    return o + ([B(x + (-0.18 + 0.09 * i + look) * s, f, 0.07 * s, 0.07 * s, 0.04, (1.72 - 0.05 * (2 - abs(i - 2))) * s, "#14141c") for i in range(5)] if m else [])
NEI = lambda *p, **k: champ(B(0, -4, 30, 0.04, 22, 0.0, "#eef4ff"), *p, **k); LOOKS = {"NEI": "OVERCAST"}
go('''
In this town, never give a snowman a ^mouth. | NEI(*SM()) | | at 0,1.3,-1 4.8 | hook "NO MOUTH" ; snow ; sting@mouth
Eyes are ^fine. A carrot's fine. A hat's really nice. | NEI(*SM()) | | at 0,1.7,-1 3.2 | snow ; tick@Eyes ; ding@nice
But no ^mouth. It's the law. There's a sign at the park. | CL(B(0, -1.0, 2.0, 1.4, 0.06, 0.8, "#2a5ab8"), TXT("SNOWMEN:", 0, -0.95, 1.85, 1.7, 0.34, "#ffffff"), TXT("NO MOUTHS", 0, -0.95, 1.3, 1.8, 0.4, "#ffd23a")) | | at 0,1.4,-1 4.8 | thud@mouth ; tick@sign
Because they stand outside your house all ^winter. They look in your window. | NEI(*SM(look=0.05))/NIGHT | | at 0,1.6,-1 4 | snow ; heartbeat@winter ; sting@window
They see ^everything. | NEI(*SM())/NIGHT | | at 0,1.8,-1 2.4 | heartbeat ; sting@everything
And you really don't want them to ^tell. | rue() | papa scared headshake | up | heartbeat@want ; sting@tell

My little cousin's from ^out of town. | NEI() | lea happy | up | snow ; tick@little
She's four. She had a pocket full of ^buttons. | NEI() | lea laugh | cl | snow ; boing@four ; tick@buttons
I went inside for one ^minute. | NEI() | moi smile walk | up | snow ; tick@minute
And when I came out, he was ^smiling. | NEI(*SM(m=1)) | | at 0,1.7,-1 3.2 | snow ; heartbeat ; sting@smiling
"^Finally," said the snowman. | NEI(*SM(m=1)) | | at 0,1.8,-1 2.6 | snow ; creak@Finally ; sting
"Do you know who ate your birthday cake?" he said. "It was your ^dad." | NEI(*SM(m=1)) | | at 0,1.7,-1 3 | snow ; tick@cake ; boing@dad
"Do you know where your ^hamster is?" "At the farm," I said. | NEI() | moi confused * | cl | snow ; heartbeat@hamster ; tick@farm
"Oh, ^buddy," said the snowman. | NEI(*SM(m=1)) | | at 0,1.8,-1 2.6 | snow ; boing@buddy
"Do you want to know who comes into your room at ^night?" | NEI(*SM(m=1)) | | at 0,1.8,-1 2.2 | snow ; heartbeat@room ; sting@night
"My ^mom," I said. "She checks on me." | NEI() | moi scared * | cl | snow ; heartbeat@mom
He looked at the house. He looked back at ^me. | NEI(*SM(m=1, look=0.06)) | | at 0,1.8,-1 2.6 | snow ; creak@house ; heartbeat@me
"Yes," he said. "She comes in ^first." | NEI(*SM(m=1)) | | at 0,1.8,-1 2 | snow ; heartbeat@Yes ; sting@first ; shake@first
Subscribe for ^part two! | NEI(*SM(m=1), *SM(-1.4, -3, 1, s=.9), *SM(1.4, -3, 1, s=.9))/NIGHT | | at 0,1.4,-1.6 6 | "PART 2?" ; snow ; heartbeat ; sting
''', "Here, never give a snowman a mouth ⛄ (Part 1)")
