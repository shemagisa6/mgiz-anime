import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f7dcc0", "shirt": "#4a9ae8", "shirt_detail": "stripes", "shirt2": "#ffe070", "pants": "#7a5a3a", "shoes": "#d83a3a", "hair": {"style": "pigtails", "color": "#2a1a12"}, "glasses": True}, ("#2a1a12", "curly", "#5ab07a"))
FACE = lambda x, z, y, s=1.0, sad=False: [B(x - 0.12 * s, z, 0.06 * s, 0.09 * s, 0.02, y, "#17171c"), B(x + 0.12 * s, z, 0.06 * s, 0.09 * s, 0.02, y, "#17171c"), B(x, z, 0.12 * s, 0.03 * s, 0.02, y - 0.1 * s, "#17171c")] + ([B(x - 0.07 * s, z, 0.04 * s, 0.03 * s, 0.02, y - 0.12 * s, "#17171c"), B(x + 0.07 * s, z, 0.04 * s, 0.03 * s, 0.02, y - 0.12 * s, "#17171c")] if sad else [B(x - 0.07 * s, z, 0.04 * s, 0.03 * s, 0.02, y - 0.08 * s, "#17171c"), B(x + 0.07 * s, z, 0.04 * s, 0.03 * s, 0.02, y - 0.08 * s, "#17171c")])
MUG = lambda x=0, z=-1.0, y=0.9, s=1.0, sad=False: [B(x, z, 0.5 * s, 0.6 * s, 0.4 * s, y, "#f4f4f0"), B(x + 0.33 * s, z, 0.12 * s, 0.34 * s, 0.12 * s, y + 0.12 * s, "#e8e8e0"), B(x, z, 0.52 * s, 0.1 * s, 0.42 * s, y + 0.1 * s, "#e85a4a"), *FACE(x, z + 0.215 * s, y + 0.4 * s, s, sad)]
FRI = lambda x=0, z=-3.6: [B(x, z, 1.2, 2.5, 0.8, 0, "#dfe6ec"), B(x, z + 0.41, 1.2, 0.04, 0.03, 1.5, "#a8b0b8"), B(x - 0.45, z + 0.45, 0.06, 0.4, 0.06, 1.65, "#8a9098"), *FACE(x, z + 0.43, 2.05, 1.6)]
SHOE = lambda x, z, y, sad=True: [B(x, z, 0.36, 0.2, 0.7, y, "#d83a3a"), B(x, z - 0.2, 0.36, 0.3, 0.3, y + 0.1, "#d83a3a"), B(x, z, 0.38, 0.06, 0.74, y - 0.03, "#ffffff"), *FACE(x, z + 0.36, y + 0.13, 0.8, sad)]
go('''
In this town, your ^things can talk. | KI(*MUG(0, -1.75, 0.94, 0.9)) | moi@0,-2.8 smile | at 0,1.3,-2.0 3.2 | hook "THEY TALK" ; pop ; chime@things
Your mug says good ^morning. | CL(*MUG(0, -1.0, 0.95, 1.2)) | | at 0,1.25,-1 2.2 | chime@morning
Your fridge knows what you did last ^night. | KI(*FRI()) | | at 0,1.6,-3.4 3.8 | tick ; boing@night
And your left shoe hates your right ^shoe. | CL(*SHOE(-0.25, -1.0, 0.95), *SHOE(0.25, -1.0, 0.95)) | | at 0,1.1,-0.8 2.3 | boing@hates ; boing@shoe
My toothbrush sings. It's really ^bad. We don't tell it. | KI() | moi embarrassed | up | chime@sings ; boing@bad
It's nice. It's never quiet. You're never really ^alone. | KI() | moi happy | up | chime ; hearts@alone

There's just one thing they ^don't do. | KI() | maman worried * | up | heartbeat@don't
They don't talk about the people who lived here ^before. | KI() | maman worried * | cl .95 | heartbeat ; sting@before
"Who had this room before me?" I asked my ^bed. | LIT() | moi@0,-2.4 y.42 confused sit * | up | tick@bed
"^Nobody," said my bed. Way too fast. | LIT(*FACE(0, -1.42, 0.35, 1.8)) | | at 0,0.7,-1.8 2.8 | boing@Nobody ; heartbeat@fast
I asked the closet. The closet closed its ^door. | LIT() | moi confused | up | thud@closed ; creak@door
I asked the rug. It just pretended to be a ^rug. | LIT() | moi bored | cl | tick ; boing@rug
I asked my night light. It started to ^shake. | LIT(glow(0, -1.5, 0.3, 0.42, 0.3, 0.8, "#ffd080", 1.2), *FACE(0, -1.33, 1.05, 0.9, True), B(0, -1.5, 0.4, 0.8, 0.4, 0, "#6a4a30")) | | at 0,1.0,-1.5 2.2 | tick ; heartbeat@shake ; sting
"Please," it said. "Don't make me ^say it." | LIT(glow(0, -1.5, 0.3, 0.42, 0.3, 0.8, "#ffd080", 1.2), *FACE(0, -1.33, 1.05, 0.9, True), B(0, -1.5, 0.4, 0.8, 0.4, 0, "#6a4a30")) | | at 0,1.05,-1.5 1.5 | heartbeat ; sting@say
So I waited for everybody to be asleep. And I went to see the ^mirror. | NOIR(B(0, -4.0, 1.2, 2.2, 0.1, 0.4, "#c8a050"), B(0, -3.93, 1.0, 2.0, 0.04, 0.5, "#8aa0b8")) | moi@0,-2.4 r180 worried tiptoe | full | tick ; heartbeat@mirror
Mirrors can't ^lie. It's their whole thing. | NOIR(B(0, -4.0, 1.2, 2.2, 0.1, 0.4, "#c8a050"), B(0, -3.93, 1.0, 2.0, 0.04, 0.5, "#8aa0b8"), *FACE(0, -3.9, 1.65, 2.0)) | | at 0,1.5,-4 2.6 | ding@lie ; boing
"Who lived here ^before me?" I whispered. | NOIR() | moi@0,-2.4 worried * | cl | heartbeat@before
The mirror looked at me for a ^long time. | NOIR(B(0, -4.0, 1.2, 2.2, 0.1, 0.4, "#c8a050"), B(0, -3.93, 1.0, 2.0, 0.04, 0.5, "#8aa0b8"), *FACE(0, -3.9, 1.65, 2.0, True)) | | at 0,1.6,-4 2.0 | heartbeat ; heartbeat@long
"You did," it said. "You just keep ^forgetting." | NOIR(B(0, -4.0, 1.2, 2.2, 0.1, 0.4, "#c8a050"), B(0, -3.93, 1.0, 2.0, 0.04, 0.5, "#8aa0b8"), *FACE(0, -3.9, 1.65, 2.0, True)) | | at 0,1.6,-4 2.0 | sting@did ; thud@forgetting ; shake@forgetting
Subscribe for ^part two! | NOIR() | moi@0,-2.4 shocked | cl .85 | "PART 2?" ; thud
''', "Here, your things can talk ☕ (Part 1)")
