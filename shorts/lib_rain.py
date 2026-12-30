import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#c68a5a", "shirt": "#f4c020", "shirt_detail": "hoodie", "pants": "#3a5a8a", "shoes": "#e8323c", "hair": {"style": "ponytail", "color": "#2a1710", "color2": "#4a2a1c"}}, ("#2a1710", "long", "#3a9a8a"),
     kai={"skin": "#f7d8b8", "shirt": "#3a9ad8", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#4a4a56", "shoes": "#f4f4f4", "hair": {"style": "messy", "color": "#d8642a", "color2": "#e88a4a"}, "freckles": True, "kid": True},
     gris={"skin": "#d8b89a", "shirt": "#7a7e88", "shirt_detail": "buttons", "shirt2": "#5a5e68", "pants": "#5a5e68", "shoes": "#2a2a30", "hands": "#4a4e58", "hair": {"style": "short", "color": "#3a2a20"}, "hat": {"type": "tophat", "color": "#5a5e68"}},
     gris2={"skin": "#e8c8a8", "shirt": "#7a7e88", "shirt_detail": "buttons", "shirt2": "#5a5e68", "pants": "#5a5e68", "shoes": "#2a2a30", "hands": "#4a4e58", "hair": {"style": "short", "color": "#8a8a90"}, "hat": {"type": "tophat", "color": "#5a5e68"}, "mustache": "#6a6a70"},
     mj={"skin": "#d8a878", "shirt": "#8a3a4a", "shirt_detail": "buttons", "shirt2": "#f4ecd8", "pants": "#4a3a3a", "hair": {"style": "side", "color": "#1a1210"}, "kid": True},
     lucy={"skin": "#d8a878", "shirt": "#f7a8c8", "shirt_detail": "collar", "shirt2": "#ffffff", "dress": "#f7a8c8", "hair": {"style": "pigtails", "color": "#1a1210"}, "kid": True, "scale": 0.66, "fscale": 0.8})
CAST["papa"] = dict(CAST["gris"], hat=None, skin="#c68a5a", hair={"style": "short", "color": "#2a1710"}); CAST["papa"].pop("hat")
CAST["gp"] = dict(CAST["gris"], skin="#c68a5a", hair={"style": "short", "color": "#2a1710"})
CAST["boulo"] = dict(CAST["boulanger"])
BL = "#2a9cff"
def jar(x, z, y=0, s=1.0, full=True, c=BL): return [dict(type="box", at=[x, z], w=0.26 * s, h=0.34 * s, d=0.26 * s, y=y, color="#cfe6f2" if not full else c, **({"glow": 0.6} if full else {})), B(x, z, 0.29 * s, 0.05 * s, 0.29 * s, y, "#e8f4fa"), B(x, z, 0.2 * s, 0.08 * s, 0.2 * s, y + 0.34 * s, "#8a6a4a")]
def orb(x, z, y, s=0.16, c=BL): return [glow(x, z, s, s, s, y, c, 1.3), dict(glow(x, z, s * 0.7, s * 0.7, s * 0.7, y + s * 0.15, "#a8e0ff", 1.2), rz=45)]
def LAB(l1, l2="", full=True):  # a big jar with a label (camera LC)
    return dict(type="room", style="hall", furnish=False, night=True, wall="#2a2a38", floor="#3a3a44", window_x=30, pieces=[*jar(0, -1.9, 0.75, 4.2, full), B(0, -1.33, 1.02, 0.56, 0.02, 1.0, "#f4ecd0"), TXT(l1, 0, -1.31, 1.36 if l2 else 1.27, 0.92, 0.2 if len(l1) < 9 else 0.15, "#2a2a3a"), *([TXT(l2, 0, -1.31, 1.12, 0.92, 0.12, "#6a3a2a")] if l2 else [])])
LC = "at 0,1.4,-1.4 2.2"
def CAVE(*p, full=True, n=9, **k):  # the cellar of the jars
    o = []
    for s in (-1, 1):
        o += [B(s * 2.3, -4.2 + 0 * s, 2.6, 0.08, 0.5, 0.55 + 0.75 * r, "#5a4030") for r in range(4)] + [B(s * 2.3 + q * 1.3, -4.2, 0.08, 3.3, 0.5, 0, "#4a3426") for q in (-1, 1)]
        for r in range(4): o += sum([jar(s * 2.3 - 1.0 + 0.4 * i, -4.15, 0.63 + 0.75 * r, 1.0, full) for i in range(6)], [])
    return dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=o + list(p), **k)
def STEP(*p): return dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=[B(0, -2.0 - 0.3 * i, 2.4, 0.24 * (i + 1), 0.3, 0, "#5a5662" if i % 2 else "#4e4a56") for i in range(10)] + list(p))
def umb(x, z, c="#d83a3a", y=2.35): return [B(x, z, 0.05, 0.95, 0.05, y - 0.95, "#3a3a3a"), B(x, z, 1.5, 0.08, 1.5, y - 0.06, c), B(x, z, 1.1, 0.12, 1.1, y + 0.02, c), B(x, z, 0.6, 0.12, 0.6, y + 0.14, c)]
def rrue(*p, **k): return rue(*p, **k)
def rplace(*p, **k): return place(*p, **k)
def WIN(*p): return nrue(*p)  # seen from my window
def TREE(*p, **k): return champ(P("tree", 0, -3.2), B(0, -3.0, 2.0, 0.12, 1.2, 1.3, "#a8703a"), B(-0.9, -3.0, 0.1, 0.9, 1.2, 1.4, "#c08a50"), B(0.9, -3.0, 0.1, 0.9, 1.2, 1.4, "#b07a42"), B(0, -3.55, 1.9, 0.9, 0.1, 1.4, "#a8703a"), *p, **k)
PHOTO = lambda t="": R("home", B(0, -1.0, 2.1, 1.75, 0.04, 0.55, "#ffffff"), B(0, -0.97, 1.86, 1.3, 0.02, 0.88, "#8ad0f0"), B(0, -0.955, 1.86, 0.4, 0.02, 0.88, "#7ab85a"), B(0, -0.95, 1.5, 0.5, 0.02, 0.98, "#a8703a"), *sum([[B(x, -0.93, 0.32, 0.32, 0.02, 1.32, s), B(x, -0.92, 0.38, 0.12, 0.03, 1.58, h), B(x, -0.93, 0.4, 0.34, 0.02, 0.98, c), B(x - 0.07, -0.91, 0.04, 0.07, 0.01, 1.45, "#111"), B(x + 0.07, -0.91, 0.04, 0.07, 0.01, 1.45, "#111"), B(x, -0.91, 0.12, 0.03, 0.01, 1.38, "#8a2a2a")] for x, s, h, c in ((-0.3, "#c68a5a", "#2a1710", "#f4c020"), (0.3, "#f7d8b8", "#d8642a", "#3a9ad8"))], []), bare=True, wall="#5a6a8a")
PC_ = "at 0,1.42,-1 2.5"
def TVB(*p): return LITH(B(0, -3.4, 2.7, 1.7, 0.2, 0.75, "#2a2a30"), glow(0, -3.28, 2.4, 1.4, 0.02, 0.9, "#3a7ad0", 0.55), B(0, -3.4, 1.6, 0.75, 0.6, 0, "#7a5436"), *p)
def NOTES(lines, **k): return paper(lines, **k)
LOOKS = {"rrue": "OVERCAST", "rplace": "OVERCAST", "WIN": "NIGHT", "CAVE": "DARK", "STEP": "DARK", "LAB": "DARK", "TREE": "DAY_SUN", "PHOTO": "INDOOR_WARM", "NOTES": "INDOOR_WARM", "TVB": "DARK"}
ZS = {"CAVE": -2.4, "STEP": -1.2, "TREE": -1.0, "WIN": 0.0, "rrue": 0.0, "rplace": 0.0}
CH = ['''
In this town, when it rains, you forget your whole ^day. | rrue(*umb(0.0, -0.1)) | moi@0,0.1 worried | full .95 | hook "THE RAIN" ; rain ; sting@forget
^Everything. Gone. Like it never happened. | rplace() | | at 0,1.9,-3 7 | rain ; thud ; thud@Gone
So the second somebody sees a ^cloud, everybody runs. | rue() | boulanger@-1.4,0 >0.4,0 scared run ; mamie@-2.4,-0.6 >-0.8,-0.6 scared run | at 0,1.6,0 5.0 | tick ; boing@runs
Windows shut. Umbrellas ^up. | rrue(*umb(-1.0, -0.4, "#3a6ad8"), *umb(0.1, -0.7, "#f0b020"), *umb(1.2, -0.4, "#3aa85a")) | prof@-1.0,-0.3 worried ; papi@0.1,-0.6 worried ; maman@1.2,-0.3 worried | at 0.1,1.7,-0.4 4.6 | rain ; thud@shut ; pop@up
And everybody carries a ^notebook, to write down their day. Just in case. | rue() | prof@.5 smile h=book ; papi@-.5 smile h=book | two | tick@notebook ; ding@case

The baker writes his recipes on his ^arms. | dict(type="room", style="bakery", furnish=False, wall="#f0d8a0", window_x=30, pieces=[B(0, -1.6, 2.8, 0.7, 0.5, 1.05, "#f0c8a0"), B(1.75, -1.6, 0.9, 0.85, 0.6, 1.0, "#ffffff"), TXT("FLOUR. EGGS.", -0.2, -1.33, 1.5, 2.2, 0.2, "#2a3a8a"), TXT("NO SOCKS!!!", -0.2, -1.33, 1.2, 2.2, 0.2, "#c82a2a")]) | | at 0.1,1.4,-1.5 2.4 | tick ; boing@arms
Grandma Rose has little papers all over her ^house. On the fridge, it says: | R("home", P("cupboard", 0, -4.0), *[B(-2.4 + 0.55 * i, -4.3, 0.34, 0.34, 0.02, 1.5 + 0.6 * (i * 7 % 3), ["#ffe060", "#ffb0c8", "#a8e8a0"][i % 3]) for i in range(10)], bare=True, wall="#8aa8b8") | mamie smile | up | tick ; pop@papers
"You have a ^cat. His name is Biscuit." | NOTES(["YOU HAVE", "A CAT.", "HIS NAME IS", "BISCUIT."], c="#ffe870") | | at 0,1.45,-1 2.6 | ding@cat ; boing@Biscuit
My name is June. And I have a ^secret. | rrue(*umb(0.0, -0.1)) | moi@0,0.1 worried | cl | rain ; tick@June ; heartbeat@secret
I ^never forget. Even in the rain. | rrue() | moi@0,0.1 determined | up | rain ; sting@never
Nobody knows. Not even ^Kai. He's my best friend since we were four. | TREE() | kai@.45,-1.2 happy ; moi@-.45,-1.2 smile | two | chime@Kai
Because at school, the ^mayor told us: | ECO() | maire proud point_up | up | tick ; heartbeat@mayor
"People who don't forget are sick. If you see one, ^tell me." | ECO() | maire smile * | cl | heartbeat@sick ; sting@tell

Last Tuesday, it rained all day. And I saw something nobody was supposed to ^see. | rrue() | | at 0,1.8,-3 6 | rain ; heartbeat ; sting@see
Men in grey coats. Walking in the rain. With no ^umbrellas. | rrue() | gris@-.9 bored ; gp@0 sad ; gris2@.9 bored | two | rain ; thud@coats ; thud@rain ; sting@umbrellas
They went into Kai's ^house. | rue(P("door", 0, -1.6, open=0.6)) /OVERCAST | gris@.9,-0.8 bored r-150 ; gris2@-.9,-0.8 bored r150 | at 0,1.6,-1.2 4.0 | rain ; creak@house
And they came out with something in a ^jar. Something blue. That glowed. | rrue(*jar(0.46, 0.62, 1.02, 1.05)) | gris@0,0 bored hold | up .95 | rain ; magic@jar ; heartbeat@glowed
The next day, Kai came to school. He was ^smiling. He looked fine. | ECO() | kai happy wave | up | chime ; tick@smiling
He looked at me. And he said: ^"Hi! Are you new here?" | ECO() | kai smile * | cl | sting@Hi ; heartbeat@new
''', '''
"Kai. It's ^me," I said. "June." | ECO() | moi worried * | cl | heartbeat ; tick@June
"Nice to meet you, ^June!" | ECO() | kai happy * wave | cl | ding ; boing@June
Six years. Every single day. And I was ^gone. | ECO() | moi sad | cl .9 | heartbeat ; thud@day ; thud@gone
That night, the lady on TV was very ^excited. | TVB(TXT("WEATHER", 0, -3.25, 1.75, 1.9, 0.34, "#ffffff"), B(0, -3.26, 0.9, 0.3, 0.02, 1.2, "#e8eef8"), B(0.1, -3.255, 0.5, 0.3, 0.02, 1.38, "#e8eef8")) | maman@-1.7,-2.7 smile r60 | at 0,1.45,-3.2 3.0 | click@TV
"^Rain! Three days of rain! Without stopping!" | TVB(*[TXT("RAIN", (i - 1) * 0.75, -3.25, 1.8 - 0.28 * i, 0.7, 0.3, "#ffffff") for i in range(3)]) | | at 0,1.5,-3.2 2.4 | thud@Rain ; thud@Three ; thud@stopping
And in the morning, there was a little paper under my ^door. Still wet. | NOIR(P("door", 0, -4.2), B(0.1, -3.3, 0.5, 0.02, 0.36, 0.0, "#f8f4e0")) | moi@-.9,-3.0 worried r40 | at 0,1.0,-3.4 3.4 | tick ; heartbeat@door
^"We know you don't forget." | NOTES(["WE KNOW", "YOU DON'T", "FORGET."], ink="#3a3a4a") | | at 0,1.45,-1 2.4 | sting ; heartbeat@forget

So I did what everybody does. I wrote in a notebook. I ^pretended. | LITH() | moi@0,-2.4 y.42 smile sit h=book | up | tick@notebook ; boing@pretended
"What day is it?" I asked my mom. "No ^idea!" she said. She was so happy. | KI() | maman happy * shrug | up | tick ; boing@idea
But at night, I sat at my ^window. And I watched. | wall("#2a3458", B(0, -2.1, 3.2, 0.14, 0.5, 0.86, "#8a5a34"), night=True) | moi@0,-2.6 worried | up | rain ; heartbeat@window

The grey men came out of the town ^hall. | WIN() | gris@-1.4,-1.0 bored >0.4,-1.0 walk ; gris2@-2.4,-0.2 bored >-0.6,-0.2 walk | at 0,1.5,-0.4 4.6 | rain ; thud ; thud@town
Each one had a glass ^jar. It was empty. | WIN(*jar(0.46, 0.62, 1.02, 1.05, False)) | gris2@0,0 bored hold | up .95 | rain ; ding@jar
They stopped in front of every house. They held it ^up. | WIN(*jar(0.0, -0.45, 2.3, 1.1, False)) | gris@0,-0.6 bored r180 cheer | up 1.1 | rain ; thud@stopped ; tick@up
And a little blue ^light came out of the window. | WIN(*orb(-0.9, -2.0, 1.7, 0.2), *orb(-0.5, -1.4, 1.95, 0.14), *orb(-0.15, -0.9, 2.2, 0.1)) | gris@.5,-0.6 bored r160 | at -0.1,1.7,-1.0 3.6 | rain ; magic@light
It floated down. And it went inside the ^jar. | WIN(*jar(0.46, 0.62, 1.02, 1.05)) | gris@0,0 bored hold | cl 1.15 | magic ; click@jar
And I ^understood. | wall("#2a3458", B(0, -2.1, 3.2, 0.14, 0.5, 0.86, "#8a5a34"), night=True) | moi@0,-2.6 shocked | cl .9 | sting
The rain doesn't make ^anybody forget. | WIN() | | at 0,1.8,-3 6 | rain ; heartbeat@anybody
^They do. | WIN() | gris2@-.9,-0.3 bored ; gris@0,0 bored ; gp@.9,-0.3 sad | two .9 | rain ; sting
They steal our memories. And the rain is just there so nobody ^sees them. | WIN(*jar(0.46, 0.62, 1.02, 1.05)) | gris2@0,0 bored hold | cl | rain ; heartbeat@steal ; heartbeat@rain ; sting@sees
''', '''
The next morning, I ran to Kai's house. With a ^picture. | rrue() | moi@-1.0,0 >0.8,0 determined run | up | rain ; tick@picture
It was us. Four years old. In our ^treehouse. | PHOTO() | | at 0,1.42,-1 2.5 | chime
He looked at it for a long ^time. | LIT() | kai@0,-1.7 think | cl | heartbeat
"That's me," he said. "But I don't know ^you." | LIT() | kai@0,-1.7 sad * | cl .9 | heartbeat ; thud@you
"Look in your ^notebook!" | LIT() | moi@-.45 determined * r15 ; kai@.45 worried r-15 | two | tick@notebook
He opened it. There were pages missing. ^Lots of pages. | paper(["MONDAY. ATE SOUP.", "", "TUESDAY. PLAYED WITH", ""], w=2.0, size=0.17) | | at 0,1.45,-1 2.8 | creak@pages ; sting@Lots
Every single page with my name on it had been ^ripped out. | LIT() | kai@0 shocked | cl | creak ; sting@ripped
"Why would somebody do ^that?" he whispered. | LIT() | kai@.45 scared * r-15 ; moi@-.45 determined r15 | two | heartbeat@that

That night, I ^followed them. | WIN() | gris@0.2,-1.2 bored >1.8,-1.2 walk ; moi@-1.8,0 >-0.4,0 scared tiptoe | at 0,1.4,-0.6 4.4 | rain ; thud ; tick@followed
Into the town hall. Behind the big painting. Down a very ^long staircase. | STEP(P("candle", -1.5, -2.6), P("candle", 1.5, -2.6)) | moi@0,-1.8 y.24 scared tiptoe | at 0,1.5,-2.2 4.2 | creak@hall ; tick@painting ; thud@long
And at the bottom… ^wow. | CAVE() | moi@0,-2.0 amazed | up | heartbeat ; magic@wow
Jars. Thousands of jars. All full of little blue ^lights. | CAVE() | | at 0,1.8,-4 5.4 | magic ; magic@Thousands ; chime@lights
And every jar had a ^name. | CAVE() | moi@.9,-3.3 r140 surprised reach | at 1.2,1.6,-3.8 3.0 | tick ; ding@name
^"Rose. The day I found Biscuit." | LAB("ROSE", "the day I found Biscuit") | | LC | magic ; chime@Biscuit
"The baker. My very first ^bread." | LAB("THE BAKER", "my very first bread") | | LC | magic ; chime@bread
"Mr. Finch. The day she said ^yes." | LAB("MR. FINCH", "the day she said yes") | | LC | magic ; hearts@yes ; chime@yes
These weren't boring days. They only took the ^best ones. | CAVE() | moi@0 sad | cl | heartbeat ; sting@best
And at the very end of the shelf: ^"Kai. Me and June." | LAB("KAI", "me and June") | | LC | magic ; heartbeat ; sting@June
I took the jar. And I heard a ^voice. "Hello, June." | CAVE(*jar(0.36, -1.75, 0.94, 0.95)) | moi@0 shocked hold | up | tick@jar ; heartbeat@voice ; sting@Hello
''', '''
I didn't turn around. I ^ran. | STEP() | moi@0,-1.2 scared run | up | thud ; thud@ran
Up the stairs. Through the rain. The jar was ^warm in my hands. | rrue(*jar(0.34, 0.55, 0.94, 0.95))/NIGHT | moi@0,0 scared hold | up | rain ; thud@stairs ; heartbeat@warm
I knocked on Kai's window. And I opened it right in front of his ^face. | LIT(*jar(0.0, -1.1, 0.95, 1.2)) | kai@.45,-1.7 surprised r-20 ; moi@-.45,-1.7 determined r20 reach | two | thud@knocked ; pop@opened
The little light came out. It went around his head. ^Twice. | LIT(*orb(0.42, -1.4, 1.75, 0.16), *orb(-0.38, -1.6, 1.95, 0.1)) | kai@0,-1.7 amazed | cl 1.1 | magic ; chime@Twice
And it went into his ^eyes. | LIT(*orb(0.0, -1.2, 1.55, 0.08)) | kai@0,-1.7 amazed | cl .95 | magic ; flash@eyes
Kai ^blinked. | LIT() | kai@0,-1.7 surprised | cl .9 | tick
"June! Where have you ^been? I've been looking for you for three days!" | LIT() | kai@0,-1.7 happy * | cl | ding@June ; chime@looking
I ^cried. He cried, too. He didn't even know why. | LIT() | kai@.3,-1.7 cry hug r-30 ; moi@-.3,-1.7 cry hug r30 | two | hearts ; chime ; boing@why

I told him ^everything. The men. The cellar. The jars. | LIT() | moi@-.45 determined * r15 ; kai@.45 shocked r-15 | two | tick ; thud@men ; thud@cellar ; thud@jars
"We have to break them," said Kai. "^All of them." | LIT() | kai determined * | cl | sting@All
"There was something else," I said. "On the last ^shelf." | LIT() | moi worried * | cl | heartbeat
"One jar was ^empty. And it had my name on it." | LAB("JUNE", "", False) | | LC | sting ; heartbeat@name

I walked home in the ^dark. | WIN() | moi@-1.0,0 >0.8,0 worried walk | up | rain ; tick ; tick@dark
A grey man was standing in front of our ^door. | nrue(P("door", 0, -1.6, open=0.4)) | gp@.5,-0.8 sad r-140 ; maman@-.5,-1.3 smile r20 | at 0,1.6,-1.0 3.4 | rain ; sting@door
He had a jar in his hand. It was already ^blue. | nrue(*jar(0.46, 0.62, 1.02, 1.05)) | gp@0,0 sad hold | up .95 | rain ; magic ; heartbeat@blue
"Good evening, ma'am," he said. "We're here for your ^daughter." | nrue() | gp@0 sad * | cl | heartbeat ; sting@daughter
Mom looked at me. I was right there. In my yellow ^sweater. All wet. | rrue()/NIGHT | moi@0 scared | up | rain ; heartbeat ; heartbeat@wet
And she smiled, very ^politely. | nrue(P("door", 0, -1.4, open=0.8)) | maman@0,-0.8 smile | cl | tick ; heartbeat@politely
"My daughter? I'm so sorry. I don't have ^any children." | nrue(P("door", 0, -1.4, open=0.8)) | maman@0,-0.8 smile * | cl .9 | heartbeat@sorry ; sting@children ; thud@children
''', '''
She closed the ^door. | nrue(P("door", 0, -1.4)) | moi@0,-0.2 r180 sad | up | thud@door ; rain
I didn't scream. I didn't run. I just looked at the ^grey man. | rrue()/NIGHT | moi@0 cry | cl | rain ; heartbeat@run ; heartbeat@grey
He couldn't look at ^me. | nrue() | gp@0 sad r35 | cl | rain ; heartbeat
"I'm sorry, kid," he said. And his voice was ^shaking. | = | gp@0 sad r35 * | cl .9 | rain ; heartbeat@shaking
He took me to the cellar. That's exactly what I ^wanted. | STEP(P("candle", -1.5, -2.6), P("candle", 1.5, -2.6)) | gp@.45,-1.8 sad y.24 ; moi@-.4,-1.4 smug | at 0,1.5,-1.8 4.0 | thud ; ding@wanted

The mayor was sitting in a big chair. With a jar in his ^lap. | CAVE(P("throne" if False else "chair", 0, -2.7), *jar(0.0, -1.9, 0.72, 1.0)) | maire@0,-2.5 y.05 smile sit | full .85 | creak ; magic@jar
He was watching it. Like a little ^television. | CAVE(*orb(0, -1.9, 1.1, 0.2)) | maire@0,-2.5 sad sit | cl | magic ; heartbeat
"It's a ^birthday," he said. "Not mine. I don't have any." | CAVE() | maire@0 sad * | cl | chime@birthday ; heartbeat@mine
"You stole my ^mom!" | CAVE() | moi angry * | cl | sting@mom ; shake@mom
"I borrowed one memory. A very ^nice one. The day you were born." | CAVE(*jar(0.46, -1.75, 1.02, 1.0)) | maire@0 smile * hold | up .95 | magic ; heartbeat@born
"^Why?" | CAVE() | moi angry * | cl .9 | thud
"Because people who remember ask questions. And people who forget say ^thank you." | CAVE() | maire smile * | cl | tick@questions ; sting@thank
He opened the empty jar. The one with my ^name. | LAB("JUNE", "", False) | | LC | pop@opened ; heartbeat@name
"A child who remembers is dangerous. Don't worry. It doesn't ^hurt." | CAVE() | maire@0 evil * | cl .9 | heartbeat@dangerous ; sting@hurt
He held it over my ^head. | CAVE(*jar(0.0, -2.35, 1.95, 1.3, False)) | moi@0 scared | cl 1.6 | heartbeat ; heartbeat@head
^Nothing happened. | = | moi@0 smug | cl 1.5 | boing
He shook it. He tried again. ^Nothing. | CAVE() | maire@0 surprised | cl | tick@shook ; tick@again ; boing@Nothing
"That's impossible," he said. "Everybody ^forgets." | CAVE() | maire@0 angry * | cl | heartbeat ; thud@forgets
"Not me," I said. And then I shouted: ^"Now, Kai!" | CAVE() | moi@0 determined * | cl .9 | tick@me ; sting@Now ; shake@Now
''', '''
Kai was behind the last ^shelf. | CAVE() | kai@1.0,-3.6 determined | at 1.0,1.4,-3.7 2.6 | ding
And he pushed with ^everything he had. | CAVE() | kai@1.0,-3.4 r60 determined reach | at 1.2,1.4,-3.6 3.0 | creak ; thud@everything
One shelf ^fell. | dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=[B(0.2, -3.4, 0.1, 3.0, 0.5, 0.2, "#5a4030", rz=-35), B(0.7, -3.4, 0.1, 3.0, 0.5, 0.0, "#5a4030", rz=-35)] + sum([[B(0.1 + 0.5 * i, -3.4, 0.5, 0.07, 0.5, 0.7 + 0.45 * i, "#4a3426", rz=55)] + jar(-0.6 + 0.45 * i, -2.7, 0.3 * (i % 3), 0.9) for i in range(4)], [])) | | at 0.2,1.4,-3.2 4.4 | thud ; shake ; dust
Then two. Then ^all of them. | = | maire@-1.3,-3.0 shocked r30 | at -0.2,1.4,-3.0 4.4 | thud ; thud@two ; thud@all ; shake@all
Thousands of jars. On the ^floor. | dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=[B(-2.0 + 0.37 * i, -2.0 - 0.5 * (i * 5 % 4), 0.16, 0.05, 0.14, 0, "#cfe6f2", ry=i * 40) for i in range(12)] + sum([orb(-1.9 + 0.42 * i, -2.4 - 0.4 * (i * 3 % 4), 0.25 + 0.35 * (i * 5 % 5), 0.12) for i in range(10)], [])) | | at 0,0.9,-2.8 3.6 | thud ; magic@floor
And for one second, it was ^quiet. | = | moi@-.45,-2.0 surprised ; kai@.45,-2.0 surprised | two | heartbeat
Then the lights went ^up. | dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=sum([orb(-2.4 + 0.33 * i, -2.8 - 0.4 * (i * 3 % 4), 0.8 + 0.42 * (i * 5 % 7), 0.14) for i in range(16)], [])) | moi@-.45,-2.0 amazed r15 ; kai@.45,-2.0 amazed r-15 | two 1.5 | magic ; chime@up

Up the stairs. Out the windows. Over the whole ^town. | nplace(*sum([orb(-3.6 + 0.48 * i, -3.0 - 0.6 * (i * 3 % 4), 1.8 + 0.5 * (i * 5 % 6), 0.18) for i in range(16)], [])) | | at 0,2.4,-3 7 | magic ; chime@windows ; chime@town
Like it was raining ^upside down. | = | | at 0,3.0,-3 6 | magic ; chime
Grandma Rose stopped. She put her hand on her ^mouth. | LIT(*orb(0.5, -1.4, 1.9, 0.14)) | mamie@0 surprised | cl | magic ; heartbeat@mouth
^"Biscuit!" And she took down all her little papers. One by one. | R("home", P("cupboard", 0, -4.0), *[B(-2.4 + 0.55 * i, -4.3, 0.34, 0.34, 0.02, 1.5 + 0.6 * (i * 7 % 3), ["#ffe060", "#ffb0c8", "#a8e8a0"][i % 3]) for i in (0, 4, 7)], bare=True, wall="#8aa8b8") | mamie happy * | up | ding@Biscuit ; hearts ; pop@One
The baker smelled his bread. And he started to ^cry. "I was seven," he said. "My dad was standing right there." | SHOP(*orb(0.5, -1.4, 1.9, 0.12)) | boulanger@0 cry h=bread | up .9 | magic ; heartbeat@cry ; chime@dad
Old Mr. Finch walked across the street. In the rain. With no ^umbrella. | rrue()/NIGHT | papi@-1.0,0 >0.6,0 happy walk | up | rain ; tick ; tick@umbrella
And he knocked on a door he hadn't knocked on in ^eleven years. | nrue(P("door", 0.7, -1.4, open=0.5)) | papi@-.3,-0.6 smile r40 ; mamie@.7,-0.9 surprised r-20 | two | thud@knocked ; hearts@eleven ; chime@eleven

And then, everybody remembered the same ^thing. At the same time. | nplace() | boulanger@-.9 surprised ; prof@0 surprised ; mamie@.9 surprised | two | heartbeat ; sting@thing
They all looked at the town ^hall. | nplace() | boulanger@-.9 angry ; prof@0 angry ; mamie@.9 angry | two .9 | thud@hall
^Nobody in this town had ever voted for that mayor. | nplace() | maire@0 scared | cl | sting ; boing@mayor
''', '''
But one little light didn't ^leave. | dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=orb(0, -2.4, 1.5, 0.22)) | | at 0,1.6,-2.4 2.6 | magic ; heartbeat
It was going around the grey man. The one with the shaking ^voice. | dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=orb(0.5, -2.1, 1.9, 0.16)) | gp@0,-2.4 sad | cl 1.15 | magic ; heartbeat@voice
He took off his ^hat. | = | papa@0,-2.4 sad | cl 1.1 | tick ; heartbeat@hat
And the light went into his ^eyes. | dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=orb(0.0, -1.95, 1.72, 0.08)) | papa@0,-2.4 amazed | cl | magic ; flash@eyes
He looked at me. For a very long ^time. | CAVE(full=False) | papa@0 shocked | cl .9 | heartbeat ; heartbeat@time
"You got so ^big," he said. | CAVE(full=False) | papa@0 cry * | cl .85 | heartbeat ; chime@big

My dad disappeared on a rainy day, when I was ^four. | rrue() | papa@0,-1.2 r180 walk | full | rain ; heartbeat@four
I asked everybody. Nobody knew who I was talking ^about. Not even Mom. | KI() | maman confused shrug | up | tick ; heartbeat@about ; thud@Mom
I was the only one who ^remembered him. | rrue() | moi@0 sad | cl | rain ; heartbeat
"They came for you," he said. "You were so little. I told them: take ^mine. Take everything. But never touch hers." | CAVE(full=False) | papa@0 sad * | cl | heartbeat@little ; heartbeat@mine ; sting@never
"I signed a ^paper." | paper(["TAKE MINE.", "NEVER HERS.", "signed: Dad"], c="#e8e0c8") | | at 0,1.45,-1 2.4 | tick ; heartbeat
That's why the jar was empty. That's why I ^never forget. | LAB("JUNE", "", False) | | LC | ding ; chime@never
^"Dad!" | CAVE(full=False) | moi@0 cry * | cl .9 | heartbeat ; chime
I hugged him so hard, his grey ^coat ripped. | CAVE(full=False) | papa@.2 happy hug r-30 ; moi@-.3 happy hug r30 | two | hearts ; creak@ripped ; boing@ripped

We ran home. All ^three of us. | rrue()/NIGHT | papa@0.0,-0.3 >1.4,-0.3 happy run ; moi@-1.1,0.2 >0.3,0.2 happy run ; kai@-2.0,-0.3 >-0.7,-0.3 happy run | at 0.2,1.4,0 4.4 | rain ; thud ; thud@three
Mom was standing in front of the door. In the rain. With no ^umbrella. | nrue(P("door", 0, -1.6, open=0.8)) | maman@0,-0.4 cry | up | rain ; heartbeat ; heartbeat@umbrella
"^June!" she shouted. "June! June! June!" | rrue()/NIGHT | maman@0 cry * reach | cl | rain ; chime@June ; heartbeat@shouted
She said it like she was scared to ^lose it again. | rrue()/NIGHT | maman@.25 cry hug r-30 ; moi@-.28 cry hug r30 | two | rain ; hearts ; heartbeat@lose
And then she saw who was standing ^behind me. | rrue()/NIGHT | papa@0 smile wave | up | rain ; heartbeat ; chime@behind
''', '''
But I couldn't ^sleep. I kept thinking about the mayor. Watching a birthday that wasn't his. | LIT() | moi@0,-2.7 y.55 worried lie | bed | heartbeat ; tick@birthday
So I went back. He was sitting on the floor. In the ^dark. | CAVE(full=False) | maire@0,-2.6 y-.35 sad sit | full .8 | creak ; heartbeat@dark
"Everybody has their memories back," he said. "And I still have ^nothing." | CAVE(full=False) | maire@0,-2.6 y-.35 sad sit * | cl | heartbeat ; heartbeat@nothing
There was one jar left. On the very top shelf. Full of ^dust. | CAVE(*jar(0, -3.6, 2.0, 1.2, c="#5aa0c8"), B(0, -3.6, 1.0, 0.08, 0.5, 1.92, "#5a4030"), full=False) | | at 0,2.0,-3.6 2.4 | tick ; dust@dust
I read the ^label. | LAB("ARTHUR", "my sister Lucy") | | LC | magic ; heartbeat
"Arthur," I said. "That's ^you, isn't it?" | CAVE(full=False) | moi@0 worried * | cl | heartbeat
He went ^white. "Don't open that one. Please." | CAVE(full=False) | maire@0,-2.6 y-.35 scared sit * | cl .9 | sting@white ; heartbeat@Please
"It was the very first one. It hurt too ^much. So I put it in a jar." | CAVE(full=False) | maire@0,-2.6 y-.35 sad sit * | cl | heartbeat@hurt ; click@jar
"And then I thought: maybe ^nobody should ever have to hurt." | = | maire@0,-2.6 y-.35 sad sit * | cl .85 | heartbeat

I sat down next to him. And I gave him the ^jar. | CAVE(*jar(0.0, -1.9, 0.3, 1.0), full=False) | maire@.45,-2.5 y-.35 sad sit r-20 ; moi@-.45,-2.3 y-.35 smile sit r20 | at 0,0.95,-2.4 3.0 | tick ; magic@jar
"It's going to hurt," I said. "But she's ^in there." | CAVE(full=False) | moi@0 sad * | cl | heartbeat ; chime@in
He waited a long time. And then, he ^opened it. | CAVE(*orb(0, -2.0, 0.72, 0.18), full=False) | maire@0,-2.6 y-.35 scared sit | up .95 | heartbeat ; pop@opened ; magic@opened
A little girl. Pink dress. Jumping in a ^puddle. | rrue(B(0, 0, 1.6, 0.03, 1.2, 0, "#8ac8f0")) | lucy@0,0 laugh jump | full | rain ; chime ; boing@puddle
"Come on, Arthur! It's only ^rain!" | rrue(B(0, 0, 1.6, 0.03, 1.2, 0, "#8ac8f0")) | mj@.6,-0.1 laugh jump ; lucy@-.4,0.1 laugh dance | two | rain ; chime@Arthur ; boing@rain
The mayor cried for an ^hour. And then he laughed. And then he did both. | CAVE(full=False) | maire@0,-2.6 y-.35 cry sit | cl | heartbeat@hour ; chime@laughed ; boing@both

He's not the mayor anymore. He sells ^umbrellas. Nobody buys them. | rrue(P("stall", 0, -2.2), *umb(-1.4, -0.9, "#d83a3a"), *umb(1.5, -0.9, "#3a6ad8")) | maire@0,-0.6 happy wave | up 1.15 | rain ; ding@umbrellas ; boing@buys
Because now, when it rains, everybody goes ^outside. And we jump. | rplace(B(0, 0.2, 3.4, 0.03, 1.6, 0, "#8ac8f0")) | kai@-.9 laugh jump ; boulanger@0,-0.4 laugh dance ; moi@.9 laugh jump | two | rain ; chime@outside ; boing@jump

But last night, in my closet, behind my old ^shoes, I found something. | NOIR(B(0, -3.6, 1.6, 2.6, 0.7, 0, "#4a2f1c"), B(0, -3.22, 1.3, 2.3, 0.02, 0.12, "#120c0a"), *jar(0.0, -3.0, 0.02, 1.0)) | moi@-1.0,-2.6 r130 worried | at -0.2,1.0,-3.0 3.4 | creak@closet ; heartbeat@something
A jar. ^Full. | NOIR(*jar(0.36, -1.35, 0.94, 0.95)) | moi@0,-1.9 shocked hold | up | magic ; sting@Full
And on the label, in my own ^handwriting: | LAB("DON'T OPEN.", "love, June") | | LC | heartbeat ; sting@handwriting
"Don't open. Love, ^June." | = | | at 0,1.3,-1.4 1.6 | heartbeat ; heartbeat@open ; sting@June
So I did forget something. Just once. And I ^chose to. | NOIR(*jar(0.36, -1.35, 0.94, 0.95)) | moi@0,-1.9 scared hold | cl 1.2 | heartbeat ; sting@chose
Subscribe. And tell me. Would ^you open it? | NOIR(*jar(0.0, -1.2, 0.5, 1.5)) | moi@0,-1.9 worried | up .8 | magic ; heartbeat@you ; "WOULD YOU OPEN IT?"@Would
''']
run = chapters("rain", CH, "In this town, the rain makes you forget 🌧️ | Full Story")
