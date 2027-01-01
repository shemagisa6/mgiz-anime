import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#b87a50", "shirt": "#5a5af0", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#2a2a3a", "shoes": "#ffe04a", "hair": {"style": "curly", "color": "#1a0e08"}}, ("#1a0e08", "bun", "#e87a5a"))
PIP = {0: [], 1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)], 4: [(-1, 1), (1, 1), (-1, -1), (1, -1)], 5: [(-1, 1), (1, 1), (-1, -1), (1, -1), (0, 0)], 6: [(-1, 1), (1, 1), (-1, 0), (1, 0), (-1, -1), (1, -1)]}
def DI(n, c="#ffffff", p="#1a1a24"): return CL(B(0, -1.0, 1.1, 1.1, 1.1, 0.75, c), *[B(0.3 * x, -0.44, 0.2, 0.2, 0.04, 1.2 + 0.3 * y, p) for x, y in PIP[n]])
DC = "at 0,1.3,-0.6 3.5"
go('''
In this town, you roll a dice every ^morning. | DI(5) | | at 0,1.3,-0.6 4.5 | hook "ROLL IT." ; tick ; thud@morning
Six is a great ^day. You find money. You find a parking spot. | rue() | boulanger happy cheer | up | ding@Six ; confetti@day
One's a bad day. You stay in ^bed. | LIT() | lea@0,-2.7 y.55 worried lie | bed | thud ; boing@bed
Three's just… ^Three. You have soup. | KI() | papi bored eat | up | tick@Three ; boing@soup
Two's when you step in ^something. It's always the left shoe. | rue() | papa sad | up | thud@something ; boing@shoe
Nobody cheats. You can't. My cousin glued ^hers. | rue() | lea embarrassed | up | tick@cheats ; boing@hers
She got a six every day for a week. On Sunday, she got all the ones at ^once. | rue()/OVERCAST | lea shocked look_around | full | ding@six ; thud@ones ; thud ; sting@once

At our house, we roll at ^breakfast. | KI() | maman@-.45 smile ; papa@.45 smile | two | chime@breakfast
Mom got a ^four. I got a five. | KI() | maman happy | up | ding@four ; ding@five
Dad rolled. It bounced off the ^milk. It spun for a long time. | KI() | papa smile look_around | up | boing@milk ; tick@spun ; tick ; tick@time
Then it ^stopped. | KI() | papa neutral | cl | thud@stopped
There was nothing on ^it. | DI(0) | | at 0,1.3,-0.6 4.1 | heartbeat ; sting@nothing
Mom stopped chewing. Nobody said ^anything. | KI() | maman shocked | cl | heartbeat ; heartbeat@anything
No dots. A ^zero. There isn't a zero on a dice. | KI() | moi shocked | cl | heartbeat@dots ; sting@zero
"Huh," said ^Dad. He put on his shoes, like nothing happened. | KI() | papa smile shrug * | up | tick ; boing@Huh
My mom locked the ^door. | KI() | maman scared | cl | click@locked ; heartbeat
"You're not going out," she said. "You know what a zero ^is." | KI() | maman scared * | cl .85 | heartbeat ; sting@is
And Dad's ^coffee was already see-through. So was his hand. | KI(B(0, -1.7, 0.2, 0.24, 0.2, 0.94, "#c8dce8")) | papa shocked look_around | up | magic@coffee ; heartbeat@hand
Subscribe for ^part two! | DI(0) | | at 0,1.3,-0.6 3.8 | "PART 2?" ; thud
''', "Here, you roll a dice every morning 🎲 (Part 1)")
