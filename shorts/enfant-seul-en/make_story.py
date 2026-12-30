import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#d8a074", "shirt": "#f0503a", "shirt_detail": "hoodie", "pants": "#3a4a6a", "shoes": "#f4f4f4", "hair": {"style": "messy", "color": "#1a120e"}}, ("#1a120e", "ponytail", "#5a9ad8"),
     faux={"skin": "#d8a074", "shirt": "#5a9ad8", "shirt_detail": "scarf", "shirt2": "#f4f0e0", "pants": "#2a2a3a", "hair": {"style": "ponytail", "color": "#1a120e"}})
go('''
In this town, your parents are not allowed to leave you ^alone. | rue() | moi@-.45 worried ; maman@.45 worried | two | hook "NEVER ALONE" ; heartbeat ; sting@alone
Not for an hour. Not for a ^minute. | nplace(hour=7, minute=0) | | HORL | tick@hour ; tick@minute
Because if a house has only one kid in it, the house ^calls somebody. | nrue(P("house", 0, -3.2, w=4, d=2)) | | at 0,1.6,-2.4 5.0 | heartbeat@kid ; bell@calls ; sting
And somebody ^comes. | nrue() | faux@0,-1.4 r180 neutral | full | thud@comes

Tonight, my mom ran out to buy ^milk. "Two minutes," she said. | KIN() | maman worried * wave | up | tick@milk ; tick@Two
The door closed. The light went ^yellow. | NOIR(P("door", 0, -4.2)) | | at 0,1.4,-4 3.6 | thud@closed ; click ; sting@yellow
Then the phone rang. In the wall. We don't have a ^phone in the wall. | KIN() | moi scared look_around | up | bell ; bell@rang ; sting@phone
Somebody picked it ^up. | KIN() | moi shocked | cl | click@up ; heartbeat
"Yes," said the ^wall. "Just one. He's eight. He's very quiet." | VIDE() | | at 0,1.4,-3 3.0 | heartbeat ; sting@wall ; heartbeat@quiet
I ran to my room. I heard the ^key. | LIT() | moi scared | up | thud ; click@key
"I'm home!" said ^Mom. | NOIR(P("door", 0, -4.2, open=0.6, glow="#ffd080")) | faux@0,-3.0 smile wave | full .95 | creak ; chime ; sting@Mom
She had the milk. She had her blue ^coat. | KIN() | faux smile hold h=cup | up | tick ; tick@coat
"Come eat," she said. She ^smiled. She kept smiling. | KIN() | faux smile * | cl | heartbeat@smiled ; heartbeat@kept
My mom's coat is blue. But my mom hates ^smiling when she's tired. | KIN() | moi worried | cl | heartbeat ; sting@smiling
"What's our ^password?" I asked. | KIN() | moi determined * | cl | tick@password
Her smile got ^bigger. "Milk," she said. | KIN() | faux happy * | cl .8 | sting@bigger ; heartbeat@Milk
We don't have a ^password. | KIN() | moi scared | cl .9 | heartbeat ; sting@password
And behind her, somebody was knocking on the door. "It's Mom! Why is it ^locked?" | NOIR(P("door", 0, -4.2)) | | at 0,1.4,-4 3.0 | thud ; thud@knocking ; thud@Mom ; sting@locked ; shake@locked
Subscribe for ^part two! | NOIR() | faux@0,-2.2 happy | cl .75 | "PART 2?" ; thud
''', "Here, parents can never leave you alone 🏠 (Part 1)")
