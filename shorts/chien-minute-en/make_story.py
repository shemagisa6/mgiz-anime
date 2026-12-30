import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#e8583a", "shirt_detail": "stripes", "shirt2": "#ffffff", "pants": "#3a5a8a", "shoes": "#ffffff", "hair": {"style": "messy", "color": "#d8a040"}, "freckles": True}, ("#d8a040", "ponytail", "#5a9a8a"))
DOG = lambda x=0, z=-1.6, y=0, s=1.5: [*cat(x, z, y, s, "#c88a4a", "#f4e4c8")]
LOOKS = {"DGN": "INDOOR_COOL", "DGD": "DAY_SUN"}
DGN = lambda *p: LITH(*DOG(), *p); DGD = lambda *p: rue(*DOG(0, -0.4), *p); ZS = {"DGN": -1.8, "DGD": 0}
go('''
In this town, dogs can ^talk. | DGD() | | at 0,1.0,-0.4 3.4 | hook "FOR ONE MINUTE" ; pop ; ding@talk
Once a year. For one ^minute. | nplace(hour=0, minute=0) | | HORL | bell@Once ; tick@one ; tick@minute
At midnight, on the last day of the year, everybody sits down in front of their dog, and ^waits. | HAL()/NIGHT | papi@-.5 happy sit ; mamie@.5 happy sit | two | bell@midnight ; tick@waits
Last year, the mayor's dog said, "I ate the ^keys." | place() | maire shocked | up | boing@keys
The baker's dog said "ball." Sixty times. It was the best night of his ^life. | SHOP() | boulanger love | up | pop@ball ; hearts@life
This is Waffles. He's fourteen. He doesn't ^run anymore. | DGD() | | at 0,1.0,-0.4 3 | chime@Waffles ; heartbeat@run
So I wrote down all my ^questions. | LITH() | moi determined think | up | tick@wrote ; tick@questions

Eleven fifty-nine. I sat down on the ^floor. | DGN() | | at 0,1.0,-1.6 4 | tick ; heartbeat@floor
The clock went ^ding. | nplace(hour=0, minute=0) | | HORL | bell@ding ; bell
"Hi," said Waffles. He had a really ^deep voice. | DGN() | | at 0,1.1,-1.6 3 | magic@Hi ; boing@deep
"Are you ^happy?" I asked. "Every day," he said. "At four. When you come home." | LITH() | moi cry smile * | cl | heartbeat@happy ; hearts@home
"Is the vacuum ^bad?" "It's just loud. I was being dramatic." | DGN() | | at 0,1.1,-1.6 2.8 | boing@vacuum ; pop@dramatic
"I love you," I ^said. "I know," he said. "You say it with the cheese." | LITH() | moi love * | cl | hearts@love ; hearts@cheese
Ten seconds left. I was ^crying. Waffles wasn't. | LITH() | moi cry | cl .9 | tick@Ten ; tick@seconds ; tick@crying
He was looking at something ^behind me. | DGN() | | at 0,1.15,-1.6 2.3 | heartbeat ; sting@behind
"Quick," he said. "I've been barking at him for ^years. Who's the man in your closet?" | NOIR(*eyes(1.2, -3.4, 1.8, "#ffe040", 1.1)) | moi@-.3 shocked | up 1.2 | thud@barking ; heartbeat@man ; sting@closet
And the clock said twelve oh ^one. | nplace(hour=0, minute=1) | | HORL | tick@clock ; bell@one ; thud
"^Woof," said Waffles. | DGN() | | at 0,1.15,-1.6 2 | pop@Woof ; sting
Subscribe for ^part two! | NOIR(*eyes(0, -3.4, 1.7, "#ffe040", 1.4)) | | at 0,1.6,-3.4 4 | "PART 2?" ; creak
''', "Here, dogs can talk for one minute a year 🐶 (Part 1)")
