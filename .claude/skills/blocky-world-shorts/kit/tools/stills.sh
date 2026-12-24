#!/bin/bash
# stills.sh <slug> [slug...] : waits for voices.sh to end, then builds story.json and the Blender check sheets of each episode.
K=$(cd "$(dirname "$0")/.." && pwd); S=$(cd "$K/../../../../shorts" && pwd)
while pgrep -f tools/voices.sh > /dev/null; do sleep 10; done
for s in "$@"; do
  cd "$S/$s" && [ -f work/voice.ok ] || { echo "$s: voice not ready"; continue; }
  python3 make_story.py > work/story.log 2>&1 && node $K/tools/render.mjs blender-stills story.json work/words.json work/stills > work/stills.log 2>&1 && echo "$s: stills ok" || echo "$s: stills FAILED"
done
echo "stills done"
