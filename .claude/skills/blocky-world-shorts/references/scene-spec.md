# story.json reference

Units: 1 unit ≈ 1 m. An adult is 2 units tall, a kid (`"kid": true`) 0.82×. The ground is y = 0. Positions are `[x, z]`.
**The camera "front" of a set is +z**; buildings and back walls are on −z. Yaw 0 = the character faces +z (toward a default front camera). Keep the action within about |x| < 5, |z| < 5.

```json
{
  "title": "Ici, chaque mensonge fait neiger ❄️",
  "fps": 30, "end_hold": 1.2,
  "captions": {"style": "word", "highlight": ["neige", "Léa"], "y": 0.7, "size": 118, "upper": false},
  "music": {"level": 0.3},
  "vignette": 0.28,
  "cast": { "moi": { ... }, "lea": { ... } },
  "shots": [ { "w": 0, ... }, { "w": 8, ... } ]
}
```

## captions
`style`: `word` (one word at a time, default), `chunk` (`"chunk": 3` words at a time with the current word), `off`. `highlight`: words shown in yellow (`highlight_color`). `y`: vertical position 0-1 (0.7 default; move to 0.6-0.75 if a face sits behind). `upper`: uppercase.

## music
The user's track `kit/audio/fond.mp3` is always used; only `level` matters (0.3 default). The rest applies only with `"synth": true` (old episodes): `mood`: whimsical, mystery, emotional, upbeat, spooky, epic, calm, none. `stop_at_word`: index where the music cuts (twist) and a low drone continues. `level`: music level relative to the voice (0.5 = −6 dB; SFX follow the same level, capped under the voice peaks).

## cast
```json
"papi": {"skin": "#e0a878", "shirt": "#4a7a3a", "shirt_detail": "vest", "shirt2": "#5a3a22",
         "pants": "#4a4a4a", "shoes": "#2b2b2b", "sleeves": "long",
         "hair": {"style": "bald", "color": "#d8d0c0"}, "hat": {"type": "cap", "color": "#d23c3c"},
         "beard": "#e8e4d8", "mustache": true, "glasses": true, "freckles": true,
         "dress": "#7a4a9c", "cape": "#b8323f", "backpack": "#2f8f6f", "scarf": "#d23c3c",
         "kid": true, "scale": 1.1, "ring": "#e0202c"}
```
- skin examples: `#f7d8b8` `#f2c79b` `#e0a878` `#c68a5a` `#a86a42` `#8d5a3a`
- shirt_detail: plain, stripes, buttons, vest, overalls, apron, tie, belt, emblem, star, armor, robe, jacket, hoodie, collar, scarf (shirt2 = second colour)
- hair.style: short, spiky, long, bob, ponytail, pigtails, bun, curly, mohawk, side, bald
- hat.type: cap, tophat, crown, beanie, wizard, helmet, chef, hood, bow, flower, headband, straw, party, bear (teddy ears + muzzle; `torn`, `color2`), bunny, cat (ears + whiskers over a mask)
- `mask`: colour of a painted plate over the face (fixed expression, no blink). `no_arm`: lost left arm with stuffing (teddy). Props and actors take `flip: true` (upside down, `y_offset`/`y` = ceiling height).
- `sleeves`: "long" (default) or "short" (skin forearms)

## shot
```json
{"w": 19,                               // first word of the shot (index in words.txt). Or "t": seconds.
 "set": {"type": "room", "style": "bakery"},   // or "set": "street"
 "look": "INDOOR_WARM",
 "actors": [ ... ],
 "crowd": {"n": 12, "w": 9, "d": 3, "at": [0, -3], "face_to": "nell", "do": ["laugh", "idle"], "face": ["smile", "happy"], "kids": "mixed", "yaw": 0},
 "cam": { ... },
 "fx": [ ... ], "sfx": [ ... ]}
```
A shot lasts until the next shot's word. Everything is recomputed per frame, so shots are independent: restate actors in every shot.

### sets (`set.type`) and options
- `street`: cobbled street along x, houses on −z (z≈−11) and +z, lamps. Options: `road`, `grass`.
- `square`: plaza with fountain (0,−7), houses in a ring (radius 17), clocktower, stall, bench. Options: `fountain` false, `clocktower` false, `hour`, `minute`, `stall_text`.
- `castle`: castle wall with gate at (0,−10), towers, banners, red carpet, houses behind the camera. Options: `gate_open` 0-1, `gate_glow` "#ffd84a", `banner`, `carpet` false, `carpet_color`, `color`.
- `room`: interior. `style`: home, bakery, school, shop, hall, cupboard, cave, lab. Options: `w`, `d`, `h`, `floor`, `wall`, `floor_texture`, `wall_texture`, `door_open`, `door_glow`, `window_x`, `furnish` false, `ceiling` true. The camera is kept inside the walls.
- `beach` (ocean on −z, palms, boat), `forest` (`pine`, `snow`, `mountains`), `field` (fences, farm), `snow` (`village` false), `desert`, `sky` (floating island), `studio` (plain floor, for tests).
- Any set: `"night": true` (lit windows, stars; automatic with NIGHT/SPOOKY looks) and `"pieces": [ {prop}, ... ]` to add props, e.g. `{"type": "door", "at": [0, -2], "glow": "#ffd84a", "open": 0.4, "lock": true}`.
Sets are cached: identical set specs are built once.

### looks
DAY_SUN, MORNING, GOLDEN, SUNSET, OVERCAST, NIGHT, SPOOKY, INDOOR_WARM, INDOOR_COOL, DARK, DREAM. Use light for story beats: day for the rule, golden for warmth/pride, night/spooky for mystery, cool for a cold or sad twist.

### actor
```json
{"who": "lea", "at": [0.6, -0.6], "yaw": 180, "face_to": "moi",
 "do": "give", "face": "happy", "holds": "cake", "talk": true, "look": 0, "head_yaw": 10, "y": 0, "hidden": false,
 "to": [3, 0], "then": "wave", "move_delay": 0.5,
 "events": [{"w": 49, "do": "nod"}, {"w": 50, "face": "wink"}, {"t": 1.2, "to": [-2, 1], "run": true, "then": "idle", "face_to": "camera"},
            {"w": 52, "holds": null}, {"w": 53, "hide": true}, {"w": 54, "show": true, "at": [0, 0]}]}
```
- `face_to`: "camera", an actor name or `[x, z]`; otherwise `yaw` in degrees.
- `do` (clips): idle, talk, walk, run, wave, point, point_up, cheer, jump, hop, shrug, laugh, sad, scared, think, nod, headshake, look_around, hold, hold_up, give, turn_key, knock, dance, sit, sleep, lie, fall, facepalm, hands_hips, cross_arms, bow, reach, shiver, stomp, sweep, eat, float. Some clips set a face (laugh, sad, scared, cheer…) unless a later `face` event overrides it.
- `face` (expressions): neutral, smile, happy, laugh, sad, cry, angry, surprised, shocked, scared, worried, smug, determined, sleepy, wink, confused, love, evil, bored, proud, embarrassed, amazed. Characters blink on their own.
- `talk`: mouth flaps (the narrator's voice is off-screen; use it for a character who "says" the line).
- `look`: −1..1 shifts the pupils sideways.
- `holds`: a prop name or object (`{"type": "key", "glow": 0.6, "color": "#e8c547"}`); null to drop.
- Walking: `to` (shot level) or an event with `to`; speed 1.7 u/s (run 4.2, `speed` to override); the character turns along the path and plays walk/run, then `then`.
- Events fire at a word (`w`), at seconds from the shot start (`t`), or `at_end` (`before` seconds).

### cam
Helper framing (recommended):
```json
{"size": "close", "on": "lea", "angle": "front", "move": "push_in", "amount": 1, "fov": 40, "dist": 1, "aim_y": 0, "yaw": null, "el": null, "roll": 0}
```
- `size`: extreme (eyes), close (head+shoulders), medium (waist up), full (whole body), wide (group/place), establishing (high, far).
- `on`: an actor, a list of actors (frames them all), or `[x, z]`.
- `angle`: front (slight 3/4, default), straight, front_left, front_right, left, right, side_left, side_right, back, back_left, back_right, high, low, top. Relative to the actor's facing for a single actor; for groups, `yaw` (degrees, 0 = from +z) sets where the camera stands.
- `move`: creep (default, slow drift: nothing is ever static), push_in, pull_out, orbit_left, orbit_right, rise, drop, crane_up, pan_left, pan_right, whip, zoom_in, static. `amount` scales it.
- `ots`: "moi" = over the shoulder of that actor, looking at `on`.
- `dist` multiplies the distance; `aim_y` raises the aim point (e.g. 0.25 to show snow above a head).
Explicit camera: `{"from": [x, y, z], "to": [x, y, z], "fov": 40, "end": {"from": [...], "to": [...], "fov": 35}}` (eased over the shot).

### fx
`{"type": ..., "w": 12, "t": 0.5, "dur": 0.4, "on": "moi", "amount": 0.9}`; without `w`/`t` it starts at the shot start, without `dur` it lasts the whole shot.
- Particles: snow, blizzard, rain, sparkles, confetti, leaves, fireflies, dust, bubbles, hearts. With `on` they stay around/above that actor (snow and blizzard fall around the actor from a small grey cloud above the head; `"cloud": false` hides the cloud), otherwise they fill the space around the camera.
- Screen: flash (white), fade_in, fade_out (black), shake (`amount` 0.03-0.1), tint (`color` rgba), title (`text`, `y`, `size`, `color`: big text on screen).

### sfx (in finish.py)
`{"w": 32, "kind": "ding", "gain": 1.0, "offset": 0}` or `"t"` seconds. Kinds: pop, ding, chime, thud, click, creak, magic, boing, sting, bell, tick, heartbeat. (whoosh, swoosh_up, splash and crash are silent: the user wants no "shhh" noise.)

## props (`type`)
Buildings and town: house (`w`,`d`,`h`,`color`,`color2` roof,`text` sign,`texture`), shop (`text`,`awning`), tower, clocktower (`hour`,`minute`), castle_wall, gate (`open`,`glow`), wall, door (`open`,`glow`,`lock`,`color`), window (`glow`), stall (`text`,`goods`), lamp, lantern (floats), fence, bench, fountain, well, cart (`goods`), sign (`text`), banner, carpet, line (`color`,`d`,`angle`: a glowing line on the ground), mailbox, statue, boat.
Nature: tree, pine (`snow`), palm, bush (`flowers`), rock, flower, mountain, hill, cloud, water (`w`,`d`,`color`), fire.
Interior: table, chair, bed, shelf, counter, oven, cupboard (`open`,`glow`), chest (`open`,`glow`), crate, barrel, rug, candle, portal, tv (`w`,`h`,`y`,`screen` colour, `text`), box (`w`,`h`,`d`,`color`,`texture`,`glow`,`y`), text (`text`, floating big text).
Sky: stars, moon, sun (put far away, e.g. `"at": [0, -150], "y_offset": 40`).
Hand props (`holds`): key, bread, broom, mop, bucket, book, lamp_hand, coin, ball, flag, sword, cup, letter, map, phone, cake, wand, gem, shovel.
Common options: `at` [x, z], `rot` degrees, `scale`, `y_offset`, `color`, `seed`. Texts are drawn with the caption font: write them in French and in capitals (BOULANGERIE, ÉCOLE, MAIRIE).
Surfaces for `texture`: cobble, brick, stone, planks, grass, sand, plaster, tiles, roof, snow, dirt, carpet, metal.

## Extending
New clips go in `CLIPS` (chars.js), expressions in `EXPRESSIONS` (textures.js), props in `PROPS` (props.js), sets in `SETS` (sets.js), looks in `LOOKS` (engine.js). Each is a small function; follow the existing ones. Re-check with `render.mjs stills` after any change.
