import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e8c0a0", "shirt": "#7ac84a", "shirt_detail": "star", "shirt2": "#ffffff", "pants": "#4a4a8a", "shoes": "#c84a3a", "hair": {"style": "messy", "color": "#6a3a1a"}}, ("#6a3a1a", "ponytail", "#c85a9a"),
     tall={"skin": "#a06a44", "shirt": "#e8a03a", "shirt_detail": "plain", "shirt2": "#ffffff", "pants": "#3a4a5a", "hair": {"style": "short", "color": "#1a100a"}, "beard": True, "scale": 1.25, "fscale": 1.25})
SKY = lambda y=3.0, *p: champ(dict(glow(0, -1.0, 14, 0.4, 6, y, "#8ac8f0", 0.5), cast=False), *[dict(glow(x, -0.6 + 0.3 * (i % 2), 1.1, 0.28, 0.8, y - 0.16, "#ffffff", 0.4), cast=False) for i, x in enumerate((-2.2, -0.9, 0.9, 2.2))], *p)
go('''
In this town, somebody has to hold up the ^sky. | SKY(2.85) | tall@0,-1.0 worried  dangle | full 1.0 | hook "DON'T LET GO" ; thud ; sting@sky
It's always the ^tallest person. That's the rule. | SKY(2.85) | tall@0,-1.0 worried  dangle | up | ding@tallest ; tick@rule
You stand on the ^hill. You put your hands up. And you don't let go. | SKY(2.85) | tall@0,-1.0 determined  dangle | cl | tick@hill ; heartbeat@go
Mister Paul's been up there for nineteen ^years. | champ() | mamie sad * | up | tick@there ; heartbeat@years
We bring him ^soup. We scratch his nose. He's really nice. | SKY(2.85) | tall@.35,-1.0 love  dangle ; moi@-.5,-.8 happy hold | at 0,1.5,-.9 5.6 | pop@soup ; boing@nose ; hearts@nice
He sneezed, ^once. We lost a cloud. | SKY(2.7) | tall@0,-1.0 shocked  dangle | cl | shake@sneezed ; thud@cloud ; boing

Every year, on the first day of ^school, they measure us. | ECO() | prof smile hold | up | bell@school ; tick@measure
Everybody in town ^slouches. | rue() | boulanger@-.5 sad ; maire@.5 worried | two | boing@slouches
My mom cut my ^hair. She put me in flat shoes. She told me to stop eating carrots. | KI() | maman worried * | up | tick@hair ; tick@flat ; boing@carrots
"You're not that ^tall," she said. "You're not that tall." | KI() | maman scared * | cl | heartbeat@tall ; heartbeat
I'm ^ten. I went up four inches since June. | rue() | moi worried | full | ding@ten ; sting@four
This morning, the nurse put the ^ruler on my head. | ECO(B(0.62, -2.9, 0.16, 2.6, 0.06, 0, "#f0d060"), *[B(0.62, -2.85, 0.16, 0.02, 0.02, 0.3 * i, "#3a3a3a") for i in range(1, 9)]) | moi@0,-2.6 scared | up | tick@ruler ; heartbeat
She looked at it. She looked at it ^again. She started to cry. | ECO() | prof cry | cl | tick ; heartbeat@again ; heartbeat@cry
And up on the hill, for the first time in nineteen ^years, Mister Paul put his arms down. | SKY(3.6) | tall@0,-1.0 cry | full | thud@Mister ; heartbeat@arms
He's ^free. | SKY(3.4) | tall@0,-1.0 cry | cl | chime@free
And everybody turned around to look at ^me. | rue() | maman@-.5 cry ; papi@.5 sad | two | sting@me
Then it started to get ^low. | SKY(2.15) | moi@0,-1.0 scared  dangle | up | creak@low ; shake@low ; thud
Subscribe for ^part two! | SKY(2.05) | moi@0,-1.0 scared  dangle | cl | "PART 2?" ; thud
''', "Here, somebody has to hold up the sky ☁️ (Part 1)")
