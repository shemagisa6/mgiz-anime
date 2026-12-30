import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#f0c8a4", "shirt": "#f0a83a", "shirt_detail": "overalls", "shirt2": "#3a5a9a", "pants": "#3a5a9a", "shoes": "#c8433a", "hair": {"style": "pigtails", "color": "#2a1a14"}}, ("#2a1a14", "bob", "#8a5ab8"))
CAST["perk"] = {"skin": "#d8a078", "shirt": "#4a7ac8", "shirt_detail": "buttons", "shirt2": "#ffffff", "pants": "#2a3a5a", "shoes": "#2a2a2a", "hair": {"style": "short", "color": "#9a9aa2"}, "hat": {"type": "cap", "color": "#2a4a8a"}}
CAST["perkl"] = dict(CAST["perk"], skin="#8a7a8a", scale=1.22)
def DOG(x=0, z=0, y=0, s=1.0, c="#c8925a", c2="#8a5a32", m="#f4f0e8", mouth=False, tail=True):
    f = lambda dx, dz, w, h, d, dy, k, **q: B(x + dx * s, z + dz * s, w * s, h * s, d * s, y + dy * s, k, **q)
    return [f(0, 0, .42, .36, .74, .22, c), f(0, .44, .44, .42, .36, .44, c), f(0, .64, .24, .17, .16, .47, m), f(0, .73, .1, .08, .04, .57, "#16161c"), *[f(a, .63, .07, .09, .02, .68, "#16161c") for a in (-.11, .11)], *[f(a, .42, .1, .32, .18, .5, c2) for a in (-.27, .27)],
            *[f(a, b, .12, .24, .12, 0, c2) for a in (-.14, .14) for b in (-.28, .28)], *([f(0, .73, .12, .07, .03, .47, "#7a2030")] if mouth else []), *([f(.0, -.44, .1, .34, .1, .46, c2)] if tail else []), f(0, .3, .46, .07, .2, .44, "#d8323a")]
MB = lambda x=0, z=0, y=0, s=1.0, m=False: DOG(x, z, y, s, mouth=m)
def BOL(x, z, y=.95): return [glow(x, z, .5, .42, .4, y, "#a8dcf4", .15), B(x, z, .54, .05, .44, y + .42, "#e8f4fa"), B(x - .02, z + .21, .22, .13, .03, y + .15, "#ff8a2a"), B(x - .16, z + .21, .08, .18, .03, y + .125, "#ffb03a"), B(x + .05, z + .23, .03, .04, .01, y + .22, "#101014")]
def PAR(x, z, y=1.0): return [B(x, z, .3, .5, .28, y, "#e8323a"), B(x, z, .32, .3, .3, y + .5, "#e8323a"), B(x, z + .19, .1, .12, .12, y + .55, "#ffc83a"), *[B(x + a, z + .16, .06, .07, .02, y + .67, "#16161c") for a in (-.1, .1)], *[B(x + a, z, .08, .4, .24, y + .05, "#3a7ae8") for a in (-.18, .18)], B(x, z - .16, .16, .4, .06, y - .3, "#ffd23a"), B(x, z, .05, y, .05, 0, "#8a5a32"), B(x, z, .7, .05, .05, y - .02, "#8a5a32")]
def HAM(x, z, y=1.0): return [B(x, z, .3, .24, .26, y, "#e8b070"), B(x, z + .14, .18, .1, .03, y + .02, "#fff4e0"), *[B(x + a, z + .14, .05, .05, .02, y + .15, "#16161c") for a in (-.07, .07)], *[B(x + a, z, .08, .08, .05, y + .23, "#c88a5a") for a in (-.1, .1)]]
def LONG(x, z, s=1.0, y=0, sit=False):   # the one behind him: tall, thin, no face
    k = "#0c0c12"
    if sit: return [B(x, z, .34, 1.5, .3, y + .5, k), B(x, z, .34, .62, .32, y + 2.0, k), *[B(x + a, z + .25, .1, 1.5, .1, y + .2, k) for a in (-.32, .32)], *[B(x + a, z + .35, .1, .1, .8, y + .5, k) for a in (-.12, .12)], *eyes(x, z + .18, y + 2.32, "#f4f4ff", .62)]
    return [B(x + a * s, z, .1 * s, 1.75 * s, .1 * s, y, k) for a in (-.11, .11)] + [B(x, z, .36 * s, 1.15 * s, .24 * s, y + 1.7 * s, k), B(x, z, .3 * s, .56 * s, .28 * s, y + 2.85 * s, k)] + [B(x + a * s, z, .08 * s, 1.75 * s, .08 * s, y + .95 * s, k) for a in (-.26, .26)] + eyes(x, z + .16 * s, y + 3.1 * s, "#f4f4ff", .6 * s)
FLO = lambda *p: wall("#4a5a8a", *p, night=True)
SAL = lambda *p: wall("#8a5a4a", B(1.9, -3.2, .8, 1.3, .5, 0, "#5a3a2a"), glow(1.9, -3.0, .36, .4, .3, 1.35, "#ffe0a0", .7), *p, night=True)
KIT = lambda *p: wall("#6a8a8a", B(0, -1.8, 3.2, .1, 1.0, .85, "#a8743f"), *[B(a, -1.8, .12, .85, .12, 0, "#7a5230") for a in (-1.4, 1.4)], *p, night=True)
POR = lambda *p: wall("#3a3040", B(0, -2.9, 1.3, 2.5, .1, 0, "#7a2a2a"), B(0, -2.95, 1.5, 2.7, .08, 0, "#e8dcc8"), B(.45, -2.82, .1, .1, .08, 1.15, "#e8c04a"), B(0, -2.83, .5, .1, .03, 1.25, "#c8a040"), *p, night=True)
OUV = lambda *p: wall("#3a3040", B(0, -2.95, 1.5, 2.7, .08, 0, "#e8dcc8"), B(0, -2.9, 1.24, 2.5, .08, 0, "#05050a"), B(-.95, -2.5, .08, 2.45, .9, 0, "#7a2a2a"), *p, night=True)
PER = lambda *p: wall("#5a6a5a", B(0, -1.9, 2.0, .1, .9, .8, "#8a6038"), *[B(a, -1.9, .1, .8, .1, 0, "#6a4628") for a in (-.85, .85)], *[B(a, -1.8, .3, .04, .3, .9, "#f4f4f8") for a in (-.6, .6)], glow(0, -1.95, .08, .3, .08, .9, "#ffd080", .9), *p, night=True)
QST = lambda *l: paper(list(l), size=.28)
LOOKS = {"FLO": "INDOOR_COOL", "SAL": "INDOOR_WARM", "KIT": "INDOOR_COOL", "POR": "INDOOR_COOL", "OUV": "INDOOR_COOL", "PER": "INDOOR_COOL", "QST": "INDOOR_WARM"}; ZS = {"FLO": -1.6, "SAL": -1.6, "KIT": -2.5, "POR": -1.7, "OUV": -1.7, "PER": -2.6}
DUC = lambda x=0, z=-1.4, y=0, s=1.6: cat(x, z, y, s, "#e8e4ee", "#ffffff")
CH = ['''
In this town, the pets can talk. It's only for one ^hour a year. | SAL(*MB(0, -1.4, 0, 1.5, True)) | | at 0,1,-1.1 3.2 | hook "ONE HOUR A YEAR" ; ding@talk ; sting@hour
It's on the longest night of the year. It starts at eleven, and it stops at ^midnight. | nplace(hour=11, minute=0) | | HORL | bell@night ; tick@eleven ; bell@midnight
You'd think that it'd be magical. It's mostly ^complaints. | SAL(*DUC()) | | at 0,1.08,-1.2 2.92 | magic@magical ; boing@complaints
The baker's cat talked for an hour last year. It was all about one ^chair. | SHOP(*cat(.75, -1.6, 1.0, 1.2, "#e8923a")) | boulanger@-.4 bored | up | tick@hour ; boing@chair
The goldfish says ^hello. And then he says hello. And then he says hello. | KIT(*BOL(0, -1.7)) | | at 0,1.15,-1.6 1.9 | pop@hello ; pop ; boing
And the mayor's parrot could always talk. So he keeps quiet for that hour. He says it's only ^polite. | SAL(*PAR(.8, -1.6)) | maire@-.4 smile | full .9 | tick@parrot ; ding@polite

I'm Olive. And this is ^Meatball. He's fourteen. That's about a hundred, if you're a dog. | rue(*MB(.7, .1, 0, 1.25)) | moi@-.35 happy wave | full .85 | ding@Olive ; hearts@Meatball ; boing@hundred
I got him when I was a ^baby. Or he got me. Nobody's really sure. | rue(*MB(0, .2, 0, 1.4)) | | at 0,1,0.5 3.27 | hearts@baby ; boing@sure
I spend the whole year writing my ^questions. I've only got an hour. You've got to be organized. | QST("1. DO YOU LIKE HATS?", "2. WHY SOCKS?", "3. WHERE'S MY SHOE?") | | at 0,1.5,-1 3.7 | tick@questions ; tick@hour ; ding@organized
So this year, I was sitting on the floor, with my list, at one minute to ^eleven. | FLO(*MB(.75, -1.5, 0, 1.25)) | moi@-.35 happy hold | full .85 | tick@list ; heartbeat@eleven
And the clock went. And Meatball lifted his ^head. | FLO(*MB(0, -1.4, 0, 1.6)) | | at 0,1,-1 3.23 | bell@clock ; magic@head
And he didn't say hello. And he didn't say anything about ^socks. | FLO(*MB(0, -1.4, 0, 1.6)) | moi@-1.0,-1.7 worried | at -0.3,1,-1 2.60 | heartbeat@hello ; boing@socks
And at that exact moment, every single pet in this town said the ^same four words. | nrue(*DOG(-1.2, .2, 0, 1.3, "#5a4a42", "#2a2220"), *DUC(0, .3, 0, 1.5), *DOG(1.2, .2, 0, 1.3, "#f0e8dc", "#c8b8a8")) | | at 0,.8,.4 3.4 | sting@exact ; heartbeat@single ; sting@same
"Don't let him ^in." | FLO(*MB(0, -1.4, 0, 1.6, True)) | | at 0,1,-0.9 3.09 | sting ; heartbeat ; shake@in
''', '''
"Don't let ^who in?" I said. | FLO() | moi scared * | cl | sting@who
"The man with the ^bag," said Meatball. | FLO(*MB(0, -1.4, 0, 1.6, True)) | | at 0,1,-1 3.20 | heartbeat@bag
And I started to laugh. "Meatball, that's the ^mailman," I said. "That's Mr. Perkins. He gives you biscuits." | FLO() | moi laugh * | cl | boing@laugh ; ding@mailman ; tick@biscuits
"Not ^him," said Meatball. "I like him. I mean the one behind him." | FLO(*MB(0, -1.4, 0, 1.6, True)) | | at 0,1,-1 3.13 | tick@like ; sting@behind
There isn't anybody ^behind Mr. Perkins. | rue() | perk happy wave | full | heartbeat@anybody ; ding@Perkins
"There ^is," said Meatball. "He's very tall. He walks in the same footsteps. He's been doing it for years." | rue(*LONG(.5, -1.1, .82))/OVERCAST | perk@-.3 happy walk | at 0,1.45,-.4 4.3 | sting@is ; heartbeat@tall ; thud@footsteps ; heartbeat@years
"People can't see him," he said. "Why do you think that we ^bark?" | FLO(*MB(0, -1.4, 0, 1.6, True)) | | at 0,1,-1 3.17 | heartbeat@see ; sting@bark

And I thought about every dog, on every street, every single ^morning. | rue(*DOG(-1.0, .3, 0, 1.3, "#5a4a42", "#2a2220", mouth=True), *DOG(0, .3, 0, 1.3, "#e8b03a", "#b8801a", mouth=True), *DOG(1.0, .3, 0, 1.3, "#f0e8dc", "#c8b8a8", mouth=True)) | | at 0,.7,.5 3.0 | thud@dog ; thud@street ; sting@morning
"I've been shouting it," said Meatball. "Every day, for fourteen years. And do you know what you ^say?" | FLO(*MB(0, -1.4, 0, 1.6, True)) | | at 0,1,-1 3.13 | thud@shouting ; heartbeat@fourteen ; tick@say
"You say shh, Meatball. It's only the ^mailman." | FLO() | moi embarrassed | cl | tick@shh ; sting@only
"What does he ^do?" I said. "The one behind?" | FLO() | moi scared * | cl | heartbeat@do
"He stops at every door," said Meatball. "And he bends down. And he ^smells it." | nrue(*LONG(.2, -.6, .8)) | | at .2,1.45,-.6 4.4 | thud@stops ; creak@bends ; sting@smells
"He's learning the ^names." | nrue(*LONG(0, -.6, .9)) | | at 0,2.75,-.5 1.3 | heartbeat@learning ; sting@names ; shake@names
''', '''
"What does he ^want?" I said. | FLO() | moi scared * | cl | heartbeat@want
And somebody on top of the bookcase said, "He wants a ^house. Obviously." | SAL(B(0, -2.6, 1.8, 1.5, .5, 0, "#5a3a2a"), *DUC(0, -2.5, 1.5, 1.3)) | | at 0,1.9,-2.3 2.3 | tick@bookcase ; boing@Obviously
That's our cat. Her name's ^Duchess. She knows everything. She just doesn't usually tell you. | SAL(*DUC(0, -1.4, 0, 1.9)) | | at 0,1.08,-1.2 2.77 | ding@Duchess ; boing@usually
"He's been outside since before there ^was an inside," said Duchess. "And he can't come in. Not unless somebody says it." | SAL(*DUC(0, -1.4, 0, 1.9)) | | at 0,1.08,-1.2 2.68 | heartbeat@outside ; sting@unless
"Not unless somebody says ^what?" I said. | SAL() | moi worried * | cl | tick@what
"Come ^in," said Duchess. "People say it all the time. You don't even look." | SAL(*DUC(0, -1.4, 0, 1.9)) | | at 0,1.08,-1.2 2.68 | sting@Come ; heartbeat@time ; tick@look

"But he's been out there for ^years," I said. "Why's everybody scared tonight?" | SAL() | moi confused * | cl | heartbeat@years ; tick@tonight
And Duchess and Meatball looked at each ^other. They never do that. They hate each other. | SAL(*DUC(-.6, -1.4, 0, 1.6), *MB(.65, -1.4, 0, 1.35)) | | at 0,.7,-1.1 2.5 | heartbeat@looked ; sting@other ; boing@hate
"Because everybody can ^talk tonight," said Meatball. "All the things that usually can't." | SAL(*MB(0, -1.4, 0, 1.6, True)) | | at 0,1,-1 3.13 | heartbeat@everybody ; sting@talk
"That means ^him, too." | SAL(*MB(0, -1.4, 0, 1.6, True)) | | at 0,1,-0.9 2.99 | sting@him ; heartbeat ; shake@him
And there was a ^knock at the front door. | POR() | | at 0,1.3,-2.8 2.9 | thud@knock ; thud ; thud ; heartbeat@door
It was eleven fourteen. At ^night. | nplace(hour=11, minute=14) | | HORL | tick@eleven ; sting@night
"Hello, there!" said a cheerful sort of voice. "It's only the ^mailman!" | POR(glow(0, -2.94, 1.24, .05, .05, .0, "#f4f4ff", .9)) | | at 0,1.2,-2.8 2.1 | ding@Hello ; heartbeat@voice ; sting@mailman ; shake@mailman
''', '''
"Who ^is it?" shouted my dad, from upstairs. | SAL() | papa sleepy * | up | boing@is
"^Nobody!" I shouted. | SAL() | moi scared * | cl | sting@Nobody
And I put my eye to the little hole in the door. And all I could see was ^buttons. They went up, and up. | POR(B(0, -2.8, .9, 2.4, .06, .1, "#0c0c12"), *[B(0, -2.75, .1, .1, .03, .4 + .4 * i, "#d8d8e8") for i in range(5)]) | | at 0,1.3,-2.8 2.2 | tick@eye ; sting@buttons ; creak@up
"I've got a ^package for you, Olive," said the voice. | POR(glow(0, -2.94, 1.24, .05, .05, .0, "#f4f4ff", .9)) | | at 0,1.2,-2.8 1.8 | ding@package ; sting@Olive ; heartbeat
I didn't say ^anything. I didn't even breathe. | POR() | moi scared | cl | heartbeat@anything ; heartbeat@breathe
And I heard feet going down our path. They were very slow. And they were very far ^apart. | nrue(*LONG(0, -2.2, .8)) | | at 0,1.45,-2.0 4.6 | thud@feet ; thud@slow ; thud@apart
"He'll go to every ^door," said Meatball. "There's two hundred and fourteen. It only takes one." | SAL(*MB(0, -1.4, 0, 1.6, True)) | | at 0,1,-1 3.13 | heartbeat@door ; sting@one

So we used the ^dogs. | nrue(*MB(0, .2, 0, 1.5, True)) | | at 0,1,0.5 3.27 | ding@dogs
Meatball put his head out of the window, and he barked. And the dog next door ^barked. And the dog after that. | nrue(*DOG(-1.0, .3, 0, 1.3, "#5a4a42", "#2a2220", mouth=True), *DOG(0, .3, 0, 1.3, "#e8b03a", "#b8801a", mouth=True), *DOG(1.0, .3, 0, 1.3, "#f0e8dc", "#c8b8a8", mouth=True)) | | at 0,.7,.5 3.0 | thud@barked ; thud@next ; thud@after
It went right across town in about nine ^seconds. It's a really good system. We'd just never asked. | nplace(hour=11, minute=21) | | HORL | thud@across ; ding@seconds ; tick@asked
"Oh, how lovely," said the mayor. "It's a ^package!" And he had his hand on the door. | POR() | maire happy reach | up | bell@lovely ; sting@package ; heartbeat@hand
And his parrot screamed, in his ^wife's voice, "Harold! Don't you dare!" | SAL(*PAR(0, -1.6)) | | at 0,1.35,-1.5 1.9 | sting@screamed ; boing@voice ; shake@dare
And he didn't. He's been ^married for thirty years. | POR() | maire scared | cl | heartbeat@thirty ; boing@married
The goldfish was on lookout. He said "^hello." Nobody's really sure if that was a warning. | KIT(*BOL(0, -1.7)) | | at 0,1.15,-1.6 1.7 | pop@hello ; boing@warning
''', '''
By twenty to twelve, he'd tried two hundred and thirteen ^doors. | nplace(hour=11, minute=40) | | HORL | tick@twenty ; heartbeat@tried ; sting@doors
And every one of them had stayed ^shut. | POR() | | at 0,1.3,-2.8 2.7 | thud@every ; ding@shut
"We ^did it!" I said. | SAL() | moi happy cheer * | up | ding@did ; confetti@did
And Duchess was washing her foot. "Who's got the last one?" she said. "Who ^hasn't got a pet?" | SAL(*DUC(0, -1.4, 0, 1.9)) | | at 0,1.08,-1.2 2.71 | tick@washing ; heartbeat@last ; sting@pet
And I thought about it. And I felt sort of ^cold. | SAL() | moi worried | cl | tick@thought ; heartbeat@cold
There's only one person in this whole town who hasn't got a dog. Dogs don't ^like him. They all bark at him. | rue() | perk sad | up | heartbeat@person ; sting@like ; thud@bark
"It's Mr. ^Perkins," I said. | SAL() | moi shocked * | cl .85 | sting@Perkins ; heartbeat

And I ran. And Meatball tried to run, too. But he's ^fourteen. His back legs don't really work. | nrue(*MB(0, .2, 0, 1.4)) | | at 0,1,0.5 3.30 | thud@ran ; heartbeat@tried ; heartbeat@legs
"^Go," he said. "I'll catch you up." | nrue(*MB(0, .2, 0, 1.5, True)) | | at 0,1,0.6 3.13 | tick@Go ; heartbeat@catch
And he never catches me up. He hasn't for ^years. He just always says it. | nrue() | moi sad | cl | heartbeat@never ; heartbeat@years
So I went and got my old red ^wagon. | nrue(B(.0, .3, 1.0, .35, 1.3, .25, "#d8323a"), *[B(a, b, .1, .3, .3, 0, "#22222a") for a in (-.5, .5) for b in (-.1, .75)], *MB(0, .3, .6, 1.2)) | | at 0,1.25,0.5 3.30 | creak@wagon ; ding@wagon ; hearts
"This is very ^undignified," said Meatball. | nrue(B(.0, .3, 1.0, .35, 1.3, .25, "#d8323a"), *[B(a, b, .1, .3, .3, 0, "#22222a") for a in (-.5, .5) for b in (-.1, .75)], *MB(0, .3, .6, 1.2, True)) | | at 0,1.25,0.6 2.90 | boing@undignified
"Can you go ^faster?" | nrue(B(.0, .3, 1.0, .35, 1.3, .25, "#d8323a"), *[B(a, b, .1, .3, .3, 0, "#22222a") for a in (-.5, .5) for b in (-.1, .75)], *MB(0, .3, .6, 1.2, True)) | | at 0,1.25,0.6 2.90 | boing@faster ; creak
''', '''
Mr. Perkins lives in the last house, right at the end. And his front door was ^open. | nrue(*[B(1.0, -1.6, .02, .02, .02, 0, "#000000")]) | moi scared | up | heartbeat@last ; creak@door ; sting@open
"Come on in!" he shouted. "The more the ^merrier!" | PER() | perk laugh wave | up | sting@Come ; ding@merrier
He'd put a tablecloth on. He'd got the good ^cups out. | PER() | | at 0,1.0,-1.8 2.4 | tick@tablecloth ; ding@cups
"I've got a ^visitor!" said Mr. Perkins. "I've been bringing the mail for thirty years. And nobody's ever knocked on my door before!" | PER() | perk amazed * | cl | hearts@visitor ; heartbeat@thirty ; heartbeat@knocked
And there was somebody sitting at the ^table. | PER(*LONG(-.9, -2.5, sit=True)) | perk@.75,-2.6 happy | at 0,1.5,-2.2 3.50 | heartbeat@somebody ; sting@table
He was too long for the ^chair. His knees were up by his ears. And he was holding a teacup, very carefully. | PER(*LONG(0, -2.5, sit=True), B(.32, -2.0, .2, .18, .2, 1.05, "#ffffff")) | | at 0,1.8,-2.3 3.3 | creak@chair ; boing@knees ; tick@teacup
"Hello, ^Olive," he said. | PER(*LONG(0, -2.5, sit=True)) | | at 0,2.2,-2.3 1.2 | heartbeat@Hello ; sting@Olive ; shake@Olive

"Mr. Perkins," I said. "You've got to come ^outside. Right now." | PER() | moi scared * | cl | heartbeat@Perkins ; sting@outside
"I ^am outside," said Mr. Perkins. | nrue() | perk confused * | cl | sting@am ; heartbeat
And he was. He was standing on the ^path. He was looking in through his own window. | nrue() | perkl@0,-.8 scared look_around | full 1.1 | sting@path ; heartbeat@window
And he looked a little bit ^taller. | nrue() | perkl@0,-.8 worried | up 1.1 | creak@taller ; sting ; shake@taller
"That's how it works," said the one at the table. "Somebody's in. And somebody's ^out." | PER(*LONG(0, -2.5, sit=True)) | | at 0,2.1,-2.3 1.7 | tick@works ; ding@in ; sting@out
"Shut the door, would you?" he said. "There's a ^draft." | PER(*LONG(0, -2.5, sit=True)) | | at 0,2.2,-2.3 1.1 | creak@Shut ; sting@draft ; heartbeat
''', '''
It was ten to ^twelve. | nplace(hour=11, minute=50) | | HORL | tick@ten ; heartbeat@twelve
"Get him ^out!" I said to Meatball. "Bite him! Bark at him!" | PER() | moi angry * | cl | sting@out ; thud@Bark
"I ^can't," said Meatball. "It doesn't work from out here. I've been barking from out here for years." | nrue(*MB(0, .2, 0, 1.5, True)) | | at 0,1,0.6 3.13 | heartbeat@work ; thud@barking
"There's only one thing that can throw somebody out of a house," he said. "It's that ^house's dog." | nrue(*MB(0, .2, 0, 1.5, True)) | | at 0,1,0.6 3.02 | heartbeat@throw ; sting@house's
"But he hasn't ^got a dog," I said. | nrue() | moi cry * | cl | heartbeat@got
And Meatball ^looked at me. | nrue(*MB(0, .2, 0, 1.6)) | | at 0,1,0.7 3.02 | heartbeat@looked ; hearts
And I ^knew. I knew what he meant. And I said no. | nrue() | moi shocked | cl | sting@knew ; heartbeat@no
"It has to be ^true," said Meatball. "You can't just say it. You've got to mean it." | nrue(*MB(0, .2, 0, 1.6, True)) | | at 0,1,0.7 3.02 | heartbeat@true ; sting@mean

I'd had that dog for my whole ^life. | rue(*MB(.65, .1, 0, 1.3)) | moi@-.35 love | full .85 | hearts@life ; heartbeat
And I took his leash. It's red. It's got my ^teeth marks in it, from when I was two. | nrue(B(0, 0, .9, .07, .07, 1.0, "#d8323a", rz=12), B(.45, 0, .12, .3, .12, .95, "#e8c04a")) | | at 0,1.0,.1 1.7 | tick@leash ; hearts@teeth ; heartbeat@two
And I put it in Mr. Perkins's ^hand. | nrue() | moi@-.45,0 cry give ; perkl@.55,-.4 surprised | two 1.8 | heartbeat@put ; sting@hand
"He's ^yours," I said. "He likes toast. He's scared of balloons. You have to lift him up the stairs." | nrue() | moi cry * | cl .85 | hearts@yours ; tick@toast ; boing@balloons ; heartbeat@stairs
"He's my ^dog?" said Mr. Perkins. | nrue() | perkl@0,-.4 cry * | cl | hearts@dog
And Meatball walked in through that front door. His legs were shaking. And he stood in the middle of the ^floor. | PER(*MB(0, -.6, 0, 1.5)) | | at 0,1,-0.4 3.30 | thud@walked ; heartbeat@shaking ; sting@floor
And he ^barked. It was just the once. | PER(*MB(0, -.6, 0, 1.6, True)) | | at 0,1,-0.2 2.99 | thud@barked ; shake@barked ; flash@barked ; thud
''', '''
And every single dog in this town barked ^with him. | nrue(*DOG(-1.0, .3, 0, 1.3, "#5a4a42", "#2a2220", mouth=True), *DOG(0, .3, 0, 1.3, "#e8b03a", "#b8801a", mouth=True), *DOG(1.0, .3, 0, 1.3, "#f0e8dc", "#c8b8a8", mouth=True)) | | at 0,.7,.5 2.8 | thud@single ; thud@dog ; thud@barked ; shake@with
And the one at the table put down his ^cup. And he got up. It took quite a long time. | PER(*LONG(0, -2.4, .78)) | | at 0,1.75,-2.2 3.9 | tick@cup ; creak@got ; creak@long
And he went out of the door backwards, like smoke up a ^chimney. And he didn't stop at the gate. | nrue(*LONG(0, -4.5, .8)) | | at 0,1.5,-4.2 5.0 | creak@backwards ; magic@chimney ; dust@smoke
And Mr. Perkins was standing in his own ^kitchen. He was the right size again. | PER() | perk amazed | up | pop@standing ; ding@size

It was one minute to ^midnight. | nplace(hour=11, minute=59) | | HORL | tick@minute ; heartbeat@midnight
And I sat down on the floor. And I had my whole ^list. I had forty-one questions. And I couldn't read any of them. | PER() | moi cry | cl | thud@sat ; tick@list ; heartbeat@read
"Can I ask ^you one?" said Meatball. | PER(*MB(0, -.6, 0, 1.6, True)) | | at 0,1,-0.2 3.02 | heartbeat@ask ; hearts@one
"You're always saying it to me," he said. "'Who's a good boy? Who's a ^good boy?' You say it every day." | PER(*MB(0, -.6, 0, 1.6, True)) | | at 0,1,-0.2 2.99 | tick@always ; boing@good
"And you never tell me the ^answer," he said. "It's been fourteen years. Who is it?" | PER(*MB(0, -.6, 0, 1.6, True)) | | at 0,1,-0.2 2.92 | heartbeat@never ; hearts@answer ; heartbeat@fourteen
"It's ^you," I said. "It's you, Meatball. It was always you." | PER() | moi cry * | cl .85 | hearts@you ; heartbeat@always
"^Oh," he said. "Oh, that's nice. I did wonder." And the clock went twelve. | PER(*MB(0, -.6, 0, 1.6, True)) | | at 0,1,-0.2 2.92 | hearts@Oh ; magic@nice ; bell@clock

And in the morning, Mr. Perkins knocked on our door. The real one. And he had a red ^leash in his hand. | rue(*MB(.75, .1, 0, 1.3)) | perk@-.35 smile | full .85 | thud@knocked ; hearts@leash
"I had a dog for a whole ^night," he said. "It was the best night of my life. But he misses you. He told me with his face." | rue() | perk smile * | cl | hearts@night ; heartbeat@misses ; ding@face
So we share. I've got weekdays. And on Sundays, Meatball's got a ^job. | rue(B(.0, .3, 1.0, .35, 1.3, .25, "#d8323a"), *[B(a, b, .1, .3, .3, 0, "#22222a") for a in (-.5, .5) for b in (-.1, .75)], *MB(0, .3, .6, 1.2), B(0, .84, .5, .14, .4, 1.62, "#2a4a8a")) | perk@1.1,-.1 happy | at 0.4,1.25,0.3 2.90 | hearts@share ; boing@job
And nobody barks at the ^mailman anymore. | rue() | perk happy wave | full | ding@mailman ; chime
But this morning, Duchess was sitting in the hall. She was staring at the corner of the ^ceiling. | SAL(*DUC(0, -1.4, 0, 1.9)) | | at 0,1.08,-1.2 2.83 | heartbeat@staring ; sting@ceiling
She's been doing it for ^three days. | SAL(*DUC(0, -1.4, 0, 1.9)) | | at 0,1.08,-1.2 2.59 | heartbeat@three ; sting ; shake
And we can't ask her until next ^year. | SAL() | moi worried | cl | heartbeat@ask ; sting@year
Subscribe. And tell me: if your pet could talk for one hour, what's the first thing that you'd ^ask? | rue(*MB(.75, .2, 0, 1.3)) | moi@-.35 happy point | full .85 | "ONE HOUR..."@hour ; ding@talk ; hearts@first ; chime
''']

run = chapters("pets", CH, "In this town, the pets can talk for one hour a year 🐶 | Full Story")
