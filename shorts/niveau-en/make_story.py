import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#8a5a38", "shirt": "#3ab0e0", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#3a3a5a", "shoes": "#ff7a3a", "hair": {"style": "twists", "color": "#1a100a"}}, ("#1a100a", "long", "#e07a5a"),
     ruth={"skin": "#f2d0b0", "shirt": "#8ab08a", "shirt_detail": "open", "shirt2": "#f8f4e8", "pants": "#6a6a7a", "hair": {"style": "bun", "color": "#dcdce4"}, "glasses": True},
     gym={"skin": "#c68a5a", "shirt": "#e84a3a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#2a2a3a", "hair": {"style": "fade", "color": "#1a1210"}, "beard": "#1a1210"},
     petit={"skin": "#f0c8a0", "shirt": "#f0b030", "pants": "#4a6ab0", "hair": {"style": "short", "color": "#8a4a1a"}, "kid": True})
LV = lambda n, x=0, z=0.0, y=1.98, c=JA, w=0.95: [TXT(f"LVL {n}", x, z, y, w, 0.27, c)]
DOG = lambda x, z=0.3: cat(x, z, 0, 1.0, "#e8d0a0", "#ffffff")
go('''
In this town, everybody has a ^level over their head. | rue(*LV(2)) | moi amazed | up | hook "WHAT LEVEL ARE YOU?" ; ding ; chime@level
I'm level ^two. My dog's level forty. | rue(*LV(2, -0.4), *DOG(0.42), *LV(40, 0.42, 0.3, 1.15, VE)) | moi@-.4,0 embarrassed | at 0,1.2,0 4.5 | tick@two ; ding@dog's ; boing@forty
Nobody knows how you go ^up. It just goes ding. | rue(*LV(3, c=VE)) | moi surprised | cl | tick@knows ; ding@ding
The mayor's been level nine for thirty ^years. | place(*LV(9, 0, 0, 2.95)) | maire proud hands_hips | at 0,1.95,0 4.4 | tick@mayor's ; boing@thirty
The gym teacher's level twelve. He tells ^everybody. | ECO(*LV(12, 0, -2.6, 2.3)) | gym smug * | at 0,1.55,-2.6 3.9 | thud@twelve ; boing@everybody

And then there's Miss ^Ruth. | rue(*LV(999, 0, 0, 2.74, "#ff8af0", 1.15)) | ruth smile | at 0,1.75,0 4.2 | magic ; chime@Ruth
Level nine hundred and ninety-^nine. | = | ruth smile wave | at 0,1.95,0 3.1 | sting@nine ; sparkles@ninety-nine
The mayor asked her how she did it. "Did ^what?" she said. | place(*LV(9, -0.5, 0, 2.95), *LV(999, 0.55, 0, 2.74, "#ff8af0", 1.1)) | maire@-.5 angry * ; ruth@.55 confused | at 0,1.8,0 5.0 | tick@mayor ; boing@what
So I followed her for a whole ^day. I wanted her secret. | rue(P("tree", 0.75, 0.1)) | moi@-.1,-0.6 smug tiptoe | up | tick@followed ; tick@secret
She picked up a bottle. She fixed a ^nest. | rue(P("tree", 0.9, -0.5), B(0.35, 0.25, 0.4, 0.12, 0.3, 1.15, "#8a5a2e")) | ruth@-.1 happy hold | up | pop@bottle ; tick@nest
She let a little boy win at ^checkers. | place(P("table", 0, 0.2, w=1.0, d=0.5)) | ruth@-.5,-.4 wink ; petit@.5,-.4 happy cheer | two 1.2 | boing@win ; ding@checkers
And her number didn't ^move. | rue(*LV(999, 0, 0, 2.74, "#ff8af0", 1.15)) | ruth smile | at 0,1.95,0 3.1 | tick@move
"It doesn't count," she said, "if somebody's ^watching." | = | ruth wink * | at 0,1.95,0 2.9 | heartbeat@count ; sting@watching

On Monday, I picked up all the trash in the park. I held every door. I made sure everybody ^saw. | champ(*LV(2)) | moi proud cheer | up | tick@trash ; boing@saw
^Nothing. | champ(*LV(2)) | moi bored | cl | thud
On Tuesday, I fixed my sister's ^bike. I didn't tell anyone. | nrue(*LV(2)) | moi smile tiptoe | up | tick@bike ; tick@anyone
Ding. Level ^three! | nrue(*LV(3, c=VE)) | moi amazed cheer | up | ding@Ding ; confetti ; chime@three
Oh, no. I just told ^you. | nrue(*LV(2, c=RO)) | moi shocked | cl | sting@told ; thud@you
Subscribe. And tell me: what ^level are you? | rue(*LV("?", -0.45), *LV(999, 0.5, 0, 2.74, "#ff8af0", 1.1)) | moi@-.45 happy wave ; ruth@.5 happy | at 0,1.6,0 5.0 | ding@level
''', "Here, everyone has a level over their head 🎮")
