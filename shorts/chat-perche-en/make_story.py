import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#c98a5e", "shirt": "#f05a3a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#2a3a5a", "shoes": "#f4f4f4", "hair": {"style": "spiky", "color": "#20140e"}}, ("#20140e", "ponytail", "#4ab08a"))
go('''
In this town, we've been playing the same game of tag since nineteen ^twelve. | place() | moi@-.5 happy run ; lea@.5 scared run | two | hook "TAG. YOU'RE IT." ; thud ; ding@twelve
Nobody ever said stop. So it never ^stopped. | rue() | papi worried look_around | up | tick@stop ; heartbeat@stopped
There's always one person who's ^it. And only they know. | rue() | boulanger@-1.0 smug ; prof@0 smug ; mamie@1.0 smug | two 1.1 | heartbeat ; sting@it
That's why nobody shakes hands ^here. Nobody hugs. | rue() | maman@-.5 worried cross_arms ; papa@.5 worried cross_arms | two | tick@hands ; boing@hugs
When you buy bread, the baker ^throws it. | rue() | boulanger happy wave | up | tick@bread ; boing@throws
My grandpa was it for ^eleven months, once. He never told anybody. He was too embarrassed. | KI() | papi embarrassed * | up | thud@eleven ; boing@embarrassed
He got rid of it at the ^dentist. | KI() | papi laugh | cl | boing@dentist

There's just one other ^rule. | place() | maire worried point_up * | up | tick ; sting@rule
Every new year, at midnight, whoever's it has to go into the ^forest. | foret() | | at 0,1.6,-3 5.4 | bell@midnight ; heartbeat ; sting@forest
And in the morning, somebody ^else is it. | foret()/MORNING | | at 0,1.6,-3 4.4 | heartbeat@morning ; sting@else
Nobody ever goes ^twice. | rue() | maman scared * | cl | heartbeat ; thud@twice
Some of them come back really ^quiet. Some of them just don't come back. | foret() | | at 0,1.6,-3 3.8 | heartbeat@quiet ; sting@don't

Tonight's the last night of the ^year. | nplace(hour=11, minute=40) | | HORL | bell ; tick@year
I was running home. I was being ^careful. | nrue() | moi scared run | full | thud ; heartbeat@careful
My best friend was waiting at my ^door. Crying. | nrue() | lea cry | up | heartbeat@door ; heartbeat@Crying
"I'm sorry," she said. "I'm really ^sorry." | nrue() | lea cry * | cl | heartbeat ; heartbeat@sorry
And she touched my ^arm. | nrue() | lea@.42 cry reach r-60 ; moi@-.42 shocked r60 | two | thud@arm ; sting ; shake@arm
"^Tag." | nrue() | lea cry * | cl .85 | thud@Tag ; flash@Tag
It's eleven fifty-^eight. | nplace(hour=11, minute=58) | | HORL | tick ; tick ; sting
And every door on the street just ^locked. | nrue() | moi scared look_around | full 1.1 | click ; click@door ; click ; thud@locked
Subscribe for ^part two! | foret() | moi@0,-1 r180 scared | full | "PART 2?" ; bell
''', "Here, the game of tag never ended 🏃 (Part 1)")
