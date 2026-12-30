import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f7dcc0", "shirt": "#e87a2a", "shirt_detail": "star", "shirt2": "#fff0a0", "pants": "#3a4a7a", "shoes": "#f4f4f4", "hair": {"style": "bob", "color": "#2a1a12"}}, ("#2a1a12", "long", "#4a9ad8"),
     bebe={"skin": "#f7dcc0", "shirt": "#a8e0c0", "pants": "#a8e0c0", "hair": {"style": "short", "color": "#2a1a12"}, "kid": True, "scale": .55, "fscale": .7})
def ct(n, x, z, y=2.35, s=1.0): c = "#ff7ab0" if n > 40 else "#ffc030" if n > 5 else "#ff3a3a"; return [B(x, z, 0.72 * s, 0.4 * s, 0.1, y, "#14141e"), TXT(str(n), x, z + 0.07, y + 0.21 * s, 0.66 * s, 0.3 * s, c)]
go('''
In this town, you only get a thousand ^hugs. For your whole life. | rue(*ct(1000, 0, 0, 2.05)) | moi@0,0 smile * | at 0,1.35,0 4.2 | hook "1000 HUGS" ; ding@hugs ; hearts@hugs
There's a counter above your head. When it hits zero, that's ^it. | rue(*ct(0, 0, 0, 2.35)) | papi@0,0 sad | at 0,1.55,0 4.2 | tick ; thud@zero ; heartbeat@it
So people are ^careful. The baker shakes hands. With gloves. | SHOP(*ct(870, 0, -1.5, 2.75)) | boulanger@0,-1.5 smug point_up | at 0,1.75,-1.5 4.4 | tick@careful ; boing@gloves
My teacher only hugs on ^Christmas. One second. | ECO(*ct(614, 0, -2.6, 2.45)) | prof@0,-2.6 worried hug | at 0,1.6,-2.6 4.0 | ding@Christmas ; tick@second
And the mayor hugged a tree by ^mistake. He's still angry. | place(*ct(402, 0, 0, 2.75)) | maire@0,0 angry cross_arms | at 0,1.7,0 4.6 | boing@mistake

But you should see my ^grandma. | rue() | mamie smile wave | up | chime
She never hugs me. ^Never. She pats me on the head. Like a dog. | KI(*ct(3, 0, -2.8, 2.35)) | mamie@0,-2.8 sad | at 0,1.6,-2.8 3.8 | tick ; sting@Never ; boing@dog
Because her counter says ^three. It's said three for ten years. | CL(B(0, -1.0, 1.5, 1.0, 0.1, 0.9, "#14141e"), TXT("3", 0, -0.92, 1.42, 1.0, 0.8, "#ff3a3a")) | | at 0,1.4,-1.0 2.7 | thud@three ; heartbeat
"She used the rest on ^you," said my mom. "In one night." | KI() | maman sad * | cl | heartbeat ; sting@you
You were born too ^early. You were so cold. | LIT() | bebe@0,-2.9 y.55 sleepy lie | bed | heartbeat@early ; heartbeat@cold
So she held you. She let go, she held you ^again. Nine hundred times. Until morning. | nrue(*ct(12, 0, 0, 2.35)) | mamie@0,0 cry hug | at 0,1.55,0 4.0 | heartbeat ; tick@again ; tick@hundred ; hearts@morning
"And she kept ^three," I said. "What for?" | KI() | moi cry * | cl | heartbeat@three
Mom didn't ^know. | KI() | maman confused shrug | up | tick

Last night, I had a nightmare. Grandma sat on my ^bed. | LIT() | mamie@.4,-1.7 smile r-15 ; moi@-.45,-1.7 cry r15 | two | heartbeat@nightmare ; tick@bed
She looked at her counter. She looked at ^me. | LIT(*ct(3, 0, -1.7, 2.35)) | mamie@0,-1.7 love | at 0,1.6,-1.7 3.8 | heartbeat ; heartbeat@me
And she opened her ^arms. Three times. | LIT(*ct(0, .35, -1.7, 2.35)) | mamie@.35,-1.7 love hug r-50 ; moi@-.35,-1.6 cry hug r50 | at 0,1.5,-1.7 4.2 | hearts@arms ; tick ; thud@times
"That's what they were ^for," she said. | LIT() | mamie@0,-1.7 happy * | cl | chime ; hearts@for
This morning, my counter said nine hundred and ninety-seven. So I went to see ^her. | KI(*ct(997, 0, -2.8, 2.05)) | moi@0,-2.8 determined | at 0,1.35,-2.8 3.8 | ding@counter ; chime@her
Because hers is at zero. But ^mine isn't. | KI() | moi@-.4,-2.7 happy hug r50 ; mamie@.4,-2.8 cry r-50 | at 0,1.45,-2.8 3.9 | heartbeat ; hearts@mine ; confetti@mine
Subscribe. And go hug ^somebody. | rue() | moi happy wave | up | "GO!"@somebody ; ding
''', "Here, you only get 1,000 hugs 🫂")
