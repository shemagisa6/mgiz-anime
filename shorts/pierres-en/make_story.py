import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#a86a40", "shirt": "#3aa0d8", "shirt_detail": "hoodie", "pants": "#3a3a46", "shoes": "#f07a28", "hair": {"style": "curly", "color": "#1c120c"}}, ("#1c120c", "bun", "#e8a030"))
G = ("#8a8a94", "#74747e", "#9a9aa4", "#66666e")
def st(n, x=0, z=0, y=1.42, s=1.0, k=0):  # stones piled on both shoulders
    return [B(x + (1 if i % 2 else -1) * (0.36 + 0.03 * ((i * 7) % 3)) * s, z - 0.02 * (i % 3), (0.34 - 0.012 * (i // 2)) * s, 0.2 * s, 0.32 * s, y + 0.205 * s * (i // 2), G[(i + k) % 4], rot=(i * 23) % 40 - 20) for i in range(n)]
ad = lambda n, x=0, z=0: st(n, x, z, 1.62, 1.12, 1)
SAC = lambda x, z, n=9: [q for i in range(n) for q in [B(x + ((i * 5) % 4 - 1.5) * 0.24, z - 0.1 * (i % 3), 0.32, 0.22, 0.3, 0.22 * (i // 4), G[i % 4], rot=i * 31 % 50)]]
go('''
In this town, your worries turn into ^stones. | rue(*st(6)) | moi sad | up 1.05 | hook "YOUR WORRIES" ; thud ; thud@stones
They sit on your ^shoulders. Everybody can see them. | place(*ad(4, -0.85), *ad(7, 0.85), *ad(2, 0, -0.2)) | prof@-.85 worried ; boulanger@0,-.2 worried ; papi@.85 sad | two | thud@shoulders

A test on Friday? One ^small stone. | ECO(P("table", 0, -2.0, w=1.4), *st(1, 0, -2.6)) | moi worried think | up | tick@Friday ; thud@stone
No money for the rent? A stone as big as a ^dog. | KI(B(0.42, -2.8, 0.7, 0.6, 0.6, 1.6, "#74747e", rot=12)) | papa sad facepalm | up 1.1 | thud@dog

I'm Theo. I worry about ^everything. | rue(*st(8)) | moi embarrassed wave | up | tick@Theo
Dogs. Clouds. The ^number four. | rue(*st(11), TXT("4", 0.9, 0, 2.2, 0.6, 0.6, "#ffd84a")) | moi scared look_around | up 1.1 | thud@Dogs ; thud@Clouds ; boing@four
Every night, I go to bed with ^ten stones. | LIT(*st(10, 0, -2.0)) | moi@0,-2.0 sleepy | up 1.15 | thud@ten
And every morning, I wake up with ^none. | R("home", P("bed", 0, -2.9), bare=True, wall="#a8c0d8", window_x=-2.2)/MORNING | moi@0,-1.8 amazed | up | chime@none ; sparkles

"^Sleep is magic," said my mom. | KI() | maman smile * ; moi@-.7,-2.7 happy | two | magic@magic
She never has any stones. ^Never. Not even one. | KI() | maman proud hands_hips | up | ding@one
"How do you do it?" I asked. "I just don't worry," she ^smiled. | = | moi@-.6,-2.8 confused * ; maman@.5,-2.8 smile * | two | tick@do it ; ding@smiled

Last night, I couldn't sleep. So I kept my ^eyes shut. And I waited. | LIT(*st(10, 0, -2.6, 0.95, 0.8)) | moi@0,-2.6 y.5 sleepy lie | bed 1.5 | creak@waited
At midnight, my ^door opened. | NOIR(P("door", 0, -4.2, open=0.8, glow="#ffdc9a")) | maman@0.05,-3.7 worried tiptoe | at 0,1.4,-3.8 3.0 | creak ; bell@midnight
It was Mom. She picked up my first stone. She put it on her ^own shoulder. | LIT(*ad(1, 0.1, -1.7)) | maman@.1,-1.7 smile reach | up | thud@own shoulder ; heartbeat@first
Then the second. Then the third. All ^ten. | LIT(*ad(10, 0.1, -1.7)) | maman@.1,-1.7 sad | up 1.1 | thud@second ; thud@third ; thud@ten
Her knees were ^shaking. She kissed my hair. | LIT(*ad(10, 0.1, -1.7)) | maman@.1,-1.7 smile shiver | cl | heartbeat@shaking ; chime@kissed

I ^followed her. Down to the basement. | hall(6) | maman@-.2,-1.0 r180 sad tiptoe ; moi@.7,0.4 r160 worried tiptoe | at 0,1.4,-1 3.6 | creak@basement
There were ^thousands. | VIDE(*[B(-2.4 + 0.42 * (i % 12), -4.2 + 0.4 * (i // 60), 0.4, 0.3, 0.4, 0.3 * ((i // 12) % 5), G[(i * 7) % 4], rot=i * 17 % 30) for i in range(170)])/DARK | moi@-.3,-1.2 r180 shocked | at 0.2,1.2,-3.6 5.0 | sting ; thud
My stones. My ^sister's stones. My dad's. All with a little name on them. | VIDE(*[q for i, (t, c) in enumerate((("THEO", 0), ("DAD", 1), ("LILY", 2), ("THEO", 3))) for q in (B(-0.66 + 0.44 * i, -2.0 + 0.1 * (i % 2), 0.42, 0.34, 0.4, 0.34 * (i % 2), G[c]), TXT(t, -0.66 + 0.44 * i, -1.79 + 0.1 * (i % 2), 0.17 + 0.34 * (i % 2), 0.38, 0.14))], *[B(-0.9 + 0.45 * i, -2.5, 0.44, 0.7, 0.4, 0, G[i % 4]) for i in range(5)])/INDOOR_WARM | | at 0,0.4,-1.9 2.7 | tick@sister's ; tick@dad's ; ding@name
She carried them down here. Every night. For ^nine years. | VIDE(*SAC(-1.2, -2.6), *SAC(1.3, -2.8), *ad(8, 0, -2.0))/DARK | maman@0,-2.0 cry sit | up 1.2 | heartbeat@nine

I didn't say anything. I sat next to her. And I took ^one. | VIDE(*SAC(-1.4, -2.8), *SAC(1.5, -2.9), *ad(5, 0.4, -2.0), *st(1, -0.45, -1.9))/INDOOR_WARM | maman@.4,-2.0 surprised ; moi@-.45,-1.9 smile | two | thud@one
"It's too heavy for you," she said. | = | maman@.4,-2.0 cry * | up | heartbeat
"No," I said. "It's ^lighter with two." | VIDE(*SAC(-1.4, -2.8), *SAC(1.5, -2.9))/INDOOR_WARM | moi@-.3,-1.9 r25 smile hug ; maman@.35,-2.0 r-25 cry hug | two 1.1 | chime ; hearts ; sparkles
Subscribe if you would carry one for ^her. | R("home", bare=True, wall="#f0d8a0")/MORNING | maman@.4,-2.0 happy ; moi@-.45,-1.9 happy wave | two | "WOULD YOU?" ; chime
''', "Here, your worries turn into stones 🪨")
