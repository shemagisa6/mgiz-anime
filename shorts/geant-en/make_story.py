"""« The Giant Who Stole Our Town » - one complete story, few cuts, long camera flights. Everything is timed in absolute seconds from work/words.json."""
import sys, os, json, random; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib_story import CAST, W
WD = json.load(open("work/words.json"))["words"]
def T(p, d=0.0, end=False, after=0):
    i = W(p, after); return round(WD[i + len(p.split()) - 1]["e"] + d if end else WD[i]["s"] + d, 3)
END = WD[-1]["e"] + 1.0
CAST = {
 "moi": {"skin": "#8a5634", "shirt": "#ffd21e", "shirt_detail": "buttons", "shirt2": "#fff4c0", "pants": "#2a5ad0", "shorts": True, "shoes": "#e02a2a", "sole": "#a01818", "hair": {"style": "messy", "color": "#17110e", "color2": "#2c1c14"}, "kid": True},
 "maire": {"skin": "#e8b48c", "shirt": "#24305a", "shirt_detail": "tie", "shirt2": "#c8323a", "pants": "#24305a", "hair": {"style": "side", "color": "#a8a8b0"}, "hat": {"type": "tophat", "color": "#1a1a22"}, "mustache": "#a8a8b0", "scarf": "#e8c030"},
 "boulanger": dict(CAST["boulanger"], skin="#f4cda8", pants="#3a5a8a"), "mamie": CAST["mamie"],
 "papi": CAST["papi"], "lea": CAST["lea"], "maman": CAST["maman"],
}
LOOKS = {
 "FAR": {"top": "#4a94f0", "bottom": "#d4e8ff", "fog": ["#cfe0f4", 380, 2600], "hemi": ["#dcecff", "#8a7a5a", 1.2], "sun": ["#fff0d0", 2.7], "el": 46, "az": 30, "amb": .28, "exp": 1.05},
 "RAIN": {"top": "#6f7f96", "bottom": "#c6ccd6", "fog": ["#b4bcc8", 90, 900], "hemi": ["#d8e2f0", "#5a5a5a", 1.35], "sun": ["#fff0dc", 1.3], "el": 58, "az": 24, "amb": .32, "exp": 1.0},
 "HIGH": {"top": "#4a84e4", "bottom": "#ffe2bc", "fog": ["#ffdcb4", 460, 2800], "hemi": ["#dfe8fa", "#8a7460", 1.2], "sun": ["#ffe4bc", 2.6], "el": 38, "az": 42, "amb": .28, "exp": 1.05},
 "BACK": {"top": "#3a2430", "bottom": "#e0602a", "fog": ["#b04a28", 260, 2400], "hemi": ["#ffb088", "#3a2024", .95], "sun": ["#ff8a48", 2.3], "el": 30, "az": 196, "amb": .24, "exp": 1.12},
 "FIRE": {"top": "#4a2a3a", "bottom": "#f07a34", "fog": ["#c85a30", 300, 2400], "hemi": ["#ffc4a0", "#5a3230", 1.15], "sun": ["#ffb070", 1.9], "el": 34, "az": 58, "amb": .34, "exp": 1.12},
 "HUG": {"top": "#6a78b0", "bottom": "#ffc894", "fog": ["#f4c09c", 300, 2200], "hemi": ["#ffeedd", "#7a6a5a", 1.25], "sun": ["#ffdcae", 2.4], "el": 34, "az": 205, "amb": .32, "exp": 1.05},
 "TEAR": {"top": "#48506e", "bottom": "#f0a070", "fog": ["#c89a88", 300, 2200], "hemi": ["#e8dcec", "#5a4a4a", 1.15], "sun": ["#ffd0a0", 2.0], "el": 40, "az": -36, "amb": .3, "exp": 1.05},
 "SHADE": {"top": "#5a82c0", "bottom": "#b4c8e0", "fog": ["#9cb4d0", 240, 1800], "hemi": ["#bcd0ec", "#4a5a4a", 1.05], "sun": ["#dce6ff", 1.0], "el": 44, "az": 32, "amb": .2, "exp": 1.0},
 "VALLEY": {"top": "#3a90f4", "bottom": "#dcf0ff", "fog": ["#d4ecff", 420, 2700], "hemi": ["#e0f0ff", "#7a9a4a", 1.25], "sun": ["#fff2c8", 3.0], "el": 44, "az": 32, "amb": .28, "exp": 1.08},
}
S = []
def P(kind, x, z, **k): return dict(type=kind, at=[x, z], **k)
def A(who, at, **k): return dict(who=who, at=at, **k)
def shot(t, look, cam, actors=(), fx=(), sfx=(), pieces=(), crowd=None, mix=None, **s):
    d = dict(w=0, t=max(0, t), set=dict(type="giant", pieces=list(pieces), **s), look=look, cam=dict(path=cam, moving=.35), actors=list(actors), fx=list(fx), sfx=[dict(kind=k, t=max(0, x), gain=g) for k, x, g in sfx])
    if crowd: d["crowd"] = crowd
    if mix: d["look_mix"] = mix
    S.append(d)
# fx inside a shot use "t" relative to the shot start
def fx(kind, t, t0, dur=None, **k): return dict(type=kind, t=round(t - t0, 3), **({"dur": dur} if dur else {}), **k)
rnd = random.Random(4)
def ceil(y=50, c="#ffffff", n=34):  # the cloud layer that hides the giant from the town
    r = random.Random(9); return [[r.uniform(-120, 120), y + r.uniform(-3, 8), r.uniform(-70, 74), r.uniform(26, 44), c] for _ in range(n)]
WISPS = [[-150, 30, -40, 60, "#ffffff"], [165, 62, -70, 56, "#ffffff"], [-190, 120, -160, 80, "#ffffff"], [210, -60, 30, 66, "#ffffff"], [-120, -110, 60, 58, "#ffffff"], [130, -130, 90, 50, "#ffffff"]]

# ---- 1. he lives in the hands of a giant; the giant goes down one step
s1, s2 = 0, T("For four seconds", -.12)
stp = [T("he goes down", -.25), s2 + .1]
shot(s1, "FAR", [[0, [1.5, 2.9, 32.5], [0, 2.0, 24], 40], [.55, [1.5, 3.2, 34], [0, 2.0, 22], 42], [2.7, [12, 52, 318], [0, 34, -70], 56], [s2 + .2, [-26, 40, 352], [0, 40, -80], 57]],
     [A("moi", [0, 25.95], y=1.0, do="sit", face="smile", yaw=8, look=-.2, events=[dict(t=.15, face="happy", do="sit")])],
     sfx=[("chime", .5, .5), ("rumble", stp[0], 1.0), ("boom", s2 - .25, .9)], clouds=WISPS, bottom=-4, anim=dict(step=stp, look=[[0, 0, -.8], [3, 0, -.3]]), stairs_y=0)

# ---- 2. noon: everything floats, then boom, then warm rain
s3 = T("Nobody asks why", -.1)
f0, f1 = s2 + .1, T("boom", .02)
FL = lambda typ, x, z, up, y=0, flip=0, **k: dict(item=dict(type=typ, **k), at=[x, z], y=y, up=up, t0=f0 + rnd.random() * .25, t1=f1 + rnd.random() * .06, flip=flip)
floats = [FL("table", -2.6, 5.9, .55, w=2.0), FL("chair", -4.6, 5.4, 2.4, rot=80), FL("chair", 3.9, 3.6, 2.0, rot=-60), FL("chair", 5.6, 6.8, 2.8, rot=30), FL("table", 5.6, 4.6, 1.5, w=1.7), FL("barrel", -6.6, 1.6, 1.6), FL("crate", 7.2, .8, 2.2), FL("crate", -7.4, 6.0, 3.0),
          FL("hen", 2.0, 7.4, 1.9, rot=-40), FL("hen", -5.6, 7.6, 1.2, rot=30, color="#c8783a"), FL("hen", 6.8, 8.4, 2.6, rot=-70), FL("cart", 9.0, -2.2, 1.5, rot=30), FL("bench", -8.6, -1.8, 1.8, rot=60)]
floats += [FL("pancake", -2.9 + i * .42, 5.5 + (i % 2) * .3, 1.5 + i * .34, y=1.0, flip=2.4 + i * .5) for i in range(5)]
floats += [FL("plate", 5.1 + i * .36, 4.5 + (i % 2) * .25, 1.9 + i * .3, y=1.0, flip=1.2 + i * .4) for i in range(4)] + [FL("cup", 6.4, 4.4, 2.6, y=1.05)]
bak = T("The baker flips", -.1); rain = T("And right after", .1)
fa = [f0, f1]
shot(s2, "FAR", [[s2, [.6, 2.3, 17.5], [0, 3.8, 0], 56], [bak + .5, [-1.2, 2.6, 11.6], [-2.4, 2.7, 4.6], 50], [f1 - .1, [-1.0, 2.7, 11.0], [-2.3, 2.6, 4.6], 50], [rain + .2, [.4, 2.8, 13.6], [0, 2.6, 0], 54], [s3 + .2, [1.3, 1.9, 12.0], [.7, 2.6, 2], 50]],
     [A("boulanger", [-2.6, 4.2], face="happy", yaw=6, do="hold_up", float=[*fa, .7], events=[dict(t=f1 - s2, do="fall" if False else "idle", face="shocked"), dict(t=rain - s2 + .3, do="idle", face="bored")]),
      A("mamie", [2.6, 3.4], face="proud", yaw=-14, do="float", float=[*fa, 1.7], events=[dict(t=f1 - s2, do="idle", face="shocked"), dict(t=rain - s2 + .5, face="bored")]),
      A("moi", [.7, 6.2], face="laugh", yaw=10, do="float", float=[*fa, 1.0], events=[dict(t=f1 - s2, do="idle", face="shocked"), dict(t=T("Warm salty", -.2) - s2, do="point_up", face="confused")])],
     [fx("shake", f1, s2, .5, amount=.35), fx("rain", rain, s2)],
     [("tick", f0 + .3, .6), ("boom", f1, 1.5), ("plates", f1 + .06, .9), ("drip", rain + .2, .8), ("drip", rain + .75, .6), ("drip", rain + 1.3, .7)],
     crowd=dict(n=9, at=[0, -3.2], w=15, d=5, do=["idle", "look_around"], face=["bored", "neutral"], kids="mixed", yaw=0, float=fa, seed=5),
     mix=["RAIN", rain - .3, rain + 1.2], floats=floats, bottom=-4, clouds=ceil(30), hour=12, minute=0, anim=dict(step=[f0, f1 + .15]), stairs_y=0)

# ---- 3. the mayor's story
s4 = T("So the mayor", -.1); but = T("But today", -.08); blk = T("pitch black", -.1)
talk = T("He stole us", -.05)
shot(s3, "RAIN", [[s3, [2.4, 2.3, 7.4], [.7, 2.9, -4.6], 50], [talk + 1.2, [1.0, 2.2, 5.0], [.5, 2.5, -5.0], 49], [but + .1, [-.5, 2.0, 2.0], [.35, 1.95, -5.4], 47]],
     [A("maire", [.6, -4.4], face="angry", do="idle", yaw=6, events=[dict(t=talk - s3, do="point_up", talk=True, face="angry"), dict(t=T("he grabbed our town", -.1) - s3, do="stomp", talk=True)]),
      A("moi", [-1.7, -2.6], face="confused", yaw=40, do="think", events=[dict(t=T("Before you were born") - s3, do="idle", face="worried", yaw=70)])],
     [fx("rain", s3, s3)], [("drip", s3 + .2, .6), ("thud", T("he grabbed our town"), .7)],
     pieces=[P("mural", 0, -7.4)], crowd=dict(n=6, at=[4.4, -2.4], w=2.6, d=2.6, do=["idle"], face=["worried", "sad"], kids="mixed", yaw=215, seed=8), clouds=ceil(30, c="#c8ccd4"), hour=10, minute=0)

# ---- 3b. seen from outside: one single step left, then nothing but black
shot(but, "FAR", [[but, [.1, 3.1, 33.4], [.1, 1.9, 25], 46], [but + .8, [.3, 1.2, 60], [.1, -4, 20], 52], [T("one step left", .1), [62, -40, 300], [0, -184, -30], 58], [s4 + .1, [54, -52, 330], [0, -232, 20], 56]],
     [A("moi", [.1, 25.7], y=.6, face="worried", do="idle", yaw=0, look=-.1)], [], [("creak", but + .7, .5), ("sting", blk, .9)],
     clouds=[], hour=10, minute=0, bottom=-1, mix=["SHADE", but + .5, blk], anim=dict(look=[[0, 0, -.9], [1, 0, -.9]]))

# ---- 4. the cannon
s5 = T("I had one hour", -.1); dr = T("Drop us From up", -.15)
shot(s4, "FAR", [[s4, [3.75, 1.9, 12.4], [2.7, 1.45, 7], 60], [s4 + 1.5, [5.2, 2.7, 16.2], [1.2, 1.95, 6.6], 50], [dr - .5, [3.2, 2.5, 16.4], [.9, 2.0, 6.6], 45], [dr + .2, [-2.2, 1.9, 13.4], [-3.4, 1.75, 8.6], 42], [s5 + .1, [-2.7, 1.8, 12.4], [-3.4, 1.7, 8.6], 40]],
     [A("maire", [.5, 9.4], face="determined", yaw=24, do="point", talk=True, events=[dict(t=T("At noon we", -.05) - s4, do="point_up", face="angry"), dict(t=dr - s4, talk=False)]),
      A("moi", [-3.4, 8.6], face="shocked", yaw=12, do="idle", events=[dict(t=dr - s4, do="scared", face="shocked", talk=True)]),
      A("papi", [5.0, 6.6], face="worried", yaw=10, do="hold", holds="lamp_hand")],
     [], [("thud", s4 + .15, .9), ("creak", s4 + .8, .5), ("tick", T("At noon we"), .8), ("tick", T("At noon we", .5), .8), ("heartbeat", dr + .1, 1.0)],
     pieces=[P("cannon", 2.9, 8.4, rot=16)], crowd=dict(n=8, at=[.6, -2.6], w=9, d=3, do=["idle", "nod"], face=["worried", "angry"], kids="mixed", yaw=10, seed=12), clouds=ceil(30), hour=11, minute=0)

# ---- 5. the climb: thumb, arm, through the clouds, shoulder, ear; then the eye. The camera flies with him.
s6 = T("You see", -.12); th, ar, al, ear, wh = T("I climbed", -.1), T("his arm", -.1), T("all the way", -.05), T("his ear", 0, True), T("Where are you", -.05)
cou = T("He couldn't talk", -.1); lk = T("He just looked", -.1)
up = ear + .35 - al
R = [[s5, 38, 1, 7.6], [ar - .28, 38, 14.6, 7.6], [ar - .06, 38, 17.0, 4.6], [ar + .2, 37, 11, -22], [ar + .35, 40, 4.4, -35.5], [al - .05, 71, 6.6, -55.5], [al + .15, 74, 13, -57.0], [al + up * .72, 67, 57, -72.5], [al + up * .85, 62, 75, -69], [al + up, 50, 79.4, -70.0]]
OFF = [[s5, 5, 1.2, 9], [ar - .3, 8, 3.5, 10], [ar + .3, 13, 8, 15], [al + .3, 15, 1.0, 20], [ear - .1, 14, 3, 18], [wh + .2, 6.5, 1.6, 8.5]]
def ease(x): x = min(1, max(0, x)); return x * x * x * (x * (x * 6 - 15) + 10)
def at(K, t):
    if t <= K[0][0]: return K[0][1:]
    for a, b in zip(K, K[1:]):
        if t < b[0]: k = ease((t - a[0]) / (b[0] - a[0])); return [u + (v - u) * k for u, v in zip(a[1:], b[1:])]
    return K[-1][1:]
def soft(K, t, d=.3): q = [at(K, t + i * d / 2) for i in (-2, -1, 0, 1, 2)]; return [sum(c) / 5 for c in zip(*q)]
fly, run_ = [], []
t_ = s5 - .1
while t_ < wh + .5: run_.append([round(t_, 3)] + [round(v, 3) for v in soft(R, t_, .16)]); t_ += 1 / 24
t_ = s5
while t_ < wh + .2:
    b, o = soft(R, t_, .2), soft(OFF, t_, .3); fly.append([round(t_, 3), [round(b[i] + o[i], 2) for i in range(3)], [round(b[0], 2), round(b[1] + .6, 2), round(b[2], 2)], 46]); t_ += .1
shot(s5, "FAR", fly + [[cou - .35, [54.2, 81.6, -61], [49, 80.6, -70.5], 44], [cou + .55, [62, 90, 10], [27, 94, -66], 50], [lk + .1, [64, 92, 10], [27, 96, -66], 48], [s6 + .1, [108, 104, -20], [42, 97, -86], 52]],
     [A("moi", [38, 7], path=run_, path_linear=True, do="climb", yaw=180, face="determined", events=[dict(t=ar + .1 - s5, do="run", yaw=130), dict(t=al + .1 - s5, do="climb", yaw=186), dict(t=al + (ear - al) * .3 - s5, do="dangle", face="scared"), dict(t=al + (ear - al) * .55 - s5, do="climb", face="determined"), dict(t=al + up - .1 - s5, do="idle", yaw=40, face="worried"), dict(t=wh - s5, do="reach", talk=True, yaw=30), dict(t=cou - s5, talk=False, do="idle", yaw=-60, face="amazed"), dict(t=lk + .5 - s5, do="look_around", face="confused", yaw=-20)])],
     [], [("tick", s5 + .1, .8), ("tick", s5 + .6, .8), ("creak", al + (ear - al) * .3, .7), ("chime", ear, .6), ("rumble", lk, .9)],
     clouds=ceil(30, n=20), hour=11, minute=5, mix=["HIGH", al, ear], anim=dict(look=[[wh, 0, -.5], [cou, .7, -.75], [lk, .7, -.7], [lk + .7, 1, .1]], headYaw=[[cou, 0], [cou + .5, 10], [lk + .1, 10], [s6 + .1, 38]], headPitch=[[wh, 6], [cou, 12]]))

# ---- 6. over the shoulder, down the burnt back, up the stairs to the fire: no cut
s7 = T("He didn't steal", -.12); nob = T("Nobody had ever", -.05); bk = T("It was black", -.1); ht = T("And at the top", -.05); mt = T("the whole mountain", -.05)
shot(s6, "HIGH", [[s6, [108, 104, -20], [42, 97, -86], 52], [nob, [142, 118, -128], [30, 92, -96], 54], [bk - .15, [66, 92, -262], [0, 66, -110], 54], [bk + .9, [26, 64, -246], [0, 52, -112], 54], [ht - .1, [-34, -14, -250], [0, -26, -112], 56], [ht + .9, [-100, 110, -290], [-60, 190, -560], 58], [mt + .3, [-30, 360, -420], [0, 560, -1200], 55], [s7 + .1, [0, 520, -540], [0, 760, -1380], 52]],
     [], [], [("heartbeat", bk + .1, 1.0), ("rumble", mt, 1.0), ("boom", mt + .1, .7)], hour=11, minute=30, mix=["BACK", nob, bk], fire_n=60, clouds=[], anim=dict(headYaw=[[s6, 38], [nob + 1, 10]]))

# ---- 7. what really happened: he stood between us and the flames
s8 = T("And every step", -.12)
shot(s7, "FIRE", [[s7, [-150, -6, 172], [0, 26, -80], 56], [T("He stood between"), [-84, 18, 176], [0, 30, -80], 55], [s8 + .1, [26, 30, 152], [0, 22, -60], 52]],
     [], [fx("shake", s7 + .1, s7, 1.2, amount=.6)], [("boom", s7 + .1, 1.0), ("rumble", s7 + .4, 1.0), ("chime", T("between us"), .5)], fire="near", bottom=-1, clouds=[], hour=3, minute=0, headPitch=22, anim=dict(lean=[[s7, 6], [s8, 13]], blink=[[s7, .55], [s7 + 1, .35]], look=[[0, 0, -1], [1, 0, -1]]))

# ---- 8. the rain was his tears
s9 = T("At noon nobody", -.12); tr = T("That rain", -.1); nv = T("was never rain", -.05)
t0_, t1_ = tr - .1, s9 + .3
ty = lambda t: 96 - 104 * min(1, max(0, (t - t0_) / (t1_ - t0_))) ** 2
shot(s8, "TEAR", [[s8, [34, 88, 46], [4, 92, -50], 50], [tr, [24, 86, 18], [15, 91, -46], 46]] + [[round(t0_ + (t1_ - t0_) * k, 3), [22 - 4 * k, ty(t0_ + (t1_ - t0_) * k) + 5 + 10 * k, 18 + 14 * k], [16, ty(t0_ + (t1_ - t0_) * k) - 3 * k, -44 + 14 * k], 46 + 8 * k] for k in (.35, .5, .65, .8, .93)],
     [], [fx("rain", nv + .3, s8)], [("heartbeat", s8 + .2, .8), ("drip", tr + .15, 1.2), ("drip", nv + .6, 1.0)], hour=11, minute=50, clouds=[], anim=dict(tear=[t0_, t1_], blink=[[s8, .3], [tr, .15]], headPitch=[[s8, 14], [tr, 16]], look=[[0, 0, -1], [1, 0, -1]]))

# ---- 9. noon: nobody fires, they hug his fingers
s10 = T("He put us down", -.12); we = T("We just held", -.05)
hug = [("moi", -2.7, 25.9, 8, 40), ("lea", -4.5, 25.7, 0, -50), ("maman", -6.6, 25.4, -10, 50), ("boulanger", 5.0, 25.7, 6, 45), ("mamie", 3.0, 25.9, -6, -45), ("papi", 7.2, 25.3, 14, -40)]
shot(s9, "HUG", [[s9, [8.6, 3.6, 7.0], [3.6, 2.3, 17], 54], [we - .2, [3.0, 4.4, 8.6], [.2, 1.6, 25], 52], [s10 + .1, [.2, 3.6, 14.2], [0, 1.6, 26], 50]],
     [A(w, [x, z], y=1.02, yaw=y, do="hug", face="sad", head_yaw=h) for w, x, z, y, h in hug] + [A("maire", [5.4, 14.6], to=[.4, 24.6], speed=4.4, move_delay=max(.1, we - s9 - 1.7), then="hug", face="sad", yaw=-20)],
     [], [("bell", s9 + .15, .9), ("bell", s9 + 1.1, .7), ("chime", we + .2, .6)], pieces=[P("cannon", 6.6, 14.2, rot=16)], clouds=[], hour=12, minute=0, front_lamps=False, )

# ---- 10. he puts the town down in the grass
s11 = T("Then he turned", -.12); so = T("so gently", -.05); ld = so + .5
shot(s10, "SHADE", [[s10, [70, 40, 196], [0, 42, -40], 58], [ld, [48, 34, 146], [0, 22, -30], 55], [s11 + .1, [26, 22, 92], [0, 8, -8], 52]],
     [], [fx("shake", ld, s10, .3, amount=.12)], [("rumble", s10 + .1, .8), ("thud", ld, .8), ("chime", T("not one plate"), .8)], valley=True, fire="far", clouds=[], hour=12, minute=5, lane=26, crowd=dict(n=9, at=[0, 14], w=16, d=9, do=["cheer", "wave"], face=["happy", "laugh"], kids="mixed", yaw=0, seed=5),
     mix=["VALLEY", ld - .4, ld + 1.2], anim=dict(kneel=[[s10 - .6, 0], [ld, 1]], open=[[ld + .5, 0], [s11 + .3, 1]], blink=[[ld + .6, 0], [ld + 1.1, .4]], look=[[0, 0, -1], [1, 0, -1]]))

# ---- 11. he goes back up: there are other towns
be = T("Because up there", -.05); ot = T("other towns", -.05); cl = T("started climbing", -.05)
shot(s11, "VALLEY", [[s11, [2.1, -1.0, 134.6], [.5, 34, -10], 62], [cl, [1.9, -.6, 135], [.4, 40, -30], 62], [be, [0, 300, 300], [0, 300, -560], 60], [ot, [0, 640, 160], [0, 540, -860], 58], [END, [0, 720, 60], [0, 560, -900], 55]],
     [A("moi", [.6, 125], y=-3.4, yaw=176, do="wave", face="happy")],
     [], [("thud", s11 + .5, .7), ("thud", s11 + 1.7, .6), ("thud", s11 + 2.9, .5), ("chime", ot, 1.0), ("magic", ot + .3, .7)],
     valley=True, valley_y=-3.4, stairs_y=146.6, stairs_z=-70, giant_at=[0, 146.6, -254], giant_yaw=180, clouds=[], hour=12, minute=10, lane=16, fire_n=46, towns=[[5, 126], [6, -112], [7, 84], [8, -40], [9, 140], [9, -140]],
     anim=dict(walk=[s11, END + .2, .1, 3.2]), mix=["HIGH", be, ot])

if __name__ == "__main__":
    story = {"title": "The Giant Who Stole Our Town", "fps": 30, "end_hold": 1.0, "actor_speed": True, "style": "plastic", "captions": {"style": "word", "highlight": ["giant", "floats", "boom", "stole", "black", "burned", "fire", "flames", "rain", "hurt", "gently", "towns"]},
             "music": {"level": .3, "duck": [[f1 - 1.3, f1, .15], [bk - .45, bk + .35, .1]]}, "vignette": .22, "crowd_shirts": ["#d23c3c", "#3d7be0", "#2f8f6f", "#7a4a9c", "#e8508a", "#4ab8c8", "#f4f0e6", "#5a5a6a"], "looks": LOOKS, "cast": CAST, "shots": S}
    json.dump(story, open("story.json", "w"), ensure_ascii=False, indent=1); print(len(S), "shots,", round(END, 1), "s", [round(x["t"], 1) for x in S])
