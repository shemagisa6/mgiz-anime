#!/bin/bash
# preview.sh <slug…> — look at the pictures of a story BEFORE its voice exists (guessed word times), in a side folder: /tmp/bws-prev/<slug>/work/st/sheet_*.jpg
cd "$(dirname "$0")/../../../../../shorts" || exit 1
K=$(cd ../.claude/skills/blocky-world-shorts/kit && pwd); P=/tmp/bws-prev; mkdir -p $P; ln -sf "$PWD"/lib_*.py $P/
for s in "$@"; do
  grep -q lib_go $s/make_story.py && [ ! -f $s/work/voice.ok ] && (cd $s && python3 make_story.py script > /dev/null)
  mkdir -p $P/$s/work $P/$s/out; cp $s/make_story.py $s/script.txt $s/lang $P/$s/; [ -f $s/long ] && touch $P/$s/long
  ( cd $P/$s || exit; python3 - <<'PY'
import json, re
t = 0.04; o = []
for w in open("script.txt").read().split():
    d = 0.08 + 0.045 * len(re.sub(r"\W", "", w)); o.append({"w": w, "s": round(t, 3), "e": round(t + d, 3)}); t += d + (0.42 if re.search(r'[.!?]["”]?$', w) else 0.18 if w[-1] in ",:;" else 0.0)
json.dump({"words": o}, open("work/words.json", "w"))
PY
    python3 make_story.py > prev.log 2>&1 && nice timeout 200 node $K/tools/render.mjs stills story.json work/words.json work/st >> prev.log 2>&1; echo "$s: $(tail -1 prev.log | cut -c1-200)" )
done
