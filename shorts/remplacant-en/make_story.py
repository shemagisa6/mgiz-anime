import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#8a5a3a", "shirt": "#ffd23a", "shirt_detail": "star", "shirt2": "#e8433a", "pants": "#3a4a6a", "shoes": "#ffffff", "hair": {"style": "curly", "color": "#140e0a"}}, ("#140e0a", "bun", "#4aa88a"),
     sub={"skin": "#e8e0d4", "shirt": "#4a4a56", "shirt_detail": "tie", "shirt2": "#8a2a2a", "pants": "#3a3a44", "shoes": "#14141a", "hair": {"style": "short", "color": "#2a2a30"}})
PST = lambda *l, red=(): CL(B(0, -1.0, 2.0, 2.2, 0.05, 0.45, "#fff4c8"), *[TXT(t, 0, -0.96, 2.2 - 0.36 * i, 1.8, 0.27, "#c8202e" if i in red else "#22304a") for i, t in enumerate(l)])
CAST["lucas"] = {"skin": "#f4cba4", "shirt": "#4a7ab0", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#4a4a5a", "shoes": "#ffffff", "hair": {"style": "short", "color": "#e8c060"}, "kid": True}
go('''
In this town, there are three rules about the ^substitute teacher. | ECO() | sub smile | up | hook "SUBSTITUTE TODAY" ; bell ; sting@substitute
They're on the back of the classroom ^door. | PST("IF YOU HAVE", "A SUBSTITUTE:") | | at 0,1.5,-1 5 | tick@back ; tick@door
One. If they write their name on the board, you're ^fine. | PST("1. NAME ON THE", "BOARD = FINE.") | | at 0,1.5,-1 4.8 | tick@One ; ding@fine
Two. If they ^don't, sit down, and be very good. | PST("2. NO NAME?", "SIT DOWN.", "BE GOOD.") | | at 0,1.5,-1 4.8 | tick@Two ; heartbeat@good
Three. If they already know ^yours, don't answer. | PST("3. THEY KNOW", "YOUR NAME?", "DON'T ANSWER.", red=(2,)) | | at 0,1.5,-1 4.8 | tick@Three ; sting@yours
Most of the time, it's just Mister Dave. He shows us ^movies. | ECO() | papi happy wave | up | boing@Dave ; ding@movies

On Thursday, Mrs. Bell was ^sick. | ECO() | moi worried | up | bell@Thursday ; heartbeat@sick
The substitute was already there. He was looking at the ^wall. | ECO() | sub@0 r180 idle | full | heartbeat@already ; sting@wall
He didn't write ^anything. | ECO() | | at 0,1.8,-3.8 5.6 | tick@write ; heartbeat@anything
We all sat ^down. | ECO() | lucas@-.45 scared ; moi@.45 scared | two | thud@sat ; heartbeat
And he turned around. And he ^smiled. | ECO() | sub happy | cl | creak@turned ; sting@smiled
"Attendance," he said. He didn't have a ^list. | ECO() | sub smile * | cl | heartbeat@Attendance ; heartbeat@list
"^Lucas." Nobody said a thing. | ECO() | sub smile * | cl .9 | heartbeat@Lucas ; tick@thing
"^Zoe." Nobody said a thing. | ECO() | lea scared | cl | heartbeat@Zoe ; tick@thing
"^Maya." That's me. I looked at my desk. | ECO() | moi scared | cl | heartbeat@Maya ; heartbeat@desk
"Maya," he said. "Your ^shoe's untied." | ECO() | sub smile * | cl .85 | heartbeat@untied
I'm not stupid. I didn't ^look. | ECO() | moi determined | cl | tick@stupid ; ding@look
And from the back of the room, somebody said: "Oh. ^Thanks." | ECO() | moi shocked | cl .9 | heartbeat@back ; sting@Thanks
It was the new kid. Nobody'd told him the ^rules. | ECO() | lucas@0 shocked | up | thud@new ; heartbeat@rules
The substitute closed his ^book. "Good," he said. "One's enough." | ECO()/DARK | sub happy * | cl .85 | thud@book ; sting@enough ; shake
Subscribe for ^part two! | ECO(*eyes(0, -3.4, 2.0, "#ff4030", 1.4))/DARK | | at 0,1.8,-3.4 5 | "PART 2?" ; bell ; heartbeat
''', "Here, never answer the substitute teacher 🍎 (Part 1)")
