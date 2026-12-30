import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f7d8b8", "shirt": "#5a8ae0", "shirt_detail": "vest", "shirt2": "#f4f4f4", "pants": "#4a3a5a", "shoes": "#e85a3a", "hair": {"style": "swoop", "color": "#8a4a24"}}, ("#8a4a24", "ponytail", "#e8a03a"),
     vieux={"skin": "#e8c8b0", "shirt": "#7a6a5a", "shirt_detail": "vest", "shirt2": "#c8b89a", "pants": "#4a4a4a", "hair": {"style": "side", "color": "#e8e8e8"}, "mustache": "#e8e8e8"},
     dame={"skin": "#e8c8b0", "shirt": "#c87a9a", "shirt_detail": "collar", "shirt2": "#ffffff", "dress": "#c87a9a", "hair": {"style": "bun", "color": "#e8e8e8"}})
def ky(x, z, h="adult", c="#e8b830", a=0):  # a wind-up key in somebody's back (they turn their back, r180)
    k = 1.0 if h == "adult" else 0.82; y = 1.12 * k; zz = z + 0.42 * k
    return [B(x, z + 0.3 * k, 0.08, 0.08, 0.26, y, c)] + ([B(x - 0.17, zz, 0.24, 0.3, 0.07, y - 0.11, c), B(x + 0.17, zz, 0.24, 0.3, 0.07, y - 0.11, c)] if not a else [B(x, zz, 0.3, 0.24, 0.07, y + 0.1, c), B(x, zz, 0.3, 0.24, 0.07, y - 0.25, c)])
def side(x, z, c="#e8b830"): return [B(x - 0.34, z, 0.24, 0.07, 0.07, 1.14, c), B(x - 0.56, z, 0.1, 0.44, 0.09, 0.96, c)]
go('''
In this town, somebody has to ^wind you up every night. | LIT(*ky(0.0, -1.7, "kid")) | moi@0,-1.7 r180 | up | hook "WIND ME UP" ; click ; click@wind
There's a little key in your back. It takes ^ten turns. If nobody does it, you stop. | LIT(*ky(0.0, -1.7, "kid", a=1)) | moi@0,-1.7 r180 | at 0,1.1,-1.5 2.6 | click@key ; click@ten ; sting@stop
And you can't reach it ^yourself. Trust me. I've tried. | LIT(*ky(0.0, -1.7, "kid")) | moi@0,-1.7 r180 cheer | up | tick ; boing@tried
Mom winds me up. I wind up my dad. Dad winds up ^Mom. | LIT(*side(-.55, -1.7), *side(.6, -1.7)) | moi@-.55,-1.7 smile r60 reach ; papa@.6,-1.7 smile r60 | two | click ; click@dad ; chime@Mom
When you love somebody a lot, you do ^eleven. | LIT() | maman@.4,-1.7 love r-20 ; moi@-.4,-1.7 happy r20 | two | click ; hearts@eleven ; chime@eleven

But old Mister Webb lives ^alone. | rue(P("house", 0, -3.4, w=4, d=2)) | vieux@0,-0.6 smile | full | tick ; heartbeat@alone
No kids. No wife. Not since ^winter. | nrue() | vieux sad | cl | heartbeat@wife ; snow@winter
And every morning, he comes out. He waters his ^flowers. | rue(P("flower", -0.8, 0.3), P("flower", 0.8, 0.3), P("flower", 0.0, 0.5)) | vieux@0,-0.4 happy h=bucket | full | chime ; bubbles@waters
So who's winding ^him up? | rue() | moi think | cl | tick ; sting@him
Last night, I hid behind his ^window. | nrue(P("window", 0, -2.2, glow="#ffd080")) | moi@-.4,-1.2 r150 worried tiptoe | full | tick ; heartbeat@window
At ten, he put two cups on the ^table. He sat down. And he waited. | LIT(P("table", 0, -1.7, w=1.4, d=0.7), B(-0.35, -1.6, 0.16, 0.2, 0.16, 0.92, "#ffffff"), B(0.35, -1.6, 0.16, 0.2, 0.16, 0.92, "#f0a8c0")) | vieux@0,-2.6 smile | up | bell@ten ; tick@cups ; heartbeat@waited
His head went ^down. His hands stopped. | LIT(P("table", 0, -1.7, w=1.4, d=0.7)) | vieux@0,-2.6 sleepy bow | up | thud@down ; heartbeat@stopped
I wanted to knock. But then I heard ^it. | nrue() | moi scared | cl | heartbeat ; click@heard
Click. Click. ^Click. | LIT(*ky(0.0, -1.7)) | vieux@0,-1.7 r180 | at 0,1.35,-1.5 2.9 | click ; click ; click@Click
There was ^nobody behind him. But the key was turning. | LIT(*ky(0.0, -1.7, a=1)) | vieux@0,-1.7 r180 | up | click ; sting@nobody ; click@turning
Ten turns. Then ^one more. | LIT(*ky(0.0, -1.7)) | vieux@0,-1.7 r180 | at 0,1.3,-1.5 2.7 | click ; heartbeat ; chime@one
He opened his eyes. He smiled at the empty ^chair. | LIT(P("table", 0, -1.7, w=1.4, d=0.7), P("chair", 0.9, -2.3, rot=-60)) | vieux@-.3,-2.6 love r25 | up | chime ; heartbeat@empty
"^Good night, Margaret," he said. | LIT() | vieux@0,-1.8 happy * | cl | chime ; hearts@Margaret
And the pink cup ^moved. | LIT(P("table", 0, -1.7, w=1.4, d=0.7), B(0.2, -1.6, 0.2, 0.24, 0.2, 0.92, "#f0a8c0")) | | at 0.1,1.0,-1.6 1.9 | creak@moved ; hearts
Subscribe if somebody winds ^you up. | rue(*side(-.55, 0), *side(.5, 0)) | moi@-.55,0 happy r60 reach ; vieux@.5,0 happy r60 | two | chime ; click@winds ; hearts@you
''', "Here, somebody has to wind you up every night 🔑")
