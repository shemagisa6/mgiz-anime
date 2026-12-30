import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e0a878", "shirt": "#3a7ad8", "shirt_detail": "pocket", "shirt2": "#ffffff", "pants": "#4a4a5a", "shoes": "#ffffff", "hair": {"style": "short", "color": "#2a1a12"}, "freckles": True}, ("#2a1a12", "ponytail", "#d86a8a"))
REC = lambda *l, red=(): CL(B(0, -1.0, 1.75, 3.0, 0.05, 0.1, "#fcfcf4"), *[B(-0.77 + 0.17 * i, -1.0, 0.12, 0.12, 0.05, 3.05, "#fcfcf4", rz=45) for i in range(10)], TXT("YOUR DAY", 0, -0.96, 2.7, 1.5, 0.3, "#14141c"), B(0, -0.96, 1.5, 0.03, 0.02, 2.5, "#8a8a92"), *[TXT(t, 0, -0.96, 2.2 - 0.33 * i, 1.6, 0.24, "#d8202e" if i in red else "#2a2a3a") for i, t in enumerate(l)])
go('''
In this town, every day ends with a ^receipt. | REC("...") | | at 0,1.6,-1 5.6 | hook "TOTAL: ?" ; ding ; click@receipt
It comes out of the wall at nine o'clock. ^Zzzt. | LITH() | moi surprised | up | bell@nine ; creak@Zzzt
It tells you everything you ^did. | REC("SMILES ... 14", "SNEEZES ... 3", "LIES ... 1") | | at 0,1.6,-1 5.2 | tick ; tick@everything ; tick@did
Fourteen smiles. Three sneezes. One ^lie. | LITH() | moi embarrassed | cl | chime@smiles ; pop@sneezes ; thud@lie
And if you still ^owe something, it's in red. | REC("SMILES ... 14", "SNEEZES ... 3", "LIES ... 1", "OWED: 1 SORRY", red=(3,)) | | at 0,1.6,-1 5 | sting@owe ; thud@red
I owed my sister a sorry. So I went and ^paid it. She was asleep. It still counts. | LITH() | moi smile * | cl | heartbeat@sorry ; ding@paid ; boing@counts
The mayor's receipt is always nine feet ^long. | place() | maire embarrassed | up | boing@long

But last night, mine had something at the ^bottom. | LITH() | moi confused hold | up | bell@night ; heartbeat@bottom
"Owed: one phone ^call. Last chance." | REC("SMILES ... 9", "BURPS ... 6", "OWED: 1 CALL", "LAST CHANCE", red=(2, 3)) | | at 0,1.6,-1 4.8 | heartbeat@call ; sting@chance
Call ^who? I turned it over. | LITH() | moi worried | cl | heartbeat@who ; tick@over
There was one tiny ^word. "Grandpa." | CL(B(0, -1.0, 1.75, 3.0, 0.05, 0.1, "#f4f4ea"), TXT("GRANDPA", 0, -0.96, 1.6, 1.4, 0.34, "#d8202e")) | | at 0,1.6,-1 4.6 | heartbeat@tiny ; sting@Grandpa
He'd called me on Sunday. I said that I'd call him ^back. | HAL() | moi embarrassed phone | up | bell@Sunday ; heartbeat@back
It was nine fifty-eight. I ^ran. | HAL()/DARK | moi scared run | full | tick@nine ; thud@ran
It rang. It rang. It ^rang. | HAL()/DARK | moi scared phone | cl | bell@rang ; bell ; bell ; heartbeat
"^Hello?" | KI() | papi@0 surprised phone | cl | chime@Hello ; hearts
We talked for two hours. About ^nothing. About a bird that he'd seen. | KI() | papi happy phone * | up | hearts@hours ; boing@bird
He's fine. He's ^ninety-one, and he's fine. | KI() | papi laugh | cl | chime@fine ; ding
And this morning, there was a new ^receipt. | LITH()/MORNING | moi smile hold | up | creak@receipt ; ding
It just said: "^Paid." | REC("CALLS ... 1", "LAUGHS ... 22", "BIRDS ... 1", "PAID") | | at 0,1.6,-1 4.8 | ding@Paid ; hearts ; confetti
Subscribe. And go and check the ^back of yours. | HAL() | moi happy point | up | "WHO DO YOU OWE?"@check ; chime@back
''', "Here, every day ends with a receipt 🧾")
