import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e0a878", "shirt": "#4ab8c8", "shirt_detail": "star", "shirt2": "#ffffff", "pants": "#5a4a3a", "shoes": "#ffd23a", "hair": {"style": "curly", "color": "#5a2a14"}}, ("#5a2a14", "ponytail", "#e8903a"))
DOG = lambda s=1.0, z=0.4, x=0.5, y=0: cat(x, z, y, s, "#c89050", "#f8f0e0")
go('''
In this town, your dog can say ^one sentence. | rue(*DOG(1.2)) | moi@-.3,0 happy | at 0,1.1,0 4.0 | hook "ONE SENTENCE" ; ding@dog ; sting@one
Just one. For his whole ^life. Then never again. | rue(*DOG(1.7, 0, 0)) | | at 0,0.8,0 2.7 | tick@Just ; heartbeat@life
Most dogs waste it on ^bacon. | rue() | papi laugh | up | pop ; boing@bacon
The mayor's dog just said, "^Ball." Then he looked really sorry. | place() | maire confused | up | boing@Ball ; tick@sorry
My uncle's dog said, "That's not my real ^name." | rue() | papa confused | up | tick ; boing@name
My teacher's dog waited sixteen years. Then he said, "You were a good ^girl." | rue() | prof cry | cl | heartbeat@sixteen ; hearts@girl

Mine's called ^Biscuit. He's nine. He's never said a word. | KI(*DOG(.8, -1.9, 0.3, 0.94)) | moi@-.35 love | at 0,1.45,-2 3.9 | chime@Biscuit ; tick@word
I ask him every night. "What are you saving it ^for?" | LIT(*DOG(1.0, -1.0, 0.55)) | moi@-.25 smile * | up | tick ; heartbeat@for
I tried cheese. I tried ^steak. I tried saying please. | KI() | moi happy hold | up | pop@cheese ; pop@steak ; boing@please
He just ^looks at me. | LIT(*DOG(1.8, -1.0, 0)) | | at 0,0.9,-1 2.5 | heartbeat@looks
Then last night, my mom was out. It was just the ^two of us. | LIT(*DOG(1.0, -1.0, 0.55)) | moi@-.25 smile | up | tick ; hearts@two
At ten o'clock, there was a ^knock. | CL(B(0, -1.05, 1.8, 2.75, 0.1, 0, "#f0e0c0"), B(0, -1.0, 1.5, 2.6, 0.1, 0, "#a8503a"), *[B(x, -0.94, 0.5, 0.8, 0.04, y, "#8a3e2c") for x in (-0.35, 0.35) for y in (0.25, 1.55)], B(0.6, -0.9, 0.14, 0.14, 0.12, 1.2, "#e0b040")) | | at 0,1.3,-1 4.8 | bell@ten ; thud@knock ; thud
"Honey, it's ^me," said my mom's voice. "I forgot my keys." | = | | at 0,1.3,-1 4.3 | heartbeat@me ; tick@keys
I ran to the door. I had my hand on the ^lock. | KIN() | moi happy reach | up | thud@ran ; click@lock
And behind me, Biscuit ^spoke. | KIN(*DOG(1.7, -1.6, 0, 0.94)) | | at 0,1.6,-1.6 2.6 | heartbeat ; sting@spoke
He's got a really soft ^voice. | KIN() | moi shocked | cl | heartbeat@voice
He said: "Your mom's been home for an ^hour." | KIN(*DOG(1.7, -1.6, 0, 0.94)) | | at 0,1.7,-1.6 2.0 | sting@hour ; shake@hour
And upstairs, the shower turned ^off. | LITH() | maman shocked | up | click@off ; heartbeat
Subscribe for ^part two! | CL(B(0, -1.05, 1.8, 2.75, 0.1, 0, "#f0e0c0"), B(0, -1.0, 1.5, 2.6, 0.1, 0, "#a8503a"), *[B(x, -0.94, 0.5, 0.8, 0.04, y, "#8a3e2c") for x in (-0.35, 0.35) for y in (0.25, 1.55)], B(0.6, -0.9, 0.14, 0.14, 0.12, 1.2, "#e0b040")) | | at 0,1.3,-1 4.0 | "PART 2?" ; thud ; thud@two
''', "Here, your dog can say one sentence 🐕 (Part 1)")
