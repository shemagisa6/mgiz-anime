#!/bin/bash
# film.sh <name> <chapters> : a long video (16:9). Renders shorts/film-<name>-1..N one after the other in Blender, joins them, adds the sound once.
#   setsid nohup bash film.sh secrets 7 > /tmp/film.log 2>&1 &      -> shorts/film-<name>-1/out/film-<name>.mp4 (rerun to resume)
# Same lock as queue.sh: never two renders together; waits for the voice of each chapter while voix.sh is making them.
K=$(cd "$(dirname "$0")/.." && pwd); S=$(cd "$K/../../../../shorts" && pwd); n=$1; N=$2; O=$S/film-$n-1/out/film-$n.mp4
[ -f "$O" ] && { echo "$n: already done"; exit 0; }
exec 9>/tmp/bws-queue.lock; flock 9
v=0; for i in $(seq $N); do [ -f $S/film-$n-$i/work/voice.ok ] && v=$((v+1)); done
[ $v = $N ] && python3 $K/tools/slow.py $S/film-$n $N   # the whole film: more than 8 minutes
for i in $(seq $N); do
  while pgrep -f "tools/stills.sh" > /dev/null; do sleep 15; done
  cd "$S/film-$n-$i" || exit 1
  while [ ! -f work/voice.ok ] && [ ! -f work/voice.bad ] && pgrep -f "tools/voix.sh" > /dev/null; do sleep 10; done
  [ -f work/voice.ok ] && { [ -f work/video.ok ] || python3 make_story.py; } && [ -f story.json ] || { echo "chapter $i: not ready"; exit 1; }
  for t in 1 2; do [ -f work/video.ok ] || { node $K/tools/render.mjs blender story.json work/words.json work/video.mp4 > work/render.log 2>&1 && touch work/video.ok; }; done
  [ -f work/video.ok ] || { echo "chapter $i: render FAILED"; exit 1; }
  echo "$(date -u +%H:%M) $n chapter $i: ok $(ffprobe -v error -show_entries format=duration -of csv=p=0 work/video.mp4) s"
done
python3 $K/tools/film_join.py "$S/film-$n" $N "$O" && echo "$(date -u +%H:%M) film $n: ok $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$O") s" || echo "film $n: join FAILED"
