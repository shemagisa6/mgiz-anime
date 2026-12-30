import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#f4c8a0", "shirt": "#3a8af0", "shirt_detail": "star", "shirt2": "#ffe04a", "pants": "#4a4a4a", "shoes": "#e84a3a", "hair": {"style": "spiky", "color": "#a8622a"}, "freckles": True}, ("#a8622a", "ponytail", "#e08ab0"),
     hank={"skin": "#f0c098", "shirt": "#c8a060", "shirt_detail": "stripes", "shirt2": "#8a5a30", "pants": "#5a6a4a", "shoes": "#7a7a7a", "hair": {"style": "sidepart", "color": "#8a5224"}, "mustache": True, "glasses": True},
     fun={"skin": "#ffcf9a", "shirt": "#ff4a8a", "shirt_detail": "star", "shirt2": "#ffe04a", "pants": "#2ac8d8", "shoes": "#ffffff", "hair": {"style": "spiky", "color": "#ffd83a"}, "hat": {"type": "star", "color": "#ffe04a"}},
     clerk={"skin": "#c8906a", "shirt": "#e8b020", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#3a3a4a", "hair": {"style": "bun", "color": "#2a1a14"}, "glasses": True, "hat": {"type": "cap", "color": "#e8b020"}},
     pia={"skin": "#8a5838", "shirt": "#8ad05a", "shirt_detail": "heart", "shirt2": "#ffffff", "pants": "#e8703a", "shoes": "#ffffff", "hair": {"style": "afro", "color": "#1a100a"}, "kid": True, "scale": .7, "fscale": .8},
     d1={"skin": "#d8a078", "shirt": "#5a7a9a", "shirt_detail": "buttons", "shirt2": "#ffffff", "pants": "#3a3a4a", "hair": {"style": "short", "color": "#1a1210"}, "beard": True},
     d2={"skin": "#f4d8c4", "shirt": "#7a9a6a", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#5a4a3a", "hair": {"style": "sidepart", "color": "#c89a4a"}},
     d3={"skin": "#7a4a30", "shirt": "#b84a4a", "shirt_detail": "tie", "shirt2": "#2a2a3a", "pants": "#2a2a3a", "hair": {"style": "short", "color": "#1a100a"}, "mustache": True})
CAST["moij"] = dict(CAST["moi"], shirt="#c8a060", shirt_detail="buttons", shirt2="#7a5a30")
SHF = [B(x, -4.0, 1.9, 0.08, 0.6, y, "#c8ccd8") for x in (-2.4, 2.4) for y in (0.6, 1.4, 2.2)] + [B(x + dx, -3.95, 0.4, 0.55, 0.4, y + 0.08, c) for x in (-2.4, 2.4) for y, cs in ((0.6, ("#ff8a5a", "#5ab0ff", "#ffd84a")), (1.4, ("#8ae08a", "#ff8ac0", "#8a8aff")), (2.2, ("#ffd84a", "#ff8a5a", "#5ad0c0"))) for dx, c in zip((-0.6, 0, 0.6), cs)]
STO = lambda *p: dict(type="room", style="hall", furnish=False, window_x=30, wall="#e8ecf4", wall_texture="plaster", floor="#d0d4dc", pieces=[B(0, -4.1, 3.0, 0.8, 0.08, 2.35, "#e8503a"), TXT("PARENT STORE", 0, -4.02, 2.75, 2.7, 0.38, "#ffffff"), *SHF, *p])
CTR = [B(0, -1.7, 2.6, 0.95, 0.6, 0, "#e8503a"), B(0, -1.7, 2.7, 0.07, 0.7, 0.95, "#f4f4f4")]
A9 = lambda *p: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#7a808c", wall_texture="plaster", floor="#6a6e78", pieces=[B(0, -4.1, 2.2, 0.7, 0.08, 2.4, "#ffd83a"), TXT("AISLE 9", 0, -4.02, 2.75, 1.7, 0.4, "#2a2a2a"), *[B(x, -3.9, 1.3, 2.3, 0.9, 0, "#a8784a") for x in (-3.0, 3.0)], glow(0, -3.4, 2.2, 0.06, 0.3, 3.3, "#e8f0ff", 0.7), *p])
BOX = lambda c="#ff4a8a", x=0, z=-2.6, h=2.6: [B(x, z - 0.4, 1.6, h, 0.06, 0, c), B(x - 0.78, z, 0.06, h, 0.85, 0, c), B(x + 0.78, z, 0.06, h, 0.85, 0, c), B(x, z, 1.62, 0.36, 0.9, h, c)]
def TG(l, *p): return CL(B(0, -1.0, 1.9, 0.5 + 0.28 * len(l), 0.05, 1.92 - 0.28 * len(l) - 0.5 + 0.1, "#f8f0d0"), B(-0.8, -0.96, 0.14, 0.14, 0.03, 1.36, "#6a5a4a"), *[TXT(t, 0.08, -0.95, 1.6 - 0.3 * i, 1.6, 0.24, "#c8323a" if i == 0 else "#2a2a3a") for i, t in enumerate(l)], *p)
RCP = lambda *l: paper(list(l), w=1.5)
HOM = lambda *p, **k: R("home", *p, bare=True, wall="#c8dcc0", window_x=-3.0, **k); HOMN = lambda *p, **k: HOM(*p, night=True, **k)
PIA = lambda *p, **k: R("home", P("table", 0, -2.0, w=2.0, d=0.9), *p, bare=True, wall="#f0c8b0", window_x=3.0, **k)
RAMP = [B(0, -4.4, 5.4, 3.0, 2.4, 0, "#e0c8a0"), B(0, -4.4, 5.8, 0.3, 2.8, 3.0, "#a84a3a"), B(1.5, -2.6, 0.9, 0.08, 2.6, 1.6, "#c89a5a"), B(1.5, -2.6, 0.12, 1.6, 0.12, 0, "#7a5a3a")]
LOOKS = {"STO": "DAY_SUN", "A9": "INDOOR_COOL", "HOM": "INDOOR_WARM", "HOMN": "DARK", "PIA": "INDOOR_WARM", "TG": "INDOOR_COOL"}
ZS = dict(STO=-2.6, A9=-2.2, HOM=-1.8, HOMN=-1.8, PIA=-2.8)
CH = ['''
In this town, you can return your ^parents. | STO(*CTR) | clerk@0 smile * | up | hook "NO REFUND?" ; ding ; sting@parents
You just need the receipt, and a good ^reason. | STO(*CTR) | clerk@0 smile point_up * | cl | tick@receipt ; ding@reason
It's a big store, by the highway. Dads on the left. Moms on the ^right. Batteries in the back. | STO() | | at 0,1.8,-3.8 5.4 | tick@Dads ; tick@Moms ; boing@Batteries
Some come with a ^beard. Some come with jokes. You can't remove the jokes. | STO(*BOX("#5ab0ff")) | d1@0,-2.5 laugh * | up | pop@beard ; boing@remove
The mayor's kid's on his ^eleventh dad. | rue() | maire proud | up | ding@eleventh
A girl in my class returned her mom over ^broccoli. | rue() | lea angry cross_arms | up | thud@returned ; boing@broccoli
She got one that doesn't cook ^at all. | KI() | lea sad eat | up | pop ; boing@all

I'm Max. I'm eleven. And I've got a ^Hank. | rue() | moi@-.45 bored ; hank@.45 happy wave | two | chime@Max ; boing@Hank
He's an old model. He makes a noise when he sits ^down. | HOM() | hank happy sit | full | creak@noise ; boing@down
He wears socks with ^sandals. He says it's for the breeze. | rue() | hank proud hands_hips | full | boing@sandals ; ding@breeze
But that's not the problem. The problem is that he's got one ^word. | HOM() | moi angry * | cl | tick ; heartbeat@word
"Can I have a phone?" ^No. | HOM() | hank neutral headshake * | cl | boing@No
"Can I sleep on the roof?" ^No. | HOM() | hank neutral headshake * | cl .9 | boing@No
"Can I have ice cream for ^dinner?" | HOM() | moi happy * | cl | ding@dinner
He thought about that ^one. | HOM() | hank think | up | tick@thought ; tick@one
^No. | HOM() | hank neutral headshake * | extreme | thud@No ; shake@No
And on Tuesday, looking for tape, I found the ^receipt. | CL(*[B(0, -1.0, 0.9, 1.5, 0.03, 0.7, "#f8f4e8")], TXT("RECEIPT", 0, -0.97, 2.0, 0.7, 0.18, "#2a2a2a"), *[B(0, -0.98, 0.66, 0.03, 0.01, 0.95 + 0.16 * i, "#9a9a9a") for i in range(5)]) | | at 0,1.4,-1 2.5 | tick@tape ; sting@receipt
''', '''
It was eleven years old. You could hardly ^read it. But it had the store's name on it. | HOM() | moi amazed hold | up | tick@read ; ding@name
I put it back. I'm not a ^monster. | HOM() | moi embarrassed | cl | thud@back ; boing@monster
Then came ^Thursday. | rue() | moi happy | up | bell@Thursday
I'd built a ramp. It went from the roof, over the hedge, and into the neighbor's ^pool. | rue(*RAMP) | moi@-.6,-0.8 proud point_up | at 0.3,1.6,-2 5.4 | ding@ramp ; tick@hedge ; boing@pool
Everybody came. Everybody had their phones ^out. I had a helmet, and a cape. | rue() | lea@-.5 happy cheer ; prof@.5 happy cheer | two | chime@Everybody ; ding@out
And there was Hank. Running. In his ^sandals. | rue() | hank scared run | full | thud@Hank ; boing@sandals
"^NO!" | rue() | hank scared point_up * | cl .8 | thud@NO ; shake@NO ; sting
He carried me home under his arm. Like a ^bread. | rue() | hank@.3 worried walk ; moi@-.4 angry | two | boing@bread
Everybody ^filmed it. | rue() | lea@-.5 laugh ; prof@.5 laugh | two | click@filmed ; click

I've never been so mad. I took the ^receipt. | HOM() | moi angry hold | cl | thud@mad ; sting@receipt
"Reason for return?" asked the ^lady. | STO(*CTR) | clerk@0 neutral * | up | tick ; tick@lady
"He says ^no," I said. | STO(*CTR) | moi@0,-1.0 angry * | cl | thud@no
"To ^what?" | STO(*CTR) | clerk@0 confused * | cl | tick@what
"To my whole ^life." | STO(*CTR) | moi@0,-1.0 angry cross_arms * | cl .9 | heartbeat@life
I thought he'd yell. I thought he'd say no. He always says ^no. | STO() | hank sad | up | tick@yell ; heartbeat@always
But he just took off his jacket, and put it on my ^shoulders. | STO() | hank@.4 sad give ; moi@-.4 angry | two | heartbeat@jacket ; heartbeat@shoulders
"It's cold in the ^mornings," he said. "And your inhaler's in the left pocket." | STO() | hank sad * | cl | heartbeat@mornings ; sting@left
Then he stepped into the box. All by ^himself. And he made that noise when he sat down. | STO(*BOX("#a8784a")) | hank@0,-2.5 sad sit | full | creak@box ; heartbeat@himself ; creak@noise
''', '''
"You've got a store credit," said the lady. "Do you want to see what's ^new?" | STO(*CTR) | clerk@0 happy * | up | ding@credit ; chime@new
He was in a pink box. With ^lights on it. | STO(*BOX(), *[glow(x, -2.1, 0.1, 0.1, 0.05, y, "#ffe04a", 1.2) for x in (-0.78, 0.78) for y in (0.4, 0.9, 1.4, 1.9, 2.4)]) | fun@0,-2.5 happy hands_hips | full | magic@pink ; ding@lights
The Fun Dad Three ^Thousand. | STO(*BOX(), *[glow(x, -2.1, 0.1, 0.1, 0.05, y, "#ffe04a", 1.2) for x in (-0.78, 0.78) for y in (0.4, 0.9, 1.4, 1.9, 2.4)]) | fun@0,-2.5 happy cheer | up | chime ; confetti@Thousand ; bell@Fun
"Hey there, champ!" he said. "The answer is ^YES!" | STO() | fun happy point * | cl | ding@champ ; confetti@YES ; magic@YES
"I haven't asked anything ^yet," I said. | STO() | moi amazed * | cl | boing@yet
"^YES!" | STO() | fun laugh * | cl .8 | ding@YES ; shake@YES

Best two days of my ^life. | rue() | moi@-.45 happy jump ; fun@.45 happy jump | two 1.1 | confetti@Best ; chime@life
Ice cream for dinner? ^Yes! Ice cream for breakfast? Yes! In the bathtub? Yes! | KI() | moi@-.45 happy eat ; fun@.45 happy eat | two | ding@Yes ; ding@breakfast ; ding@bathtub
We painted the car ^orange. With our hands. | rue(B(0, -2.0, 3.0, 0.8, 1.2, 0.3, "#ff8a2a"), B(0.1, -2.0, 1.8, 0.7, 1.1, 1.1, "#ffb060"), *[B(x, -1.4, 0.55, 0.55, 0.15, 0, "#1a1a20") for x in (-0.95, 0.95)]) | moi@-.6,0 happy ; fun@.5,0 happy dance | full 1.15 | pop@orange ; boing@hands
I did the ramp. I did it ^four times. | rue(*RAMP) | moi@0,0 happy cheer y1.2 | at 0.2,1.8,-1 5.4 | magic@ramp ; ding@four
I got ten thousand ^views. | rue() | moi proud phone | up | ding@ten ; chime@views
My mom was away for work. She called. "How's Dad?" she ^said. | KI() | moi embarrassed phone | up | bell@called ; heartbeat@Dad
"He's really ^different," I said. | KI() | moi embarrassed phone * | cl | boing@different
And at two in the morning, I was still awake. I'd had nine cans of ^soda. | LIT() | moi shocked | up | tick@two ; boing@nine
Fun Dad was dancing in the ^hall. He doesn't have an off switch. | HOMN() | fun happy dance | full | chime@dancing ; tick@off
"Shouldn't I be in ^bed?" I asked. | HOMN() | moi sleepy * | cl | heartbeat@bed
He smiled. He's always ^smiling. "Yes!" he said. And he kept on dancing. | HOMN() | fun happy dance * | up | ding@Yes ; heartbeat ; sting@kept
''', '''
On the third day, I got ^sick. | LIT() | moi@0,-2.7 y.55 sad lie | bed | heartbeat ; heartbeat@sick
It started in my stomach. That was the ^soda. Then it got into my chest. | LIT() | moi@0,-2.7 y.55 worried lie | bed .9 | boing@soda ; heartbeat@chest
I've got ^asthma. It's like breathing through a straw. | LIT() | moi scared | cl | heartbeat@breathing ; heartbeat@straw
"Dad," I said. "I can't ^breathe right." | LIT() | moi scared * | cl .9 | heartbeat ; heartbeat@breathe
"^Yes!" said Fun Dad. | LIT() | fun happy * | up | ding@Yes ; sting
"No. I need my ^inhaler. Do you know where it is?" | LIT() | moi scared * | cl .9 | heartbeat@inhaler
"Yes!" he said. He didn't ^move. | LIT() | fun happy | cl .9 | ding@Yes ; heartbeat@move
"Can you go ^get it?" | LIT() | moi scared * | cl .85 | heartbeat@get
"Yes!" He was smiling. He was just standing there, ^smiling. | LIT() | fun happy | cl .75 | heartbeat@smiling ; sting@standing
That's when I understood. He wasn't saying yes to ^me. He was just saying yes. | LIT() | moi cry | cl | heartbeat ; sting@me
There was nobody in ^there. | LIT() | fun happy | extreme | thud@there ; heartbeat

I got out of bed. I crawled down the ^hall. | HOMN() | moi worried | full | heartbeat@bed ; thud@crawled
And there was a jacket on the ^hook. An ugly one. Brown. | HOMN(B(0, -3.0, 0.2, 0.1, 0.2, 2.0, "#e0b040"), B(0, -2.9, 0.9, 1.2, 0.2, 0.85, "#c8a060"), B(-0.54, -2.9, 0.22, 1.0, 0.2, 0.95, "#b89050"), B(0.54, -2.9, 0.22, 1.0, 0.2, 0.95, "#b89050")) | | at 0,1.45,-2.9 2.8 | chime@jacket ; tick@hook ; boing@ugly
Left ^pocket. | HOMN() | moi shocked | cl | sting@Left ; hearts@pocket
I sat on the floor, and I breathed. In. ^Out. In. Out. | HOMN() | moi@0,-1.8 sad sit | full | heartbeat@In ; heartbeat@Out
There was something else in there. A little ^notebook. | HOMN() | moi worried hold h=book | up | tick@little ; ding@notebook
"Max. Things to ^remember." It was his handwriting. | RCP("MAX", "TO REMEMBER") | | at 0,1.4,-1.0 2.4 | tick@Max ; heartbeat@handwriting
"Hates the dark, won't say so. Leave the hall light ^on." | HOMN() | moi cry | cl | heartbeat@dark ; click@on
"Inhaler. Check it on ^Sundays. Check it again on Mondays." | HOMN() | moi cry | cl .9 | tick@Inhaler ; bell@Sundays ; heartbeat@Mondays
"He wants a ^ramp. Find out how to build a safe one." | HOMN() | moi cry | cl .8 | heartbeat@ramp ; hearts@safe
''', '''
I was at the store before it ^opened. | STO() | moi worried run | full | thud ; bell@opened
"I want my ^dad back," I said. "The old one. Hank." | STO(*CTR) | moi@0,-1.0 determined * | cl | heartbeat@dad ; hearts@Hank
The lady typed for a long ^time. | STO(*CTR) | clerk@0 worried | up | tick@typed ; tick ; tick@time
"Returned dads go to clearance," she said. "Aisle ^nine. But hon… they go fast. Or they don't go at all." | STO(*CTR) | clerk@0 sad * | cl | heartbeat@clearance ; sting@nine
There's no music in aisle ^nine. | A9() | | at 0,1.8,-3.9 4.8 | click ; heartbeat@nine
There were about sixty of ^them. They were sitting on the floor, with tags on. | A9() | d1@-.85 sad sit ; d3@0 sad sit ; d2@.85 sad sit | two 1.1 | heartbeat@sixty ; sting@tags
"Returned. Sings too ^loud." | TG(["RETURNED", "SINGS TOO LOUD"]) | | at 0,1.45,-1 2.5 | tick ; boing@loud
"Returned. ^Cries at cartoons." | TG(["RETURNED", "CRIES AT", "CARTOONS"]) | | at 0,1.45,-1 2.5 | tick ; boing@Cries
"Returned. Came to every single ^game." | TG(["RETURNED", "CAME TO", "EVERY GAME"]) | | at 0,1.45,-1 2.3 | tick ; heartbeat@game
One of them looked up at ^me. "Are you Tyler?" he said. | A9() | d3 worried sit * | cl | heartbeat@me ; sting@Tyler
"No, sir. ^Sorry." | A9() | moi sad * | cl | heartbeat@Sorry
"That's okay," he said. "He's probably got ^practice." | A9() | d3 sad sit * | cl .9 | heartbeat@okay ; heartbeat@practice

I walked the whole aisle. Twice. Hank wasn't ^there. | A9() | moi worried look_around | up | thud@walked ; tick@Twice ; sting@there
There was just an empty spot, and a pair of ^sandals. | A9(B(-0.2, -2.0, 0.2, 0.07, 0.42, 0.01, "#7a5a3a"), B(0.2, -2.0, 0.2, 0.07, 0.42, 0.01, "#7a5a3a"), B(-0.2, -2.0, 0.24, 0.05, 0.08, 0.08, "#4a3a2a"), B(0.2, -2.0, 0.24, 0.05, 0.08, 0.08, "#4a3a2a")) | | at 0,0.4,-2 2.2 | heartbeat@empty ; sting@sandals
"Sold," said the lady, very ^softly. "This morning. To a little girl." | STO() | clerk sad * | cl | thud@Sold ; heartbeat@softly ; sting@girl
''', '''
She wasn't supposed to give me the ^address. She dropped it on the floor, and looked at the ceiling. | STO(*CTR) | clerk@0 embarrassed look_around | up | tick@address ; pop@dropped ; boing@ceiling
Twelve Maple ^Street. It was a tiny house, with a tiny garden. | rue() | moi worried | full | tick@Twelve ; chime@garden
I looked through the ^window. | rue() | moi sad | cl | heartbeat@window
Her name was ^Pia. She was six. She was laughing so hard that milk was coming out of her nose. | PIA() | pia laugh | up | chime@Pia ; boing@nose
And Hank was doing the ^voice. The cereal voice. That's my voice. | PIA() | hank@.4 happy * ; pia@-.45 laugh | two | boing@voice ; heartbeat@my
I rang the ^bell. | rue() | moi scared | up | bell@bell

"Are you here for the ^dad?" said Pia. | rue() | pia worried * | up | tick ; heartbeat@dad
She wasn't mean about it. She just stood in front of the ^door. | rue() | pia determined cross_arms | up | thud@door
"I never had one before," she said. "I saved up. It took me three years of ^birthdays." | rue() | pia sad * | cl | heartbeat@never ; heartbeat@birthdays
"I asked him if I could have cookies for ^dinner. And you know what he said?" | rue() | pia happy * | cl .9 | ding@cookies ; tick@said
"He said ^no," I said. | rue() | moi cry * | cl | heartbeat@no
"He said ^NO!" She was so happy. "Nobody ever told me no before. It means that he was thinking about it!" | rue() | pia love * | cl .85 | ding@NO ; hearts@happy ; hearts@thinking
I didn't have anything to say to ^that. | rue() | moi shocked | cl .9 | heartbeat@that
Then Hank came to the door. He had soap on his ^glasses. | rue() | hank shocked | up | creak@door ; boing@glasses
He looked at me. He looked at my ^chest. "You're wheezing," he said. "Did you find the pocket?" | rue() | hank worried * | cl | heartbeat@looked ; hearts@wheezing ; heartbeat@pocket
I nodded. I couldn't ^talk. | rue() | moi cry nod | cl .85 | heartbeat ; hearts@talk
"Good," he said. "Good ^boy." | rue() | hank cry * | cl .85 | heartbeat@Good ; hearts@boy
''', '''
I could've asked him to come ^home. I had the credit in my pocket. | rue() | moi sad | cl | tick ; heartbeat@home
But Pia was holding on to his leg, with both ^arms. | rue() | hank@.2 sad ; pia@-.35 scared hug | two | heartbeat@leg ; hearts@arms
So I said, "No. It's okay. I just came to bring his ^sandals." | rue() | moi cry * | cl | thud@No ; heartbeat@sandals
First time in my life that I ever said ^no to something I wanted. | rue() | moi cry walk | up | heartbeat ; sting@no

I went back to the store. I put the receipt on the ^counter. | STO(*CTR) | moi@0,-1.0 sad | up | tick@receipt ; thud@counter
"Throw it away," I said. "I don't ^need it." | STO(*CTR) | moi@0,-1.0 cry * | cl | heartbeat@away ; heartbeat@need
The lady picked it up. She put on her other ^glasses. | STO(*CTR) | clerk@0 confused | cl | tick@picked ; tick@glasses
"Hon," she said. "Did you ever actually ^read this?" | STO(*CTR) | clerk@0 shocked * | cl .85 | heartbeat@Hon ; sting@read
She turned it ^around. | RCP("ITEM:", "ONE ...") | | at 0,1.4,-1.0 2.6 | tick@turned
"Item: One ^son." | RCP("ITEM:", "ONE SON") | | at 0,1.4,-1.0 2.3 | sting@son ; heartbeat
It wasn't a receipt for ^him. It was a receipt for me. | STO(*CTR) | moi@0,-1.0 shocked | cl .8 | thud@him ; sting@me ; shake@me

"I remember this," she said. "You were the smallest one we ever ^had. You couldn't breathe right. Two families had already sent you back." | STO(*CTR) | clerk@0 sad * | cl | heartbeat@smallest ; heartbeat@breathe ; sting@back
"We called him every week, for a year. It's the ^policy. Would you like to return this item?" | STO(*CTR) | clerk@0 sad phone * | cl | bell@called ; tick@policy ; heartbeat@return
There was a line for every call. Fifty-two ^lines. And on every line, there was the same word. | RCP("RETURN HIM?", "NO", "NO", "NO") | | at 0,1.4,-1.0 2.7 | tick@line ; tick ; sting@same
No. No. No. ^No. | RCP("NO", "NO", "NO", "NO!") | | at 0,1.4,-1.0 2.3 | thud@No ; thud ; heartbeat ; hearts
And on the last one, he'd pushed so hard that the pen went through the ^paper. "NO. STOP CALLING. HE'S MINE." | RCP("NO.", "STOP CALLING.", "HE'S MINE.") | | at 0,1.4,-1.0 2.4 | thud@pushed ; heartbeat@paper ; hearts@MINE
That's the word I'd ^returned him for. | STO(*CTR) | moi@0,-1.0 cry | cl .75 | heartbeat@word ; heartbeat@returned
''', '''
I ran all the way to Maple Street. In a brown ^jacket. | rue() | moij determined run | full | thud@ran ; chime@jacket
"^NO!" I yelled. | rue() | moij determined * | cl .8 | thud@NO ; shake@NO
Hank dropped the ^dishes. | PIA() | hank shocked | up | thud@dropped ; pop@dishes
"No," I said. "I don't accept the return. I'm yours. It's on the ^receipt." | rue() | moij cry * | cl | heartbeat@No ; hearts@yours ; ding@receipt
Pia read it. She reads really ^slowly. We waited. | rue() | pia think hold | up | tick@read ; tick@slowly ; tick@waited
"So he's a ^good one," she said. Her chin was shaking. "You should take him." | rue() | pia cry * | cl | heartbeat@good ; heartbeat@take
And Hank got down on one knee. It made the ^noise. | rue() | hank smile sit | full | creak@knee ; boing@noise
"Pia," he said. "Do you really think I'm going to leave you here, with cookies for ^dinner?" | rue() | hank smile * | cl | heartbeat@Pia ; hearts@leave ; ding@dinner
She looked up. "^No?" | rue() | pia amazed * | cl .85 | heartbeat ; ding@No
"^NO," said Hank. | rue() | hank happy * | cl .85 | thud@NO ; hearts@Hank ; confetti@NO

"One child per dad," said the lady at the store. "It's the ^policy." | STO(*CTR) | clerk@0 worried * | up | tick@One ; tick@policy
Then she looked left, and she looked right, and she typed ^something. | STO(*CTR) | clerk@0 smug | cl | tick@left ; tick@right ; click@typed
"Family pack," she said. "No ^refunds." | STO(*CTR) | clerk@0 cry * | cl | ding@Family ; hearts@refunds
My mom came home on Sunday, and there was one more ^toothbrush. She counted us. She counted again. She said, "Okay." | KI() | maman@-.8 confused ; moi@0 happy ; pia@.75 happy | two 1.1 | bell@Sunday ; tick@counted ; hearts@Okay
Fun Dad works at the ^roller coaster now. "Again?" Yes! "Again?" Yes! He's perfect. | champ() | fun happy cheer | up | ding@roller ; ding@Again ; confetti@perfect
And I took aisle nine, and I put it on my ^channel. I've got a lot of views, remember? | A9() | moi determined phone * | up | click@channel ; ding@views
The next morning, there was a line around the ^block. Tyler was first. | STO() | d3@.45 cry hug ; lea@-.45 cry hug | two | bell@line ; hearts@first

We built the ^ramp. Hank measured everything. It's eleven inches high. | rue(B(0.8, -0.8, 1.0, 0.24, 1.0, 0, "#c89a5a")) | hank@-.7 proud ; moi@.1 embarrassed | full 1.15 | ding@ramp ; tick@measured ; boing@eleven
Last night, I asked him if I could sleep on the ^roof. | HOMN() | moi@-.45 smug * ; hank@.45 think | two | tick ; ding@roof
You know what he ^said. | HOMN() | hank smile headshake * | cl | hearts@said ; boing
Best word in the ^world. | HOMN() | moi love | cl | hearts@world ; chime
Subscribe. And tell me: what do your parents always say ^no to? | rue() | moi@-.75 happy wave ; hank@0 happy ; pia@.7 happy wave | two 1.05 | "WHAT DO THEY SAY NO TO?"@what ; ding@no ; hearts
''']
run = chapters("store", CH, "In this town, you can return your parents 🧾 | Full Story")
