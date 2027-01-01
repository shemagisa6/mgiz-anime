import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f2c79b", "shirt": "#f0b030", "shirt_detail": "star", "shirt2": "#ffffff", "pants": "#3a4a7a", "shoes": "#e84a4a", "hair": {"style": "messy", "color": "#4a2c16"}}, ("#4a2c16", "bun", "#5a9a8a"),
     vieux={"skin": "#e8bc94", "shirt": "#7a5a3a", "shirt_detail": "vest", "shirt2": "#4a3422", "pants": "#4a4a52", "hair": {"style": "bald"}, "beard": "#eceae2", "glasses": True})
def BT(p, x=0, z=0.0, y=1.86, s=1.0):
    c = "#4ae06a" if p > 50 else "#ffb02a" if p > 15 else "#ff3a3a"; w = 0.72 * s; f = max(0.05, min(1, p / 100)) * (w - 0.08 * s)
    return [B(x, z, w, 0.32 * s, 0.05, y, "#1c1c26"), B(x + w / 2 + 0.03 * s, z, 0.07 * s, 0.14 * s, 0.05, y + 0.09 * s, "#1c1c26"), glow(x - (w - 0.08 * s) / 2 + f / 2, z + 0.02, f, 0.24 * s, 0.05, y + 0.04 * s, c, 0.5), TXT(f"{p}%", x, z + 0.07, y + 0.16 * s, 0.6 * s, 0.2 * s, "#ffffff")]
go('''
In this town, everybody has a ^battery over their head. | rue(*BT(72)) | moi happy | up 1.3 | hook "LOW BATTERY" ; ding ; click@battery
You wake up at a hundred. You go to bed at ^ten. | LIT(*BT(10, 0, -1.7)) | moi sleepy | up 1.1 | chime@hundred ; tick@ten
After math class, you're at ^four. | ECO(*BT(4, 0, -2.6)) | moi sleepy | up 1.1 | thud@four
My dad runs out during ^movies. Every single one. | SAL(*BT(1, 0, -2.0, 1.95)) | papa sleepy sit | at 0,1.3,-2.0 4.2 | click@out ; boing@movies
And my grandpa's been at two percent since ^Christmas. | KI(*BT(2, 0, -2.8, 2.1)) | vieux sad | at 0,1.5,-2.8 4.0 | heartbeat@two ; sting@Christmas
They tried soup. They tried naps. He wouldn't ^charge. | KI(*BT(2, 0, -2.8, 2.1)) | vieux worried shrug | at 0,1.5,-2.8 3.9 | tick@soup ; tick@naps ; thud@charge
"Old batteries," he said. "They don't ^hold." | = | vieux sad * | at 0,1.7,-2.8 3.0 | heartbeat@hold

Me, I always wake up at a hundred and ^ten. Nobody knows why. | KI(*BT(110, 0, -2.8)) | moi confused shrug | up 1.1 | ding@ten ; boing@why
Last night, I couldn't sleep. And I heard my ^door. | LIT() | moi scared | cl | tick@sleep ; creak@door
I closed my eyes. ^Almost. | LIT() | moi@0,-2.7 y.55 wink lie | bed | heartbeat
It was ^Grandpa. He sat down on my bed. He held my hand. | LIT(*BT(2, 0.25, -2.0, 2.1)) | vieux@.25,-2.0 love | at 0.25,1.5,-2.0 4.0 | sting@Grandpa ; creak@sat ; hearts@hand
And his number went ^down. | LIT(*BT(1, 0.25, -2.0, 2.1)) | vieux@.25,-2.0 smile | at 0.25,1.7,-2.0 3.1 | click@down ; heartbeat
And mine went ^up. | LIT(*BT(110, 0, -3.7, 1.35)) | moi@0,-2.7 y.55 cry lie | X([0.9, 2.5, -0.5], [0, 1.0, -3.3], [0.65, 2.3, -0.9]) | chime@up ; heartbeat
Every night. For ^nine years. | LIT(*BT(1, 0.25, -2.0, 2.1)) | vieux@.25,-2.0 smile | at 0.25,1.75,-2.0 2.8 | heartbeat ; heartbeat@nine

So I waited till he fell asleep in his ^chair. I took his hand. | KIN(*BT(1, 0.5, -2.8, 2.1), *BT(98, -0.5, -2.8)) | moi@-.5 determined ; vieux@.5 sleepy | at 0,1.4,-2.8 4.9 | tick@chair ; heartbeat@hand
And I ^pushed. | KIN(*BT(64, 0.5, -2.8, 2.1), *BT(41, -0.5, -2.8)) | moi@-.5 determined ; vieux@.5 surprised | at 0,1.4,-2.8 4.7 | magic ; shake ; sparkles
Today, I fell asleep in ^math. | ECO(*BT(3, 0, -2.6)) | moi sleepy | up 1.1 | thud@math
And my grandpa went ^dancing. | place(*BT(88, 0, 0, 2.15)) | vieux happy dance | full 1.05 | chime ; confetti ; boing@dancing
Subscribe. And tell me: who charges ^you? | rue(*BT(70, -0.45), *BT(70, 0.5, 0, 2.1)) | moi@-.45 happy wave ; vieux@.5 happy | at 0,1.4,0 4.8 | hearts ; ding@you
''', "Here, everyone has a battery over their head 🔋")
