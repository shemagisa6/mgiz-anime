import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#e8a02a", "shirt_detail": "buttons", "shirt2": "#fff4d8", "pants": "#4a6a4a", "shoes": "#8a4a2a", "hair": {"style": "swoop", "color": "#8a3a1a"}, "freckles": True}, ("#8a3a1a", "bob", "#4a7ac0"),
     juno={"skin": "#a8703f", "shirt": "#4ac8c0", "shirt_detail": "star", "shirt2": "#ffffff", "pants": "#6a4a9a", "shoes": "#f4f4f4", "hair": {"style": "curly", "color": "#1a100a"}, "kid": True, "hat": {"type": "headband", "color": "#ff6a8a"}},
     fond={"skin": "#e8c8a8", "shirt": "#5a4632", "shirt_detail": "tie", "shirt2": "#c8a050", "pants": "#3a2e22", "hair": {"style": "short", "color": "#c8c0b0"}, "beard": "#c8c0b0", "hat": {"type": "tophat", "color": "#3a2e22"}},
     post={"skin": "#d8a074", "shirt": "#3a6ad0", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#22304a", "hair": {"style": "short", "color": "#2a1a12"}, "hat": {"type": "cap", "color": "#3a6ad0"}})
G1, G2 = "#a8acb4", "#8e929c"
def grey(n, src): d = dict(CAST[src]); d.update(skin="#c8c4c0", shirt=G1, shirt2=G2, pants=G2, shoes="#6a6e78"); d["hair"] = dict(d.get("hair", {}), color="#6a6e78"); d.pop("skirt", 0); CAST[n] = d; d.update({k: G2 for k in ("dress", "coat") if isinstance(d.get(k), str)})
for a in ("boulanger", "mamie", "post", "juno", "moi", "maire", "papi"): grey("g_" + a, a)
for a in ("g_boulanger", "g_mamie", "g_maire", "g_post"):
    if CAST[a].get("hat"): CAST[a]["hat"] = dict(CAST[a]["hat"], color="#7a7e88")
    CAST[a].pop("beard", 0) if a != "g_papi" else 0
CAST["lea"]["hair"] = {"style": "pigtails", "color": "#8a3a1a"}; CAST["lea"].pop("hat", 0)
def SG(*l, x=0, z=-0.6, c="#2f8a4a", ink="#ffffff", s=1.0):  # the town sign
    n = len(l); h = 0.3 + 0.34 * n; return [B(x, z - 0.1, 0.16, 1.3, 0.12, 0, "#7a5a3a"), B(x, z, 2.1, h, 0.08, 1.2, c), B(x, z - 0.02, 2.2, h + 0.1, 0.06, 1.15, "#ffffff"), *[TXT(t, x, z + 0.06, 1.2 + 0.34 * (n - i) - 0.05, 1.9, 0.33, ink) for i, t in enumerate(l) if t]]
def POP(n, *p, **k): return champ(*SG("WELCOME", f"POP. {n}"), *p, **k)
def POPN(n, *p, **k): return champ(*SG("WELCOME", f"POP. {n}"), *p, night=True, **k)
def BACK(n, *p, **k): return champ(*SG("GOODBYE", f"POP. {n}", c="#5a5e68", ink="#e8e8ec"), *p, grey=True, **k)
SK = ("#f0c8a0", "#a8703f", "#d8a074", "#6a4028", "#f7dcc0"); HR = ("#2a1a12", "#8a3a1a", "#e0c060", "#1a100a", "#c8c0b0"); SH = ("#e8503a", "#4ac8c0", "#ffd23a", "#5a8ae0", "#8a5ad0", "#5ab87a")
IK = ("#f0c8a0", "#8a3a1a", "#e8a02a"); JU = ("#a8703f", "#1a100a", "#4ac8c0"); RED = ("#f7dcc0", "#c83a1a", "#5ab87a")
def PHOTO(gap=None, mark=None, seed=5, cap="TOWN PHOTO", who={2: IK}):  # the yearly photo: 3 rows of 7 little people
    r = random.Random(seed); o = [B(0, -1.1, 2.9, 1.9, 0.05, 0.5, "#f4ecd8"), B(0, -1.07, 2.7, 1.45, 0.04, 0.82, "#a8d0e8"), TXT(cap, 0, -1.02, 0.7, 1.6, 0.17, "#5a4632")]
    for i in range(21):
        x = -1.14 + 0.38 * (i % 7); y = 0.86 + 0.44 * (2 - i // 7); a, b, c = r.choice(SK), r.choice(HR), r.choice(SH)
        if i in who: a, b, c = who[i]
        if i == gap: continue
        o += [B(x, -1.03, 0.3, 0.16, 0.04, y, c), B(x, -1.02, 0.18, 0.18, 0.05, y + 0.15, a), B(x, -1.02, 0.2, 0.07, 0.07, y + 0.3, b), B(x - 0.04, -0.985, 0.025, 0.035, 0.01, y + 0.22, "#17171c"), B(x + 0.04, -0.985, 0.025, 0.035, 0.01, y + 0.22, "#17171c")]
    if mark is not None:
        x = -1.14 + 0.38 * (mark % 7); y = 0.84 + 0.44 * (2 - mark // 7); o += [B(x + k * 0.19, -0.97, 0.03, 0.44, 0.02, y, "#e02a2a") for k in (-1, 1)] + [B(x, -0.97, 0.4, 0.03, 0.02, y + k, "#e02a2a") for k in (0, 0.42)]
    return CL(*o)
def GREY(*p, **k): return rue(*p, grey=True, **k)
def GPLACE(*p, **k): return place(*p, grey=True, **k)
def SHELF(*p, **k): return dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#6a5a4a", wall_texture="plaster", floor="#5a3a28", pieces=[B(x, -3.9, 1.5, 0.1, 0.5, y, "#5a3a24") for x in (-1.8, 0, 1.8) for y in (0.5, 1.2, 1.9)] + [B(-2.4 + 0.32 * i, -3.85, 0.22, 0.46, 0.34, 0.6 + 0.7 * (i % 3), SH[i % 6]) for i in range(16)] + list(p), **k)
LOOKS = {"POP": "DAY_SUN", "POPN": "NIGHT", "BACK": "OVERCAST", "PHOTO": "INDOOR_WARM", "GREY": "OVERCAST", "GPLACE": "OVERCAST", "SHELF": "INDOOR_WARM"}
ZS = {"POP": 0.4, "POPN": 0.4, "BACK": 0.4, "GREY": 0.0, "SHELF": -2.0}
SGC = "at 0,1.45,-0.6 3.0"
CH = ['''
In this town, the sign tells you how many people live ^here. | POP(412) | | at 0,1.4,-0.6 3.6 | hook "POP. 412" ; tick ; ding@here
And nobody has ever painted ^it. | POP(412) | | at 0,1.45,-0.6 2.4 | heartbeat ; sting@it
It changes by itself. A baby's born, it goes ^up. | POP(413) | | at 0,1.45,-0.6 3.0 | magic@itself ; chime@born ; ding@up
Somebody moves away, it goes ^down. | POP(412) | | at 0,1.45,-0.6 3.0 | tick@away ; thud@down
The mayor once tried to hide his cousin from the ^taxman. The sign knew. | place() | maire embarrassed shrug | up | tick@cousin ; boing@knew
In two hundred years, it's never been ^wrong. | rue() | papi proud * | cl | heartbeat@wrong

I'm Ike. I'm nine. And I've got the best job in ^town. | POP(412) | moi@1.45,0.2 proud r-25 wave | at 0.35,1.35,-0.3 4.4 | chime@Ike ; ding@job
Every morning, I read the sign. I write the number in a ^notebook. | POP(412) | moi@1.45,0.2 happy r-25 hold h=book | at 0.35,1.35,-0.3 4.4 | tick ; tick@notebook
Then I tell everybody. They say: "Thanks, ^Ike." That's it. That's the job. | rue() | moi@-.45 proud ; mamie@.45 smile * nod | two | chime@Thanks ; boing@job
My best friend Juno says it's the most boring job in the ^world. | rue() | juno bored * | cl | boing@boring
She comes with me every single ^day. | rue() | moi@-.4 happy walk ; juno@.4 happy walk | two | chime ; hearts@day

On Monday, it said four hundred and ^thirteen. | POP(413) | | at 0,1.45,-0.6 2.8 | tick ; ding@thirteen
"Who had a baby?" asked the ^mayor. | place() | maire happy * | up | chime@baby
We looked at each other. ^Nobody had. | place() | boulanger@-1.0 confused ; mamie@0 confused ; prof@1.0 confused | two | tick ; heartbeat@Nobody
On Tuesday, four hundred and ^fourteen. | POP(414)/OVERCAST | | at 0,1.45,-0.6 2.6 | heartbeat ; sting@fourteen
On Wednesday, four hundred and ^fifteen. | POP(415)/OVERCAST | | at 0,1.45,-0.6 2.2 | thud ; sting@fifteen ; shake@fifteen
So the mayor rang the ^bell. And he counted everybody. Twice. | place() | maire worried point | up | bell@bell ; tick@counted ; tick@Twice
We were four hundred and ^twelve. | place() | maire scared * | cl | heartbeat ; sting@twelve
''', '''
Three people were living in our town. And nobody had ever ^seen them. | rue() | maman scared * | cl | heartbeat ; sting@seen
"Maybe they're ^shy," said the baker. | SHOP() | boulanger worried * shrug | up | boing@shy
"Maybe they're in the ^walls," said Grandpa. Grandpa doesn't help. | KI() | papi smug * | cl | sting@walls ; boing@help
That night, everybody locked their ^doors. | nrue() | | at 0,1.6,-2 5.4 | click ; click@locked ; thud@doors
We checked the attics. We checked the ^sheds. | NOIR(B(-1.6, -3.4, 1.0, 1.0, 0.8, 0, "#6a4628"), B(1.7, -3.4, 1.1, 0.8, 0.8, 0, "#5a3a24")) | moi@-.45 worried tiptoe ; juno@.45 worried tiptoe | two | tick@attics ; creak@sheds
Juno checked the mayor's fridge. For ^safety. | KI(B(0.9, -3.7, 1.1, 2.4, 0.7, 0, "#e8ecf0")) | juno smug eat | up | tick ; boing@safety
^Nothing. | nrue() | moi worried | cl | heartbeat
And on Thursday morning, the sign was back to four hundred and ^twelve. | POP(412)/MORNING | | at 0,1.45,-0.6 2.8 | tick ; ding@twelve
"They're gone!" said the mayor. There was ^cake. | place(*cake(0, 0.3, 0.0, 1.6, 6)) | maire happy cheer | at 0,1.4,0 4.4 | chime ; confetti@cake
I wrote it in my ^notebook. Four hundred and twelve. | rue() | moi smile hold h=book | up | tick@notebook
But something was bothering ^me. | rue() | moi think | cl | heartbeat@me
So I counted us ^again. By myself. | place() | moi worried point | up | tick ; tick@counted ; tick@myself
The baker. My teacher. The mailman. The ^mayor. | rue() | boulanger@-1.1 smile ; prof@0 smile ; post@1.1 smile | two | tick ; tick@teacher ; tick@mailman
Four hundred and ^twelve. | rue() | moi confused | cl | ding@twelve
It was the right ^number. So why was my stomach hurting? | rue() | moi worried * | cl .9 | tick@number ; heartbeat@hurting
Then Grandma Rose walked past. "Good morning, little ^girl," she said. | rue() | mamie@.5 smile wave ; moi@-.5 confused | two | chime ; sting@girl
Grandma Rose has known me since I was ^born. | rue() | moi shocked | cl | heartbeat@born
And in thirty years, I'd never seen her without her ^glasses. | rue() | mamie smile | cl .85 | heartbeat ; sting@glasses ; shake@glasses
''', '''
Okay. I'm nine. I know I haven't been alive for thirty ^years. | rue() | moi embarrassed * | cl | boing@thirty
The point is: that wasn't Grandma ^Rose. | rue() | moi scared * | cl .9 | heartbeat ; sting@Rose
"Three came in," I told Juno. "So three went ^out." | rue() | moi@-.45 scared * r20 ; juno@.45 shocked r-20 | two | tick@in ; sting@out
"But everybody's still ^here," she said. | rue() | juno confused * | cl | tick@here
"That's what I ^mean." | rue() | moi scared * | cl | heartbeat@mean

We needed something that doesn't ^forget. | rue() | juno think | up | tick@forget
Every summer, the whole town takes a ^photo. Everybody has to be in it. It's the law. | PHOTO() | | at 0,1.4,-1 3.0 | click@photo ; flash@photo ; boing@law
They keep them in the basement of the town ^hall. | SHELF() | moi@-.45 determined ; juno@.45 determined | two | creak@basement
Two hundred ^photos. Two hundred summers. | SHELF() | | at 0,1.4,-3.8 4.4 | tick ; heartbeat@summers
We took last year's. And we checked every ^face. | PHOTO() | | at 0.3,1.5,-1 2.0 | tick ; tick@checked ; tick@face
The baker wasn't in ^it. | PHOTO(gap=9, mark=9) | | at -0.2,1.45,-1 1.7 | thud ; sting@it
I bought bread from him this morning. I've bought bread from him my whole ^life. | SHOP() | boulanger smile wave | up | heartbeat ; sting@life
At least, I ^remember it. | SHELF() | moi shocked | cl | heartbeat@remember
Grandma Rose wasn't in it. The mailman wasn't ^either. | PHOTO(gap=16, mark=16) | | at 0,1.3,-1 1.8 | thud ; sting@either
In the baker's place, there was a woman with red ^hair. I'd never seen her before. | PHOTO(mark=9, who={2: IK, 9: RED}) | | at -0.2,1.45,-1 1.4 | heartbeat ; sting@hair
"They don't hide," I said. "They get into your ^head." | SHELF() | moi scared * | cl | heartbeat ; sting@head
"So we remember them, and we forget the ^real ones." | SHELF() | moi scared * | cl .9 | heartbeat@remember ; heartbeat@real
Juno didn't ^say anything. | SHELF() | juno sad | cl | heartbeat
She was still looking at the ^photo. | SHELF() | juno shocked bow | up | heartbeat ; sting@photo
''', '''
"^Ike," she said. "Where am I?" | SHELF() | juno scared * | cl | heartbeat@Ike ; sting@I
I looked at the photo. I found me. Third row. Big ^ears. | PHOTO(mark=2) | | at 0,1.6,-1 1.8 | tick ; boing@ears
Next to me, there was a hole. Just a ^gap. As big as a kid. | PHOTO(gap=3, mark=3) | | at 0,1.65,-1 1.4 | heartbeat ; sting@gap
"You were probably ^sick," I said. | SHELF() | moi scared * | cl | heartbeat@sick
"I've never been ^sick." | SHELF() | juno sad * | cl | heartbeat
We took the one from the year ^before. And the year before that. | PHOTO(gap=3, mark=3, seed=12) | | at 0,1.65,-1 2.0 | tick ; tick@before ; heartbeat@that
She wasn't in any of ^them. | SHELF() | moi@-.45 scared ; juno@.45 cry | two | thud ; sting@them
"But I remember ^everything," she said. "I remember kindergarten. You ate the glue." | SHELF() | juno cry * | cl | heartbeat@everything ; boing@glue
"I ^did eat the glue," I said. | SHELF() | moi cry * nod | cl | boing@did
"So I'm ^real." | SHELF() | juno cry * | cl .9 | heartbeat ; heartbeat@real
I wanted to say yes. I wanted to say it really ^fast. | SHELF() | moi sad | cl | heartbeat@fast
But I read signs. It's my ^job. And I took one second too long. | SHELF() | moi cry | cl .9 | tick ; heartbeat@job ; sting@long
Juno ran ^out. | rue() /SUNSET | juno@-1.6 >1.6,0 cry run | at 0,1.2,0 4.6 | thud ; thud@out

I found her in front of the ^sign. | POP(413)/SUNSET | juno@1.5,0.2 sad r-30 | at 0.35,1.35,-0.3 4.4 | heartbeat@sign
Four hundred and ^thirteen. | POP(413)/SUNSET | | at 0,1.45,-0.6 2.4 | thud ; sting@thirteen
"There's a new one," she said. "So tonight, somebody has to ^go." | champ()/SUNSET | juno sad * | cl | heartbeat ; sting@go
"I'm the ^extra one, Ike. It should be me." | champ()/SUNSET | juno cry * | cl | heartbeat@extra ; hearts@me
"No," I said. "Tonight, we stay up. And we see where they ^go." | champ()/SUNSET | moi determined * | up | thud@No ; ding@stay ; sting@where
''', '''
We hid in the ditch. We had one blanket, and four ^cookies. | POPN(413, B(-0.9, 0.9, 1.4, 0.3, 0.5, 0, "#c84a5a")) | moi@-1.2,0.5 worried ; juno@-.5,0.5 worried | at -0.4,1.2,0 4.2 | tick@ditch ; boing@cookies
Eleven o'clock. ^Nothing. | nplace(hour=11, minute=0) | | HORL | bell ; heartbeat@Nothing
Midnight. And the sign ^turned. | POPN(413) | | at 0,1.45,-0.6 3.2 | bell ; creak@turned ; sting
It turned around. All by ^itself. Like a door. | champ(*SG("GOODBYE", "POP. 3", c="#5a5e68", ink="#e8e8ec"), night=True)/NIGHT | | at 0,1.45,-0.6 2.8 | creak ; thud@itself ; sting@door
There was something on the ^back. | champ(*SG("GOODBYE", "POP. 3", c="#5a5e68", ink="#e8e8ec"), night=True)/NIGHT | | at 0,1.6,-0.6 2.0 | heartbeat@back
"Goodbye. Population: ^three." | champ(*SG("GOODBYE", "POP. 3", c="#5a5e68", ink="#e8e8ec"), night=True)/NIGHT | | at 0,1.4,-0.6 1.8 | thud@Goodbye ; sting@three
And then, somebody came down the ^road. In their pajamas. With their eyes closed. | champ(night=True)/NIGHT | maire@-1.4 >0.4,0 sleepy walk | at 0,1.4,0 4.8 | heartbeat ; tick@pajamas ; sting@closed
It was the ^mayor. | champ(night=True)/NIGHT | maire sleepy | cl | sting@mayor
He walked up to the sign. He walked ^through it. And he was gone. | champ(*SG("GOODBYE", "POP. 4", c="#5a5e68", ink="#e8e8ec"), night=True)/NIGHT | | at 0,1.4,-0.6 3.0 | thud ; magic@through ; sting@gone
And on the other side, somebody came ^out. | champ(*SG("GOODBYE", "POP. 4", c="#5a5e68", ink="#e8e8ec"), glow(0, -0.9, 2.6, 2.6, 0.04, 0, "#c8d4ff", 0.8), night=True)/NIGHT | g_maire@1.3,0.2 neutral walk | at 0.4,1.4,-0.3 4.4 | magic ; heartbeat@out
Grey hair. Grey coat. Grey ^face. | champ(night=True)/NIGHT | g_maire neutral | cl | tick ; tick@coat ; sting@face
He took one step. And the ^colors came in. | champ(night=True)/NIGHT | maire smile | cl | thud@step ; magic@colors ; sparkles@colors
"Good evening, kids," said the mayor. "Lovely ^night." | champ(night=True)/NIGHT | maire smile * wave | up | chime ; sting@night
And I ^remembered him. I'd always known him. I had to bite my hand. | champ(night=True)/NIGHT | moi scared | cl | magic@remembered ; heartbeat@always ; thud@bite
Write it down, write it down, write it ^down. | paper(["THE MAYOR", "IS NOT", "THE MAYOR"]) | | at 0,1.3,-1.0 2.6 | tick ; tick ; tick@down
Juno was looking at the sign. She was ^shaking. | champ(night=True)/NIGHT | juno scared shiver | up | heartbeat ; heartbeat@shaking
"I know that ^place," she said. | champ(night=True)/NIGHT | juno scared * | cl | heartbeat ; sting@place
So I took her hand. And we ^jumped. | champ(*SG("GOODBYE", "POP. 4", c="#5a5e68", ink="#e8e8ec"), night=True)/NIGHT | moi@-.4,0.6 r180 determined run ; juno@.4,0.6 r180 scared run | at 0,1.3,0 4.4 | heartbeat@hand ; magic@jumped ; flash@jumped
''', '''
It was our ^town. | GREY() | | at 0,1.6,-2 5.4 | thud ; heartbeat@town
The same bakery. The same street. But somebody had turned off the ^colors. | GREY() | moi@-.45 scared ; juno@.45 sad | two | tick@bakery ; tick@street ; click@colors
And it was so ^quiet. You could hear the dust. | GPLACE() | | at 0,1.6,-2 5.4 | heartbeat@quiet ; sting@dust
"There used to be people ^here," said Juno. "A lot of people." | GREY() | juno sad * | cl | heartbeat@here
"I remember now. The number on our side went ^down. Every year." | BACK(212) | | at 0,1.45,-0.6 2.6 | tick ; thud@down
"A hundred. ^Fifty. Ten." | BACK(10) | | at 0,1.45,-0.6 2.2 | thud ; thud@Fifty ; thud@Ten
"And one night, I was the only ^kid left." | GREY() | juno cry * | cl | heartbeat ; sting@kid
"I could hear you playing. On the other ^side." | GREY() | juno cry * | cl .95 | chime@playing ; heartbeat@side
She didn't come to take somebody's ^place. She just wanted to play. | GREY() | moi cry | cl | heartbeat@place ; hearts@play

"^Hello?" said a voice. | GREY() | moi shocked | cl | sting@Hello
There were four people in the bakery. Real ^colors. Real bread. | SHOP() | boulanger@-.6 worried ; mamie@.6 worried | two | chime ; magic@colors ; ding@bread
The baker. Grandma Rose, with her glasses. The mailman. And the mayor, in his ^pajamas. | SHOP() | post@-.6 smile wave ; maire@.6 sad | two | chime@glasses ; boing@pajamas
"I've been here four days," said the baker. "I've made nine hundred ^croissants. There's nobody to eat them." | SHOP() | boulanger cry * | cl | tick ; boing@croissants
"Can we go ^home?" asked Grandma Rose. | SHOP() | mamie sad * | cl | heartbeat@home
"If we go back, it'll be four hundred and ^sixteen," I said. "And the sign will just take four more." | SHOP() | moi worried * | cl | tick@sixteen ; sting@four
"Four hundred and twelve," said the mayor. "Why is it ^always four hundred and twelve?" | SHOP() | maire confused * think | up | heartbeat ; sting@always
Nobody had ever ^asked that before. | SHOP() | moi amazed | cl | heartbeat ; ding@asked
''', '''
The answer was in the very first ^photo. | SHELF() | moi@-.45 determined ; juno@.45 determined | two | ding@photo
On this side, they had them ^too. Two hundred years old. | PHOTO(seed=21, who={}, cap="1826") | | at 0,1.4,-1 3.0 | tick ; heartbeat@old
It was the Founder. With a hammer, a bucket of paint, and a ^sign. | champ(*SG("WELCOME", "POP. 412", x=0.7), B(-1.0, 0.3, 0.4, 0.4, 0.4, 0, "#c8ccd4"))/GOLDEN | fond@-.5,0.3 proud hands_hips | at 0,1.4,0 4.6 | thud@hammer ; ding@sign
And on the back of the photo, he'd ^written: | PHOTO(seed=21, who={}, cap="1826") | | at 0,1.0,-1 1.6 | tick@back ; heartbeat@written
"Four hundred and twelve. Good number. Nobody else, please. ^It's getting crowded." | paper(["412.", "GOOD NUMBER.", "NOBODY ELSE."]) | | at 0,1.3,-1.0 2.7 | tick ; heartbeat@else ; sting@crowded
The sign doesn't ^count people. | SHELF() | moi shocked * | cl | heartbeat@count
It's an ^order. | POP(412)/OVERCAST | | at 0,1.4,-0.6 1.8 | sting@order ; thud ; shake@order
For two hundred years, it's been throwing people ^out. To keep its number. | GREY() | juno shocked | cl | heartbeat ; sting@out
That's who lived on the grey side. The ones who were too ^many. | GREY() | g_mamie@-1.0 sad ; g_post@0 sad ; g_papi@1.0 sad | two | heartbeat ; heartbeat@many
Juno's family. ^All of them. | GREY() | juno cry | cl | heartbeat ; hearts@All
"So we just have to break ^it," said the mailman. | SHOP() | post determined * | up | thud@break
"No," I said. "If you break it, it says ^nothing. And nothing means zero." | SHOP() | moi worried * | cl | heartbeat@nothing ; sting@zero
I looked at the photo. I looked at the ^bucket. | PHOTO(seed=21, who={}, cap="1826") | | at 0,1.3,-1 2.0 | tick ; ding@bucket
"Does anybody have any ^paint?" I asked. | SHOP() | moi determined * | cl | chime@paint
The baker had ^icing. Pink. | SHOP(B(0.55, -0.9, 0.44, 0.4, 0.44, 0.0, "#ff8ac0")) | boulanger proud hold_up h=cup | up | ding@icing ; boing@Pink
We ran to the sign. It was already ^turning. | BACK(5)/NIGHT | moi@-1.2,0.5 determined run ; juno@1.2,0.5 determined run | at 0,1.3,0 4.8 | thud ; creak@turning ; sting
It knew what I was going to ^do. | BACK(5)/NIGHT | | at 0,1.6,-0.6 1.8 | heartbeat@knew ; sting@do ; shake@do
''', '''
It pulled. It pulled so hard that my shoes came ^off. | champ(night=True)/NIGHT | moi scared reach | up | thud@pulled ; thud@hard ; boing@off
Juno grabbed my legs. The mayor grabbed ^Juno. Grandma Rose grabbed the mayor by the ear. | champ(night=True)/NIGHT | moi@-1.5 determined reach r60 ; juno@-.5 determined reach r60 ; maire@.6 surprised reach r60 ; mamie@1.7 determined reach r60 | at 0.1,1.3,0 5.6 | tick ; tick@mayor ; boing@ear
And I ^painted. With my finger. With pink icing. | champ(*SG("WELCOME", "POP.", c="#2f8a4a"), night=True)/NIGHT | | at 0,1.45,-0.6 2.8 | magic@painted ; tick@finger ; boing@icing
I scratched out the ^number. | champ(*SG("WELCOME", "POP. 412"), B(0.2, -0.52, 0.8, 0.07, 0.03, 1.47, "#ff8ac0"), dict(B(0.2, -0.51, 0.8, 0.07, 0.03, 1.47, "#ff8ac0"), rz=12), night=True)/NIGHT | | at 0,1.4,-0.6 2.2 | thud@scratched ; sting@number
And I wrote the longest word I ^know. | champ(night=True)/NIGHT | moi determined | cl | heartbeat@know
"^Everybody." | champ(*SG("WELCOME", "EVERYBODY", ink="#ff9acb"), night=True)/NIGHT | | at 0,1.45,-0.6 2.8 | flash ; chime@Everybody ; confetti@Everybody
The sign stopped. It ^thought about it. | champ(*SG("WELCOME", "EVERYBODY", ink="#ff9acb"), night=True)/NIGHT | | at 0,1.45,-0.6 2.2 | heartbeat ; creak@thought
And then, it opened. Like a ^gate. | champ(*SG("WELCOME", "EVERYBODY", x=-1.5, ink="#ff9acb"), glow(0.8, -1.0, 2.0, 2.8, 0.04, 0, "#fff0c8", 1.0), night=True)/NIGHT | | at 0,1.4,-0.6 4.6 | creak@opened ; magic@gate
They all came ^out. All of them. Two hundred years of people. | champ()/MORNING | g_mamie@-1.2 smile walk ; g_post@0 smile walk ; g_papi@1.2 smile walk | two 1.1 | chime@out ; heartbeat ; hearts@people
And with every step, the ^colors came back. | champ()/MORNING | mamie@-1.2 happy walk ; post@0 happy walk ; papi@1.2 happy walk | two 1.1 | magic@colors ; sparkles@colors
A lady with curly hair saw Juno. She dropped her ^bag. | champ()/MORNING | juno@-.5 cry reach r40 ; prof@.6 cry reach r-40 | two | thud@bag ; heartbeat ; hearts@bag

Now, we've got two ^bakers. They argue about bread. | SHOP() | boulanger@.5 angry * r-25 ; prof@-.6 angry * r25 | two | tick ; boing@argue
We've got two mayors. One does the ^work. | place() | maire@-.5 sleepy ; fond@.6 determined hold h=book | two | boing@work
And Juno's in the ^photo. Third row. Next to me. | PHOTO(mark=3, who={2: IK, 3: JU}) | | at 0,1.6,-1 1.7 | click@photo ; flash@photo ; chime@Next
I don't have to read the sign ^anymore. We still go. Every morning. | champ(*SG("WELCOME", "EVERYBODY", x=-0.7, ink="#ff9acb")) | moi@.8,0.3 happy ; juno@1.6,0.3 happy | at 0.3,1.3,-0.2 4.6 | chime ; hearts@morning

But last night, I counted my ^family. At dinner. Just for fun. | KIN() | moi smile point | up | tick@family ; boing@fun
Mom. Dad. Grandpa. My ^sister. Me. | KIN() | maman@-1.0 smile ; papa@0 smile ; papi@1.0 smile | two | tick ; tick@Dad ; tick@Grandpa ; tick@sister
^Five. That's right. There's always been five. | KIN() | moi happy * | cl | ding@Five
How many people live in ^your house? | KIN() | moi confused * | cl | heartbeat@your ; "HOW MANY?"@your
Are you ^sure? Go check the photos. | KIN() | moi worried * | cl .85 | heartbeat ; sting@sure
Because I don't have a ^sister. | KIN() | lea@0,-2.8 smile | cl .9 | thud ; sting@sister ; shake@sister
''']
run = chapters("sign", CH, "In this town, the sign counts people nobody can see 🪧 | Full Story")
