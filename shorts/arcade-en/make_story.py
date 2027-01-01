import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#8a5a38", "shirt": "#3ae0c0", "shirt_detail": "number", "shirt2": "#1a1a2a", "pants": "#3a2a5a", "shoes": "#ff5ab0", "hair": {"style": "afro", "color": "#14100c"}}, ("#14100c", "ponytail", "#d8a040"),
     joe={"skin": "#e8c8a8", "shirt": "#3a3a4a", "shirt_detail": "vest", "shirt2": "#8a2a5a", "pants": "#2a2a34", "hair": {"style": "messy", "color": "#8a8a92"}, "glasses": True})
def AM(x=0, z=-3.0, c="#5a2ac8", lines=(), s=1.0, face=None, k="#6aff8a"):   # an arcade cabinet
    b = lambda dx, dz, w, h, d, y, cc: B(x + dx * s, z + dz * s, w * s, h * s, d * s, y * s, cc)
    o = [b(0, 0, 1.3, 2.5, 0.9, 0, c), b(0, 0.55, 1.3, 0.16, 0.5, 0.86, "#1a1a2a"), b(0, 0.46, 1.06, 1.0, 0.04, 1.12, "#05070c"), glow(x, z + 0.47 * s, 1.2 * s, 0.24 * s, 0.04, 2.2 * s, "#ff5ab0", 0.6)]
    o += [b(-0.3, 0.6, 0.06, 0.2, 0.06, 1.0, "#c8c8d0"), b(-0.3, 0.6, 0.13, 0.13, 0.13, 1.16, "#ff3a3a"), b(0.1, 0.6, 0.12, 0.04, 0.12, 1.02, "#ffe060"), b(0.32, 0.6, 0.12, 0.04, 0.12, 1.02, "#3ae07a")]
    o += [TXT(t, x, z + 0.5 * s, (1.96 - 0.19 * i) * s, 0.9 * s, 0.14 * s, k) for i, t in enumerate(lines)]
    if face: o += [glow(x, z + 0.49 * s, 0.5 * s, 0.5 * s, 0.02, 1.34 * s, face, 0.25), *[B(x + e * 0.11 * s, z + 0.51 * s, 0.07 * s, 0.11 * s, 0.01, 1.62 * s, "#14141c") for e in (-1, 1)], B(x, z + 0.51 * s, 0.16 * s, 0.1 * s, 0.01, 1.43 * s, "#14141c")]
    return o
def ARC(*p, **k):
    o = [q for x, c in ((-2.3, "#c83a5a"), (2.3, "#2a7ac8")) for q in AM(x, -3.4, c)]
    return R("home", *o, *p, bare=True, night=True, wall="#3a2a5a", window_x=-5.4, **k)
Z0["ARC"] = -1.9; LOOKS = {"ARC": "INDOOR_COOL"}
go('''
In this town, never put your real name on the high ^score. | ARC(*AM(0, -3.0, lines=("HIGH SCORES", "1. MAX", "2. EVA", "3. ..."))) | | at 0,1.6,-2.5 4.4 | hook "USE A FAKE NAME" ; ding@name ; sting@score
Not at Joe's ^Arcade. Not on the purple machine. | ARC(*AM(0, -3.2)) | joe worried headshake | at 0,1.5,-2.2 4.2 | bell@Arcade ; thud@purple
You put anything else. I'm Captain ^Burrito. | ARC() | moi proud hands_hips | up | boing@Burrito
My sister's ^Poop. She's seven. | ARC() | lea laugh | up | boing@Poop ; tick@seven
Nobody tells you ^why. Joe just points at the screen. | ARC() | joe sad point | up | heartbeat@why ; tick@screen
Number one is ^Max. Number two is Eva. Nobody's ever beaten them. | CL(*AM(0, -1.0, lines=("1. MAX", "2. EVA", "3. ..."), s=0.95)) | | at 0,1.55,-0.8 2.6 | ding@Max ; ding@Eva ; heartbeat@beaten

On Saturday, I ^did. | ARC() | moi happy cheer | up | confetti ; chime@did
Nine hundred ninety-nine ^thousand points. I was jumping. I was screaming. | ARC(*AM(0, -3.0, lines=("999,000", "NEW RECORD!"), k="#ffe060")) | | at 0,1.7,-2.5 3.2 | ding@Nine ; magic@thousand
It said: enter your ^name. | CL(*AM(0, -1.0, lines=("ENTER", "YOUR NAME:", "_ _ _"), s=0.95)) | | at 0,1.55,-0.8 2.6 | tick@enter ; heartbeat@name
And I wasn't ^thinking. | ARC() | moi happy | cl | heartbeat
I put ^Leo. | CL(*AM(0, -1.0, lines=("1. LEO", "2. MAX", "3. EVA"), s=0.95, k="#ff5a4a")) | | at 0,1.55,-0.8 2.4 | tick@put ; thud@Leo ; shake
Joe turned off the ^music. | ARC() | joe shocked | cl 1.1 | click@off ; sting@music

"What did you ^put?" he said. | ARC() | joe scared * | up | heartbeat
I looked at the screen. It was ^dark. I could see my reflection. | CL(*AM(0, -1.0, s=0.95, face="#8a5a38")) | | at 0,1.5,-0.8 2.6 | heartbeat@screen ; heartbeat@reflection
I waved. It ^didn't. | ARC() | moi confused wave | up | tick@waved ; sting
It pointed up. Player one: ^ready. | CL(*AM(0, -1.0, lines=("PLAYER 1", "READY"), s=0.95, k="#ff5a4a")) | | at 0,1.6,-0.8 2.3 | tick@pointed ; bell@Player ; sting@ready
And I couldn't move my ^legs. | ARC() | moi scared | full 1.1 | heartbeat@move ; thud@legs
Because somebody else was holding the ^joystick. | ARC() | moi shocked shiver | cl | heartbeat@somebody ; sting@joystick ; shake
Subscribe for ^part two! | CL(*AM(0, -1.0, lines=("INSERT COIN",), s=0.95, face="#8a5a38")) | | at 0,1.6,-0.8 2.8 | "PART 2?" ; ding ; thud
''', "Here, never put your real name on the high score 🕹️ (Part 1)")
