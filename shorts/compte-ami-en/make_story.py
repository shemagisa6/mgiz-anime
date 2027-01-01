import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#8a5a38", "shirt": "#f0b030", "shirt_detail": "hoodie", "pants": "#3a4a7a", "shoes": "#ffffff", "hair": {"style": "short", "color": "#1a100a"}}, ("#1a100a", "long", "#8a5ac8"),
     ben={"skin": "#f2c79b", "shirt": "#4a8ae0", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#6a5a4a", "shoes": "#e84a4a", "hair": {"style": "messy", "color": "#c8702a"}, "kid": True, "freckles": True})
def CD(t, x=0, z=0.0, y=2.1, c="#6af0ff", w=1.2, s=1.0):   # the countdown above two friends
    return [B(x, z - 0.03, w * s + 0.08, 0.42 * s + 0.08, 0.05, y - 0.04, "#3a4254"), B(x, z, w * s, 0.42 * s, 0.05, y, "#0c1420"), TXT(t, x, z + 0.035, y + 0.21 * s, (w - 0.2) * s, 0.26 * s, c)]
go('''
In this town, every friendship has a ^countdown. | rue(*CD("212 DAYS")) | moi@-.45 happy ; ben@.45 happy | at 0,1.45,0 4.0 | hook "UNTIL IT ENDS" ; tick@friendship ; sting@countdown
You shake hands, and it ^starts. Days, hours, minutes. | rue(*CD("211 DAYS")) | moi@-.45 smile reach ; ben@.45 smile reach | two | ding@starts ; tick@Days ; tick@hours ; tick@minutes
When it hits zero, you're not friends ^anymore. Nobody knows why. | rue(*CD("0", c="#ff5a4a")) | lea sad | at 0,1.5,0 3.6 | thud@zero ; heartbeat@anymore
My sister had one that lasted eleven ^minutes. | rue(*CD("11 MIN", c="#ffb04a")) | lea angry cross_arms | at 0,1.5,0 3.6 | boing@minutes
The mayor's never goes over ^four. | place(*CD("3:59", y=2.98, c="#ffb04a")) | maire sad | at 0,1.95,0 4.6 | tick ; boing@four

Then I met ^Ben. | champ() | ben smile wave | full | chime
We shook hands. It said two hundred and twelve ^days. | champ(*CD("212 DAYS")) | moi@-.45 amazed ; ben@.45 happy | at 0,1.45,0 4.0 | ding@hands ; magic@days
That's ^huge. So we did everything. | champ() | moi@-.45 happy jump ; ben@.45 happy jump | two | chime@huge ; confetti
We built a fort. We ate a whole ^cake. We named a worm. | champ(B(0, 1.15, 0.06, 0.05, 0.3, 0.0, "#e08a8a"), B(0, 1.32, 0.06, 0.1, 0.06, 0.0, "#e08a8a")) | moi@-.45 proud ; ben@.45 laugh | two 1.1 | tick@fort ; pop@cake ; boing@worm
He didn't have anybody else. He lived at the ^home. The one with all the beds. | NOIR(P("bed", -0.9, -3.0, color="#5a6a8a"), P("bed", 0.9, -3.0, color="#5a6a8a")) | ben@0,-1.9 sad | full 1.15 | heartbeat@else ; heartbeat@beds

Fifty days. ^Ten. One. | CL(*CD("1 DAY", 0, -1.0, 1.2, "#ff5a4a", 1.2, 1.0)) | | at 0,1.4,-1 3.3 | tick@Fifty ; tick@Ten ; heartbeat@One
"I don't want to stop," said ^Ben. | nrue() | ben cry * | cl | heartbeat@stop
"Me ^neither," I said. | nrue() | moi cry * | cl | heartbeat
We sat on my porch, and we ^watched it. Three. Two. One. | nrue(*CD("0:03", c="#ff5a4a")) | moi@-.45 scared ; ben@.45 scared | at 0,1.45,0 4.0 | tick@Three ; tick@Two ; tick@One
^Zero. | nrue(*CD("0:00", c="#ff5a4a")) | moi@-.45 cry ; ben@.45 cry | at 0,1.6,0 3.6 | thud ; heartbeat
And the door opened. My mom was holding some ^papers. She was crying. | nrue() | maman love hold | up | creak@opened ; tick@papers ; heartbeat@crying
"They said ^yes," she said. | nrue() | maman happy * | cl 1.1 | chime@yes
It was right. We're not ^friends anymore. | nrue(*CD("BROTHERS", c="#ffe060")) | moi@-.42 happy hug ; ben@.42 happy hug | at 0,1.45,0 4.0 | magic@right ; sparkles ; chime@friends
Subscribe. And tell me: who'd ^break your countdown? | nrue(*CD("FOREVER", c="#ffe060")) | moi@-.45 happy wave ; ben@.45 happy wave | at 0,1.45,0 4.0 | "WHO?"@who'd ; ding@break
''', "Here, every friendship has a countdown ⏳")
