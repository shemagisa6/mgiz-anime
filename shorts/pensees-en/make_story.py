import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#d8a078", "shirt": "#e85a8a", "shirt_detail": "collar", "shirt2": "#ffffff", "pants": "#4a5a8a", "shoes": "#ffffff", "hair": {"style": "long", "color": "#2a160c"}}, ("#2a160c", "bun", "#4a8a7a"),
     leo={"skin": "#d8a078", "shirt": "#3a4a6a", "shirt_detail": "plain", "shirt2": "#ffffff", "pants": "#2a2a3a", "hair": {"style": "messy", "color": "#2a160c"}})
go('''
In this town, on Sundays, everybody hears your ^thoughts. | rue() | moi shocked | up | hook "THEY CAN HEAR" ; bell@Sundays ; sting@thoughts
From four to ^five. All of them. Out loud. | place(hour=4, minute=0) | | HORL | bell ; tick@five
"Nice hat," said my neighbor. And his head said, "That's a ^lampshade." | rue() | mamie@-.5 proud ; papi@.5 embarrassed | two | chime@Nice ; boing@lampshade
So people stay ^home. They hum. They think about soup. | KI() | papi worried * | up | click@home ; chime@hum ; boing@soup
The mayor thinks about ^ducks. Just ducks. For an hour. | place() | maire worried | cl | boing@ducks ; boing ; tick@hour

We never do anything on ^Sundays. We just sit there. Mom, me, and my big brother. | KI() | maman@-.45 smile ; moi@.45 smile | two | tick@Sundays ; tick
My brother's name is ^Leo. He's sixteen. He's always fine. | KI() | leo smile | up | chime@Leo ; ding@fine
"How was school?" "^Fine." "How are you?" "Fine." | KI() | leo smile * | cl | tick@school ; tick@you
He never comes down on Sundays. He says he's got ^homework. | LITH() | moi confused shrug | up | tick@down ; heartbeat@homework
Last Sunday, at ten past four, I went up to get my ^charger. | LITH() | moi happy | up | creak@up ; tick@charger
His door was closed. But I could ^hear it. | CL(B(0, -1.05, 1.8, 2.75, 0.1, 0, "#c8b898"), B(0, -1.0, 1.5, 2.6, 0.1, 0, "#4a6a9a"), B(0.6, -0.9, 0.14, 0.14, 0.12, 1.2, "#e0b040")) | | at 0,1.3,-1 4.6 | heartbeat@closed ; sting@hear
"I'm so ^tired," it said. "I'm so tired of being fine." | LITH() | leo sad | cl | heartbeat@tired ; heartbeat@fine
I stood there. I didn't know what to ^do. | LITH() | moi sad | cl | heartbeat ; heartbeat@do
Then I remembered that he could hear me, ^too. | LITH() | moi shocked | cl .9 | sting@too
So I sat down against his door. And I ^thought, as loud as I could: | CL(B(0, -2.05, 1.8, 2.75, 0.1, 0, "#c8b898"), B(0, -2.0, 1.5, 2.6, 0.1, 0, "#4a6a9a")) | moi@0,-1.5 sad sit | full | thud@door ; heartbeat@loud
"You don't have to be fine with ^me." | CL(B(0, -2.05, 1.8, 2.75, 0.1, 0, "#c8b898"), B(0, -2.0, 1.5, 2.6, 0.1, 0, "#4a6a9a")) | moi@0,-1.5 cry sit | cl | hearts@me ; heartbeat
It was quiet for a long time. And then the door ^opened. | LITH() | leo cry hug | up | heartbeat@quiet ; creak@opened ; hearts@opened
Subscribe. And tell me: who would you ^listen to? | LITH() | moi@-.45 cry ; leo@.45 cry | two | "WHO WOULD YOU LISTEN TO?"@who ; hearts@listen
''', "Here, everybody hears your thoughts on Sundays 💭")
