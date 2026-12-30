import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#6a4028", "shirt": "#3a7ae0", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#4a4a54", "shoes": "#e8433a", "hair": {"style": "fade", "color": "#120a06"}}, ("#120a06", "bun", "#e87a9a"),
     ros={"skin": "#eec4a4", "shirt": "#a84ac8", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#5a3a7a", "shoes": "#3a2a4a", "hair": {"style": "bun", "color": "#e8e8ee"}, "glasses": True})
SGN = lambda *l: CL(B(0, -1.0, 2.0, 1.5, 0.08, 0.75, "#f8e0ec"), B(0, -1.02, 2.16, 1.66, 0.05, 0.67, "#a84ac8"), *[TXT(t, 0, -0.94, 1.86 - 0.38 * i, 1.75, 0.27, "#7a2a9a" if i == 0 else "#2a2a3a") for i, t in enumerate(l)])
go('''
In this town, you can rent a ^grandma. | SGN("GRANDMAS", "$2 AN HOUR") | | at 0,1.5,-1 4.9 | hook "RENT A GRANDMA" ; ding ; sting@grandma
Two dollars an hour. Cookies are ^included. | SHOP() | ros happy give | up | tick@dollars ; chime@included
You can rent a strict one, or a fun one, or one who ^drives too fast. | place() | mamie@-.45 determined ; ros@.45 laugh | two | tick@strict ; pop@fun ; boing@drives
I never had a grandma. So on my birthday, I saved up. I had six ^dollars. | rue() | moi determined | up | heartbeat@never ; tick@birthday ; ding@dollars
Three hours. I picked ^Rose. | SHOP() | ros smile | up | tick@Three ; chime@Rose
In the first hour, she taught me to ^cheat at cards. | KI() | ros smug * | cl | tick@first ; boing@cheat
In the second hour, she told me I was too ^thin. Four times. I was eating. | KI() | moi@.5 eat happy ; ros@-.5 worried | two | tick@second ; boing@thin ; boing@eating
In the third hour, we just sat ^there. It was my favorite. | rue() | moi@-.5 happy sit ; ros@.5 happy sit | two | tick@third ; hearts@favorite

And then her watch went ^beep. | rue() | ros sad | cl | click@watch ; ding@beep
"That's time, sweetheart," she ^said. | rue() | ros sad * | cl | heartbeat@time
I didn't have any more ^money. | rue() | moi sad | cl | heartbeat@money
The next day, I sold my ^bike. I got one hour. | SHOP() | moi determined give | up | tick@bike ; ding@hour
The day after, I sold my ^shoes. | rue() | moi embarrassed | full | tick@after ; boing@shoes
And when I got there, the man looked in his big ^book. | SHOP() | papi confused | up | tick@man ; heartbeat@book
"Rose?" he said. "Rose hasn't worked here since ^Saturday, kid." | SHOP() | papi confused * | cl | heartbeat@Rose ; sting@Saturday
"She quit. Right after her first ^client." | SHOP() | papi smile * | cl .9 | thud@quit ; heartbeat@client
I went outside. She was sitting on my ^bike. | rue() | ros proud hands_hips | up | tick@outside ; ding@bike
"I bought it back," she said. "You're too thin to ^walk." | rue() | ros love * | cl | hearts@back ; boing@walk
Her watch went beep. She ^threw it in the river. | rue() | ros@.45 laugh ; moi@-.45 cry hug | two | ding@beep ; pop@threw ; confetti@river ; hearts
Subscribe. And tell me: what does ^your grandma always say? | rue() | ros@.45 happy ; moi@-.45 happy | two | "WHAT DOES SHE SAY?"@what ; hearts@grandma
''', "Here, you can rent a grandma 👵")
