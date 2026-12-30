import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f7dcc0", "shirt": "#e87a2a", "shirt_detail": "star", "shirt2": "#fff0a0", "pants": "#3a4a7a", "shoes": "#f4f4f4", "hair": {"style": "bob", "color": "#2a1a12"}}, ("#2a1a12", "long", "#4a9ad8"),
     bebe={"skin": "#f7dcc0", "shirt": "#a8e0c0", "pants": "#a8e0c0", "hair": {"style": "short", "color": "#2a1a12"}, "kid": True, "scale": .55, "fscale": .7})
def ct(n, x, z, y=2.35, s=1.0): c = "#4ad87a" if n > 40 else "#ffc030" if n > 5 else "#ff3a3a"; return [B(x, z, 0.62 * s, 0.4 * s, 0.1, y, "#14141e"), TXT(str(n), x, z + 0.07, y + 0.21 * s, 0.56 * s, 0.32 * s, c)]
go('''
In this town, you only get a ^hundred words a day. | rue(*ct(100, 0, 0, 2.05)) | moi@0,0 smile * | at 0,1.35,0 4.2 | hook "100 WORDS" ; ding@hundred
There's a counter above your head. When it hits ^zero, you're silent until tomorrow. | rue(*ct(0, 0, 0, 2.05)) | moi@0,0 surprised * | at 0,1.35,0 4.2 | tick ; thud@zero
My teacher finishes hers before ^recess. | ECO(*ct(2, 0, -2.6, 2.45)) | prof@0,-2.6 worried * | at 0,1.6,-2.6 4.0 | tick ; boing@recess
The baker just says: ^"Bread." He's saving up. | SHOP(*ct(97, 0, -1.5, 2.75)) | boulanger@0,-1.5 bored * | at 0,1.75,-1.5 4.4 | pop@Bread ; ding@saving
And my dad sells his. A dollar a ^word. | rue(*ct(61, 0, 0, 2.35)) | papa@0,0 smug | at 0,1.55,0 4.2 | tick ; ding@dollar

But you should see my ^grandma. | rue() | mamie smile wave | up | chime
She never talks. Never. Not since I was ^born. | KI(*ct(3, 0, -2.8, 2.35)) | mamie@0,-2.8 smile | at 0,1.6,-2.8 3.8 | tick ; heartbeat ; sting@born
Every morning, everybody's counter goes back to a hundred. ^Hers doesn't. | KI(*ct(3, 0, -2.8, 2.35)) | mamie@0,-2.8 sad | at 0,1.8,-2.8 2.9 | ding@hundred ; heartbeat@Hers
Hers says ^three. It's been three for ten years. | CL(B(0, -1.0, 1.5, 1.0, 0.1, 0.9, "#14141e"), TXT("3", 0, -0.92, 1.42, 1.0, 0.8, "#ff3a3a")) | | at 0,1.4,-1.0 2.7 | thud@three ; heartbeat
"She gave them all away," my mom told ^me. "The day you were born." | KI() | maman sad * | cl | heartbeat ; sting@born
You were so small. You weren't ^breathing. | LIT(P("bed", 0, -3.0)) | bebe@0,-2.6 y.6 sleepy lie | at 0,0.9,-2.6 2.6 | heartbeat ; heartbeat@breathing
So Grandma made a deal. All her ^words, for the rest of her life. For you. | nrue() | mamie cry | cl | magic@deal ; heartbeat@words ; hearts@you
"And she kept ^three," I said. "What for?" | KI() | moi cry * | cl | heartbeat@three
Mom didn't ^know. | KI() | maman confused shrug | up | tick

Last night, I had a nightmare. Grandma sat on my ^bed. | LIT() | mamie@.35,-1.9 smile r-15 ; moi@-.35,-1.9 cry r15 | two | heartbeat@nightmare ; tick@bed
She looked at the counter. She looked at ^me. | LIT(*ct(3, 0, -1.7, 2.35)) | mamie@0,-1.7 love | at 0,1.6,-1.7 3.8 | heartbeat ; heartbeat@me
And she used ^them. | LIT(*ct(0, 0, -1.7, 2.35)) | mamie@0,-1.7 cry * | cl 1.2 | tick ; tick ; thud@them
"Worth ^every word." | LIT() | mamie@0,-1.7 happy * | cl | chime ; hearts@every
Subscribe. And tell me: what would ^your last three words be? | rue(*ct(3, 0, 0, 2.05)) | moi@0,0 smile | at 0,1.35,0 4.2 | "3 WORDS?"@your ; ding
''', "Here, you only get 100 words a day 🤐")
