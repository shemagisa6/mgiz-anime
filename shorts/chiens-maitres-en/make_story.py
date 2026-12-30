import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e8b88a", "shirt": "#ffd23a", "shirt_detail": "star", "shirt2": "#e8503a", "pants": "#3a5a8a", "shoes": "#e8503a", "hair": {"style": "bowl", "color": "#4a2a1a"}}, ("#4a2a1a", "long", "#7a5ac8"))
def dog(n, c, c2, sh, **k): CAST[n] = dict({"skin": c, "shirt": sh, "shirt_detail": "tie", "shirt2": "#ffffff", "pants": c, "shoes": c2, "hair": {"style": "none", "color": c}, "hat": {"type": "bear", "color": c}}, **k)
dog("rex", "#a8703f", "#6a4426", "#2a4a8a"); dog("bella", "#e8d0a0", "#c8a870", "#c84a7a", shirt_detail="collar"); dog("vet", "#6a6a74", "#4a4a54", "#ffffff", shirt_detail="buttons", glasses=True)
go('''
In this town, dogs own ^people. | rue() | rex@.45 proud walk ; moi@-.45 happy walk | two | hook "GOOD BOY" ; boing ; ding@people
Mine's called Rex. He got me from a ^shelter. | rue() | rex proud * | up | chime@Rex ; hearts@shelter
He walks me twice a day. I love the ^park. | champ() | rex@.7 happy walk ; moi@-.4 happy run | two 1.1 | chime ; hearts@park
If I sit, I get a ^cookie. If I roll over, I get two. | KI() | moi happy eat | up | pop@cookie ; ding@two
My cousin chewed a ^shoe. He sleeps in the garage now. | LIT() | lea embarrassed | up | thud@shoe ; boing@garage
And we all hate the ^dentist. | SHOP() | vet@.45 smile ; moi@-.45 scared shiver | two | sting@dentist ; boing

They're good to us. ^Really. | KIN() | rex smile * | cl | hearts@Really
But they talk about us like we don't ^understand. | KIN() | rex@-.5 smile * r20 ; bella@.5 worried * r-20 | two | tick ; heartbeat@understand
"He's getting big," said ^Bella. "They're not as cute at ten." | KIN() | bella worried * | cl | heartbeat@big ; sting@ten
Rex didn't ^answer. | KIN() | rex sad | cl | heartbeat@answer
This morning, he opened the car ^door. "Who wants to go for a ride?" | rue(B(0, -2.0, 3.0, 0.8, 1.2, 0.3, "#d84a3a"), B(0.1, -2.0, 1.8, 0.7, 1.1, 1.1, "#a8d0e8"), *[B(x, -1.4, 0.55, 0.55, 0.15, 0, "#1a1a20") for x in (-0.95, 0.95)]) | rex@.3,0 sad * | full 1.15 | click@door ; chime@ride
I got so ^excited. I love rides. | rue() | moi happy cheer | up | confetti@excited ; ding@rides
We drove for a ^long time. He didn't put the radio on. | rue()/OVERCAST | rex sad | cl | heartbeat@long ; heartbeat@radio
He stopped on a road I didn't ^know. | champ()/OVERCAST | moi@-.45 smile ; rex@.45 sad | two | thud@stopped ; sting@know
He unclipped my ^leash. He scratched my head. He was crying. | champ()/OVERCAST | rex cry | cl | click@leash ; heartbeat@crying
"Be a good boy," he ^said. | champ()/OVERCAST | rex cry * | cl .9 | heartbeat@good ; hearts@said
And I sat down. And I ^waited. Because he always comes back. | champ()/SUNSET | moi@0,0 smile sit | full | heartbeat@waited ; heartbeat@back
If you've got a dog, go hug ^them. Subscribe. | rue(*cat(0.5, 0.4, 0, 1.2, "#a8703f", "#f4ecd8")) | moi@-.25,0 love | at 0,1.1,0 4.0 | "GO HUG THEM"@hug ; hearts@them
''', "Here, dogs own people 🐶")
