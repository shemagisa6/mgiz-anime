import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#7ac84a", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#5a4a8a", "shoes": "#ffffff", "hair": {"style": "bowl", "color": "#3a2014"}}, ("#3a2014", "long", "#d87a3a"))
NOTE = lambda c="#ffd23a": [q for x, y in ((-0.85, 1.9), (0.8, 2.2)) for q in (B(x, -0.3, 0.2, 0.16, 0.08, y, c), B(x + 0.08, -0.3, 0.04, 0.45, 0.05, y + 0.08, c), B(x + 0.16, -0.3, 0.2, 0.08, 0.05, y + 0.46, c))]
go('''
In this town, everybody's got theme ^music. | place(*NOTE()) | moi happy | full | hook "NOW PLAYING" ; chime ; magic@music
You walk into a room, and it ^plays. All by itself. | HAL(*NOTE("#5ad0d8")) | moi amazed walk | full | tick@walk ; chime@plays
The baker's got a ^trumpet. | SHOP(*NOTE()) | boulanger proud | up | ding@trumpet ; ding
You can hear the ^bread coming. | SHOP(*NOTE()) | boulanger happy walk | cl | ding@bread
My grandma's is a really heavy electric ^guitar. | HAL(*NOTE("#e8433a")) | mamie smug hands_hips | up | thud@heavy ; shake@guitar
She won't tell us ^why. | HAL() | mamie smug | cl | thud@why
The mayor's is just one ^triangle. He's very upset about it. | place() | maire sad | cl | ding@triangle ; boing@upset
And ^mine's the scary one. | nrue() | moi embarrassed | up | sting@scary
You know. The shark one. Dun-dun. ^Dun-dun. | nrue() | moi sad | cl | heartbeat@shark ; heartbeat ; heartbeat

I can't play hide and ^seek. | champ() | moi sad | up | boing@seek ; heartbeat
At the library, they just point at the ^door. | rue() | prof angry point | up | heartbeat@library ; thud@door
I walked into a birthday party, and three people ^screamed. | HAL() | maman@-.45 shocked ; papa@.45 shocked | two | heartbeat@party ; shake@screamed
But you get used to it. It's kind of like a ^friend. | HAL() | moi smile | cl | tick@used ; hearts@friend
It follows me to school. It waits for me ^outside. | rue() | moi smile walk | full | heartbeat@school ; heartbeat@outside
And last night, I was in the bath, and I heard it ^start. | HAL()/DARK | moi confused | up | bell@night ; heartbeat@start ; heartbeat
Dun-dun. ^Dun-dun. | nrue() | | at 0,1.6,-2 6 | heartbeat ; heartbeat ; heartbeat
"Yeah, yeah," I said. "It's just ^me." | HAL()/DARK | moi bored * | cl | boing@Yeah ; tick@me
And then I ^thought about it. | HAL()/DARK | moi confused | cl .9 | tick ; heartbeat@thought
It doesn't play when I'm sitting ^down. It doesn't play when I sleep. | HAL()/DARK | moi confused | up | tick@down ; heartbeat@sleep
It plays when you walk ^into a room. | HAL()/DARK | moi worried | cl .85 | heartbeat@plays ; heartbeat@into
I'd been in there for an ^hour. | HAL()/DARK | moi shocked | cl .8 | heartbeat ; sting@hour ; shake@hour
Subscribe for ^part two! | HAL(*eyes(0, -3.4, 1.9, "#ffe040", 1.4))/DARK | | at 0,1.6,-3.4 4.8 | "PART 2?" ; heartbeat ; heartbeat ; sting
''', "Here, everybody has theme music 🎵 (Part 1)")
