import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#e8b890", "shirt": "#e8a02a", "shirt_detail": "overalls", "shirt2": "#8a4a2a", "pants": "#8a4a2a", "shoes": "#3a7a5a", "hair": {"style": "bowl", "color": "#7a3a1a"}}, ("#7a3a1a", "bob", "#6a8a4a"))
KIT_ = {"skin": "#e8b890", "shirt": "#3a7a8a", "shirt_detail": "hoodie", "shirt2": "#ffffff", "pants": "#3a3a4a", "shoes": "#c8433a", "hair": {"style": "ponytail", "color": "#7a3a1a"}, "kid": True, "scale": .9, "fscale": .92}
CAST["kit"] = KIT_
CAST["fak"] = dict(KIT_, skin="#d4c0b8")
CAST["ff"] = dict(CAST["moi"], skin="#d4bcb0")
CAST["abel"] = {"skin": "#d8a888", "shirt": "#4a5a4a", "shirt_detail": "scarf", "shirt2": "#c8433a", "pants": "#4a4038", "shoes": "#2a2018", "hair": {"style": "bald"}, "beard": "#e8e8ec", "hat": {"type": "beanie", "color": "#c8433a"}}
CAST["mabel"] = {"skin": "#cfc8cc", "shirt": "#7a6a8a", "shirt_detail": "scarf", "shirt2": "#d8d0e0", "dress": "#7a6a8a", "hair": {"style": "bun", "color": "#e8e8f0"}}
FO = lambda *p: rue(*p)
def HND(c1="#e8b890", c2="#e8b890", s1="#e8a02a", s2="#3a7a8a", *p):   # two hands holding, close up
    return rue(B(-.62, 0, .8, .24, .24, 1.0, s1), B(-.16, 0, .26, .26, .26, .99, c1), B(.62, 0, .8, .24, .24, 1.0, s2), B(.14, .03, .3, .28, .3, .98, c2), *[B(-.04, .19, .07, .06, .05, 1.0 + .07 * i, c2) for i in range(4)], *p)
HN2 = lambda *p: HND("#e8b890", "#d4c0b8", "#e8a02a", "#3a7a8a", *p)
HN6 = lambda *p: HND("#e8b890", "#d4c0b8", "#e8a02a", "#3a7a8a", *[B(.04 + .1 * i, .2, .07, .3, .05, .84, "#c8b4ac") for i in range(3)], *p)
RUL = lambda *l: paper(list(l), size=.28)
LAK = lambda *p: champ(B(0, -4.4, 18, .05, 6, .02, "#5a7a88"), *p)
SH = lambda x, z, s=1.0, k="#9aa4ac": [B(x, z, .5 * s, .8 * s, .3 * s, .75 * s, k), B(x, z, .36 * s, .36 * s, .32 * s, 1.55 * s, k), *[B(x + a * s, z, .2 * s, .75 * s, .24 * s, 0, k) for a in (-.13, .13)]]
LOOKS = {"FO": "FOG", "HND": "FOG", "HN2": "FOG", "HN6": "FOG", "LAK": "FOG", "RUL": "INDOOR_WARM"}; ZS = {"FO": 0, "LAK": 0}
CH = ['''
In this town, when the fog comes, you hold somebody's ^hand. | FO() | moi@-.42 scared ; kit@.42 worried | two | hook "HOLD MY HAND" ; heartbeat@fog ; sting@hand
You hold it, and you don't let ^go. | HND() | | at 0,1.1,0 1.7 | heartbeat@hold ; sting@go
And you make really, really sure that it's ^theirs. | FO() | moi worried | cl | heartbeat@sure ; sting@theirs ; shake@theirs
The fog comes off the lake. It's about four times a ^year. There's a siren. | LAK() | | at 0,1.4,-1 4.4 | creak@fog ; bell@siren ; bell
You've got about two ^minutes. | nplace(hour=4, minute=10)/OVERCAST | | HORL | tick@two ; heartbeat@minutes
There are people who tie themselves ^together. There's a family on our street who all wear one big sweater. | rue(B(0, .22, 1.9, .6, .1, .75, "#c8433a")) | mamie@-.55 smile ; papi@.55 smile | two | tick@tie ; boing@sweater

I'm Finn. I'm ten. That's my sister. Her name's Kit. She's ^fifteen. | rue() | moi@-.45 happy wave ; kit@.45 bored | two | ding@Finn ; boing@fifteen
She says that I breathe too ^loud. | rue() | kit angry * | at 0,1.7,0 2.05 | boing@breathe
I say that she smells like ^ham. | rue() | moi smug * | cl | boing@ham
So we were walking home from school. And we were having a ^fight. It was about a sandwich. | rue() | moi@-.45 angry ; kit@.45 angry | two | thud@fight ; boing@sandwich
And we were shouting so loudly that we didn't hear the ^siren. | rue()/OVERCAST | kit angry * | at 0,1.7,0 2.05 | bell@shouting ; bell@siren ; sting
And then I couldn't see my ^shoes. | FO() | moi shocked | cl | sting@shoes ; heartbeat
"Kit?" I said. And a hand came out of the white. And it took ^mine. | FO() | moi scared reach | up | heartbeat@Kit ; sting@mine
"I've ^got you," said Kit. | HN2() | | at 0,1.1,0 1.6 | hearts@got ; heartbeat
And I was so happy. And then somebody shouted, from a long way ^behind me. | FO() | moi happy | cl | ding@happy ; heartbeat@shouted ; sting@behind
"FINN! WHERE ^ARE YOU?" | FO(*SH(.9, -4.2, 1.0, "#a8b2ba")) | moi@-.4 shocked | up | sting ; sting@ARE ; heartbeat
It was my ^sister. | HN2() | | at 0,1.1,0 1.2 | heartbeat ; sting@sister ; shake@sister
''', '''
So whose hand was I ^holding? | FO() | moi scared | cl | heartbeat ; sting@holding
There are ^rules for this. They teach you them in first grade. There's a song. | RUL("1. DON'T LET GO.", "2. DON'T LOOK.", "3. DON'T TELL IT.") | | at 0,1.5,-1 3.7 | tick@rules ; chime@song
Everybody laughs at the song. It's got a ^clapping bit. Nobody laughs when there's fog. | ECO() | moi@-.45 laugh ; lea@.45 laugh | two | boing@clapping ; heartbeat@fog
It goes: if you've got the ^wrong one, don't let go. | ECO() | prof worried * | up | chime@goes ; sting@wrong
Because if you let go, then it knows that you ^know. | ECO() | prof scared * | cl | heartbeat@let ; sting@know
And nobody's ever written the next bit of the ^song. | ECO() | prof sad | cl .85 | heartbeat@next ; sting@song
So I didn't scream. I didn't pull. I said, "Oh, good. It's ^you." | FO() | moi scared * | cl | heartbeat@scream ; heartbeat@pull ; tick@Oh
"Of course it's ^me," said the hand. | FO(*SH(.55, -2.6, 1.0, "#8a949c")) | moi@-.45 scared | up | sting@me ; heartbeat
And it squeezed my fingers. It did it three times. That's what my sister ^does, when I'm scared. She'd never admit it. | HN2() | | at 0,1.1,0 1.4 | thud@squeezed ; heartbeat@three ; sting@does

And we ^walked. | FO() | moi@-.4 scared walk ; fak@.4 smile walk | two | thud ; heartbeat@walked
It was a really good hand. It was the right size. It'd even got her ^ring on. | HN2(B(.1, .2, .1, .09, .06, 1.08, "#ffd23a")) | | at 0,1.1,0 1.5 | tick@size ; ding@ring
It was just a bit ^wet. | HN2(*[B(-.2 + .14 * i, .1, .04, .07, .04, .84 - .03 * (i % 2), "#8ab8d0") for i in range(4)]) | | at 0,1.05,0 1.3 | sting@wet ; creak
"You're very ^quiet, Finn," it said. | FO() | fak smile * | at 0,1.7,0 2.05 | heartbeat@quiet
"I'm just tired," I said. "We've got ^math tomorrow." | FO() | moi embarrassed * | cl | boing@math
"What's ^math?" it said. And then it said, "I'm joking." | FO() | fak smile * | at 0,1.7,0 2.05 | sting@math ; boing@joking ; heartbeat
"^Tell me about math," it said. | FO() | fak happy * | at 0,1.7,0 1.75 | heartbeat ; sting@Tell ; heartbeat@about
''', '''
Now, my sister has never, ever asked me about ^math. | FO() | moi worried | cl | tick@never ; sting@math
And behind us, she was still shouting. She was getting further ^away. | FO(*SH(.9, -4.6, 1.0, "#aeb8c0")) | moi@-.4 sad | up | heartbeat@shouting ; sting@away
"Who's ^that?" I said. | FO() | moi scared * | cl | heartbeat
"That's one of ^them," it said. "Don't listen. They're very good at voices." | FO() | fak worried * | at 0,1.7,0 2.05 | sting@them ; heartbeat@voices
"What do they ^want?" I said. "They're just cold," it said. "They only want somebody to walk home with." | FO() | fak sad * | at 0,1.7,0 2.05 | heartbeat@want ; creak@cold ; heartbeat@home
And I thought: oh, you're ^clever. | FO() | moi scared | cl .85 | sting@clever
So I tried to ^test it. "What did I get you for your birthday?" I said. | FO() | moi determined * | cl | tick@test ; heartbeat@birthday
And it stopped ^walking. | HN2() | | at 0,1.1,0 1.5 | thud@stopped ; heartbeat ; heartbeat@walking
"Something ^nice," it said. | FO() | fak smile * | at 0,1.7,0 1.75 | heartbeat ; sting@nice
It was a potato. I'd drawn a ^face on it. | rue(B(.62, .3, .3, .36, .26, 1.0, "#c89a5a"), *[B(.62 + a, .44, .05, .05, .02, 1.22, "#16161c") for a in (-.07, .07)], B(.62, .44, .14, .03, .02, 1.1, "#16161c")) | kit@-.1 bored | up | boing@potato ; pop@face
She said it was the worst present that she'd ever had. She's still ^got it. It's on her shelf. | rue() | kit embarrassed | at 0,1.7,0 2.05 | boing@worst ; hearts@got

And the ground was getting ^soft. | FO(B(0, .6, 8, .03, 3, .0, "#6a6048")) | moi scared walk | full | creak@ground ; sting@soft
I know our street. It's all ^road. It isn't soft anywhere. | FO() | moi worried | cl | thud@road ; heartbeat@soft
And I couldn't hear any cars. I couldn't hear any birds. I could only hear my shoes. And I couldn't hear ^its shoes at all. | FO() | moi scared | up | heartbeat@cars ; heartbeat@birds ; tick@shoes ; sting@its
"Where are we ^going?" I said. | FO() | moi scared * | cl | heartbeat
"^Home," it said. | FO() | fak happy * | at 0,1.7,0 1.75 | sting ; heartbeat ; creak
And I could hear the ^lake. | LAK() | moi@-.4 scared ; fak@.4 happy | two | creak@hear ; sting@lake ; heartbeat
''', '''
And then there was somebody ^else in the fog. | FO(*SH(-.4, -3.4, 1.15), *SH(.45, -3.4, 1.1)) | | at 0,1.3,-2.4 3.2 | heartbeat ; sting@else
It was old Mr. Abel. He lives by the ^bridge. He was out with his wife. | FO() | abel@-.45 smile ; mabel@.45 smile | two | ding@Abel ; thud@bridge
They were holding hands. They're always holding ^hands. Everybody says how sweet it is. | HND("#d8a888", "#cfc8cc", "#4a5a4a", "#7a6a8a") | | at 0,1.1,0 1.6 | hearts@holding ; hearts@sweet
"Evening, Finn," he said. "Evening, ^Kit." | FO() | abel smile wave * | up | ding@Evening ; tick@Kit
And then he looked at my face. And then he looked down at my ^hand. | FO() | abel worried | cl | heartbeat@face ; sting@hand
And he went very ^still. | FO() | abel scared | cl .85 | heartbeat ; heartbeat@still
"Ah," said Mr. ^Abel. | FO() | abel sad * | cl .85 | heartbeat

And he bent down, as if he was tying his ^shoe. And he whispered. | FO() | abel worried bow * | up | creak@bent ; heartbeat@whispered
He's got a really quiet voice, Mr. Abel. I'd always thought that he was ^shy. | FO() | abel sad | cl | heartbeat@quiet ; tick@shy
"Don't you let ^go, son," he said. "I've had this one for forty years." | FO() | abel sad * | cl | sting@go ; heartbeat@had ; sting@forty
I looked at Mrs. Abel. She was smiling at ^nothing. Her sleeve was dripping. | FO(B(.75, .25, .05, .1, .05, .55, "#8ab8d0"), B(.75, .25, .05, .08, .05, .3, "#8ab8d0")) | mabel@.1 smile | up | heartbeat@smiling ; sting@dripping ; creak
"Does she ^know that you know?" I whispered. | FO() | moi scared * | cl | heartbeat ; sting@know
"I've never liked to ^ask," he said. | FO() | abel embarrassed * | cl | heartbeat ; boing@ask
"The first year was the ^worst," he said. "She kept trying to get me to go swimming." | FO() | abel worried * | cl | heartbeat@first ; creak@swimming
"She makes very good ^coffee." | FO() | abel smile * | cl | ding@coffee ; heartbeat
And they walked off, into the ^white. | FO(*SH(-.4, -3.8, 1.15, "#a4aeb6"), *SH(.45, -3.8, 1.1, "#a4aeb6")) | | at 0,1.3,-2.6 3.4 | thud ; heartbeat@walked ; creak@white
''', '''
I didn't want one for ^forty years. | LAK() | moi scared | cl | heartbeat ; sting@forty
I had water in my ^shoes. | LAK(B(0, .4, 10, .1, 3, .0, "#5a7a88")) | moi scared | full | creak@water ; heartbeat@shoes
And it was cold. And it was up to my ankles. And that hand was still so ^gentle. | HN2() | | at 0,1.1,0 1.3 | creak@cold ; heartbeat@ankles ; sting@gentle
"Nearly there," it said. "You're doing ^great, Finn." | LAK() | fak happy * | at 0,1.7,0 2.05 | heartbeat@Nearly ; sting@great
And I nearly fell over. Because that's when I ^got it. | LAK() | moi shocked | cl | thud@fell ; ding@got
In ten whole years, my sister has never told me that I was doing ^great. | rue() | kit bored cross_arms | up | tick@ten ; boing@great
It could do her voice. It could do her ring. But it didn't know the most important thing about ^us. | LAK() | moi amazed | cl | heartbeat@voice ; tick@ring ; sting@us
It didn't know that we're ^horrible. | rue() | moi@-.45 angry ; kit@.45 angry | two | ding@horrible ; boing
She once put my toothbrush in a fish. I once told her whole class that her middle name's ^Gertrude. | HAL() | moi@-.45 smug ; kit@.45 angry | two | boing@fish ; boing@Gertrude

And there were ^voices, all around me now. There were loads of them. | LAK(*SH(-1.6, -3.4, 1.0), *SH(0, -4.2, 1.0, "#aab4bc"), *SH(1.5, -3.2, 1.0)) | moi@0,0 scared look_around | full | heartbeat@voices ; sting@loads
"Finn!" "Over ^here, Finn!" "This way, sweetie!" They all sounded like her. | LAK(*SH(-1.2, -2.6, 1.0, "#8a949c"), *SH(1.2, -2.8, 1.0, "#8a949c")) | moi@0,0 scared | up | sting@Finn ; sting@Over ; sting@way ; heartbeat@sounded
So I took the biggest ^breath that I've ever taken. | LAK() | moi determined | cl .85 | heartbeat@biggest ; tick@breath
And I shouted, "KIT SMELLS LIKE ^HAM!" | LAK() | moi angry * | cl .8 | sting@shouted ; boing@HAM ; shake@HAM
And it all went ^quiet. | LAK(*SH(-1.6, -3.4, 1.0), *SH(0, -4.2, 1.0, "#aab4bc"), *SH(1.5, -3.2, 1.0)) | | at 0,1.3,-1.6 4.0 | heartbeat ; heartbeat@quiet
''', '''
All the voices ^stopped. You could tell that they were thinking about it. | LAK(*SH(-1.2, -2.6, 1.0, "#8a949c"), *SH(1.2, -2.8, 1.0, "#8a949c")) | | at 0,1.3,-1.6 3.4 | heartbeat@stopped ; boing@thinking
"That's a ^lovely smell," said one of them. | LAK(*SH(0, -2.6, 1.0, "#8a949c")) | | at 0,1.3,-2.2 2.2 | heartbeat ; boing@lovely
"What a kind thing to ^say," said another one. | LAK(*SH(0, -2.9, 1.0, "#929ca4")) | | at 0,1.3,-2.4 2.0 | heartbeat ; boing@say
And then, from way over on the left, somebody screamed. "SHUT ^UP, FINN! I HAD A SHOWER!" | FO() | kit angry * | at 0,1.7,0 2.05 | sting@screamed ; thud@SHUT ; shake@UP ; boing@SHOWER
It was the best thing that I've ever ^heard. | LAK() | moi cry | cl | hearts@best ; hearts@heard ; chime
"YOU BREATHE LIKE A ^DONKEY!" she shouted. She was getting closer. | FO() | kit@0,-.6 angry run | full | boing@DONKEY ; thud@closer
"YOUR FEET ARE ^WEIRD!" I shouted. | LAK() | moi laugh * | cl | boing@WEIRD ; shake@WEIRD
"I HOPE YOU GET ^SCURVY!" she shouted. We'd just done pirates. | FO() | kit angry * | at 0,1.7,0 2.05 | sting@HOPE ; boing@SCURVY ; tick@pirates

And the hand squeezed ^mine. It squeezed really hard. | HN6() | | at 0,1.1,0 1.5 | sting@squeezed ; creak@hard ; heartbeat
"Don't talk to it like ^that," it said. "It'll hear you." | LAK() | fak worried * | at 0,1.7,0 2.05 | heartbeat ; sting@hear
And it'd started to have a few more ^fingers. | HN6() | | at .05,1.05,0 1.15 | creak@started ; sting@fingers ; shake@fingers
And then my sister came out of the fog. She was soaking wet. She was absolutely ^furious. | LAK() | kit angry hands_hips | up | thud@came ; hearts@furious
And she was holding ^somebody's hand. | LAK() | kit@-.42 angry ; ff@.42 smile | two | heartbeat ; sting@holding ; shake@hand
It was ^me. | LAK() | ff happy | cl .8 | sting@me ; heartbeat ; heartbeat
''', '''
So there were ^four of us. | LAK() | fak@-1.35 smile ; moi@-.5 scared ; kit@.45 scared ; ff@1.3 smile | at 0,1.15,0 3.2 | heartbeat@four ; sting
There was me. I was holding a ^wrong Kit. | LAK() | fak@-.42 smile ; moi@.42 scared | two | tick@me ; sting@wrong
And there was Kit. She was holding a wrong ^me. He had his shoes on the wrong feet. That bit was pretty good, actually. | LAK() | kit@-.42 worried ; ff@.42 smile | two | sting@me ; boing@feet
And nobody could let ^go. | HN2() | | at 0,1.1,0 1.5 | heartbeat@nobody ; sting@go
You could tell that they were getting ^impatient. The water was up to our knees. | LAK(B(0, .5, 10, .42, 3, .0, "#5a7a88")) | fak@-.42 bored ; ff@.42 bored | two | creak@impatient ; heartbeat@water ; sting@knees
And Kit looked at me. And I looked at Kit. And she did this thing with her ^eyebrows. | LAK() | kit determined | at 0,1.7,0 2.05 | heartbeat@looked ; tick@eyebrows
You've got to understand. We share a ^bathroom. I know every single thing that her eyebrows can say. | LAK() | moi surprised | cl | boing@bathroom ; ding@eyebrows
They said, "Follow my ^lead, stupid." | LAK() | kit angry | at 0,1.7,0 1.75 | tick@Follow ; hearts@stupid
"What are you two ^doing?" said the wrong Kit. "Nothing," we said. We've had a lot of practice at that one. | LAK() | fak confused * | at 0,1.7,0 2.05 | heartbeat@doing ; boing@Nothing ; tick@practice

"Oh, dear," said Kit, very loudly. "I've got an ^itchy nose." | LAK() | kit happy * | at 0,1.7,0 2.05 | ding@dear ; boing@itchy
"Me ^too," I said. "What terrible luck." | LAK() | moi happy * | cl | boing@too
"Could you hold ^this for one second?" said Kit. | LAK() | kit smile give * | up | heartbeat@hold ; sting@second
And she took her wrong Finn's hand. And I took my wrong Kit's ^hand. | HND("#d4bcb0", "#d4c0b8", "#e8a02a", "#3a7a8a") | | at 0,1.1,0 1.9 | heartbeat@wrong ; heartbeat ; heartbeat@hand
And we put them ^together. | HND("#d4bcb0", "#d4c0b8", "#e8a02a", "#3a7a8a") | | at 0,1.1,0 1.3 | thud@together ; magic@together
And we ^let go. | LAK() | moi@-.42 scared ; kit@.42 scared | two | sting@let ; heartbeat ; heartbeat
''', '''
And the two of them stood there. They looked at each ^other. | LAK() | ff@-.42 smile r40 ; fak@.42 smile r-40 | two | heartbeat@stood ; heartbeat@other
"I've ^got you," said the wrong Kit. | LAK() | fak happy * | at 0,1.7,0 2.05 | sting@got ; hearts
"I've got ^you," said the wrong Finn. | LAK() | ff happy * | cl | hearts@you
And they were so ^happy. They'd both caught one. | LAK() | ff@-.42 love ; fak@.42 love | two | hearts@happy ; boing@caught
And off they went, hand in hand, straight into the ^lake. | LAK(*SH(-.4, -3.2, .95, "#9aa4ac"), *SH(.4, -3.2, 1.0, "#9aa4ac")) | | at 0,1.0,-2.2 3.2 | thud@off ; creak@lake ; chime
"You're doing ^great," I heard one of them say. | LAK(*SH(-.4, -4.4, .95, "#b0bac2"), *SH(.4, -4.4, 1.0, "#b0bac2")) | | at 0,1.0,-2.8 3.6 | heartbeat@heard ; hearts@great

And Kit grabbed my hand. It was dry. It was much too ^tight. | HND() | | at 0,1.1,0 1.6 | thud@grabbed ; hearts@dry ; boing@tight
"If you ^ever tell anybody that I cried," she said. | LAK() | kit cry * | at 0,1.7,0 2.05 | hearts@ever ; heartbeat@cried
"You smell like ^ham," I said. And she laughed so much that she had to sit down. | LAK() | moi@-.42 happy ; kit@.42 laugh | two | boing@ham ; hearts@laughed
And the fog went. It goes really quickly. And there was the whole town, in the sunshine, all holding ^hands. | place() | mamie@-1.35,-.3 smile ; papi@-.5,-.3 smile ; boulanger@.5,-.3 smile ; prof@1.35,-.3 happy | at 0,1.3,-.3 3.9 | magic@went ; chime@sunshine ; hearts@hands
And Mr. Abel was walking home, over the ^bridge. He gave me a wave. He used his other hand. | rue() | abel@-.4 smile wave ; mabel@.4 smile | two | ding@bridge ; heartbeat@other

That was on Monday. And everything's gone back to ^normal. | HAL() | moi happy | up | ding@normal
Except for one thing. On Tuesday, Kit said that I could have the last ^pancake. | KI(B(0, -1.8, .6, .05, .5, .95, "#f4f4f8"), B(0, -1.8, .44, .1, .38, 1.0, "#d89a4a")) | kit smile give | up | tick@Tuesday ; ding@pancake
And on Wednesday, she asked me about ^math. | HAL() | kit happy * | at 0,1.7,0 2.05 | heartbeat@Wednesday ; sting@math
And this morning, she patted me on the head. "You're doing ^great, Finn," she said. | HAL() | kit happy * | at 0,1.7,0 1.75 | heartbeat@patted ; sting@great ; heartbeat
And her hand was ^wet. | HAL() | moi shocked | cl .85 | creak ; sting@wet ; shake@wet
Subscribe. And tell me, quickly: what's the ^rudest thing that your brother or sister's ever said to you? It might save your life. | rue() | moi scared point * | up | "WHAT DID THEY SAY?"@rudest ; heartbeat@quickly ; ding@save ; sting@life
''']
run = chapters("fog", CH, "In this town, when the fog comes, you hold somebody's hand 🌫️ | Full Story")
