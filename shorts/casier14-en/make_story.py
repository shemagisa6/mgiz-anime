import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e8b88c", "shirt": "#5a5ac8", "shirt_detail": "stripes", "shirt2": "#e8e8f8", "pants": "#3a3a4a", "shoes": "#e84a6a", "hair": {"style": "ponytail", "color": "#2a1a12"}}, ("#2a1a12", "long", "#d8704a"),
     amie={"skin": "#8a5634", "shirt": "#f0c030", "pants": "#4a4a6a", "hair": {"style": "pigtails", "color": "#140c08"}, "kid": True},
     garde={"skin": "#c68a5a", "shirt": "#5a7a9a", "shirt_detail": "buttons", "shirt2": "#e8e8e8", "pants": "#3a4a5a", "hair": {"style": "bald"}, "mustache": "#8a8a8a"})
PK = "#f48ab0"
def LK(*p, op=0, card=True, n14=True, night=False, **k):   # a wall of lockers, number 14 in the middle
    o = [B(x, -3.4, 0.86, 2.5, 0.6, 0, "#4a7aa8" if x else "#3a5a80") for x in (-2.76, -1.84, -0.92, 0, 0.92, 1.84, 2.76)] + [B(x, -3.09, 0.5, 0.04, 0.02, y, "#2a4a68") for x in (-1.84, -0.92, 0.92, 1.84) for y in (2.0, 2.1, 2.2)] + [B(x + 0.3, -3.07, 0.06, 0.2, 0.05, 1.1, "#c8d0d8") for x in (-1.84, -0.92, 0.92, 1.84)]
    if op: o += [B(0, -3.08, 0.78, 2.3, 0.02, 0.1, "#05060a"), B(-0.62, -2.85, 0.05, 2.4, 0.7, 0.05, "#3a5a80")]
    else: o += [B(0.3, -3.07, 0.06, 0.2, 0.05, 1.1, "#c8d0d8")]
    if n14 and not op: o += [B(0, -3.08, 0.42, 0.26, 0.03, 1.95, "#e8e0c8"), TXT("14", 0, -3.05, 2.08, 0.34, 0.2, "#2a2a3a")]
    if card and not op: o += [B(0.12, -3.04, 0.34, 0.26, 0.03, 1.45, PK), *[B(0.12 + dx, -3.02, 0.07, 0.07, 0.02, yy, "#e0203a") for dx, yy in ((-0.045, 1.59), (0.045, 1.59), (0, 1.54))]]
    return dict(type="room", style="hall", furnish=False, night=night, wall="#b8b0a0", floor="#8a8478", window_x=30, pieces=o + list(p), **k)
Z0["LK"] = -2.0; LOOKS = {"LK": "INDOOR_COOL"}
CARD = lambda *l, chk=None: CL(B(0, -1.0, 1.9, 1.75, 0.04, 0.6, PK), B(0, -0.97, 1.7, 1.55, 0.03, 0.7, "#fff4f6"), *[TXT(t, 0, -0.94, 2.0 - 0.34 * i, 1.2, 0.24, "#c8204a" if i == 0 else "#3a2a3a") for i, t in enumerate(l)], *([B(x, -0.94, 0.2, 0.2, 0.02, 0.92, "#3a2a3a") for x in (-0.5, 0.2)] + [B(x, -0.93, 0.15, 0.15, 0.02, 0.945, "#ffffff") for x in (-0.5, 0.2)] + [TXT("YES", -0.16, -0.94, 1.02, 0.36, 0.2, "#3a2a3a"), TXT("NO", 0.5, -0.94, 1.02, 0.28, 0.2, "#3a2a3a")] if chk is not None else []), *([TXT("X", -0.5 if chk == "y" else 0.2, -0.9, 1.02, 0.24, 0.26, "#e0203a")] if chk else []))
go('''
In this town, locker fourteen gets a valentine every ^year. | LK() | | at 0,1.5,-3.1 3.4 | hook "LOCKER 14" ; heartbeat ; sting@year
But nobody's opened it since nineteen eighty-^seven. | LK() | garde worried headshake | up | tick@opened ; thud@eighty-seven
Every February fourteenth, there's just a pink ^card, sticking out of the door. | LK() | | at 0.1,1.55,-3.0 1.8 | bell@February ; tick@pink ; heartbeat@door
"To Annie. Do you like me? Yes, or ^no." | CARD("TO ANNIE", "DO YOU LIKE ME?", chk="") | | at 0,1.45,-1 4.0 | tick@Annie ; heartbeat@like
And every year, somebody's checked ^no. | CARD("TO ANNIE", "DO YOU LIKE ME?", chk="n") | | at 0,1.25,-1 3.2 | thud@checked ; sting@no
The janitor says a boy hid in there once, to see her face. He's still ^waiting. | LK(night=True)/NIGHT | garde scared * | cl 1.2 | creak@hid ; heartbeat@still ; sting@waiting

This year, there was no card on locker ^fourteen. | LK(card=False) | | at 0,1.5,-3.1 2.9 | heartbeat ; heartbeat@fourteen
It was on ^mine. | LK(card=False) | moi surprised | cl | sting@mine
"To Mia," it said. That's ^me. | CARD("TO MIA", "DO YOU LIKE ME?", chk="") | | at 0,1.45,-1 3.9 | tick@Mia ; heartbeat@me
My friends laughed. We thought it was ^Tyler. | LK(card=False) | amie@-.45 laugh laugh ; moi@.45 embarrassed | two | boing@laughed ; ding@Tyler
So, just for fun, I checked ^yes. | CARD("TO MIA", "DO YOU LIKE ME?", chk="y") | | at 0,1.25,-1 3.2 | tick@fun ; thud@yes ; sting@yes

At three, the hallway was ^empty. And I heard a click. | LK(card=False, n14=True, night=True)/NIGHT | moi worried look_around | up | heartbeat@empty ; click@click
Locker fourteen was ^open. | LK(op=1, card=False, night=True)/NIGHT | | at 0,1.3,-3.0 4.8 | creak ; sting@open
It was really clean in there. There was just a little ^chair. | LK(B(0, -2.98, 0.42, 0.05, 0.1, 0.5, "#c89058"), B(0, -3.03, 0.42, 0.5, 0.04, 0.55, "#a87040"), B(-0.18, -2.96, 0.05, 0.5, 0.05, 0, "#a87040"), B(0.18, -2.96, 0.05, 0.5, 0.05, 0, "#a87040"), op=1, card=False, night=True)/NIGHT | | at 0,0.95,-3.0 3.4 | tick@clean ; heartbeat@chair
And another ^card. "Great," it said. "Close your eyes." | CARD("GREAT!", "CLOSE", "YOUR EYES") | | at 0,1.5,-1 3.7 | tick@card ; chime@Great ; sting@Close
I didn't ^close them. | LK(op=1, card=False, night=True)/NIGHT | moi scared | cl | heartbeat@close
But then, somebody turned off the ^lights. | VIDE() | moi shocked | cl | click@lights ; heartbeat
And a very cold hand took ^mine. | VIDE(B(0.5, -1.78, 0.22, 0.24, 0.26, 0.56, "#b8c8d8"), B(0.95, -1.8, 0.75, 0.2, 0.2, 0.58, "#a8b8cc")) | moi scared | at 0.2,1.0,-2.0 3.4 | heartbeat@cold ; sting@mine ; shake@mine
Subscribe for ^part two! | LK(op=1, card=False, night=True)/NIGHT | | at 0,1.3,-3.0 4.6 | "PART 2?" ; thud
''', "Here, locker 14 gets a valentine every year 💌 (Part 1)")
