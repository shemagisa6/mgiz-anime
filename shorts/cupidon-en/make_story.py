import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#a86a40", "shirt": "#ffffff", "shirt_detail": "heart", "shirt2": "#e84a6a", "pants": "#5a3a5a", "shoes": "#e84a6a", "hair": {"style": "curly", "color": "#1a100a"}}, ("#1a100a", "bun", "#8a6ad8"),
     leo={"skin": "#f7d8b8", "shirt": "#f8b8c8", "pants": "#ffffff", "shoes": "#f0c030", "hair": {"style": "curly", "color": "#e8c060"}, "kid": True},
     gym={"skin": "#e0a878", "shirt": "#4a8ae0", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#2a2a3a", "hair": {"style": "ponytail", "color": "#3a2010"}})
AR = lambda x, z, y, c="#e84a6a", k=1: [B(x + k * 0.3, z, 0.6, 0.05, 0.05, y, "#a87040"), B(x, z, 0.16, 0.16, 0.08, y - 0.055, c), B(x + k * 0.56, z, 0.16, 0.2, 0.04, y - 0.075, "#ffffff"), B(x + k * 0.64, z, 0.05, 0.2, 0.05, y - 0.075, c)]
WG = lambda x=0, z=-0.2, y=1.0: [B(x + s * 0.82, z, 0.66, 0.34, 0.06, y + 0.08, "#ffffff", rz=s * 24) for s in (-1, 1)] + [B(x + s * 0.76, z, 0.5, 0.24, 0.06, y - 0.2, "#e4ecff", rz=s * 12) for s in (-1, 1)]
LAMP = lambda x=0.55: [P("lamp", x, -0.3, h=2.6), B(x, -0.1, 0.34, 0.14, 0.1, 1.55, "#e84a6a"), B(x, -0.05, 0.1, 0.16, 0.1, 1.54, "#c83050")]
go('''
In this town, Cupid's nine years old. And he's got terrible ^aim. | place(*WG()) | leo smile wave | up 1.2 | hook "OOPS" ; magic ; boing@aim
His name's Leo. He got the job from his ^uncle. | place(*WG()) | leo proud hands_hips | up | ding@uncle
On his first day, he hit the mayor. The mayor fell in love with a ^lamppost. | place(*LAMP(0.6)) | maire@-.35 love hug r40 | at 0.1,1.5,0 4.0 | pop@hit ; hearts ; boing@lamppost
They've been together for a ^year. They're very happy. | place(*LAMP(0.6)) | maire@-.35 happy wave | at 0.1,1.6,0 3.6 | chime@year ; ding@happy
He hit the gym teacher. She fell in love with a ^sandwich. | KI(B(0, -1.8, 0.62, 0.12, 0.44, 0.94, "#e0a85a"), B(0, -1.8, 0.68, 0.05, 0.5, 1.06, "#6ac04a"), B(0, -1.8, 0.64, 0.05, 0.46, 1.11, "#f4d84a"), B(0, -1.8, 0.62, 0.05, 0.44, 1.16, "#e8483a"), B(0, -1.8, 0.62, 0.14, 0.44, 1.21, "#e0a85a"), B(0, -1.56, 0.1, 0.1, 0.03, 1.38, "#e84a6a")) | gym love | at 0,1.45,-2.5 3.6 | pop@hit ; hearts ; boing@sandwich
It didn't last. She got ^hungry. | KI() | gym embarrassed eat | cl | thud@last ; boing@hungry

This year, he had one arrow ^left. And I had a plan. | rue(*WG(-0.5), *AR(-0.72, 0.42, 0.85)) | leo@-.5 worried ; moi@.5 smug | two 1.4 | tick@left ; ding@plan
My mom and dad don't live ^together anymore. They don't even talk. | rue() | maman@-.6 sad cross_arms r-30 ; papa@.6 sad cross_arms r30 | two 1.6 | heartbeat@together ; thud@talk
"One arrow," I said. "Two people. Can you ^do it?" | rue() | moi determined * point_up | up | tick@arrow ; tick@people ; heartbeat@do
"No," said Leo. "But I'll ^try." | rue(*WG()) | leo scared * | cl | thud@No ; chime@try
He closed one eye. Then he closed the ^other one. | rue(*WG(), *AR(-0.35, 0.45, 0.9)) | leo sleepy | up | tick@one ; boing@other

It went over the house. It hit a tree. It hit a ^bell. | champ(P("tree", 0.5, -2.2), *AR(0.3, -1.85, 1.5, k=-1)) | | at 0.2,1.4,-2.0 4.4 | pop@house ; thud@tree ; bell@bell
And it hit ^me. Right in the heart. | rue(*AR(0.02, 0.3, 0.92)) | moi shocked | up | thud@me ; shake@me ; hearts@heart
I waited. Who was I going to ^love? | rue(*AR(0.02, 0.3, 0.92)) | moi worried look_around | cl | heartbeat@waited ; heartbeat@love
And my mom came ^running. And my dad came running. From two different houses. | rue() | maman@-1.5,-2.2 scared run >-0.45,-.5 ; papa@1.5,-2.2 scared run >0.5,-.5 | at 0,1.1,-1.0 5.4 | thud@running ; tick@dad ; tick@two
They both ^hugged me. At the same time. | rue() | maman@-.66,-.2 love r18 ; moi@0,.25 happy ; papa@.68,-.2 love r-18 | at 0,1.25,0 4.7 | hearts ; chime@hugged
And I thought: huh. It ^works. | rue() | moi love | cl | ding@works ; sparkles
Subscribe. And happy ^Valentine's Day! | place(*WG(.5)) | moi@-.5 happy wave ; leo@.5 happy wave | two 1.25 | "HAPPY VALENTINE'S!" ; confetti ; chime
''', "Here, Cupid is 9 and has terrible aim 💘")
