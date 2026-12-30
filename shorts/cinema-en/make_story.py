import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#e0a880", "shirt": "#c83a3a", "shirt_detail": "open", "shirt2": "#f4f4f4", "pants": "#2a2a3a", "shoes": "#ffffff", "hair": {"style": "ponytail", "color": "#3a1e10"}}, ("#3a1e10", "long", "#5a8ac8"))
CAST["big"] = dict(CAST["moi"]); CAST["old"] = dict(CAST["mamie"], shirt="#c83a3a", shirt_detail="open", shirt2="#f4f4f4", hair={"style": "ponytail", "color": "#e8e8ee"})
SC = lambda *p, bg="#f4ecd8": dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#1a1018", wall_texture="plaster", floor="#2a1620", pieces=[B(0, -3.4, 2.5, 3.0, 0.06, 0.5, "#0a0a0e"), glow(0, -3.35, 2.3, 2.8, 0.04, 0.6, bg, 0.5), B(-1.5, -3.2, 0.4, 3.6, 0.2, 0, "#a81e2a"), B(1.5, -3.2, 0.4, 3.6, 0.2, 0, "#a81e2a"), *[B(x, -0.9, 0.55, 0.75, 0.2, 0, "#7a1a26") for x in (-1.3, -0.65, 0, 0.65, 1.3)], *p])
SIT = lambda *p: dict(type="room", style="hall", furnish=False, night=True, window_x=30, wall="#1a1018", wall_texture="plaster", floor="#2a1620", pieces=[*[B(x, -2.0, 0.8, 1.35, 0.2, 0, "#8a1e2c") for x in (-1.8, -0.9, 0, 0.9, 1.8)], *p])
LOOKS = {"SC": "INDOOR_COOL", "SIT": "INDOOR_COOL"}; ZS = {"SC": -2.6, "SIT": -1.5}
go('''
In this town, the movie theater only shows one ^movie. | SC() | big@0,-2.9 y.62 happy | at 0,1.7,-3 6.6 | hook "NOW PLAYING: YOU" ; click ; sting@movie
Yours. | SC() | big@0,-2.9 y.62 smile wave | at 0,1.8,-3 5.6 | magic@Yours ; ding
You sit down, and it's your whole ^life. From the beginning. | SIT() | moi amazed | up | chime@life ; tick@beginning
People ^cry. People laugh. The mayor always leaves during fourth grade. | SIT() | maire embarrassed | up | hearts@cry ; boing@fourth
And when it gets to today, the lights come ^on. That's the rule. It never shows tomorrow. | SIT() | mamie smile | up | click@lights ; thud@tomorrow
I go every ^Saturday. It's two dollars. You get popcorn. | SIT() | moi happy eat | up | tick@Saturday ; pop@popcorn

This Saturday, it was the usual. My first ^steps. I hit a table. | SC() | big@0,-2.9 y.62 embarrassed walk | at 0,1.8,-3 5.6 | boing@table
The time I threw up on a ^horse. | SC() | big@0,-2.9 y.62 sad | at 0,1.8,-3 5.2 | boing@horse
Breakfast. This ^morning. Me, walking into the theater. | SC(bg="#d8e8f4") | big@0,-2.9 y.62 smile walk | at 0,1.8,-3 5.2 | tick@Breakfast ; tick@morning ; heartbeat@theater
Me, sitting ^down. | SC(bg="#6a5a78") | big@0,-2.9 y.62 happy sit | at 0,1.7,-3 5 | heartbeat@down
And the lights didn't come ^on. | SIT()/DARK | moi confused look_around | up | heartbeat ; sting@on
The movie kept ^going. | SC(bg="#6a5a78") | big@0,-2.9 y.62 confused look_around | at 0,1.7,-3 5 | thud@going
On the screen, I was looking ^around. So I looked around. | SIT()/DARK | moi scared look_around | cl | heartbeat@looking ; heartbeat@around
On the screen, somebody was sitting right ^behind me. | SC(*eyes(0.55, -3.1, 2.4, "#ffe040", 0.8), bg="#4a3a58") | big@-.2,-2.9 y.62 scared | at 0,1.8,-3 4.8 | thud@somebody ; sting@behind
I didn't turn ^around. I just watched. | SIT()/DARK | moi shocked | cl .9 | heartbeat ; heartbeat@watched
And on the screen, I got up, and I ran for the ^door. | SC(bg="#4a3a58") | big@0,-2.9 y.62 scared run | at 0,1.8,-3 5 | thud@ran ; thud@door
And then the words came up. The ^End. | SC(TXT("THE END", 0, -3.2, 2.0, 2.0, 0.5, "#ffffff"), bg="#0a0a10") | | at 0,1.8,-3 5 | thud@words ; sting@End ; shake@End
Okay. So I ^don't run for the door. | SIT()/DARK | moi determined | cl .85 | heartbeat@Okay ; thud@door
Subscribe for ^part two! | SIT(*eyes(0.6, -2.4, 1.9, "#ffe040", 1.0))/DARK | moi@-.25 scared | up | "PART 2?" ; creak ; sting
''', "Here, the movie is your whole life 🎬 (Part 1)")
