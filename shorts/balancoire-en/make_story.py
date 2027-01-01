import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f4cba4", "shirt": "#7ac83a", "shirt_detail": "star", "shirt2": "#ffffff", "pants": "#4a4a7a", "shoes": "#e8433a", "hair": {"style": "pigtails", "color": "#e8b84a"}}, ("#e8b84a", "ponytail", "#e87a5a"),
     vio={"skin": "#d8dce8", "shirt": "#b8a8d8", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#a898c8", "shoes": "#3a3a4a", "hair": {"style": "long", "color": "#4a4a5a"}, "kid": True, "scale": .8, "fscale": .84})
CAST["lucas"] = {"skin": "#e8b48c", "shirt": "#3a3a44", "shirt_detail": "number", "shirt2": "#e8433a", "pants": "#5a6a8a", "shoes": "#ffffff", "hair": {"style": "spiky", "color": "#2a1a10"}, "kid": True}
import math
def ONE(x, a):
    t = math.radians(a); L = 2.35; cx = x + L / 2 * math.sin(t); cy = 2.85 - L / 2 * math.cos(t); sx = x + L * math.sin(t); sy = 2.85 - L * math.cos(t)
    return [B(cx + d, -1.0, 0.045, L, 0.045, cy - L / 2, "#5a5a64", rz=a) for d in (-0.22, 0.22)] + [B(sx, -1.0, 0.55, 0.08, 0.3, sy - 0.04, "#e8b83a", rz=a * .5)]
SW = lambda *p, a=0, b=0: [B(-1.75, -1.0, 0.14, 2.9, 0.14, 0, "#c8483a"), B(1.75, -1.0, 0.14, 2.9, 0.14, 0, "#c8483a"), B(0, -1.0, 3.7, 0.14, 0.14, 2.85, "#c8483a"), *ONE(-0.75, b), *ONE(0.75, a), *p]
PK = lambda *p, a=0, b=0, **k: champ(*SW(a=a, b=b), *p, **k)
LOOKS = {"PK": "GOLDEN"}
go('''
In this town, never stop the last ^swing. | PK(a=22) | | at 0.5,1.2,-1 8.4 | hook "DON'T TOUCH IT" ; creak ; sting@swing
There are two swings at the park. One's ^normal. | PK() | lea@-.75,-0.9 y.12 happy sit | at -0.3,1.4,-1 5.4 | tick@normal ; pop
The other one's always ^moving. | PK(a=-22) | | at 0.5,1.0,-1 5.4 | creak@other ; creak@moving
There's no wind. There's nobody on ^it. It's been going since before my dad was born. | PK(a=18) | | at 1.0,0.9,-0.8 5 | heartbeat@wind ; creak@it ; sting@born
You don't sit on it. You don't touch it. You just say, "^Hi, Violet." | champ() | mamie smile wave * | up | thud@sit ; thud@touch ; chime@Violet
Everybody does. The mailman does. The dogs ^do. | champ() | papi happy wave | up | tick@mailman ; boing@dogs
My dad says it without even looking ^up. | champ() | papa neutral wave | up | tick ; boing@up
I asked my grandma who Violet ^was. She just changed the subject to soup. | KI() | mamie worried | cl | heartbeat@Violet ; boing@soup

On Friday, there was a new kid. His name was ^Brad. | champ() | lucas smug cross_arms | up | bell@Friday ; boing@Brad
He came from the ^city. They don't have a Violet there. | champ() | lucas smug look_around | up | tick@city ; heartbeat@Violet
"That's stupid," said Brad. "It's a ^swing." | champ() | lucas smug * | cl | thud@swing
"^Don't," I said. | champ() | moi scared * | cl | heartbeat ; sting@Don't
And he grabbed ^it. | PK() | lucas@.75,-0.4 r160 smug reach | at 0.4,1.3,-0.8 4.6 | thud@grabbed ; shake@it
It ^stopped. | PK() | | at 0.75,0.7,-0.8 3.6 | thud@stopped ; heartbeat
And all the birds ^stopped. | PK()/OVERCAST | | at 0,2.2,-2 6 | tick ; heartbeat@stopped
Every dog in town started to ^howl. | nrue() | papa scared look_around | up | creak@dog ; sting@howl
"See?" said Brad. "^Nothing." | PK()/OVERCAST | lucas@0,0 smug shrug * | up | boing@Nothing
And the other swing started to ^move. The normal one. | PK(b=16)/OVERCAST | | at -0.4,0.9,-1 5 | creak@swing ; creak@move ; sting@normal
"Thank you," said a little voice. "I've been trying to get ^off for sixty years." | PK()/NIGHT | vio@-.75,-0.9 y.12 smile sit | at -0.6,1.3,-1 3.6 | chime@Thank ; heartbeat@off ; sting@sixty
"Now it's ^his turn." | PK()/NIGHT | vio@0,0 smile point * | cl | heartbeat ; sting@his ; shake@turn
Subscribe for ^part two! | PK()/NIGHT | lucas@.75,-0.5 y.15 shocked sit | at 0.6,1.3,-0.8 4 | "PART 2?" ; creak ; sting
''', "Here, never stop the last swing 🌳 (Part 1)")
