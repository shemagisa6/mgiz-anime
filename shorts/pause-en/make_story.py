import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f4d8c0", "shirt": "#2ab0a0", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#4a3a5a", "shoes": "#e85a3a", "hair": {"style": "messy", "color": "#1a1a1a"}, "glasses": True}, ("#1a1a1a", "ponytail", "#d8a03a"),
     tall={"skin": "#1a1a22", "shirt": "#14141c", "shirt_detail": "plain", "shirt2": "#14141c", "pants": "#101018", "shoes": "#0a0a10", "hair": {"style": "none", "color": "#1a1a22"}, "faceless": True, "scale": 1.2, "fscale": 1.2})
BT = lambda c="#ff4a4a": CL(B(0, -1.0, 1.0, 1.0, 0.3, 0.9, "#2a2a34"), glow(-0.17, -0.82, 0.2, 0.6, 0.06, 1.1, c, .9), glow(0.17, -0.82, 0.2, 0.6, 0.06, 1.1, c, .9))
GR = lambda *p: rue(*p, grey=True)
LOOKS = {"GR": "OVERCAST"}; ZS = {"GR": 0.0}
go('''
In this town, you can pause ^time. | BT() | | at 0,1.4,-1 3.2 | hook "PAUSE" ; click ; sting@time
One minute. That's all you get, for the whole ^year. | GR() | boulanger@-.5 happy ; prof@.5 shocked | two | tick@minute ; tick@year
Everybody ^stops. The birds stop. The rain stops. You don't. | GR(*[B(-0.9 + 0.35 * i, -0.6 + 0.3 * (i % 3), 0.05, 0.2, 0.05, 0.6 + 0.45 * (i % 5), "#b8c8d8") for i in range(7)]) | moi amazed look_around | full | thud@stops ; tick@birds ; heartbeat
Most people use it for ^tests. | ECO() | lea smug | up | ding@tests
My brother used his to eat my ^dessert. | KI() | papa@.45 sad ; lea@-.45 smug eat | two | pop@dessert ; boing
And there's one ^rule. When you're in there, you're alone. | rue() | prof worried * point_up | up | thud@rule ; heartbeat@alone
Nobody else ^moves. Nobody. | GR() | papi happy | up | tick@moves ; sting@Nobody

I used mine on ^Monday. I was late for the bus. | rue() | moi worried run | full | thud@Monday ; tick@bus
I pushed the button. ^Click. | BT() | | at 0,1.4,-1 2.8 | click@Click ; flash@Click
Everything went ^grey. I had sixty seconds. I ran. | GR() | moi determined run | full | thud@grey ; tick@sixty ; heartbeat@ran
Fifty. Forty. I ran past the baker. I ran past a ^pigeon, hanging in the air. | GR(B(0.55, 0.0, 0.3, 0.22, 0.24, 1.9, "#8a8a94"), B(0.38, 0.05, 0.16, 0.16, 0.16, 2.04, "#7a7a84")) | moi determined run | up | tick@Fifty ; tick@Forty ; boing@pigeon
^Thirty. And I saw somebody at the end of the street. | GR() | tall@0,-3 | at 0,1.7,-3 8.5 | tick@Thirty ; sting@street
He was ^waving at me. | GR() | tall@0,-3 wave | at 0,1.7,-3 6.2 | heartbeat@waving ; sting
He was ^moving. | GR() | moi shocked | cl | thud@moving ; heartbeat
Twenty. He was walking. Ten. He was ^running. | GR() | tall@0,-1.6 run | full | tick@Twenty ; thud@walking ; tick@Ten ; thud@running ; shake@running
And I ran out of ^minute. | BT("#5aff8a") | | at 0,1.4,-1 2.6 | click@out ; flash@minute
Everything came back. The birds. The bus. He was ^gone. | rue() | moi scared look_around | up | chime@back ; tick@bus ; heartbeat@gone
But there was a ^button in my pocket. It wasn't mine. And it was still pressed. | BT("#c84aff") | | at 0,1.4,-1 2.5 | heartbeat@button ; sting@mine ; click@pressed
Subscribe for ^part two! | rue() | moi scared | cl | "PART 2?" ; click
''', "Here, you can pause time ⏸️ (Part 1)")
