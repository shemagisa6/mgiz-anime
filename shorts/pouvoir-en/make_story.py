import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#8a5a3a", "shirt": "#a84ac8", "shirt_detail": "star", "shirt2": "#ffd23a", "pants": "#3a3a4a", "shoes": "#ffffff", "hair": {"style": "bun", "color": "#1a100a"}}, ("#1a100a", "long", "#e8903a"))
CAST["lucas"] = {"skin": "#f4cba4", "shirt": "#4a7ab0", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#4a4a5a", "shoes": "#ffffff", "hair": {"style": "short", "color": "#e8c060"}, "kid": True}
go('''
In this town, everybody gets one free ^superpower. | place() | moi proud hands_hips | full | hook "NO REFUNDS" ; magic ; sting@superpower
But you don't get to ^pick. | place() | moi embarrassed | up | boing@pick
You find out on your tenth birthday. You blow out the ^candles. And that's it. | KI(*cake(0, -1.8, 0.95, 1.2, 10)) | moi@0,-2.4 surprised | at 0,1.5,-1.9 4 | tick@tenth ; pop@candles ; magic@it
My mom can make any bread ^warm. Just by looking at it. | KI() | maman proud | up | magic@bread ; ding@warm
The mayor can float. One ^inch. | place() | maire@0,0 y.12 proud | full 1.1 | magic@float ; boing@inch
The baker always knows what time it is in ^Portugal. | SHOP() | boulanger smug point_up | up | tick@time ; boing@Portugal
And my teacher can talk to ^bees. She says they're really rude. | ECO() | prof worried * | up | tick@teacher ; boing@rude

Last week, it was ^my turn. | KI(*cake(0, -1.8, 0.95, 1.2, 10)) | moi@0,-2.4 determined | at 0,1.5,-1.9 4 | bell@week ; heartbeat@turn
I blew. Nothing ^happened. | KI() | moi confused | cl | pop@blew ; tick@happened
I tried to fly. I fell off a ^chair. | HAL() | moi sad fall | full | thud@fell ; boing@chair
I tried to lift a car. My neighbor asked me to ^stop. | rue() | papi confused | up | boing@lift ; tick@stop
I looked at some bread. It was just ^bread. | KI() | moi bored | cl | tick@looked ; boing@bread
So I went to school. And there was a new boy, eating by ^himself. | ECO() | lucas sad | up | tick@school ; heartbeat@himself
I sat down. And I just knew. I knew he liked ^sharks. | ECO() | moi amazed | cl | chime@knew ; ding@sharks
I knew his cat was sick. I knew that he hadn't talked to anybody for nine ^days. | ECO() | lucas sad | cl | heartbeat@cat ; heartbeat@days
"How do you like ^sharks?" I said. | ECO() | moi smile * | cl | chime@sharks
And his whole ^face lit up. | ECO() | lucas amazed | cl | magic@face ; hearts
He talked for an ^hour. Did you know they've got no bones? | ECO() | lucas@.45 happy ; moi@-.45 happy | two | tick@hour ; boing@bones
The mayor says it's the smallest power he's ever ^seen. | place() | maire@0,0 y.12 smug * | up | boing@smallest
My mom says it's the ^biggest. | KI() | maman love | cl | chime ; hearts@biggest
Subscribe. And tell me: what would ^yours be? | place() | moi happy point | up | "YOUR POWER?"@what ; confetti@yours
''', "Here, everybody gets one tiny superpower ✨")
