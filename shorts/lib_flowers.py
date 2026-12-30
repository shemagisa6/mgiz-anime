import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
BLK = {"type": "flower", "color": "#0a0a0c", "scale": 1.0}; PK = {"type": "flower", "color": "#f06aa0"}
star({"skin": "#e8b88a", "shirt": "#f0c030", "shirt_detail": "hoodie", "pants": "#3a4a7a", "shoes": "#f4f4f4", "hair": {"style": "curly", "color": "#2a1810", "color2": "#4a2c1c"}}, ("#2a1810", "long", "#3a8a7a"))
CAST["mom"] = dict(CAST["maman"], hat={"type": "straw"}); CAST["momf"] = dict(CAST["maman"], hat={"type": "flowers"}); CAST["momn"] = dict(CAST["maman"], hat={"type": "flowers", "black": True})
CAST["moin"] = dict(CAST["moi"], hat=BLK); CAST["moip"] = dict(CAST["moi"], hat=PK)
CAST["dad"] = dict(CAST["papa"], beard="#2a1810", hat=BLK, shirt="#8a8a94", pants="#4a4a54"); CAST["dadj"] = dict(CAST["papa"], shirt="#f4f4f8", shirt2="#4a90c8", hair={"style": "side", "color": "#2a1810"}); CAST["dadt"] = dict(CAST["dad"]); CAST["dadt"].pop("hat")
CAST["mairef"] = dict(CAST["maire"], hat={"type": "flowers"}); CAST["mairen"] = dict(CAST["maire"], hat=BLK); CAST["maire0"] = dict(CAST["maire"]); CAST["maire0"].pop("hat")
CAST["maire9"] = dict(CAST["maire0"], kid=True); CAST["maire9"].pop("mustache", 0); CAST["maire9"].pop("scarf", 0)
CAST["leaf"] = dict(CAST["lea"], hat=[{"type": "bow", "color": "#ffd84a"}, PK]); CAST["leaff"] = dict(CAST["lea"], hat={"type": "flowers"})
CAST["boulf"] = dict(CAST["boulanger"], hat=PK); CAST["papif"] = dict(CAST["papi"], hat={"type": "flower", "color": "#8a5ae0"}); CAST["proff"] = dict(CAST["prof"], hat=PK)
CAST["eleve"] = {"skin": "#c68a5a", "shirt": "#3d7be0", "shirt_detail": "collar", "pants": "#2a2a3a", "hair": {"style": "short", "color": "#1a1a1a"}, "kid": True, "hat": {"type": "flower", "color": "#ffffff"}}
CAST["cois"] = {"skin": "#f4cda8", "shirt": "#f4f4f8", "shirt_detail": "buttons", "shirt2": "#c8323a", "pants": "#2a2a3a", "hair": {"style": "side", "color": "#c8602a"}, "mustache": "#c8602a"}
CO = ["#f06aa0", "#e83a4a", "#a45ae8", "#f0a030", "#5ab0f0", "#ffffff"]
def fl(x, z, y=0, c="#f06aa0", s=1.0, stem=True):  # a flower anywhere (y = foot of the stem)
    h = 0.32 * s if stem else 0
    return ([B(x, z, 0.05 * s, h, 0.05 * s, y, "#3f8a3a")] if stem else []) + [B(x, z, 0.26 * s, 0.1 * s, 0.07, y + h + 0.08 * s, c), B(x, z, 0.1 * s, 0.26 * s, 0.07, y + h, c), B(x, z + 0.03, 0.09 * s, 0.09 * s, 0.07, y + h + 0.085 * s, "#f7d64a" if c != "#0a0a0c" else "#3a3a44")]
def many(x0, x1, z, y, n, s=1.0, stem=False, k=0): return sum([fl(x0 + (x1 - x0) * i / max(1, n - 1), z + 0.05 * (i % 2), y, CO[(i * 5 + k) % 6], s, stem) for i in range(n)], [])
def ATT(*p, **k): return VIDE(P("crate", -2.4, -3.8), P("crate", -1.7, -4.1, scale=0.8), P("barrel", 2.6, -3.9), P("chest", 2.0, -3.2), *p, **k)  # the attic
def OFF(*p, **k): return R("hall", P("banner", -2.6, -4.3, y=4.2, color="#5a2a5a"), P("banner", 2.6, -4.3, y=4.2, color="#5a2a5a"), *p, bare=True, **k)  # the mayor's office
def CELL(*p, n=4, **k):  # the cellar under the town hall: shelves of flowers in jars
    o = []
    for j in range(n):
        y = 0.35 + 0.75 * j; o.append(B(0, -4.2, 7.4, 0.08, 0.5, y, "#6a4a2c"))
        for i in range(10): x = -3.4 + 0.755 * i; o += [B(x, -4.1, 0.24, 0.2, 0.24, y + 0.08, "#a8d8e8")] + fl(x, -4.1, y + 0.2, CO[(i * 5 + j * 2) % 6], 0.95)
    return dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=[*o, *p], **k)
def jar(label, c="#f06aa0", *p):  # one jar with its label, close
    return dict(type="room", style="cave", furnish=False, night=True, window_x=30, pieces=[B(0, -2.0, 3.0, 0.1, 0.8, 0.9, "#6a4a2c"), B(0, -2.0, 0.5, 0.42, 0.4, 1.0, "#a8d8e8"), *fl(0, -2.0, 1.36, c, 1.5), B(0, -1.76, 1.7, 0.3, 0.03, 1.02, "#f4ecd8"), TXT(label, 0, -1.73, 1.17, 1.56, 0.2, "#2a2a3a"), *p])
JC = "at 0,1.5,-1.9 2.5"
def SQ(*p, **k): return place(B(0, -2.6, 4.4, 0.5, 1.8, 0, "#8a6240"), *p, **k)  # the square with a stage
def tower(n, x=0.0, z=-2.4, y=3.0): return sum([many(x - 0.5 + 0.03 * j, x + 0.5 - 0.03 * j, z + 0.1 * (j % 2), y + 0.24 * j, 5, 1.2, False, j) for j in range(n)], [])
LOOKS = {"ATT": "DARK", "OFF": "INDOOR_COOL", "CELL": "DARK", "jar": "DARK", "SQ": "DAY_SUN", "BARB": "INDOOR_WARM"}
def BARB(*p, **k): return R("home", B(0, -4.2, 1.6, 1.5, 0.08, 1.2, "#bfe0f0"), B(0, -4.25, 1.8, 1.7, 0.06, 1.1, "#c8323a"), P("counter", 0, -3.8, w=3.0), *p, bare=True, wall="#e8e0d0", **k)
ZS = {"SQ": 0.0, "CELL": -2.2}
CH = ['''
In this town, every time you lie, a flower grows on your ^head. | rue() | boulf@.9 embarrassed ; leaf@0 laugh laugh ; papif@-.9 worried | two | hook "DON'T LIE" ; pop@flower ; sting@head
A little ^pink flower. And everybody can see it. | rue() | boulf embarrassed | cl | pop ; ding@see
So here, nobody ^lies. Ever. | place() | mamie@-.9 proud ; prof@0 smile ; papi@.9 smile | two | tick@lies
The baker tells you when his bread is ^bad. | SHOP() | boulanger sad * h=bread | up | boing@bad
Grandma Rose tells everybody she ^hates their cooking. | KI(*cake(0.5, -1.9, 0.93, 0.8, 0)) | mamie angry * cross_arms | up | thud@hates
And at school, if you say the dog ate your homework, you go home with a ^daisy. | ECO() | eleve@.4 embarrassed ; prof@-.6 bored cross_arms | two | pop@daisy

My name is Max. I only got one flower in my whole ^life. | rue() | moi smile | up | tick
I told my best friend Lily that her drawing was ^pretty. | rue() | lea@.5 proud h=letter ; moip@-.5 embarrassed * | two | pop@pretty
She laughed for a ^week. | rue() | lea laugh laugh | cl | boing@laughed
Only one person never had a flower. Not one. In forty ^years. | place() | maire proud hands_hips | up | tick@Not one ; chime@years
The ^mayor. | = | maire | cl | sting
He says he's the most honest man in the ^world. And he always says it with his hat on. | place(P("statue", 0, -3.0)) | maire@0.9 proud point_up * | up 1.2 | chime@world ; heartbeat@hat on

But this isn't a story about the mayor. It's about my ^mom. | KI() | mom smile | up | tick
My mom wears a hat, ^too. In the house. At dinner. | KI(P("plate", 0, -1.9, y=0.96)) | mom@.5 smile ; moi@-.5 worried | two | tick@house ; tick@dinner
Even in ^bed. | LITH() | mom@0,-2.7 y.55 sleepy lie | bed | boing
She's worn it for three ^years. Since the night my dad left. | rue()/SUNSET | mom sad | up | heartbeat@night
"Where's Dad?" I always ask. "On a ^trip," she always says. "He'll be back soon." | KI() | mom@.5 smile * ; moi@-.5 sad * | two | tick@Where's Dad ; heartbeat@trip
Three years. Not one ^postcard. | rue(P("mailbox", 0.7, -0.6)) | moi@-.4 sad r25 | up | creak@postcard

So last night, I waited until she was ^asleep. | NOIR(P("door", 0, -4.2, open=0.6)) | moi@0,-3.2 determined tiptoe | up | creak ; tick@asleep
I walked in. I held my breath. And I lifted the ^hat. | LITH() | mom@0,-2.7 y.55 sleepy lie ; moi@-1.15,-2.5 r60 scared reach | at 0,1.2,-2.7 3.0 | heartbeat@breath ; creak@lifted
My mom's head was a ^garden. | LITH() | momf@0,-2.6 y.6 sleepy sit | up .9 | sting ; magic@garden ; shake@garden
Hundreds of flowers. A thousand times the same ^lie. | LITH() | moi@0,-1.8 shocked | cl | heartbeat@Hundreds ; sting@lie
''', '''
I stepped back. And I knocked over her ^lamp. | LITH(P("lamp_hand", 0.8, -2.0)) | moi@0,-1.8 shocked | up | thud@lamp ; shake@lamp
Mom woke up. She looked at me. Then she looked at the ^hat in my hand. | LITH() | momf@0,-2.4 y.42 shocked sit | up | sting ; heartbeat@hat
"Where is Dad?" I said. "The ^truth." | LITH() | moi@0,-1.7 determined * | cl | tick@Where ; heartbeat@truth
She opened her mouth. "Dad is… on a ^trip." | LITH() | momf@0,-2.4 y.42 sad sit * | cl | tick
And right there, a new flower ^grew. | LITH() | momn@0,-2.4 y.42 scared sit | cl .9 | creak@flower ; pop@grew ; sting@grew
But this one wasn't pink. It was ^black. | = | momn@0,-2.4 y.42 scared sit | at 0.05,2.3,-2.2 1.5 | sting@black ; shake@black
I'd never seen a black flower. Nobody ^has. | LITH() | moi@0,-1.7 shocked | cl | heartbeat

She hugged me so hard I could feel her heart. "Never ask me that ^again," she whispered. | LITH() | momn@.35,-2.0 cry hug r-30 * ; moi@-.35,-1.9 scared r30 | two .9 | heartbeat@heart ; heartbeat@again
"If you know, he'll know." "^Who?" | = | momn@.35,-2.0 scared r-30 * ; moi@-.35,-1.9 worried r30 * | two .9 | tick@Who ; heartbeat@he'll
She put her hat back on. And she turned off the ^light. | LITH() | mom@0,-2.4 y.42 sad sit | up | click@light ; tick@hat

The next morning, I was looking for a ^pencil. | KI() | moi@0,-2.8 bored look_around | up | tick
In the drawer, under the spoons, there was a ^letter. | KI(B(0, -1.85, 0.62, 0.02, 0.42, 0.97, "#fffdf0"), B(0, -1.85, 0.1, 0.03, 0.1, 0.97, "#c8202c")) | | at 0,1.0,-1.9 1.7 | creak@drawer ; ding@letter
Dad's handwriting. And at the top, a date. ^Yesterday. | paper(["YESTERDAY", "", "Don't tell him", "anything."], first="#c8202c") | | at 0,1.5,-1.0 2.6 | tick@handwriting ; sting@Yesterday
"Don't tell him anything. He can't know that I'm still in the ^house." | paper(["He can't know", "that I'm still", "IN THE HOUSE."]) | | at 0,1.5,-1.0 2.5 | heartbeat ; sting@house
Still. In the. ^House. | KI() | moi shocked | cl | thud@Still ; thud@In the ; thud@House ; shake@House

I looked ^everywhere. Under the beds. | LIT() | moi@0,-1.4 determined look_around | up | tick@everywhere ; thud@beds
In the closets. Behind the ^washing machine. | NOIR(P("cupboard", 0.6, -4.0, scale=1.3)) | moi@-.6,-3.0 determined reach r40 | up | creak@closets ; boing@washing
I even looked in the ^fridge. | KI() | moi embarrassed shrug | up | boing
^Nothing. | NOIR() | moi sad | up | thud
And that night, in bed, I heard it. Step. Step. ^Step. | LIT() | moi@0,-2.7 y.55 scared lie | bed | thud@Step ; thud@Step Step ; heartbeat@night
Not in the hall. Not outside. Right above my ^ceiling. | LIT() | moi@0,-2.4 y.42 scared sit | up | sting@ceiling ; dust@Right
But we live in a house with ^no upstairs. | rue(P("house", 0, -3.6, w=3.6, d=2.6, color="#d8b078"))/NIGHT | | at 0,2.6,-3.4 6.4 | heartbeat ; sting@upstairs
''', '''
At breakfast, I tried to sound ^normal. "Mom? Do we have an attic?" | KI() | moi@-.5 smile * ; mom@.5 neutral | two | tick ; heartbeat@attic
She didn't look up. ^"No." | KI() | mom worried * | cl | tick
And under her hat, something ^moved. | = | mom scared | extreme | pop@moved ; creak@hat

That night, I took a chair and a ^flashlight. | NOIR(P("chair", 0.7, -2.6)) | moi@-.3,-2.4 determined | up | tick@chair ; click@flashlight
In the hallway, one square of the ceiling was a ^different white. | NOIR(B(0, -4.2, 1.3, 1.1, 0.06, 2.5, "#f8f4e8"), B(0, -4.24, 1.4, 1.2, 0.06, 2.45, "#8a8478")) | moi@-.9,-3.2 amazed r140 | at 0,2.2,-3.6 4.2 | ding@different
I pushed. It ^opened. | NOIR(B(0, -4.2, 1.3, 1.1, 0.06, 2.5, "#06060a"), P("chair", -0.2, -3.5)) | moi@-.2,-3.5 y.6 determined hold_up r180 | at 0,2.3,-3.6 4.0 | creak ; dust
It smelled like dust. And ^flowers. | ATT(*many(-1.0, 1.0, -3.9, 0, 6, 0.9, True)) | | at 0,0.8,-3.8 3.4 | magic@flowers
And in the back, on an old mattress, there was a ^man. | ATT(B(0, -3.6, 2.2, 0.24, 1.0, 0, "#c8c0b0")) | dad@0,-3.4 y.05 sad sit | at 0,1.1,-3.4 4.4 | heartbeat ; sting@man
Long beard. Thin face. And on his head, one black ^flower. | ATT(B(0, -3.6, 2.2, 0.24, 1.0, 0, "#c8c0b0")) | dad@0,-3.4 y.05 shocked sit | up .8 | tick@beard ; tick@face ; sting@flower
"Max?" he said. "You got so ^tall." | = | dad@0,-3.4 y.05 cry sit * | cl .9 | heartbeat ; chime@tall
It was my ^dad. | ATT() | moi@0,-2.0 shocked | cl | chime

I don't know how long we ^hugged. | ATT() | dadt@.32,-2.4 cry hug r-30 ; moi@-.32,-2.4 cry hug r30 | two .9 | heartbeat ; hearts
Then he told me ^everything. | ATT() | dad@.5,-2.6 sad * r-15 ; moi@-.5,-2.4 worried r20 | two | tick
Dad used to be a barber. The best in ^town. | BARB() | dadj proud hands_hips | up 1.1 | chime
And every morning, at six o'clock, before anybody was awake, he went to see one ^client. | nrue()/MORNING | dadj@-1.0,0 >0.8,0 smile walk | up | bell@six ; tick@client
A client with a very tall ^hat. | OFF() | maire@0,-2.4 worried | up 1.1 | sting
And every morning, Dad cut the flowers off his ^head. | OFF() | mairef@0,-2.8 bored ; dadj@-1.0,-2.6 r60 worried reach | two | click ; sting@head ; magic@flowers
Dozens. Every ^day. For ten years. | OFF(*many(-2.2, 2.2, -2.0, 0, 12, 1.0, False), *many(-1.8, 1.8, -1.7, 0, 9, 1.0, False, 3)) | mairef@0,-2.8 smug cross_arms | at 0,1.3,-2.6 3.8 | click@Dozens ; click@day ; click@years

The mayor isn't the most honest man in the world. He's the biggest ^liar in town. | place() | maire proud wave | up | chime@honest ; thud@liar ; sting@liar
He just had a really good ^barber. | BARB() | dadj sad | cl | boing
''', '''
"One day, I told him I was done," Dad said. "I was going to tell ^everybody." | ATT() | dad sad * | up | heartbeat@everybody
The mayor put his hand on Dad's shoulder. "You have a nice little ^family," he said. | OFF() | maire@-.45,-2.6 smug * reach r40 ; dadj@.45,-2.6 scared r-20 | two .9 | tick@shoulder ; heartbeat@family ; sting@family
"It would be sad if they ^disappeared." | OFF()/DARK | maire@0,-2.4 evil * | cl .9 | sting ; shake
So that same night, Dad disappeared ^first. | rue()/NIGHT | dadj@-1.2,0 >1.0,0 scared run | up | thud ; heartbeat
And Mom started to ^lie. Every day. To everyone. | rue() | mom@.5 smile * ; mamie@-.5 worried | two | pop@lie ; pop@day ; pop@everyone
"But why is yours ^black?" I asked. | ATT() | moi worried * point | up | tick
Dad smiled. "A pink one is a lie to save ^yourself." | ATT(*fl(-0.9, -2.2, 0.7, "#f06aa0", 1.8)) | dad@.3,-2.6 smile * | up 1.1 | pop@pink
"A black one is a lie to save somebody you ^love." | ATT(*fl(-0.9, -2.2, 0.7, "#0a0a0c", 1.8), glow(-0.9, -2.6, 0.9, 1.1, 0.02, 0.8, "#6a5a9a", 0.5)) | dad@.3,-2.6 love * | up 1.1 | heartbeat@black ; chime@love

The next day, at school, the door ^opened. | ECO() | prof@.6 surprised ; lea@-.5 surprised | two | creak@door ; thud@opened
It was the mayor. He never comes to ^school. | ECO() | maire@0,-2.8 smile | up | sting
He walked past everyone. And he stopped at my ^desk. | ECO() | maire@.5,-2.8 smile r-25 ; moi@-.5,-2.7 scared r15 | two | thud@walked ; thud@past ; thud@stopped
"Max," he said, "how's your ^father? Still on his trip?" | ECO() | maire@0,-2.8 smile * bow | cl | heartbeat ; tick@father
The whole class was ^listening. | ECO() | lea@-.9 worried ; prof@0 worried ; eleve@.9 surprised | two | heartbeat
I thought about Dad, up ^there. | ATT() | dad@0,-3.0 sad sit | up | heartbeat
And I said: "Yes. Still on his ^trip." | ECO() | moi@0,-2.7 worried * | cl | tick
I felt it. Something small. Pushing through my ^hair. | ECO() | moin@0,-2.7 scared | cl .9 | creak@Something ; pop@hair ; sting@hair
Everybody ^gasped. | ECO() | lea@-.5 shocked ; eleve@.5 shocked | two | sting
The mayor looked at my flower. It was ^black. | ECO() | moin@0,-2.7 scared | at 0.1,1.95,-2.6 1.6 | heartbeat ; sting@black
And his smile got very, very ^big. | ECO()/DARK | maire@0,-2.8 evil | cl .85 | heartbeat@very ; sting@big
"That's what I ^thought," he said. "Tomorrow, at noon, the whole town is going to see your attic." | = | maire@0,-2.8 evil * | cl .8 | thud@noon ; sting@attic ; shake@attic
''', '''
I ran home. I told Dad ^everything. | ATT() | moin@-.5,-2.4 scared * r20 ; dad@.5,-2.6 worried | two | thud@ran ; tick
Dad put his head in his ^hands. "He has a new barber. His hair is perfect. Nobody's going to believe us." | ATT() | dad@0,-2.6 sad facepalm * | up | heartbeat ; tick@barber
A new barber. So who ^was it? | ATT() | moin determined think | cl | ding@was it
I needed proof. And I needed ^Lily. | nrue() | moi@-.5 determined * ; lea@.5 surprised | two | tick@proof ; chime@Lily

At midnight, we climbed into the town hall through the ^bathroom window. | nrue(P("clocktower", 2.8, -5.0)) | moi@-1.2,0.2 >0.8,0.2 determined tiptoe ; lea@-2.0,-0.3 >0.0,-0.3 scared tiptoe | at -0.3,1.3,0 3.8 | bell@midnight ; creak@window
Lily got stuck. I had to ^pull. | NOIR() | lea@.45,-2.6 embarrassed dangle y.3 ; moi@-.45,-2.4 determined reach r40 | two | boing@stuck ; pop@pull
Behind the mayor's desk, there was a small ^door. | OFF(P("door", 0, -4.2, open=0.1), night=True)/DARK | moi@-.8,-3.2 amazed r40 | at 0,1.3,-4.0 3.8 | creak@door
And stairs. Going ^down. | CELL(n=1) | moi@-.5,-2.2 scared ; lea@.5,-2.4 scared | two | thud@stairs ; heartbeat@down
I turned on my flashlight. And Lily grabbed my ^arm. | CELL(n=1) | lea@.35,-2.2 shocked r-20 reach ; moi@-.35,-2.2 shocked | two .9 | click@flashlight ; sting@arm
^Flowers. | CELL() | | at 0,1.9,-4.0 5.2 | magic ; sting
From the floor to the ceiling. Thousands of them. In little ^jars. | CELL() | moi@-.7,-2.6 amazed r160 ; lea@.7,-2.6 amazed r-160 | at 0,1.7,-3.6 4.6 | magic@Thousands ; ding@jars
He kept every single ^one. | CELL() | moi@0,-2.2 shocked | up | heartbeat

Every jar had a label. And on every label, there was a ^lie. | CELL() | lea@0,-2.4 worried reach r150 | at 0,1.5,-3.4 3.0 | tick@label ; sting@lie
"The bridge is ^safe." | jar("The bridge is safe.", "#e83a4a") | | JC | thud
"There's no money for the ^school." | jar("There's no money.", "#f0a030") | | JC | thud
"I have never met that ^man." | jar("I never met that man.", "#5ab0f0") | | JC | thud
"I always wash my ^hands." | jar("I wash my hands.", "#a45ae8") | | JC | boing@hands
"^Eww," said Lily. | CELL() | lea@0,-2.2 scared headshake * | cl | boing

And then I saw it. In the corner. All ^alone. | CELL(n=2) | moi@0,-2.2 shocked | cl | heartbeat@corner
A very old jar. With a black flower ^inside. | jar("", "#0a0a0c", glow(0, -2.6, 1.6, 1.3, 0.02, 1.0, "#6a5a9a", 0.5)) | | JC | sting@inside ; heartbeat@old
Like Mom's. Like Dad's. Like ^mine. | CELL(n=2) | moin@0,-2.2 worried | cl | tick@Mom's ; tick@Dad's ; heartbeat@mine
The label said: "Your mother is ^fine." | jar("Your mother is fine.", "#0a0a0c", glow(0, -2.6, 1.6, 1.3, 0.02, 1.0, "#6a5a9a", 0.5)) | | JC | heartbeat ; sting@fine
''', '''
The mayor had lied for ^love. Once. | CELL(n=2) | moi@0,-2.2 sad | cl | heartbeat
"To ^who?" I whispered. | CELL() | moi@-.5,-2.2 worried * r20 ; lea@.5,-2.2 sad | two | tick
Lily didn't answer. She was holding her ^bow with both hands. | CELL() | lea@0,-2.2 scared hold_up | up | heartbeat ; creak@bow
"Lily? What's under your ^bow?" | CELL() | moi@0,-2.2 worried * | cl | sting@bow
"^Nothing," she said. | CELL() | lea@0,-2.2 scared * | cl | tick
^Pop. | CELL() | leaf@0,-2.2 shocked | cl | pop ; sting
Then she started to cry. And she took off the ^bow. | CELL() | leaff@0,-2.2 cry | up | creak@took ; magic@bow
Flowers. All ^over. | CELL() | leaff@0,-2.2 cry | extreme | sting

"The new barber," she said. "It's my ^dad." | BARB()/DARK | cois@0,-2.4 sad | up | sting@dad
"The mayor told him: cut my flowers, or you'll never see your ^daughter again." | OFF() | maire@-.5,-2.6 evil * point r30 ; cois@.5,-2.6 scared r-20 | two | click@cut ; heartbeat@daughter
"So I lied to everybody. Even to ^you." | CELL() | leaff@0,-2.2 cry * | cl | heartbeat@you
She looked at the floor. "And I told him about your ^attic." | CELL() | leaff@.5,-2.2 sad * r-10 ; moi@-.5,-2.2 shocked r15 | two | sting ; shake@attic
I couldn't ^breathe. | CELL() | moi@0,-2.2 shocked | extreme | heartbeat
My best friend. The only person who ^knew. | CELL() | moi@0,-2.2 sad | cl | heartbeat@friend ; heartbeat@knew
"I thought your flowers would be ^black," I said. | CELL() | moi@-.5,-2.2 sad * r20 ; leaff@.5,-2.2 cry r-15 | two | tick
Because they were ^pink. Every one of them. | CELL() | leaff@0,-2.2 cry | cl .9 | thud@pink ; heartbeat@one
"I was scared," she said. "I was just ^scared." | = | leaff@0,-2.2 cry * | cl .85 | heartbeat

And right then, one of her flowers fell ^off. | CELL(*fl(0.3, -1.7, 0, "#f06aa0", 1.2, False)) | leaff@0,-2.2 surprised | up | ding@fell ; chime@off
Then another one. Then ^ten. | CELL(*many(-0.9, 0.9, -1.7, 0, 9, 1.2, False)) | leaf@0,-2.2 amazed | up | ding@another ; ding@ten ; sparkles
We both looked at the floor. When you tell the truth, they ^fall. | CELL(*many(-1.2, 1.2, -1.7, 0, 12, 1.2, False)) | lea@.5,-2.2 amazed ; moi@-.5,-2.2 amazed | two | magic ; chime@fall
Nobody knew that. Because nobody had ever ^tried. | place() | boulf@-.9 worried ; proff@0 worried ; papif@.9 worried | two | tick ; heartbeat@tried
And above our heads, the clock rang ^noon. | place(hour=12, minute=0) | | HORL | bell ; thud@noon ; shake@noon
''', '''
The whole town was on the ^square. | SQ() | boulanger@-1.6,.4 r180 ; mamie@-.8,.6 r180 ; prof@0,.4 r180 ; papi@.8,.6 r180 ; maire@0,-2.4 y.5 proud | at 0,1.9,-1.8 5.4 | bell ; thud@square
The mayor was on the stage. He had the key to our ^house. | SQ() | maire@0,-2.4 y.5 smug h=key | up | chime@key
"This family has lied to you for three ^years!" he yelled. | SQ() | maire@0,-2.4 y.5 angry * point | up | thud@lied ; shake@years
Mom was in the front. Holding her hat with both ^hands. | SQ() | mom@0,0 scared hold_up | up | heartbeat
I pushed through the crowd. I climbed onto the ^stage. | SQ() | moi@-1.2,-2.2 y.5 >-0.5,-2.2 determined walk ; maire@.7,-2.4 y.5 surprised | at 0,2.0,-2.2 3.6 | thud@pushed ; thud@stage
"Mister Mayor. One ^question. Have you ever told a lie?" | SQ() | moin@-.5,-2.2 y.5 determined * point r30 ; maire@.6,-2.4 y.5 smug r-20 | two | heartbeat@question ; sting@lie
He smiled. "Me? ^Never." | SQ() | maire@0,-2.4 y.5 smile * | cl | tick
Everybody looked at his ^hat. | SQ() | boulanger@-.9 worried ; prof@0 worried ; papi@.9 worried | two | heartbeat
The hat didn't ^move. | SQ() | maire@0,-2.4 y.5 proud | cl .9 | heartbeat
He leaned down and whispered: "It's ^nailed on, kid." | SQ()/DARK | maire@0,-2.4 y.5 evil * bow | cl .8 | click@nailed ; sting@nailed

People started to ^laugh. | SQ() | boulanger@-.6 laugh laugh ; mamie@.6 laugh laugh | two | boing
He turned the key in his ^fingers. "Now, about that attic." | SQ() | maire@0,-2.4 y.5 smug h=key * | up | click ; heartbeat@attic
And I took the old jar out of my ^bag. | SQ(B(-0.2, -1.8, 0.26, 0.22, 0.22, 1.42, "#a8d8e8"), *fl(-0.2, -1.8, 1.58, "#0a0a0c", 0.9)) | moin@-.5,-2.2 y.5 determined hold | up .9 | creak ; sting@jar
His smile ^stopped. | SQ() | maire@0,-2.4 y.5 shocked | cl | thud ; heartbeat
"Where did you get ^that?" | = | maire@0,-2.4 y.5 scared * | cl .85 | heartbeat
"Mister Mayor," I said. "Is your mother ^fine?" | SQ() | moin@0,-2.2 y.5 sad * | cl | heartbeat@fine

Nobody was laughing ^now. | SQ() | mamie@-.9 worried ; papi@0 sad ; prof@.9 worried | two | heartbeat
You could hear the ^clock. | place(hour=12, minute=1) | | HORL | tick ; tick@hear ; tick@clock
He opened his mouth. He closed it. His chin was ^shaking. | SQ() | maire@0,-2.4 y.5 sad shiver | cl .85 | heartbeat@closed ; heartbeat@shaking
"Yes," he said. "She's… ^fine." | SQ() | maire@0,-2.4 y.5 cry * | cl .8 | heartbeat
One nail ^popped out. | SQ() | maire@0,-2.4 y.5 scared | extreme | pop ; creak@out
Then another. Then ^all of them. | SQ() | maire@0,-2.4 y.5 shocked shiver | cl | pop@another ; pop@all ; shake@all
''', '''
The hat went up like a ^rocket. | SQ(B(0, -2.4, 0.6, 0.06, 0.6, 4.0, "#1a1a22"), B(0, -2.4, 0.42, 0.42, 0.42, 4.05, "#1a1a22")) | mairef@0,-2.4 y.5 shocked hold_up | at 0,2.9,-2.4 4.0 | thud ; magic@rocket ; shake@rocket
And the flowers ^exploded. | SQ(*tower(6)) | mairef@0,-2.4 y.5 shocked | at 0,2.9,-2.4 4.0 | sting ; confetti
Red ones. Purple ones. ^Forty years of them. | SQ(*tower(16)) | mairef@0,-2.4 y.5 shocked | at 0,3.8,-2.4 6.0 | pop@Red ; pop@Purple ; magic@Forty
They went higher than the houses. Higher than the ^clock. | place(*tower(30, 0, -3.4, 3.0)) | mairef@0,-3.4 y.5 scared | at 0.4,5.0,-3.4 10.5 | magic ; bell@clock
Nobody said a ^word. | SQ() | boulanger@-.9 shocked ; prof@0 shocked ; mamie@.9 shocked | two | heartbeat

Then our front door ^opened. | rue(P("door", 0, -2.6, open=0.8)) | dad@0,-2.0 sad | up 1.2 | creak
My dad walked out. For the first time in three ^years. | rue() | dad@0,-1.2 >0,0.4 sad walk | full | heartbeat ; chime@years
"I lied," he told everybody. "I lied because I was scared for my ^family." | SQ() | dad@0,0 sad * | cl | heartbeat@lied ; heartbeat@family
And his black flower ^fell. | SQ(*fl(0.4, 0.5, 0, "#0a0a0c", 1.3, False)) | dadt@0,0 amazed | up | ding ; chime@fell
Mom took off her hat. "Me ^too," she said. | SQ(*many(-1.4, 1.4, 0.5, 0, 14, 1.2, False)) | maman@.4,0 cry * r-15 ; dadt@-.4,0 happy r20 | two | magic@too ; sparkles ; hearts@said

But the mayor's flowers kept ^growing. | SQ(*tower(20)) | mairef@0,-2.4 y.5 scared | at 0,3.4,-2.4 5.4 | creak ; magic
I gave him the little ^jar. "You just have to say it," I told him. | SQ() | moi@-.45,-2.3 y.5 sad * reach r30 ; mairef@.45,-2.4 y.5 cry r-20 | two | tick@jar ; heartbeat@say
He held it for a long ^time. | SQ() | mairef@0,-2.4 y.5 cry hold | cl 1.15 | heartbeat
"I was nine," he said. "My mom got ^sick. And she died." | LITH() | maire9@0,-1.7 sad | up | heartbeat@nine ; heartbeat@died
"I had a little brother. And every day, he asked me how she ^was." | LITH() | maire9@-.45,-1.7 sad r15 ; eleve@.45,-1.7 worried r-20 * | two | tick@brother ; heartbeat@was
"And I ^couldn't tell him." | SQ() | mairef@0,-2.4 y.5 cry * | cl 1.1 | heartbeat
In the crowd, somebody moved. It was Old ^Walter. | SQ() | papi@0,0 cry | up | sting@somebody ; heartbeat@Walter
"I knew, Henry," he said. "I ^always knew." | SQ() | papi@0,0 smile * | cl | chime ; heartbeat@knew

And all the flowers fell. All of them. At the ^same time. | SQ(*many(-2.6, 2.6, -0.6, 0, 20, 1.3, False), *many(-2.4, 2.4, 0.2, 0, 18, 1.3, False, 2), *many(-2.0, 2.0, -1.2, 0, 16, 1.3, False, 4)) | maire0@.4,-1.6 cry hug r-30 ; papi@-.4,-1.6 cry hug r30 | at 0,1.4,-1.4 4.0 | magic ; chime@same ; confetti
Today, it's the prettiest street in the ^world. | rue(*many(-3.4, 3.4, -1.4, 0, 18, 1.2, True), *many(-3.2, 3.2, -0.9, 0, 16, 1.2, True, 3)) | moi@-.5 happy ; lea@.5 happy | two 1.3 | chime
Yesterday, Lily showed me a new ^drawing. "So? Is it pretty?" | rue(*many(-3.0, 3.0, -1.4, 0, 14, 1.2, True)) | lea@.5 proud h=letter * ; moi@-.5 worried | two | tick@drawing ; heartbeat@pretty
I looked at it for a while. "It's… very ^pretty." | rue(*many(-3.0, 3.0, -1.4, 0, 14, 1.2, True)) | moi embarrassed * | cl | tick
^Pop. | = | moip embarrassed | cl | pop ; boing
Subscribe if you've ever told a ^black flower lie. | rue(*many(-3.0, 3.0, -1.4, 0, 14, 1.2, True)) | moin@0 wink | up | chime ; "SUBSCRIBE"
''']
run = chapters("flowers", CH, "In this town, every lie grows a flower on your head 🌸 | Full Story")
