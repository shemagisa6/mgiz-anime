import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
import random as _rd
AP = dict(shirt="#2a8a4a", shirt_detail="overalls", shirt2="#ffffff")
star({"skin": "#d8a078", "shirt": "#2a8a4a", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#3a4a6a", "shoes": "#ffffff", "hair": {"style": "curly", "color": "#4a2614"}}, ("#4a2614", "ponytail", "#8a6ac8"),
     dan={"skin": "#d8a078", "shirt": "#8a98b8", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#4a5a7a", "shoes": "#ffffff", "hair": {"style": "curly", "color": "#4a2614"}, "scale": .98, "fscale": .98},
     nof={"skin": "#e8dcd0", "shirt": "#5a6070", "shirt_detail": "tie", "shirt2": "#2a2a34", "pants": "#3a3a46", "shoes": "#14141c", "hair": {"style": "none", "color": "#e8dcd0"}, "hat": {"type": "tophat", "color": "#2a2a34"}, "faceless": True},
     cap={"skin": "#a8c0b8", "shirt": "#1e3a5a", "shirt_detail": "buttons", "shirt2": "#e8c23a", "pants": "#1e3a5a", "shoes": "#2a3a3a", "hair": {"style": "messy", "color": "#4a6a5a"}, "beard": {"color": "#5a7a6a"}, "hat": {"type": "cap", "color": "#e8e8f0"}},
     red={"skin": "#f0dcd0", "shirt": "#c8202e", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#a81824", "shoes": "#7a1018", "hair": {"style": "long", "color": "#1a1216"}},
     man={"skin": "#e0b088", "shirt": "#e8e8ee", "shirt_detail": "tie", "shirt2": "#2a8a4a", "pants": "#4a4a56", "shoes": "#1a1a20", "hair": {"style": "short", "color": "#8a8a90"}, "glasses": True},
     bil={"skin": "#f0dcd0", "shirt": "#2a8a4a", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#a86a3a", "shoes": "#ffffff", "hair": {"style": "messy", "color": "#1a1216"}, "kid": True},
     clk={"skin": "#8a5a3a", "shirt": "#2a8a4a", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#3a3a5a", "shoes": "#ffffff", "hair": {"style": "fade", "color": "#14100c"}},
     thg={"skin": "#7a6aa0", "shirt": "#2a8a4a", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#4a4068", "shoes": "#3a3254", "hair": {"style": "spiky", "color": "#14151c"}, "scale": 1.25, "fscale": 1.2})
COL = ["#e8433a", "#ffd23a", "#3a8ae0", "#5ac83a", "#ff8a3a", "#a84ac8", "#ffffff", "#ff9ac8"]
def SHF(x, z, l=2.6, ry=0, seed=0, dark=0, rows=4):
    r = _rd.Random(seed); o = [B(x, z - 0.28, l, 0.62 * rows, 0.08, 0, "#5a6070" if dark else "#aab2c0")]
    for j in range(rows):
        o.append(B(x, z, l, 0.07, 0.6, 0.05 + 0.6 * j, "#4a505e" if dark else "#c8ced8")); n = int(l / 0.32)
        for i in range(n):
            if r.random() < .9: o.append(B(x - l / 2 + 0.2 + i * (l - .3) / (n - 1), z + 0.1, 0.22, r.uniform(0.26, 0.42), 0.24, 0.12 + 0.6 * j, "#2e323e" if dark else r.choice(COL)))
    return o
SG = lambda n, x=0, z=-3.0, y=2.75, c="#2a8a4a": [B(x, z, 1.5, 0.5, 0.06, y, c), TXT(f"AISLE {n}", x, z + 0.05, y + 0.25, 1.35, 0.26, "#ffffff")]
STO = lambda *p, seed=1, **k: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#d8e0e4", wall_texture="plaster", floor="#dfe4e8", pieces=[*SHF(-2.1, -3.3, 2.7, seed=seed), *SHF(2.1, -3.3, 2.7, seed=seed + 1), glow(-1.6, -2.6, 1.4, 0.05, 0.3, 3.5, "#f4fbff", 1.0), glow(1.6, -2.6, 1.4, 0.05, 0.3, 3.5, "#f4fbff", 1.0), *p], **k)
REG = lambda *p: STO(B(0, -0.75, 2.6, 0.85, 0.7, 0, "#2a8a4a"), B(0, -0.75, 2.7, 0.07, 0.8, 0.85, "#e8ecf0"), B(0.85, -0.8, 0.5, 0.34, 0.4, 0.92, "#3a3e4a"), glow(0.85, -0.6, 0.36, 0.16, 0.03, 1.02, "#8affb0", 0.8), *p, seed=5)
AI = lambda n, *p, d=0: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#14161e" if d else "#d8e0e4", wall_texture="plaster", floor="#3a3e4a" if d else "#dfe4e8", pieces=[*SHF(-2.05, -3.0, 1.9, seed=n, dark=d), *SHF(2.05, -3.0, 1.9, seed=n + 9, dark=d), *[z for i in range(3) for z in (*SHF(-1.55, -3.9 - .1 * i, 0.9, seed=n + i, dark=d), *SHF(1.55, -3.9 - .1 * i, 0.9, seed=n + i + 5, dark=d))][:0], *SG(n, 0, -2.9, 2.7, "#7a1018" if d else "#2a8a4a"), *([B(0, -4.2, 2.0, 2.6, 0.05, 0, "#050508")] if d else [*SHF(0, -4.1, 1.9, seed=n + 3)]), *p])
A7 = lambda *p: AI(7, *p, d=1)
GLS = lambda *p: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#d8e0e4", wall_texture="plaster", floor="#dfe4e8", pieces=[B(0, -3.4, 3.4, 3.0, 0.1, 0, "#10182c"), *[B(x, -2.5, 0.12, 3.0, 0.14, 0, "#8a94a4") for x in (-1.7, 1.7)], B(0, -2.5, 3.5, 0.14, 0.14, 2.95, "#8a94a4"), B(0, -2.5, 3.5, 0.14, 0.14, 0, "#8a94a4"), B(1.45, -2.4, 0.08, 0.7, 0.1, 1.0, "#c8d0dc"), *p])
def LST(*l, red=(), cut=()):
    o = [B(0, -1.0, 2.5, 2.0, 0.05, 0.5, "#f8f6ec"), B(0, -0.97, 0.5, 0.14, 0.04, 2.42, "#c8c0a0")]
    for i, t in enumerate(l):
        y = (2.15 - 0.33 * i) if len(l) > 3 else (2.1 - 0.42 * i)
        o.append(TXT(t, 0, -0.95, y, 2.35, 0.24 if len(l) > 3 else 0.32, "#c8202e" if i in red else "#2a3a8a"))
        if i in cut: o += [B(0, -0.93, 2.0, 0.12, 0.03, y - 0.06, "#14141c"), B(0, -0.92, 1.8, 0.07, 0.03, y - 0.1, "#14141c", rz=4)]
    return CL(*o)
OUT = lambda *p, **k: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#1a2440", wall_texture="plaster", floor="#3a4050", pieces=[B(0, -3.4, 7, 3.0, 0.3, 0, "#c8d0d8"), glow(0, -3.2, 5.6, 1.7, 0.05, 0.5, "#e8f6ff", 0.8), *[B(x, -3.15, 0.1, 1.8, 0.05, 0.45, "#8a94a4") for x in (-2.8, -1.4, 0, 1.4, 2.8)], B(0, -3.15, 6.2, 0.75, 0.12, 2.5, "#2a8a4a"), TXT("OPEN ALL NIGHT", 0, -3.05, 2.88, 5.6, 0.5, "#ffffff"), *p], **k)
LOOKS = {"STO": "INDOOR_COOL", "REG": "INDOOR_COOL", "AI": "INDOOR_COOL", "A7": "DARK", "GLS": "INDOOR_COOL", "OUT": "NIGHT", "LST": "INDOOR_WARM"}
ZS = dict(STO=-1.0, REG=-1.6, AI=-1.4, A7=-1.4, GLS=-1.2, OUT=-0.8)
CH = ['''
In this town, there's a supermarket that's open all ^night. | OUT() | | at 0,1.6,-3 6.4 | hook "9 RULES" ; bell ; sting@night
Nobody shops there after ^dark. Nobody from here, anyway. | OUT() | mamie worried walk | full | heartbeat@dark ; sting@here
My brother Dan's got the night shift. They pay him way too ^much. | HAL() | dan happy give | up | tick@shift ; ding@much
And they gave him a ^list. | HAL() | dan proud hold | up | tick@gave ; thud@list
There are nine rules on it. He never let me ^see them. | LST("RULES FOR", "THE NIGHT SHIFT") | | at 0,1.6,-1 3.2 | tick@nine ; heartbeat@see
On Friday, Dan got the ^flu. | LITH() | dan sad | up | bell@Friday ; boing@flu
"I've got to go," he said. "If nobody's there at midnight, it gets ^out." | LITH() | dan worried * | cl | heartbeat@midnight ; sting@out
"^What gets out?" I said. | LITH() | moi confused * | cl | sting@out
And he fell ^asleep. | LITH() | dan sleepy | cl | thud@asleep ; boing

I'm Toby. I'm twelve. I'm pretty ^tall for twelve. | rue()/NIGHT | moi proud hands_hips | full | chime@Toby ; boing@tall
I put on his apron. I took his keys, and I took the ^list. | HAL()/NIGHT | moi determined | up | tick@apron ; click@keys ; thud@list
At eleven fifty-eight, I got to the ^store. | OUT() | moi@0,-1.4 r180 worried walk | full | bell ; creak@store
It was empty. The lights were buzzing. So I sat down, and I ^read. | REG() | moi worried | up | heartbeat@empty ; tick@buzzing ; tick@read
"Number one. Smile at ^everybody. Even the ones with no face." | LST("1. SMILE AT EVERYBODY.", "EVEN THE ONES", "WITH NO FACE.") | | at 0,1.6,-1 3.2 | tick@one ; sting@face
Ha ha, I thought. Very funny, ^Dan. | REG() | moi smug | cl | boing@funny
I put my feet up on the ^counter. I ate a donut. This was the easiest job in the world. | REG() | moi happy eat | up | pop@donut ; chime@easiest
And the door went ^ding. | REG() | moi shocked | cl .9 | ding@ding ; heartbeat ; sting
''', '''
He was wearing a really nice ^suit. | REG() | nof idle | full | tick@wearing ; chime@suit
He didn't have any ^eyes. He didn't have a nose. He didn't have anything. | REG() | nof idle | cl | heartbeat@eyes ; heartbeat@nose ; sting@anything
So I ^smiled. | REG() | moi embarrassed | cl | boing@smiled
He put his things on the counter. One lipstick. Two pairs of ^glasses. | REG(B(-0.6, -0.55, 0.1, 0.26, 0.1, 0.92, "#e8433a"), *[B(-0.1 + 0.4 * i + dx, -0.55, 0.14, 0.12, 0.03, 0.95, "#14141c") for i in range(2) for dx in (0, 0.17)]) | | at 0,1.1,-0.7 2.6 | tick@lipstick ; tick@Two ; boing@glasses
"Do you want a ^bag?" I said. | REG() | moi scared * | cl | tick@bag
He ^nodded. He was very polite. | REG() | nof nod | cl | tick@nodded ; chime@polite
Then he went out, and he walked straight through the wall, next to the ^door. | GLS() | nof@0,-1.6 r180 walk | full | tick@out ; magic@through ; boing@door
Okay. So the list was ^real. | REG() | moi shocked | cl | heartbeat ; thud@real

"Number two. The man with wet shoes pays in ^seashells. Take them. Say thank you, Captain." | LST("2. WET SHOES", "PAYS IN SEASHELLS.", "SAY: THANK YOU,", "CAPTAIN.") | | at 0,1.6,-1 3.2 | tick@two ; pop@seashells ; tick@Captain
Squelch. Squelch. ^Squelch. | STO(*[B(-0.5 + 0.35 * i, -0.8 + 0.3 * (i % 2), 0.3, 0.02, 0.42, 0.01, "#7ab0d0") for i in range(4)]) | | at 0,0.5,-0.7 3 | thud@Squelch ; thud ; thud
He bought nineteen cans of ^tuna. | REG(*[B(-0.9 + 0.24 * (i % 6), -0.6 + 0.2 * (i // 6), 0.2, 0.14, 0.18, 0.92, "#3a8ae0") for i in range(12)]) | cap@0,-1.6 determined | up | tick@nineteen ; boing@tuna
He gave me three shells, and a ^crab. The crab was a tip. | REG(B(-0.5, -0.5, 0.2, 0.12, 0.16, 0.92, "#ffd0b0"), B(-0.2, -0.5, 0.2, 0.12, 0.16, 0.92, "#ffe8d0"), B(0.1, -0.5, 0.2, 0.12, 0.16, 0.92, "#f0b8a0"), B(0.55, -0.5, 0.3, 0.16, 0.22, 0.96, "#e8433a"), B(0.36, -0.42, 0.12, 0.12, 0.1, 1.05, "#e8433a"), B(0.74, -0.42, 0.12, 0.12, 0.1, 1.05, "#e8433a")) | | at 0,1.05,-0.6 2.3 | pop@shells ; click@crab ; boing@tip
"Thank you, ^Captain," I said. | REG() | moi worried wave * | cl | tick@Captain
He saluted. And he looked over my ^shoulder. And he stopped smiling. | REG() | cap@0,-1.0 scared | cl | tick@saluted ; heartbeat@shoulder ; sting@smiling
"How many ^aisles today, son?" he said. | REG() | cap@0,-1.0 worried * | cl .9 | heartbeat@aisles ; sting@son
I turned around. I ^counted. Four. Five. Six. | STO() | moi worried look_around | up | tick@Four ; tick@Five ; tick@Six
"Six," I ^said. | REG() | moi confused * | cl | tick@Six
"Good," said the Captain. "^Good." And he left really fast. | REG() | cap@0,-1.0 scared * | cl | heartbeat@Good ; heartbeat ; thud@fast
''', '''
"Number three," I read. "If the lady in red asks you where the milk is, say, I don't ^know." | LST("3. THE LADY IN RED", "WANTS THE MILK.", "SAY: I DON'T KNOW.", red=(0, 1, 2)) | | at 0,1.6,-1 3.2 | tick@three ; heartbeat@milk ; sting@know
That was a strange one. That one was written in ^red. | REG() | moi confused think | up | heartbeat@strange ; tick@red
"Excuse ^me." | REG() | moi shocked | cl | sting@Excuse
She was all in red. Red coat, red ^shoes. She was holding an empty basket. | STO() | red sad hold | full | heartbeat@Red ; tick@shoes ; heartbeat@basket
"Could you tell me where the ^milk is?" she said. | STO() | red sad * | cl | chime@milk
The milk was right behind her. It was ^right there. I could see it. | STO(*[z for i in range(6) for z in (B(-0.75 + 0.3 * i, -3.0, 0.2, 0.34, 0.2, 1.3, "#ffffff"), B(-0.75 + 0.3 * i, -3.0, 0.12, 0.1, 0.12, 1.64, "#3a8ae0"))], B(0, -3.1, 2.0, 0.08, 0.5, 1.22, "#c8ced8")) | | at 0,1.5,-3 3 | ding@milk ; boing@there
"I… don't ^know," I said. | REG() | moi embarrassed * | cl | heartbeat@know
And her face just ^fell. | STO() | red cry | cl .9 | heartbeat@fell
"That's what they all ^say," she said. And she walked away, down aisle two. | STO() | red r180 sad walk | full | heartbeat@say ; tick@two
I felt ^awful. | REG() | moi sad | cl | heartbeat@awful

"Number four," I read. "At two o'clock, the music plays backwards. ^Dance." | LST("4. AT 2:00", "THE MUSIC PLAYS", "BACKWARDS. DANCE.") | | at 0,1.6,-1 3.2 | tick@four ; magic@backwards ; boing@Dance
And the music went… I can't even do ^it. It was like a duck falling down the stairs. | REG() | moi confused | cl | magic@music ; boing@duck ; boing@stairs
So I ^danced. | STO() | moi embarrassed dance | full | pop@danced ; boing
And out of all the aisles, everybody came out, and ^they danced, too. | STO() | nof@-.55 dance ; cap@.55 happy dance | two 1.1 | pop@aisles ; confetti@danced
It was actually pretty ^fun. | STO() | moi laugh dance | up | confetti@fun ; pop
And then the music stopped. And everybody looked up at the ^signs. | STO() | cap@-.5 scared ; nof@.5 | two | thud@stopped ; heartbeat ; sting@signs
Aisle four. Aisle five. Aisle ^six. | AI(6) | | at 0,1.8,-2.9 5 | tick@four ; tick@five ; tick@six
And they all ^ran. | STO() | cap scared run | up | thud@ran ; shake@ran
And I turned around. Aisle ^seven. | A7() | | at 0,1.7,-2.9 5 | heartbeat@around ; sting@seven ; shake@seven
''', '''
"Number five. There are six aisles. If you see seven, ^don't." | LST("5. THERE ARE", "SIX AISLES.", "IF YOU SEE 7, DON'T.") | | at 0,1.6,-1 3.2 | tick@five ; thud@don't
Don't ^what? It didn't say. It just said don't. | REG() | moi scared * | cl | heartbeat ; boing@what
It was dark in there. The lights didn't go that ^far. | A7() | | at 0,1.5,-3 4 | heartbeat@dark ; creak@far
And something ^rolled out. | A7(B(0.2, -1.2, 0.34, 0.34, 0.4, 0, "#c8202e")) | | at 0,0.7,-1.4 3.2 | tick@something ; tick@rolled ; tick
It was a can of soup. The label just said: ^TOBY. | CL(B(0, -1.0, 1.5, 1.8, 0.9, 0.5, "#c8202e"), B(0, -0.53, 1.5, 0.8, 0.05, 0.95, "#f8f0dc"), TXT("TOBY", 0, -0.48, 1.35, 1.3, 0.42, "#14141c"), B(0, -1.0, 1.6, 0.1, 1.0, 2.3, "#aab2c0")) | | at 0,1.4,-1 3 | thud@soup ; sting@TOBY
Then the loudspeaker went, ^crackle. | STO() | moi scared look_around | up | click@crackle ; heartbeat
"Toby," it said. "Toby to aisle seven, please." It was my ^mom's voice. | REG() | moi shocked | cl | chime@Toby ; heartbeat@seven ; sting@voice
"Number six," I read, really fast. "If somebody says your name on the loudspeaker, it's not for ^you." | LST("6. YOUR NAME ON", "THE LOUDSPEAKER", "IS NOT FOR YOU.") | | at 0,1.6,-1 3.2 | tick@six ; heartbeat@loudspeaker ; thud@you
"Toby, honey. I made ^pancakes." | A7(*eyes(0, -4.0, 1.7, "#ffe040", 0.8)) | | at 0,1.6,-3.6 4.2 | chime@honey ; sting@pancakes
My mom can't ^cook. She burned a salad once. | REG() | moi bored | cl | boing@cook ; boing@salad
"There are pancakes, and the lights are nice," it said. "And nobody ever has to go ^home." | A7(*eyes(0, -3.8, 1.8, "#ffe040", 1.1)) | | at 0,1.6,-3.6 3.6 | heartbeat@nice ; sting@home

Three ^thirty-three. | REG(B(0, -0.5, 1.4, 0.6, 0.1, 1.05, "#14141c"), TXT("3:33", 0, -0.44, 1.36, 1.1, 0.4, "#ff4a3a")) | | at 0,1.35,-0.6 2.8 | bell@Three ; tick ; heartbeat
And somebody started banging on the front ^door. | GLS() | man@0,-3.0 scared knock | at 0,1.4,-2.6 4.2 | thud@banging ; thud ; thud@door
It was a man in a tie. He had a name tag on. ^MANAGER. | GLS() | man@0,-3.0 scared * | at 0,1.6,-2.8 2.8 | tick@tie ; ding@MANAGER
"Oh, thank ^goodness," I said. | REG() | moi happy * | cl | chime@goodness
And I looked at the ^list. | REG() | moi worried | cl .9 | heartbeat ; heartbeat@list
"Number eight. The manager never comes in at night. If he does, lock the ^door." | LST("8. THE MANAGER NEVER", "COMES IN AT NIGHT.", "IF HE DOES,", "LOCK THE DOOR.", red=(0, 1, 2, 3)) | | at 0,1.6,-1 3.2 | tick@eight ; heartbeat@night ; sting@door
So I ^locked it. | GLS() | moi@0,-1.9 r180 determined reach | full | click@locked ; thud
And he put his hands on his ^head. | GLS() | man@0,-3.0 cry | at 0,1.6,-2.8 2.8 | heartbeat@hands ; sting@head
''', '''
You couldn't hear him, through the glass. He was yelling ^something. | GLS() | man@0,-3.0 scared * | at 0,1.6,-2.8 2.8 | heartbeat@hear ; thud@yelling
Behind me, the lights were going out. One by ^one. | STO()/DARK | moi scared | up | click@lights ; click@One ; click@one ; heartbeat
He took a piece of paper out of his pocket. He wrote on it. He held it up against the ^window. | GLS() | man@0,-3.0 scared hold_up | at 0,1.5,-2.8 3.4 | tick@paper ; tick@wrote ; thud@window
"WHO WROTE NUMBER ^EIGHT?" | CL(B(0, -1.0, 2.2, 1.7, 0.05, 0.65, "#ffffff"), TXT("WHO WROTE", 0, -0.95, 1.85, 2.0, 0.34, "#14141c"), TXT("NUMBER 8?", 0, -0.95, 1.3, 2.0, 0.34, "#14141c")) | | at 0,1.5,-1 2.9 | thud@WHO ; sting@EIGHT
I looked at the ^list. | REG() | moi confused | cl | heartbeat@list
One. Two. Four. Five. Six. They were in ^blue. In really neat handwriting. | LST("1. SMILE", "2. CAPTAIN", "4. DANCE", "5. SIX AISLES", "6. LOUDSPEAKER") | | at 0,1.6,-1 3.2 | tick@One ; tick@Two ; tick@Four ; tick@Five ; tick@Six
Three. Eight. ^Nine. | LST("3. THE LADY IN RED", "8. THE MANAGER", "9. ...", red=(0, 1, 2)) | | at 0,1.6,-1 3.2 | thud@Three ; thud@Eight ; sting@Nine
In red. And the letters were all ^scratchy. Like they were written by something that doesn't have fingers. | REG() | moi shocked | cl .9 | heartbeat@red ; creak@scratchy ; sting@fingers
And number seven was crossed out. Somebody had really, ^really crossed it out. | LST("6. LOUDSPEAKER", "7. NEVER TRUST", "8. THE MANAGER", red=(2,), cut=(1,)) | | at 0,1.6,-1 3 | tick@seven ; creak@crossed ; creak@really
I held it up to the ^light. | REG() | moi@0,-1.6 worried hold_up | up | magic@light ; heartbeat
"Number seven," it said. "Never trust the rules in ^red." | LST("7. NEVER TRUST", "THE RULES IN RED.") | | at 0,1.6,-1 3 | heartbeat@seven ; sting@red ; shake@red

I ran to the door. I turned the ^key. | GLS() | moi@0,-1.9 r180 scared run | full | thud@ran ; click@key
And the bell ^rang. | STO()/DARK | | at 0,1.8,-3 4.6 | bell@rang ; heartbeat
^Ding. | A7() | | at 0,1.6,-3 4.4 | bell@Ding
^Ding. | A7(*eyes(0, -4.0, 1.9, "#ffe040", 1)) | | at 0,1.6,-3 3.8 | bell@Ding ; heartbeat
^Ding. | A7(*eyes(0, -3.6, 1.9, "#ffe040", 1.4)) | | at 0,1.6,-3 3.2 | bell@Ding ; sting
"Number nine," said a voice in the dark. "When the bell rings three times, go to aisle ^seven. Take the list with you." | A7(*eyes(0, -3.4, 1.9, "#ffe040", 1.6)) | | at 0,1.8,-3.2 2.8 | heartbeat@dark ; thud@three ; sting@seven ; shake@list
And my foot took a ^step. I didn't ask it to. | STO()/DARK | moi shocked tiptoe | full | thud@step ; sting
''', '''
You've got to do what's on the list. That's how it ^works. In that store, if it's written down, it's true. | A7() | moi scared walk | full | heartbeat@list ; thud@works ; sting@true
Left foot. Right ^foot. | A7() | moi scared walk | up | thud@Left ; thud@Right
"That's ^it," said the voice. "Good boy. It's the rule." | A7(*eyes(0, -3.6, 1.9, "#ffe040", 1.6)) | | at 0,1.8,-3.2 3 | heartbeat@it ; sting@rule
Aisle seven doesn't sell ^food. | A7() | | at -1.6,1.4,-3 2.8 | heartbeat@seven ; sting@food
It's ^aprons. Green ones. All folded up. With the name tags still on. | dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#1a1c26", wall_texture="plaster", floor="#3a3e4a", pieces=[*[B(0, -2.2, 3.6, 0.07, 0.7, 0.55 + 0.75 * j, "#4a505e") for j in range(3)], *[z for j, r in enumerate((("BILLY", "ROSA", "SAM"), ("JO", "PETE", "DAN"))) for i, n in enumerate(r) for z in (B(-1.15 + 1.15 * i, -2.1, 0.9, 0.42, 0.5, 0.62 + 0.75 * j, "#2a8a4a"), B(-1.15 + 1.15 * i, -1.84, 0.7, 0.26, 0.03, 0.7 + 0.75 * j, "#ffffff"), TXT(n, -1.15 + 1.15 * i, -1.81, 0.84 + 0.75 * j, 0.62, 0.17, "#14141c"))]])/INDOOR_COOL | | at 0,1.2,-2 3.4 | creak@aprons ; tick@Green ; sting@name
Billy. Rosa. Sam. Jo. ^Pete. | dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#1a1c26", wall_texture="plaster", floor="#3a3e4a", pieces=[*[B(0, -2.2, 3.6, 0.07, 0.7, 0.55 + 0.75 * j, "#4a505e") for j in range(3)], *[z for j, r in enumerate((("BILLY", "ROSA", "SAM"), ("JO", "PETE", "DAN"))) for i, n in enumerate(r) for z in (B(-1.15 + 1.15 * i, -2.1, 0.9, 0.42, 0.5, 0.62 + 0.75 * j, "#2a8a4a"), B(-1.15 + 1.15 * i, -1.84, 0.7, 0.26, 0.03, 0.7 + 0.75 * j, "#ffffff"), TXT(n, -1.15 + 1.15 * i, -1.81, 0.84 + 0.75 * j, 0.62, 0.17, "#14141c"))]])/INDOOR_COOL | | at -.2,1.2,-2 2.8 | tick@Billy ; tick@Rosa ; tick@Sam ; tick@Jo ; tick@Pete
And one that was ready, but it was still ^empty. "Dan." | CL(B(0, -1.0, 2.0, 1.5, 0.5, 0.7, "#2a8a4a"), B(0, -0.72, 1.5, 0.7, 0.04, 1.1, "#ffffff"), TXT("DAN", 0, -0.68, 1.47, 1.2, 0.46, "#14141c"))/INDOOR_COOL | | at 0,1.4,-1 2.6 | heartbeat@ready ; sting@empty ; shake@Dan
"He's ^sick," I said. "You can't have him." | A7() | moi angry * | cl | thud@sick
"I know," said the voice. "So I'll take the ^tall one." | A7(*eyes(0, -3.4, 1.9, "#ffe040", 1.7)) | | at 0,1.8,-3.2 2.6 | heartbeat@know ; sting@tall
Okay. That's when I stopped being proud of ^that. | A7() | moi embarrassed | cl | boing@that

"Please," I said. "I've got school on ^Monday." "Not anymore," said the voice. | A7() | moi cry * | cl | heartbeat@Please ; sting@anymore
My feet kept going. But my hands were still ^mine. | A7() | moi scared look_around | up | thud@feet ; ding@hands
And I had the ^list. | A7() | moi determined hold | up | heartbeat ; chime@list
If it's written down, it's ^true. | A7() | moi amazed | cl .9 | ding@written ; magic@true
I needed a pen. I went through my ^pockets. Keys. Three seashells. A crab. | A7() | moi scared | up | click@Keys ; pop@seashells ; boing@crab
No ^pen. | A7() | moi shocked | cl | thud@pen
"Nobody ever has a ^pen," said the voice. It sounded really happy about it. | A7(*eyes(0, -3.3, 1.9, "#ffe040", 1.9)) | | at 0,1.8,-3.2 2.4 | heartbeat@pen ; sting@happy
And right there, on the last ^shelf, before the dark… | A7() | moi worried | cl | heartbeat@shelf ; heartbeat@dark
^Ketchup. | CL(B(0, -1.0, 0.8, 1.5, 0.6, 0.5, "#e02a24"), B(0, -1.0, 0.45, 0.3, 0.4, 2.0, "#e02a24"), B(0, -1.0, 0.3, 0.3, 0.3, 2.3, "#ffffff"), B(0, -0.68, 0.7, 0.6, 0.04, 0.85, "#ffffff"), TXT("KETCHUP", 0, -0.64, 1.15, 0.64, 0.16, "#e02a24")) | | at 0,1.5,-1 2.9 | ding@Ketchup ; chime
''', '''
I grabbed it. I squeezed. ^Pfffrt. | A7() | moi determined hold | up | pop@grabbed ; boing@Pfffrt
"What are you ^doing?" said the voice. | A7(*eyes(0, -3.4, 1.9, "#ffe040", 1.7)) | | at 0,1.8,-3.2 2.8 | heartbeat@doing
"Number ^ten," I said. | A7() | moi determined * | cl | thud@ten
"There ^isn't a number ten!" | A7(*eyes(0, -3.2, 2.0, "#ff8a3a", 2)) | | at 0,1.9,-3.2 2.6 | shake@number ; sting@ten
"There is ^now." | LST("10.", red=(0,)) | | at 0,1.6,-1 2.8 | heartbeat ; ding@now
It came out of the dark. It was as tall as the ^ceiling. It didn't have any fingers. | A7(B(0, -3.4, 2.4, 3.6, 0.8, 0, "#2a2440"), *eyes(0, -2.9, 2.05, "#ffe040", 1.6), *[B(sx * (1.3 + .1 * i), -3.0 + .2 * i, 0.3, 0.9, 0.3, 1.6 - .5 * i, "#2a2440", rz=sx * 20) for sx in (-1, 1) for i in range(3)]) | | at 0,1.8,-3 5.4 | thud@dark ; shake@ceiling ; sting@fingers
And I wrote it, as big as I ^could: "Aisle seven works here ^now." | LST("10. AISLE 7", "WORKS HERE NOW.", red=(0, 1)) | | at 0,1.6,-1 3 | tick@wrote ; pop@Aisle ; thud@works ; ding@now
And it ^stopped. | A7(B(0, -3.4, 2.4, 3.6, 0.8, 0, "#2a2440"), *eyes(0, -2.9, 2.05, "#ffe040", 1.6)) | | at 0,1.8,-3 3.6 | thud@stopped ; tick
It looked down. It was wearing an ^apron. | A7()/INDOOR_COOL | thg confused | full 1.1 | pop@apron ; boing
"What," it said. "What did you… Would you like a ^bag with that?" | A7()/INDOOR_COOL | thg shocked * | cl | heartbeat@What ; boing@bag
It put its hand on its ^mouth. | A7()/INDOOR_COOL | thg embarrassed | cl .9 | boing@mouth ; chime

All the lights came back ^on. | STO() | moi amazed look_around | up | click@lights ; chime@on ; flash@on
And behind it, somebody ^coughed. | A7() | moi shocked | cl | heartbeat ; tick@coughed
They came out one by one. Rosa. Sam. Jo. Pete. In their ^aprons. | STO() | clk@-.45 confused ; lea@.45 confused | two | chime@one ; tick@Rosa ; tick@Sam ; tick@Jo ; hearts@aprons
And last, there was a boy. He was about my ^age. | STO() | bil worried | full | heartbeat@boy ; chime@age
"Is it still ^Tuesday?" he said. "I just went to get the milk." | STO() | bil confused * | cl | tick@Tuesday ; heartbeat ; sting@milk
His name tag said: ^Billy. Hired in nineteen seventy-four. | CL(B(0, -1.0, 2.2, 1.1, 0.06, 0.95, "#ffffff"), B(0, -1.02, 2.36, 1.26, 0.04, 0.87, "#2a8a4a"), TXT("BILLY", 0, -0.94, 1.72, 1.8, 0.36, "#2a3a8a"), TXT("SINCE 1974", 0, -0.94, 1.25, 1.8, 0.24, "#2a3a8a")) | | at 0,1.5,-1 2.6 | tick@Billy ; sting@Hired
It was the same neat, blue ^handwriting. | STO() | moi shocked | cl | heartbeat@neat ; ding@handwriting
"You wrote the ^list," I said. | STO() | moi amazed * | cl | chime@list
"I wanted to help the next ^kid," said Billy. | STO() | bil sad * | cl | hearts@kid
"Excuse ^me." | STO() | red sad hold | up | heartbeat ; sting@Excuse
"Could you tell me where the milk ^is?" | STO() | red sad * | cl .9 | heartbeat@milk
And I got it. I got why that rule was in ^red. | STO() | moi cry | cl | heartbeat@why ; hearts@red
''', '''
"Yes, ma'am," I ^said. "It's right behind you." | STO() | moi love point * | up | chime@said ; hearts@behind
She turned ^around. | STO() | red shocked | cl | heartbeat@turned ; heartbeat@around
"^Mom?" said Billy. | STO() | bil cry * | cl | hearts@Mom
She'd sent him out for ^milk. On a Tuesday. In nineteen seventy-four. And she's been coming in every night, ever since, to look for him. | STO() | red cry | cl .9 | heartbeat@milk ; heartbeat@Tuesday ; heartbeat@night ; hearts@look
"I'm so ^sorry," said Billy. "They were out of the two percent." | STO() | bil cry hug * | cl | boing@percent ; hearts@sorry
She laughed. And she didn't let ^go of him. Not even to get her basket. | STO() | red@.45 cry hug ; bil@-.45 love hug | two | hearts@laughed ; hearts@go ; chime

I ^unlocked the door. The manager fell in. | GLS() | man@0,-1.3 scared fall | full | click@unlocked ; thud@fell
"I've been locked out of my own store for ^thirty years," he said. "It keeps writing that rule." | GLS() | man cry * | cl | boing@thirty ; sting@rule
And then it was six o'clock, and the sun came ^up. | OUT()/MORNING | | at 0,1.6,-3 6 | bell@six ; chime@up
Aisle seven still works ^there. It does mornings. | STO() | thg proud hands_hips | full 1.1 | ding@there ; pop@mornings
It's really good. It can reach the top ^shelf. | STO() | thg happy reach | up | boing@shelf
It was employee of the ^month. It cried. | STO(B(1.5, -2.6, 1.0, 1.2, 0.06, 1.3, "#e8c23a"), B(1.5, -2.56, 0.8, 0.95, 0.04, 1.42, "#22242e"), glow(1.35, -2.52, 0.1, 0.1, 0.03, 1.95, "#ffe040", 1.4), glow(1.65, -2.52, 0.1, 0.1, 0.03, 1.95, "#ffe040", 1.4)) | thg@-.3 cry | up | confetti@employee ; hearts@cried
The Captain comes on Fridays. He asked about the ^crab. The crab's fine. The crab's called Kevin. | STO() | cap happy wave | up | tick@Captain ; click@crab ; boing@Kevin
And Dan got better. "Did anything ^happen?" he said. | HAL() | dan confused * | cl | tick@better ; heartbeat@happen
"Nope," I said. "It was ^quiet." | HAL() | moi smug * | cl | boing@Nope ; tick@quiet

But last night, I took out the list, to throw it ^away. | HAL()/NIGHT | moi happy hold | up | heartbeat@list ; tick@away
And there was a number ^eleven. | LST("11.") | | at 0,1.6,-1 2.8 | sting@eleven ; heartbeat
It was in blue. It was in ^my handwriting. And I didn't write it. | HAL()/NIGHT | moi shocked | cl | heartbeat@blue ; sting@write
"Number eleven. If somebody's ^watching this, don't turn around." | LST("11. IF SOMEBODY'S", "WATCHING THIS,", "DON'T TURN AROUND.") | | at 0,1.6,-1 3 | tick@eleven ; heartbeat@watching ; sting@turn ; shake@around
Subscribe. And tell me: did ^you turn around? | A7(*eyes(0, -3.4, 1.8, "#ffe040", 1.6)) | | at 0,1.8,-3.2 3 | "DID YOU TURN AROUND?"@did ; heartbeat ; sting@around
''']
run = chapters("market", CH, "In this town, the night shift has 9 rules 🛒 | Full Story")
