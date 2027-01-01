import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#5ab87a", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#5a4a3a", "shoes": "#d83a3a", "hair": {"style": "bowl", "color": "#4a2a1a"}}, ("#4a2a1a", "bun", "#c85a7a"))
for n in ("moi", "boulanger", "prof"):
    d = dict(CAST[n], skin="#16141c", shirt="#0e0c14", shirt2="#1c1a24", shirt_detail="plain", pants="#0a0810", shoes="#0a0810", faceless=True); d["hair"] = dict(d.get("hair", {}), color="#0a0810"); d.pop("hat", 0); d.pop("glasses", 0); d.pop("mustache", 0); CAST["o_" + n] = d
def NECO(*p, **k): return dict(type="room", style="school", furnish=False, night=True, window_x=30, wall="#7a94a8", floor="#8a6a4a", pieces=[*[B(x, -1.75, 0.62, 0.08, 0.4, 0.72, "#b08050") for x in (-1.0, 0, 1.0)], *[B(x, -1.75, 0.08, 0.72, 0.3, 0, "#6a4a30") for x in (-1.0, 0, 1.0)], *p], **k)
LOOKS = {"NECO": "INDOOR_COOL"}
ZS = {"NECO": -2.4}
go('''
In this town, your shadow goes to school at ^night. | NECO() | o_moi@0,-2.4 neutral | at 0,1.3,-2.4 4.4 | hook "NIGHT SCHOOL" ; bell ; sting@night
You sleep. It gets up. It takes a little black ^bag. | LIT() | o_moi@0.5,-1.6 neutral walk | full | tick@up ; tick@bag
Nobody knows what they learn. But they get ^better. | nrue() | o_boulanger@-.6 neutral walk ; o_prof@.6 neutral walk | two | heartbeat ; sting@better
The baker's shadow can ^cook now. | SHOP() | boulanger@.45 amazed ; o_boulanger@-.45,-2.2 neutral stomp | two | magic@cook
My teacher's shadow corrects the ^tests. It's nicer than her. | ECO() | prof@.5,-2.6 embarrassed ; o_prof@-.5,-2.9 neutral hold h=book | two | tick@tests ; boing@nicer
And my dad's shadow can ^whistle. Dad can't. | rue() | papa surprised look_around | up | chime@whistle ; boing@can't

Mine used to be ^terrible. It was always a second late. | rue() | moi@.35 smile wave ; o_moi@-.5,-0.7 neutral idle | two | boing@terrible
I'd wave, and it'd still be tying its ^shoes. | rue() | moi@.35 laugh wave ; o_moi@-.5,-0.7 neutral bow | two | tick@wave ; boing@shoes
In September, it was on time. By Christmas, it was ^early. | rue() | moi@.35 confused idle ; o_moi@-.5,-0.7 neutral wave | two | tick@time ; sting@early
So last night, I pretended to sleep. And I ^followed it. | nrue() | o_moi@-.9,-1.2 r90 neutral walk ; moi@.7,0.3 r-90 worried tiptoe | at 0,1.3,0 4.8 | heartbeat@pretended ; tick@followed
The school was open. Every seat was ^taken. | NECO() | o_boulanger@-1.0 neutral ; o_moi@0 neutral ; o_prof@1.0 neutral | two 1.15 | creak@open ; heartbeat@taken
They don't talk in class. They just ^raise their hands. All at the same time. | NECO() | o_boulanger@-1.0 neutral hold_up ; o_moi@0 neutral hold_up ; o_prof@1.0 neutral hold_up | two 1.15 | heartbeat@class ; sting@raise ; thud@time
I hid behind the door. I looked at the ^blackboard. | NECO() | moi@0,-2.2 scared | cl | tick@door ; heartbeat@blackboard
"Lesson forty. How to say good ^morning." | CL(B(0, -1.0, 2.0, 1.4, 0.06, 0.75, "#1e3a2c"), TXT("LESSON 40", 0, -0.94, 1.85, 1.6, 0.28, "#ffffff"), TXT("GOOD", 0, -0.94, 1.45, 1.4, 0.26, "#ffe070"), TXT("MORNING", 0, -0.94, 1.12, 1.6, 0.26, "#ffe070")) | | at 0,1.2,-1 3.9 | tick@forty ; sting@morning
And forty shadows said it. All ^together. | NECO() | o_boulanger@-1.0 neutral wave ; o_moi@0 neutral wave ; o_prof@1.0 neutral wave | two 1.15 | heartbeat ; thud@together ; shake@together
"Lesson forty-one," said the ^voice. "How to eat breakfast." | NECO() | moi@0,-2.2 shocked | cl | heartbeat@voice ; sting@breakfast
And I saw the last ^line. For tomorrow. | NECO() | moi@0,-2.2 scared | cl .9 | heartbeat ; heartbeat@tomorrow
"Final ^exam. Trading places." | CL(B(0, -1.0, 2.0, 1.4, 0.06, 0.75, "#1e3a2c"), TXT("FINAL EXAM:", 0, -0.94, 1.85, 1.7, 0.26, "#ff6a5a"), TXT("TRADING", 0, -0.94, 1.45, 1.6, 0.26, "#ffffff"), TXT("PLACES", 0, -0.94, 1.12, 1.6, 0.26, "#ffffff")) | | at 0,1.2,-1 3.9 | thud@exam ; sting@Trading ; shake@places
Subscribe for ^part two! | NECO() | o_moi@0,-2.2 neutral wave | up | "PART 2?" ; thud
''', "Here, your shadow goes to school at night 🏫 (Part 1)")
