import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#8a5634", "shirt": "#3ac8b0", "shirt_detail": "star", "shirt2": "#fff4b0", "pants": "#3ac8b0", "shoes": "#f4f4f4", "hair": {"style": "afro", "color": "#17100c"}}, ("#17100c", "curly", "#d86a4a"),
     inv={"skin": "#dfe6ee", "shirt": "#2a3a5a", "shirt_detail": "tie", "shirt2": "#8a2a3a", "pants": "#1a2438", "hair": {"style": "sidepart", "color": "#2a2a34"}, "hat": {"type": "tophat", "color": "#1a2438"}})
def CLO(o=0.0, *p, g=0): return VIDE(B(0, -4.1, 1.7, 2.6, 0.1, 0, "#4a2e1c"), B(0, -4.03, 1.44, 2.4, 0.06, 0.06, "#050507" if o else "#7a4a2a"), *([B(-0.36, -3.98, 0.68, 2.3, 0.06, 0.1, "#8a5630"), B(0.36, -3.98, 0.68, 2.3, 0.06, 0.1, "#8a5630"), B(-0.08, -3.93, 0.06, 0.2, 0.05, 1.15, "#e8c050"), B(0.08, -3.93, 0.06, 0.2, 0.05, 1.15, "#e8c050")] if not o else [B(-0.36 - 0.5 * o, -3.9, 0.68, 2.3, 0.06, 0.1, "#8a5630", ry=0), B(0.36 + 0.5 * o, -3.9, 0.68, 2.3, 0.06, 0.1, "#8a5630")]), *([EY(0, -3.95, 1.55, 0.3, 0.12, "#ffe070")] if g else []), *p)
LOOKS = {"CLO": "NIGHT"}
ZS = {"CLO": -2.6}
def EY(x, z, y, w, h, c): return [B(x + k * w * .62, z, w * .5, h, 0.04, y, c) if c.startswith('#2') else glow(x + k * w * .62, z, w * .5, h, 0.04, y, c, 1.4) for k in (-1, 1)]
go('''
In this town, somebody rents your ^closet. | CLO(0) | | at 0,1.4,-4 3.6 | hook "RENT: $20" ; tick ; sting@closet
You never see them. You just get an envelope every ^Sunday. | CL(B(0, -1, 1.3, 0.8, 0.05, 1.05, "#f0e4c4"), B(0, -0.96, 0.26, 0.26, 0.03, 1.34, "#c83a3a"), TXT("RENT", 0, -0.96, 1.72, 0.6, 0.18, "#3a3a44")) | | at 0,1.4,-1 2.9 | tick ; ding@Sunday
Twenty dollars. And there are three ^rules. | LIT() | maman worried * | up | ding@Twenty ; heartbeat@rules
Knock before you open. Never leave the door open at ^night. | CLO(0) | moi@0,-2.8 r180 worried knock | full | thud ; thud@Knock ; sting@night
And never, ever ask for the rent ^early. | LIT() | papa scared headshake | up | heartbeat ; sting@early

Ours is really ^nice. He folds my shirts. | CL(*[B(0, -1.0, 0.9, 0.16, 0.6, 0.95 + 0.17 * i, c) for i, c in enumerate(("#3ac8b0", "#e8503a", "#f0c83a", "#5a8ae0"))]) | | at 0,1.3,-1 2.7 | chime ; ding@shirts
He even leaves me the last ^cookie. I never told my parents. | LIT() | moi happy | up | chime@cookie ; tick@told
Once, I had a bad dream. And a hand pushed my night light ^closer. | LIT(glow(0.5, -1.9, 0.3, 0.4, 0.3, 0.6, "#ffd080", 1.4)) | moi@-.25,-2.4 y.42 surprised sit | up | heartbeat ; magic@closer
But last Sunday, there was no ^envelope. | LIT() | moi confused shrug | up | tick ; sting@envelope
And the Sunday after, ^nothing. | LIT() | moi worried | cl | heartbeat@nothing
I put my ear on the door. I couldn't hear him ^breathing. | CLO(0) | moi@0,-2.8 r180 worried | full | tick@ear ; heartbeat@breathing
Dad was angry. He ^knocked. No answer. | CLO(0) | papa@0,-2.8 r180 angry knock | full | thud ; thud@knocked ; thud ; heartbeat@answer
So he opened the ^door. | CLO(0.9) | | at 0,1.4,-4 3.6 | creak@door ; sting
It was ^empty. Just my shirts. Folded. And a note. | CLO(0.9, B(0, -3.7, 0.7, 0.5, 0.4, 0, "#3ac8b0"), B(0, -3.7, 0.3, 0.02, 0.24, 0.51, "#fdfcf4")) | | at 0,0.5,-3.7 2.8 | thud@empty ; tick@Folded ; heartbeat@note
"I am sorry about the ^rent." | paper(["I AM SORRY", "ABOUT", "THE RENT"]) | | at 0,1.3,-1.0 2.6 | tick ; heartbeat@rent
"I spent it all on a ^lock." | paper(["I SPENT IT ALL", "ON A LOCK"]) | | at 0,1.3,-1.0 2.5 | heartbeat ; click@lock
A lock? For ^what? | LIT() | papa confused * | cl | tick ; sting@what
"It is for ^under the bed," said the note. "Do not open it." | paper(["IT IS FOR", "UNDER", "THE BED"]) | | at 0,1.3,-1.0 2.5 | heartbeat ; sting@under
"He has not paid in a ^very long time." | LIT() | moi scared | cl | heartbeat@paid ; sting@very ; shake@very
And under my bed, something went ^click. | NOIR(B(0, -2.6, 1.9, 0.4, 2.2, 0.55, "#5a3a24"), B(0, -2.55, 1.8, 0.25, 2.1, 0.95, "#3a6ad0"), *EY(0, -1.6, 0.36, 0.34, 0.12, "#ff5030")) | | at 0,0.6,-1.8 3.0 | click@click ; sting
Subscribe for ^part two! | = | | at 0,0.5,-1.7 2.0 | "PART 2?" ; thud
''', "Here, somebody rents your closet 🚪 (Part 1)")
