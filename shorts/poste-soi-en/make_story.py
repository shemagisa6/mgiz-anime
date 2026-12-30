import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#6a4028", "shirt": "#ffd23a", "shirt_detail": "stripes", "shirt2": "#e8433a", "pants": "#3a5a8a", "shoes": "#ffffff", "hair": {"style": "afro", "color": "#1a100a"}}, ("#1a100a", "bun", "#a86ac8"))
BX = lambda x=0, z=-0.6, y=0, s=1.0, st=1: [B(x, z, 1.3 * s, 1.1 * s, 1.1 * s, y, "#c8965a"), B(x, z, 0.2 * s, 1.12 * s, 1.12 * s, y, "#e8d8a8"), *([B(x + 0.42 * s, z + 0.56 * s, 0.24 * s, 0.28 * s, 0.03, y + 0.72 * s, c) if i == 0 else B(x - 0.42 * s, z + 0.56 * s, 0.24 * s, 0.28 * s, 0.03, y + 0.72 * s, c) for i, c in enumerate(("#e8433a", "#3a8ae0"))] if st else [])]
LAB = lambda *l: CL(B(0, -1.0, 2.0, 1.6, 0.06, 0.65, "#ffffff"), *[TXT(t, 0, -0.95, 1.95 - 0.38 * i, 1.8, 0.3, "#c8202e" if i == 0 else "#2a2a3a") for i, t in enumerate(l)])
go('''
In this town, you can mail ^yourself. | rue(*BX()) | | at 0,0.9,-0.6 4.8 | hook "THIS SIDE UP" ; thud ; boing@yourself
You just need a box, and enough ^stamps. | LAB("POSTAGE", "1 KID", "11 STAMPS") | | at 0,1.4,-1 5 | tick@box ; pop@stamps
The mayor mailed himself to the ^beach. He forgot the air holes. He's fine. | place() | maire confused | up | thud@beach ; boing@holes
My grandma lives six hundred miles ^away. | rue() | moi sad | up | heartbeat@away
It was her birthday, and nobody could ^go. | KI() | maman sad phone | up | tick@birthday ; heartbeat@go
So I got a ^box. | rue(*BX()) | moi@-0.9,-0.2 determined | full 1.3 | ding@box ; chime
I packed a sandwich, a flashlight, and my ^hamster. He's got to have his own stamp. | HAL() | moi happy | up | tick@sandwich ; click@flashlight ; boing@hamster

The mailman picked me up. "What's in ^it?" he said. | rue() | papi confused * | up | thud@picked ; heartbeat@it
"^Books," I said. | rue(*BX()) | | at 0,0.7,-0.5 3.4 | boing@Books
"Okay," said the ^mailman. | rue() | papi smile * | cl | tick@Okay
It was dark. It was bumpy. I ate the sandwich in the first two ^minutes. | VIDE() | moi worried eat | cl | thud@bumpy ; pop@sandwich
And I heard somebody ^cough. In the next box. | VIDE(*BX(-0.85, -1.5), *BX(0.85, -1.5)) | | at 0,0.8,-1.2 5.6 | heartbeat ; sting@cough
"^Hello?" I said. "Hello," said the box. | VIDE(*BX(0, -1.5)) | | at 0,0.8,-1.2 4 | tick@Hello ; pop@box
"Where are ^you going?" I said. | VIDE() | moi confused * | cl | tick@going
"I'm going to see my grandson," said the box. "It's my birthday, and nobody could ^come." | VIDE(*BX(0, -1.5)) | | at 0,0.8,-1.2 3.4 | heartbeat@grandson ; hearts@come
I opened my ^box. | VIDE() | moi shocked | cl .9 | pop@opened ; heartbeat
"^GRANDMA?" | VIDE(*BX(0, -1.0)) | mamie@0,-1.6 shocked | at 0,1.6,-1.6 3.6 | confetti@GRANDMA ; boing
We had her birthday in the mail truck. The hamster ^sang. | VIDE(*cake(0, -0.6, 0.0, 1.0, 7)) | mamie@.45 happy ; moi@-.45 laugh | two | confetti@birthday ; boing@sang ; hearts
Then they delivered us both to the wrong ^house. | rue(*BX(-0.75), *BX(0.75)) | | at 0,0.9,-0.6 5.4 | thud@wrong ; ding@house
They were really ^nice. | rue() | boulanger@-.5 happy ; prof@.5 happy | two | chime@nice
Subscribe. And tell me: who would ^you mail yourself to? | rue(*BX()) | moi@0,-1.3 y.3 happy wave | at 0,1.3,-0.8 4.6 | "WHO WOULD YOU VISIT?"@who ; hearts@mail
''', "Here, you can mail yourself 📦")
