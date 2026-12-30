import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#8a5634", "shirt": "#e83a5a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#2a3a5a", "shoes": "#f4f4f4", "hair": {"style": "swoop", "color": "#1a100a"}}, ("#1a100a", "bob", "#8a5ad0"),
     ami={"skin": "#f7dcc0", "shirt": "#4a8ae0", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#4a3a5a", "hair": {"style": "ponytail", "color": "#d8a040"}, "kid": True, "freckles": True})
go('''
In this town, when you get the ^hiccups, you switch bodies. | rue() | moi@-.5 surprised r15 ; ami@.5 surprised r-15 | two | hook "HIC!" ; boing@hiccups ; flash@switch
One hiccup, and you're whoever's standing next to ^you. | rue() | ami@-.5 shocked look_around r15 ; moi@.5 shocked look_around r-15 | two | pop ; flash@hiccup ; boing@you
Two hiccups, and you're back. ^Usually. | rue() | moi@-.5 happy ; ami@.5 happy | two | pop ; pop@back ; sting@Usually
My math teacher once got them during a ^test. | ECO() | prof surprised * | up | tick ; boing@test
Everybody was ^everybody. I got an A. I don't know whose. | ECO() | moi confused shrug | up | flash@everybody ; ding@A
And the mayor can never eat soda near a ^dog. | place(*cat(0.5, 0.5, 0, 1.0, "#a87a4a", "#f4ecd8")) | maire@-.35,0 embarrassed | at 0,1.4,0 4.8 | pop ; boing@dog

This morning, at breakfast, it got ^me. Hic. | KI() | moi surprised | cl | tick ; pop@me ; boing@Hic
And I was my ^mom. | KI() | maman shocked look_around | up | flash ; sting@mom
I had her hands. I had her ring. I could smell her ^shampoo. | KI() | maman amazed | cl | tick ; tick@ring ; boing@shampoo
And across the table, my own face ^smiled at me. | KI() | moi smile | cl | heartbeat ; heartbeat@smiled
"Quick," I said. "Hiccup again!" She ^didn't. | KI() | maman worried * | cl | tick ; sting@didn't
She was looking at my hands. Like she'd ^missed them. | KI() | moi@0 love bow | up | heartbeat ; heartbeat@missed
"I'd forgotten," she said. "What it's like to have ^nothing hurt." | KI() | moi cry * | cl | chime ; heartbeat@nothing
And that's when I felt ^it. | KI() | maman confused | cl | heartbeat@it
In her chest. In her back. Everywhere. It was like carrying a ^house. | KI() | maman scared bow | up | thud@chest ; thud@back ; thud@house ; shake@house
"Mom," I said. "Does it ^always feel like this?" | KI() | maman cry * | cl | heartbeat ; sting@always
She smiled with my mouth. "Only when I'm not ^hugging you." | KI() | moi smile * | cl | chime ; hearts@hugging
So I hugged me. I mean, her. I mean... ^us. | KI() | maman@-.35 cry hug r25 ; moi@.4 love hug r-25 | two | hearts ; boing@her ; chime@us
^Hic. | KI() | maman@-.35 surprised r25 ; moi@.4 surprised r-25 | two | pop ; flash
Now I do the dishes. ^Every night. She still doesn't know why. | KI(*[B(0.5, -1.8, 0.4, 0.03, 0.4, 0.94 + 0.05 * i, "#ffffff") for i in range(6)]) | moi happy | up | bubbles ; chime@Every
Subscribe. And go ^hug somebody. Before you hiccup. | rue() | moi@0 happy wave | full .95 | hearts@hug ; pop@hiccup
''', "Here, when you hiccup, you switch bodies 😳")
