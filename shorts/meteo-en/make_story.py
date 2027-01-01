import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#f0a0c0", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#5a6ac8", "shoes": "#ffe060", "hair": {"style": "pigtails", "color": "#5a3820"}}, ("#5a3820", "ponytail", "#4a8a5a"),
     omar={"skin": "#a86a40", "shirt": "#3a4254", "shirt_detail": "hoodie", "pants": "#2a2a34", "shoes": "#8a8a92", "hair": {"style": "curly", "color": "#14100c"}, "kid": True})
def NU(k="sun", x=0, z=0.0, y=2.05, s=1.0):   # one weather above one head
    c = {"sun": "#ffffff", "cloud": "#d8dee8", "storm": "#4a5064", "fog": "#b8c0c8", "small": "#aab4c4"}[k]
    if k == "sun": return [glow(x, z, 0.34 * s, 0.34 * s, 0.2, y, "#ffd23a", 0.5)] + [glow(x + dx * s, z, w * s, h * s, 0.08, y + dy * s, "#ffb02a", 0.4) for dx, dy, w, h in ((-0.3, 0.14, 0.14, 0.06), (0.3, 0.14, 0.14, 0.06), (0, 0.42, 0.06, 0.14), (-0.24, 0.38, 0.08, 0.08), (0.24, 0.38, 0.08, 0.08))]
    o = [B(x, z, 0.86 * s, 0.22 * s, 0.4 * s, y, c), B(x - 0.14 * s, z, 0.42 * s, 0.2 * s, 0.36 * s, y + 0.2 * s, c), B(x + 0.2 * s, z, 0.32 * s, 0.13 * s, 0.34 * s, y + 0.2 * s, c)]
    if k == "storm": o += [glow(x + 0.3 * s, z + 0.22 * s, 0.07 * s, 0.2 * s, 0.03, y - 0.16 * s, "#ffe060", 1.0), glow(x + 0.24 * s, z + 0.22 * s, 0.07 * s, 0.18 * s, 0.03, y - 0.32 * s, "#ffe060", 1.0)] + [B(x + (-0.34 + 0.13 * i) * s, z + 0.16 * s, 0.025, 0.13 * s, 0.025, y - (0.16 + 0.12 * (i % 2)) * s, "#7ab8ff") for i in range(5)]
    return o
go('''
In this town, everybody has their own ^weather. | rue(*NU("sun")) | moi happy wave | at 0,1.5,0 3.5 | hook "WHAT'S YOURS?" ; chime@weather
Right over your head. You can't ^hide it. | rue(*NU("cloud")) | lea bored | at 0,1.5,0 3.5 | tick@head ; boing@hide
My mom gets ^fog before her coffee. | KIN(*NU("fog", 0, -2.45, 1.62, 1.1), *NU("fog", 0, -2.8, 2.2, 1.0)) | maman sleepy | at 0,1.6,-2.8 4.2 | tick@fog ; boing@coffee
My dad's been sunny since ^1998. It's kind of annoying. | rue(*NU("sun", y=2.5, s=1.3)) | papa happy hands_hips | at 0,1.8,0 4.2 | ding@1998 ; boing@annoying
The mayor carries a fake ^sun. On a stick. | place(B(0.42, 0.1, 0.05, 1.6, 0.05, 1.0, "#8a5a34"), B(0.42, 0.1, 0.5, 0.5, 0.05, 2.5, "#ffe060"), *NU("storm", -0.2, 0, 3.05, 1.0)) | maire@-.1 embarrassed | at 0,2.0,0 5.0 | ding@sun ; boing@stick

Then Omar came to our ^school. | ECO(*NU("storm", 0, -2.6, 2.05)) | omar sad | at 0,1.5,-2.6 3.6 | thud@Omar ; shake@school
He had a real ^storm. Thunder and everything. | ECO(*NU("storm", 0, -2.6, 2.05, 1.15)) | omar sad | at 0,1.7,-2.6 3.0 | thud@storm ; flash@Thunder ; shake@Thunder
His homework was always ^wet. Nobody sat next to him. | ECO() | omar embarrassed | cl | tick@wet ; heartbeat@him
"Don't get too ^close," they said. "You'll catch it." | ECO() | lea worried * | up | heartbeat@close ; sting@catch
So I got an ^umbrella. | rue() | moi determined | up | ding@umbrella
I sat down. Right ^under it. | champ(*NU("storm", 0.45, 0, 2.05)) | moi@-.45 smile ; omar@.45 surprised | at 0,1.4,0 4.0 | tick@down ; thud@under
I got ^soaked. | champ(*NU("storm", 0, 0, 2.05, 1.5)) | moi laugh | at 0,1.5,0 3.6 | boing@soaked ; pop@soaked
He didn't say anything for a ^week. And then he said: "You're weird." | champ() | omar confused * | cl | tick@week ; boing@weird
And it stopped ^thundering. | champ(*NU("small", 0, 0, 2.05)) | omar smile | at 0,1.5,0 3.5 | chime@stopped ; magic@thundering

It's not gone. Some days, it's still ^bad. | rue(*NU("storm")) | omar sad | at 0,1.5,0 3.5 | heartbeat@gone ; thud@bad
But yesterday, mine was the bad one. I had a ^storm all my own. | rue(*NU("storm")) | moi cry | at 0,1.5,0 3.5 | thud@yesterday ; shake@storm
And somebody sat ^down. He had my umbrella. | champ(*NU("storm", -0.45, 0, 2.05), *NU("sun", 0.5, 0, 2.05, 0.8)) | moi@-.45 surprised ; omar@.45 smile | at 0,1.4,0 4.0 | tick@down ; chime@umbrella ; hearts
Subscribe. And tell me: what's over ^your head today? | champ(*NU("small", -0.45, 0, 2.05, 0.9), *NU("sun", 0.45, 0, 2.05, 0.8)) | moi@-.45 happy wave ; omar@.45 happy wave | at 0,1.4,0 4.0 | "TODAY?"@over ; chime
''', "Here, everyone has their own weather ⛈️")
