import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#c88a5a", "shirt": "#ff8a2a", "shirt_detail": "hoodie", "shirt2": "#ffffff", "pants": "#2a4a7a", "shoes": "#ffffff", "hair": {"style": "ponytail", "color": "#1a120e"}, "hat": {"type": "headband", "color": "#4ad8c8"}}, ("#1a120e", "long", "#4a9a7a"))
CAST["ted"] = {"skin": "#f4d0b0", "shirt": "#4a7ae8", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#6a5a3a", "shoes": "#e8433a", "hair": {"style": "curly", "color": "#d8a03a"}, "kid": True, "glasses": "#22222a"}
CAST["pell"] = {"skin": "#d8d4d0", "shirt": "#5a5e6a", "shirt_detail": "tie", "shirt2": "#2a2c34", "pants": "#4a4e5a", "shoes": "#14141a", "hair": {"style": "side", "color": "#3a3c44"}, "hat": {"type": "tophat", "color": "#3a3c46"}}
CAST["ada"] = {"skin": "#8a5a3a", "shirt": "#ffd23a", "shirt_detail": "buttons", "shirt2": "#c89a1a", "pants": "#2a3a5a", "shoes": "#2a2a2a", "hair": {"style": "bun", "color": "#c8c8d0"}, "hat": {"type": "beanie", "color": "#c83a3a"}}
CAST["thing"] = {"skin": "#0a0a10", "shirt": "#0c0c12", "pants": "#08080e", "shoes": "#08080e", "hair": {"style": "bald"}, "faceless": True, "scale": 1.45}
def TOW(x=0, z=-6, s=.8, on=True):
    o = [B(x, z, (1.5 - .13 * i) * s, .8 * s, (1.5 - .13 * i) * s, .8 * s * i, ("#f4f0e8", "#e8433a")[i % 2]) for i in range(6)]
    o += [B(x, z, 1.15 * s, .1 * s, 1.15 * s, 4.8 * s, "#2a2a34"), glow(x, z, .6 * s, .55 * s, .6 * s, 4.9 * s, "#ffe88a", .6 if on else .02), B(x, z, .95 * s, .16 * s, .95 * s, 5.45 * s, "#2a2a34"), B(x, z, .5 * s, .2 * s, .5 * s, 5.61 * s, "#e8433a")]
    return o
BM = lambda x0, y0, z, dx, n=9: [glow(x0 + dx * (i + 1), z, .75, .16 + .07 * i, .05, y0 - .035 * i, "#ffe9a0", .16) for i in range(n)]
MER = lambda *p: champ(*TOW(0, -6), *p)
PHA = lambda *p: champ(*TOW(-1.2, -5.5), *BM(-1.2, 4.1, -5.5, .72), *p)
PHO = lambda *p: champ(*TOW(0, -6, on=False), *p)
BED = lambda *p: LITH(*p)
WIN = lambda *p: LITH(glow(1.6, -3.15, 1.5, 1.7, .05, 1.0, "#ffe9a0", .5), B(1.6, -3.1, .07, 1.7, .05, 1.0, "#3a2a1a"), B(1.6, -3.1, 1.5, .07, .05, 1.8, "#3a2a1a"), *p)
CUR = lambda *p: SHOP(*[B(-1.9 + .42 * i, -3.1, .38, 2.1, .14, .7, ("#5a5e6a", "#4a4e5a", "#6a6e7a")[i % 3]) for i in range(10)], *p)
LAM = lambda *p: wall("#8a8f9a", B(0, -2.4, 1.6, .5, 1.2, 0, "#4a4e5a"), glow(0, -2.4, 1.0, 1.4, .9, .5, "#ffe88a", .4), B(0, -2.4, 1.3, .15, 1.1, 1.95, "#c8a040"), *[B(a, -2.0, .06, 1.45, .06, .5, "#c8a040") for a in (-.55, 0, .55)], *p)
LIN = lambda t, *l: paper([t, *l], size=.28)
LOOKS = {"MER": "SUNSET", "PHA": "NIGHT", "PHO": "NIGHT", "BED": "NIGHT", "WIN": "INDOOR_WARM", "CUR": "INDOOR_COOL", "LAM": "INDOOR_WARM"}; ZS = {"MER": -.6, "PHA": -.6, "PHO": -.6, "LAM": -1.0}
CH = ['''
In this town, the lighthouse doesn't look at the ^sea. It looks at us. | PHA() | | at 0,2.7,-5 8.4 | hook "IT LOOKS AT US" ; heartbeat@lighthouse ; sting@us
Every night, it goes round. And it goes through every ^window. | nrue(*BM(-3.4, 2.2, -.6, .72, 10)) | | at 0,1.7,-2 6.6 | tick@night ; magic@window
And there's a rule. When the light comes in, you don't ^move. | WIN() | moi scared | up | heartbeat@light ; sting@move
You count to ^twelve. You don't breathe. And then it goes away. | WIN() | moi scared | cl | tick@count ; heartbeat@breathe ; tick@away
"What happens if it ^sees you?" That's what every kid asks. | rue() | ted worried * | up | heartbeat@happens ; tick@kid
And every mom says the ^same thing. "Then it knows where you live." | HAL() | maman scared * | cl | heartbeat@same ; sting@knows

I'm Noor. I'm ^ten. I'm really good at not moving. | HAL() | moi smile wave | up | chime@Noor ; ding@ten
I once didn't move for so long that a spider moved ^in. | HAL() | moi smug | cl | boing@spider
We've all got ^curtains. They're thick. They're gray. We buy them from Mr. Pell. | CUR() | pell@0 smile | up | tick@curtains ; ding@Pell
Everybody loves Mr. ^Pell. He's got a mint for every kid. He knows everybody's birthday. | CUR() | pell happy give | up | hearts@loves ; ding@mint ; chime@birthday
He's the one who wrote the ^rule. That was a long, long time ago. | CUR() | pell smug | cl | tick@wrote ; heartbeat@ago
"Close them tight," he always says. "It's only ^looking for you." | CUR() | pell smile * | cl .85 | tick@tight ; heartbeat ; sting@looking
And then last Tuesday, I went to sleep. And I ^forgot. | BED() | moi sleepy | up | tick@Tuesday ; sting@forgot
''', '''
I woke up, and my whole room was ^gold. | WIN() | moi surprised | up | magic@room ; sting@gold
It was right on ^me. It was on my face. | WIN(glow(-.9, -.95, .05, .05, .05, .4, "#ffe9a0", .1)) | moi shocked | cl | sting@me ; heartbeat@face
One. Two. ^Three. | WIN() | moi scared | cl .85 | tick@One ; tick@Two ; tick@Three
I didn't move. I didn't blink. Four. Five. ^Six. | WIN() | moi scared | extreme | tick@Four ; tick@Five ; tick@Six ; heartbeat@blink
And it was ^warm. Nobody'd ever told me that. | WIN() | moi amazed | cl | hearts@warm ; chime
It was like when somebody comes in to check that you're ^asleep. | WIN() | moi smile | cl | hearts@check ; heartbeat@asleep
Eleven. Twelve. And it ^stopped. It didn't go away. | WIN() | moi confused | up | tick@Eleven ; tick@Twelve ; sting@stopped
It moved a tiny bit to the ^left. It went onto my wardrobe. | BED(B(1.3, -2.9, 1.3, 2.4, .6, 0, "#7a4a2a"), glow(1.3, -2.57, 1.1, 2.1, .02, .1, "#ffe9a0", .2), B(1.3, -2.55, .04, 2.2, .03, .1, "#3a2212"))/INDOOR_WARM | | at 1.0,1.3,-2.6 3.8 | creak@moved ; heartbeat@wardrobe
And my wardrobe was a little bit ^open. | BED(B(1.3, -2.9, 1.3, 2.4, .6, 0, "#7a4a2a"), glow(1.05, -2.57, .7, 2.1, .02, .1, "#ffe9a0", .2), B(1.72, -2.57, .3, 2.1, .02, .1, "#08080c"))/INDOOR_WARM | | at 1.2,1.4,-2.6 2.8 | creak@little ; sting@open

And something in there went, "^Tsss." | BED(B(1.3, -2.9, 1.3, 2.4, .6, 0, "#7a4a2a"), B(1.3, -2.57, .8, 2.1, .02, .1, "#08080c"), *eyes(1.3, -2.5, 1.55, "#ffffff", .8)) | | at 1.2,1.4,-2.6 2.4 | sting@Tsss ; shake
It sounded like an egg in a ^pan. | BED() | moi shocked | cl | boing@egg ; sting@pan
And a long, black hand came round the door. And it pulled the door ^shut. | BED(B(1.3, -2.9, 1.3, 2.4, .6, 0, "#7a4a2a"), B(1.72, -2.57, .3, 2.1, .02, .1, "#08080c"), *[B(1.5, -2.45, .3, .06, .1, 1.1 + .11 * i, "#0c0c14") for i in range(4)]) | | at 1.2,1.3,-2.6 2.2 | heartbeat@hand ; creak@round ; thud@shut
And the light stayed right there, on my wardrobe. It stayed there ^all night. | WIN() | moi worried | up | magic@stayed ; heartbeat@night
In the morning, my wardrobe was ^empty. And there was a black mark on the wood. It was shaped like fingers. | BED(B(1.3, -2.9, 1.3, 2.4, .6, 0, "#7a4a2a"), *[B(1.1 + .12 * i, -2.58, .07, .4, .03, 1.2, "#140a06") for i in range(4)])/MORNING | | at 1.2,1.4,-2.6 2.6 | tick@morning ; sting@mark ; heartbeat@fingers
''', '''
I told my best friend, ^Teddy. Teddy's got a theory about everything. | rue() | ted happy * | up | tick@friend ; ding@theory
"So the light ^burned it," said Teddy. | rue() | ted surprised * | cl | sting@burned
"So the light's not looking for ^us," I said. | rue() | moi amazed * | cl | heartbeat@looking ; sting@us
"So what's it looking ^for?" said Teddy. And we both looked at all the curtains, all the way down our street. | rue() | ted scared * | cl | heartbeat@for ; heartbeat@curtains
Every house had them. Every ^single house was dark inside. | nrue() | | at 0,1.8,-2 6.4 | tick@house ; sting@dark
We thought we were ^hiding from it. | rue() | moi scared | cl | heartbeat@hiding
"Noor," said Teddy. "Who told us to put them ^up?" | rue() | ted scared * | cl .85 | tick@Who ; sting@up

So we went to the curtain shop. Mr. Pell was in the ^back. He's always in the back. | CUR() | pell@0 smile | full | bell@shop ; creak@back
"Noor!" he said. "Your birthday's in nine days. Have a ^mint." | CUR() | pell happy give * | up | chime@nine ; ding@mint
"Mr. Pell," I said. "Do you ever go ^outside?" | CUR() | moi smile * | cl | heartbeat@ever ; tick@outside
"I burn very ^easily," he said. | CUR() | pell smile * | cl | sting@easily
And Teddy ^dropped his mint. | CUR() | ted shocked | cl | pop@dropped ; heartbeat
It rolled under the counter. And I got down to ^get it. | CUR() | moi confused sit | up | boing@rolled ; tick@get
And I saw his shoes. And everything in that shop had a shadow. The chair had one. The ^cat had one. | CUR(*cat(.9, -1.6, 0, .7, "#2a2a2a", "#4a4a4a")) | | at .3,.6,-1.6 2.8 | tick@shoes ; heartbeat@shadow ; tick@cat
Mr. Pell had ^four. | CUR(*[B(.12 * a + a * .1 * k, -1.45 + (.05 if a > 2 else .1) * k, .26, .02, .13, .01 + .001 * k, "#08080c") for a in (-.75, .35, 1.35, 2.4) for k in range(10)]) | pell@0,-1.7 smile | at .5,.8,-1.2 3.7 | heartbeat@Pell ; sting@four ; shake@four
''', '''
We walked home really ^normally. | rue() | ted@-.4 scared walk ; moi@.4 scared walk | two | boing@normally ; heartbeat
"He's got four ^shadows," said Teddy. "Noor. He's got four shadows." | rue() | ted scared * | cl | heartbeat@four ; sting@shadows
"I ^know," I said. "Keep walking." | rue() | moi worried * | cl | tick@know
I told my mom. She laughed. "Mr. Pell gave me my first ^curtains," she said. | HAL() | maman happy * | cl | boing@laughed ; ding@curtains
And I said, "When you were ^my age?" And she said, "Yes." | HAL() | moi worried * | cl | tick@age ; heartbeat@Yes
"And how old ^was he?" | HAL() | moi scared * | cl .85 | heartbeat@old
And my mom stopped. And I could see her ^thinking about it. And then she couldn't. It just slid off. | HAL() | maman confused think | up | heartbeat@stopped ; magic@thinking ; tick@slid
"Mr. Pell's always been Mr. ^Pell," she said. | HAL() | maman smile * | cl | magic@always ; sting

So there was only one person to ^ask. | MER() | | at 0,2.8,-5 8 | tick@person ; heartbeat@ask
Nobody goes to the lighthouse. There's a sign. It says: "It'll ^know you." | LIN("KEEP OUT.", "IT'LL KNOW", "WHERE", "YOU LIVE.") | | at 0,1.5,-1 3.7 | tick@Nobody ; sting@know
It was in Mr. Pell's ^handwriting. He does his sevens funny. | rue() | ted smug * | cl | ding@handwriting ; boing@sevens
There weren't any sevens on it. Teddy just wanted me to know that he'd ^noticed. | rue() | moi bored | cl | boing@sevens ; ding@noticed
So we went up. There were two hundred and six ^steps. | VIDE(*[B(-1.8 + .4 * i, -2.2, .42, .16, 1.2, .1 + .24 * i, "#8a8f9a") for i in range(10)])/INDOOR_COOL | ted@-1.0,-1.2 worried | full | thud@went ; thud@two ; thud@steps
And at the top, there was a lady. She was about a hundred years old. And she was ^asleep, on her feet. | LAM() | ada@.9 sleepy | at .4,1.4,-1.4 4.2 | creak@top ; heartbeat@hundred ; boing@asleep
Her hands were still ^turning the light. | LAM() | ada@.9 sleepy reach | at .5,1.4,-1.4 3.4 | creak@hands ; magic@turning
''', '''
"^Hello?" I said. | LAM() | moi@-.9 worried * | cl:moi | heartbeat@Hello
She opened one eye. "You're standing in my ^light," she said. | LAM() | ada@.9 angry * | cl:ada | creak@eye ; sting@light
Her name's Ada. She'd been up there for ^sixty-one years. | LAM() | ada@.9 smile | cl:ada | tick@Ada ; heartbeat@years
She's got a bed. She's got a kettle. She's got a really big spoon. She wouldn't tell us what it's ^for. | LAM() | ada@.9 smug | cl:ada | tick@bed ; tick@kettle ; boing@spoon
"Sixty-one years ago," she said, "something came out of the sea. It was ^hungry. And it doesn't like light." | MER(B(0, -3.4, 14, .06, 4, 0, "#1a3a5a"))/NIGHT | thing@0,-2.6 | full | heartbeat@something ; sting@sea ; heartbeat@hungry
"So I turned this thing ^round," she said. "And I looked for it. In every room. Every night. And it ran, and it ran, and it got thinner." | PHA() | | at 0,2.7,-5 7.4 | magic@turned ; tick@looked ; thud@ran ; thud@thinner
"And then, one night," she said, "all the ^curtains closed." | nrue() | | at 0,1.8,-2 6 | heartbeat@night ; sting@curtains ; thud@closed

"What does it ^eat?" said Teddy. | LAM() | ted@-.9 scared * | cl:ted | heartbeat@eat
Ada looked at him. "Have you ever walked into a room," she said, "and forgotten ^why?" | LAM() | ada@.9 sad * | cl:ada | heartbeat@looked ; sting@forgotten
"^Yes," said Teddy. | LAM() | ted@-.9 scared * | cl:ted | tick@Yes
"^That," she said. | LAM() | ada@.9 worried * | cl:ada | sting@That
It comes out of the wardrobe. It sits on the end of your bed. And it eats a little bit of ^you. Just a little bit. | BED() | thing@.5,-2.3 sit ; moi@-.7,-2.6 sleepy | at 0,1.2,-2.4 4.4 | creak@wardrobe ; heartbeat@sits ; sting@you ; heartbeat@little
A birthday. A song. A ^name. Every night, in every house, for sixty years. | HAL() | maman confused | cl | tick@birthday ; tick@song ; sting@name
And in the daytime, it gives you a ^mint. | CUR() | pell smile give | up | heartbeat@daytime ; sting@mint
''', '''
"I'm a hundred and two," said Ada. "My arms are ^tired. I've got maybe one good night left in me." | LAM() | ada@.9 sad * | cl:ada | heartbeat@two ; heartbeat@tired ; tick@left
"So who turns it ^after that?" I said. | LAM() | moi@-.9 worried * | cl:moi | heartbeat@after
And she looked at us. And then she looked at the big ^spoon. It fits into a hole. It's not a spoon. It's a handle. | LAM() | ada@.9 smug hold_up | at .5,1.4,-1.4 3.4 | tick@us ; ding@spoon ; boing@handle
"I could turn that light all night," said Ada. "It won't help. Not with the ^curtains closed." | LAM() | ada@.9 worried * | cl:ada | magic@light ; thud@curtains
And the sun was going ^down. | MER() | | at 0,2.8,-5 7 | heartbeat@sun ; sting@down
So we needed four hundred houses to open their curtains. ^Tonight. And they'd all been scared of that light since they were born. | rue()/SUNSET | moi determined | cl | tick@four ; sting@Tonight ; heartbeat@born

We knocked on ^doors. "Hi! Could you please open your curtains?" | rue()/SUNSET | ted happy wave * | up | thud@knocked ; ding@please
^Slam. | rue()/SUNSET | ted sad | cl | thud@Slam ; shake@Slam
"It's not the bad one! It's the ^good one!" Slam. | rue()/SUNSET | moi worried * | cl | ding@good ; thud@Slam
We did thirty-one houses. We got thirty slams, and a ^cookie. | rue()/SUNSET | ted@-.4 happy ; moi@.4 bored | two | thud@slams ; ding@cookie
And the street went dark. And down at the end, the ^bell on the curtain shop went ding. | nrue() | pell@0,-2.4 smile walk | at 0,1.3,-2.2 5.6 | heartbeat@dark ; bell@bell ; sting@ding
"Children," said Mr. Pell. "It's ^late." | nrue() | pell smile * | cl | heartbeat@Children ; sting@late
''', '''
He was taller than he is in the ^shop. | nrue() | pell@0 smile | at 0,1.0,-.2 3.6 | heartbeat@taller ; sting@shop
"I've been so ^good to this town," he said. "I only take a little." | nrue() | pell smile * | cl | heartbeat@good ; heartbeat@little
"I took your mother's favorite song when she was ^nine. She doesn't miss it. She doesn't know that there was one." | nrue() | pell happy * | cl .85 | chime@song ; heartbeat@nine ; sting@know
And his mouth kept ^on opening. | nrue(B(0, .42, .5, .75, .03, 1.02, "#08080c"), *[B(-.2 + .1 * i, .45, .07, .12, .03, 1.62, "#f4f4f0") for i in range(5)], *[B(-.2 + .1 * i, .45, .07, .12, .03, 1.05, "#f4f4f0") for i in range(5)]) | pell scared | cl | creak@mouth ; sting@opening ; shake@opening
And Teddy did the ^bravest thing that I've ever seen. He threw the mint at him. | nrue() | ted angry point | up | boing@bravest ; pop@threw
It went, "^Tick." It didn't help at all. | nrue() | pell bored | cl | tick@Tick ; boing@help
But I wasn't looking at Mr. Pell. I was looking at ^my house. | nrue() | moi surprised | cl | heartbeat@looking ; chime@house
Because my mom was at the window. She was humming ^something. And she'd stopped, right in the middle. And she looked so confused. | nrue(glow(0, -.9, 1.7, 1.8, .05, .8, "#ffe9b0", .3)) | maman@0,-.6 confused | up | chime@humming ; heartbeat@stopped ; heartbeat@confused

"Mom!" I yelled. "He ^took it! He took the rest of the song!" | nrue() | moi scared * | cl | sting@took ; chime@song ; shake@Mom
And my mom looked at me. And she looked at Mr. Pell. And she looked at all those ^shadows. | nrue(glow(0, -.9, 1.7, 1.8, .05, .8, "#ffe9b0", .3)) | maman@0,-.6 shocked | cl | heartbeat@me ; heartbeat@Pell ; sting@shadows
And she put her hand on the ^curtain. | nrue(glow(0, -.9, 1.7, 1.8, .05, .8, "#ffe9b0", .3), B(.75, -.3, .6, 1.9, .08, .7, "#5a5e6a")) | maman@0,-.6 determined reach | up | heartbeat@hand ; tick@curtain
"^Don't," said Mr. Pell. | nrue() | pell angry * | cl | sting@said
And she ^ripped it down. | nrue(glow(0, -.9, 1.7, 1.8, .05, .8, "#fff0b0", .6)) | maman@0,-.6 angry cheer | up | thud@ripped ; shake@ripped ; magic@down
''', '''
The light came in through the front of my house, and it went out through the ^back. And it hit the house behind. | nrue(*BM(-3.4, 2.0, -.2, .72, 10)) | | at 0,1.6,-1 5.6 | magic@light ; magic@back ; thud@hit
And somebody in there said, "Oh. It's ^warm." | WIN() | papa amazed * | up | hearts@warm
And then there was one more curtain. And then there were ^two. And then it was the whole street. | nrue(*[glow(-3.2 + 1.6 * i, -1.4, .8, .9, .05, 1.1 + .7 * (i % 2), "#ffe9a0", .4) for i in range(5)]) | | at 0,1.7,-1.6 6 | thud@curtain ; thud@two ; confetti@whole ; magic@street
Mr. Pell ran left. There was light on the left. He ran right. There was light on the ^right. | nrue(*BM(-3.4, 1.6, -1.6, .72, 10)) | pell@0 scared run | full | thud@left ; thud@right ; sting
And right up at the top, a really old lady with a really big spoon turned it all the way ^round. | PHA() | | at 0,2.9,-5 7 | creak@spoon ; magic@round ; ding
"^Found you," said Ada. | LAM() | ada@.9 smug * | cl:ada | sting@Found
And he went, "^Tsss." And then there was just a hat. And about nine thousand mints. | nrue(B(0, 0, .7, .06, .7, .02, "#3a3c46"), B(0, 0, .45, .4, .45, .08, "#3a3c46"), *[B(-1.6 + .27 * (i % 13), .1 + .3 * (i // 13), .1, .06, .1, 0, "#f4f8ff") for i in range(39)]) | | at 0,.5,0 2.8 | sting@Tsss ; shake@Tsss ; pop@hat ; pop@mints

And in the morning, my mom was in the kitchen. And she was ^singing. The whole thing. All the way to the end. | KI() | maman happy dance | up | chime@morning ; chime@singing ; hearts@end
It's a terrible song. It's about a ^frog. She sang it eleven times. | KI() | moi@-.45 bored ; maman@.45 laugh | two | boing@frog ; ding@eleven
All over town, people were just stopping in the street, and ^remembering things. | rue() | papi cry | cl | magic@street ; hearts@remembering
Ada came down. All two hundred and six steps. It was her first day off in sixty-one ^years. She had an ice cream. | rue() | ada happy hold | up | thud@steps ; ding@years ; hearts@cream
We take ^turns now. Tonight's my turn. Teddy brought sandwiches. | LAM() | moi@.9 happy ; ted@-.9 happy | at 0,1.4,-1.4 4.6 | magic@turns ; ding@sandwiches
So if there's a light in your window tonight, don't hold your breath. ^Wave. It's just me. I'm checking that you're okay. | PHA() | | at 0,2.8,-5 7.6 | magic@window ; hearts@Wave ; chime@okay
But if somebody ever gives you a ^mint, look down. And count his shadows. | rue() | moi worried * | cl | heartbeat@mint ; sting@count ; shake@shadows
Subscribe. And tell me: what's the ^song that your mom always sings? | rue() | moi happy point | up | "WHAT'S THE SONG?"@song ; chime ; hearts
''']
run = chapters("light", CH, "In this town, the lighthouse looks at us 🔦 | Full Story")
