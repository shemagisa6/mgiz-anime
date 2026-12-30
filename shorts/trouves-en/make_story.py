import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e8b88c", "shirt": "#d84a4a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#2a4a7a", "shoes": "#f4f4f4", "hair": {"style": "bob", "color": "#3a2414"}}, ("#3a2414", "long", "#6a8ad8"),
     lady={"skin": "#f7dcc0", "shirt": "#8a7a5a", "shirt_detail": "collar", "shirt2": "#f4ecd8", "dress": "#8a7a5a", "hair": {"style": "bun", "color": "#8a8a90"}, "glasses": True})
CAST["ben"] = dict(CAST["moi"], shirt="#a86a6a", pants="#5a6a80", skin="#d8c0b0", shoes="#a8a8a8")
def TAG(who_y, z=-1.2, t="LOST"): return [B(0.0, z, 0.5, 0.26, 0.03, who_y, "#f4e8c0"), TXT(t, 0, z + 0.03, who_y + 0.13, 0.44, 0.13, "#8a2a2a")]
def LF(*p, **k):  # the lost and found: shelves full of things
    o = [B(0, -4.2, 5.6, 0.1, 0.6, h, "#7a5436") for h in (0.7, 1.7, 2.7)] + [B(s * 2.8, -4.2, 0.12, 3.4, 0.6, 0, "#6a4628") for s in (-1, 1)]
    c = ["#e85a5a", "#5a9ae8", "#f0c040", "#6ac07a", "#b07ad8", "#f090b0"]
    for r in range(3): o += [B(-2.4 + 0.44 * i, -4.15, 0.2 + 0.05 * (i * 3 % 4), 0.2 + 0.12 * ((i * 5 + r) % 4), 0.25, 0.8 + r, c[(i * 2 + r) % 6]) for i in range(12) if not (r == 1 and 4 < i < 8 and k.get("gap"))]
    k.pop("gap", 0); return dict(type="room", style="home", furnish=False, night=True, wall="#4a4458", window_x=30, pieces=o + list(p), **k)
LOOKS = {"LF": "INDOOR_WARM"}
ZS = {"LF": -2.2}
go('''
In this town, everything you lose goes to the ^lost and found. | LF() | lady smile | full 1.05 | hook "LOST AND FOUND" ; bell ; ding@lost
^Everything. Keys. Socks. Teeth. | LF() | | at 0,1.7,-4 4.4 | thud ; tick@Keys ; tick@Socks ; boing@Teeth
Grandpa went there for his hat. He came back with his ^hair. | rue() | papa happy cheer | up | tick@hat ; boing@hair
The mayor asked for his good ^mood. It was in a tiny jar. | LF(B(0.42, -1.6, 0.2, 0.24, 0.2, 1.0, "#ffe060"), B(0.42, -1.6, 0.14, 0.06, 0.14, 1.24, "#8a6a4a")) | maire bored hold | up | tick ; boing@tiny
And the lady at the desk never makes a ^mistake. | LF(P("table", 0, -1.7, w=1.8, d=0.6)) | lady@0,-2.4 proud | up | ding@mistake

Yesterday, I lost my ^jacket. | rue() | moi embarrassed shrug | up | tick@jacket
"Name?" she asked. "^Ben," I said. "Ben Miller." | LF(P("table", 0, -1.7, w=1.8, d=0.6)) | lady@0,-2.4 smile * | cl | tick@Name ; ding@Ben
She looked at her big book. She looked at me. She stopped ^smiling. | LF(P("table", 0, -1.7, w=1.8, d=0.6), B(0, -1.6, 0.7, 0.06, 0.4, 0.95, "#8a2a2a")) | lady@0,-2.4 worried | cl | tick@book ; heartbeat@smiling
"We do have a Ben Miller," she ^said. "It's not a jacket." | LF() | lady scared * | cl .9 | heartbeat ; sting@not

She took me to the last ^shelf. In the back. In the dark. | LF()/DARK | lady@.36,-2.6 r-15 worried ; moi@-.36,-2.2 r15 worried | two 1.5 | tick ; heartbeat@dark
There was a boy sitting on it. Covered in ^dust. | LF(gap=1)/DARK | ben@0,-3.95 y1.7 sad sit | at 0,2.4,-4 3.8 | dust ; sting@boy
He had my hair. My shirt. My ^face. | = | ben@0,-3.95 y1.7 worried sit | at 0,2.95,-4 2.4 | heartbeat ; heartbeat@shirt ; sting@face
And a paper tag around his ^neck. | CL(B(0, -1.0, 1.5, 0.95, 0.04, 0.85, "#f4e8c0"), TXT("BEN MILLER", 0, -0.96, 1.52, 1.3, 0.26, "#8a2a2a"), TXT("LOST: 6 YEARS AGO", 0, -0.96, 1.15, 1.3, 0.16, "#3a3a4a")) | | at 0,1.3,-1.0 2.7 | tick ; sting@neck
"Ben Miller. Lost six ^years ago." | = | | at 0,1.3,-1.0 2.5 | heartbeat ; heartbeat@years

He looked at me for a long ^time. | LF()/DARK | ben sad | cl | heartbeat
"Is Mom ^still looking for me?" he whispered. | LF()/DARK | ben cry * | cl .9 | heartbeat ; heartbeat@still
I didn't know what to say. She never told me anyone was ^missing. | LF()/DARK | moi shocked | cl | heartbeat ; sting@missing
Then he saw my ^shoes. | LF()/DARK | ben confused bow | up | tick@shoes
"Wait," he said. "If I'm Ben… then who did she take ^home?" | LF()/DARK | ben scared * | cl .85 | sting@Ben ; heartbeat@home ; shake@home
Subscribe for ^part two! | LF()/DARK | moi@-.45 scared ; ben@.45 scared | two | "PART 2?" ; thud
''', "Here, the lost and found has a kid in it 📦 (Part 1)")
