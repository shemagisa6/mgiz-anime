import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#4ab0a0", "shirt_detail": "hoodie", "pants": "#5a5a7a", "shoes": "#f0b030", "hair": {"style": "messy", "color": "#d8a040"}}, ("#d8a040", "bun", "#c85a7a"))
def DR(z=-0.2, ey=None, sand=0, plate=False, arm=False, note=False):   # the storm drain: a dark slot under the curb
    o = [B(0, z - 0.5, 9, 0.62, 0.9, 0, "#b0aaa0"), B(0, z - 0.06, 1.7, 0.46, 0.06, 0.03, "#040406"), B(0, z - 0.03, 1.9, 0.08, 0.1, 0.5, "#8a847a")] + [B(x, z + 0.0, 0.05, 0.46, 0.04, 0.03, "#3a3a44") for x in ((-0.8, 0.8) if ey or arm else (-0.8, -0.4, 0, 0.4, 0.8))]
    if ey: o += [glow(s * 0.19, z - 0.01, 0.2, 0.17, 0.03, 0.2, ey, 1.2) for s in (-1, 1)] + [B(s * 0.19, z + 0.01, 0.055, 0.15, 0.02, 0.21, "#14141c") for s in (-1, 1)]
    if sand or plate: o += [B(0, z + 0.55, 0.62, 0.04, 0.5, 0.0, "#f4f4fa")]
    for i in range(sand):
        x = (i - (sand - 1) / 2) * 0.34; w = 0.3 if sand > 1 else 0.4; o += [B(x, z + 0.55, w, 0.07, 0.3, 0.04, "#e0a85a"), B(x, z + 0.55, w + 0.03, 0.03, 0.33, 0.11, "#6ac04a"), B(x, z + 0.55, w + 0.02, 0.03, 0.32, 0.14, "#f4a0a0"), B(x, z + 0.55, w, 0.08, 0.3, 0.17, "#e0a85a")]
    if note: o += [B(0, z + 0.05, 0.7, 0.42, 0.02, 0.1, "#f8f4d8"), TXT("IT'S OK.", 0, z + 0.08, 0.38, 0.5, 0.11, "#2a2a3a"), TXT("I WASN'T HUNGRY.", 0, z + 0.08, 0.22, 0.6, 0.09, "#2a2a3a")]
    return o
GR = lambda *p, **k: rue(*p, **k); Z0["GR"] = 0.0; LOOKS = {"GR": "DAY_SUN"}
go('''
In this town, somebody has to feed the ^drain. | GR(*DR(sand=1)) | | at 0,0.45,0 3.4 | hook "FEED THE DRAIN" ; thud ; sting@drain
Every Tuesday, you leave it a ^sandwich. You knock twice. You walk away. | rue() | moi smile hold | up | tick@Tuesday ; thud@knock ; tick@away
You don't ^run. It's rude. | rue() | maman worried headshake * | up | boing@rude
In the morning, the plate's ^clean. Like, really clean. | GR(*DR(plate=True))/MORNING | | at 0,0.35,0.2 2.6 | ding@clean ; sparkles
The mayor says it's a raccoon. He says it really ^fast. | place() | maire scared * | up | tick@raccoon ; boing@fast

Last Tuesday was my turn. And I ^forgot. | LIT() | moi shocked | cl | heartbeat@turn ; thud@forgot
I ran over there. There was a ^note. | GR(*DR(note=True))/MORNING | | at 0,0.35,-0.1 2.5 | tick@ran ; heartbeat@note
"It's OK. I wasn't ^hungry." | = | | at 0,0.33,-0.1 1.9 | heartbeat
I felt ^terrible. | rue()/MORNING | moi sad | cl | heartbeat
So that night, I made ^two. Ham and cheese. I cut the crusts off. | KIN(B(-0.3, -1.8, 0.42, 0.3, 0.36, 0.94, "#e0a85a"), B(0.3, -1.8, 0.42, 0.3, 0.36, 0.94, "#e0a85a"), B(-0.3, -1.8, 0.45, 0.06, 0.39, 1.05, "#6ac04a"), B(0.3, -1.8, 0.45, 0.06, 0.39, 1.05, "#6ac04a")) | moi determined | at 0,1.35,-2.5 3.6 | ding@two ; tick@cheese ; tick@crusts
I knocked twice. And I didn't walk away. I ^sat down. | nrue(*DR(sand=2)) | moi@0.1,1.0 smile sit r180 | at 0,0.9,0.3 4.6 | thud@knocked ; heartbeat@away ; tick@sat
Two eyes came up. ^Way too big for a raccoon. | nrue(*DR(ey="#ffd84a", sand=2)) | | at 0,0.45,0 3.0 | sting@eyes ; heartbeat@Way
"Nobody ever ^stays," it said. | nrue(*DR(ey="#ffd84a", sand=1)) | | at 0,0.4,-0.1 2.3 | heartbeat@stays

So now, I go every night. We play ^cards. He cheats. | nrue() | moi happy laugh | up | chime@night ; tick@cards ; boing@cheats
But last night, he didn't ^laugh. He kept looking down. | nrue(*DR(ey="#ffd84a")) | | at 0,0.4,-0.1 2.6 | heartbeat@laugh ; heartbeat@down
"The sandwiches aren't for ^me," he said. | nrue(*DR(ey="#ffd84a")) | | at 0,0.4,-0.1 2.0 | heartbeat ; sting@me
"They're for what's ^under me." | nrue(*DR(ey="#ff3a2a")) | | at 0,0.38,-0.1 1.7 | thud ; shake ; sting@under
Subscribe for ^part two! | nrue(*DR(ey="#ff3a2a")) | moi@.62,0.6 scared r180 | at 0.08,0.75,0.1 5.0 | "PART 2?" ; thud ; shake
''', "Here, somebody has to feed the drain 🥪 (Part 1)")
