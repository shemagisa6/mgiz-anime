import sys, os, random, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
FR = "#e0141e"; OLD = "#8a5c60"
star({"skin": "#d8a074", "shirt": "#f4f0e4", "shirt_detail": "stripes", "shirt2": "#3a7a8a", "pants": "#7a5a3a", "shoes": "#3a5a8a", "hair": {"style": "messy", "color": "#3a2214"}}, ("#3a2214", "wavy", "#e0a84a"),
     dot={"skin": "#8a5634", "shirt": "#ffd23a", "shirt_detail": "star", "shirt2": "#ffffff", "pants": "#5a3a8a", "shoes": "#f4f4f4", "hair": {"style": "pigtails", "color": "#17100c"}, "kid": True},
     dad={"skin": "#d8a074", "shirt": "#8a8a7a", "shirt_detail": "buttons", "shirt2": "#5a5a50", "pants": "#4a4a44", "shoes": "#3a3a34", "hair": {"style": "messy", "color": "#3a2214"}, "beard": "#3a2214"},
     seam={"skin": "#e4dce4", "shirt": "#3a1420", "shirt_detail": "collar", "shirt2": "#8a2a3a", "pants": "#2a0e16", "shoes": "#1a0a10", "hair": {"style": "long", "color": "#d8d0dc"}, "eyes": "#2a0e16"},
     post={"skin": "#f0c8a0", "shirt": "#3a6ad0", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#22304a", "hair": {"style": "short", "color": "#5a3a22"}, "hat": {"type": "cap", "color": "#3a6ad0"}})
for k in ("moi", "lea", "boulanger", "mamie", "maire", "papi", "dot", "post", "prof"):
    if k in CAST: CAST[k] = dict(CAST[k], ring=FR)
CAST["maman"] = dict(CAST["maman"], ring=OLD); CAST["dad"] = dict(CAST["dad"], ring=OLD)
CAST["maman2"] = dict(CAST["maman"], ring=FR); CAST["dad2"] = dict(CAST["dad"], ring=FR, shirt="#4a9a6a", shirt2="#e8f4e0"); CAST["seam2"] = dict(CAST["seam"], ring=FR, shirt="#d0506a", shirt2="#ffe0e4", pants="#7a2a4a")
def L(x1, y1, x2, y2, z, t=0.035, c=FR):  # a thread between two points of the picture plane
    n = math.hypot(x2 - x1, y2 - y1); return dict(B((x1 + x2) / 2, z, n, t, t, (y1 + y2) / 2 - t / 2, c, rz=math.degrees(math.atan2(y2 - y1, x2 - x1))), glow=0.3)
def LX(x0, x1, z, y=0.02, c=FR): return B((x0 + x1) / 2, z, abs(x1 - x0), 0.035, 0.035, y, c, glow=0.3)
def LZ(z0, z1, x, y=0.02, c=FR): return B(x, (z0 + z1) / 2, 0.035, 0.035, abs(z1 - z0), y, c, glow=0.3)
def LY(x, z, y0, y1, c=FR): return B(x, z, 0.035, abs(y1 - y0), 0.035, min(y0, y1), c, glow=0.3)
def FT(z=0.0): return [LX(-7, 7, z)]                                # thread on the ground
WELL = lambda two=False: [P("well", 0, -2.6), *[q for x in ((-0.3, 0.3) if two else (0,)) for q in (LZ(-1.7, 6, x), LY(x, -1.68, 0.02, 0.95), LZ(-2.6, -1.68, x, 0.93))]]
def GAR(*p, **k): return champ(*WELL(), P("bush", -2.6, -3.6), P("bush", 2.8, -3.6, flowers="#f06aa0"), *p, **k)
def GARN(*p, **k): return champ(*WELL(), P("bush", -2.6, -3.6), P("bush", 2.8, -3.6), *p, night=True, **k)
def CAVE(*p, web=14, seed=3, **k):  # under the well: a cave with threads hanging everywhere
    r = random.Random(seed); o = []
    for i in range(web):
        x = r.uniform(-3.4, 3.4); o.append(LY(x, r.uniform(-4.0, -3.0), r.uniform(1.0, 2.4), 3.6, FR if r.random() < .4 else OLD))
    for i in range(web // 3): x = r.uniform(-3, 1); o.append(L(x, r.uniform(1.6, 3.2), x + r.uniform(1, 2.6), r.uniform(1.8, 3.4), -4.0, c=FR if r.random() < .5 else OLD))
    return dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=o + list(p), **k)
def WHITE(*p): return CL(B(0, -1.1, 3.2, 2.2, 0.05, 0.3, "#e8e0d0"), *p)
def WRIST(*p, end=False, c=FR, skin="#d8a074", sleeve="#e0a84a"): return CL(B(-0.95, -1.0, 1.0, 0.5, 0.34, 1.1, sleeve), B(0, -1.0, 1.1, 0.4, 0.28, 1.15, skin), B(0.72, -1.0, 0.44, 0.5, 0.26, 1.1, skin), *[B(1.06, -1.0, 0.32, 0.1, 0.22, 1.12 + 0.12 * i, skin) for i in range(4)], B(0.2, -1.0, 0.14, 0.44, 0.33, 1.13, c), *([L(0.2, 1.14, 0.12, 0.82, -0.8, .05, c)] if end else [L(0.2, 1.14, 0.0, 0.2, -0.8, .05, c)]), *p)
SCI = lambda x, y, z=-0.8: [dict(B(x, z, 0.9, 0.09, 0.05, y, "#d8dce4"), rz=22), dict(B(x, z + 0.03, 0.9, 0.09, 0.05, y, "#b8bcc8"), rz=-22), dict(B(x - 0.5, z, 0.22, 0.22, 0.05, y - 0.26, "#e87a2a")), dict(B(x - 0.5, z, 0.22, 0.22, 0.05, y + 0.14, "#e87a2a"))]
CHAIR3 = lambda: [B(x, -1.8, 0.4, 0.03, 0.34, 0.94, "#ffffff") for x in (-0.65, 0, 0.65)]
LOOKS = {"CAVE": "INDOOR_COOL", "WRIST": "INDOOR_WARM", "WHITE": "INDOOR_WARM", "GAR": "DAY_SUN", "GARN": "NIGHT"}
ZS = {"CAVE": -2.0, "GAR": -1.0, "GARN": -1.0}
CH = ['''
In this town, everybody has a red thread tied to their ^wrist. | rue(*FT(-0.6)) | boulanger@-1.0 happy wave ; moi@0 smile wave ; prof@1.0 smile wave | two | hook "DON'T PULL" ; tick ; sting@wrist
At the other end, there's the person who matters ^most. | WRIST() | | at 0,1.2,-1 2.9 | heartbeat ; chime@most
You follow it. Over the hills, through the snow. And one day, you find ^them. | champ(*FT(-0.4)) | post@-1.6 >1.6,0 happy walk | at 0,1.4,0 4.8 | tick@hills ; chime@them ; hearts@them
The baker's thread goes to Grandma ^Rose. | SHOP(LX(-0.4, 0.4, -1.5, 0.9)) | boulanger@-.7 love ; mamie@.7 embarrassed | two | chime ; hearts@Rose
The mailman's goes to a lady in ^Canada. He walks a lot. | rue(*FT(-0.4)) | post@0 sleepy walk | up | tick ; boing@Canada
And the mayor's goes out the door, around the ^block... | place(*FT(-0.4)) | maire@-1.2 >1.2,0 proud walk | at 0,1.4,0 4.8 | tick ; tick@block
...and back to his own ^wrist. | place() | maire embarrassed * | up | boing@wrist
There are only two rules. Never ^cut it. | WRIST(*SCI(-0.05, 0.6)) | | at 0,1.15,-1 2.9 | heartbeat@rules ; click@cut ; sting@cut
And never, ever ^pull. | WRIST() | | at 0.1,1.2,-1 2.0 | thud@pull ; shake@pull

I'm Remy. And my thread is ^weird. | rue(*FT(-0.4)) | moi@0 embarrassed * | up | tick@Remy ; boing@weird
Everybody's thread goes ^somewhere. To a house. To another town. | rue(*FT(-0.4)) | dot@.5 smile ; moi@-.5 worried | two | tick@house ; tick@town
Mine goes across the garden. Through the ^flowers. | GAR(P("bush", 1.7, -1.5, flowers="#ffd24a")) | moi@-.9,-0.6 confused r60 point | at 0,1.3,-1.4 4.6 | tick ; tick@flowers
And it goes down the ^old well. | GAR() | | at 0,1.0,-2.4 3.2 | heartbeat ; sting@old
The well's been dry for a hundred ^years. | GAR() | papi@0,-0.8 worried headshake | up | thud@dry ; heartbeat@years
"Maybe it's a really nice ^frog," says my friend Dot. | GAR() | dot@0,-0.8 happy shrug | up | boing@frog
I laughed. But that night, I couldn't stop ^thinking about it. | LIT(LX(-6, 0.4, -1.4)) | moi@0,-2.4 y.42 worried sit | up | heartbeat@thinking
So I went out to the well. I leaned over. And I said: "^Hello?" | GARN() | moi@0,-1.5 r180 worried bow | full | creak@well ; heartbeat ; sting@Hello
Nobody ^answered. | GARN() | moi@0,-0.8 sad | cl | heartbeat@answered
But on my wrist, the thread moved. ^One little tug. | WRIST() | | at 0.15,1.2,-1 1.9 | tick ; sting@One ; shake@One
Somebody was at the other ^end. | GARN() | moi@0,-0.8 shocked | cl .9 | heartbeat ; sting@end
''', '''
I ran back to my ^room. I didn't sleep. | LIT() | moi@0,-2.4 y.42 scared sit | up | thud@room ; heartbeat
At breakfast, I asked my mom. "Where does ^your thread go?" | KI(*CHAIR3()) | moi@-.6 worried * r15 ; maman@.6 surprised r-15 | two | tick ; heartbeat@your
She always wears long ^sleeves. I'd never noticed. | KI() | maman worried | up | tick ; sting@sleeves
"Nowhere," she said. And she showed ^me. | WRIST(end=True, c=OLD) | | at 0,1.2,-1 2.9 | heartbeat ; sting@me
It was ^cut. Just a little end. All faded. | WRIST(end=True, c=OLD) | | at 0.15,1.05,-1 1.9 | click@cut ; heartbeat@faded
"Who ^was it?" I asked. | KI() | moi shocked * | cl | heartbeat
"That's the thing," she said. "I don't ^remember." | KI() | maman sad * | cl | heartbeat ; sting@remember
"That's what happens when you cut it. It takes the ^whole person." | KI() | maman cry * | cl .9 | click@cut ; sting@whole
I looked at the table. There are two of us. She always puts out ^three plates. | KI(*CHAIR3()) | | at 0,1.0,-1.8 2.6 | tick@table ; heartbeat ; sting@three
Every day. She doesn't know ^why. | KI(*CHAIR3()) | maman confused bow | up | heartbeat@why

That night, Dot came with a ^flashlight. And a sandwich. For the frog. | GARN(glow(0.42, -0.4, 0.12, 0.12, 0.3, 0.95, "#fff0a0", 1.5)) | dot@0,-0.8 happy | up | click@flashlight ; boing@frog
We made up a ^code. "One tug for yes. Two for no." | GARN() | moi@-.5,-0.8 determined * ; dot@.5,-0.8 determined | two | ding@code ; tick@One ; tick@Two
"Are you a ^person?" | GARN() | moi@0,-1.5 r180 worried bow | full | heartbeat@person
Tug. ^Yes. | WRIST() | | at 0.15,1.2,-1 1.9 | tick ; ding@Yes
"Are you ^okay?" | GARN() | dot@0,-0.8 worried * | cl | heartbeat
Tug. Tug. ^No. | WRIST() | | at 0.15,1.2,-1 1.8 | tick ; tick ; sting@No
"Do you want us to come ^down?" | GARN() | moi@0,-0.8 scared * | cl | heartbeat@down
Tug, tug. Tug, tug. Tug, ^tug! | WRIST() | | at 0.15,1.2,-1 1.6 | tick ; tick ; tick ; shake@tug
"No, no, no," whispered ^Dot. "He's saying no." | GARN() | dot@0,-0.8 scared * | cl .9 | heartbeat ; sting@no
And then something ^else pulled. | GARN() | moi@0,-0.8 shocked | cl .85 | sting@else ; thud@pulled
Not a little ^tug. | GARN() | moi@0,-1.2 scared fall | full | thud@tug ; shake@tug
It dragged me across the ^grass. And over the edge. | GARN() | dot@0.7,-0.9 scared reach r200 | at 0,1.2,-2.2 4.2 | thud@dragged ; sting@edge ; dust@edge
''', '''
I fell for a long ^time. | VIDE(*[LY(x, -3.6, 0, 4) for x in (-1.1, 0.7, 1.5)])/DARK | moi@0,-2.0 y.7 scared fall | full | heartbeat ; heartbeat@time
You know when you miss a step in the dark? It was like that. But for a ^whole minute. | VIDE(*[LY(x, -3.6, 0, 4) for x in (-1.3, 0.9)])/DARK | moi@0,-2.0 y.9 scared | cl | heartbeat@step ; heartbeat ; sting@whole
I didn't hit the ^bottom. I landed on something soft. | CAVE(B(0, -2.0, 2.4, 0.5, 1.6, 0, FR), B(0.3, -1.9, 1.5, 0.3, 1.2, 0.5, "#b8121a")) | moi@0,-2.0 y.6 surprised sit | full | thud@bottom ; boing@soft
It was ^thread. A mountain of red thread. | CAVE(B(0, -2.6, 3.4, 0.7, 1.6, 0, FR), B(-0.2, -2.6, 2.2, 0.6, 1.3, 0.7, "#b8121a"), B(0.1, -2.6, 1.1, 0.5, 0.9, 1.3, FR)) | | at 0,1.0,-2.6 4.4 | tick ; sting@mountain
"I'm coming!" yelled a voice. And Dot landed on my ^head. | CAVE(B(0, -2.0, 2.4, 0.4, 1.6, 0, FR)) | moi@-.4,-2.0 y.4 bored sit ; dot@.4,-2.0 y.4 happy sit | two 1.1 | thud@Dot ; boing@head
She still had the ^sandwich. | CAVE() | dot@0 proud * hold_up h=bread | up | ding@sandwich
"You ^jumped?" I said. "On purpose?" | CAVE() | moi@0 shocked * | cl | boing@jumped
"You didn't answer when I called," she said. "I didn't like ^that." | CAVE() | dot@0 worried * | cl | heartbeat@answer ; hearts@that
There were threads ^everywhere. Hanging from the ceiling. Like rain that stopped. | CAVE(web=26) | | at 0,1.7,-3.4 4.8 | tick ; magic@Hanging ; heartbeat@stopped
And they were all ^cut. | CAVE(web=26, seed=8) | | at 0,1.7,-3.4 3.4 | click@cut ; sting@cut
I touched one. And for one second, I heard somebody ^laugh. A little girl. A long time ago. | CAVE(LY(0.45, -1.7, 1.0, 3.6)) | moi@0,-1.9 amazed reach | up | magic@touched ; chime@laugh ; heartbeat@ago
"Every one of those is a person ^somebody forgot," I said. | CAVE() | moi@0 sad * | cl | heartbeat@person ; sting@somebody
Dot stopped ^smiling. | CAVE() | dot@0 scared | cl | heartbeat@smiling
We followed my thread. It wasn't ^cut. It went straight into the dark. | CAVE(LZ(-4, 1, 0), LX(-0.3, 0.3, -4)) | moi@-.5,-1.6 r180 worried walk ; dot@.5,-1.6 r180 worried walk | two 1.2 | tick ; heartbeat@cut ; heartbeat@dark
And then we heard ^it. | CAVE() | moi@-.45 scared ; dot@.45 scared | two | heartbeat@it
Click. Click. ^Click. | VIDE()/DARK | | at 0,1.4,-3 3 | click ; click ; click
You know that sound. Everybody knows that ^sound. | CAVE() | dot@0 scared | cl | heartbeat ; click@sound
^Scissors. | CAVE(*SCI(0, 1.4, -2.0)) | | at 0,1.4,-2 2.4 | click@Scissors ; sting
"^Hide," said somebody. | CAVE() | moi@0 shocked | cl | sting@Hide
A hand came out of the wall of thread, and pulled us ^in. | CAVE(*[LY(-1.4 + 0.09 * i, -1.7, 0, 3.4, FR if i % 3 else "#a8121a") for i in range(32)]) | | at 0,1.4,-1.8 3.4 | thud@hand ; thud@in ; shake@in
''', '''
It was a ^man. With a long beard, and a very old shirt. | CAVE() | dad@0 worried think | up | heartbeat@man ; tick@beard
"I said ^no," he whispered. "Two tugs. Two! That's no!" | CAVE() | dad@0 angry * | cl | tick@Two ; boing@Two
I looked at my wrist. I looked at ^his. | WRIST(LX(-1.6, 0.2, -0.7, 0.9)) | | at 0,1.2,-1 2.9 | heartbeat ; heartbeat@his
My thread stopped ^there. | CAVE(LX(-0.45, 0.45, -1.8, 0.8)) | moi@-.6 shocked r30 ; dad@.6 confused r-30 | two | chime ; sting@there
"It's you," I said. "You're the person who matters ^most." | CAVE() | moi@0 amazed * | cl | heartbeat ; chime@most
"That's nice," said the man. "Who ^are you?" | CAVE() | dad@0 confused * | cl | boing@are
"I'm Remy. Who are ^you?" | CAVE() | moi@0 confused * | cl | tick
He opened his mouth. And then he ^closed it. | CAVE() | dad@0 sad | cl .9 | heartbeat ; sting@closed
"I had a name," he said. "I'm pretty ^sure." | CAVE() | dad@0 sad * shrug | up | heartbeat@name ; heartbeat@sure

On his other wrist, there was another thread. An old one. ^Cut. | WRIST(end=True, c=OLD, skin="#d8a074", sleeve="#8a8a7a") | | at 0.1,1.1,-1 2.2 | tick ; click@Cut ; sting
All ^faded. | WRIST(end=True, c=OLD, skin="#d8a074", sleeve="#8a8a7a") | | at 0.15,1.0,-1 1.6 | heartbeat@faded
I'd seen that color before. At ^breakfast. | CAVE() | moi@0 shocked | cl .9 | heartbeat ; sting@breakfast
"Did somebody cut it?" asked ^Dot. | CAVE() | dot@0 worried * | cl | tick
"^I did," said the man. "I remember that. I don't remember why." | CAVE() | dad@0 sad * | cl | sting@I ; heartbeat@why
"^She was pulling on it. She wanted whoever was at the other end." | CAVE() | dad@0 scared * | cl .9 | sting@She ; thud@pulling
"And I thought: not ^them. So I cut it." | CAVE() | dad@0 determined * | up | heartbeat@them ; click@cut
That's why Mom forgot him. He did it to ^save us. | CAVE() | moi@0 cry | cl | heartbeat@forgot ; hearts@save
"Who's... ^she?" said Dot. | CAVE() | dot@0 scared * | cl | heartbeat
Click. Click. ^Click. | CAVE(web=26) | | at 0,1.7,-3.4 3.0 | click ; click ; click
The man blew out the ^light. | VIDE()/DARK | | at 0,1.4,-3 3 | sting@light ; heartbeat
''', '''
They call her the ^Seamstress. | CAVE(web=26) | seam@0,-2.4 neutral | full | thud@Seamstress ; sting
She's older than the town. Older than the ^well. | CAVE(web=26) | seam@0,-2.4 neutral | up | heartbeat ; heartbeat@well
Nobody ever sees her. But if you've ever walked into a room, and you didn't know ^why... | LIT() | papi@0,-1.8 confused look_around | up | tick ; heartbeat@why
...she'd just cut ^something. | CAVE(*SCI(0.0, 1.4, -1.6)) | | at 0,1.4,-1.6 2.2 | click@cut ; sting@something
She pulls on threads. And when somebody ^falls, she cuts. | CAVE(*SCI(0.0, 1.4, -1.6)) | | at 0,1.4,-1.6 2.6 | thud@pulls ; click@cuts
"And then what?" whispered ^Dot. "She eats them?" | CAVE() | dot@0 scared * | cl | heartbeat ; boing@eats
"No," said the man. "She ^knits." | CAVE() | dad@0 worried * | cl | boing@knits
And we saw ^it. | CAVE() | moi@-.45 amazed ; dot@.45 amazed | two | heartbeat@it
It was a blanket. It was as big as a ^field. | CAVE(B(0, -3.2, 7, 2.2, 0.2, 0, FR), *[B(-3 + 0.75 * i, -3.05, 0.3, 2.0, 0.05, 0.1, "#b8121a" if i % 2 else OLD) for i in range(9)]) | | at 0,1.3,-3 4.6 | magic ; sting@field
Every line was somebody's ^most important person. | CAVE(B(0, -3.2, 7, 2.2, 0.2, 0, FR), *[LX(-3.4, 3.4, -3.05, 0.1 + 0.16 * i, "#ff6a70" if i % 2 else "#8a0e14") for i in range(13)]) | | at 0,1.2,-3 2.6 | heartbeat ; chime@most
A grandma. A best friend. A dog named ^Biscuit. | CAVE(B(0, -3.2, 7, 2.2, 0.2, 0, FR), *[LX(-3.4, 3.4, -3.05, 0.1 + 0.16 * i, "#ff6a70" if i % 2 else "#8a0e14") for i in range(13)], *cat(0, -2.6, 0.3, 1.2)) | | at 0,1.0,-2.8 3.0 | heartbeat ; heartbeat@friend ; chime@Biscuit
"Come out," said a voice. "I can feel you. You're ^tickling." | CAVE(web=26) | seam@0,-2.4 smile * | cl | sting ; heartbeat ; boing@tickling
She was holding my ^thread. | CAVE(LX(-3, 0.2, -1.9, 1.0)) | seam@0,-2.2 smile hold | up | thud@holding ; sting@thread
"This one's ^fresh," she said. "I love the fresh ones. They're so warm." | CAVE() | seam@0,-2.2 love * | cl | heartbeat ; magic@warm
She opened her ^scissors. | CAVE(*SCI(0, 1.3, -1.6), LX(-3, 3, -1.6, 1.35)) | | at 0,1.4,-1.6 2.4 | creak@opened ; sting@scissors
"No!" said the man. "Take ^mine!" | CAVE() | dad@0 scared * reach | up | sting@No ; heartbeat@mine
"I already have yours," said the ^Seamstress. "It's the left sleeve." | CAVE() | seam@0,-2.2 bored * shrug | cl | tick ; boing@sleeve
"Say goodbye, little boy. In one second, you won't know what you ^lost." | CAVE() | seam@0,-2.2 smile * | cl .9 | heartbeat@goodbye ; sting@lost
I closed my ^eyes. | CAVE() | moi@0 scared | cl .9 | heartbeat@eyes
And then Dot ^yelled: | CAVE() | dot@0 angry * | cl | thud@yelled
"Where's ^YOURS?" | CAVE() | dot@0 determined * point | up | sting@YOURS ; shake@YOURS
''', '''
The Seamstress ^stopped. | CAVE() | seam@0,-2.2 surprised | cl | click ; heartbeat@stopped
"You've got everybody's thread," said ^Dot. "Where's yours?" | CAVE() | dot@0 determined * | cl | heartbeat@everybody's ; sting@yours
She looked at her wrist. It was ^empty. | CL(B(-0.95, -1.0, 1.0, 0.5, 0.34, 1.1, "#3a1420"), B(0, -1.0, 1.1, 0.4, 0.28, 1.15, "#e4dce4"), B(0.72, -1.0, 0.44, 0.5, 0.26, 1.1, "#e4dce4"), *[B(1.06, -1.0, 0.32, 0.1, 0.22, 1.12 + 0.12 * i, "#e4dce4") for i in range(4)]) | | at 0,1.2,-1 2.8 | tick ; heartbeat@empty
"I never had one," she said. "I waited. I waited for a ^thousand years." | CAVE() | seam@0,-2.2 sad * | cl | heartbeat@never ; heartbeat@thousand
"Everybody up there was tied to somebody. And I was just... ^cold." | CAVE() | seam@0,-2.2 sad * hug | up | heartbeat ; sting@cold
"So I made a ^blanket." | CAVE(B(0, -3.4, 7, 2.2, 0.2, 0, FR), *[B(-3 + 0.75 * i, -3.25, 0.3, 2.0, 0.05, 0.1, "#b8121a" if i % 2 else OLD) for i in range(9)]) | seam@0,-2.4 cry | full | heartbeat@blanket
Nobody said ^anything. | CAVE() | moi@-.45 sad ; dot@.45 sad | two | heartbeat
Then Dot ate a bit of her ^sandwich. She does that when she's thinking. | CAVE() | dot@0 confused eat h=bread | up | tick ; boing@sandwich
"My thread," she said, "goes to ^Remy." | CAVE(LX(-3, 0, -1.8, 0.8)) | dot@0 embarrassed * | cl | chime ; hearts@Remy
What? | CAVE() | moi@0 shocked | cl | boing ; heartbeat
"And his goes to that guy with the ^beard. It's okay. I've known for years." | CAVE() | dot@0 sad * shrug | up | tick ; boing@beard ; heartbeat@okay
"It doesn't mean I've got ^nobody. It just means nobody tied a knot." | CAVE() | dot@0 smile * | cl | heartbeat@nobody ; chime@knot
"You can't ^tie them," I said. "They just... come like that." | CAVE() | moi@0 confused * | cl | tick@tie
"Who ^says?" | CAVE() | dot@0 smug * | cl | sting@says
Everybody tells you never cut. Everybody tells you never pull. Nobody ever said ^never tie. | WRIST(L(0.0, 0.2, -0.4, 0.7, -0.8, .05), B(-0.02, -0.8, 0.16, 0.12, 0.08, 0.42, FR)) | | at 0,1.0,-1 2.9 | click@cut ; thud@pull ; ding@tie
She took a loose thread off the ^ground. | CAVE(LX(-0.7, 0.7, -1.4)) | dot@0 determined bow | full .95 | tick@ground ; magic
She walked up to the scariest person in the ^world. | CAVE() | dot@-.6 determined r40 ; seam@.6 surprised r-30 | two | heartbeat ; heartbeat@world
The scissors were ^this close to her nose. | CAVE(*SCI(-0.1, 1.45, -1.0)) | dot@0.35,-1.9 worried | cl 1.2 | click@scissors ; heartbeat@this
Dot didn't ^blink. | CAVE() | dot@0 determined | cl .85 | heartbeat@blink
And she tied a ^bow. | CAVE(LX(-0.35, 0.35, -1.9, 0.9)) | dot@-.5 happy r40 ; seam@.55 shocked r-30 | two | ding@bow ; chime ; sparkles@bow
''', '''
The Seamstress looked at the knot for a ^long time. | CAVE() | seam2@0,-2.2 amazed | cl | heartbeat ; heartbeat@long
"It's ^warm," she said. | CAVE() | seam2@0,-2.2 cry * | cl .9 | chime@warm ; hearts@warm
Then the whole cave started to ^shake. | CAVE(web=26) | moi@-.45 scared ; dot@.45 scared | two | thud ; thud@shake ; shake@shake
The blanket was coming ^apart. | CAVE(B(0.6, -3.4, 5, 1.6, 0.2, 0, FR), *[L(-3 + i * 0.8, 0.6 + 0.2 * (i % 3), -2.2 + i * 0.8, 2.6 - 0.3 * (i % 2), -3.0) for i in range(8)]) | | at 0,1.4,-3 4.4 | creak ; magic@apart ; sparkles@apart
Thousands of threads. All going ^home. | CAVE(*[LY(-3.2 + 0.32 * i, -2.8 - 0.1 * (i % 5), 0.2 * (i % 4), 3.6) for i in range(21)], web=0) | | at 0,1.7,-3 4.4 | magic ; chime@home
In Canada, a lady remembered her ^brother. In our street, a man remembered a song. | rue(*FT(-0.4)) | papi@0 cry hold_up | up | chime@brother ; chime@song ; hearts@song
"The well's falling in!" yelled the ^man. "Go! Go!" | CAVE() | dad@0 scared * wave | up | thud@falling ; sting@Go ; dust@falling
"Are you ^coming?" I asked the Seamstress. | CAVE(web=26) | moi@-.6 worried * r30 ; seam2@.6 sad r-30 | two | heartbeat@coming
She smiled. "You're tied to me now," she said. "I'll ^find the way." | CAVE() | seam2@0,-2.2 smile * | cl | chime@tied ; hearts@find
We ran. We grabbed the ^rope. And it broke. | CAVE() | moi@-1.6,-1.8 >1.6,-1.8 scared run | at 0,1.2,-1.8 4.4 | thud ; thud@rope ; creak@broke
Forty feet of wall. No ^rope. | CAVE(B(0, -3.8, 2.0, 5, 0.3, 0, "#3a3a4a"), web=4) | moi@-.45 scared ; dot@.45 scared | two | heartbeat ; sting@rope
Dot looked at her ^wrist. | WRIST(skin="#8a5634", sleeve="#ffd23a") | | at 0.1,1.2,-1 2.2 | tick ; ding@wrist
"Remy," she said. "What's the ^second rule?" | CAVE() | dot@0 smug * | cl | chime ; heartbeat@second
"Never ^pull." | CAVE() | moi@0 confused * | cl | thud@pull
"^PULL!" | CAVE(LY(-0.3, -1.6, 0, 3.6), LY(0.3, -1.7, 0, 3.6)) | moi@-.5 angry reach ; dot@.5 angry reach | two | thud@PULL ; shake@PULL ; "PULL!"@PULL
Up in the town, the baker felt a ^tug. | SHOP(LX(-3, 0, -1.6, 0.8)) | boulanger surprised | up | tick@tug ; boing@tug
Grandma Rose felt a tug. The mailman felt a ^tug. | rue(*FT(-0.4)) | mamie@-.55 surprised ; post@.55 surprised | two | tick ; tick@mailman ; boing
Every thread in town is tied to another. And they all go through that ^well. | GARN(*[L(x, 0.05, 0, 1.0, -2.0) for x in (-3, -2, -1, 1, 2, 3)]) | | at 0,1.2,-2.2 4.4 | heartbeat ; magic@another ; sting@well
So they came. In their ^pajamas. And they all pulled. | GARN(LX(-3, 3, -0.4, 0.95)) | boulanger@-1.1 angry reach r40 ; mamie@0 angry reach r40 ; maire@1.1 angry reach r40 | two 1.05 | thud ; boing@pajamas ; thud@pulled ; shake@pulled
The baker. The mailman. The mayor. Even the ^dog. | GARN(LX(-3, 3, -0.4, 0.95), *cat(0.95, -0.5, 0, 1.0, "#a87a4a", "#f4ecd8")) | post@-.6,-0.8 angry reach r40 ; prof@.2,-0.8 angry reach r40 | two 1.1 | tick ; tick@mailman ; tick@mayor ; boing@dog
Heave! ^Heave! | GARN(LX(-3, 3, -0.4, 0.95)) | maire@0,-0.8 angry reach | cl 1.2 | thud ; thud@Heave ; shake@Heave
One by one, we came out of the ^dark. | GARN() | dot@-.8,-0.9 happy cheer ; moi@0,-0.9 happy cheer ; dad@.9,-0.9 amazed | two 1.05 | chime ; pop ; confetti@dark
And Mom was standing by the ^well. In her long sleeves. | GARN() | maman@0,-0.8 worried | up | heartbeat@Mom ; heartbeat@well
''', '''
She looked at the man. He looked at ^her. | GARN() | maman@-.6,-0.8 confused r25 ; dad@.6,-0.8 confused r-25 | two | heartbeat ; heartbeat@her
"Hello," he said. "Do I ^know you?" | GARN() | dad@0,-0.8 worried * | cl | heartbeat ; sting@know
"I don't ^think so," said Mom. | GARN() | maman@0,-0.8 sad * | cl | heartbeat@think
It was the worst thing I've ever ^heard. | GARN() | moi@0,-0.8 cry | cl | heartbeat ; sting@heard
So I took his little end. I took her little ^end. They were the same color. | WHITE(L(-1.4, 1.5, -0.12, 1.42, -0.98, .06, OLD), L(0.12, 1.42, 1.4, 1.5, -0.98, .06, OLD)) | | at 0,1.4,-1 2.8 | tick ; tick@end ; heartbeat@color
And I made a ^knot. A really ugly one. | WHITE(L(-1.4, 1.5, 0, 1.42, -0.98, .06), L(0, 1.42, 1.4, 1.5, -0.98, .06), B(0, -0.92, 0.2, 0.16, 0.1, 1.34, FR), dict(B(-0.14, -0.9, 0.22, 0.07, 0.06, 1.46, FR), rz=-35), dict(B(0.14, -0.9, 0.22, 0.07, 0.06, 1.46, FR), rz=35)) | | at 0,1.4,-1 2.2 | click@knot ; boing@ugly
The thread turned ^red. | WRIST(glow(0.2, -0.78, 0.2, 0.5, 0.05, 1.1, "#ff5a60", 1.5)) | | at 0.15,1.2,-1 2.0 | magic ; chime@red ; sparkles@red
Mom put her hand on her ^mouth. | GARN() | maman2@0,-0.8 cry | cl | heartbeat@mouth
"^Sam," she said. "You're late for dinner." | GARN() | maman2@0,-0.8 cry * | cl .9 | chime@Sam ; heartbeat ; hearts@dinner
"^Sam," said my dad. "That's it! That was my name!" | GARN() | dad2@0,-0.8 cry * | cl | ding@Sam ; hearts@name
That night, there were three plates on the table. And ^three of us. | KIN(*CHAIR3()) | maman2@-.9 happy ; moi@0 laugh ; dad2@.9 happy | two | chime ; hearts@three

In this town, we tie ^knots now. | rue(*FT(-0.4), LX(-1, 1, -0.2, 0.8)) | boulanger@-1.0 happy ; prof@0 happy ; post@1.0 happy | two | ding@knots ; chime
I've got twelve threads. The mailman has forty. He can't get out of his ^house. | rue(*[LX(-3, 3, 0.45, 0.5 + 0.16 * i) for i in range(7)]) | post@0 confused | up | tick ; boing@house
The mayor tied his to a ^dog. They're both very happy. | place(*cat(0.62, 0.3, 0, 1.0, "#a87a4a", "#f4ecd8"), LX(-0.3, 0.5, 0.5, 0.5)) | maire@-.3,0 love | full | boing@dog ; hearts@happy
And there's a new shop on our ^street. "Repairs. Sweaters. No scissors." | rue(B(0, -2.0, 3.4, 0.6, 0.12, 2.3, "#8a2a3a"), TXT("NO SCISSORS", 0, -1.9, 2.6, 2.6, 0.4, "#ffe0e4")) | seam2@0,-0.6 happy wave | at 0,1.6,-0.8 4.4 | bell ; chime@Repairs ; boing@scissors

But last night, I found a new thread on my ^wrist. | LIT() | moi@0,-2.4 y.42 confused sit | up | tick ; heartbeat@new
I didn't tie it. And it doesn't go down the ^well. | WRIST(LZ(-0.8, 3, 0.2, 1.15)) | | at 0.1,1.2,-1 2.4 | heartbeat ; sting@well
It goes ^that way. Right through your screen. | VIDE(LZ(-2.6, 3, 0.0, 1.05)) | moi@0,-2.4 worried point | up | sting@that ; heartbeat@screen
Somebody's at the other end. So write it in the comments. ^One for yes. Two for no. | VIDE(LZ(-2.6, 3, 0.0, 1.05)) | moi@0,-2.4 smile * | cl | tick@One ; tick@Two ; "1 = YES   2 = NO"@One
Are you ^there? | VIDE(LZ(-2.6, 3, 0.0, 1.05)) | moi@0,-2.4 worried * | cl .85 | heartbeat ; sting@there
''']
run = chapters("thread", CH, "In this town, a red thread leads to your person 🧵 | Full Story")
