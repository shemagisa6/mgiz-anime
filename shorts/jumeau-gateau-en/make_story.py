import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#c98a5e", "shirt": "#ff8ab0", "shirt_detail": "heart", "shirt2": "#ffffff", "pants": "#6a5ac0", "shoes": "#ffffff", "hair": {"style": "ponytail", "color": "#2a1810"}}, ("#2a1810", "long", "#3aa8c8"))
for a, sc, fc in (("m5", .62, .74), ("m7", .8, .85)): CAST[a] = dict(CAST["moi"], scale=sc, fscale=fc, shirt={"m5": "#ffd84a", "m7": "#7ad0a0"}[a])
CAST["m5b"] = dict(CAST["m5"], shirt="#ff9a6a"); CAST["m80"] = dict(CAST["mamie"], skin="#c98a5e", shirt="#ff8ab0", shirt_detail="heart", dress="#ff8ab0"); CAST["m80"].pop("glasses", 0)
go('''
In this town, on your birthday, you meet ^yourself. | KI(*cake(0, -1.9, 0.94, 0.8, 5)) | moi@.4 surprised ; m7@-.45 happy wave | two | hook "MEET YOURSELF" ; ding ; chime@yourself
Every year you've ever been. They all come to the ^party. | KI(*cake(0, -1.9, 0.94, 0.8, 5)) | m5@-.7 happy cheer ; m7@0 happy cheer ; moi@.75 happy | two 1.2 | confetti@party ; bell
When you're five, it's fun. There's five of ^you. | rue() | m5@-.35 laugh ; m5b@.35 happy cheer | two | boing@five ; hearts@you
You play tag. You always know where you're going to ^hide. | champ() | m5@-.35 happy run ; m7@.35 laugh run | two | tick@tag ; boing@hide
Grandpa is eighty-one. We had to rent the ^stadium. | champ() | papi happy cheer | up | tick ; boing@stadium
And there's always one chair left ^empty. At the end of the table. | KIN(P("chair", 0, -2.9)) | | at 0,1.0,-2.6 3.4 | heartbeat@empty ; sting@end
It's for the one who comes from ^after. Just one. The last you. | KIN(P("chair", 0, -2.9)) | | at 0,1.0,-2.6 2.4 | heartbeat@after ; sting@last

Most people get somebody very ^old. | KI() | papi@-.5 smile ; mamie@.5 smile | two | tick ; chime@old
My aunt got somebody with purple ^hair, and a parrot. | KI() | maman laugh | up | ding@hair ; boing@parrot
They tell you a joke. They eat all the ^cake. | KI(*cake(0, -1.9, 0.94, 0.8, 5)) | mamie laugh eat | up | boing@joke ; pop@cake
Today, I turn ^ten. | KI(*cake(0, -1.9, 0.94, 0.8, 10)) | moi happy | up | ding@ten ; confetti@ten
Everybody was there. Me at five. Me at ^seven. | KI(*[B(x, -4.6, 0.3, 0.4, 0.1, 2.3 + 0.2 * (i % 2), c) for i, (x, c) in enumerate(((-0.9, "#ff5a6a"), (0, "#ffd84a"), (0.9, "#5ab0ff")))]) | m5@-.5 happy wave ; m7@.4 happy wave | two | chime@five ; chime@seven
We ate chips. We all like the same ^ones. | KI() | m5@-.45 happy eat ; m7@.45 happy eat | two | pop@chips ; chime@ones
And then, the bell ^rang. | NOIR(P("door", 0, -4.2, open=0.5, glow="#ffd080")) | | at 0,1.4,-4 3.8 | bell@rang ; creak ; heartbeat
My mom looked at the door. She stopped ^breathing. | KI() | maman scared | cl | heartbeat ; sting@breathing
She was ^ten. Same shirt. Same shoes. | NOIR(P("door", 0, -4.2, open=0.6, glow="#ffd080")) | moi@0,-3.0 sad | full .95 | thud@ten ; tick@shirt ; sting@shoes
Nobody said ^anything. | KI() | maman@-.5 cry ; m7@.45 scared | two | heartbeat
She sat down on the last chair. And she looked at my ^candles. | KIN(*cake(0, -1.9, 0.94, 0.8, 10)) | moi sad | cl | tick@chair ; heartbeat@candles
"Don't blow them ^out," she said. | KIN(*cake(0, -1.9, 0.94, 0.8, 10)) | moi scared * | cl .9 | heartbeat ; sting@out ; shake@out
Subscribe for ^part two! | CL(*cake(0, -1.0, 0.95, 1.6, 10)) | | at 0,1.35,-1 2.8 | "PART 2?" ; thud
''', "Here, you meet yourself on your birthday 🎂 (Part 1)")
