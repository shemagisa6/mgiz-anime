import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f7d8b8", "shirt": "#6a5ac8", "shirt_detail": "hoodie", "pants": "#3a3a4a", "shoes": "#ffe060", "hair": {"style": "bob", "color": "#1a1a22"}}, ("#1a1a22", "bun", "#d87a4a"),
     gus={"skin": "#a86a40", "shirt": "#f08a1a", "shirt_detail": "vest", "shirt2": "#ffe84a", "pants": "#3a3a4a", "hair": {"style": "short", "color": "#d8d8dc"}, "hat": {"type": "cap", "color": "#f08a1a"}, "mustache": "#d8d8dc"})
ZB = [B(x, 0.5, 0.42, 0.014, 2.6, 0.0, "#f4f4f4") for x in (-1.6, -0.8, 0, 0.8, 1.6)]
STP = lambda x=0.56, z=0.46, y=0.95: [B(x, z, 0.05, 0.9, 0.05, y, "#8a5a34"), B(x, z, 0.62, 0.62, 0.05, y + 0.85, "#d8202e"), TXT("STOP", x, z + 0.04, y + 1.16, 0.48, 0.2, "#ffffff")]
FT = lambda n=14, c="#6a7488": [B(-1.15 + 0.17 * i, 0.55 + 0.16 * (-1) ** i + 0.1 * (i % 3), 0.17, 0.013, 0.085, 0.022, c) for i in range(n)]
FL = [B(0, 0.55, 3.4, 0.012, 1.5, 0.008, "#f0f0ee")]
def CAR(c="#3a7ae0", z=-0.5, h=0.0):   # a blocky car, or a truck when h > 0
    return [B(0, z, 2.3, 0.5 + h, 1.1, 0.26, c), B(-0.1, z, 1.3, 0.46 + h * 0.5, 1.0, 0.76 + h, c), B(-0.1, z + 0.51, 1.1, 0.3 + h * 0.4, 0.02, 0.84 + h, "#a8e0f0"), *[B(s * 0.72, z + 0.5, 0.42, 0.42, 0.16, 0.0, "#1a1a22") for s in (-1, 1)], *[B(s * 0.72, z + 0.59, 0.18, 0.18, 0.02, 0.12, "#c8ccd4") for s in (-1, 1)], B(1.12, z + 0.3, 0.06, 0.14, 0.2, 0.46, "#ffe890")]
RU = lambda *p: rue(*ZB, *p); Z0["RU"] = 0.0; LOOKS = {"RU": "DAY_SUN"}
go('''
In this town, the crossing guard stops traffic for ^nobody. | RU(*STP()) | gus bored hold_up | at 0.12,1.45,0 4.9 | hook "WHO'S CROSSING?" ; bell@guard ; sting@nobody
Every day. At three ^fifteen. He holds up his sign. | RU(*STP()) | gus smile hold_up | at 0.14,1.55,0 4.4 | tick@day ; bell@fifteen ; thud@sign
The cars stop. Everybody waits for two whole ^minutes. | rue(*CAR()) | | at 0,0.9,-0.5 6.4 | creak@stop ; tick@waits ; tick@minutes
And there's ^nobody there. | RU() | | at 0,0.5,0.4 5.0 | heartbeat@nobody
"Thank you, have a nice day," says ^Gus. To the air. | RU() | gus happy wave * | up | tick@Thank ; boing@air
People say he's a little ^crazy. He's been doing it for forty years. | rue() | papi smile shrug | up | boing@crazy ; tick@forty

Last Friday, a truck didn't ^stop. | rue(*CAR("#d83a2a", -0.5, 0.55)) | | at 0,1.1,-0.5 6.6 | thud@truck ; sting@stop
It drove right ^through. Nothing happened. | RU() | moi confused shrug | up | thud@through ; tick@happened
But Gus sat down on the sidewalk, and he ^cried. | rue() | gus cry | up | heartbeat@sidewalk ; heartbeat@cried
"There were ^three of them," he said. | rue() | gus sad * | cl 1.1 | heartbeat ; sting@three

So on Monday, I brought some ^flour. | rue(B(0.3, 0.4, 0.42, 0.56, 0.3, 0.9, "#f4ecd8"), TXT("FLOUR", 0.3, 0.57, 1.2, 0.34, 0.12, "#c8323a")) | moi determined hold | up 1.1 | ding@Monday ; tick@flour
I poured it all over the ^road. | rue(*FL) | | X([0.2, 2.3, 3.2], [0, 0.1, 0.4], [0.1, 2.1, 2.7]) | pop@poured ; tick@road
Three fifteen. Gus held up his ^sign. | RU(*STP()) | gus smile hold_up | at 0.14,1.55,0 4.4 | bell@fifteen ; thud@sign
And I saw ^footprints. | rue(*FL, *FT(4)) | | X([0.2, 2.2, 2.9], [0, 0.1, 0.4], [0.1, 1.9, 2.2]) | heartbeat@saw ; sting@footprints
Ten. Twenty. A ^hundred. Little ones. | rue(*FL, *FT(14), *[B(b["at"][0] + 0.07, b["at"][1] - 0.3, 0.13, 0.013, 0.07, 0.022, "#6a7488") for b in FT(13)]) | | X([0.1, 1.9, 2.3], [0, 0.1, 0.4], [0, 1.6, 1.8]) | tick@Ten ; tick@Twenty ; heartbeat@hundred ; sting@Little
"Where are they all ^going?" I asked. | rue() | moi shocked * | cl | heartbeat
Gus didn't look at me. "To ^school," he said. "The old one. Under yours." | rue() | gus worried * | cl 1.1 | heartbeat@look ; sting@school ; thud@Under
And then one pair of footprints ^stopped. | rue(*FL, *FT(9)) | | X([0.2, 1.9, 2.3], [0, 0.1, 0.4], [0.1, 1.6, 1.8]) | heartbeat@pair ; thud@stopped
It ^turned around. It was facing me. | rue(*FL, B(-0.1, 0.9, 0.1, 0.013, 0.22, 0.022, "#4a5468"), B(0.1, 0.9, 0.1, 0.013, 0.22, 0.022, "#4a5468")) | | X([0, 1.5, 2.5], [0, 0.05, 0.9], [0, 1.1, 1.9]) | sting@turned ; heartbeat@facing ; shake@me
Subscribe for ^part two! | rue() | moi scared shiver | up | "PART 2?" ; thud
''', "Here, the crossing guard stops cars for nobody 🛑 (Part 1)")
