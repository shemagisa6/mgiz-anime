import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#a86a40", "shirt": "#f4f4f8", "pants": "#3a5a8a", "shoes": "#e84a4a", "hair": {"style": "curly", "color": "#1a100a"}}, ("#1a100a", "bun", "#f4f4f8"),
     nou={"skin": "#f0dcc8", "shirt": "#f4f4f8", "pants": "#2a2a3a", "shoes": "#14141c", "hair": {"style": "bob", "color": "#14141c"}, "kid": True})
for k in ("papa", "maman", "maire", "prof", "papi", "lea"): CAST[k] = {a: b for a, b in CAST[k].items() if a not in ("shirt_detail", "dress")}; CAST[k]["shirt"] = "#f4f4f8"
def TS(*l, x=0, z=0.0, y=1.13, k="#1a1a2a", w=0.56, h=0.15, g=0.15):   # the words printed on the chest
    return [B(x, z + 0.245, w + 0.06, g * len(l) + 0.06, 0.02, y - g * (len(l) - 0.5) - 0.03 + 0.0, "#ffffff")] + [TXT(t, x, z + 0.265, y - g * i, w, h, k) for i, t in enumerate(l)]
go('''
In this town, your shirt says your last ^words. | rue(*TS("WATCH", "THIS!", h=0.17, g=0.17)) | moi smile | at 0,1.02,0 3.5 | hook "YOUR LAST WORDS" ; ding@shirt ; sting@words
You're born, they give you a shirt, and there it ^is. The last thing you'll ever say. | rue() | maman smile | up | tick@born ; tick@shirt ; sting@last
My dad's says: it's fine, I ^checked. | rue(*TS("IT'S FINE,", "I CHECKED.", y=1.46, w=0.72)) | papa proud hands_hips | at 0,1.3,0 4.1 | boing@checked
My grandpa's says: who wants ^pudding? So we never let him near pudding. | rue(*TS("WHO WANTS", "PUDDING?", y=1.42, w=0.72)) | papi confused | at 0,1.3,0 4.1 | boing@pudding ; tick@never
The mayor's is just a really long ^scream. | place(*TS("AAAAAA", "AAAAAH", y=1.46, w=0.74)) | maire embarrassed | at 0,1.45,0 4.9 | sting@scream ; shake@scream
Mine says: watch ^this. I think about that a lot. | rue(*TS("WATCH", "THIS!", h=0.17, g=0.17)) | moi worried | at 0,0.95,0 2.8 | heartbeat@this

Then a new girl came to ^school. Her shirt was blank. | ECO() | nou bored | up | bell@school ; sting@blank
"So you never say ^anything?" I said. | ECO() | moi confused * | cl | heartbeat@never
She shook her ^head. She took out a marker. | ECO() | nou sad headshake | up | tick@head ; tick@marker
She wrote: it's blank until I ^meet them. | CL(B(0, -1.0, 1.36, 0.9, 0.04, 0.95, "#f8f4e8"), TXT("IT'S BLANK", 0, -0.96, 1.6, 1.0, 0.2, "#1a1a2a"), TXT("UNTIL I", 0, -0.96, 1.37, 0.8, 0.2, "#1a1a2a"), TXT("MEET THEM.", 0, -0.96, 1.14, 1.0, 0.2, "#c8202e")) | | at 0,1.38,-1 3.6 | tick@wrote ; sting@meet
"Meet ^who?" I asked. | ECO() | moi confused * | cl | heartbeat
She looked at me. And the letters started to show ^up. | ECO() | nou shocked | cl | heartbeat@looked ; magic@letters ; sting@up
One by ^one. | ECO(*TS("R", "", z=-2.6, h=0.2, g=0.2, k="#c8202e")) | nou scared | at 0,1.0,-2.6 3.0 | tick@One ; heartbeat@one
Run, ^Theo. | ECO(*TS("RUN,", "THEO!", z=-2.6, h=0.2, g=0.19, k="#c8202e")) | nou scared | at 0,0.92,-2.6 2.4 | sting ; shake
That's ^me. I'm Theo. | ECO() | moi shocked | cl .9 | heartbeat@me ; heartbeat@Theo
And behind me, somebody knocked on the classroom ^door. | NOIR(P("door", 0, -3.6, color="#7a4a2a")) | | at 0,1.3,-3.4 4.6 | thud@knocked ; thud@door ; shake@door
She opened her mouth, for the first time in her ^life. | ECO() | nou scared * | cl .9 | heartbeat@mouth ; sting@life
Subscribe for ^part two! | ECO(*TS("RUN,", "THEO!", z=-2.6, h=0.2, g=0.19, k="#c8202e")) | nou shocked * | at 0,1.05,-2.6 3.3 | "PART 2?" ; thud
''', "Here, your shirt shows your last words 👕 (Part 1)")
