import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#7ac0e8", "shirt2": "#ffffff", "shirt_detail": "collar", "pants": "#5a6a8a", "shoes": "#f4f4f4", "hair": {"style": "side", "color": "#c89a5a"}}, ("#c89a5a", "long", "#7a9ad8"),
     zoe={"skin": "#a86a40", "shirt": "#e85a8a", "shirt_detail": "heart", "shirt2": "#ffffff", "pants": "#3a3a5a", "shoes": "#ffd84a", "hair": {"style": "pigtails", "color": "#1a100a"}, "kid": True},
     guichet={"skin": "#f2d0b0", "shirt": "#5a6a5a", "shirt_detail": "collar", "shirt2": "#f4f0e0", "pants": "#3a3a3a", "hair": {"style": "bun", "color": "#8a4a2a"}, "glasses": True},
     petit={"skin": "#f0c8a0", "shirt": "#f0b030", "shirt_detail": "stripes", "shirt2": "#3a3a3a", "pants": "#4a6ab0", "hair": {"style": "bowl", "color": "#3a2414"}, "kid": True})
def BU(*p, **k): return R("home", P("table", 0, -2.0, w=2.2, d=0.7), B(0, -4.3, 2.5, 0.62, 0.06, 2.55, "#2a5a4a"), TXT("FRIENDS OFFICE", 0, -4.25, 2.86, 2.2, 0.34, "#f4ecd0"), *p, bare=True, wall="#c8d0b8", window_x=-3.4, **k)
Z0["BU"] = -2.8; FORM = lambda *l: CL(B(0, -1.0, 1.7, 1.9, 0.04, 0.5, "#f8f4e0"), *[TXT(t, 0, -0.96, 2.05 - 0.3 * i, 1.2, 0.22, "#c8202e" if i == 3 else "#2a2a3a") for i, t in enumerate(l)])
go('''
In this town, imaginary friends have to ^register. | BU() | guichet bored | at 0,1.7,-2.8 4.2 | hook "IMAGINARY FRIENDS ONLY" ; bell ; ding@register
There's an office. There's a form. There's a really long ^line. | rue(*[B(x, z, 0.1, 0.95, 0.1, 0, "#d8b04a") for x in (-0.75, 0.75) for z in (-0.6, -2.2)], *[B(x, -1.4, 0.06, 0.08, 1.6, 0.78, "#c83a3a") for x in (-0.75, 0.75)], B(0, -2.9, 1.5, 0.5, 0.05, 1.75, "#2a5a4a"), TXT("WAIT HERE", 0, -2.85, 2.0, 1.25, 0.28, "#f4ecd0"), B(0, -2.93, 0.08, 1.8, 0.05, 0, "#5a3a22")) | | at 0,1.15,-1.6 5.2 | tick@office ; tick@form ; boing@line
"Name?" says the lady. | BU() | guichet bored * | cl 1.2 | tick
"Captain ^Pickles," says a boy. "He's a duck. He's nine feet tall." | rue() | petit proud * point | up | ding@Pickles ; boing@nine
^Stamp! "Next." | BU() | guichet bored * | cl 1.2 | thud ; shake

I was there with my best friend, ^Zoe. We do everything together. | rue() | zoe@-.45 happy ; moi@.45 happy | two | chime@Zoe ; hearts
She went ^first. She whispered something. The lady smiled. | BU() | guichet smile nod | cl 1.2 | tick@first ; heartbeat@whispered
Then it was my ^turn. | rue() | moi smile wave | up | tick
"I don't have one," I said. "I'm just here with ^Zoe." | rue() | moi happy * shrug | cl | ding@Zoe
The lady didn't ^answer. She didn't even look up. | BU() | guichet bored | up 1.1 | heartbeat@answer ; sting@up
"Hello?" I waved. ^Nothing. | rue() | moi worried wave | up | tick@Hello ; thud@Nothing

And I started to ^think. | rue() | moi worried think | cl | heartbeat
Nobody ever gives me a tray at ^lunch. Nobody ever picks me for soccer. | ECO() | moi sad | up | heartbeat@lunch ; heartbeat@soccer
I tried to remember my mom's ^face. I couldn't. | VIDE() | moi scared | cl | heartbeat@remember ; sting@couldn't
So I looked at Zoe's ^form. | FORM("NAME: MAX", "AGE: TEN", "BEST THING ABOUT HIM:", "HE NEVER LEAVES") | | at 0,1.4,-1 3.9 | tick@looked ; sting@form

"You weren't supposed to ^read that," she said. | rue()/GOLDEN | zoe cry * | cl | heartbeat@read
"Am I ^real?" I said. | rue()/GOLDEN | moi cry * | cl | heartbeat@real
She took my hand. And I ^felt it. | rue()/GOLDEN | zoe@-.38 smile ; moi@.38 amazed | two | chime@felt ; hearts
Subscribe. And tell me: what was ^yours called? | rue() | moi happy wave | up | "WHAT WAS THEIR NAME?"@yours ; magic@yours
''', "Here, imaginary friends have to register 📝")
