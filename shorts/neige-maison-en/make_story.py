import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#c8906a", "shirt": "#e8433a", "shirt_detail": "zip", "shirt2": "#ffffff", "pants": "#3a5a8a", "shoes": "#6a3a1a", "hair": {"style": "curly", "color": "#1a0e08"}}, ("#1a0e08", "ponytail", "#6ab07a"),
     arn={"skin": "#f0c8b0", "shirt": "#6a7a8a", "shirt_detail": "buttons", "shirt2": "#e8e8e8", "pants": "#4a4a54", "shoes": "#3a2a1a", "hair": {"style": "bald", "color": "#d8d8dc"}, "beard": True, "beardColor": "#e0e0e4", "glasses": True},
     ros={"skin": "#f4d0b8", "shirt": "#8ac8e8", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#5a7aa8", "hair": {"style": "bun", "color": "#e8e8ec"}, "hat": {"type": "beanie", "color": "#e8433a"}})
SN = lambda *p, **k: champ(B(0, -1.2, 7.5, 0.1, 6.0, 0, "#f4f8ff"), B(0, -4.4, 4.4, 2.4, 1.8, 0, "#c8a888"), B(0, -4.4, 4.9, 0.4, 2.3, 2.4, "#f4f8ff"), B(0, -4.4, 3.2, 0.5, 1.9, 2.8, "#f4f8ff"), B(0, -3.46, 0.9, 1.7, 0.08, 0, "#5a3a2a"), *[B(x, -3.46, 0.7, 0.6, 0.08, 1.1, "#ffe8a0") for x in (-1.4, 1.4)], *p, **k)
LOOKS = {"SN": "DAY_SUN"}; ZS = {"SN": -0.6}
go('''
In this town, it only snows on one ^house. | SN() | | at 0,1.9,-4 11.5 | hook "JULY." ; snow ; sting@house
It's July. It's ninety degrees. And number twelve has got a ^blizzard. | SN() | | at 0,1.8,-4 9 | tick@July ; boing@ninety ; snow ; magic@blizzard
Just the yard. One step to the left, and you need ^sunscreen. | rue() | lea happy | up | tick@yard ; ding@sunscreen
Mister Arnold lives there. He never comes ^out. He never shovels. | SN() | arn sad | full | snow ; heartbeat@out ; thud@shovels
People say that he's ^cursed. The mayor put up a sign. | rue() | maire worried point | up | sting@cursed ; tick@sign

I'm seven. I didn't see a curse. I saw a ^hill. With snow on it. | rue() | moi amazed | cl | tick@seven ; heartbeat@curse ; ding@hill
So on Monday, I went over there with my ^sled. | SN(B(0.75, -0.4, 0.5, 0.1, 1.2, 0.2, "#e8433a")) | moi@-.1 determined walk | full | snow ; chime@sled
"^HEY!" It was him. He was standing at the door. | SN() | arn angry | up | snow ; thud@HEY ; shake@HEY
I froze. Well, I was already ^freezing. | SN() | moi scared | cl | snow ; tick@froze ; boing@freezing
He looked at the sled. He looked at it for a long, long ^time. | SN() | arn sad | cl | snow ; heartbeat@sled ; heartbeat@time
"You're going too ^slow," he said. "You need wax." | SN() | arn worried * | cl .9 | snow ; boing@slow ; ding@wax
We did it eleven ^times. He goes really fast. He screams. | SN() | arn@.4 laugh ; moi@-.45 laugh | two | snow ; confetti@times ; boing@screams
After that, he made hot chocolate. He put out ^three cups. | KI(B(-0.4, -1.8, 0.2, 0.24, 0.2, 0.94, "#ffffff"), B(0, -1.8, 0.2, 0.24, 0.2, 0.94, "#5ab0ff"), B(0.4, -1.8, 0.2, 0.24, 0.2, 0.94, "#e8433a")) | | at 0,1.1,-1.8 3 | chime@chocolate ; heartbeat@three
"Rose loved the ^snow," he said. "When she was sick, she told me: Arnold, I'll send you some." | KI() | arn cry * | cl | heartbeat@Rose ; heartbeat@sick ; hearts@send
"I thought that it was just to look ^at." | KI() | arn cry * | cl .85 | heartbeat@look ; hearts@at
Now the whole street comes over. The mayor's got ^skates. | SN() | maire@-.45 happy ; lea@.45 happy cheer | two | snow ; bell@street ; boing@skates
And every time that Arnold laughs, it snows a little bit ^harder. | SN() | arn laugh | up | snow ; boing@laughs ; hearts@harder ; magic
Subscribe. And tell me: who sends you ^snow? | SN() | moi@-.45 happy wave ; arn@.45 happy wave | two | snow ; "WHO SENDS YOU SNOW?"@who ; hearts
''', "Here, it only snows on one house 🌨️")
