import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f4d0b0", "shirt": "#ff7a4a", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#2a7ac8", "shoes": "#f4d0b0", "hair": {"style": "spiky", "color": "#c86a2a"}}, ("#c86a2a", "bun", "#4a9a8a"),
     coach={"skin": "#8a5a3a", "shirt": "#e8e8f0", "shirt_detail": "collar", "shirt2": "#c83a3a", "pants": "#c83a3a", "hair": {"style": "short", "color": "#1a1210"}, "hat": {"type": "cap", "color": "#c83a3a"}, "mustache": True})
POOL = lambda *p, **k: dict(type="room", style="hall", furnish=False, window_x=30, wall="#a8d8e8", wall_texture="plaster", floor="#e8ecf0", pieces=[B(0, -1.4, 7, 0.06, 3.0, 0.02, "#1a5ab0"), B(0, -1.4, 3.4, 0.02, 1.6, 0.09, "#103a80"), B(0, -1.4, 1.4, 0.02, 0.7, 0.12, "#061a40"), B(0, 0.2, 7, 0.14, 0.22, 0, "#f8f8f8"), B(0, -3.0, 7, 0.14, 0.22, 0, "#f8f8f8"), *p], **k)
SEA = lambda *p: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#0c2a5a", wall_texture="plaster", floor="#06142e", pieces=list(p))
LOOKS = {"POOL": "DAY_SUN", "SEA": "INDOOR_COOL"}
ZS = {"POOL": -3.6, "SEA": -2.0}
go('''
In this town, nobody's ever touched the ^bottom of the pool. | POOL() | | at 0,0.5,-1.6 4.4 | hook "HOW DEEP?" ; bubbles ; sting@bottom
It's just the ^school pool. It says two meters on the side. | POOL(B(0, -0.05, 1.7, 0.5, 0.04, 0.1, "#ffffff"), TXT("2 m", 0, -0.02, 0.35, 1.0, 0.36, "#c83a3a")) | | at 0,0.5,-0.4 3.0 | tick@school ; ding@two
Nobody knows who ^dug it. It was here before the school. | POOL() | | at 0,0.5,-1.6 3.8 | bubbles ; heartbeat@dug ; sting@before
We dropped a rope in, ^once. We ran out of rope. | POOL() | coach confused * hold | up | thud@rope ; boing@ran
We dropped a rock. We never heard it ^land. | POOL() | coach worried look_around | cl | tick@rock ; heartbeat ; heartbeat@land
So there's one ^rule. If you drop something, you leave it. | POOL() | coach determined * point_up | up | thud@rule ; sting@leave
My cousin dropped his ^sandwich. He was sad. He left it. | POOL() | lea sad | up | pop@sandwich ; boing@sad
There's a whole ^car down there. We don't talk about the car. | POOL() | coach embarrassed | cl | thud@car ; boing@talk

On Monday, I dropped my ^goggles. | POOL() | moi shocked | up | pop@goggles ; bubbles@goggles
They were my brother's. He's going to be so ^mad. | POOL() | moi worried facepalm | up | heartbeat ; boing@mad
I watched them sink. Down, and down, until they were a tiny red ^dot. | SEA(glow(0, -1.0, 0.16, 0.08, 0.05, 1.3, "#ff4a3a", 1.0)) | | at 0,1.3,-1 2.8 | bubbles ; heartbeat@sink ; tick@dot
Then the dot ^stopped. | SEA(glow(0, -1.0, 0.16, 0.08, 0.05, 1.3, "#ff4a3a", 1.0)) | | at 0,1.3,-1 1.8 | sting@stopped
And it started coming back ^up. | SEA(glow(0, -1.0, 0.44, 0.2, 0.05, 1.3, "#ff4a3a", 1.0)) | | at 0,1.3,-1 1.8 | bubbles@back ; heartbeat ; heartbeat@up
A hand came out of the water. It was holding my ^goggles. | POOL(B(0, -1.0, 0.24, 0.85, 0.24, 0.1, "#8ac0c8"), B(0, -1.0, 0.32, 0.3, 0.3, 0.92, "#8ac0c8"), B(0, -0.82, 0.62, 0.2, 0.08, 1.1, "#e83a3a")) | | at 0,0.9,-1 2.8 | thud@hand ; sting@goggles ; shake@hand
I took them. I didn't know what else to ^do. | POOL() | moi scared reach | cl | heartbeat ; tick@do
"Thank you," I ^said. | POOL() | moi scared * | cl .9 | heartbeat ; boing@said
And from very far down, somebody shouted, "You're ^welcome!" | SEA(*eyes(0, -1.4, 1.3, "#ffe070", 1.0)) | | at 0,1.3,-1.4 2.4 | bubbles ; sting@welcome
"And tell the coach we've finished his ^sandwich!" | SEA(*eyes(-0.32, -1.4, 1.6, "#ffe070", .8), *eyes(0.16, -1.2, 1.25, "#8affc0", .9), *eyes(-0.2, -1.6, 0.95, "#ff9a6a", .7)) | | at 0,1.2,-1.4 2.7 | sting@coach ; boing@sandwich
Subscribe for ^part two! | POOL() | moi shocked | cl | "PART 2?" ; bubbles ; thud
''', "Here, nobody has touched the bottom of the pool 🏊 (Part 1)")
