import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#4ab08a", "shirt_detail": "number", "shirt2": "#ffffff", "pants": "#4a5a8a", "shoes": "#f4f4f4", "hair": {"style": "messy", "color": "#8a5a2a"}}, ("#8a5a2a", "long", "#e8a04a"),
     soeur={"skin": "#f0c8a0", "shirt": "#8a5ac8", "shirt_detail": "collar", "pants": "#3a3a4a", "hair": {"style": "ponytail", "color": "#8a5a2a"}, "scale": 0.94})
PCK = lambda x=0, z=-1.75, y=0.94, n=5: [B(x, z, 0.8, 0.04, 0.6, y, "#f4f4fa")] + [B(x + 0.02 * (i % 2), z, 0.56, 0.085, 0.46, y + 0.04 + 0.1 * i, "#e8b468" if i % 2 else "#c8823a") for i in range(n)] + [B(x, z, 0.16, 0.06, 0.14, y + 0.04 + 0.1 * n, "#fff0a0")]
DATE = lambda *p, **k: CL(B(0, -1.0, 1.6, 1.7, 0.05, 0.75, "#f8f6ee"), B(0, -0.97, 1.6, 0.42, 0.05, 2.03, "#c83a3a"), TXT("FEBRUARY", 0, -0.93, 2.24, 1.3, 0.28, "#ffffff"), TXT("30", 0, -0.96, 1.4, 1.1, 0.85, "#2a2a3a"), *p, **k)
CAD = lambda *p: HAL(B(0, -3.9, 1.3, 1.5, 0.06, 1.35, "#7a5232"), B(0, -3.86, 1.1, 1.3, 0.05, 1.45, "#cfe4ee"), B(0, -3.82, 0.55, 0.5, 0.04, 1.85, "#f0c8a0"), B(0, -3.81, 0.6, 0.16, 0.05, 2.25, "#8a5a2a"), B(0, -3.82, 0.85, 0.4, 0.04, 1.45, "#4ab08a"), *[B(s * 0.12, -3.78, 0.06, 0.1, 0.02, 2.05, "#14141c") for s in (-1, 1)], B(0, -3.78, 0.18, 0.035, 0.02, 1.93, "#8a3a2a"), *[B(s * 0.1, -3.78, 0.035, 0.06, 0.02, 1.945, "#8a3a2a") for s in (-1, 1)], B(0, -3.7, 2.2, 0.08, 0.5, 0.95, "#7a5232"), *[P("flower", x, -3.6, y=1.03, color=c) for x, c in ((-0.85, "#f0a0c0"), (-0.65, "#ffffff"), (0.65, "#ffffff"), (0.85, "#f0a0c0"))], *[P("candle", x, -3.55, y=1.03) for x in (-0.3, 0.3)], *p)
go('''
In this town, there's a February ^thirtieth. | DATE() | | at 0,1.68,-1 4.5 | hook "FEBRUARY 30" ; bell ; sting@thirtieth
It's not on your calendar. It only comes when you ^need it. | rue()/MORNING | moi smile | up | tick@calendar ; magic@need
On that day, you get one more day with somebody who's ^gone. | place()/SUNSET | papi@-.4 love ; mamie@.4 love | two | heartbeat@more ; chime@gone
Breakfast to ^bedtime. There's just one rule. | rue() | prof worried * | up | tick@Breakfast ; tick@bedtime ; thud@rule
You don't tell them they're ^gone. | rue() | prof sad | cl 1.1 | heartbeat ; sting@gone

This morning, my mom made ^pancakes. On a school day! | KI(*PCK()) | moi amazed cheer | at 0,1.35,-2.5 3.6 | ding@pancakes ; confetti@school
My dad didn't go to work. We played ^soccer. He let me win. | champ(P("ball", 0.1, 0.3)) | papa@-.55 happy cheer ; moi@.55 happy cheer | two 1.3 | boing@soccer ; chime@win
We had ice cream for ^lunch. Nobody said no. | KI() | maman smile ; moi happy laugh | two 1.25 | ding@lunch ; boing@no
My big sister ^hugged me. She never hugs me. | SAL() | soeur@.33 love hug ; moi@-.33 surprised | two | hearts ; boing@never
It was the best day of my ^life. | champ()/SUNSET | moi happy jump | full | chime ; sparkles

And at bedtime, my mom wouldn't let go of my ^hand. | LIT() | maman@.4 sad ; moi@-.4 smile | two | heartbeat@hand
"Who are ^we getting today?" I said. "Is it Grandma?" | LIT() | moi happy * | cl | chime@Grandma
Nobody ^answered. | LIT() | maman@-.4 cry ; papa@.45 cry | two 1.3 | heartbeat ; thud
Then I saw the picture in the ^hall. There were flowers all around it. | CAD() | | at 0,1.65,-3.8 4.9 | heartbeat@hall ; heartbeat@flowers
It was ^me. | CAD() | | at 0,2.0,-3.8 2.3 | sting ; heartbeat

"Five more ^minutes?" I said. | LIT() | moi smile * | cl | heartbeat ; chime@minutes
"As long as you ^want," said my mom. | LIT() | maman@.33 cry hug ; moi@-.33 smile hug | two | hearts ; chime@want
Subscribe. And go hug ^somebody. | CAD()/NIGHT | | at 0,1.9,-3.8 3.0 | heartbeat@hug ; sparkles@somebody
''', "Here, there's a February 30th 📅")
