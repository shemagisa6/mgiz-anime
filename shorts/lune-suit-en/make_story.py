import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#b07a50", "shirt": "#5a6ae8", "shirt_detail": "star", "shirt2": "#ffd23a", "pants": "#2a3a5a", "shoes": "#ffffff", "hair": {"style": "afro", "color": "#3a2014"}}, ("#3a2014", "bun", "#e87a5a"))
def LU(x=0, z=-3.0, y=2.2, s=1.0, f="calm"):
    o = [glow(x, z, 1.5 * s, 1.5 * s, 0.4, y, "#fff4c8", 0.35), glow(x, z, 1.85 * s, 1.05 * s, 0.36, y + 0.22 * s, "#fff4c8", 0.35), B(x - 0.45 * s, z + 0.21, 0.2 * s, 0.2 * s, 0.02, y + 1.05 * s, "#e0cf98"), B(x + 0.5 * s, z + 0.21, 0.26 * s, 0.26 * s, 0.02, y + 0.2 * s, "#e0cf98")]
    fz = z + 0.23; e = 0.16 if f == "calm" else 0.24
    o += [B(x + a * s, fz, 0.13 * s, e * s, 0.03, y + 0.72 * s, "#2a2a3a") for a in (-0.27, 0.27)]
    return o + ([B(x, fz, 0.3 * s, 0.06 * s, 0.03, y + 0.45 * s, "#2a2a3a"), B(x - 0.17 * s, fz, 0.06 * s, 0.1 * s, 0.03, y + 0.48 * s, "#2a2a3a"), B(x + 0.17 * s, fz, 0.06 * s, 0.1 * s, 0.03, y + 0.48 * s, "#2a2a3a")] if f == "calm" else [B(x, fz, 0.16 * s, 0.14 * s, 0.03, y + 0.4 * s, "#2a2a3a")])
CH = lambda *p, **k: champ(*p, **k); LOOKS = {"CH": "NIGHT"}
go('''
In this town, the moon only follows one ^kid. | champ(*LU())/NIGHT | moi@0,-0.4 confused | at 0,2.1,-1.5 7 | hook "STOP FOLLOWING ME" ; magic ; sting@kid
You know how it looks like the moon's following your ^car? | nrue() | papa smile | up | tick@looks ; boing@car
It's not. It's following ^mine. | nrue() | moi bored point | up | thud@mine
It's been outside my window for ^three years. | NOIR(*LU(0, -3.2, 1.2, 0.9)) | | at 0,1.8,-3.2 5.6 | heartbeat@window ; magic@years
It comes to my ^soccer games. It blocks the goal. | champ(*LU(0, -2.0, 0.1, 1.2))/NIGHT | | at 0,1,-2 5.6 | boing@soccer ; thud@goal
The scientists came. They had a really big telescope. They said: "Yep. That's ^close." | nplace(hour=9, minute=0) | papi amazed * | up | tick@telescope ; boing@close
And I was ^tired of it. | LITH() | moi angry | cl | heartbeat@tired

So last night, I went ^outside. I was in my pajamas. | nrue() | moi angry walk | full | bell@night ; thud@outside
"^WHAT?" I yelled. "What do you want?" | champ()/NIGHT | moi angry * | cl | thud@WHAT ; shake@WHAT
And the moon came ^down. It came all the way down to my yard. | champ(*LU(0, -2.0, 0.6, 1.1, "o"))/NIGHT | | at 0,1.3,-2 5.6 | creak@down ; magic@yard
It was a lot smaller than I thought. It was ^shaking. | champ(*LU(0, -1.6, 0.5, 0.9, "o"))/NIGHT | | at 0,1.1,-1.6 3.8 | boing@smaller ; heartbeat@shaking
"Sorry," it whispered. "It's just… it's really ^dark up there." | champ(*LU(0, -1.6, 0.5, 0.9, "o"))/NIGHT | | at 0,1.2,-1.6 3 | heartbeat@Sorry ; hearts@dark
The moon's scared of the ^dark. | champ()/NIGHT | moi amazed | cl | sting@scared ; boing@dark
That's why it's got a ^light on. | champ(*LU(0, -1.6, 0.5, 0.9))/NIGHT | | at 0,1.2,-1.6 3.4 | ding@light
"Why ^me?" I said. | champ()/NIGHT | moi confused * | cl | tick@me
"You've got a night-light," said the moon. "I thought you'd ^understand." | LITH(glow(0.7, -1.9, 0.2, 0.3, 0.15, 0.3, "#ffd23a", 0.8)) | moi embarrassed | cl | chime@moon ; hearts@understand
So now I leave my window ^open. | NOIR(*LU(0, -2.6, 0.7, 0.9)) | | at 0,1.4,-2.6 4.6 | creak@window ; magic@open
We've got the same ^bedtime. | LIT(*LU(1.15, -3.2, 1.3, 0.55))/NIGHT | moi@0,-2.7 y.55 sleepy lie | bed | hearts@bedtime ; chime
Subscribe. And tell me: what are ^you scared of? | champ(*LU(0.55, -2.2, 1.9, 0.7))/NIGHT | moi@-.2 happy wave | full | "BE HONEST"@what ; magic@scared
''', "Here, the moon is following one kid 🌙")
