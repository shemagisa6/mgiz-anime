import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#6a4028", "shirt": "#e8433a", "shirt_detail": "heart", "shirt2": "#ffffff", "pants": "#3a5a7a", "shoes": "#ffffff", "hair": {"style": "pigtails", "color": "#140c08"}}, ("#140c08", "bun", "#4aa8c8"),
     ric={"skin": "#f0c8a8", "shirt": "#2a2a34", "shirt_detail": "tie", "shirt2": "#e8c23a", "pants": "#2a2a34", "shoes": "#0e0e14", "hair": {"style": "short", "color": "#c8c8d0"}, "hat": {"type": "tophat", "color": "#14141c"}})
SGN = lambda *l: CL(B(0, -1.0, 2.0, 1.6, 0.06, 0.65, "#ffffff"), B(0, -1.02, 2.14, 1.74, 0.04, 0.58, "#e8433a"), *[TXT(t, 0, -0.95, 1.95 - 0.4 * i, 1.8, 0.3, "#c8202e" if i == 0 else "#2a2a3a") for i, t in enumerate(l)])
go('''
In this town, there's no ^money. You pay with something nice. | SGN("DONUT", "1 COMPLIMENT") | | at 0,1.4,-1 5 | hook "HOW MUCH?" ; ding ; chime@nice
A donut costs one ^compliment. | SHOP() | boulanger happy give | up | tick@donut ; hearts@compliment
"I like your mustache." "^Sold!" | SHOP() | boulanger love * | cl | tick@mustache ; ding@Sold ; hearts
A bike's about twenty. A house is a ^poem. | rue() | papa embarrassed * | up | tick@twenty ; boing@poem
And you can't ^fake it. If you don't mean it, the bread goes hard. | SHOP() | mamie shocked | up | thud@fake ; thud@hard
On Monday, a man came to town, in a really expensive ^suit. | place() | ric smug hands_hips | full | bell@Monday ; ding@suit
"I'll take ^everything," he said. He had a suitcase full of cash. | SHOP() | ric smug * | cl | thud@everything ; tick@cash

"That's nice paper," said the ^baker. "It's one compliment." | SHOP() | boulanger smile * | cl | boing@paper ; tick@compliment
The man opened his mouth. And nothing came ^out. | SHOP() | ric confused | cl | heartbeat@mouth ; tick@out
"Your… store," he said. "It's… ^big." | SHOP() | ric embarrassed * | cl | boing@big
The bread went ^hard. | CL(B(0, -1.0, 1.9, 0.1, 1.2, 0.7, "#a8784a"), B(0, -0.9, 1.1, 0.42, 0.5, 0.8, "#8a8478"), B(0, -0.9, 0.85, 0.12, 0.42, 1.22, "#9a9488"), *[B(-0.3 + 0.3 * i, -0.63, 0.05, 0.3, 0.02, 0.88, "#3a3630", rz=25) for i in range(3)]) | | at 0,1.1,-0.9 4.6 | thud@hard ; boing
He slept on a ^bench. He couldn't buy a sandwich. He had four million dollars. | place() | ric sad sit | full | heartbeat@bench ; boing@sandwich ; ding@million
The next morning, I sat ^down next to him. I gave him half of mine. | place() | moi@-.45 smile sit ; ric@.45 sad sit | two | chime@morning ; hearts@half
"Why?" he said. "I haven't got ^anything to pay you with." | place() | ric cry * | cl | heartbeat@anything
And he looked at me for a long ^time. | place() | ric sad | cl .9 | tick ; heartbeat@time
"You've got mustard on your nose," he ^said. "And you're the first person who's sat with me in eleven years." | place() | ric cry * | cl .85 | boing@mustard ; heartbeat@first ; hearts@years
And every loaf in the bakery went ^warm. | SHOP() | boulanger amazed look_around | up | magic@loaf ; hearts@warm ; confetti
He never left. He's the richest man in ^town now. | SHOP() | ric happy hug | up | chime@left ; confetti@richest
He's still got the suitcase. We use it as a ^sled. | rue() | ric@.45 laugh ; moi@-.45 laugh | two | boing@sled
Subscribe. And tell me: say something ^nice, to anybody. | SHOP() | moi@-.45 happy wave ; boulanger@.45 happy | two | "SAY SOMETHING NICE"@say ; hearts@nice
''', "Here, you pay with compliments 🍩")
