#!/bin/bash
# queue.sh <slug:partie> [...] : renders in Blender then finishes each video, one at a time. Rerun the same command to resume.
# Queues run one after the other, never together. Start it detached so it goes on between two turns:
#   setsid nohup bash queue.sh fleurs-3:3 secrets:1 > /tmp/queue.log 2>&1 &
K=$(cd "$(dirname "$0")/.." && pwd); S=$(cd "$K/../../../../shorts" && pwd)
exec 9>/tmp/bws-queue.lock; flock 9   # a second queue waits for the first one to end
while pgrep -f "tools/(voices|stills).sh" > /dev/null; do sleep 15; done   # voices and renders slow each other down
for e in "$@"; do
  s=${e%%:*}; n=${e##*:}; o=out/$(echo $s | sed 's/-[0-9]*$//')-partie-$n.mp4
  cd "$S/$s" || continue
  [ -f "$o" ] && { echo "$e: already done"; continue; }
  [ -f work/voice.ok ] && [ -f story.json ] || { echo "$e: not ready"; continue; }
  mkdir -p out
  for t in 1 2; do [ -f work/video.ok ] || { node $K/tools/render.mjs blender story.json work/words.json work/video.mp4 > work/render.log 2>&1 && touch work/video.ok; }; done
  [ -f work/video.ok ] && python3 $K/tools/finish.py story.json work/words.json work/video.mp4 voice.mp3 "$o.tmp.mp4" > work/finish.log 2>&1 && mv "$o.tmp.mp4" "$o"
  echo "$(date -u +%H:%M) $e: $([ -f "$o" ] && echo "ok $(ffprobe -v error -show_entries format=duration -of csv=p=0 $o) s" || echo FAILED)"
done
echo "queue done"
