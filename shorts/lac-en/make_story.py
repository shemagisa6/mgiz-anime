import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e8b890", "shirt": "#4a9ae8", "shirt_detail": "star", "shirt2": "#ffffff", "pants": "#5a4a3a", "shoes": "#e8c23a", "hair": {"style": "short", "color": "#c89a4a"}}, ("#c89a4a", "long", "#c85a7a"),
     ben={"skin": "#e8b890", "shirt": "#e8583a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#4a6a3a", "shoes": "#ffffff", "hair": {"style": "messy", "color": "#d8aa5a"}, "kid": True, "scale": .7, "fscale": .8, "freckles": True},
     ben2={"skin": "#f0c8a4", "shirt": "#ffffff", "shirt_detail": "tie", "shirt2": "#2a3a6a", "pants": "#2a3a6a", "shoes": "#14141c", "hair": {"style": "sidepart", "color": "#d8aa5a"}, "kid": True, "scale": .7, "fscale": .8})
LAK = lambda *p, **k: champ(P("water", 0, -7.5, w=40, d=11, y=0.12, color="#1a7a9a"), *p, **k); NLAK = lambda *p, **k: LAK(*p, night=True, **k)
LOOKS = {"LAK": "MORNING", "NLAK": "NIGHT"}; ZS = {"LAK": 0.0, "NLAK": 0.0}
go('''
In this town, the lake fixes ^everything. | LAK() | | at 0,1.6,-4 6 | hook "THROW IT IN" ; magic ; sting@everything
You throw in something broken. You wait until ^morning. And it gives it back. | LAK() | papa happy give | full | thud@broken ; chime@morning ; ding@back
My dad threw in his old radio. It came back brand ^new. | LAK(B(0, -0.6, 0.9, 0.55, 0.4, 0, "#c8433a"), B(-0.22, -0.38, 0.3, 0.3, 0.04, 0.12, "#2a2a34"), glow(0.2, -0.38, 0.3, 0.14, 0.04, 0.25, "#ffe08a", .8), B(0.3, -0.6, 0.04, 0.6, 0.04, 0.55, "#c0c6d0", rz=-16)) | | at 0,0.6,-0.6 3.2 | thud@radio ; ding@new
Lucy threw in her math ^test. She got it back with an A. | LAK() | lea proud hold | up | boing@test ; ding@back
The baker threw in his bread. It came back as a ^cake. | LAK(*cake(0, -0.3, 0, 1.3, 5)) | boulanger@0,-1.2 amazed | full | thud@bread ; confetti@cake
There's only one ^rule. Nothing that breathes. | LAK() | maire worried point_up * | up | thud@rule ; sting@breathes
Somebody threw in a goldfish, ^once. Nobody talks about the goldfish. | LAK() | papi scared headshake | cl | pop@goldfish ; heartbeat@Nobody

I've got a little brother. ^Ben. He's six. | rue() | ben laugh jump | full | chime@Ben ; boing@six
He bites. He screams. He put a ^sandwich in my piano. | KI() | ben evil | cl | boing@bites ; shake@screams ; thud@sandwich
On Sunday, we were on the dock. He was making me ^crazy. | LAK(B(0, 0, 2.4, 0.16, 3.0, 0, "#a8784a")) | moi@-.45 angry ; ben@.4 laugh | two | tick@Sunday ; boing@crazy
I didn't push him. I ^didn't. I just didn't catch him. | LAK() | moi scared | cl | heartbeat@push ; sting@catch
Splash. And then the water was ^flat. | LAK() | | at 0,1.0,-4 4 | thud@Splash ; bubbles ; heartbeat@flat
I waited on the dock, all ^night. | NLAK(B(0, 0, 2.4, 0.16, 3.0, 0, "#a8784a")) | moi@0,0 y.16 cry sit | full | heartbeat ; heartbeat@night
And in the morning, he was ^there. | LAK() | ben2 smile | full | chime@morning ; sting@there
He was dry. His hair was combed. "Good ^morning, brother," he said. | LAK() | ben2 smile * | cl | tick@dry ; boing@combed ; sting@morning
My mom loves it. He makes his bed. He says ^please. | KI() | maman@.45 love ; ben2@-.45 smile | two | hearts@loves ; ding@please
But last night, I went back to the lake. And somebody was screaming, down there, under the ^water. | NLAK() | moi shocked | up | heartbeat@lake ; heartbeat@screaming ; sting@water
And I know that ^scream. | NLAK() | moi cry | cl .85 | heartbeat ; shake@scream
Subscribe for ^part two! | KIN() | ben2 smile | cl .8 | "PART 2?" ; thud ; sting
''', "Here, the lake fixes everything 🌊 (Part 1)")
