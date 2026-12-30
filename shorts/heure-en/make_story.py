import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#fbd9bd", "shirt": "#2a9a5a", "shirt_detail": "number", "shirt2": "#f4f4f4", "pants": "#2a2a36", "shoes": "#e04a3a", "hair": {"style": "messy", "color": "#d06a2c", "color2": "#ea8a44"}, "freckles": True}, ("#d06a2c", "bob", "#6a5ad0"))
CAST["mere"] = dict(CAST["maman"], hat={"type": "flowers"})
def clk(h, m=0, night=False): return dict(type="square", hour=h, minute=m, night=night)
def crowd_(n=9, z=-1.6): return ["prof", "boulanger", "maman", "papi", "maire", "lea", "mamie", "papa"][:n]
TV = lambda t=None, c="#8ab0d0", *p, **k: NOIR(P("tv", 0, -3.0, screen=c, w=2.0, h=1.5, **({"text": t} if t else {})), *p, **k)
FILM = lambda *p, **k: dict(type="street", pieces=[TXT("REC", -0.55, 1.0, 2.35, 0.34, 0.16, "#ff3a3a"), dict(type="box", at=[-0.8, 1.0], w=0.08, h=0.08, d=0.02, y=2.31, color="#ff2a2a", glow=1.5), *p], **k)
LOOKS = {"FILM": "OVERCAST"}
ZS = {"FILM": 0.0}
LINE = "maman@-1.1,-1.2 neutral r0 ; boulanger@-.35,-1.4 neutral r0 ; prof@.4,-1.3 neutral r0 ; papi@1.1,-1.2 neutral r0 ; maire@0,-2.4 neutral r0"
go(f'''
In this town, everybody forgets one ^hour a day. | clk(3) | | HORL | hook "3:00 TO 4:00" ; bell ; sting@forgets
At three o'clock, you ^blink. And it's four. | rue() | moi confused | cl | bell@three ; tick@blink ; ding@four
Nobody knows what we ^do. | place() | prof worried shrug ; boulanger worried shrug ; papi worried shrug | two | tick
Sometimes, your ^shoes are wet. | rue(B(-0.13, 0.1, 0.36, 0.02, 0.5, 0.01, "#5a8ab0"), B(0.4, 0.3, 0.5, 0.02, 0.4, 0.01, "#5a8ab0")) | moi confused | at 0,0.5,0 2.4 | boing@wet
Once, my mom had ^flowers in her hair. | KI() | mere surprised | up | magic@flowers
"Don't think about it," people say. "It's only an ^hour." | rue() | papi smile * ; maire smile * | two | tick

But I'm Max. And for my birthday, I got a ^camera. | R("home", bare=True, wall="#a8c0d8") | moi proud hold h=phone | up | ding@camera ; sparkles
I put it in the window. I pressed ^record. | wall("#a8c0d8", B(0, -4.0, 0.5, 0.3, 0.3, 1.5, "#1a1a22"), B(0, -3.82, 0.18, 0.18, 0.1, 1.56, "#4a6a9a"), dict(type="box", at=[0.17, -3.84], w=0.05, h=0.05, d=0.03, y=1.72, color="#ff2a2a", glow=1.6), P("table", 0, -4.0, w=1.2, d=0.7)) | | at 0,1.6,-3.9 2.4 | click@record ; tick
Three o'clock. ^Blink. Four o'clock. | clk(4) | | HORL | bell ; tick@Blink ; bell@Four

That night, I locked my door. And I ^watched. | TV() | moi@-.45,-1.2 r165 worried sit | at 0,1.4,-2.6 4.6 | click@locked ; heartbeat@watched
At first, the street was ^empty. | FILM() | | at 0,1.4,-2 4.2 | tick
Then the doors opened. All of them. At the ^same time. | FILM(P("door", -0.8, -3.0, open=0.9), P("door", 0.8, -3.0, open=0.9)) | | at 0,1.4,-2.8 5.4 | creak ; creak@same ; thud@All
And everybody walked ^out. | FILM() | maman@-.8,-3 >-.8,-1.4 neutral ; boulanger@0,-3.4 >0,-1.6 neutral ; prof@.8,-3 >.8,-1.4 neutral | at 0,1.3,-1.6 5.0 | thud ; thud@everybody ; thud@out
The baker. My teacher. My ^mom. | FILM() | maman@0,-1.2 neutral | up | heartbeat@baker ; heartbeat@teacher ; sting@mom
They stood in the street, in a ^line. They didn't talk. They didn't blink. | FILM() | {LINE} | at 0,1.4,-1.4 5.6 | heartbeat@line ; heartbeat@talk ; heartbeat@blink
They were all looking ^up. | FILM(P("cloud", 0, -14, y_offset=9, size=5)) | maman@-.5,-1.2 amazed r150 ; prof@.5,-1.3 amazed r-150 | at 0,2.0,-1.4 4.4 | magic ; sting@up
And they were ^smiling. | FILM() | maman@0,-1.0 happy | cl | sting

For fifty-nine minutes, nobody ^moved. | TV("3:59") | moi@-.45,-1.2 r165 scared sit | at 0,1.4,-2.6 4.4 | tick ; heartbeat@nobody
Then a boy stepped out of the ^line. | FILM() | moi@.3,-2.2 >.05,-0.6 neutral | full | thud@stepped ; sting@line
Red hair. Green shirt. It was ^me. | FILM() | moi@0,-0.4 neutral | up | thud ; thud@Green ; sting@me
I walked straight to the ^camera. | FILM() | moi@0,-0.6 >0,0.2 neutral | at 0,1.4,0.1 2.4 | heartbeat ; heartbeat@straight
And I ^whispered. | FILM() | moi@0,0.0 determined | cl .9 | heartbeat
"Max. Stop ^watching. Now they know you're awake." | FILM() | moi@0,0.1 scared * | cl .7 | sting ; heartbeat@watching ; thud@awake
And downstairs, all the doors ^opened. | NOIR(P("door", 0, -4.2, open=0.6, glow="#2a3a6a")) | moi@-.5,-1.6 r20 shocked | at 0.1,1.4,-3.0 4.0 | creak ; creak@doors ; thud
Subscribe for ^part two! | TV("LIVE", "#a04a4a") | moi@-.45,-1.2 shocked sit | at -.2,1.3,-1.6 3.4 | "PART 2?" ; pop
''', "Here, everybody forgets one hour a day ⏰ (Part 1)")
