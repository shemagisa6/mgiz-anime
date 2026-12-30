import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#d8a078", "shirt": "#3a9a8a", "shirt_detail": "pocket", "shirt2": "#ffd23a", "pants": "#4a4a6a", "shoes": "#ffffff", "hair": {"style": "bob", "color": "#1a1218"}, "glasses": True}, ("#5a2a1a", "long", "#d87a4a"))
def GHO(d):  # the same person, washed out
    f = lambda c: "#%02x%02x%02x" % tuple(int((int(c[i:i + 2], 16) * .35 + v * .65)) for i, v in ((1, 188), (3, 204), (5, 224)))
    return {k: (f(v) if isinstance(v, str) and v.startswith("#") else ({a: (f(b) if isinstance(b, str) and b.startswith("#") else b) for a, b in v.items()} if isinstance(v, dict) else v)) for k, v in d.items()}
CAST["osc"] = {"skin": "#f0c8a4", "shirt": "#f08a2a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#3a5a9a", "shoes": "#e8433a", "hair": {"style": "messy", "color": "#a8482a"}, "freckles": True, "kid": True}
CAST["walt"] = {"skin": "#a8704a", "shirt": "#5a7a9a", "shirt_detail": "overalls", "shirt2": "#3a5a7a", "pants": "#3a5a7a", "shoes": "#2a2a2a", "hair": {"style": "short", "color": "#8a8a8a"}, "mustache": "#8a8a8a"}
CAST["rosa"] = {"skin": "#e0b088", "shirt": "#e87aa0", "shirt_detail": "apron", "shirt2": "#ffffff", "pants": "#4a4a5a", "shoes": "#ffffff", "hair": {"style": "bun", "color": "#4a3020"}}
CAST["qui"] = {"skin": "#ecd0b4", "shirt": "#3a3a4a", "shirt_detail": "vest", "shirt2": "#6a4a2a", "pants": "#2a2a34", "shoes": "#14141a", "hair": {"style": "messy", "color": "#d8d8d8"}, "glasses": True, "beard": True}
CAST["cop"] = {"skin": "#c8946a", "shirt": "#2a4a8a", "shirt_detail": "tie", "shirt2": "#14141c", "pants": "#1a2a4a", "shoes": "#14141c", "hair": {"style": "short", "color": "#2a1a12"}, "hat": {"type": "cap", "color": "#1a2a5a"}}
for k in ("osc", "walt", "rosa", "qui", "moi"): CAST[k + "g"] = GHO(CAST[k])
def POS(k="osc", t="MISSING", d="TOMORROW", x=0, z=-1.0, y=0.78, s=0.86, extra=()):
    c = CAST[k]; h = c["hair"]["color"]; q = lambda dx, w, hh, yy, col, dz=0.05: B(x + dx * s, z + dz, w * s, hh * s, 0.02, y + yy * s, col)
    return [B(x, z, 1.7 * s, 2.3 * s, 0.03, y, "#f8f4e4"), TXT(t, x, z + 0.04, y + 1.98 * s, 1.55 * s, 0.36 * s, "#c8202e"), q(0, 1.1, 1.1, 0.62, "#c8d4dc", 0.03), q(0, 0.62, 0.36, 0.62, c["shirt"], 0.04), q(0, 0.5, 0.48, 0.98, c["skin"]), q(0, 0.6, 0.16, 1.42, h, 0.06), q(-0.28, 0.1, 0.34, 1.12, h, 0.06), q(0.28, 0.1, 0.34, 1.12, h, 0.06), q(-0.11, 0.07, 0.09, 1.2, "#14141c", 0.07), q(0.11, 0.07, 0.09, 1.2, "#14141c", 0.07), q(0, 0.16, 0.03, 1.07, "#14141c", 0.07), TXT(d, x, z + 0.04, y + 0.3 * s, 1.5 * s, 0.26 * s, "#2a2a3a"), *extra]
WAL = lambda *p: CL(*p, wall="#8a5a48") if False else dict(CL(*p), wall="#7a5444", night=False)
LIN = lambda *l, red=(): WAL(B(0, -1.0, 2.5, 2.1, 0.04, 0.45, "#fff8dc"), B(0, -0.96, 0.2, 0.2, 0.05, 2.4, "#e8433a"), *[TXT(t, 0, -0.96, 2.16 - 0.36 * i, 2.3, 0.28, "#c8202e" if i in red else "#22304a") for i, t in enumerate(l)])
PRS = lambda *p: VIDE(B(-1.4, -2.6, 1.8, 1.5, 1.0, 0, "#3a4a44"), B(-1.4, -2.6, 1.9, 0.3, 1.1, 1.5, "#2a3a34"), B(-1.4, -2.05, 1.3, 0.05, 0.6, 0.95, "#f8f4e4"), glow(-0.75, -2.05, 0.14, 0.14, 0.05, 1.3, "#3aff6a", 0.5), B(1.9, -3.2, 1.6, 2.4, 0.4, 0, "#4a3424"), *[B(1.9, -2.96, 1.3, 0.3, 0.1, 0.35 + 0.65 * i, "#e8e0c8") for i in range(3)], *p)
LIB = lambda: wall("#6a5a4a", *[B(-3 + 1.5 * i, -3.6, 1.3, 2.8, 0.4, 0, "#4a3020") for i in range(5)], *[B(-3 + 1.5 * i + d, -3.38, 0.16, 0.5, 0.1, 0.3 + 0.7 * r, ("#c8433a", "#3a7ac8", "#d8a83a", "#4a9a5a")[(i + r + k) % 4]) for i in range(5) for r in range(4) for k, d in enumerate((-.4, -.15, .1, .35))])
LOOKS = {"LIB": "INDOOR_WARM", "WAL": "INDOOR_WARM", "LIN": "INDOOR_WARM", "PRS": "INDOOR_COOL"}; ZS = {"LIB": -2.0, "PRS": -1.4}
CH = ['''
In this town, the missing posters go up one day ^early. | WAL(*POS()) | | at 0,1.75,-1 4.3 | hook "MISSING: TOMORROW" ; tick ; sting@early
You go to buy some milk. And there's a new ^face on the wall. | rue(*POS("walt", s=.62, z=-1.6, y=.9)) | moi@-1.0,-0.8 r150 confused | at 0,1.4,-1.6 4.2 | tick@milk ; heartbeat@face
It says ^"missing." And then it says a date. And it's always tomorrow. | WAL(*POS("walt")) | | at 0,1.5,-1 3.4 | heartbeat@missing ; sting@tomorrow
And they're never ^wrong. | rue() | papa worried headshake | up | heartbeat ; sting@wrong
Last week, it was the man who fixes the ^heaters. | rue() | walt smile wave | up | tick@man ; tick@heaters
Everybody said, "Oh, no. Not ^him." | rue() | maman@-.45 sad ; boulanger@.45 sad | two | heartbeat@no ; heartbeat@him
And the next day, he was ^gone. | rue() | | at 0,1.3,-1 5 | heartbeat@next ; sting@gone
And by Monday, nobody could remember his ^name. | rue() | boulanger confused shrug | up | tick@Monday ; heartbeat@name

I'm Juno. I'm ten. I keep a ^list. | rue() | moi determined hold | up | chime@Juno ; tick@list
There are ^forty-one names on it. I'm the only one who writes them down. | LIN("38. ROSA", "39. MR. BIGGS", "40. THE TWINS", "41. HEATER MAN?") | | at 0,1.55,-1 3.4 | tick@names ; heartbeat@only
And on Tuesday, I was walking to school with my best friend, ^Oscar. | rue() | moi@-.42 smile walk ; osc@.42 happy walk | two | chime@Tuesday ; hearts@Oscar
He was telling me about sharks. He's always telling me about ^sharks. | rue() | osc happy * | cl | boing@sharks ; tick@always
And then he stopped ^talking. | rue() | osc confused | cl | heartbeat ; heartbeat@talking
There was a new poster on the ^wall. | WAL(*POS()) | | at 0,1.5,-1 4 | heartbeat@new ; sting@wall ; shake@wall
"That's not even a good ^picture," said Oscar. | rue() | osc worried * | cl | boing@picture ; heartbeat@Oscar
''', '''
"Okay," I said. "Nobody's taking ^you." | rue() | moi determined * | cl | thud@Okay ; heartbeat@you
We went to the ^police. | HAL() | cop bored | up | tick@police
"He's going missing ^tomorrow," I said. | HAL() | moi worried * | cl | heartbeat@missing ; tick@tomorrow
"Okay," said the policeman. "Come back ^tomorrow." | HAL() | cop smile * | cl | boing@Okay ; boing@tomorrow
He gave us a sticker. It said "Junior ^Officer." Oscar put it on his shirt. | HAL() | osc proud | up | tick@sticker ; boing@Officer
So we did it ^ourselves. | HAL() | moi@-.42 determined ; osc@.42 determined | two | thud@ourselves

We locked all the doors. We locked all the ^windows. | LITH() | moi determined reach | full | click@doors ; click@windows
I tied his wrist to ^mine. With my jump rope. | LITH(B(0, -1.35, 0.5, 0.05, 0.05, 0.85, "#e84a9a")) | moi@-.42 determined ; osc@.42 smile | two | pop@tied ; boing@rope
We put my brother's ^drum kit in front of the door. | LITH() | osc proud hands_hips | up | thud@drum ; ding@door
"What if I need the ^bathroom?" said Oscar. | LITH() | osc embarrassed * | cl | boing@bathroom
"You ^don't," I said. | LITH() | moi angry * | cl | thud
We made a list of everybody who might want to steal him. It was a really short ^list. It was my aunt. She likes his cheeks. | LITH() | moi worried think | cl | tick@everybody ; boing@aunt ; boing@cheeks
He told me about sharks until eleven. Did you know that they never stop ^swimming? | LITH() | osc happy * | cl | bell@eleven ; tick@swimming
"If they stop," he said, "they ^sink." | LITH() | osc worried * | cl .9 | heartbeat@stop ; heartbeat@sink
Eleven fifty-eight. Eleven fifty-nine. I held on to that rope with both ^hands. | LITH() | moi scared hold | up | tick@Eleven ; tick ; heartbeat@rope
^Midnight. | nplace(hour=12, minute=0) | | HORL | bell@Midnight ; bell ; bell ; sting
I opened one ^eye. | LITH() | moi scared | cl | heartbeat ; heartbeat@eye
"Hi," said ^Oscar. | LITH() | osc happy wave * | up | chime@Hi ; boing@Oscar
He was still ^there. | LITH() | moi@-.42 happy ; osc@.42 happy | two | confetti@still ; ding@there
"We ^did it!" I yelled. | LITH() | moi laugh cheer | up | confetti@yelled ; chime
''', '''
In the morning, we went down for ^breakfast. | KI()/MORNING | maman smile | up | chime@morning ; tick@breakfast
My mom had made pancakes. She put down ^one plate. | KI(B(0, -1.8, 0.6, 0.05, 0.5, 0.96, "#ffffff"), B(0, -1.8, 0.42, 0.1, 0.36, 1.0, "#d8a050"))/MORNING | maman smile | up | tick@pancakes ; heartbeat@one
"Where's ^Oscar's?" I said. | KI()/MORNING | moi confused * | cl | heartbeat@said
"Where's ^whose, honey?" said my mom. | KI()/MORNING | maman confused * | cl | sting ; heartbeat@honey
He was right ^there. He was sitting next to me. He waved at her. | KI()/MORNING | osc@.42 confused wave ; moi@-.42 shocked | two | heartbeat@right ; heartbeat@waved
She looked right ^through him. | KI()/MORNING | maman smile | cl | heartbeat ; sting@through
"Mrs. Lee?" said Oscar. "It's ^me. I'm here every Wednesday." | KI()/MORNING | osc worried * | cl | heartbeat@me ; heartbeat@Wednesday
She picked up the ^syrup. | KI()/MORNING | maman happy | up | tick@syrup ; heartbeat
The bus driver closed the door right on his ^backpack. He didn't even look in the mirror. | rue() | osc shocked | up | thud@door ; heartbeat@mirror

At school, the teacher called ^everybody's name. | ECO() | prof smile * | up | bell@school ; tick@teacher
She didn't call ^his. | ECO() | oscg sad | cl | heartbeat ; sting@his
Somebody hung their coat on ^him. | ECO() | oscg shocked | up | boing@coat ; heartbeat@him
At recess, we play soccer. He's a really good goalie. They used him as the ^post. | champ() | oscg sad tpose | full | tick@soccer ; boing@post
"Juno," he said. "Am I a ^ghost?" | ECO() | oscg scared * | cl | heartbeat@Juno ; heartbeat@ghost
I pinched him. "^Ow!" | ECO() | oscg angry * | cl | pop@pinched ; boing@Ow
He wasn't a ghost. Nobody had ^taken him. | ECO() | moi determined | cl | ding@ghost ; heartbeat@taken
That's not what "missing" ^means. | WAL(*POS()) | | at 0,1.6,-1 2.6 | heartbeat@missing ; sting@means
He was ^right there. And nobody was looking. | rue() | oscg sad | full | heartbeat@right ; sting@looking
''', '''
"Wait," said Oscar. He was looking at the ^janitor's closet. "There's somebody in there." | ECO() | oscg confused point * | up | heartbeat@Wait ; creak@somebody
There was a man, eating a ^plum. He was sort of… pale. | VIDE() | waltg smile sit | full | creak@man ; tick@plum ; sting@pale
It was the heater ^man. | VIDE() | moi shocked | cl | sting@man
"You can ^see me?" he said. He dropped the plum. | VIDE() | waltg shocked * | cl | heartbeat@see ; thud@dropped
"You're number forty-one," I ^said. "You went missing last week." | VIDE() | moi amazed * | cl | tick@number ; heartbeat@week
"I didn't go ^anywhere," he said. "I fixed your heater yesterday. You said thank you to the heater." | VIDE() | waltg sad * | cl | heartbeat@anywhere ; boing@thank ; heartbeat

He took us to the ^library. | nrue() | waltg@.42 smile walk ; moi@-.42 worried walk | two | tick@took ; creak@library
"This is where we all go," he said. "Nobody ever looks ^in here." | LIB() | waltg smile | full | creak@go ; boing@looks
And they were ^all there. All of them. | LIB() | rosag@-.45 smile ; oscg@.45 amazed | two | sting@all ; magic@them
There was the lunch lady. There was the man who feeds the ^ducks. | LIB() | rosag happy wave | up | chime@lunch ; tick@ducks
There were twins. They'd been playing the same game of chess since ^spring. | LIB() | leag@-.45 bored ; leabg@.45 bored | two | tick@twins ; boing@spring
There was my old bus driver. There was a clown. Nobody'd noticed that he was ^gone. That's a really bad clown. | LIB() | waltg@-.45 smile ; lucasxg@.45 sad | two | tick@driver ; boing@clown ; boing@bad
Forty-one people. They'd been here the ^whole time. | LIB() | moi shocked | cl | heartbeat@people ; sting@whole
"How does it ^happen?" I said. | LIB() | moi worried * | cl | heartbeat@happen
"It's not a big thing," said the lunch lady. "It's lots of little ones. One day, nobody says ^hi." | LIB() | rosag sad * | cl | heartbeat@little ; heartbeat@hi
"The next day, somebody shuts a door on ^you. And they don't say sorry." | LIB() | waltg sad * | cl | thud@door ; heartbeat@sorry
"And then, there's a whole day when nobody looks at you. Not ^once." | LIB() | rosag sad * | cl .9 | heartbeat@whole ; sting@once
"And that's ^it." | LIB() | oscg scared | cl | heartbeat ; heartbeat@it
''', '''
"But I looked at him," I said. "I look at him every ^day." | LIB() | moi cry * | cl | heartbeat@looked ; hearts@day
"That's why you can still see him," said the heater man. "For ^now." | LIB() | waltg sad * | cl | chime@still ; sting@now
I looked at Oscar. He was a bit paler than he'd been at ^lunch. | LIB() | oscg worried | cl | heartbeat@paler ; heartbeat@lunch
"Who makes the ^posters?" I said. | LIB() | moi determined * | cl | thud@makes ; sting@posters
Nobody ^knew. | LIB() | rosag@-.45 worried shrug ; waltg@.45 worried shrug | two | tick ; heartbeat@knew

There's an old print shop on Fifth Street. It's been closed since nineteen seventy-^four. | nrue() | | at 0,1.8,-3 7 | creak@print ; heartbeat@closed
There was a ^light on. | PRS() | | at -0.4,1.3,-2.4 4.6 | creak ; sting@light
Clunk. ^Clunk. Clunk. | PRS() | | at -1.2,1.2,-2.4 3 | thud@Clunk ; thud ; thud
There was an old man. He had ink all over his ^hands. | PRS() | quig@.5 determined | up | heartbeat@old ; tick@ink ; sting@hands
"^You!" I yelled. "Why are you doing this?" | PRS() | moi angry point * | up | thud@You ; shake@You
He turned around, really ^slowly. | PRS() | quig@.4 shocked | cl | creak@turned ; heartbeat@slowly
"You can ^see me," he said. | PRS() | quig@.4 cry * | cl | heartbeat@see ; hearts@me
He'd been missing for ^fifty years. | PRS() | moi shocked | cl | sting@fifty
"I'm the only one who ^notices," he said. "I see them, when they're starting to go." | PRS() | quig@.4 sad * | cl | heartbeat@notices ; heartbeat@go
"So I put up their face. One day early. I thought, if somebody saw it, they'd ^run. They'd go and find them. They'd say hi." | PRS() | quig@.4 sad * | cl .9 | tick@face ; heartbeat@run ; hearts@hi
"And what do they ^do?" I said. | PRS() | moi sad * | cl | heartbeat@do
"They look at the ^poster," said the old man. | PRS() | quig@.4 cry * | cl .85 | heartbeat@look ; sting@poster
''', '''
I ran back to the library, to tell ^them. | nrue() | moi determined run | full | thud@ran ; tick@library
And the boy with the orange shirt said, "Where'd you ^go?" | LIB() | oscg confused * | cl | heartbeat@orange ; heartbeat@go
And I looked at ^him. | LIB() | moi confused | cl | heartbeat ; heartbeat@looked
I knew that I ^knew him. | LIB() | moi worried | cl .9 | heartbeat@knew ; sting
"Juno?" he said. "It's ^me." | LIB() | oscg cry * | cl | heartbeat@Juno ; heartbeat@me
Orange shirt. ^Sharks. Something about sharks. | LIB() | moi scared think | cl | tick@Orange ; heartbeat@Sharks
"^Oscar," I said. "Oscar. Oscar. Oscar." I wrote it on my hand. | LIB() | moi cry * | cl | thud@Oscar ; thud ; thud ; heartbeat@hand
"You're forgetting ^me," he said. | LIB() | oscg cry * | cl .9 | heartbeat@forgetting ; sting

I ran outside. I needed to tell my mom. I needed to tell ^anybody. | nrue() | moi cry run | up | thud@outside ; heartbeat@anybody
My mom was on the phone. "Mom," I said. "Mom. ^Mom." She held up one finger. She didn't turn around. | HAL()/DARK | maman@0 r180 phone | up | heartbeat@phone ; heartbeat@finger ; sting@around
And there was a new poster on the ^wall. | WAL(*POS("moi")) | | at 0,1.5,-1 3.8 | heartbeat@new ; sting@wall ; shake@wall
It was ^me. | WAL(*POS("moi")) | | at 0,1.6,-1 2.4 | sting@me ; heartbeat
I thought about it. I'd been with the missing people all ^day. | nrue() | moi shocked | cl | heartbeat@thought ; heartbeat@day
I hadn't talked to my mom. I hadn't talked to my teacher. And nobody'd ^asked. | nrue() | moi cry | cl .9 | heartbeat@mom ; tick@teacher ; heartbeat@asked
It was nine o'clock. I had three ^hours. | nplace(hour=9, minute=0) | | HORL | bell@nine ; tick@three ; sting@hours
And I looked at that poster. And I thought: that's a ^terrible poster. | nrue() | moi determined | cl | tick@poster ; ding@terrible
''', '''
It's got my face on it. It's got a date. It doesn't say one single thing about ^me. | WAL(*POS("moi")) | | at 0,1.5,-1 3 | tick@face ; tick@date ; thud@single
It doesn't say that I'm scared of moths. It doesn't say that I can do a perfect ^duck. | WAL(*POS("moi")) | | at 0,1.6,-1 2.5 | boing@moths ; boing@duck
"Turn on the ^machine," I said. | PRS() | moi determined * | cl | thud@Turn ; click@machine
And all night long, I asked them ^questions. | LIB() | moi@-.42 smile hold ; rosag@.42 smile | two | tick@night ; chime@questions
What makes you laugh? What do you hate? What's the best thing you ever ^found? | LIB() | waltg happy * | cl | boing@laugh ; tick@hate ; ding@found
Clunk. Clunk. ^Clunk. | PRS() | | at -1.2,1.2,-2.4 3 | thud@Clunk ; thud ; thud

And in the morning, there were forty-one new posters on the ^wall. | LIN("HE FIXES YOUR HEATER.", "HE WHISTLES.", "HE LIKES PLUMS.", "HIS NAME IS WALT.", red=(3,)) | | at 0,1.55,-1 3.5 | chime@morning ; sting@wall
The baker stopped to read ^one. | rue() | boulanger confused | up | tick@baker ; heartbeat@one
"Plums," he said. "I know a guy who likes ^plums." | rue() | boulanger smile think * | cl | tick@Plums ; chime@plums
And he looked across the ^street. | rue() | waltg@0 worried | full | heartbeat@looked ; heartbeat@street
"Morning, ^Walt!" said the baker. | rue() | boulanger happy wave * | up | chime@Morning ; ding@Walt
And Walt had ^colors again. | rue() | walt amazed | cl | magic@Walt ; confetti@colors
"She sneaks you extra fries. She sings to the soup." "^Rosa!" yelled the whole third grade. | rue() | rosa love | cl | tick@fries ; boing@soup ; confetti@Rosa ; hearts
One after the other. Like ^lights. | rue() | lea@-.45 laugh ; leab@.45 laugh | two | ding@One ; ding@other ; magic@lights
The twins got a chess board. The clown got a ^pie, right in the face. He'd never been so happy. | rue() | lucasx laugh cheer | up | tick@chess ; pop@pie ; confetti@happy
There was only one poster ^left. And there wasn't a word on it. | WAL(B(0, -1.0, 1.46, 1.98, 0.03, 0.78, "#f8f4e4")) | | at 0,1.5,-1 3.6 | heartbeat@only ; sting@word
There was a boy, standing next to me. He was so pale that I could hardly ^see him. | rue() | oscg cry | cl | heartbeat@boy ; heartbeat@see
And I ^didn't know what to write. | rue() | moi cry | cl .9 | heartbeat ; sting
''', '''
I looked at my hand. There was a word on it. "^Oscar." | rue() | moi confused hold | cl | heartbeat@hand ; tick@Oscar
And I closed my ^eyes. | rue() | moi sleepy | cl .9 | heartbeat@closed
Kindergarten. I drew on the wall. The teacher was so ^mad. She said, "Who's got the red crayon?" | ECO() | prof angry * | cl | tick@Kindergarten ; thud@mad ; heartbeat@crayon
And this boy that I'd never even talked to took it out of my hand. And he ^ate it. | ECO() | osc proud eat | cl | tick@boy ; pop@ate ; boing
"What crayon?" he said. His teeth were ^red. | ECO(B(0, -1.35, 0.01, 0.01, 0.01, 1.2, "#c8202e")) | osc happy * | cl | boing@crayon ; ding@red
"HE ATE A ^CRAYON FOR ME!" I yelled. In front of the whole town. | place() | moi laugh * | up | thud@CRAYON ; shake@yelled
"You said you'd never ^tell anybody that!" said Oscar. | place() | osc embarrassed * | cl | boing@tell ; magic
And everybody ^laughed. Because they'd all heard him. | place() | maman@-.45 laugh ; papa@.45 laugh | two | confetti@laughed ; chime@heard
"^Oscar!" said my mom. "Have you had breakfast?" | place() | maman happy * | cl | hearts@Oscar ; chime@breakfast
I hugged him so hard that he ^squeaked. | place() | moi@-.4 love hug ; osc@.42 laugh | two | hearts@hugged ; boing@squeaked

There's still a poster every morning. But now, they say ^"found." | WAL(*POS("osc", "FOUND", "ATE A CRAYON")) | | at 0,1.5,-1 3.4 | tick@poster ; ding@found
And there's a coffee shop on Fifth Street. The old man goes there every day. Somebody asked him his ^name. | SHOP() | qui happy sit | full | ding@coffee ; hearts@name
It had been fifty years. He had to ^think about it. | SHOP() | qui laugh think | cl | heartbeat@fifty ; boing@think
"^Arthur," he said. | SHOP() | qui love * | cl .9 | chime@Arthur ; hearts
But this morning, there was one that I didn't ^know. | rue() | moi confused | up | tick@morning ; heartbeat@know
There's no face on it. It just says: "They're watching a ^video right now. And nobody's asked them how they are today." | LIN("MISSING: TOMORROW", "THEY'RE WATCHING", "A VIDEO RIGHT NOW.", "NOBODY ASKED THEM", "HOW THEY ARE.", red=(0,)) | | at 0,1.4,-1 3.9 | heartbeat@face ; sting@video ; heartbeat@asked
So. ^Hi. How are you? | rue() | moi@-.42 smile wave ; osc@.42 happy wave | two | hearts@Hi ; chime@How
Subscribe. And tell me one thing about ^you that nobody knows. We'll put it on the wall. | rue() | moi happy point | up | "SAY ONE THING"@one ; ding@wall ; hearts@you
''']
CAST["lucasx"] = {"skin": "#ffffff", "shirt": "#e8433a", "shirt_detail": "buttons", "shirt2": "#ffd23a", "pants": "#3a8ae0", "shoes": "#ffd23a", "hair": {"style": "afro", "color": "#ff5a2a"}}
CAST["leab"] = dict(CAST["lea"], shirt="#4a9ae0")
for k in ("lea", "leab", "lucasx"): CAST[k + "g"] = GHO(CAST[k])
run = chapters("missing", CH, "In this town, the missing posters go up a day early 📌 | Full Story")
