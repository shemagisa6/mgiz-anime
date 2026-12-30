import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#d8a070", "shirt": "#f0b030", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#3a6a8a", "shoes": "#d84a5a", "hair": {"style": "bun", "color": "#1e120c"}, "freckles": True}, ("#1e120c", "long", "#5a8a6a"),
     gus={"skin": "#f8dcc4", "shirt": "#5a7ae0", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#4a4a3a", "shoes": "#2a2a2a", "hair": {"style": "bowl", "color": "#d8a040"}, "kid": True, "scale": .7, "fscale": .8, "glasses": True},
     op={"skin": "#d8a070", "shirt": "#c8d0dc", "shirt_detail": "tie", "shirt2": "#8a3a3a", "pants": "#3a3a4a", "shoes": "#2a2020", "hair": {"style": "messy", "color": "#1e120c"}, "beard": True, "hat": {"type": "headphones", "color": "#2a2a2a"}},
     dadh={"skin": "#d8a070", "shirt": "#c84a3a", "shirt_detail": "buttons", "shirt2": "#f4e0c0", "pants": "#3a3a4a", "shoes": "#2a2020", "hair": {"style": "messy", "color": "#1e120c"}, "beard": True},
     lady={"skin": "#f0d8c8", "shirt": "#3a6a6a", "shirt_detail": "collar", "shirt2": "#f0e8d0", "pants": "#2a3a3a", "hair": {"style": "long", "color": "#8a8a90"}, "hat": {"type": "bow", "color": "#c84a5a"}})
def BO(x=0, z=-2.4, on=True, c="#c8323a"):   # the phone booth, open in front
    return [B(x, z - 0.55, 1.5, 2.7, 0.08, 0, c), B(x - 0.72, z, 0.1, 2.7, 1.1, 0, c), B(x + 0.72, z, 0.1, 2.7, 1.1, 0, c), B(x, z, 1.66, 0.18, 1.3, 2.7, c), B(x, z, 1.3, 0.14, 1.0, 2.88, c), B(x, z + 0.6, 1.4, 0.34, 0.06, 2.42, "#f8f0d8"), TXT("ASK ME", x, z + 0.65, 2.59, 1.2, 0.24, "#a82028"),
            B(x, z - 0.42, 0.5, 0.7, 0.16, 1.15, "#1c1c22"), B(x, z - 0.32, 0.26, 0.26, 0.04, 1.28, "#e8d8a0"), B(x, z - 0.32, 0.56, 0.13, 0.14, 1.74, "#2c2c34"), glow(x, z - 0.1, 0.4, 0.06, 0.4, 2.62, "#fff0b0" if on else "#4a4a4a", 1.2 if on else 0)]
PB = lambda *p: place(*BO(), *p); NB = lambda *p: nplace(*BO(), *p)
RECV = lambda c="#c8323a": CL(B(0, -1.0, 1.0, 1.4, 0.3, 0.7, "#1c1c22"), B(0, -0.82, 0.56, 0.56, 0.05, 0.95, "#e8d8a0"), B(0, -0.78, 0.2, 0.2, 0.05, 1.13, "#1c1c22"), B(0, -0.85, 1.3, 0.24, 0.26, 1.82, c), B(-0.55, -0.85, 0.26, 0.3, 0.3, 1.66, c), B(0.55, -0.85, 0.26, 0.3, 0.3, 1.66, c))
POL = [o for i in range(4) for o in (B(1.5 + 0.35 * i, -1.5 - 2.6 * i, 0.16, 3.4, 0.16, 0, "#5a4030"), B(1.5 + 0.35 * i, -1.5 - 2.6 * i, 0.9, 0.12, 0.12, 3.0, "#5a4030"))]
EXC = lambda *p, **k: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#3a3230", wall_texture="plaster", floor="#4a3a30", pieces=[B(0, -4.0, 5.2, 2.7, 0.3, 0.5, "#6a4a30"), *[glow(-2.35 + 0.36 * (i % 14), -3.82, 0.12, 0.12, 0.05, 1.1 + 0.36 * (i // 14), ("#ffc040", "#ff6a4a", "#8ae0a0", "#e8e0c0")[(i * 7) % 4], 1.0) for i in range(70)], B(0, -3.3, 5.2, 0.1, 0.9, 0.9, "#7a5638"), *p], **k)
EXN = lambda *p: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#3a3230", wall_texture="plaster", floor="#4a3a30", pieces=[B(0, -4.0, 5.2, 2.7, 0.3, 0.5, "#4a3424"), *[B(-2.35 + 0.36 * (i % 14), -3.82, 0.12, 0.12, 0.05, 1.1 + 0.36 * (i // 14), "#1e1814") for i in range(70)], glow(-0.91, -3.8, 0.13, 0.13, 0.06, 1.82, "#ffc040", 1.5), B(0, -3.3, 5.2, 0.1, 0.9, 0.9, "#5a4028"), *p])
CHAIR = lambda x=0, z=-2.6: [B(x, z, 0.7, 0.1, 0.7, 0.45, "#7a3a3a"), B(x, z - 0.32, 0.7, 0.9, 0.1, 0.5, "#7a3a3a"), B(x, z, 0.12, 0.45, 0.12, 0, "#2a2a2a")]
CRN = [B(2.6, -3.4, 1.8, 1.1, 1.4, 0.4, "#f0b020"), B(2.3, -3.4, 0.9, 0.9, 1.2, 1.5, "#f0b020"), B(1.4, -3.4, 0.24, 3.6, 0.24, 1.2, "#e0a010", rz=0.45), B(0.62, -3.0, 0.05, 1.3, 0.05, 3.1, "#2a2a2a")]
LOOKS = {"PB": "DAY_SUN", "NB": "NIGHT", "RECV": "INDOOR_COOL", "EXC": "INDOOR_WARM", "EXN": "DARK"}
ZS = dict(PB=-1.2, NB=-1.2, EXC=-1.9, EXN=-1.9)
IN = "at 0,1.6,-2.2 3.0"; BB = "at 0,1.55,-2.4 4.2"
CH = ['''
In this town, there's a phone that never ^lies. | NB() | | at 0,1.6,-2.4 3.6 | hook "IT NEVER LIES" ; bell ; sting@lies
It's in the red booth, on the square. You get one question a year, on your ^birthday. | PB() | | BB | ding@booth ; bell@birthday
You pick it up. You don't say hello. You just ^ask. | PB() | papi@0,-2.1 worried phone | up | click@pick ; tick@ask
And a voice tells you the ^truth. | RECV() | | at 0,1.5,-1 2.7 | heartbeat ; magic@truth
The baker asked if his bread was any ^good. | PB() | boulanger@0,-2.1 happy phone | up | tick ; ding@good
"It's ^fine," said the phone. | PB() | boulanger@0,-2.1 shocked phone | cl | click ; boing@fine
He didn't open for a ^week. | SHOP() | boulanger cry | up | boing@week ; heartbeat
My teacher asked if her husband really liked her ^singing. | rue() | prof embarrassed | up | chime ; boing@singing
She doesn't have a husband ^anymore. | rue() | prof proud * | cl | thud@anymore ; ding
That's the thing about the phone. You can ask it anything. But you can't un-ask ^it. | place() | maire worried * point_up | up | tick@anything ; sting@it

I'm Ada. I just turned ^ten. | PB() | moi happy wave | up | chime@Ada ; confetti@ten
When I was five, I asked if fish ^sleep. When I was six, I asked if fish dream. | PB() | moi@0,-2.1 smile phone | up | tick@sleep ; boing@dream
It said yes. It said, "Mostly about ^bigger fish." | RECV() | | at 0,1.5,-1 2.5 | click@yes ; boing@bigger
It's always been nice to me. My friend Gus says it's never nice to ^him. | PB() | moi@-.45 smile ; gus@.45 bored cross_arms | two | hearts@nice ; boing@him
But this year, I had a real ^question. | NB() | moi worried | cl | heartbeat ; tick@question
My mom says my dad's a ^sailor. She says he's far away, on a boat, and he'll be back. | KI() | maman smile * | up | tick@sailor ; heartbeat@back
She's been saying it for ^nine years. | KI() | maman sad | cl | heartbeat@nine
So I picked up the ^phone. And I asked it. "Where's my dad?" | NB() | moi@0,-2.1 worried phone * | up | click@phone ; heartbeat@dad
It didn't answer right ^away. It always answers right away. | RECV() | | at 0,1.5,-1 2.3 | heartbeat@away ; heartbeat
Then it said: "Right ^behind you." | NB() | moi@0,-2.1 shocked phone | cl .9 | sting@behind ; shake@behind
''', '''
I turned around so fast that I hit my ^head. | NB() | moi@0,-2.1 shocked look_around | up | thud@head ; shake@head
There was ^nobody. | nplace() | | at 0,1.4,-2 5.4 | heartbeat@nobody
Just the square. The fountain. A pigeon, looking ^guilty. | place()/SUNSET | | at 0,1.2,-3.5 5.0 | tick@square ; boing@guilty
But the phone never ^lies. | NB() | | at 0,1.6,-2.4 3.4 | heartbeat ; sting@lies

I told my mom. She was cutting ^carrots. She stopped. | KIN() | maman shocked | up | tick@carrots ; thud@stopped
"What did it say? The exact ^words." | KIN() | maman worried * | cl | heartbeat ; tick@words
"Right behind ^you." | KIN() | moi worried * | cl | sting@you
She sat down on the floor. She started to laugh. And then she wasn't ^laughing. | KIN() | maman@0,-1.2 cry | up | chime@laugh ; heartbeat@laughing
"He's not a sailor," I said. "Is ^he?" | KIN() | moi sad * | cl | heartbeat ; heartbeat@he
"No, baby. He gets ^seasick in the bathtub." | KIN() | maman@0,-1.2 cry * | cl | boing@seasick ; hearts@bathtub
"I don't know where he is. One night, he went out to make a phone call. And he never came ^home." | KIN() | maman@0,-1.2 sad * | cl .9 | heartbeat@out ; sting@home

I needed another question. But I had to wait a whole ^year. | LIT() | moi sad | up | tick ; tick@year
"I've got one," said ^Gus. | rue() | gus smug point_up * | up | ding@Gus
His birthday's on Tuesday. He's been saving his question for ^two years. | rue() | gus proud | cl | tick@Tuesday ; ding@two
"I was going to ask if I'll ever be ^tall." | rue() | gus embarrassed * | cl | boing@tall
He looked down at his shoes. They were pretty ^close. | rue() | gus sad | full | boing@close
"I don't really want to ^know," he said. "Take it." | rue() | gus@-.45 smile give ; moi@.45 love | two | hearts@know ; chime@Take
That's the nicest thing anybody's ever ^given me. | rue() | moi cry hug | cl | hearts@nicest ; hearts@given
So on Tuesday, we both squeezed into the ^booth. | PB() | moi@-.32,-2.1 worried ; gus@.34,-2.1 worried phone | two 1.05 | thud@squeezed ; bell@booth
"What's ^behind Ada?" asked Gus. | PB() | gus@0,-2.1 worried phone * | up | click ; heartbeat@behind
And the phone said: "A ^wire." | RECV() | | at 0,1.5,-1 2.2 | click ; sting@wire
''', '''
It comes out of the back of the ^booth. It's black, and it's as thick as my thumb. | place(*BO(), B(0.95, -2.9, 0.09, 2.4, 0.09, 0, "#141414"), B(2.4, -2.9, 3.0, 0.09, 0.09, 0.02, "#141414")) | | at 0.8,0.9,-2.6 3.0 | tick@booth ; tick@thumb
I'd walked past it every day of my ^life. | rue() | moi amazed | cl | heartbeat ; ding@life
We followed it. Behind the ^bakery. Behind the school. Up onto the poles. | rue(*POL) | moi@-.6 determined walk ; gus@.2 worried walk | two 1.15 | tick@bakery ; tick@school ; tick@poles
And then, into the ^forest. | foret(*POL) | | at 0.4,1.6,-3 5.0 | heartbeat@into ; sting@forest
"It's getting dark," said Gus. "And I have ^short legs." | foret(*POL) | gus scared * | up | heartbeat@dark ; boing@short
There's a building in there. No windows. Just a door, and about two hundred ^wires. | foret(B(0, -4.4, 4.4, 3.0, 2.0, 0, "#6a6058"), B(0, -3.36, 1.1, 2.1, 0.06, 0, "#3a2a20"), B(0, -3.38, 2.6, 0.4, 0.05, 2.4, "#e8dcc0"), TXT("TELEPHONE CO.", 0, -3.34, 2.6, 2.4, 0.26, "#3a2a20"), *[B(-2 + 0.45 * i, -4.0, 0.05, 2.6, 0.05, 3.0, "#141414", rz=0.12 * (i - 4)) for i in range(9)])/OVERCAST | | at 0,1.7,-3.4 4.4 | creak@door ; sting@wires
The sign said, "Closed. Nineteen ^thirty-one." | paper(["TELEPHONE CO.", "CLOSED", "1931"]) | | at 0,1.4,-1.0 2.7 | tick@Closed ; heartbeat@Nineteen
But I could hear it. ^Humming. | foret() | moi scared | cl | heartbeat ; magic@Humming

Inside, there was a wall of little ^lights. Hundreds of them. | EXC() | | at 0,1.7,-3.8 3.6 | creak ; magic@lights
There was a name under every one. Baker. School. ^Mayor. | EXC() | moi@0,-2.6 r180 amazed | up | tick@Baker ; tick@School ; tick@Mayor
And a ^chair. | EXC(*CHAIR()) | | at 0,0.9,-2.6 2.8 | heartbeat@chair
There was a coffee on the desk. It was still ^hot. | CL(B(0, -1.0, 2.4, 0.1, 1.0, 0.9, "#7a5638"), B(0, -1.0, 0.36, 0.4, 0.36, 1.0, "#f0ece0"), B(0.24, -1.0, 0.1, 0.22, 0.08, 1.09, "#f0ece0"), B(0, -1.0, 0.28, 0.03, 0.28, 1.39, "#3a2010")) | | at 0,1.25,-1 2.2 | tick@coffee ; sting@hot
"I want to go home," said ^Gus. | EXC() | gus scared shiver * | up | heartbeat ; boing@Gus
Then every light on the wall went ^out. | EXN() | moi scared | cl | click@light ; thud@out
Except for ^one. | CL(glow(0, -1.0, 0.3, 0.3, 0.1, 1.4, "#ffc040", 1.6), B(0, -0.98, 1.0, 0.24, 0.06, 0.95, "#f0e8d0"), TXT("ADA", 0, -0.94, 1.07, 0.7, 0.2, "#2a2a2a"))/DARK | | at 0,1.3,-1 2.0 | magic@one ; heartbeat
It had my name ^on it. | EXN() | moi shocked | cl .9 | heartbeat@name ; sting@on
And a voice came out of the ^wall. The phone's voice. Only it was crying. | EXC() | moi shocked | cl .85 | heartbeat@voice ; heartbeat@crying
"You shouldn't have come here, ^pumpkin." | EXC() | moi cry | cl .8 | heartbeat@come ; hearts@pumpkin
''', '''
There's only one person who ever called me ^pumpkin. | EXC() | moi cry | cl | heartbeat ; hearts@pumpkin
I was one. I don't remember it. But my ^ears did. | EXC() | moi amazed | cl .9 | heartbeat@remember ; magic@ears
"^Dad?" | EXC() | moi cry * | cl .8 | heartbeat@Dad
And there he was, in the chair. Like when your eyes get used to the ^dark. | EXC(*CHAIR()) | op@0,-2.5 y.45 cry sit | up | magic@there ; sparkles@dark
You could see the lights right ^through him. | EXC(*CHAIR()) | op@0,-2.5 y.45 sad sit | cl | magic@lights ; sting@through

"You were so sick," he said. "You were one year old. The doctors had stopped ^talking to us." | EXC(*CHAIR()) | op@0,-2.5 y.45 sad sit * | cl | heartbeat@sick ; heartbeat@talking
"So I went to the ^phone. I asked it: how do I save her?" | NB() | dadh@0,-2.1 cry phone | up | click@phone ; heartbeat@save
"And do you know what it ^said?" | EXC(*CHAIR()) | op@0,-2.5 y.45 sad sit * | cl .9 | tick ; heartbeat@said
"It said: somebody has to ^answer." | RECV() | | at 0,1.5,-1 2.1 | sting@answer ; heartbeat
There was a lady in this chair before ^him. Since nineteen thirty-one. | EXC(*CHAIR()) | lady@0,-2.5 y.45 sad sit | up | tick@lady ; heartbeat@Since
She took off her headset. She put on her ^hat. And she said, "Good luck, sweetheart." | EXC() | lady smile wave * | up | click@headset ; chime@hat ; sting@luck
And the next morning, my ^fever was gone. | LIT()/MORNING | maman cry hug | up | chime@morning ; hearts@fever

"You're the ^voice," I said. "It was always you." | EXC() | moi amazed * | cl | heartbeat@voice ; hearts@always
"I'm not allowed to say. It'll only let me tell the truth, and only if somebody ^asks." | EXC(*CHAIR()) | op@0,-2.5 y.45 sad sit * | cl | tick@allowed ; heartbeat@asks
"I get you for one ^minute a year," he said. "I spend the other three hundred and sixty-four days getting ready." | EXC(*CHAIR()) | op@0,-2.5 y.45 cry sit * | cl .9 | hearts@minute ; heartbeat@ready
"I read ^eleven books about fish." | EXC(*CHAIR()) | op@0,-2.5 y.45 laugh sit * | cl .9 | boing@eleven ; hearts@fish
I tried to hug him. My arms went right ^through. | EXC(*CHAIR()) | moi@0,-1.7 r180 sad reach | up | heartbeat@hug ; thud@through
''', '''
"So ^leave," I said. "Take off the headset. Put on your hat." | EXC() | moi determined * | cl | thud@leave ; tick@headset
"I can't. Somebody has to ^answer. If I get up, it takes the next person who walks in." | EXC(*CHAIR()) | op@0,-2.5 y.45 worried sit * | cl | heartbeat@answer ; sting@next
We both looked at ^Gus. Gus took three steps back. | EXC() | gus scared headshake | full | boing@Gus ; tick@three
"Then let's cut the ^wire." | EXC() | moi determined * | cl | ding@wire
"Then the line goes dead. And I'm ^on the line, Ada." | EXC(*CHAIR()) | op@0,-2.5 y.45 sad sit * | cl | heartbeat@dead ; sting@on
"There's got to be a ^way!" | EXC() | moi angry * | cl .9 | thud@way
He didn't want to say it. But I'd asked. So he ^had to. | EXC(*CHAIR()) | op@0,-2.5 y.45 worried sit | cl | heartbeat ; tick@had
"There's one. The phone tells the truth. Always. If it ever ^couldn't… just once… it would break. And I'd be free." | EXC(*CHAIR()) | op@0,-2.5 y.45 amazed sit * | cl .9 | magic@truth ; sting@couldn't ; chime@free
"So tell a ^lie!" said Gus. | EXC() | gus happy jump | up | ding@lie
"I've tried. For ^nine years. My mouth won't do it." | EXC(*CHAIR()) | op@0,-2.5 y.45 sad sit * | cl | heartbeat@tried ; heartbeat@nine

So we needed a question. A question with no true ^answer. | EXC() | moi@-.4 think ; gus@.45 think | two | tick@question ; sting@answer
I wrote ^sixty of them that night. | LITH() | moi sleepy | up | tick@sixty ; tick
"What's the last ^number?" There isn't one. That's the truth. It doesn't break. | paper(["LAST NUMBER?", "NOPE"]) | | at 0,1.4,-1.0 2.7 | tick@number ; thud@break
"What's the best ^pizza?" That one almost worked. | paper(["BEST PIZZA?", "ALMOST"]) | | at 0,1.4,-1.0 2.7 | ding@pizza ; boing@almost
And in the morning, there was a truck on the ^square. | place(*BO(), *CRN) | | at 0.6,1.7,-2.6 5.0 | thud@truck ; sting@square
And a poster, with the mayor's ^signature. "The phone will be removed. This Friday." | paper(["PHONE BOOTH", "REMOVED", "FRIDAY"], first="#c8323a") | | at 0,1.4,-1.0 2.6 | tick@poster ; sting@Friday
''', '''
"It's ^old," said the mayor. "It's ugly. It's a danger to the public." | place(*BO(), *CRN) | maire proud * | up | tick@old ; boing@danger
Somebody had asked it where the money for the swimming ^pool went. | place(*BO(), *CRN) | maire embarrassed | cl | ding@money ; boing@pool
We don't have a swimming ^pool. | place() | maire scared | cl .9 | thud@pool ; tick
And if that booth came down on Friday, the line was ^dead. And my dad was on the line. | NB() | moi scared | cl | heartbeat@down ; sting@dead

It was Wednesday. We needed a question. And we needed somebody with a ^birthday. | rue() | moi@-.45 worried run ; gus@.45 worried run | two 1.1 | tick@Wednesday ; bell@birthday
We knocked on every ^door in town. | rue() | moi determined | up | thud@knocked ; thud@every ; thud@door
Nobody wanted to ^help. Nobody even wanted to go near it. | rue() | boulanger@-.5 worried ; prof@.5 worried | two | tick@help ; heartbeat@near
Because everybody's got one question that they're scared ^of. | rue() | papi sad | cl | heartbeat ; sting@of
"Was it my ^fault?" said the baker. "I'd ask it that. So I never go." | SHOP() | boulanger sad * | cl | heartbeat@fault ; heartbeat@never
I didn't know what to say to that. I bought a ^bread. It was more than fine. | SHOP() | moi@-.45 smile hold h=bread ; boulanger@.45 cry | two | hearts@bread ; ding@fine

I got home at nine. I told my mom ^everything. The chair. The headset. The fish. | KIN() | moi cry * | up | heartbeat@everything ; hearts@fish
She listened. Then she went and got a ^box. | KIN() | maman cry hold | up | tick ; creak@box
There was a little card inside. It was her birthday card. For ^Friday. | KIN() | maman smile hold | cl | chime@card ; ding@Friday
"I only ever asked it one thing," she said. "Eight years ago. I asked it: is he coming ^back?" | NB() | maman@0,-2.1 cry phone | up | heartbeat@one ; heartbeat@back
"I never went ^again." | KIN() | maman sad * | cl | heartbeat@again
"Why? What did it ^say?" | KIN() | moi worried * | cl | tick ; heartbeat@say
"It said: when she's clever ^enough." | KIN() | maman cry * | cl .85 | hearts@clever ; sting@enough
''', '''
Friday. Ten in the ^morning. The whole town was there. | place(*BO(), *CRN)/OVERCAST | boulanger@-1.5 worried ; prof@-.7 worried ; papi@1.5 worried | two 1.1 | bell@Friday ; heartbeat@town
The hook came ^down on top of the booth. | place(*BO(), *CRN)/OVERCAST | | at 0.4,2.2,-2.6 3.8 | creak@hook ; thud@down
"It's my ^birthday," said my mom. And she walked right under the crane. | place(*BO(), *CRN)/OVERCAST | maman determined walk | up | ding@birthday ; heartbeat@crane
"Ma'am, you can't," said the ^mayor. | place()/OVERCAST | maire shocked reach * | up | boing@mayor
Gus stood in front of him. Gus comes up to his ^belt. | place()/OVERCAST | maire@.5 confused ; gus@-.4 angry cross_arms | two 1.15 | thud@stood ; boing@belt
"Ask me why there's no ^pool," said Gus. | place()/OVERCAST | gus smug * | cl | ding@pool
The mayor sat ^down. | place()/OVERCAST | maire embarrassed sit | full | thud@down

My mom picked up the ^phone. Her hands were shaking. | PB()/OVERCAST | maman@0,-2.1 worried phone | up | click@phone ; heartbeat@shaking
"Hello, ^you," she said. | PB()/OVERCAST | maman@0,-2.1 cry phone * | cl | hearts@you
You're not supposed to say ^hello. | RECV() | | at 0,1.5,-1 2.5 | heartbeat@hello
And then I whispered it to her. I'd found it at four in the ^morning. It was so small. | PB()/OVERCAST | moi@-.32,-2.0 determined * ; maman@.32,-2.1 worried phone | two 1.05 | tick@whispered ; magic@small
She asked: "Is your answer to this question going to be ^no?" | PB()/OVERCAST | maman@0,-2.1 determined phone * | cl .9 | heartbeat@answer ; sting@no

^Think about it. | place()/OVERCAST | moi smug point * | cl | ding@Think
If he says yes, then it's not no. So yes is a ^lie. | paper(["YES", "= LIE"], first="#2a8a4a") | | at 0,1.4,-1.0 2.4 | tick@yes ; thud@lie
If he says no, then it was no. So he should've said ^yes. | paper(["NO", "= LIE TOO"], first="#c8323a") | | at 0,1.4,-1.0 2.4 | tick@no ; thud@yes
There's no true answer. There's never going to be ^one. | RECV() | | at 0,1.5,-1 2.2 | heartbeat@true ; sting@one
The phone went, "I…" Then, "It's…" Then it started to ^smoke. | PB(*[B(0.1 * (i % 3) - 0.1, -2.6, 0.3, 0.3, 0.3, 2.2 + 0.32 * i, "#8a8a90") for i in range(5)])/OVERCAST | maman@0,-1.4 shocked | up | click ; click@Then ; shake@smoke ; dust@smoke
Every phone in town rang, all at ^once. | nrue() | boulanger@-.5 shocked phone ; prof@.5 shocked phone | two | bell@Every ; bell@rang ; bell@once ; shake@once
And then, for the first time since nineteen thirty-one, nobody ^answered. | place(*BO(0, -2.4, False))/OVERCAST | | at 0,1.6,-2.4 3.4 | thud@answered ; heartbeat
''', '''
It was ^quiet. The light in the booth went out. | place(*BO(0, -2.4, False))/OVERCAST | | at 0,1.8,-2.4 3.8 | heartbeat@quiet ; click@out
"Did it work?" said ^Gus. | place()/OVERCAST | gus worried * | cl | tick ; heartbeat@Gus
I didn't know. I didn't want to turn ^around. | place()/OVERCAST | moi scared | cl | heartbeat@know ; heartbeat@around
Then somebody put a hand on my shoulder. It was warm. It didn't go ^through. | place()/OVERCAST | moi@0,0 shocked ; dadh@.1,-.8 cry | at 0,1.6,-.3 2.8 | thud@hand ; hearts@warm ; sting@through
"Right ^behind you," said my dad. | place()/GOLDEN | dadh cry * | cl | hearts@behind ; chime@dad
My mom hit him with her ^purse. Then she held on to him for about an hour. | place()/GOLDEN | maman@-.4 cry hug ; dadh@.4 love | two | boing@purse ; hearts@held
"I've got so much to tell you," he said. "And none of it has to be ^true." | place()/GOLDEN | dadh laugh * | up | chime@tell ; boing@true
He told me I had a ^spider on my head. It was the best lie I ever heard. | place()/GOLDEN | moi@-.45 laugh ; dadh@.45 smug | two | boing@spider ; hearts@best

The booth's still there. But now, it's just a ^phone. | PB()/GOLDEN | | BB | ding ; tick@phone
So if you want to know the truth in our town, you've got to ask each ^other. | rue() | boulanger@-.5 smile * ; prof@.5 smile | two | tick@truth ; hearts@other
The baker finally asked his question. He asked his ^brother. It wasn't his fault. | SHOP() | boulanger cry hug | cl | heartbeat@brother ; hearts@fault
The mayor's building us a ^pool. | place() | maire embarrassed sweep | up | boing@pool
And Gus grew half an ^inch. He's unbearable. | rue() | gus proud hands_hips | up | ding@inch ; boing@unbearable

Last night, I was walking ^home. The square was empty. | nplace() | moi smile walk | up | heartbeat@home ; tick@empty
And the phone ^rang. | NB() | | at 0,1.6,-2.4 3.6 | bell@rang ; sting@rang
I know. I ^know. But you'd have picked it up, too. | NB() | moi worried * | cl | heartbeat ; tick@too
There was a lady's voice on the line. She sounded really ^rested. | NB() | moi@0,-2.1 worried phone | up | click ; heartbeat@rested
"Hello, sweetheart," she said. "Thanks for the ^holiday." | EXC(*CHAIR()) | lady@0,-2.5 y.45 smile sit | up | heartbeat@sweetheart ; sting@holiday
"Now. Ask me ^something." | EXC(*CHAIR()) | lady@0,-2.5 y.45 smug sit * | cl .85 | click ; sting@something ; heartbeat
Subscribe. And tell me: if it could never lie to you… what would you ^ask? | NB() | moi smile * point | cl | "WHAT WOULD YOU ASK?"@what ; bell@ask ; ding@Subscribe
''']
run = chapters("phone", CH, "In this town, this phone never lies ☎️ | Full Story")
