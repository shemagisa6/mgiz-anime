"""English versions: run the French storyboard of a story with an English voice.
shorts/<slug>-en/make_story.py calls run(slug, PHR, TEXTS, title, highlight).
PHR: French phrase used by W(...) -> English phrase, or (phrase, phrase after which to look for it).
TEXTS: every text shown in the picture, French -> English."""
import json, os, re, runpy, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lib_story as L
# One hero per story (user, 2026-12-25: game-avatar characters, never the same main character twice). Same hero in all parts of a story.
HERO = {
 "colis": {"skin": "#f0c096", "shirt": "#5a6470", "shirt_detail": "open", "shirt2": "#f4f4f4", "pants": "#2f5aa0", "shoes": "#e8e8ec", "hair": {"style": "waves", "color": "#6a3c1c", "color2": "#8a5228"}},
 "peur": {"skin": "#7a4a2c", "shirt": "#f0b820", "shirt_detail": "hoodie", "pants": "#22242c", "shoes": "#f4f4f4", "hair": {"style": "fade", "color": "#17120f"}, "hat": {"type": "headphones", "color": "#23232b", "color2": "#f0483e"}},
 "doudou": {"skin": "#f8d4b0", "shirt": "#5aa0e8", "shirt_detail": "moons", "shirt2": "#ffe27a", "pants": "#5aa0e8", "shoes": "#f4f4f4", "hair": {"style": "messy", "color": "#e8b83a", "color2": "#f6d264"}},
 "etiquette": {"skin": "#e8b88a", "shirt": "#2f8a4e", "shirt_detail": "open", "shirt2": "#f6efd8", "pants": "#c0a070", "shoes": "#5a3a22", "hair": {"style": "swoop", "color": "#191920", "color2": "#33333f"}, "glasses": True},
 "chaussures": {"skin": "#fbd9bd", "shirt": "#f4f4f4", "shirt_detail": "number", "shirt2": "#2a5ad0", "sleeve": "#2a5ad0", "sleeves": "short", "pants": "#3a4a6a", "hair": {"style": "messy", "color": "#d0591c", "color2": "#ea7a34"}, "hat": {"type": "cap_back", "color": "#d8323c"}, "freckles": True},
 "cloche": {"skin": "#a86a40", "shirt": "#e8642a", "shirt_detail": "half", "shirt2": "#6a2a8a", "pants": "#3a3a46", "shoes": "#f4f4f4", "hair": {"style": "curly", "color": "#2a1810", "color2": "#442818"}},
 "masque": {"skin": "#f4dcc8", "shirt": "#1e1e26", "shirt_detail": "bolt", "shirt2": "#b040f0", "pants": "#30303c", "shoes": "#b040f0", "hair": {"style": "anime", "color": "#dfe4f0", "color2": "#b8c4de"}},
 "deux-fois": {"skin": "#8a5634", "shirt": "#d02c3a", "shirt_detail": "stripes", "shirt2": "#f4f4f4", "pants": "#2a4a7a", "shoes": "#f4f4f4", "hair": {"style": "fade", "color": "#1a1210"}, "hat": {"type": "beanie", "color": "#2fa06a", "color2": "#f4f4f4"}},
 "lit": {"skin": "#ecc29a", "shirt": "#2a3a7a", "shirt_detail": "moons", "shirt2": "#e8ecff", "pants": "#2a3a7a", "shoes": "#c8d0f0", "hair": {"style": "bob", "color": "#1c1c26", "color2": "#32324a"}},
 "cent-mots": {"skin": "#6a4028", "shirt": "#12a0a0", "shirt_detail": "open", "shirt2": "#fff0d0", "sleeve": "#f0f0f0", "pants": "#26303c", "shoes": "#f0a020", "hair": {"style": "locs", "color": "#1c1410", "color2": "#4a2c18"}},
 "couleurs": {"skin": "#e8c49c", "shirt": "#2a6ae0", "shirt_detail": "star", "shirt2": "#9ad0ff", "pants": "#30508a", "shoes": "#1a3a8a", "hair": {"style": "swoop", "color": "#6a4020", "color2": "#8a5a30"}},
 "taille": {"skin": "#f2cca4", "shirt": "#26262e", "shirt_detail": "bolt", "shirt2": "#ffd02a", "pants": "#6a7a4a", "shoes": "#f4f4f4", "hair": {"style": "waves", "color": "#d8c070", "color2": "#f0dc96"}, "hat": {"type": "cap", "color": "#26262e", "color2": "#ffd02a"}},
 "fleurs": {"skin": "#6e4428", "shirt": "#7a3ad0", "shirt_detail": "hoodie", "pants": "#d8c49a", "shoes": "#f07a28", "hair": {"style": "afro", "color": "#17110e"}},
 "couronne-noire": {"skin": "#f6d2ae", "shirt": "#f4f4f4", "shirt_detail": "star", "shirt2": "#e02a3a", "sleeve": "#e02a3a", "pants": "#22242c", "shoes": "#e02a3a", "hair": {"style": "swoop", "color": "#a8281c", "color2": "#d04a2c"}},
 "lettre-du-futur": {"skin": "#d8a070", "shirt": "#e0a020", "shirt_detail": "stripes", "shirt2": "#5a3a1a", "pants": "#2a3a5a", "shoes": "#f4f4f4", "hair": {"style": "waves", "color": "#241812", "color2": "#3a281c"}, "glasses": True, "hat": {"type": "cap_back", "color": "#1a9a9a"}},
 "miroirs": {"skin": "#fadcc0", "shirt": "#2fa4a8", "shirt_detail": "hoodie", "pants": "#2a2a36", "shoes": "#f4f4f4", "hair": {"style": "anime", "color": "#1a1a26", "color2": "#3a5ae0"}},
 "pluie": {"skin": "#8a5634", "shirt": "#f2c81e", "shirt_detail": "open", "shirt2": "#2a6a8a", "pants": "#2a4a6a", "shoes": "#d83a2a", "hair": {"style": "locs", "color": "#2a1a10", "color2": "#c89040"}},
 "statues": {"skin": "#eec09a", "shirt": "#c8323a", "shirt_detail": "open", "shirt2": "#f0e8d8", "pants": "#3a4a3a", "shoes": "#5a3a22", "hair": {"style": "messy", "color": "#3a2416", "color2": "#5a3a24"}, "hat": {"type": "beanie", "color": "#2a5ad0", "color2": "#f4f4f4"}, "scarf": "#f0c030"},
 "reves-tele": {"skin": "#fbd9bd", "shirt": "#38a858", "shirt_detail": "number", "shirt2": "#f4f4f4", "pants": "#3a3a5a", "shoes": "#f4f4f4", "hair": {"style": "curly", "color": "#c8501c", "color2": "#e87830"}, "freckles": True, "glasses": True},
 "secrets": {"skin": "#c08a5c", "shirt": "#86c82a", "shirt_detail": "hoodie", "pants": "#4a3a6a", "shoes": "#f4f4f4", "hair": {"style": "side", "color": "#15151c", "color2": "#2c2c3a"}},
 "porte-interdite": {"skin": "#8a5634", "shirt": "#e8642a", "shirt_detail": "bolt", "shirt2": "#fff0c8", "pants": "#2a3a5a", "shoes": "#f4f4f4", "hair": {"style": "curly", "color": "#1c120c", "color2": "#3a2418"}, "glasses": True},
 "cle": {"skin": "#f4d0a8", "shirt": "#3a5ab8", "shirt_detail": "open", "shirt2": "#ffd84a", "pants": "#5a4632", "shoes": "#d83a2a", "hair": {"style": "messy", "color": "#8a4a20", "color2": "#a8622e"}},
 "minuit": {"skin": "#e0ac80", "shirt": "#6a4ab8", "shirt_detail": "moons", "shirt2": "#ffe27a", "pants": "#6a4ab8", "shoes": "#e0ac80", "hair": {"style": "spiky", "color": "#1a1a26", "color2": "#30303e"}},
 "fil": {"skin": "#6a4028", "shirt": "#f4f4f4", "shirt_detail": "half", "shirt2": "#2fa06a", "pants": "#3a3a46", "shoes": "#2fa06a", "hair": {"style": "fade", "color": "#14100e"}},
 "photos": {"skin": "#fadcc0", "shirt": "#1a9a9a", "shirt_detail": "stripes", "shirt2": "#f4f4f4", "pants": "#7a5a3a", "shoes": "#3a2a1a", "hair": {"style": "side", "color": "#e0b048", "color2": "#f0cc70"}, "freckles": True},
 "arbre": {"skin": "#f2c8a0", "shirt": "#f07aa0", "shirt_detail": "open", "shirt2": "#fff4e0", "pants": "#4a6a3a", "shoes": "#5a3a22", "hair": {"style": "waves", "color": "#3a2214", "color2": "#5a3822"}},
 "bouton": {"skin": "#7a4a2c", "shirt": "#2a5ad0", "shirt_detail": "number", "shirt2": "#ffd84a", "pants": "#26262e", "shoes": "#ffd84a", "hair": {"style": "afro", "color": "#17110e"}},
 "telephone": {"skin": "#ecc29a", "shirt": "#f0b820", "shirt_detail": "hoodie", "pants": "#3a4a6a", "shoes": "#f4f4f4", "hair": {"style": "bob", "color": "#1c1c26", "color2": "#32324a"}, "glasses": True},
 "annees": {"skin": "#e0a878", "shirt": "#c8323a", "shirt_detail": "stripes", "shirt2": "#f6ecd8", "pants": "#4a4a4a", "shoes": "#3a2a1a", "hair": {"style": "side", "color": "#4a2c18", "color2": "#6a4226"}},
 "livre": {"skin": "#a86a40", "shirt": "#2fb4b0", "shirt_detail": "vest", "shirt2": "#f4ecd8", "pants": "#3a3a5a", "shoes": "#7a4a2a", "hair": {"style": "locs", "color": "#1c1410", "color2": "#3a2a1c"}, "glasses": True},
 "bus": {"skin": "#f6d2ae", "shirt": "#e8642a", "shirt_detail": "collar", "shirt2": "#f4f4f4", "pants": "#2a3a5a", "shoes": "#5a3a22", "hair": {"style": "messy", "color": "#1a1410", "color2": "#30241c"}, "scarf": "#2a8ac0"},
 "ballon": {"skin": "#8a5634", "shirt": "#3a9ae0", "shirt_detail": "stripes", "shirt2": "#f4f4f4", "pants": "#c8a878", "shoes": "#d83a2a", "hair": {"style": "curly", "color": "#17110e", "color2": "#2c1c14"}, "hat": {"type": "cap", "color": "#f0c030", "color2": "#d83a2a"}},
 "bonheur": {"skin": "#fbd9bd", "shirt": "#f0c030", "shirt_detail": "star", "shirt2": "#f4f4f4", "pants": "#3a6ab8", "shoes": "#f4f4f4", "hair": {"style": "swoop", "color": "#c8601c", "color2": "#e88a3a"}, "freckles": True},
 "ascenseur": {"skin": "#a86a40", "shirt": "#8a3ad0", "shirt_detail": "number", "shirt2": "#f4f4f4", "pants": "#26262e", "shoes": "#8a3ad0", "hair": {"style": "fade", "color": "#14100e"}, "glasses": True},
 "radio": {"skin": "#ecc29a", "shirt": "#2f8a6a", "shirt_detail": "vest", "shirt2": "#f6ecd8", "pants": "#5a3a2a", "shoes": "#2a1a10", "hair": {"style": "bob", "color": "#7a3c1c", "color2": "#9a5228"}, "hat": {"type": "beanie", "color": "#c8323a", "color2": "#f4ecd8"}},
 "batterie": {"skin": "#f2c8a0", "shirt": "#2ac07a", "shirt_detail": "bolt", "shirt2": "#fff07a", "pants": "#2a3040", "shoes": "#2ac07a", "hair": {"style": "spiky", "color": "#e8c040", "color2": "#f8dc70"}},
 "prix": {"skin": "#8a5634", "shirt": "#5a6474", "shirt_detail": "hoodie", "pants": "#3a2a4a", "shoes": "#f4f4f4", "hair": {"style": "fade", "color": "#17110e"}},
 "ombre": {"skin": "#f4dcc8", "shirt": "#f4f4f4", "shirt_detail": "stripes", "shirt2": "#22242c", "pants": "#22242c", "shoes": "#d8323c", "hair": {"style": "bob", "color": "#15151c", "color2": "#2c2c3a"}},
 "coeur": {"skin": "#c08a5c", "shirt": "#d8323c", "shirt_detail": "half", "shirt2": "#f4e8d8", "pants": "#2a3a5a", "shoes": "#f4f4f4", "hair": {"style": "waves", "color": "#1c1410", "color2": "#38281c"}, "freckles": True},
 "minuteur": {"skin": "#fadcc0", "shirt": "#1a6ad0", "shirt_detail": "vest", "shirt2": "#f4f4f4", "pants": "#5a4632", "shoes": "#3a2a1a", "hair": {"style": "messy", "color": "#a8401c", "color2": "#c85a2c"}, "glasses": True},
}
MOMS = [("#5a3820", "long", "#d8563a"), ("#17120f", "bun", "#2a9a8a"), ("#d8a840", "ponytail", "#7a5ad0"), ("#1c1c26", "bob", "#e0a020"), ("#c8602a", "long", "#3a8a5a"), ("#2a1810", "curly", "#d04a8a"),
        ("#b8c0d8", "ponytail", "#4a4a5a"), ("#1a1210", "curly", "#e8a030"), ("#1c1c26", "long", "#5a9ad8"), ("#1c1410", "ponytail", "#c84848"), ("#6a4020", "bob", "#8a6ad0"), ("#e0c878", "long", "#48a070")]
MOMS2 = [("#17110e", "afro", "#e06a3a"), ("#a8281c", "long", "#3a8ab0"), ("#241812", "bun", "#c84a8a"), ("#1a1a26", "bob", "#e8b030"), ("#2a1a10", "curly", "#7a4ac0"), ("#3a2416", "ponytail", "#2a8a6a"), ("#c8501c", "long", "#4a6ad8"), ("#15151c", "bob", "#e05a9a"), ("#1c120c", "afro", "#3a9ab0"), ("#8a4a20", "ponytail", "#c84a5a"), ("#1a1a26", "long", "#e8a0b8"), ("#14100e", "curly", "#d8a020"), ("#e0b048", "bun", "#b04a7a"), ("#3a2214", "ponytail", "#4a8ad0"), ("#17110e", "bun", "#e8b030"), ("#1c1c26", "long", "#7a4ac0"), ("#4a2c18", "bob", "#3a8a6a"), ("#1c1410", "curly", "#e06a3a"), ("#1a1410", "ponytail", "#3aa0a8"), ("#17110e", "afro", "#e8508a"), ("#c8601c", "bun", "#4a7ad8"), ("#14100e", "long", "#e8a030"), ("#7a3c1c", "curly", "#5a6ad0"), ("#d8b038", "long", "#d86a3a"), ("#17110e", "ponytail", "#e0a030"), ("#15151c", "long", "#c84a6a"), ("#1c1410", "bun", "#3a9a8a"), ("#a8401c", "bob", "#7a5ac0")]
def dress(slug):  # new cast for this story
    slug = slug if slug in HERO else re.sub(r"-\d+$", "", slug)  # parts of one story share the hero
    i = list(HERO).index(slug); h = dict(HERO[slug], kid=True); hc, st, sh = MOMS[i % len(MOMS)] if i < 12 else MOMS2[i - 12]; L.CAST["moi"] = h; L.CAST["moi_grand"] = dict({k: v for k, v in h.items() if k != "kid"}, beard=h["hair"]["color"])
    L.CAST["maman"] = {"skin": h["skin"], "shirt": sh, "shirt_detail": ["buttons", "collar", "open", "emblem"][i % 4], "shirt2": "#f6ecd8", "pants": ["#3a3a5a", "#5a4a3a", "#2a4a6a"][i % 3], "hair": {"style": st, "color": hc}}
    L.CAST["boulanger"] = dict(L.CAST["boulanger"], skin=["#e0a878", "#8a5634", "#f4cda8"][i % 3], pants=["#5a5a6a", "#3a5a8a", "#6a3a2a"][i % 3])
    L.CAST["mamie"] = dict(L.CAST["mamie"], shirt_detail=["scarf", "buttons", "collar"][i % 3])
    L.CAST["lea"] = dict(L.CAST["lea"], shirt=["#e8508a", "#30b0c0", "#f0a030", "#8a5ae0"][i % 4], pants="#2b2b3b", hair={"style": ["pigtails", "ponytail", "bob", "long"][i % 4], "color": ["#c8602a", "#2a1a10", "#e8c050", "#6a3a1c"][i % 4]})
def run(slug, phr, texts, title, highlight):
    dress(slug)
    w0, save0, miss, mt = L.W, L.save, [], []
    def tw(p, after=0, path="work/words.json"):
        if p not in phr: miss.append(p); return after
        e = phr[p]
        try:
            if isinstance(e, tuple): return w0(e[0], w0(e[1]))
            return w0(e)
        except SystemExit as x: miss.append(f"{p} -> {x}"); return 0
    def walk(o):
        if isinstance(o, dict): return {k: (tr(v) if k == "text" and isinstance(v, str) else walk(v)) for k, v in o.items()}
        return [walk(v) for v in o] if isinstance(o, (list, tuple)) else o
    def tr(t):
        if t in texts: return texts[t]
        if any(c.isalpha() for c in t): mt.append(t)
        return t
    def save(t, shots, cast, hl, music, **k):
        shots = walk(shots); ws = [s["w"] for s in shots]
        if miss or mt: print("MISSING", json.dumps(dict(phrases=miss, texts=sorted(set(mt))), ensure_ascii=False, indent=1)); raise SystemExit(1)
        bad = [(i, a, b) for i, (a, b) in enumerate(zip(ws, ws[1:])) if b <= a]
        if bad: raise SystemExit(f"shots out of order: {bad}")
        save0(title, shots, cast, highlight, music, **k)
        retime()
    L.W, L.save = tw, save
    runpy.run_path(os.path.join(HERE, slug, "make_story.py"))

# --- automatic version: French and English scripts have the same sentences, line by line, so every French word index is moved to the same place in the English sentence
def sentences(path):
    out, n = [], 0  # [(line, first word index, number of words)]
    for l, line in enumerate(x for x in open(path, encoding="utf-8") if x.strip()):
        cur = 0
        for t in re.sub(r"\[[^\]]+\]", " ", line).split():
            if any(c.isalnum() for c in t): cur += 1
            if re.search(r"[.!?…:][»\"”]?$", t) and cur: out.append((l, n, cur)); n += cur; cur = 0
        if cur: out.append((l, n, cur)); n += cur
    return out
def retime(path="story.json"):
    """An effect, title or event anchored on an earlier occurrence of its word (before its shot) moves to the occurrence inside the shot."""
    d = json.load(open(path)); ws = [L._norm(x["w"]) for x in json.load(open("work/words.json"))["words"]]; S = d["shots"]
    for i, s in enumerate(S):
        end = S[i + 1]["w"] if i + 1 < len(S) else len(ws)
        for o in s.get("fx", []) + s.get("sfx", []) + [e for a in s.get("actors", []) for e in a.get("events", [])]:
            w = o.get("w")
            if isinstance(w, int) and w < s["w"] - 3:
                j = next((j for j in range(s["w"], end) if ws[j] == ws[w]), None)
                if j is not None: print(f"shot {i + 1}: {o.get('kind') or o.get('type') or 'event'} {ws[w]!r} moved {w} -> {j}"); o["w"] = j
    d["style"] = "plastic"; json.dump(d, open(path, "w"), ensure_ascii=False, indent=1)

def auto(slug, phr, texts, title, highlight):
    fr = sentences(os.path.join(HERE, slug, "script.txt")); en = sentences("script.txt")
    a, b = [s[0] for s in fr], [s[0] for s in en]
    if a != b: raise SystemExit("different sentences: " + ", ".join(f"line {l + 1}: {a.count(l)} FR / {b.count(l)} EN" for l in sorted(set(a + b)) if a.count(l) != b.count(l)))
    def m(i):
        for (_, f, n), (_, e, k) in zip(fr, en):
            if i < f + n: return e + min(k - 1, round((i - f) * k / n))
        return en[-1][1] + en[-1][2] - 1
    words = [L._norm(t) for t in re.sub(r"\[[^\]]+\]", " ", open(os.path.join(HERE, slug, "script.txt"), encoding="utf-8").read()).split() if any(c.isalnum() for c in t)]
    dress(slug); w0, save0, back, numeric = L.W, L.save, {}, [True]
    def tw(p, after=0, path="work/words.json"):
        numeric[0] = False
        q = [L._norm(x) for x in p.split() if L._norm(x)]
        i = next((i for i in range(back.get(after, 0), len(words) - len(q) + 1) if words[i:i + len(q)] == q), None)
        if i is None: raise SystemExit(f"French phrase not found: {p!r}")
        r = m(i)
        if p in phr: r = w0(phr[p], max(0, next(e for (_, f, n), (_, e, k) in zip(fr, en) if i < f + n)))  # search from the start of the same sentence
        back[r] = i; return r
    mt = []
    def walk(o, tm=False):
        if isinstance(o, dict): return {k: (tr(v) if k == "text" and isinstance(v, str) else m(v) if tm and k == "w" and isinstance(v, int) else v if k in ("cam", "crowd") else walk(v, tm and k != "set")) for k, v in o.items()}
        return [walk(v, tm) for v in o] if isinstance(o, (list, tuple)) else o
    def tr(t):
        if t in texts: return texts[t]
        if any(c.isalpha() for c in t): mt.append(t)
        return t
    def save(t, shots, cast, hl, music, **k):
        shots = walk(shots, numeric[0]); music = dict(music)
        if numeric[0] and "stop_at_word" in music: music["stop_at_word"] = m(music["stop_at_word"])
        if mt: raise SystemExit("MISSING texts: " + " | ".join(sorted(set(mt))))
        bad = [(i + 1, x["w"], y["w"]) for i, (x, y) in enumerate(zip(shots, shots[1:])) if y["w"] <= x["w"]]
        if bad: raise SystemExit(f"shots out of order: {bad}")
        for c in L.CAST.values():  # stone characters: stone shoes and hat band too
            if c["skin"] == c["shirt"]: c.update(shoes=c["pants"], **({"hat": dict(c["hat"], band=c["pants"])} if c.get("hat") else {}))
        save0(title, shots, cast, highlight, music, **k)
        retime()
    L.W, L.save = tw, save
    runpy.run_path(os.path.join(HERE, slug, "make_story.py"))

# --- stories written directly in English (no French storyboard): lib_en.new(slug); from lib_story import *; ...; lib_en.done(title, highlight)
def new(slug): dress(slug)
def done(title, highlight):
    ws = [x["w"] for x in L.S]; bad = [(i + 1, a, b) for i, (a, b) in enumerate(zip(ws, ws[1:])) if b <= a]
    if bad: raise SystemExit(f"shots out of order: {bad}")
    L.end(title, highlight)
    retime()
