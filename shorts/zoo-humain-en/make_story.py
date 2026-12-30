import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#c8946a", "shirt": "#3ab08a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#6a4a3a", "shoes": "#ffffff", "hair": {"style": "fade", "color": "#1a120c"}}, ("#1a120c", "ponytail", "#e8a83a"))
SGN = lambda *l: CL(B(0, -1.0, 2.1, 1.7, 0.06, 0.6, "#2a7a4a"), *[TXT(t, 0, -0.95, 1.95 - 0.38 * i, 1.9, 0.3, "#ffd23a" if i == 0 else "#ffffff") for i, t in enumerate(l)])
CAG = lambda *p, t=0: champ(*p, *[B(x, -0.2, 0.06, 3.0, 0.06, 0, "#8a8a98") for x in ((-1.6, -0.92, 0, 0.92, 1.6) if t else (-1.6, -1.05, -0.5, 0.5, 1.05, 1.6))], B(0, -0.2, 3.4, 0.1, 0.1, 2.95, "#5a5a68"))
GOR = [B(0, -0.69, 0.34, 0.05, 0.03, 1.68, "#3a2a2a"), B(-0.07, -0.69, 0.06, 0.05, 0.03, 1.82, "#3a2a2a"), B(0.07, -0.69, 0.06, 0.05, 0.03, 1.82, "#3a2a2a"), B(0, -1.2, 1.3, 1.2, 0.8, 0.4, "#6c6c80"), B(0, -1.1, 0.8, 0.75, 0.7, 1.55, "#5a5a6c"), B(0, -0.73, 0.56, 0.42, 0.05, 1.6, "#c0aca0"), B(-0.13, -0.69, 0.1, 0.12, 0.03, 1.98, "#ffffff"), B(0.13, -0.69, 0.1, 0.12, 0.03, 1.98, "#ffffff"), B(-0.13, -0.67, 0.05, 0.07, 0.02, 2.0, "#14141c"), B(0.13, -0.67, 0.05, 0.07, 0.02, 2.0, "#14141c"), B(-0.8, -1.0, 0.36, 1.3, 0.4, 0.15, "#5a5a6c"), B(0.8, -1.0, 0.36, 1.3, 0.4, 0.15, "#5a5a6c"), B(-0.35, -1.0, 0.4, 0.4, 0.6, 0, "#5a5a6c"), B(0.35, -1.0, 0.4, 0.4, 0.6, 0, "#5a5a6c")]
go('''
In this town, the zoo's open at ^night. | nrue() | moi confused | up | hook "FEEDING TIME" ; bell ; sting@night
Not for us. For ^them. | CAG(*GOR)/NIGHT | | at 0,1.4,-1 6 | thud@us ; sting@them
From nine to five, we look at the ^animals. | champ(*GOR) | | at 0,1.3,-1 5.4 | tick@nine ; pop@animals
And from nine to five, the other nine, they look at ^us. | CAG(t=1)/NIGHT | papa@-.45,-1.2 embarrassed ; maman@.45,-1.2 embarrassed | at 0,1.3,-1 5 | bell@other ; boing@us
Every family does one ^week a year. It's the law. You get a sign. | SGN("THE MILLERS", "THEY EAT AT 6.", "THEY ARGUE AT 7.") | | at 0,1.4,-1 5.2 | tick@week ; boing@sign
It's not that ^bad. You just do normal things, and a giraffe takes notes. | CAG()/NIGHT | moi@0,-1.2 bored | at 0,1.2,-1 4.8 | tick@bad ; boing@giraffe
The baker's the most ^popular. The bears come from everywhere. | SHOP() | boulanger proud | up | ding@popular ; boing@bears
Last week, it was our ^turn. | CAG(t=1)/NIGHT | papa@-.45,-1.2 worried ; maman@.45,-1.2 worried | at 0,1.3,-1 5 | bell@week ; heartbeat@turn

My dad burped. Forty penguins ^clapped. | CAG()/NIGHT | papa@0,-1.2 embarrassed | at 0,1.6,-1.2 3.6 | boing@burped ; pop@clapped ; confetti
And every night, there was this one ^gorilla. | champ(*GOR)/NIGHT | | at 0,1.4,-1 4.8 | thud@gorilla ; heartbeat
He didn't clap. He just sat there, and he looked ^at me. | champ(*GOR)/NIGHT | | at 0,1.7,-1 3.4 | heartbeat@clap ; heartbeat@me
On the last night, he put his hand up on the ^glass. So I did, too. | CAG()/NIGHT | moi@0,-1.2 worried reach | at 0,1.2,-1 4.2 | heartbeat@hand ; hearts@glass
And I ^remembered him. | CAG()/NIGHT | moi@0,-1.2 shocked | at 0,1.4,-1.2 3.2 | sting@remembered
I was five. I was at the zoo. Everybody was throwing ^popcorn at him. | champ(*GOR) | | at 0,1.3,-1 5 | heartbeat@five ; pop@throwing ; pop@popcorn
And I didn't. I just sat there. And I put my hand on the ^glass. | champ() | moi smile sit | full | heartbeat@sat ; hearts@glass
He slid something under the ^bars. | CAG(B(0, 0.1, 0.5, 0.14, 0.2, 0, "#ffd23a"), B(0.3, 0.1, 0.14, 0.3, 0.2, 0, "#ffd23a"))/NIGHT | | at 0,0.5,0 3 | tick@slid ; ding@bars
It was half of his ^banana. | CAG()/NIGHT | moi@0,-1.2 cry | at 0,1.4,-1.2 3 | hearts@half ; hearts@banana
Now I go and see him every ^Sunday. We take turns being on the outside. | champ(*GOR) | moi@-0.75,0.4 happy sit | at 0,1.2,-0.6 6.6 | chime@Sunday ; hearts@turns
Subscribe. And tell me: what would ^your sign say? | SGN("YOUR NAME", "FAVORITE FOOD: ?", "DANGEROUS: ?") | | at 0,1.4,-1 5.2 | "WHAT'S YOUR SIGN?"@what ; ding@sign
''', "Here, the animals visit us 🦍")
