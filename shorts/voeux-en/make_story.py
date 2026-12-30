import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#6a4028", "shirt": "#e84a9a", "shirt_detail": "heart", "shirt2": "#ffffff", "pants": "#3a2a5a", "shoes": "#ffd23a", "hair": {"style": "curly", "color": "#140c08"}}, ("#140c08", "bun", "#e8a03a"))
go('''
In this town, birthday wishes always come ^true. | KI(*cake(0, -1.9, 0.94, 0.8, 7)) | moi happy | up | hook "WISH GRANTED" ; ding ; sparkles@true
You blow. You wish. You wake up, and it's ^there. | KI(*cake(0, -1.9, 0.94, 0.8, 7)) | moi happy cheer | up | magic@blow ; chime@there
Last year, I wished for a ^puppy. | rue(*cat(0.5, 0.4, 0, 1.0, "#e8d0a0", "#ffffff")) | moi@-.25,0 love | at 0,1.1,0 4.0 | hearts@puppy ; ding
My mom wished for a new ^kitchen. The baker wished for hair. | SHOP() | boulanger happy | up | ding@kitchen ; boing@hair
And nobody ever asks where it all comes ^from. | place() | maire smug shrug | up | tick ; heartbeat@from

Yesterday, a girl knocked on our ^door. | nrue() | lea sad | up | thud@door ; heartbeat
She was holding a leash. There was nothing on the ^end of it. | nrue() | lea sad hold | full | heartbeat@leash ; sting@end
"Have you seen my ^puppy?" she said. "He disappeared. A year ago." | nrue() | lea cry * | cl | heartbeat@puppy ; sting@year
And behind me, my dog started to ^cry. | KI(*cat(0, -1.8, 0.94, 0.9, "#e8d0a0", "#ffffff")) | | at 0,1.3,-1.8 2.7 | heartbeat@dog ; heartbeat@cry
I looked at our new ^kitchen. There was a name scratched inside the cupboard. It wasn't ours. | KI() | moi shocked look_around | up | tick@kitchen ; sting@name
I gave her the dog. I didn't say ^anything. Neither did she. | nrue(*cat(0, 0.5, 0, 0.9, "#e8d0a0", "#ffffff")) | lea@.55 cry ; moi@-.55 cry | two 1.1 | heartbeat@dog ; hearts@anything
Tomorrow's my ^birthday. | KIN() | moi worried | cl | tick ; bell@birthday
I had a good one ready. I was going to wish for my ^dad to come home. | KIN() | moi sad * | cl | heartbeat@ready ; heartbeat@dad
But now, I keep ^thinking about it. | LIT() | moi sad | cl | heartbeat@thinking
If he comes home to ^me… who does he disappear from? | nrue() | papa@0,-.8 r180 | full | heartbeat@me ; sting@disappear
Subscribe. And tell me: would you still ^blow? | KIN(*cake(0, -1.9, 0.94, 0.8, 8)) | moi sad | up | "WOULD YOU?"@still ; heartbeat@blow
''', "Here, birthday wishes always come true 🎂")
