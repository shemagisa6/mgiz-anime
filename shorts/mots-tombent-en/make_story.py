import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#3ab08a", "shirt_detail": "stripes", "shirt2": "#f4f4e8", "pants": "#3a3a5a", "shoes": "#f0b030", "hair": {"style": "spiky", "color": "#5a3418"}}, ("#8a4a24", "long", "#d8608a"))
CO = ["#ffe060", "#8ad0ff", "#ff9ab8", "#a8f0a0"]
def w(t, x, z, y=0.0, i=0, s=1.0): L_ = (0.13 * len(t) + 0.12) * s; return [B(x, z, L_, 0.26 * s, 0.08, y, "#2a2a3a"), TXT(t, x, z + 0.06, y + 0.13 * s, L_ - 0.06, 0.2 * s, CO[i % 4])]
def pile(*ws, z=-1.0): return sum([w(t, -0.45 + 0.45 * (i % 3), z - 0.3 * (i // 3), 0.27 * (i // 3), i) for i, t in enumerate(ws)], [])
go('''
In this town, your words fall on the ^floor when you talk. | rue(*w("HELLO", 0.0, 0.75, 0.55, 0), *w("HI", -0.55, 0.6, 0, 1), *w("SO", 0.5, 0.6, 0, 2)) | moi@0,0 happy * | full | hook "PICK UP YOUR WORDS" ; thud@floor
Little words. Funny words. ^Big words. | rue(*w("WATERMELON", 0, 0.7, 0, 3, 1.15), *w("ME", 0.4, 0.5, 0.4, 1)) | moi@0,0 laugh | full | tick@Little ; thud@Big ; shake@Big
And every night, you have to sweep them ^up. | LIT(*pile("NO", "YES", "WHY", "SO", "BED", "OK")) | maman@0,-1.9 bored sweep | full | tick ; pop@up

My teacher talks so much, we need a ^shovel. | ECO(*sum([w(["MATH", "AND", "SO", "THEN", "ALSO", "PAGE 9"][i % 6], -0.8 + 0.4 * (i % 5), -1.7 + 0.12 * (i % 3), 0.27 * (i // 5), i) for i in range(20)], [])) | prof@0,-2.6 happy * | full 1.05 | thud@much ; boing@shovel
My little sister just learned to talk. There's a ^NO on every step. | LIT(*w("NO", -0.5, -1.0, 0, 0), *w("NO", 0.1, -0.9, 0, 2), *w("NO", 0.5, -1.3, 0, 1)) | moi@0,-1.9 laugh | full | thud ; boing@NO
And after a big fight, you can't even open the ^door. | LIT(*pile("NO", "YES", "WHY", "SO", "BED", "OK")) | papa@0,-1.9 worried | full | thud@fight ; creak@door
Whispers are tiny. You find them in your ^socks. | LIT(*w("PSST", 0.1, -1.0, 0.0, 1, 0.7), *w("SHH", -0.4, -1.1, 0.0, 2, 0.6)) | moi@0,-1.7 surprised bow | full | tick@tiny ; boing@socks
But be careful. If you throw a word in the trash, it's like you ^never said it. | rue(P("bucket", 0.55, 0.3)) | maire@0,0 smug sweep | full | thud@trash ; heartbeat@never

New words are ^warm. Old words are cold. That's how you know when somebody said them. | CL(*w("LOVE", 0, -1.0, 1.05, 2, 2.2)) | | at 0,1.3,-1.0 2.6 | magic@warm ; tick@cold
Last night, everybody was asleep. I was looking for my ^shoes. | LIT() | moi@0,-1.6 confused look_around | up | tick
Under my parents' bed, I found a ^box. | NOIR(P("bed", 0, -3.0), B(0.25, -1.5, 0.6, 0.36, 0.45, 0, "#a87a4a")) | moi@-.35,-1.7 r30 surprised bow | at 0,0.95,-1.6 4.0 | creak@bed ; sting@box
It was full of words. My mom's ^words. | LIT(B(0, -1.3, 0.7, 0.4, 0.5, 0.75, "#a87a4a"), *w("OUR", 0.05, -1.25, 1.12, 2, 0.9)) | moi@0,-1.8 worried | up | heartbeat ; tick@mom's
There were only ^five. | CL(*w("SON", -0.3, -1.0, 2.0, 0, 1.2), *w("ISN'T", 0.2, -1.0, 1.6, 1, 1.2), *w("OUR", -0.32, -1.0, 1.2, 2, 1.2), *w("HE", 0.38, -1.0, 1.15, 3, 1.2), *w("REAL", 0.0, -1.0, 0.45, 0, 1.2)) | | at 0,1.3,-1.0 3.3 | tick ; heartbeat@five
I put them in ^order. | LIT(*w("HE", -0.5, -1.0, 0, 3), *w("ISN'T", 0.1, -0.9, 0, 1)) | moi@0,-1.7 scared bow | full | tick ; tick@order
HE. ISN'T. OUR. REAL. ^SON. | CL(*w("HE", 0, -1.0, 2.35, 3, 1.3), *w("ISN'T", 0, -1.0, 1.98, 1, 1.3), *w("OUR", 0, -1.0, 1.61, 2, 1.3), *w("REAL", 0, -1.0, 1.24, 0, 1.3), *w("SON", 0, -1.0, 0.45, 2, 1.5)) | | at 0,1.45,-1.0 3.4 | thud ; thud@ISN'T ; thud@OUR ; thud@REAL ; sting@SON ; shake@SON

I told myself: it's old. It's from before. It's about somebody ^else. | LIT() | moi sad | cl | heartbeat ; heartbeat@before
Then I touched the last ^one. | CL(*w("SON", 0, -1.0, 1.05, 0, 2.4)) | | at 0,1.3,-1.0 2.3 | heartbeat
It was still ^warm. | LIT() | moi shocked | extreme | sting ; heartbeat@warm
Subscribe for ^part two! | NOIR(P("door", 0, -4.2, open=0.3, glow="#ffd080")) | maman@0.1,-3.4 worried | at 0,1.4,-3.6 3.6 | "PART 2?" ; creak
''', "Here, your words fall on the floor when you talk 💬 (Part 1)")
