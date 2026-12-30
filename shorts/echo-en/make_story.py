import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#8a5634", "shirt": "#e8642a", "shirt_detail": "vest", "shirt2": "#f6ecd8", "pants": "#3a5a8a", "shoes": "#5a3a22", "hair": {"style": "locs", "color": "#1c1410", "color2": "#3a2a1c"}}, ("#1c1410", "ponytail", "#c84848"), lui={"skin": "#e8b88c", "shirt": "#3a6ab8", "shirt_detail": "tie", "shirt2": "#c8323a", "pants": "#3a3a4a", "hair": {"style": "side", "color": "#5a3418"}}, elle={"skin": "#a86a40", "shirt": "#e05a9a", "shirt_detail": "heart", "shirt2": "#ffffff", "pants": "#3a3a5a", "hair": {"style": "long", "color": "#1c120c"}})
def well(x=0, z=-1.6): return [P("well", x, z)]
HI = lambda *p, **k: champ(*well(), *p, **k)
NHI = lambda *p, **k: champ(*well(), *p, night=True, **k)
def say(t, x=0, y=2.75, z=0.35, w=1.3, c="#9ae0ff"): return [TXT(t, x, z, y, w, 0.5, c)]
LOOKS = {"HI": "DAY_SUN", "NHI": "NIGHT"}
ZS = {"HI": 0.0, "NHI": 0.0}
go('''
In this town, the echo answers ^before you speak. | HI(*say("HELLO?")) | moi@-.2,0.1 surprised | at 0,1.9,-0.5 4.6 | hook "BACKWARD ECHO" ; bell@echo ; magic@before
There's an old well on the hill. You put your ear on it. And you hear what you're going to shout ^tomorrow. | HI() | moi@-.35,-0.5 r20 amazed bow | at 0,1.2,-1.0 4.4 | tick@ear ; bell@hear ; ding@tomorrow

Mister Hall heard himself yell ^"yes!" | HI(*say("YES!", c="#7af08a")) | lui@.3,-0.4 amazed | at 0.2,2.1,-0.5 4.4 | bell@yes ; chime
So he bought a ^ring. | place() | lui@-.55 embarrassed bow ; elle@.55 love | two | ding@ring ; hearts
The baker heard himself scream ^"fire!" | HI(*say("FIRE!", c="#ff7a4a")) | boulanger@.3,-0.4 shocked | at 0.2,2.1,-0.5 4.6 | bell@fire ; sting
So he slept with ^nine buckets of water. | NOIR(P("bed", 0, -2.9), *[P("bucket", -1.2 + 0.4 * (i % 7), -1.5 - 0.35 * (i // 5)) for i in range(9)]) | boulanger@0,-2.7 y.55 worried lie | bed 1.6 | boing@nine ; thud@water

I'm Jay. I go every day after ^school. | rue() | moi@-1.2 >1.2,0 happy walk | up | tick
Usually, I just hear myself yell at my ^sister. | HI(*say("GIVE IT BACK!", x=0.12, w=1.25)) | moi@-.2,0.1 laugh laugh | at 0,1.9,-0.5 4.6 | bell ; boing@sister
But yesterday, I heard ^nothing. | HI()/OVERCAST | moi@-.35,-0.5 r20 confused bow | at 0,1.1,-1.0 3.6 | sting@nothing
Not a word. Not a ^breath. | = | moi worried | cl | heartbeat@word ; heartbeat@breath
"Maybe you'll have a sore throat," said ^Dad. | KI() | papa smile * ; moi@-.6,-2.7 worried | two | tick@throat
Then he went to listen for ^himself. | HI()/SUNSET | papa@.4,-0.4 r-15 worried bow | at 0.2,1.2,-0.8 3.8 | tick

He came back ^white. | nrue() | papa shocked | up | thud@white
He locked the doors. He took my ^shoes. | NOIR(P("door", 0.5, -4.2, lock=True), B(-0.7, -2.6, 0.24, 0.16, 0.4, 0, "#5a3a22"), B(-0.4, -2.6, 0.24, 0.16, 0.4, 0, "#5a3a22")) | papa@0.1,-2.6 worried | up 1.15 | thud@locked ; click@doors ; tick@shoes
"Tomorrow," he said, "you're ^not leaving this house." | NOIR() | papa@.5,-2.2 scared * ; moi@-.45,-2.0 confused | two | sting@not
"Why? What did you ^hear?" He didn't answer. | = | moi confused * | cl | heartbeat@answer

So at midnight, I climbed out my ^window. | nrue(P("house", -0.4, -4.2, w=4, d=2.6, night=True)) | moi@0.6,-0.8 determined tiptoe | up 1.15 | creak@climbed ; bell@midnight
I ran to the hill. I put my ear on the ^well. | NHI() | moi@-.35,-0.5 r20 worried bow | at 0,1.2,-1.0 4.4 | thud@ran ; heartbeat@well
And I heard my ^dad. | NHI(*say("JAY!", c="#ff6a6a")) | moi@-.2,0.1 shocked | at 0,1.9,-0.5 4.4 | bell ; sting
He was calling my name. Over and ^over. | NHI(*say("JAY!", -0.3, 3.0, c="#ff6a6a", w=0.9), *say("JAY!", 0.3, 2.62, c="#ff8a8a", w=1.1), *say("JAY!", -0.05, 2.15, c="#ffaaaa", w=0.8)) | moi@-.2,0.1 scared | at 0,1.9,-0.5 4.6 | bell@name ; bell@Over ; bell@over
And his voice was coming from ^this hill. | NHI() | moi@-.4,-0.2 scared look_around | up | heartbeat ; sting@hill
Then the ^wood cracked under my hands. | = | moi@-.45,-0.6 r20 shocked reach | at 0,1.2,-1.0 4.0 | creak@wood ; thud@cracked ; shake@cracked
Subscribe for ^part two! | NHI() | | at 0,0.9,-1.6 3.4 | "PART 2?" ; thud
''', "Here, the echo answers before you speak 🗣️ (Part 1)")
