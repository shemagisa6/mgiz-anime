import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#f2c8a4", "shirt": "#e86a9a", "shirt_detail": "stripes", "shirt2": "#5ad0d8", "pants": "#5a7ab8", "shoes": "#ffffff", "hair": {"style": "long", "color": "#d8a040"}, "hat": {"type": "headphones", "color": "#e8433a"}}, ("#5a3a22", "short", "#4a7a9a"))
RIL = {"skin": "#f2c8a4", "shirt": "#e86a9a", "shirt_detail": "stripes", "shirt2": "#5ad0d8", "pants": "#5a7ab8", "shoes": "#ffffff", "hair": {"style": "long", "color": "#d8a040"}, "scale": .95, "fscale": .95}
CAST["ril"] = dict(RIL, hat={"type": "headphones", "color": "#e8433a"}); CAST["rilb"] = RIL
CAST["theo"] = {"skin": "#e8b48a", "shirt": "#3a8a6a", "shirt_detail": "star", "shirt2": "#ffd23a", "pants": "#4a5a7a", "shoes": "#ffffff", "hair": {"style": "bowl", "color": "#2a1a12"}, "kid": True, "scale": .74, "fscale": .82}
CAST["anna"] = {"skin": "#e8b48a", "shirt": "#7a4a9a", "shirt_detail": "jacket", "shirt2": "#f0e8e0", "pants": "#2a2a3a", "shoes": "#1a1a22", "hair": {"style": "bob", "color": "#2a1a12"}}
CAST["ank"] = {"skin": "#e8b48a", "shirt": "#e8c23a", "shirt_detail": "heart", "shirt2": "#e8433a", "pants": "#e88aa8", "shoes": "#ffffff", "hair": {"style": "pigtails", "color": "#2a1a12"}, "kid": True, "scale": .72, "fscale": .82}
CAST["park"] = {"skin": "#d8a078", "shirt": "#3a4a6a", "shirt_detail": "tie", "shirt2": "#c8323a", "pants": "#2a2a3a", "shoes": "#14141c", "hair": {"style": "short", "color": "#1a1210"}}
CAST["old"] = {"skin": "#f0ccaa", "shirt": "#5a7a8a", "shirt_detail": "scarf", "shirt2": "#e86a9a", "dress": "#5a7a8a", "hair": {"style": "long", "color": "#d8d4cc"}, "glasses": True}
_wall = wall
def wall(c, *p, **k): k.setdefault("night", True); return _wall(c, *p, **k)
LST = lambda *l, red=(): CL(B(0, -1.0, 2.7, 2.2, 0.06, 0.45, "#fffbe8"), B(0, -0.96, 0.24, 0.24, 0.08, 2.52, "#e8433a"), *[TXT(t, 0.0, -0.95, 2.26 - 0.36 * i, 2.55, 0.31, "#c8202e" if i in red else "#22304a") for i, t in enumerate(l)])
SAL = lambda *p, **k: wall("#7a8a9a", B(0, -3.0, 2.9, 0.6, 1.0, 0, "#8a4a5a"), B(0, -3.4, 2.9, 1.3, 0.3, 0, "#7a3e4e"), B(-1.55, -3.0, 0.3, 0.85, 1.0, 0, "#7a3e4e"), B(1.55, -3.0, 0.3, 0.85, 1.0, 0, "#7a3e4e"), B(2.3, -3.2, 0.1, 1.6, 0.1, 0, "#3a3a44"), glow(2.3, -3.2, 0.5, 0.45, 0.5, 1.55, "#ffd890", 0.8), *p, **k)
PHO = lambda *p: CL(B(0, -1.2, 1.7, 0.1, 0.9, 0.75, "#8a5a34"), B(0, -1.2, 0.8, 0.22, 0.5, 0.85, "#c8323a"), B(0, -1.12, 1.0, 0.16, 0.2, 1.12, "#a82028"), B(-0.42, -1.12, 0.2, 0.26, 0.24, 1.0, "#a82028"), B(0.42, -1.12, 0.2, 0.26, 0.24, 1.0, "#a82028"), *[B(-0.14 + 0.14 * (i % 3), -0.94, 0.08, 0.05, 0.02, 0.89 + 0.06 * (i // 3), "#f4f0e8") for i in range(6)], *p)
CK = lambda h, *p: CL(B(0, -1.0, 1.9, 0.9, 0.2, 0.95, "#1a1a22"), TXT(h, 0, -0.88, 1.42, 1.8, 0.62, "#ff3a3a"), *p)
MIR = lambda *p, **k: wall("#8a7a6a", B(0, -3.35, 1.9, 2.5, 0.08, 0.35, "#a8803a"), B(0, -3.3, 1.65, 2.25, 0.06, 0.47, "#a8c4d4"), B(-0.35, -3.26, 0.08, 1.7, 0.01, 0.8, "#c8dce8", rz=-12), *p, **k)
DOR = lambda *p, **k: wall("#8a7a6a", B(0, -3.35, 1.7, 2.7, 0.1, 0, "#4a3020"), B(0, -3.28, 1.45, 2.5, 0.08, 0, "#6a4228"), B(0.52, -3.2, 0.12, 0.12, 0.12, 1.1, "#e8c04a"), B(0, -3.23, 0.7, 0.55, 0.02, 1.65, "#1a2438"), *p, **k)
WIN = lambda *p: wall("#4a5468", B(0, -3.35, 2.8, 2.0, 0.1, 0.65, "#e8e4dc"), B(0, -3.3, 2.55, 1.75, 0.05, 0.78, "#141c30"), *p, B(0, -3.18, 0.08, 1.75, 0.04, 0.78, "#e8e4dc"), B(0, -3.18, 2.55, 0.08, 0.04, 1.6, "#e8e4dc"))
OLDW = [B(-0.62, -3.25, 0.5, 0.75, 0.03, 0.78, "#4a6474"), B(-0.62, -3.24, 0.38, 0.4, 0.03, 1.53 - 0.45, "#d8b89c") , B(-0.62, -3.23, 0.5, 0.14, 0.04, 1.45, "#c8c4bc"), B(-0.7, -3.21, 0.05, 0.06, 0.02, 1.28, "#14141c"), B(-0.54, -3.21, 0.05, 0.06, 0.02, 1.28, "#14141c")]
FEU = lambda *p: dict(type="room", style="hall", furnish=False, window_x=30, wall="#6a4a3a", wall_texture="plaster", floor="#4a3426", pieces=[*[glow(x, -3.2 + 0.1 * (i % 2), 0.5, h, 0.3, 0, c, 0.35) for i, (x, h, c) in enumerate(((-2.6, 1.5, "#ff7a1a"), (-2.1, 0.9, "#ffb020"), (-1.6, 1.3, "#ff5a1a"), (1.5, 1.2, "#ff5a1a"), (2.0, 0.8, "#ffb020"), (2.5, 1.7, "#ff7a1a")))], *[glow(x, -2.98, 0.24, h, 0.1, 0, "#ffe050", 0.5) for x, h in ((-2.6, .8), (-2.1, .45), (-1.6, .7), (1.5, .6), (2.0, .4), (2.5, .9))], *p])
def DRW(n, c="#ff6aa0", yr="", old=0):
    pap = "#f0e0b0" if old else "#ffffff"
    return [B(n, -0.98, 0.9, 1.2, 0.03, 0.92, pap), B(n, -0.95, 0.28, 0.34, 0.02, 1.25, c), *[B(n, -0.938, 0.28, 0.045, 0.02, 1.28 + 0.1 * k, "#5ad0d8") for k in range(3)], B(n - 0.2, -0.95, 0.07, 0.28, 0.02, 1.3, "#f2c8a4", rz=-20), B(n + 0.2, -0.95, 0.07, 0.28, 0.02, 1.3, "#f2c8a4", rz=20), B(n, -0.945, 0.24, 0.22, 0.02, 1.59, "#f2c8a4"), B(n, -0.94, 0.3, 0.08, 0.02, 1.77, "#e8b040"), B(n - 0.15, -0.94, 0.06, 0.34, 0.02, 1.47, "#e8b040"), B(n + 0.15, -0.94, 0.06, 0.34, 0.02, 1.47, "#e8b040"), B(n - 0.05, -0.93, 0.03, 0.04, 0.02, 1.7, "#14141c"), B(n + 0.05, -0.93, 0.03, 0.04, 0.02, 1.7, "#14141c"), B(n, -0.93, 0.1, 0.025, 0.02, 1.64, "#c8202e"), B(n - 0.07, -0.93, 0.09, 0.18, 0.02, 1.07, "#5a7ab8"), B(n + 0.07, -0.93, 0.09, 0.18, 0.02, 1.07, "#5a7ab8"), *([TXT(yr, n, -0.93, 1.99, 0.75, 0.17, "#c8202e")] if yr else [])]
CARR = [B(1.3, -1.6, 2.6, 0.6, 1.1, 0.25, "#6a7a72"), B(1.3, -1.6, 1.4, 0.5, 1.0, 0.85, "#26323c"), glow(0.05, -1.2, 0.1, 0.18, 0.2, 0.5, "#ffe8a0", 1.2), glow(0.05, -1.95, 0.1, 0.18, 0.2, 0.5, "#ffe8a0", 1.2), *[B(1.3 + s * 0.8, -1.05, 0.45, 0.45, 0.14, 0.02, "#14141a") for s in (-1, 1)]]
HAL = lambda *p, **k: wall("#d8c4a0", *p, **k)
LOOKS = {"SAL": "INDOOR_COOL", "PHO": "INDOOR_COOL", "LST": "INDOOR_WARM", "CK": "DARK", "MIR": "INDOOR_COOL", "DOR": "INDOOR_COOL", "WIN": "INDOOR_COOL", "FEU": "INDOOR_WARM"}; ZS = {"HAL": -2.0, "SAL": -1.7, "MIR": -2.0, "DOR": -2.0, "FEU": -2.0}
CH = ['''
In this town, every babysitter gets the same ^list. | LST("THE RULES") | | at 0,1.6,-1 3.6 | hook "8 RULES" ; tick ; sting@list
I'm Riley. I'm ^sixteen. I babysit on Fridays. | nrue() | ril smile wave | up | chime@Riley ; tick@Fridays
It's a big old house, at the end of Maple ^Street. The pay's really good. | nplace(hour=7, minute=0) | ril smile walk | full | tick@Maple ; ding@good
The mom's called Mrs. Park. And she always opens the door before I ^knock. | HAL() | anna smile | up | creak@door ; heartbeat@knock
"You look nice, ^Riley," she said. She looked at me for a bit too long. | HAL() | anna sad * | cl | tick@nice ; heartbeat@long
"Theo's had his dinner. Here's the ^list." | HAL() | anna smile give * | up | tick@dinner ; sting@list
Every house has a list. You know. No candy. Bed at ^eight. | HAL() | ril bored | up | tick@candy ; tick@eight
This one was a little ^different. | HAL() | ril confused hold | cl | heartbeat@different

Rule one. Be nice to ^Theo. | LST("1. BE NICE TO THEO.") | | at 0,1.6,-1 3.5 | tick@one
Okay. Rule two. Don't answer the phone at eight ^o'clock. | LST("1. BE NICE TO THEO.", "2. DON'T ANSWER THE", "PHONE AT 8:00.") | | at 0,1.6,-1 3.5 | tick@two ; heartbeat@phone
Three. Don't look in the hall ^mirror. | LST("3. DON'T LOOK IN THE", "HALL MIRROR.") | | at 0,1.6,-1 3.5 | tick@Three ; sting@mirror
Four. Don't ask what ^year it is. | LST("4. DON'T ASK WHAT", "YEAR IT IS.") | | at 0,1.6,-1 3.5 | tick@Four ; boing@year
"What ^year?" I laughed. "Who'd ask that?" | HAL() | ril laugh * | cl | boing@year
Mrs. Park didn't ^laugh. | HAL() | anna worried | cl | heartbeat@laugh
Five. Don't go in the ^attic. There's always one like that. | LST("5. DON'T GO IN", "THE ATTIC.") | | at 0,1.6,-1 3.5 | tick@Five ; creak@attic
Six. If there's an old lady in the ^yard, don't open the door. | LST("6. IF THERE'S AN", "OLD LADY IN THE", "YARD, DON'T OPEN", "THE DOOR.", red=(1,)) | | at 0,1.6,-1 3.5 | tick@Six ; sting@lady ; heartbeat@door
Seven. At nine seventeen, close your eyes, and count to ^sixty. | LST("7. AT 9:17,", "CLOSE YOUR EYES.", "COUNT TO 60.", red=(0,)) | | at 0,1.6,-1 3.5 | tick@Seven ; heartbeat@eyes ; sting@sixty
And rule eight just said: "^Thank you." | LST("8. THANK YOU.") | | at 0,1.6,-1 3.2 | tick@eight ; chime@Thank ; heartbeat
''', '''
Theo was seven. He was on the couch, in his ^pajamas. | SAL() | theo smile sit | full | chime@Theo
"Hi, ^Riley," he said. "You're gonna say that you like my socks." | SAL() | theo smile * | cl | tick@Hi ; boing@socks
I was about to say that I liked his ^socks. | SAL() | ril confused | cl | boing ; heartbeat@socks
"How'd you do ^that?" I said. | SAL() | ril amazed * | cl | tick@that
"You always say ^it," said Theo. | SAL() | theo smile | cl .9 | heartbeat@it
That was ^weird. It was my first time there. | SAL() | ril confused | up | heartbeat@weird ; sting@first
I'm pretty ^sure. | SAL() | ril worried | cl .9 | heartbeat@sure

We played cards. He won. He ^always knew what I had. | SAL() | theo@.4 happy ; ril@-.45 smile | two | pop@cards ; ding@won ; boing@always
I showed him my tape player. "That's so ^old," he said. | SAL() | theo laugh * | cl | click@tape ; boing@old
"It's ^brand new," I said. | SAL() | ril confused * | cl | tick@brand ; heartbeat@new
"What's your favorite song?" he said. I told him. It was number one that week. He'd never ^heard of it. | SAL() | theo@.4 confused ; ril@-.45 smile | two | tick@song ; boing@heard
And then he looked at the clock. And he stopped ^smiling. | SAL() | theo worried | cl | tick@clock ; heartbeat@smiling
Eight ^o'clock. | CK("8:00") | | at 0,1.4,-1 3.4 | bell@Eight ; sting
And the phone ^rang. | PHO() | | at 0,1.05,-1.1 2.8 | bell@phone ; bell@rang ; shake@rang
"Rule ^two," said Theo. | SAL() | theo scared * | cl | heartbeat@two
It rang. And it rang. It's really hard, not picking up a ^phone. | PHO() | | at 0,1.05,-1.1 2.3 | bell ; bell@rang ; heartbeat@hard ; bell@phone
Then it stopped. And the machine ^clicked on. | PHO(glow(0.3, -0.93, 0.07, 0.07, 0.02, 0.95, "#ff2020", 1.5)) | | at 0,1.0,-1.1 1.9 | click@machine ; heartbeat@clicked
"Hi, sweetie," said a lady's voice. It was all ^crackly. "It's just me. Dinner's in the oven. Don't be late, okay?" | PHO(glow(0.3, -0.93, 0.07, 0.07, 0.02, 0.95, "#ff2020", 1.5)) | | at 0,1.0,-1.1 1.7 | creak@crackly ; heartbeat@late
I knew that voice. That was my ^mom. | SAL() | ril shocked | cl | heartbeat@knew ; sting@mom
"Why's my mom calling ^here?" I said. | SAL() | ril scared * | cl .9 | heartbeat@calling
Theo was holding my hand. His hand was really ^warm. Or mine was really cold. | SAL() | theo@.35 sad ; ril@-.4 worried | two | heartbeat@hand ; tick@warm ; sting@cold
''', '''
"I'm gonna get some ^water," I said. | HAL()/DARK | ril worried walk | up | tick@water
The kitchen's at the end of the hall. So you've got to walk past the ^mirror. | MIR() | | at 0,1.6,-3.3 4.6 | tick@hall ; heartbeat@mirror
I looked at my shoes. I looked at the ^floor. I was doing really well. | HAL()/DARK | ril worried walk | full | tick@shoes ; tick@floor
And then I thought: what if I've got something on my ^face? | HAL()/DARK | ril confused | cl | boing@face
You know when somebody says, don't think about an ^elephant? | HAL()/DARK | ril worried | up | boing@elephant
So I ^looked. | MIR() | ril@0,-1.5 r180 idle | at 0,1.6,-2.8 4.4 | heartbeat ; sting@looked
There was a hall. There was a lamp. There was a ^door. | MIR(B(0.35, -3.25, 0.4, 0.9, 0.01, 0.9, "#6a4228"), glow(-0.4, -3.25, 0.2, 0.2, 0.01, 1.7, "#ffd890", 0.6)) | | at 0,1.6,-3.3 3.6 | tick@hall ; tick@lamp ; heartbeat@door
There wasn't any ^me. | MIR(B(0.35, -3.25, 0.4, 0.9, 0.01, 0.9, "#6a4228"), glow(-0.4, -3.25, 0.2, 0.2, 0.01, 1.7, "#ffd890", 0.6)) | | at 0,1.6,-3.3 2.8 | sting@me ; shake@me
I waved. Nobody waved ^back. | MIR() | ril@0,-1.5 r180 wave | at 0,1.6,-2.8 4 | heartbeat@waved ; heartbeat@back
"It's ^broken," said Theo, really fast. "It's an old mirror. It's just broken." | HAL()/DARK | theo scared * | up | thud@broken ; heartbeat@old
"You're a really bad ^liar," I said. | HAL()/DARK | ril scared * | cl | heartbeat@liar
Theo's ears went red. He looked at his ^socks. They had little ducks on them. I did like them. | HAL()/DARK | theo embarrassed | cl | boing@ears ; tick@ducks

And that's when I saw the ^newspaper. It was on the kitchen table. | KIN(B(0, -1.8, 0.9, 0.02, 0.6, 0.96, "#e8e4d8")) | | at 0,1.0,-1.9 2.4 | tick@saw ; heartbeat@newspaper
I looked at the date. And I started to ^laugh. | KIN() | ril laugh | up | tick@date ; boing@laugh
"Theo," I said. "What ^year is it?" | KIN() | ril confused * | cl | heartbeat@year
And Theo started to ^cry. | KIN() | theo cry | cl | heartbeat ; heartbeat@cry
"Rule four," he ^whispered. "Please. That's rule four." | KIN() | theo cry * | cl .85 | heartbeat@four ; sting@Please
''', '''
I went to the ^window. I needed some air. | HAL()/DARK | ril scared | up | heartbeat@window
There was an old green ^car, across the street. | nrue(*CARR) | | at 0.8,1.1,-1.4 5.4 | tick@green ; heartbeat@car
And in the yard, in the rain, there was an old ^lady. | nrue() | old bored | full | thud@yard ; sting@lady ; rain
She wasn't doing anything. She was just looking at the ^house. | nrue() | old sad | cl | heartbeat@anything ; heartbeat@house ; rain
She was looking at ^me. | WIN(*OLDW) | | at 0,1.5,-3.2 4.2 | sting@me ; shake@me
"^Theo!" I said. "Is the door locked?" | HAL()/DARK | ril scared * | cl | thud@Theo ; heartbeat@locked
"She comes every ^Friday," said Theo. "She doesn't do anything. She just stands there." | HAL()/DARK | theo sad * | cl | heartbeat@Friday ; tick@stands
She walked up to the ^porch. One step. Two steps. | DOR() | | at 0,1.5,-3.3 4.6 | thud@One ; thud@Two
I should've called somebody. But the only number I know is my ^mom's. | HAL()/DARK | ril scared | cl | heartbeat@called ; tick@number
And she put her hand on the ^door. | DOR() | | at 0,1.5,-3.3 3.4 | thud@hand ; creak@door
She didn't knock. She just left it ^there. | DOR() | ril@0,-1.6 r180 idle | at 0,1.5,-2.8 4.2 | heartbeat@knock ; heartbeat@there
And I don't know why. But I put my hand on the other ^side. | DOR() | ril@0,-2.5 r180 reach | at 0,1.5,-2.8 3.8 | heartbeat@why ; chime@side
It was the first time all night that I was ^warm. | HAL() | rilb cry | cl | hearts@warm ; heartbeat
Then she went back to her ^car. | nrue(*CARR) | old@-1.0 sad walk | at 0.4,1.2,-0.6 5.6 | tick@back ; heartbeat@car ; rain

"Theo," I said. "Have I been here ^before?" | HAL()/DARK | ril scared * | cl | heartbeat@before
He looked at the list. He looked at me. And he looked at the ^ceiling. | HAL()/DARK | theo worried look_around | up | tick@list ; heartbeat@ceiling
"I'm not allowed to ^tell you," he said. "But I'm seven. I'm really bad at rules." | HAL()/DARK | theo determined * | cl | tick@allowed ; boing@seven
And he pulled down the stairs to the ^attic. | HAL()/DARK | theo determined reach | full | creak@stairs ; thud@attic ; sting
''', '''
It smelled like dust. And ^smoke. Just a little bit. | VIDE() | ril worried look_around | up | creak@dust ; heartbeat@smoke ; dust
One half of the attic was old wood. The other half was ^new. Like somebody had built it again. | CL(B(-1.2, -1.2, 2.3, 3.0, 0.1, 0, "#2a1e18"), B(1.2, -1.2, 2.3, 3.0, 0.1, 0, "#d8a868"), *[B(x, -1.12, 0.05, 3.0, 0.03, 0, "#8a6a40") for x in (0.5, 1.0, 1.5, 2.0)], *[B(-x, -1.12, 0.05, 3.0, 0.03, 0, "#120c0a") for x in (0.5, 1.0, 1.5, 2.0)]) | | at 0,1.5,-1 4 | creak@wood ; heartbeat@new ; sting@again
There were drawings on the wall. Kids' ^drawings. There were hundreds of them. | CL(*DRW(-1.0), *DRW(0, "#e86a9a"), *DRW(1.0)) | | at 0,1.6,-1 4 | tick@drawings ; sting@hundreds
They were all of a girl, with long yellow ^hair. And a pink striped shirt. | CL(*DRW(-1.0), *DRW(0), *DRW(1.0)) | | at 0,1.6,-1 2.6 | heartbeat@yellow ; heartbeat@striped
I looked at my ^shirt. | VIDE() | ril shocked | cl | sting@shirt
"This one's ^mine," said Theo. "I did it last year." | CL(*DRW(0, yr="THEO, 6")) | | at 0,1.6,-1 2.5 | tick@mine ; heartbeat@year
"This one's my ^brother's. He's in college now." | CL(*DRW(0, yr="SAM, 8")) | | at 0,1.6,-1 2.5 | tick@college ; heartbeat
"And this one's really ^old." | CL(*DRW(0, yr="ANNA, 7", old=1)) | | at 0,1.6,-1 2.5 | creak@old ; heartbeat
The paper was yellow. It was burned on one ^side. | CL(*DRW(0, yr="ANNA, 7", old=1), *[B(0.36 + 0.03 * (k % 2), -0.92, 0.2, 0.32, 0.03, 0.9 + 0.3 * k, "#2a1a12", rz=(12, -10, 14, -8)[k]) for k in range(4)]) | | at 0,1.6,-1 2.2 | heartbeat@yellow ; sting@burned
And at the bottom, it said: "My babysitter. She came ^back for me." | CL(*DRW(0, yr="ANNA, 7", old=1), TXT("SHE CAME BACK", 0, -0.92, 1.0, 0.85, 0.12, "#c8202e")) | | at 0,1.35,-1 2.3 | heartbeat@babysitter ; hearts@back
"Who's ^Anna?" I said. | VIDE() | ril scared * | cl | heartbeat@Anna
"That's my ^mom," said Theo. | VIDE() | theo sad * | cl | sting@mom

And I looked at the clock. It was nine ^sixteen. | CK("9:16") | | at 0,1.4,-1 3.4 | tick@clock ; heartbeat@sixteen
"Rule seven," said Theo. He was squeezing my ^hand. "Close your eyes. Please, Riley. It's the bad part. You always close your eyes." | VIDE() | theo scared * | cl | heartbeat@seven ; heartbeat@Close ; heartbeat@bad
Tick. ^Tick. | CK("9:17") | | at 0,1.4,-1 2.8 | tick@Tick ; tick ; sting
And this time, I ^didn't. | VIDE() | rilb determined | cl | heartbeat ; sting ; shake
''', '''
Nine seventeen. October. A really long time ^ago. | CK("9:17") | | at 0,1.4,-1 2.6 | bell@Nine ; heartbeat@ago
It started in the kitchen. It was just a ^wire. | FEU() | | at 0,1.2,-3 5.4 | pop@wire ; creak
I was on the couch. I had my ^headphones on. | SAL()/INDOOR_WARM | ril smile sit | full | click@couch ; heartbeat@headphones
I smelled it. I got up. I ^ran. I got all the way outside. | nrue() | ril scared run | up | heartbeat@smelled ; thud@ran
I was ^fine. I was standing on the grass. I was completely fine. | nrue() | rilb scared | cl | heartbeat@fine ; heartbeat@grass
And then I looked up at the ^window. There was a little girl. She was seven. | WIN(glow(0.6, -3.27, 1.1, 1.6, 0.02, 0.8, "#ff8a2a", 0.7), B(0.6, -3.25, 0.4, 0.5, 0.03, 0.8, "#e8c23a"), B(0.6, -3.24, 0.34, 0.32, 0.03, 1.3, "#e8b48a"), B(0.6, -3.23, 0.42, 0.12, 0.03, 1.55, "#2a1a12"), B(0.53, -3.21, 0.05, 0.06, 0.02, 1.43, "#14141c"), B(0.67, -3.21, 0.05, 0.06, 0.02, 1.43, "#14141c")) | | at 0.2,1.5,-3.2 4 | sting@window ; heartbeat@girl

You want to know if I was ^scared? | nrue() | rilb worried * | cl | heartbeat@scared
I was ^sixteen. Of course I was scared. | nrue() | rilb scared | cl .9 | heartbeat@sixteen
I went back ^in. | FEU() | rilb@0,-1.6 determined run | full | thud@back ; shake@in
"^Anna!" I yelled. "Where are you?" | FEU() | rilb determined * | cl | thud@Anna ; creak
She was under the bed. She was holding a ^crayon. | FEU() | ank scared sit | full | heartbeat@bed ; tick@crayon
"I've got you," I said. "Close your eyes. Count to ^sixty. When you get to sixty, you'll be outside." | FEU() | rilb smile * | cl | hearts@got ; heartbeat@eyes ; chime@sixty
One. Two. Three. She counted really ^loudly. | FEU() | ank@.3 sleepy ; rilb@-.35 determined | two | thud@One ; thud@Two ; thud@Three ; heartbeat@loudly
I put her through the ^window. There was a neighbor. There was a blanket. Fifty-nine. Sixty. | nrue() | ank@.35 cry hug ; papi@-.45 worried | two | thud@window ; chime@neighbor ; heartbeat@Sixty
She opened her ^eyes. She was outside. | nrue() | ank amazed | cl | chime@eyes
I ^wasn't. | FEU() | | at 0,1.4,-3 4.6 | heartbeat ; heartbeat
''', '''
"^Oh," I said. | VIDE() | rilb sad | cl | heartbeat@Oh
That's all I could think ^of. "Oh." | VIDE() | rilb cry | cl .9 | heartbeat@of
Theo hadn't let go of my ^hand. | VIDE() | theo@.35 cry ; rilb@-.4 sad | two | hearts@hand
"You come back every ^Friday," he said. "You always think that it's the first time. So Mom wrote the list. So that you wouldn't be scared." | VIDE() | theo cry * | cl | heartbeat@Friday ; tick@first ; hearts@scared
It wasn't for the ^babysitter to look after the kid. | LST("1. BE NICE TO THEO.", "2. DON'T ANSWER THE", "PHONE AT 8:00.") | | at 0,1.6,-1 3.3 | heartbeat@babysitter
It was for the kids to look after the ^babysitter. | CL(*DRW(-1.0, yr="SAM"), *DRW(0, yr="ANNA", old=1), *DRW(1.0, yr="THEO")) | | at 0,1.6,-1 3.8 | hearts@kids ; chime@babysitter
Every kid in that family. Every Friday. For ^thirty-seven years. | CL(*DRW(-1.0, yr="SAM"), *DRW(0, yr="ANNA", old=1), *DRW(1.0, yr="THEO")) | | at 0,1.6,-1 2.9 | bell@Friday ; sting@years
They learned my favorite songs. They bought a phone that looks like the old one. They never ^moved the couch. | SAL() | theo smile | up | chime@songs ; tick@phone ; hearts@couch
And at eight, when it rings, they let my mom talk to the ^machine. Because she still calls. Every week. | PHO(glow(0.3, -0.93, 0.07, 0.07, 0.02, 0.95, "#ff2020", 0.6)) | | at 0,1.0,-1.1 2.1 | bell@eight ; heartbeat@machine ; hearts@calls

And I thought about the old lady, out there in the ^rain. | nrue() | old sad | up | heartbeat@old ; heartbeat@rain ; rain
"Dinner's in the ^oven. Don't be late, okay?" | PHO(glow(0.3, -0.93, 0.07, 0.07, 0.02, 0.95, "#ff2020", 1.5)) | | at 0,1.0,-1.1 1.9 | creak ; heartbeat@late
I ran down the stairs. I ran past the ^mirror. | HAL()/DARK | rilb cry run | up | thud@ran ; thud@past
"It's rule ^six!" yelled Theo. | HAL()/DARK | theo shocked * | cl | thud@six
"I know," I ^said. | HAL()/DARK | rilb smile * | cl | chime@know
And I opened the ^door. | DOR() | rilb@0,-2.4 r180 reach | at 0,1.5,-2.8 4 | click@opened ; creak@door ; magic
She'd gotten so ^old. | nrue() | old shocked | cl | heartbeat ; heartbeat@old ; rain
She dropped her ^umbrella. | nrue() | old cry | cl .9 | thud@umbrella ; hearts ; rain
"Hi, ^Mom," I said. "Sorry I'm late." | HAL()/INDOOR_WARM | rilb cry * | cl | hearts@Mom ; heartbeat@late ; chime
''', '''
She didn't ask me any ^questions. She just fixed my hair. Moms do that. | HAL() | old@.42 love ; rilb@-.42 cry | two | heartbeat@questions ; hearts@hair
"I kept your dinner ^warm," she said. | HAL() | old cry * | cl | hearts@warm
"For thirty-seven ^years?" I said. | HAL() | rilb laugh * | cl | boing@years
"It's a bit ^dry," said my mom. | HAL() | old laugh * | cl | boing@dry ; hearts
"How was ^work?" she said. | HAL() | old smile * | cl | tick@work
"Weird kid," I said. "Nice ^socks." | HAL() | rilb@.4 happy ; theo@-.42 laugh | two | boing@Weird ; boing@socks

Mrs. Park was standing in the driveway. She'd come home ^early. She was crying so hard that she couldn't talk. | nrue() | anna cry | cl | tick@driveway ; heartbeat@crying
"^Anna," I said. "You got tall." | nrue() | rilb happy * | cl | chime@Anna ; boing@tall
"I never got to say it," she ^said. "I just wrote it. Every Friday. I put it last, so you'd keep reading." | nrue() | anna cry * | cl .9 | heartbeat@never ; hearts@last
Rule ^eight. | LST("8. THANK YOU.") | | at 0,1.6,-1 3 | chime@eight ; hearts
I looked in the hall mirror, one more ^time. | MIR() | rilb@0,-1.5 r180 idle | at 0,1.6,-2.8 4.2 | tick@mirror ; heartbeat@time
And there I ^was. I looked nice. | HAL()/DREAM | rilb happy | cl | magic@was ; chime@nice
My mom held out her ^hand. "Come on," she said. "It's getting cold." | nrue(glow(0, -1.3, 2.2, 2.9, 0.06, 0, "#fff0c8", 0.6)) | old@.42 smile ; rilb@-.42 smile | two | magic@hand ; chime@cold
And I wasn't, ^anymore. | HAL()/DREAM | rilb love | cl | hearts@anymore ; magic

They don't need a babysitter on Fridays ^now. | SAL() | theo@.4 smile ; anna@-.42 smile | two | tick@babysitter ; chime@now
But there's still a list on the ^fridge. There's only one rule on it. | LST("1. IF YOU HEAR", "SOMEBODY LAUGHING", "UPSTAIRS,", "LEAVE HER A COOKIE.") | | at 0,1.6,-1 3.5 | tick@list ; ding@fridge ; boing@one
And on Friday night, at nine seventeen, the cookie's always ^gone. | CL(B(0, -1.0, 1.6, 0.08, 1.2, 0.8, "#8a5a34"), B(0, -0.9, 0.9, 0.05, 0.7, 0.88, "#ffffff"), *[B(x, -0.7 + z, 0.05, 0.03, 0.05, 0.93, "#a8703a") for x, z in ((-.2, -.1), (.1, 0), (.22, -.2), (-.05, .1))]) | | at 0,1.0,-0.9 2.2 | tick@Friday ; pop@gone ; magic
What? I ^like cookies. | HAL()/DREAM | ril wink wave * | up | boing@cookies ; confetti
Subscribe. And tell me: who do you want to say ^thank you to? | HAL()/DREAM | ril happy point | up | "WHO'S YOURS?"@who ; hearts@thank
''']
run = chapters("sitter", CH, "In this town, every babysitter gets the same 8 rules 🕯️ | Full Story")
