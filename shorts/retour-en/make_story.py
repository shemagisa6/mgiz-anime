import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f7d8b8", "shirt": "#4ab8a0", "shirt_detail": "stripes", "shirt2": "#e8fff8", "pants": "#4a4a6a", "shoes": "#e8a030", "hair": {"style": "spiky", "color": "#e0b050"}}, ("#e0b050", "bun", "#d85a7a"),
     lady={"skin": "#e8b88c", "shirt": "#3a6ad0", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#22304a", "hair": {"style": "ponytail", "color": "#2a1a12"}, "hat": {"type": "cap", "color": "#3a6ad0"}},
     k1={"skin": "#8a5634", "shirt": "#f0c030", "pants": "#4a3a6a", "hair": {"style": "short", "color": "#17100c"}, "kid": True},
     k2={"skin": "#f7dcc0", "shirt": "#e86a9a", "pants": "#3a3a5a", "hair": {"style": "pigtails", "color": "#a85a2a"}, "kid": True})
def TICK(*ls, y=1.45, big=None): n = len(ls); h = 0.6 + 0.32 * n; return CL(B(0, -1.0, 1.5, h, 0.04, y - h / 2, "#fbfbf4"), *[TXT(t, 0, -0.96, y + h / 2 - 0.42 - 0.32 * i, 1.36, 0.27 if big == i else 0.18, "#c82a2a" if big == i else "#2a2a34") for i, t in enumerate(ls) if t], *[B(-0.6 + 0.1 * i, -0.96, 0.03 + 0.03 * (i * 7 % 3 == 0), 0.16, 0.02, y - h / 2 + 0.06, "#1a1a22") for i in range(13)])
def STORE(*p, **k): return dict(type="room", style="school", furnish=False, wall="#dfe8f4", floor="#c8d0dc", window_x=30, pieces=[B(s * 1.5, -3.8, 1.1, 2.4, 0.8, 0, "#8ab0e0") for s in (-1, 1)] + [B(s * 1.5, -3.38, 0.9, 2.1, 0.04, 0.15, "#e8f4ff") for s in (-1, 1)] + [B(0, -4.2, 3.6, 0.5, 0.1, 2.8, "#3a6ad0"), TXT("PARENTS & KIDS", 0, -4.1, 3.05, 1.7, 0.24, "#ffffff"), *p], **k)
LOOKS = {"STORE": "INDOOR_COOL", "TICK": "INDOOR_COOL"}
ZS = {"STORE": -2.2}
go('''
In this town, you buy your kids at the ^store. | STORE() | k1@-.45,-2.4 happy ; k2@.45,-2.4 smile | two 1.2 | hook "KIDS: 2 FOR 1" ; bell ; ding@store
Batteries not ^included. | STORE() | k1@0,-2.2 sleepy bow | up | tick ; boing@included
Mom says she picked me because I was ^quiet. She laughs every time. | KI() | maman laugh | up | tick ; boing@laughs
You have ten years to change your ^mind. After that, no refunds. | TICK("FAMILY STORE", "", "1 KID", "", "10 YEAR RETURN", y=1.62) | | at 0,1.4,-1.0 3.4 | ding ; sting@mind ; thud@refunds
Everybody has a ticket. It's hidden ^somewhere. Mostly under the foot. | rue(B(0, -0.6, 0.5, 0.5, 1.4, 0.7, "#33415c"), B(0, 0.2, 0.62, 1.0, 0.16, 0.6, "#f7d8b8"), *[B(-0.25 + 0.125 * i, 0.2, 0.11, 0.2 - 0.02 * i, 0.16, 1.58, "#f7d8b8") for i in range(5)], B(0, 0.3, 0.42, 0.42, 0.03, 0.95, "#fbfbf4"), TXT("1 KID", 0, 0.33, 1.22, 0.36, 0.12, "#2a2a34"), *[B(-0.15 + 0.05 * i, 0.33, 0.02, 0.1, 0.02, 0.98, "#1a1a22") for i in range(7)]) | | at 0,1.15,0.2 2.7 | tick ; boing@foot
My friend Mia was on ^sale. She doesn't like to talk about it. | rue() | k2 embarrassed cross_arms | up | ding@sale ; boing@talk
Her dad kept the ^coupon. It's on their fridge. | KI() | papa proud hold | up | ding@coupon ; boing@fridge

Tomorrow, I turn ^ten. | KI(*cake(0.0, -1.6, 0.94, 0.5, 10)) | moi happy | up | chime ; ding@ten
And tonight, Dad looked at me for a long time. Then he looked at the ^calendar. | LIT() | papa bored think | up | tick ; sting@calendar
I couldn't ^sleep. So I took my socks off. | LIT() | moi@0,-2.4 y.42 worried sit | up | heartbeat ; tick@socks
And I read my ^ticket. | LIT() | moi worried | cl | heartbeat@ticket
"One boy. Model ^Max. Very curious." | TICK("1 BOY", "MODEL: MAX", "VERY CURIOUS", y=1.6) | | at 0,1.4,-1.0 3.0 | tick ; tick@Max ; boing@curious
That's me. Okay. That's ^fine. | LIT() | moi smile | cl | chime
And under it, there was a red ^stamp. | TICK("1 BOY", "MODEL: MAX", "VERY CURIOUS", "", "RETURNED", y=1.62) | | at 0,1.4,-1.0 3.2 | heartbeat ; thud@stamp
"^Returned." | TICK("RETURNED", big=0, y=1.6) | | at 0,1.45,-1.0 2.2 | sting ; shake
"Reason: he ^found out." | TICK("REASON:", "", "HE FOUND OUT", big=2, y=1.7) | | at 0,1.45,-1.0 2.8 | heartbeat ; sting@found
Found out ^what? | LIT() | moi shocked | cl | heartbeat ; sting@what
I turned my foot around. There was more. Four ^stamps. Four families. | TICK("RETURNED", "RETURNED", "RETURNED", "RETURNED", y=1.66) | | at 0,1.4,-1.0 3.0 | thud ; thud@more ; thud@Four ; thud@families
All of them, the night before I turned ^ten. | LIT() | moi scared | cl .9 | heartbeat ; sting@ten
Then I heard Mom on the phone. "Yes," she said. "He's doing it ^again." | NOIR(P("door", 0, -4.2, open=0.3, glow="#ffd080")) | maman@0.1,-3.3 worried phone * | at 0,1.4,-3.4 3.6 | creak ; heartbeat@Yes ; sting@again
Subscribe for ^part two! | rue(B(0, -1.8, 2.6, 1.9, 1.2, 0.3, "#3a6ad0"), TXT("RETURNS", 0, -1.18, 1.4, 1.9, 0.4, "#ffffff"))/NIGHT | lady@0,-0.3 smile | full | "PART 2?" ; bell
''', "Here, you can return your kids to the store 🧾 (Part 1)")
