import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f4c8a8", "shirt": "#5ac8c0", "shirt_detail": "star", "shirt2": "#ffffff", "pants": "#6a4a8a", "shoes": "#ff8ab0", "hair": {"style": "pigtails", "color": "#8a4a1e"}, "freckles": True}, ("#8a4a1e", "long", "#e8a04a"))
go('''
In this town, on Fridays, the kids are the ^parents. | rue() | moi@.45 proud hands_hips ; papa@-.45 embarrassed | two | hook "GO TO BED." ; bell@Fridays ; sting@parents
All day. It's the ^law. You wear the big shoes. You carry the keys. | rue() | moi determined | up | thud@law ; click@keys
"Dad. Did you eat your ^broccoli?" | KI() | moi determined point * | up | boing@broccoli
"Yes." "Show me your ^napkin." | KI() | papa embarrassed * | cl | tick@Yes ; sting@napkin
The mayor's daughter grounded him for a ^week. There's no mayor this week. | place() | maire sad | up | thud@grounded ; boing@week
My teacher got a note in her lunchbox. It said, "Share." | ECO() | prof embarrassed | cl | ding@note ; boing@Share
And the baker had to say sorry to a ^croissant. | SHOP() | boulanger sad * | cl | tick@sorry ; boing@croissant

My favorite part is ^bedtime. | HAL() | moi smug | up | chime@bedtime
Eight thirty. Teeth. Pajamas. No ^phone. | HAL() | moi@.45 determined point ; maman@-.45 sad | two | bell@Eight ; tick@Teeth ; thud@phone
Dad was out in four minutes. He ^snores. | LITH() | papa@0,-2.7 y.55 sleepy lie | bed | tick@four ; creak@snores
But my mom was still ^awake. | LITH() | maman worried | up | heartbeat@awake
"Can I have some water?" she said. "Can you check under the ^bed?" | LITH() | maman worried * | cl | tick@water ; boing@bed
I checked. "One more thing," she said. "Can you read me a ^story?" | LITH() | maman embarrassed * | cl .9 | tick@checked ; heartbeat@story
"Mom. You are ^forty." | LITH() | moi confused * | cl | boing@forty
"I know," she said. "It's just that nobody ever ^did." | LITH() | maman sad * | cl .85 | heartbeat@know ; heartbeat@did
I didn't know that. She's read me one every single night of my ^life. | LITH() | moi shocked | cl | heartbeat@every ; hearts@life
So I got the good one. The one with the ^bear. And I did all the voices. | LITH() | moi happy hold h=book * | up | chime@bear ; boing@voices
She fell asleep on page six. She was holding my ^sleeve. | LITH() | maman@0,-2.7 y.55 sleepy lie | bed | heartbeat@asleep ; hearts@sleeve
It was past midnight. It was ^Saturday. I was allowed to stop. | place(hour=12, minute=5)/NIGHT | | HORL | bell@midnight ; tick@Saturday
I read it to the ^end. | LITH() | moi love hold h=book | cl | hearts@end ; chime
Subscribe. And tell me: what would ^you make your parents do? | rue() | moi@-.45 happy wave ; maman@.45 happy wave | two | "WHAT WOULD YOU MAKE THEM DO?"@what ; hearts
''', "Here, kids are the parents on Fridays 👨‍👧")
