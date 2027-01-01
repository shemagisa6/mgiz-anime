import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#c8946a", "shirt": "#e85a9a", "shirt_detail": "heart", "shirt2": "#ffffff", "pants": "#3a4a8a", "shoes": "#ffffff", "hair": {"style": "bun", "color": "#2a1610"}}, ("#2a1610", "long", "#4ab0a0"))
NB = lambda n, x=0, y=2.05, z=0, c="#3a7ae0", w=0.9: [B(x, z - 0.04, w, 0.42, 0.05, y, "#ffffff"), TXT(str(n), x, z, y + 0.21, w - 0.1, 0.34, c)]
RU = lambda n, **k: rue(*NB(n, **k)); LOOKS = {"RU": "DAY_SUN", "NRU": "NIGHT", "KIN2": "INDOOR_WARM", "LN": "INDOOR_COOL"}
NRU = lambda n, **k: nrue(*NB(n, **k)); KIN2 = lambda n, **k: KI(*NB(n, z=-2.0, **k)); LN = lambda n, **k: LITH(*NB(n, z=-1.8, **k)); ZS = {"KIN2": -2.0, "LN": -1.8}
go('''
In this town, there's a number over your ^head. | RU(3, y=2.0) | moi happy | at 0,1.35,0 4.6 | hook "WHO'S THINKING OF YOU?" ; ding@number ; sting@head
It's how many people are thinking about you. Right ^now. | RU(3, y=2.0) | moi happy point_up | at 0,1.4,0 4.2 | hearts@thinking ; tick@now
I'm usually a ^three. Mom, Dad, and my best friend. | RU(3, y=2.0) | moi proud | at 0,1.4,0 4.2 | ding@three ; hearts
The baker's a sixty at ^breakfast. He's a two at night. | SHOP() | boulanger proud | up | ding@breakfast ; boing@two
My teacher goes up to thirty on ^Sunday nights. | RU(30, y=2.45) | prof confused | at 0,1.6,0 4.8 | ding@thirty ; boing@Sunday
The mayor's a nine hundred. They're all ^mad. | place(*NB(900, y=2.75, c="#e8433a", w=1.2)) | maire embarrassed | at 0,1.7,0 5.2 | thud@hundred ; boing@mad
And Mister Hill, next door, is always a ^zero. | RU(0, y=2.45, c="#8a8a94") | papi sad | at 0,1.6,0 4.8 | heartbeat ; sting@zero

So last week, I thought about him. The whole ^day. On purpose. | rue() | moi determined think | up | tick@thought ; heartbeat@purpose
He came out for his newspaper. He had a ^one. | RU(1, y=2.45) | papi amazed | at 0,1.6,0 4.8 | ding@one ; chime
He looked up at it for ^ten minutes. He put on a tie. | RU(1, y=2.45) | papi cry | at 0,1.7,0 3.8 | heartbeat@ten ; hearts@tie
So now I do it every ^morning. It takes ten seconds. | rue() | moi happy | up | chime@morning ; hearts@seconds
And last night, I was in ^bed. | LN(3, y=2.0) | moi happy | at 0,1.4,-1.8 4.2 | bell@night ; chime@bed
Three. Good night, ^three. | LN(3, y=2.0) | moi happy | at 0,1.5,-1.8 3.4 | tick@Three ; chime
^Four. | LN(4, y=2.0) | moi confused | at 0,1.5,-1.8 3.4 | ding@Four ; heartbeat
Huh. ^Nineteen. | LN(19, y=2.0) | moi worried | at 0,1.5,-1.8 3.4 | ding ; ding@Nineteen
I sat ^up. | LITH() | moi worried | cl | heartbeat@up
Six ^hundred. | LN(600, y=2.0, c="#e8833a", w=1.1) | moi scared | at 0,1.5,-1.8 3.4 | ding@Six ; thud@hundred
Forty ^thousand. There aren't forty thousand people in this town. | LN("40,000", y=2.0, c="#e8433a", w=1.35) | moi shocked | at 0,1.5,-1.8 3.4 | shake@thousand ; sting ; heartbeat@town
And all my neighbors came out of their houses. They were looking up at the ^sky. | nrue() | mamie@-.45 shocked look_around ; boulanger@.45 shocked look_around | two | creak@neighbors ; heartbeat@looking ; sting@sky
And somebody up there said my ^name. | VIDE(*eyes(0, -3.4, 2.0, "#8affff", 1.6)) | | at 0,1.8,-3.4 4 | thud@somebody ; shake@name ; sting@name
Subscribe for ^part two! | NRU("99,999", y=2.0, c="#e8433a", w=1.35) | moi shocked | at 0,1.5,0 3.6 | "PART 2?" ; ding ; shake
''', "Here, a number shows who's thinking of you 💭 (Part 1)")
