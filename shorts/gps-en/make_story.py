import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#8a5a3a", "shirt": "#4ab0a0", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#5a3a6a", "shoes": "#ffffff", "hair": {"style": "curly", "color": "#1a100a"}}, ("#1a100a", "long", "#e8a03a"))
DASH = lambda l, c="#3ae07a": VIDE(B(0, -1.2, 3.4, 1.0, 0.8, 0, "#22222c"), B(0, -1.0, 1.9, 1.35, 0.12, 0.95, "#0e0e14"), glow(0, -0.92, 1.72, 1.15, 0.03, 1.05, "#0e4a2c", 0.5), *([B(0.3, -0.9, 0.14, 0.42, 0.02, 1.12, "#3ae07a"), B(0.03, -0.9, 0.62, 0.14, 0.02, 1.44, "#3ae07a"), B(-0.33, -0.89, 0.26, 0.26, 0.02, 1.38, "#3ae07a", rz=45)] if len(l) == 1 and "FEET" not in l[0] else []), *[TXT(t, 0, -0.88, 2.02 - 0.3 * i, 1.6, 0.27, c) for i, t in enumerate(l)])
CARF = lambda x=0, z=-1.4: [B(x, z, 2.0, 0.7, 3.2, 0.3, "#c8483a"), B(x, z - 0.3, 1.7, 0.6, 1.7, 1.0, "#a83a2e"), B(x, z + 0.57, 1.5, 0.5, 0.05, 1.05, "#1a2238"), *[glow(x + s * 0.7, z + 1.62, 0.36, 0.24, 0.05, 0.6, "#fff4c0", 1.8) for s in (-1, 1)], *[B(x + s * 0.95, z + dz, 0.24, 0.6, 0.6, 0, "#16161c") for s in (-1, 1) for dz in (-1, 1.05)]]
WOOD = lambda *p: foret(*p)
LOOKS = {"WOOD": "NIGHT"}
go('''
In this town, never follow the GPS after ^dark. | DASH(["TURN LEFT"]) | | at 0,1.45,-1 4.7 | hook "NEVER AFTER DARK" ; ding ; sting@dark
In the daytime, it's fine. It's very ^polite. | rue() | maman smile | up | chime@fine ; tick@polite
But when the sun goes down, it stops taking you where you want to ^go. | nrue() | maman worried | up | heartbeat@sun ; sting@go
It takes you where ^it wants to go. | nrue(*CARF()) | | at 0,1.1,-0.6 7.6 | creak ; thud@wants
My dad was just too tired to ^think. | nrue() | papa sleepy | up | tick@tired ; boing@think
"Turn left," said the ^GPS. | DASH(["TURN LEFT"]) | | at 0,1.45,-1 4.7 | ding@left ; tick@GPS
There wasn't a left. There was a ^wall. | VIDE(B(0, -2.4, 6, 4, 0.2, 0, "#6a4a3e")) | moi@0 confused | up | thud@wall
"There's no left," said my ^dad. | VIDE() | papa confused * | cl | tick@dad
"There is ^now," said the GPS. | DASH(["THERE IS NOW"]) | | at 0,1.45,-1 4.7 | heartbeat ; sting@now
And there ^was. | nrue() | moi shocked | cl | creak ; thud@was

It was a really long road. No houses. No ^lights. | WOOD() | | at 0,1.6,-3 6 | creak@road ; heartbeat@lights
"Turn it off," I ^said. | VIDE() | moi scared * | cl | heartbeat@off
"It ^is off," said my dad. He was holding the plug. | VIDE() | papa scared hold | up | click@off ; sting@plug
"In two hundred feet," said the GPS, "say ^hello." | DASH(["IN 200 FEET", "SAY HELLO"]) | | at 0,1.45,-1 4.7 | ding@feet ; heartbeat ; sting@hello
Nobody breathed. One ^hundred feet. | DASH(["IN 100 FEET"]) | | at 0,1.45,-1 4.7 | heartbeat@breathed ; tick@hundred ; heartbeat@feet
And in the headlights, there was my ^mom. | WOOD() | maman@0,-1.2 smile wave | at 0,1.3,-1.2 5 | thud@headlights ; sting@mom
She was waving. She looked really ^happy. | WOOD() | maman happy wave | up | tick@waving ; heartbeat@happy
"Dad," I said. "Mom's ^home. I'm on the phone with her." | VIDE() | moi scared phone * | cl | heartbeat@home ; sting@phone
"You have ^arrived," said the GPS. | DASH(["YOU HAVE", "ARRIVED"], "#ff4a3a") | | at 0,1.45,-1 4.7 | ding@arrived ; thud ; sting
And it unlocked the ^doors. | VIDE() | papa@-.4 shocked ; moi@.4 shocked | two | click@unlocked ; click@doors ; shake
Subscribe for ^part two! | WOOD(*eyes(0, -2.4, 1.8, "#ff4a3a", 1.4)) | | at 0,1.7,-2.4 4.2 | "PART 2?" ; thud
''', "Here, never follow the GPS after dark 🚗 (Part 1)")
