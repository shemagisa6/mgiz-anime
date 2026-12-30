import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f7d8b8", "shirt": "#3a7ad8", "shirt_detail": "stripes", "shirt2": "#f4f4f4", "pants": "#4a4a56", "shoes": "#e8323c", "hair": {"style": "side", "color": "#c87a2a"}}, ("#a85a22", "bob", "#4aa88a"),
     man={"skin": "#e8d8d0", "shirt": "#2a2433", "shirt_detail": "tie", "shirt2": "#c8a030", "pants": "#1c1824", "hair": {"style": "side", "color": "#0c0a10"}, "hat": {"type": "tophat", "color": "#1c1824"}},
     ami={"skin": "#8a5634", "shirt": "#f0b030", "shirt_detail": "hoodie", "pants": "#33415c", "hair": {"style": "short", "color": "#17100c"}, "kid": True})
CAST["faux"] = dict(CAST["man"], shirt="#3a7ad8", shirt_detail="stripes", shirt2="#f4f4f4", pants="#4a4a56", shoes="#e8323c"); CAST["faux"].pop("hat")
def tag(t, x, z, y=1.12, w=0.5): return [B(x, z, w, 0.24, 0.03, y, "#ffffff"), B(x, z + 0.005, w, 0.07, 0.03, y + 0.17, "#e8323c"), TXT(t, x, z + 0.03, y + 0.09, w - 0.08, 0.13, "#1a1a2a")]
def stand(*p): return nrue(P("stall", 0, -1.6), *p)
LOOKS = {"stand": "NIGHT"}
ZS = {"stand": -0.6}
go('''
In this town, you can sell your ^name. | rue(*tag("SAM", 0, 0.24)) | moi@0,0 smile | up | hook "NAME FOR SALE" ; ding@name
A short one gets you a pizza. A long one gets you a ^car. | rue() | papa@.5 amazed ; boulanger@-.5 happy cheer | two | pop@pizza ; ding@car
My uncle Bartholomew sold his. He's very rich. Nobody ^calls him. | place(P("bench", 0, -1.4, rot=180)) | papa@0,-0.6 sad | full | chime@rich ; thud@calls

I'm Sam. Three letters. I didn't think it was worth ^anything. | rue(*tag("SAM", 0, 0.24)) | moi@0,0 bored shrug | up | tick@Three ; boing@anything
But a man with a black hat stopped me after ^school. | nrue() | man smile bow | up | thud@hat ; heartbeat@school
"I've been looking for a ^Sam," he said. | nrue() | man smile * | cl | sting@Sam
And he gave me a brand new ^bike. Red. With lights. | nrue(*[B(x, 0.4, 0.42, 0.42, 0.05, 0.03, "#23232a", rz=r) for x in (-0.45, 0.45) for r in (0, 22, 45, 67)], *[B(x, 0.44, 0.27, 0.27, 0.04, 0.105, "#b8bcc8", rz=r) for x in (-0.45, 0.45) for r in (0, 22, 45, 67)], B(0, 0.4, 0.7, 0.08, 0.06, 0.6, "#e8323c"), B(0.32, 0.4, 0.06, 0.5, 0.06, 0.45, "#e8323c"), B(-0.3, 0.4, 0.06, 0.4, 0.06, 0.45, "#e8323c"), B(-0.3, 0.4, 0.24, 0.06, 0.1, 0.86, "#1a1a1a"), glow(0.4, 0.4, 0.1, 0.1, 0.1, 0.85, "#ffe060", 1.2)) | moi@0,-0.6 amazed cheer | full 1.1 | ding@bike ; chime ; sparkles
I took off my tag. And I gave it to ^him. | nrue(*tag("SAM", 0.0, 0.35, 1.15)) | man@.4,-0.2 smile r-20 reach ; moi@-.4,-0.2 happy r20 | two | click@tag ; heartbeat@him

The next day, my best friend walked right ^past me. | rue() | ami@-1.0 >1.0,0 smile walk | up | tick ; thud@past
My teacher read the list. She didn't read ^me. | ECO() | prof smile h=book | up | tick@list ; heartbeat@me
"It's fine," I thought. "I have a ^bike." | rue() | moi worried | cl | heartbeat ; boing@bike
Then I got home. And there were three plates on the ^table. | KI(*[B(-0.5 + 0.5 * i, -1.8, 0.34, 0.03, 0.34, 0.95, "#ffffff") for i in range(3)]) | maman happy | up | tick@home ; heartbeat@table
Mom. Dad. And ^him. | KI(*[B(-0.4 + 0.4 * i, -1.8, 0.3, 0.03, 0.3, 0.95, "#ffffff") for i in range(3)]) | maman@-.62 happy ; faux@0,-2.9 smile ; papa@.62 happy | two 1.25 | tick ; tick@Dad ; sting@him
He was wearing my sweater. It was way too ^small. | KI(*tag("SAM", 0, -2.5, 1.2)) | faux@0 smile | up | heartbeat ; boing@small
"Eat your soup, ^Sam," said Mom. And she kissed his head. | KI() | maman love * | cl | heartbeat ; sting@Sam
Then she looked at ^me. | KI() | maman confused | cl .9 | heartbeat
"Hello, little boy," she said. "Are you ^lost?" | KI() | maman smile * | cl .85 | heartbeat@little ; sting@lost ; shake@lost
Subscribe for ^part two! | NOIR(P("door", 0, -4.2, open=0.7, glow="#ffd080")) | moi@0,-3.2 cry | at 0,1.3,-3.4 3.6 | "PART 2?" ; thud
''', "Here, you can sell your name 🏷️ (Part 1)")
