import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_go import *
star({"skin": "#f0c8a0", "shirt": "#e8a03a", "shirt_detail": "scarf", "shirt2": "#3a7ae0", "pants": "#3a3a4a", "shoes": "#f4f4f8", "hair": {"style": "pigtails", "color": "#3a2414"}}, ("#3a2414", "bun", "#8a4a6a"))
CAST["glace"] = dict(CAST["moi"], skin="#a8c8e0", shirt="#6a8aa8", shirt2="#8aa8c8", pants="#4a6a8a", hair={"style": "short", "color": "#5a7a9a"})
def IC(*p, night=False, c="#b8dcf0", pine=True, **k):   # a frozen lake with snow banks and pines
    o = [B(0, -3, 16, 0.03, 15, 0.0, c), B(0, -11, 18, 0.5, 2, 0, "#cdd8e6")] + [B(s * 6.4, -4, 2, 0.4, 13, 0, "#cdd8e6") for s in (-1, 1)]
    o += [B(x, z, 0.03, 0.012, 1.6, 0.026, "#e8f4fa", ry=r) for x, z, r in ((-1.1, -0.5, 30), (0.9, -1.2, -40), (-0.5, -2.4, 10))]
    if pine:
        for x, z in ((-4.2, -8.5), (-2.0, -9.3), (1.6, -9.0), (3.9, -8.2)): o += [B(x, z, 0.3, 0.8, 0.3, 0, "#5a3a22"), B(x, z, 1.8, 0.8, 1.8, 0.8, "#2a5a4a"), B(x, z, 1.3, 0.8, 1.3, 1.6, "#34705a"), B(x, z, 0.7, 0.8, 0.7, 2.4, "#3f8468"), B(x, z, 0.74, 0.12, 0.74, 3.2, "#cdd8e6")]
    return champ(*o, *p, night=night, **k)
NC = lambda *p: IC(*p, night=True, c="#5a86a8"); Z0["IC"] = 0.0; Z0["NC"] = 0.0; LOOKS = {"IC": "MORNING", "NC": "NIGHT"}
def BK(*a): return [dict(q, at=[-q["at"][0], q["at"][1]]) for q in WR(*a)]
TOP = "X([0, 3.0, 2.1], [0, 0, 0.3], [0, 2.45, 1.7])"
PX = {"A": "757755", "B": "65656", "C": "74447", "D": "65556", "E": "74647", "G": "74557", "H": "55755", "I": "72227", "L": "44447", "M": "57555", "N": "65555", "O": "75557", "R": "65655", "S": "74717", "T": "72222", "U": "55557", "W": "55775", "Y": "55722", "9": "75717", ".": "00002", "?": "71302", " ": "00000"}; PX["A"] = "75755"
def WR(t, z=0.2, w=1.5, h=0.4, c="#2a4a6a"):   # letters cut into the ice, made of tiny flat blocks
    n = len(t) * 4 - 1; u = min(w / n, h / 5); o = []
    for i, ch in enumerate(t):
        for r, v in enumerate(PX[ch]):
            for k in range(3):
                if int(v) >> (2 - k) & 1: o.append(B((i * 4 + k - (n - 1) / 2) * u, z + (r - 2) * u * 1.25, u * 1.02, 0.012, u * 1.27, 0.028, c))
    return o
go('''
In this town, we skate on the lake. But nobody ^writes on it. | IC() | lea happy dance | full | hook "DON'T WRITE ON IT" ; chime@skate ; sting@writes
You know. With your skates. Your ^name, or a heart. | IC() | moi smile shrug | up | tick@skates ; tick@name
There's a big ^sign. Everybody thinks it's for the ice. | IC(B(0, 0, 0.12, 1.2, 0.1, 0, "#6b4226"), B(0, 0.05, 1.4, 0.8, 0.06, 1.0, "#f4ecd0"), TXT("DO NOT WRITE", 0, 0.1, 1.55, 1.1, 0.2, "#c8202e"), TXT("ON THE LAKE", 0, 0.1, 1.24, 1.0, 0.18, "#2a2a3a")) | | at 0,1.3,0 3.8 | thud@sign ; tick@ice
The mayor says he'll tell us when we're ^older. He's been saying that to my grandpa. | rue()/OVERCAST | maire worried | up 1.1 | tick@older ; boing@grandpa

Last night, I went out there by ^myself. | NC() | moi smile | full 1.1 | heartbeat@myself
And I wrote: ^hey. | NC(*WR("HEY", 0.2, 1.0, 0.5)) | | TOP | tick@wrote ; chime@hey
That's all. Just ^hey. | NC() | moi smug shrug | up | tick@all ; boing@hey
I did one lap. I came ^back. | NC() | moi happy | full | tick@lap ; heartbeat@back
Under my word, there was another ^one. | NC(*WR("HEY", -0.25, 1.0, 0.45), *BK("HEY", 0.45, 1.0, 0.45, "#e8fcff")) | | TOP | heartbeat@Under ; sting@one
It was ^backwards. | = | | X([0, 1.9, 1.3], [0, 0, 0.4], [0, 1.4, 1.0]) | sting
Like somebody wrote it from ^below. | NC() | moi shocked | cl | heartbeat@somebody ; sting@below

I should've gone home. I wrote: who are ^you? | NC(*WR("WHO ARE", -0.1, 1.15, 0.3), *WR("YOU?", 0.38, 1.15, 0.3)) | | TOP | thud@home ; tick@you
I waited. The ice went ^crack. | NC() | moi worried | cl | heartbeat@waited ; thud@crack ; shake@crack
Sam. I was ^nine. | NC(*WR("SAM. 9.", 0.1, 1.15, 0.34, "#e8fcff")) | | TOP | heartbeat@Sam ; heartbeat@nine
I know that ^name. It's on the bench. | NC(B(0, 0, 1.9, 0.1, 0.5, 0.5, "#8a5a34"), B(0, -0.22, 1.9, 0.5, 0.08, 0.7, "#8a5a34"), *[B(s * 0.8, 0, 0.1, 0.5, 0.4, 0, "#3a3a44") for s in (-1, 1)], B(0, -0.16, 0.8, 0.26, 0.03, 0.82, "#e0c060"), TXT("FOR SAM, 1961", 0, -0.13, 0.95, 0.66, 0.12, "#2a2018")) | | at 0,0.8,0 3.2 | heartbeat@name ; sting@bench
Are you ^cold? I wrote. | NC(*WR("ARE YOU", -0.1, 1.15, 0.3), *WR("COLD?", 0.38, 1.15, 0.3)) | | TOP | tick@cold
It took a really long ^time. | NC() | moi sad | cl | heartbeat ; heartbeat@time
Not ^anymore. He let go. | NC(*WR("NOT ANYMORE.", -0.1, 1.3, 0.24, "#e8fcff"), *WR("HE LET GO.", 0.3, 1.3, 0.24, "#e8fcff")) | | TOP | chime@anymore ; sting@go
Who let ^go? | NC() | moi scared * | cl .9 | heartbeat
Look ^down. | NC(*[glow(s * 0.28, 0.35, 0.3, 0.012, 0.22, 0.03, "#ffe040", 1.2) for s in (-1, 1)], B(0, 0.2, 1.8, 0.01, 1.3, 0.022, "#16283a")) | | TOP | thud ; sting@down ; shake@down
Subscribe for ^part two! | NC() | moi shocked | cl .85 | "PART 2?" ; thud ; shake
''', "Here, never write on the frozen lake ⛸️ (Part 1)")
