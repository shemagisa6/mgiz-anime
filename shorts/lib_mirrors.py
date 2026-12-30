import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
from lib_story import pframe
star({"skin": "#f7d8b8", "shirt": "#3a6ad8", "shirt_detail": "hoodie", "pants": "#4a4a56", "shoes": "#e8503a", "hair": {"style": "swoop", "color": "#d8a040", "color2": "#e8b860"}}, ("#d8a040", "bob", "#c84a5a"),
     nina={"skin": "#8d5a3a", "shirt": "#f0a030", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#2a4a6a", "shoes": "#f4f4f4", "hair": {"style": "afro", "color": "#1c100c"}, "kid": True},
     rosie={"skin": "#f7d8b8", "shirt": "#7a5aa8", "shirt_detail": "collar", "dress": "#7a5aa8", "hair": {"style": "bun", "color": "#a8622a"}, "kid": True},
     k1={"skin": "#c68a5a", "shirt": "#d8a83a", "pants": "#33415c", "hair": {"style": "curly", "color": "#1a1a1a"}, "kid": True},
     k2={"skin": "#f7d8b8", "shirt": "#7ab05a", "shirt_detail": "stripes", "pants": "#4a3a5a", "hair": {"style": "bob", "color": "#d8a040"}, "kid": True},
     k3={"skin": "#8d5a3a", "shirt": "#b04a7a", "pants": "#2a2a3a", "hair": {"style": "ponytail", "color": "#1a1010"}, "kid": True})
_g = "#a8d8ff"
CAST["pale"] = dict(CAST["moi"], skin="#c8dcf0", shirt="#8ab0d8", hands=_g, pants="#8a9ac0"); CAST["verre"] = dict(CAST["moi"], skin=_g, shirt=_g, hands="#d8f0ff", pants=_g, shoes=_g, hair={"style": "swoop", "color": "#8ab8e0"})
CAST["fete"] = dict(CAST["moi"], hat={"type": "party", "color": "#ff5aa8"})
CAST["vieux"] = dict(CAST["maire"], hair={"style": "side", "color": "#d8d8e0"}, mustache="#d8d8e0")
def mir(*p, wall="#5a6a9a", night=True, **k): return dict(type="room", style="home", furnish=False, night=night, wall=wall, window_x=30, pieces=pframe(wood="#8a4a24", mat="#f0c860", hw=0.585, hh=0.315) + list(p), **k)  # what a mirror shows (camera MC)
MC = PCAM
def gm(x=0, z=-4.4, a=2.6, h=3.4, dark=False, y=0.25, glowing=0.35):  # a mirror on the wall
    return [B(x, z, a + 0.25, h + 0.25, 0.08, y, "#c8a83a"), dict(type="box", at=[x, z + 0.05], w=a, h=h, d=0.03, y=y + 0.12, color="#101018" if dark else _g, **({} if dark else {"glow": glowing}))]
def TH(*p, **k): return R("hall", P("candle", -2.6, -3.9), P("candle", 2.6, -3.9), *p, night=True, bare=True, window_x=30, **k)  # the town hall at night
def closet(n=6):  # the closet of the little mirrors, a child in each
    o = [B(0, -4.25, 5.2, 3.6, 0.2, 0.1, "#4a2a1a")]
    for r in range(3):
        for i in range(n):
            x, y = -2.05 + i * 0.82, 0.3 + r * 1.1
            o += [B(x, -4.1, 0.66, 0.9, 0.06, y, "#c8a83a"), glow(x, -4.05, 0.52, 0.76, 0.03, y + 0.07, _g, 0.3), B(x, -4.02, 0.24, 0.24, 0.03, y + 0.44, ["#f2c79b", "#c68a5a", "#f7d8b8", "#8d5a3a"][(i + r) % 4]), B(x, -4.02, 0.28, 0.08, 0.04, y + 0.64, ["#3a2214", "#1a1a1a", "#d8a040"][(i * 2 + r) % 3]), B(x, -4.02, 0.34, 0.32, 0.03, y + 0.1, ["#d8a83a", "#7ab05a", "#b04a7a", "#4a7ad8"][(i * 2 + r) % 4])]
    return o
def GL(*p, **k): return dict(type="room", style="hall", furnish=False, wall="#8ab0e0", wall_texture="plaster", floor="#a8c8f0", night=False, window_x=30, pieces=[glow(x, -4.2, 0.9, 3.0, 0.04, 0.5, "#d8ecff", 0.4) for x in (-2.8, -1.4, 0, 1.4, 2.8)] + list(p), **k)  # inside the mirror
def CAVE(*p): return dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=[P("crate", -2.2, -3.4), P("barrel", 2.2, -3.6), P("crate", 2.8, -2.6), *p])
def bench(*p, **k): return place(P("bench", 0, -0.8), *p, **k)
LOOKS = {"mir": "INDOOR_COOL", "TH": "DARK", "GL": "SNOW", "CAVE": "DARK", "bench": "DAY_SUN"}
ZS = {"bench": 0.0, "mir": -2.4, "GL": -2.0, "CAVE": -2.2, "TH": -2.2}
CH = ['''
In this town, mirrors don't show you today. They show you ^tomorrow. | mir() | moi@0,-2.4 surprised | MC | hook "TOMORROW" ; chime ; sting@tomorrow
So every morning, everybody checks their ^mirror. | wall("#d8e0f0", *gm(0, -4.4, 1.6, 2.2, y=0.8)) | prof@-.9,-3.0 smile r150 | at 0,1.7,-3.8 4.0 | tick
The baker looks to see if he'll ^burn his bread. | mir(wall="#8a5a4a") | boulanger@0,-2.4 sad h=bread | MC | thud@burn ; dust
Grandma Rose looks to see if she'll need her ^umbrella. | mir() | mamie@0,-2.4 angry | MC | rain ; tick
My best friend Nina looks at her ^grades. | mir() | nina@0,-2.4 cry h=letter | MC | boing@grades
If she's crying in the mirror, she studies all ^night. | LIT(P("table", 0, -1.7, w=1.6, d=0.7), B(-0.4, -1.7, 0.4, 0.12, 0.3, 0.92, "#c83a3a"), B(0.35, -1.7, 0.4, 0.2, 0.3, 0.92, "#3a6ac8")) | nina@0,-2.4 determined | up | tick@studies

There's only one rule. You ^never cover a mirror. | place(*gm(0, -2.6, 1.6, 2.2)) | maire@1.2,-1.6 determined * point_up r-10 | at 0.5,1.7,-2.0 4.4 | sting@never
The mayor says that people who don't want to see tomorrow… ^disappear. | = | maire@1.2,-1.6 worried * | cl | heartbeat ; thud@disappear
Me, I ^love my mirror. | rue() | moi happy | up | chime
My name is Theo. And tomorrow, I turn ^ten. | rue() | moi proud hands_hips | cl | ding@ten
Yesterday, I saw myself with a giant ^cake. | mir(P("table", 0, -1.8, w=1.4, d=0.7), *cake(0, -1.75, 0.9)) | fete@0,-2.6 amazed cheer | MC | confetti ; chime@cake
Ten candles. Three layers. ^Chocolate. | = | fete@0,-2.6 love | MC | ding@Ten ; ding@Three ; chime@Chocolate

So this morning, I jumped out of ^bed. | R("home", P("bed", 0, -2.9), bare=True, wall="#a8c0d8", window_x=-2.4)/MORNING | moi@0,-1.6 happy jump | up | boing
I ran to my mirror. I looked at ^tomorrow. | wall("#a8c0d8", *gm(0, -4.4, 1.6, 2.2, y=0.8)) | moi@-.6,-3.0 happy r155 | at 0,1.6,-3.8 3.6 | thud@ran ; tick
And there was ^nobody. | mir() | | MC | sting ; shake
My room, yes. My ^bed. My blue hoodie, on the chair. | mir(P("bed", 0.4, -3.2), P("chair", -1.1, -2.6), B(-1.1, -2.6, 0.42, 0.36, 0.3, 0.6, "#3a6ad8")) | | MC | tick@bed ; heartbeat@chair
But not ^me. | wall("#a8c0d8") | moi shocked | cl | heartbeat ; sting@me
''', '''
I ran to the bathroom mirror. ^Nobody. | mir(wall="#8ac0c0") | | MC | thud@ran ; sting@Nobody
The hallway mirror. ^Nobody. | mir(wall="#a88a6a") | | MC | thud ; sting@Nobody
The back of a ^spoon. | KI(B(0.42, -2.2, 0.07, 0.5, 0.05, 1.05, "#c8d0d8"), B(0.42, -2.2, 0.24, 0.32, 0.06, 1.5, "#d8e0e8")) | moi@.0,-2.8 scared | cl | ding ; heartbeat
"^Mom!" | hall(1) | moi@0,-2.6 scared * | cl | tick
She came and stood next to me. In front of the big ^mirror. | wall("#d8c0b0", *gm(0, -4.4, 2.4, 3.0)) | maman@.5,-3.0 worried r170 ; moi@-.5,-3.0 scared r-170 | at 0,1.6,-3.6 4.2 | heartbeat
And in the mirror, tomorrow, she was sitting on my bed. All ^alone. | mir(P("bed", 0, -3.0)) | maman@0,-2.4 y.42 sad sit | MC | heartbeat ; sting@alone
She was holding my hoodie. And she was ^crying. | mir(P("bed", 0, -3.0), B(0, -2.0, 0.5, 0.4, 0.2, 1.0, "#3a6ad8")) | maman@0,-2.4 y.42 cry sit | MC | heartbeat@hoodie ; heartbeat@crying
Mom didn't say anything. She took a towel. And she ^covered the mirror. | wall("#d8c0b0", *gm(0, -4.4, 2.4, 3.0), B(0, -4.25, 2.6, 2.6, 0.06, 0.8, "#f4f4f8")) | maman@.6,-3.0 scared reach r160 | at 0,1.7,-3.8 4.0 | tick@towel ; thud@covered ; sting@mirror
"You don't leave this ^house," she said. "Not today. Not tonight." | hall(1) | maman scared * | cl | heartbeat@house ; tick@today ; tick@tonight

So I left the house. Through the ^window. | rue(P("house", 0, -3.4, w=3.4, d=2.4, color="#d8c0b0")) | moi@-0.6,-1.0 >0.8,0.4 determined tiptoe | full | creak ; boing@window
I had one day to understand ^why. | rue() | moi determined | cl | heartbeat
In the bakery window, tomorrow, Nina was sitting on our ^bench. By herself. | mir(P("bench", 0, -2.8), wall="#8ab8d8", night=False) | nina@0,-2.5 y.12 sad sit | MC | heartbeat@bench ; sting@herself
In the barber's window, there was a poster. With my ^picture on it. | mir(B(0, -2.6, 1.5, 1.7, 0.05, 0.6, "#f8f4e0"), B(0, -2.55, 0.5, 0.5, 0.05, 1.25, "#f7d8b8"), B(0, -2.54, 0.56, 0.18, 0.08, 1.68, "#d8a040"), B(-0.11, -2.51, 0.07, 0.1, 0.03, 1.48, "#1a1a1a"), B(0.11, -2.51, 0.07, 0.1, 0.03, 1.48, "#1a1a1a"), TXT("MISSING", 0, -2.5, 0.95, 1.3, 0.34, "#c8202c")) | | MC | tick@poster ; sting@picture
And one word. ^"Missing." | = | | MC | thud ; heartbeat@Missing

I sat down next to a ^puddle. | rue(B(0.5, 0.5, 1.4, 0.02, 0.9, 0, "#8ac0e8")) | moi@-.3,0 sad sit | up | tick
And in the puddle, there was a ^girl. | mir(wall="#4a6a8a") | rosie@0,-2.4 scared | MC | sting
I'd never seen her before. She was ^knocking on the water. From the inside. | mir(wall="#4a6a8a") | rosie@0,-2.0 scared knock | MC | thud@knocking ; thud@water ; thud@inside ; sting@inside
Her mouth was moving. No sound. But I could read her ^lips. | = | rosie@0,-1.9 scared * | MC | heartbeat
"Don't. Turn. ^Ten." | = | rosie@0,-1.6 scared * | MC | heartbeat@Don't ; heartbeat@Turn ; sting@Ten ; shake@Ten
''', '''
I told ^Nina everything. | bench() | moi@-.5 scared * ; nina@.5 worried | two | tick
She didn't laugh. She checked her watch. "You turn ten at ^midnight. We have six hours." | bench() | nina determined * | up | tick@watch ; heartbeat@midnight
"Who knows about ^mirrors?" "My grandpa." | bench() | moi think * | cl | ding@mirrors
Grandpa Joe closed his ^door. Then his curtains. Then his other curtains. | KIN() | papi worried * | up | thud@door ; tick@curtains Then ; tick@other
"There's one mirror that looks ^further," he whispered. "Further than tomorrow." | KIN() | papi scared * | cl | heartbeat ; sting@further
"It's in the town hall. The mayor keeps it under a black ^sheet." | TH(*gm(0, -4.4, 3.0, 3.6, dark=True), B(0, -4.2, 3.3, 3.7, 0.1, 0.1, "#14141c")) | | at 0,1.9,-4.0 5.0 | tick@hall ; sting@sheet
"Has anybody ever looked in it?" "One little girl. A long time ^ago." | KIN() | moi@-.5,-2.8 worried * ; papi@.5 sad | two | tick ; heartbeat@girl
"What ^happened to her?" | KIN() | moi scared * | cl | tick
Grandpa looked at the floor. "Nobody ^remembers." | KIN() | papi sad * | cl | heartbeat ; sting@remembers

At eleven o'clock, we were inside the town ^hall. | TH() | moi@-.5 scared tiptoe ; nina@.5 determined tiptoe | two | bell@eleven ; creak
It was cold. And the floor was so ^dusty, we left footprints. | TH(*[B(-0.6 + 0.35 * (i % 2), -0.4 - 0.45 * i, 0.16, 0.01, 0.28, 0, "#2a2a34") for i in range(8)]) | moi@-.4,-3.6 r180 scared ; nina@.5,-3.4 r180 scared | at 0,0.9,-2.6 4.6 | tick@cold ; dust@dusty
At the end of the room, there it ^was. | TH(*gm(0, -4.4, 3.0, 3.6, dark=True), B(0, -4.2, 3.3, 3.7, 0.1, 0.1, "#14141c")) | moi@-.6,-2.6 r170 ; nina@.6,-2.6 r-170 | at 0,1.7,-3.8 5.2 | heartbeat ; sting
"On three," said Nina. "One. ^Two." | = | nina@.5,-2.4 determined * ; moi@-.5,-2.4 scared | two | tick@One ; tick@Two
I pulled the ^sheet. | TH(*gm(0, -4.4, 3.0, 3.6)) | moi@-.6,-2.8 r170 shocked ; nina@.6,-2.8 r-170 shocked | at 0,1.8,-3.8 5.0 | magic ; flash ; thud@sheet

It wasn't tomorrow. It was a hundred ^years from now. | mir(P("house", -2.4, -5.0, w=1.8, d=1.4, color="#4a4a52", night=True), P("house", 2.4, -5.0, w=1.8, d=1.4, color="#52484a", night=True), wall="#3a3a4a") | | MC | sting@hundred ; dust
The town was empty. The houses were ^broken. There were no lights. | = | | MC | heartbeat@empty ; creak@broken
And in the middle of the square, there was one ^man. | = | maire@0,-3.4 r180 | MC | heartbeat ; sting@man
The mayor. In a hundred years. Not one day ^older. | = | maire@0,-3.0 r180 | MC | heartbeat@hundred ; sting@older
Then he turned around, in the ^mirror. | = | maire@0,-2.4 neutral | MC | creak ; shake@mirror
He looked right at me. And he ^smiled. | = | maire@0,-1.8 evil | MC | heartbeat ; sting@smiled
"I've been ^waiting for you," said a voice. | = | maire@0,-1.6 evil * | MC | heartbeat ; sting
But it didn't come from the mirror. It came from ^behind us. | TH() | moi@-.45,-2.0 shocked ; nina@.45,-2.0 shocked ; maire@0,-3.2 evil | at 0,1.6,-2.4 3.2 | sting@behind ; shake@behind
''', '''
The mayor closed the door. ^Click. | TH(P("door", 0, -4.2)) | maire@0,-3.0 smile | up | thud@door ; click@Click
"Ten years old," he said. "Do you know what that ^is, Theo?" | TH() | maire smile * | cl | tick ; heartbeat@is
"It's twenty-five thousand ^tomorrows. Give or take." | = | maire love * | cl .9 | chime@tomorrows
He opened a big ^closet. | TH(*closet()) | maire@1.9,-3.4 proud r-20 | at 0,1.7,-3.8 5.0 | creak ; sting@closet
It was full of little ^mirrors. | TH(*closet()) | | at 0,1.8,-4.0 4.0 | ding
And in every mirror, there was a ^kid. | TH(*closet()) | | at -0.4,1.9,-4.0 2.4 | heartbeat ; sting@kid
They were all ^knocking. | mir(wall="#4a6a8a") | k1@-.6,-2.2 scared knock ; k2@0,-2.4 scared knock ; k3@.6,-2.2 scared knock | MC | thud ; thud@all ; thud@knocking
"I ran out of my own tomorrows a long time ago," the mayor said. "So I use ^theirs." | TH(*closet()) | maire@0,-2.4 smug * | up | heartbeat ; sting@theirs

He took out one more mirror. It was ^empty. | TH(B(0, -1.45, 0.72, 0.92, 0.06, 0.62, "#c8a83a"), glow(0, -1.4, 0.58, 0.78, 0.03, 0.69, "#d8f0ff", 0.5)) | maire@0,-2.0 y.1 evil | at 0,1.6,-1.6 2.8 | ding ; heartbeat@empty
"At midnight, you turn ten. And then, you'll only have to look at ^yourself. Just once." | TH() | maire evil * | cl .85 | bell@midnight ; sting@once
"What if I ^don't look?" I said. | TH() | moi@0,-2.0 determined * | cl | tick
He laughed so hard, his hat ^shook. "Good luck. There are mirrors everywhere." | TH() | maire laugh laugh * | up | boing@laughed ; heartbeat@everywhere
Nina kicked him in the ^knee. | TH() | nina@-.5,-2.0 angry stomp ; maire@.5,-2.2 shocked | two | thud@knee ; shake@knee
We ^ran. | nrue() | moi@-0.4,0.2 >1.4,0.2 scared run ; nina@-1.4,-0.3 >0.4,-0.3 scared run | at 0.2,1.3,0 4.0 | thud ; thud

And that's when I understood what he ^meant. | nrue() | moi@0 shocked | cl | heartbeat
Shop windows. ^Mirrors. | nrue(P("shop", 0, -5.0)) | | at 0,1.8,-3.6 5.4 | sting
Puddles. ^Mirrors. | nrue(B(0, 0, 2.2, 0.02, 1.2, 0, "#6a9ac8"), B(-1.6, 0.8, 1.0, 0.02, 0.6, 0, "#6a9ac8")) | | at 0,0.2,0 3.0 | sting
A car door. A doorknob. A ^spoon. | KIN(B(0, -1.8, 0.1, 0.5, 0.05, 1.1, "#c8d0d8"), B(0, -1.8, 0.3, 0.4, 0.06, 1.55, "#d8e0e8")) | | at 0,1.5,-1.8 1.8 | tick@door ; tick@doorknob ; ding@spoon
"Close your ^eyes!" yelled Nina. "I'll be your eyes." | nrue() | nina@-.4 determined * reach ; moi@.4 scared | two | heartbeat@eyes ; chime@your eyes
So I closed them. And she held my ^hand. | nrue() | moi@-.4 sleepy ; nina@.4 determined reach r-20 | two | tick@closed ; heartbeat@hand
Forty-one minutes to ^midnight. | nplace(hour=11, minute=19) | | HORL | bell ; tick ; heartbeat@midnight
''', '''
My house was full of ^mirrors. So we went to Nina's. | nrue() | nina@-1.2,0 >0.8,0 determined walk ; moi@-2.0,-0.1 >0.0,-0.1 sleepy walk | at -0.2,1.3,0 4.0 | tick
Nina is ^fast. | KIN() | nina determined run | up | boing
She covered the windows. She covered the ^TV. | R("home", P("tv", 0, -3.4), B(0, -2.9, 2.2, 1.5, 0.1, 0.6, "#e8d8c0"), night=True, bare=True, wall="#8a7aa8") | nina@1.2,-2.4 determined r-140 reach | at 0,1.3,-3.0 4.0 | thud@windows ; thud@TV
She put the spoons in the ^freezer. | KIN() | nina proud * hands_hips | up | click@spoons ; boing@freezer
She even took her grandma's ^glasses. Off her face. | KIN() | mamie@.5 surprised ; nina@-.5 determined reach r30 | two | pop@glasses ; boing@face
"Sorry, Grandma. It's ^life or death." "It's always life or death with you." | = | mamie@.5 bored * ; nina@-.5 embarrassed | two | tick@death ; boing@always

At eleven fifty-five, we went down to the ^cellar. | CAVE() | nina@-.5 determined ; moi@.5 sleepy | two | bell@fifty-five ; creak@cellar
No windows. No water. Nothing that ^shines. | CAVE() | nina@0 determined look_around | up | tick@windows ; tick@water ; tick@shines
Nina blew out the ^candle. | CAVE(P("candle", 0.6, -2.0)) | nina@0,-2.4 determined | cl | dust ; click@candle
It was completely ^dark. | dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=eyes(-0.5, -2.2, 1.7, "#ffffff", 0.9) + eyes(0.5, -2.2, 1.7, "#ffffff", 0.9))/SPOOKY | | at 0,1.5,-2.2 3.0 | thud ; heartbeat
"Can I open my eyes ^now?" "Wait." | CAVE()/SPOOKY | moi@-.45 sleepy * ; nina@.45 worried | two | tick ; heartbeat@Wait
Three minutes. Two minutes. ^One. | nplace(hour=11, minute=59) | | HORL | tick@Three ; tick@Two ; heartbeat@One
Then the bells started to ^ring. | nplace(hour=12, minute=0) | | HORL | bell ; bell@bells ; bell@ring
Ten. Eleven. ^Twelve. | CAVE() | moi@-.45 scared ; nina@.45 scared | two | bell@Ten ; bell@Eleven ; bell@Twelve

I touched my face. I touched my ^arms. I was still there. | CAVE() | moi@0 amazed look_around | up | tick@face ; tick@arms ; chime@still
I was ten. And I was still ^there! | CAVE() | moi@0 happy cheer | cl | chime ; confetti
"We won!" yelled Nina. She lit the ^candle. She grabbed my shoulders. | CAVE(P("candle", 1.0, -2.6)) | nina@.4 happy r-25 reach * ; moi@-.4 happy r25 | two .95 | chime@won ; click@candle ; hearts
She was crying, she was so ^happy. | CAVE() | nina@0 cry | cl | heartbeat@happy
And I looked at her. Right in the ^eyes. | CAVE() | nina@0 happy | extreme | heartbeat ; sting@eyes
And in her eyes, very small, I saw ^myself. | dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=pframe(wood="#0c0c12", mat="#1c1c28", hw=0.4, hh=0.255)) | moi@0,-2.4 shocked | MC | heartbeat ; sting@myself
And right behind me, the mayor was ^waving. | = | moi@-.45,-2.2 shocked ; maire@.5,-2.8 evil wave | MC | sting@mayor ; shake@waving ; heartbeat@waving
''', '''
Eyes are ^mirrors, too. | CAVE() | nina@0 shocked | extreme | heartbeat ; sting@mirrors
My hands got cold. Then they got ^clear. Like glass. | CAVE() | pale@0 scared shiver | up | magic@cold ; magic@clear ; ding@glass
"^Theo!" Nina tried to hold me. Her fingers went right through. | CAVE() | nina@.4 shocked reach r-25 * ; verre@-.4 scared r25 | two | heartbeat ; sting@through
And I fell. Without ^moving. | CAVE()/SPOOKY | verre@0 shocked float | up | magic ; shake@moving
I woke up on the other side of the ^glass. | GL() | moi@0 worried sit | up | ding ; heartbeat@glass
Everything was white. Everything was ^quiet. | GL() | moi@0 scared look_around | full | heartbeat
There was a window in front of me. And behind the window, there was the mayor's ^office. | GL(*gm(0, -4.05, 2.4, 2.8, dark=True), B(0.3, -3.95, 1.0, 0.7, 0.05, 0.5, "#5a3a22"), glow(-0.6, -3.95, 0.08, 0.2, 0.05, 1.3, "#ffc040", 1.2)) | moi@-.5,-3.0 shocked r165 | at 0,1.6,-3.8 4.0 | sting
I ^knocked. I yelled. I kicked it. | mir(wall="#a8c8f0", night=False) | moi@0,-1.8 scared knock * | MC | thud@knocked ; thud@yelled ; thud@kicked

"Don't knock," said a voice. "It makes him ^happy." | GL() | moi@0 surprised | cl | sting@voice ; heartbeat@happy
It was the girl from the ^puddle. | GL() | rosie@0 sad | up | chime@girl
"I'm Rosie. I'm nine and three quarters. I've been here for sixty ^years." | GL() | rosie@.5 smile * ; moi@-.5 shocked | two | tick@Rosie ; sting@sixty
Behind her, there were ^kids. Dozens of them. | GL() | rosie@0,-1.8 sad ; k1@-1.1,-2.8 sad ; k2@1.1,-2.8 sad ; k3@-.5,-3.3 sad ; nk@.6,-3.4 sad | two 1.3 | heartbeat
"In here, there's no tomorrow," said Rosie. "It's always the same ^minute." | GL(P("clocktower", 2.6, -4.2, scale=0.5)) | rosie@0 sad * | cl | tick ; tick@same ; tick@minute
"I tried to warn ^you." "I know. I don't read lips very well." | GL() | moi@-.5 embarrassed * ; rosie@.5 bored cross_arms | two | tick ; boing@lips
She almost ^smiled. I think it was the first time in sixty years. | GL() | rosie@0 smile | cl | chime

I sat down. And I ^watched him. | GL() | moi@0 determined sit | up | heartbeat
The mayor was dancing in his office. He already looked ^younger. | TH() | maire happy dance | full .9 | boing@dancing ; magic@younger
He had mirrors on every wall. On the ceiling. On his ^desk. | TH(*gm(-2.2, -4.4, 1.4, 2.4), *gm(0, -4.4, 1.4, 2.4), *gm(2.2, -4.4, 1.4, 2.4)) | maire@0,-2.4 proud | at 0,1.8,-3.4 4.8 | ding@wall ; ding@ceiling ; ding@desk
But every time he walked past one… he closed his ^eyes. | TH(*gm(-2.2, -4.4, 1.4, 2.4), *gm(0, -4.4, 1.4, 2.4), *gm(2.2, -4.4, 1.4, 2.4)) | maire@-1.4,-2.8 >1.2,-2.8 sleepy walk | at 0,1.7,-2.8 4.2 | thud@walked ; sting@eyes
"Rosie. Why does he never ^look at himself?" | GL() | moi@-.45 think * r20 ; rosie@.45 surprised | two | heartbeat ; ding@himself
She opened her mouth. And then she ^closed it. | GL() | rosie@0 surprised | cl | tick
Because mirrors show ^tomorrow. | GL() | moi@0 amazed * | cl | chime ; sting@tomorrow
And he doesn't have ^one. | GL() | moi@0 smug | extreme | thud@one ; heartbeat
''', '''
I needed to talk to ^Nina. | GL() | moi@0 determined think | cl | ding
But mirrors don't carry ^sound. So I breathed on the glass. | mir(glow(0.34, 0.2, 0.4, 0.26, 0.01, 1.1, "#eef6ff", 0.25), wall="#a8c8f0", night=False) | moi@0,-1.8 determined * | MC | dust@breathed
And with my finger, I wrote one ^word. | mir(wall="#a8c8f0", night=False) | moi@0,-1.8 determined reach | MC | creak ; tick@word

On the other side, Nina was crying in front of her ^bathroom mirror. | wall("#8ac0c0", *gm(0, -4.4, 1.8, 2.0, y=1.0), night=True) | nina@-.5,-3.0 cry r160 | at 0,1.7,-3.8 3.6 | heartbeat
And she saw letters. Appearing. One by ^one. | mir(TXT("ROOLF", 0, -1.4, 1.3, 2.2, 0.7, "#ffffff"), wall="#4a6a8a") | | MC | tick@letters ; tick@Appearing ; ding@one
"Roolf?" she said. "Who's ^Roolf?" | wall("#8ac0c0", night=True) | nina@0 confused * | cl | boing@Roolf ; boing@Who's
It took her nine ^minutes. | wall("#8ac0c0", night=True) | nina@0 bored think | up | tick ; tick@nine ; tick@minutes
Then she turned her head. And she read it ^backwards. | mir(TXT("FLOOR", 0, -1.4, 1.3, 2.2, 0.7, "#ffd84a"), wall="#4a6a8a") | | MC | chime ; sting@backwards
"^Oh," said Nina. | wall("#8ac0c0", night=True) | nina@0 smug * | cl | ding

That night, somebody broke into the town ^hall. | nrue() | nina@-1.0,0 >0.8,0 determined tiptoe | up | creak ; tick
She didn't steal anything. She brought a ^mop. | TH(P("mop", 0.6, -2.0)) | nina@0,-2.4 determined | up | thud@mop
And a bucket. And eleven bottles of ^soap. | TH(P("bucket", 0.8, -1.8), *[B(-1.6 + 0.2 * i, -2.0, 0.12, 0.34, 0.12, 0, ["#5ab0f0", "#f06aa0", "#5ac85a"][i % 3]) for i in range(8)]) | nina@.2,-2.4 determined sweep | full | tick@bucket ; pop@eleven ; bubbles
She mopped until the ^sun came up. | TH(P("bucket", 1.2, -2.0))/MORNING | nina@0,-2.4 sleepy sweep | up | tick ; bell@sun ; bubbles

At eight o'clock, the mayor walked in. He was ^singing. | R("hall", bare=True) | maire@0,-3.2 >0,-1.8 happy walk | up | bell@eight ; chime@singing
Nina was sitting in his ^chair. | R("hall", P("chair", 0, -2.8), bare=True) | nina@0,-2.7 y.12 smug sit cross_arms | up | sting
"Give me back my ^friend," she said. | = | nina@0,-2.7 y.12 angry sit * | cl | heartbeat@friend
He laughed. But he closed his eyes. "No, no, no. I know that ^trick. I'm not looking at your eyes, little girl." | R("hall", bare=True) | maire@0,-2.2 sleepy laugh * | up | boing@laughed ; tick@trick
"I'm not looking at any mirror. Ever. ^Again." | = | maire@0,-2.2 smug * | cl | tick@mirror ; tick@Ever ; thud@Again
"Okay," said Nina. "But mister? Your ^shoe is untied." | R("hall", P("chair", 0, -2.8), bare=True) | nina@0,-2.7 y.12 smile sit * | cl | tick@Okay ; ding@shoe
And he looked ^down. | R("hall", bare=True) | maire@0,-2.2 surprised bow | up | heartbeat ; sting@down ; shake@down
''', '''
The floor was so clean, you could see the ^ceiling in it. | R("hall", glow(0, -1.6, 5.0, 0.01, 4.0, 0.0, "#b8d8f0", 0.25), bare=True) | maire@0,-2.4 shocked bow | full | magic ; ding@ceiling
You could see the lamps. You could see the ^windows. | R("hall", glow(0, -1.6, 5.0, 0.01, 4.0, 0.0, "#b8d8f0", 0.25), bare=True) | | at 0,0.8,-2.6 4.4 | ding@lamps ; ding@windows
But you couldn't see ^him. | mir(wall="#8a5a5a") | | MC | heartbeat ; sting@him
"^No," he whispered. | R("hall", bare=True) | maire@0,-2.2 scared * | cl | heartbeat
His hands got old. Then his face got ^old. | R("hall", bare=True) | vieux@0,-2.2 scared shiver | cl .9 | magic@hands ; magic@face ; creak@old
A hundred years. Two hundred. ^Three. | = | vieux@0,-2.2 shocked | extreme | tick@hundred ; tick@Two ; thud@Three ; shake@Three
And his hat fell on the floor. ^Empty. | R("hall", B(0, -1.8, 0.62, 0.05, 0.58, 0, "#1a1a22"), B(0, -1.8, 0.42, 0.4, 0.4, 0.05, "#1a1a22"), B(0, -1.8, 0.43, 0.08, 0.41, 0.06, "#c8323a"), bare=True) | | at 0,0.5,-1.8 2.4 | thud ; dust ; heartbeat@Empty

Then every mirror in the room went ^crack. | TH(*closet()) | | at 0,1.8,-4.0 4.0 | creak ; ding@crack ; flash@crack ; shake@crack
And they opened. Like ^doors. | R("hall", P("door", -1.4, -4.2, open=0.8, glow="#d8f0ff"), P("door", 0.2, -4.2, open=0.8, glow="#d8f0ff"), P("door", 1.8, -4.2, open=0.8, glow="#d8f0ff"), bare=True) | k1@-1.3,-3.0 amazed ; k2@.2,-3.0 amazed ; k3@1.7,-3.0 amazed | two .8 | magic ; chime@doors
I fell right on top of ^Nina. | R("hall", bare=True) | moi@-.32,-2.2 happy hug r30 ; nina@.32,-2.2 cry hug r-30 | two .9 | thud ; hearts
"Roolf," she said. "^Seriously?" "I was in a hurry." | = | nina@.45,-2.2 bored * r-10 ; moi@-.45,-2.2 embarrassed shrug | two | boing@Roolf ; tick@hurry

Dozens of kids walked out into the ^sun. | place() | k1@-1.4 happy cheer ; k2@-.5 happy ; k3@.5 happy cheer ; nk@1.4 happy | two .75 | chime ; confetti
Some of them had parents waiting. Some of them had ^grandchildren. | place() | k1@-.5 surprised ; papi@.5 cry | two | heartbeat@parents ; boing@grandchildren
Rosie walked across the square. She stopped in front of Grandma ^Rose. | place() | rosie@-.5 amazed r40 ; mamie@.5 shocked r-20 | two | tick@walked ; heartbeat@Rose
They looked at each other for a long ^time. | = | mamie@.5 cry r-20 ; rosie@-.5 cry r40 | two .9 | heartbeat
"You got ^old, little sister," said Rosie. | place() | rosie@0 smile * | cl | chime@old ; heartbeat@sister
"You're ^late for dinner," said Grandma Rose. | place() | mamie@0 cry * | cl | heartbeat ; hearts@dinner

Since that day, mirrors only show ^today. | mir(night=False, wall="#a8c0d8") | moi@0,-2.4 smile | MC | chime
The baker burned his bread this morning. He was so ^surprised. | SHOP() | boulanger shocked h=bread | up | dust ; boing@surprised
Nina got a bad grade. She was ^amazed. | ECO() | nina@0 amazed h=letter | up | boing
And I had my cake. One day ^late. | KI(*cake(0, -1.9, 0.93, 0.9)) | fete@-.5 happy ; maman@.5 happy | two | chime@cake ; confetti
Last night, before bed, I looked in my ^mirror. It was just me. | mir(P("bed", 0.6, -3.4)) | moi@0,-2.4 smile | MC | tick@mirror ; chime@just
Ten years old. With all my ^tomorrows. | = | moi@0,-2.2 proud | MC | heartbeat ; chime@tomorrows
And then, very softly, somebody ^knocked. From the inside. | mir(P("bed", 0.6, -3.4), *eyes(0.55, -3.0, 1.9, "#ff5040", 1.0))/SPOOKY | moi@-.2,-2.2 shocked | MC | thud@knocked ; thud@inside ; sting@inside
So I covered it with a ^towel. That's allowed now. Subscribe if you just checked your mirror. | mir(B(0, 0.3, 2.0, 1.2, 0.02, 0.62, "#f4f4f8")) | | MC | thud@towel ; ding@allowed ; "CHECK YOUR MIRROR"@Subscribe
''']
CAST["nk"] = {"skin": "#e0a878", "shirt": "#e8e8f0", "shirt_detail": "stripes", "shirt2": "#5a8ad8", "pants": "#3a3a4a", "hair": {"style": "spiky", "color": "#5a3820"}, "kid": True}
run = chapters("mirrors", CH, "In this town, mirrors show you tomorrow 🪞 | Full Story")
