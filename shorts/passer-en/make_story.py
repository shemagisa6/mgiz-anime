import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#c08a5a", "shirt": "#e84a3a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#2a3a5a", "shoes": "#ffffff", "hair": {"style": "short", "color": "#14100c"}}, ("#14100c", "ponytail", "#5a9ad8"),
     vieux={"skin": "#c08a5a", "shirt": "#e84a3a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#2a3a5a", "shoes": "#ffffff", "hair": {"style": "short", "color": "#c8c4bc"}, "beard": True},
     ado={"skin": "#c08a5a", "shirt": "#e84a3a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#2a3a5a", "shoes": "#ffffff", "hair": {"style": "messy", "color": "#14100c"}})
BTN = lambda *p: VIDE(B(0, -1.3, 1.6, 1.6, 0.2, 0.6, "#2a2a34"), B(0, -1.18, 1.2, 1.2, 0.1, 0.8, "#e8433a"), *[B(-0.2 + 0.4 * i + d, -1.1, 0.1, 0.42, 0.04, 1.36 if u else 1.08, "#ffffff", rz=(40 if u else -40)) for i in range(2) for d, u in ((0, 0), (0, 1))], *p)
AUTO = lambda *p: VIDE(B(0, -2.3, 2.4, 0.9, 0.4, 0, "#3a3a48"), B(0, -2.5, 2.4, 1.0, 0.3, 0.9, "#4a4a5a"), *p)
go('''
In this town, you can skip the boring ^parts. | BTN() | | at 0,1.4,-1.2 4.8 | hook "SKIP" ; click ; ding@parts
You get a button when you turn ^ten. You push it, and it's over. | place() | moi amazed | up | bell@ten ; click@push ; magic@over
I skipped a math ^test. Click. | ECO() | moi smug | up | click@Click ; magic
I skipped the ^dentist. Click. | HAL() | moi laugh | cl | click@Click ; magic
I skipped brushing my teeth. That's why there was a ^dentist. | HAL() | moi embarrassed | cl | click@skipped ; boing@dentist
And every morning, my dad drives me to school. It takes twenty ^minutes. | AUTO() | papa@-.45 happy ; moi@.45 bored | two | tick@morning ; tick@minutes
He tells the same jokes. There's always ^traffic. | AUTO() | papa laugh * | cl | boing@jokes ; tick@traffic
^Click. | BTN() | | at 0,1.4,-1.2 3.4 | click@Click ; magic ; shake

I skipped the bus. I skipped ^Mondays. I skipped being thirteen. Everybody does. | place() | ado smug | up | click@bus ; click@Mondays ; boing@thirteen
I skipped waiting. I skipped being ^sad. | rue() | ado smile | cl | click@waiting ; click@sad ; heartbeat
And one day, I looked at my ^hands. | rue()/OVERCAST | vieux confused | up | heartbeat@day ; sting@hands
I was ^fifty. | rue()/OVERCAST | vieux shocked | cl | thud ; sting@fifty
And I could only remember about a ^week of it. | rue()/OVERCAST | vieux sad | cl .9 | heartbeat@remember ; heartbeat@week
I found my dad's old ^button in a drawer. | HAL()/OVERCAST | vieux sad hold | up | creak@button ; heartbeat@drawer
There was dust all over it. He'd ^never pushed it. | BTN(B(0, -1.05, 1.0, 0.06, 0.03, 1.95, "#8a8a92")) | | at 0,1.4,-1.2 3.8 | heartbeat@dust ; sting@pushed
There was a ^note. "Why would I? I get to drive you to school." | paper(["WHY WOULD I?", "I GET TO DRIVE", "YOU TO SCHOOL."], size=0.32) | | at 0,1.5,-1 4.8 | tick@note ; hearts@drive
On the back of mine, there's one more ^button. It's really small. You can only use it once. | BTN(B(0.62, -1.15, 0.16, 0.16, 0.12, 0.66, "#3ad86a")) | | at 0.3,1.0,-1.2 3 | tick@back ; heartbeat@small ; ding@once
^Click. | VIDE() | vieux cry | cl | click@Click ; magic@Click ; shake
"…so the chicken says: that's not my ^bus!" | AUTO() | papa laugh * | cl | chime ; boing@bus
And I ^laughed so hard that I cried. | AUTO() | papa@-.45 happy ; moi@.45 laugh | two | hearts@laughed ; confetti
Subscribe. And tell me: what would you ^never skip? | AUTO() | moi happy point | up | "NEVER SKIP?"@what ; hearts@skip
''', "Here, you can skip the boring parts ⏩")
