---
name: blocky-world-shorts
description: Make a French YouTube Short in the "Dans ce monde…" format - an intriguing 3D blocky-character story about a world with one strange rule, at least 1 min 30, cut on a cliffhanger that ends « Abonne-toi pour la partie deux », 1080x1920, with word-by-word captions, music and SFX, rendered in code (no Blender, no Roblox Studio). Offers 10 ideas, writes the script, makes a free French voiceover (Piper; ElevenLabs optional), builds the cast, storyboard and final MP4, and can publish to YouTube Shorts via Uplika. Use for any "blocky", "monde avec une règle", "Dans ce monde", or blocky 3D story video request.
---

# Blocky World Shorts: idea → script → voice → cast → storyboard → MP4 → YouTube Shorts

Everything the user sees is in **French** (ideas, script, French voices, captions, titles, descriptions). Talk to the user in French. The user lives in **Canada**: times and schedules are in their time zone (Eastern, `America/Toronto`, unless they say otherwise), and the voice is **standard French, not Québécois** (user's choice).
The look: original blocky 3D characters (box bodies, painted faces) in colourful block worlds. It is our own style: never use Roblox, Minecraft or any brand name, logo or character in the video, title or tags.

The kit is in `kit/` next to this file (engine + tools, three.js and the caption font are vendored, no network needed to render). Locate it with
`find / -name SKILL.md -path "*blocky-world-shorts*" 2>/dev/null` and treat `kit/` as read-only. Work in `~/shorts/<slug>/`.

Stages 1-3 need the user's choice or approval. From stage 4 on, work without stopping except at the storyboard check (stage 6) and before publishing (stage 9). Keep a task list.

## The user's rules for this series (always)
- **Minimum 1 min 30** (target 1:35-2:00, never under 1:30; under 2:30 max). Check the voice duration after stage 3: if it is under 90 s, lengthen the script before going on.
- **Intriguing stories**: a real mystery that grows all along (a secret, a door nobody opens, a rule that is breaking, someone who is not who they seem), not only gags.
- **Cut at the craziest moment**: the story stops right on the reveal, mid-action, before the answer (« …et la porte s'est ouverte toute seule. Derrière, il y avait… »).
- **Last line, always**: « Abonne-toi pour la partie deux ! » (part 2: « …pour la partie trois », and so on). Said by the narrator, on the cliffhanger image, with a big on-screen text.
- Videos are **parts of a series**: title ends with « (Partie 1) », part 2+ opens with the rule + a one-sentence recap (≤ 5 s) and then pays off the last cliffhanger before opening a new one.

- **Cadence: 3 videos per day.** Each video is a new story (Partie 1) unless the user asks for the next part of a story; keep a list of stories in `~/shorts/series.md` (title, cast look, cliffhanger, part number) so each part 2 matches.

## Why the format works (keep every video on it)
- **A world with ONE strange rule**, stated in the first sentence: "Dans ce monde, …". The rule is visual and simple.
- **1 min 30 – 2 min**, one emoji in the title. YouTube Shorts accept up to 3 min; stay under 2 min 30.
- **A new shot on almost every sentence** (60-90 shots for 2 min). Constant change keeps people watching.
- **Narrator is "Moi"**, a kid in that world, who ends up with the weird, funny or unfair version of the rule. A mystery that keeps growing, a cliffhanger, and « Abonne-toi pour la partie deux ! ».

## Stage 1: 10 ideas
Reply with exactly 10 numbered ideas, each:
- **Titre** (French, short, curiosity, ONE emoji at the end), e.g. « Ici, chaque mensonge fait neiger ❄️ ».
- **La règle** in one line, as it will be said: « Dans ce monde, … ».
- **Le twist de Moi** (what happens to the narrator), **le mystère** (one line) and **le cliffhanger** of part 1 (the exact moment the video cuts).
- **Pourquoi ça rend bien**: 2-3 big visual moments (snow over a liar, a door glowing, a giant shadow…).
Rules for ideas: all original (never copy another creator's story), kid-friendly, no real people, no brands, no politics, nothing gory. Mix themes: objects (clés, ombres, couleurs), nature (neige, mer, soleil), school, family, animals, time, food, jobs. The rule must be showable with blocks.
Ask: « Choisis un numéro (ou "d'autres idées") ».

## Stage 2: Script (after the pick)
Write the narration only, in natural spoken French, ~2.4 words/s: at least **240 words** (≈ 1 min 35), up to ~300 (2 min). Never under 230. Structure (see `references/story-format.md` for a full example and checklist):
1. Hook = the rule, first sentence. 2. How it works, 3-4 concrete examples with named characters (one line each, one image each). 3. "Il n'y a qu'une règle / Le truc bizarre, c'est que…" (mystery). 4. "Moi ?" the narrator's own case, funny or unfair. 5. Escalation: the mystery gets bigger and closer. 6. Cliffhanger: cut on the most intriguing moment, before the answer. 7. « Abonne-toi pour la partie deux ! » (last sentence, alone).
Short sentences (5-12 words). Numbers in words. Names that are easy to read in captions (Léa, Tom, Nino, Papi, Mamie, Jade…).
Add ElevenLabs v4 audio tags sparingly, at mood changes only: `[mischievously]`, `[whispers]`, `[warmly]`, `[nervous]`, `[dramatically]`, `[chuckles]`, `[sighs]`, `[short pause]`, `[pause]`. Use … for suspense. Then show the script (word count, estimated length ≥ 1:30, the cliffhanger) and ask for approval: « Je valide ? Réponds "ok" ou dis-moi ce qu'il faut changer. »

## Stage 3: Voiceover
**Since 2026-12-19 the user's free voice is Chatterbox (see below; « Passer à Chatterbox »); Piper is the fast fallback.** Piper: free offline voice, no credits, no limit (the user's choice: their ElevenLabs account is on the free plan, 10,000 credits/month ≈ 6 videos).
`python3 kit/tools/tts_local.py script.txt voice.mp3` → default voice `fr_FR-tom-medium` (male, standard French, best tested: 97 % Whisper match). Other voices: `--voice ~/piper-voices/fr_FR-upmc-medium.onnx --speaker pierre` (male) or `--speaker jessica`, `fr_FR-siwis-medium` (female). Never `fr_FR-gilles-low` (drops nasal sounds). Don't use `--pitch` (hurts clarity).
The ElevenLabs tags in the script become pauses and delivery changes (see the header of `tts_local.py`). Piper cannot whisper or laugh, so write the emotion into the words and use … and short sentences for suspense.
It prints the duration: under 90 s → lengthen the script, or `--speed 1.05` (max 1.1).
Keep the same narrator voice for the whole series. Standard French only, never a Québec accent.
Voices are downloaded once by `setup.sh` into `~/piper-voices` (from huggingface.co; the environment must allow huggingface.co and us.aws.cdn.hf.co).

**Free and expressive: Chatterbox** (Resemble AI's open-source Multilingual V3, MIT, added 2026-12-19 at the user's request « plug ça Bloc »): real intonation and emotion, no credits, no limit, but slower (~4x real time on a 4-core CPU: ~7-10 min for a 1:40 voice, with the checks).
Install once: `bash kit/tools/setup_chatterbox.sh` (own venv `~/chatterbox-venv`, ~6 GB; needs pypi.org, github.com, huggingface.co).
`python3 kit/tools/tts_chatterbox.py script.txt voice.mp3` → clones `kit/voices/narrateur_ref.wav`, the series narrator since 2026-12-19 (the user asked for a voice like a TikTok « Dans cette ville… » storyteller: young, high, very expressive, ~3.2 words/s; it is a NEW voice designed in their ElevenLabs account, « Dans ce monde - Narrateur », id `REAeEgw2ekS4DOj4mgrv`, never a copy of that creator's voice). It talks faster than Tom: write ≥ 300 words. `--ref kit/voices/tom_ref.wav` = the old Tom. Same tags as above (`[whispers]`, `[dramatically]`… become emotion/volume changes). Every sentence is re-heard by Whisper and regenerated if it does not match; it lists the sentences still wrong at the end: rewrite them with simpler words. Options: `--exaggeration 0.6` (more emotion), `--cfg 0.4` (slower), `--ref other.wav` (10-20 s of clean FRENCH speech, never a real person's voice without their consent).
Chatterbox puts an inaudible watermark (Perth) in the audio.

**Optional, paid: ElevenLabs** (more acting, costs ~1,500 credits per 1:30; only if the user asks for it): `creative_generate_speech`, model `eleven_v4`, `generations_count: 1`, voice **"Hugo - Breezy and Playful"** (from `creative_list_voices`, languages ["fr"]). Check `account_get_usage` first and get a yes. Never call it twice to retry. Poll `creative_get_flow_run_status`, download the mp3. If the status has `media[0].words`, copy it into `work/el_words.json` for exact timing.
If the user brings their own recording, use it as voice.mp3.

## Stage 4: Word timing
`python3 kit/tools/align.py voice.mp3 --script script.txt --el work/el_words.json --out work` (ElevenLabs timing, 100 % match)
or `python3 kit/tools/align.py voice.mp3 --script script.txt --lang fr --out work` (Whisper `small`; it can be 0.3-0.5 s early after whispers and laughs, so check captions on those words).
It writes `work/words.json` and `work/words.txt` (numbered words, one sentence per line, with start times). Plan shots from words.txt.
Setup once per machine: `bash kit/tools/setup.sh` (checks Node, ffmpeg, Playwright + Chromium, numpy, Whisper).

## Stage 5: Cast + story.json
Write `story.json` (full schema, every set, look, clip, expression, prop, camera move, fx and sfx: `references/scene-spec.md`; a worked example: `kit/example/`). For series episodes, write a small `make_story.py` that imports `kit/example/lib_story.py` (copy it next to the episode folder): door/room/letter helpers, furniture that keeps doors clear, and the recurring cast (moi, lea, boulanger, mamie, papi, maman, maire) so characters look the same in every part.
- **Cast**: 3-6 named characters + "moi". Give each one a distinct silhouette: hair style + colour, shirt colour + detail, a hat or accessory (chef hat for the baker, glasses + beard for Papi, bow for Léa). Kids `"kid": true`. Background crowds come from `"crowd"` (random extras).
- Render and check the cast: `node kit/tools/render.mjs cast story.json work/cast` → `cast_sheet.jpg`, `cast_lineup.jpg`, and `faces_<name>.jpg` (every expression; faces stay consistent in every shot because they are drawn from the same sheet).
- **Shots**: one per sentence or half-sentence, starting on a word index `"w"` (first shot `"w": 0`). Illustrate each line literally; the strange rule must be visible on screen every time it is mentioned.
- Vary shot sizes in a rhythm: medium (hook) → close (reaction) → establishing (world) → medium → close on the object → full two-shot → over-the-shoulder → close… Never two identical framings in a row. Every shot has a camera move (default creep, push_in on emotion, orbit on reveal, crane_up on establishing, pull_out on payoff).
- Vertical frame is narrow: keep groups tight (actors 0.9-1.2 apart), use `full` rather than `wide` for 2-3 people, `wide` only for crowds/places.
- Faces carry the comedy: change `face` with `events` on the key word (`{"w": 42, "face": "wink"}`), clips for actions (`point`, `shrug`, `laugh`, `cheer`, `scared`, `hold_up`, `give`, `turn_key`, `walk` with `"to"`).
- Captions: one word at a time (default). Put names and rule words in `captions.highlight` (yellow).
- Music: `music.mood` (whimsical, mystery, emotional, upbeat, spooky, epic, calm) and `stop_at_word` on the cliffhanger (music cuts, low drone, add an sfx `sting` or `heartbeat`). Level 0.5 = music at half the voice level (-6 dB); lower it if the user finds it loud.
- **Ending**: the cliffhanger shot is a slow push_in on the reveal (door, shadow, face in shock); on « Abonne-toi pour la partie deux ! » keep that image and add `{"type": "title", "w": <index of « Abonne-toi »>, "text": "PARTIE 2 ?", "y": 0.22, "size": 120}` plus an sfx `boing` or `pop` on « Abonne-toi ». No new information after the cliffhanger.
- SFX on the words they illustrate: `pop`, `whoosh`, `ding`, `chime`, `thud`, `click`, `creak`, `magic`, `boing`, `sting`, `bell`, `splash`, `crash`, `swoosh_up`, `tick`, `heartbeat`. About one every 2-4 shots; not on every cut.

## Stage 6: Storyboard check (stop here)
`node kit/tools/render.mjs stills story.json work/words.json work/stills` → one labelled still per shot (mid-shot) + `sheet_N.jpg` (12 per sheet). Look at every sheet yourself first and fix: faces hidden by arms, props or the frame edge; camera inside a wall or a character; a character facing away by mistake; empty or repeated framings; captions covering a face (`captions.y`); dark shots. Re-render the stills after fixes.
Send the sheets to the user with a one-line summary per sheet and ask: « Le storyboard te va ? Dis "render" ou ce qu'il faut corriger. »

## Stage 7: Render
`node kit/tools/render.mjs video story.json work/words.json work/video.mp4 --workers 3` with Bash `run_in_background` (about 4 frames/s on 4 CPUs: 2 min ≈ 15 min). Report progress. If it stops, run it again: finished parts are kept (`.done`).
Spot-check 4-6 frames with `render.mjs frames` if anything was changed after the storyboard.

## Stage 8: Sound + final file
`python3 kit/tools/finish.py story.json work/words.json work/video.mp4 voice.mp3 out/<slug>.mp4`
It synthesizes the music bed and SFX, sets music at `music.level` × voice (gated RMS), never edits the voice, normalizes to about -14 LUFS with a peak limiter, and muxes H.264 + AAC. Check it prints music at -6.0 dB vs voice (or the level you set).
QA: `ffmpeg -i out/<slug>.mp4 -vf "fps=1,scale=216:384,tile=8x4" -frames:v 1 out/qa.jpg`, look at it. Send the MP4 to the user (SendUserFile) with the title and description.

## Stage 9: Publish to YouTube Shorts (only after the user says yes)
Through the Uplika connector, YouTube only (no TikTok unless asked):
- `list_accounts` / `select_channels` to find the YouTube channel; never assume it is connected.
- Title: the French title with its one emoji and « (Partie 1) » (under 70 characters, no "IA", no brand names). Description: 1-2 French lines that ask a question to drive comments + 3-5 hashtags including `#shorts` (e.g. `#histoire #animation #shorts`).
- Show the user the title, description, channel and time, and get a yes before `publish`. Use `wait: true` and only say it is live when Uplika confirms. To schedule, pass `scheduledAt` in the user's Canadian time zone (Eastern by default; say the time as « 18 h (heure de l'Est) »). Good default slots for a French-speaking Canada + France audience: 12 h-13 h or 17 h-19 h Eastern.
- Ask the user once, the first time, how they want YouTube's "altered or synthetic content" setting; follow YouTube's rules (they require disclosure only for realistic-looking content).
- Never delete a post that is already live without asking: on YouTube it is permanent.

## Quality bar (check before sending anything)
- The rule is said in the first 3 seconds and shown in the first frame.
- A cut or a big change at least every 1-3 s; every shot moves; nobody is frozen.
- Every named character looks the same in every shot; the narrator always wears the same clothes.
- Captions are in sync (each word appears as it is said) and readable (no face behind them).
- At least 1 min 30. The video stops on the cliffhanger image, then « Abonne-toi pour la partie deux ! » with « PARTIE 2 ? » on screen, then ~1 s hold.
- Title: French, curiosity, one emoji, « (Partie N) ».

## Files
- `kit/engine/` engine (three.js r170, Lilita One font, OFL): `engine.js` (shots, camera, captions, fx), `chars.js` (characters, 40 clips), `textures.js` (faces: 22 expressions, shirts, surfaces), `props.js` (60+ props), `sets.js` (street, square, castle, room styles, beach, forest, field, snow, desert, sky, studio).
- `kit/tools/` `setup.sh`, `tts_local.py` (Piper), `tts_chatterbox.py` + `setup_chatterbox.sh` (Chatterbox, ref voices in `kit/voices/`), `align.py`, `render.mjs` (cast | stills | frames | video), `finish.py`.
- `kit/example/` the 23-second test episode « Ici, chaque mensonge fait neiger ❄️ » (script, ElevenLabs words, words.json, story.json), plus `lib_story.py` (shared series helpers and cast).
- `references/scene-spec.md` story.json reference. `references/story-format.md` script formula, example and checklist.
