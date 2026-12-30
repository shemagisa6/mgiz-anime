import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#8a4ad0", "shirt_detail": "star", "shirt2": "#ffe070", "pants": "#3a3a5a", "shoes": "#f4f4f4", "hair": {"style": "curly", "color": "#6a3a1a"}}, ("#6a3a1a", "long", "#3aa8a0"),
     emp={"skin": "#d8dce8", "shirt": "#3a4a6a", "shirt_detail": "tie", "shirt2": "#c8a040", "pants": "#22304a", "hair": {"style": "sidepart", "color": "#6a7080"}, "glasses": True})
BANK = lambda *p, **k: dict(type="room", style="school", furnish=False, wall="#b8c4d8", floor="#a8a8b4", window_x=30, pieces=[B(0, -4.1, 2.6, 0.55, 0.08, 2.35, "#2a3a5a"), TXT("MEMORY BANK", 0, -4.0, 2.62, 1.5, 0.24, "#ffe070"), B(0, -1.7, 2.4, 1.0, 0.6, 0, "#6a5238"), B(0, -1.7, 2.5, 0.06, 0.7, 1.0, "#8a6a48"), *p], **k)
ORB = lambda x, z, y, c="#ffd070", s=1.0: [glow(x, z, 0.3 * s, 0.3 * s, 0.3 * s, y, c, 1.4), B(x, z, 0.4 * s, 0.06 * s, 0.4 * s, y - 0.07 * s, "#5a4a3a")]
LOOKS = {"BANK": "INDOOR_WARM"}
ZS = {"BANK": -2.4}
go('''
In this town, you can sell your ^memories. | BANK(*ORB(0.5, -1.6, 1.12)) | emp@0,-2.5 smile | at 0,1.6,-2.5 4.0 | hook "SOLD!" ; ding ; magic@memories
A boring Tuesday, one dollar. Your first ^bike, fifty. | CL(*ORB(-0.3, -1, 1.2, "#8ab0d8"), *ORB(0.3, -1, 1.2)) | | at 0,1.3,-1 3.0 | ding@one ; ding@bike
You don't feel anything. It just goes ^quiet in there. | BANK() | papi@0,-0.6 bored | up | magic ; heartbeat@quiet
The mayor sold his whole ^childhood. He bought a boat. | place() | maire proud * | up | thud@childhood ; boing@boat
He doesn't know why he's scared of the ^water. | place() | maire worried shiver | full | heartbeat ; sting@water

I went there to sell a ^bad one. | BANK() | moi@0,-0.7 determined | up | tick@bad
The day my dog ^died. | rue() | moi cry | cl | heartbeat@died
"Are you sure?" asked the man. "It's worth a ^lot." | BANK() | emp@0,-2.5 worried * | cl | heartbeat@sure ; ding@lot
"I'm sure," I said. I was tired of ^crying. | BANK() | moi@0,-0.7 sad * nod | cl | heartbeat@crying
He looked at his computer. He looked at it for a ^long time. | BANK() | emp@0,-2.5 confused bow | up | tick ; heartbeat@long
"You already ^sold this one," he said. "Four times." | BANK() | emp@0,-2.5 sad * | cl .9 | sting@sold ; thud@Four
What? | BANK() | moi@0,-0.7 shocked | cl | boing
"And every time, a week later, you come ^back. And you buy it again." | BANK() | emp@0,-2.5 worried * | cl | heartbeat ; ding@back
"^Why?" I asked. | BANK() | moi@0,-0.7 confused * | cl | heartbeat@Why
He gave me a little paper. It was my own ^writing. | BANK() | emp@0,-2.5 smile * reach | up | tick@paper ; sting@writing
"If you take away the last day, you lose his ^name." | paper(["TAKE AWAY", "THE LAST DAY,", "LOSE HIS NAME"]) | | at 0,1.3,-1.0 2.6 | heartbeat ; hearts@name
I put my money back in my ^pocket. | BANK() | moi@0,-0.7 cry | cl | heartbeat@pocket
His name was ^Pickle. He was a very bad dog. | rue(*cat(0.5, 0.4, 0, 1.1, "#a87a4a", "#f4ecd8")) | moi@-.25,0 love | at 0,1.1,0 3.9 | chime@Pickle ; hearts@bad
Subscribe. And tell me the ^name of yours. | rue() | moi happy * wave | up | "WHAT WAS THEIR NAME?"@name ; ding
''', "Here, you can sell your memories 🧠")
