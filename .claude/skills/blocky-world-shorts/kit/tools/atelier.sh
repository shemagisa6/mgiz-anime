#!/bin/bash
# atelier.sh : the workshop that never stops. Reads shorts/atelier.txt from the top, again after every video, and makes the first one that is not finished:
#   film <name> <chapters>     -> voices, storyboards, render, join  (shorts/film-<name>-1/out/film-<name>.mp4)
#   short <slug> <partie>      -> voice, storyboard, render, finish  (shorts/<slug>/out/<slug without -N>-partie-<partie>.mp4)
# Add lines to atelier.txt at any time. Something that fails is noted and left for the next round.
# Start voix.sh too: it makes the voices ahead, in the time that the render leaves free.
#   setsid nohup bash atelier.sh > /tmp/atelier.log 2>&1 &     (one at a time: lock)
K=$(cd "$(dirname "$0")/.." && pwd); S=$(cd "$K/../../../../shorts" && pwd); exec 8>/tmp/bws-atelier.lock; flock -n 8 || { echo "already running"; exit 0; }
declare -A bad
prep() { # folders... : voice + storyboard
  if pgrep -f "tools/voix.sh" > /dev/null; then for s in "$@"; do while [ ! -f $S/$s/work/voice.ok ] && [ ! -f $S/$s/work/voice.bad ]; do sleep 10; done; done
  else bash $K/tools/voices.sh "$@" 8>&- < /dev/null; fi
  for s in "$@"; do [ -f $S/$s/work/voice.ok ] || { echo "$s: no voice"; return 1; }; [ -f $S/$s/work/video.ok ] || (cd $S/$s && python3 make_story.py) || { echo "$s: storyboard"; return 1; }; done; }
while true; do
  did=
  while read -r kind n p _; do
    [ -z "$kind" ] || [[ $kind == \#* ]] && continue
    [ "${bad[$kind$n]:-0}" -ge 2 ] && continue
    if [ $kind = film ]; then o=$S/film-$n-1/out/film-$n.mp4; else o=$S/$n/out/$(echo $n | sed 's/-[0-9]*$//')-partie-$p.mp4; fi
    [ -f "$o" ] && continue
    echo "$(date -u +%d/%H:%M) >> $kind $n"
    if [ $kind = film ]; then { pgrep -f "tools/voix.sh" > /dev/null || prep $(for i in $(seq $p); do echo film-$n-$i; done); } && bash $K/tools/film.sh $n $p 8>&- < /dev/null
    else # voices by batches of 6 Shorts: the voice engine starts once
      [ -f $S/$n/work/voice.ok ] || bash $K/tools/voices.sh $n $(awk '$1=="short"{print $2}' $S/atelier.txt | while read -r x; do [ $x = $n ] || [ -f $S/$x/work/voice.ok ] || echo $x; done | head -5) 8>&- < /dev/null
      prep $n && bash $K/tools/queue.sh $n:$p 8>&- < /dev/null; fi
    [ -f "$o" ] && echo "$(date -u +%d/%H:%M) ok $o" || { bad[$kind$n]=$((${bad[$kind$n]:-0}+1)); echo "$(date -u +%d/%H:%M) FAILED $kind $n"; }
    did=1; break
  done < $S/atelier.txt
  [ -z "$did" ] && sleep 60
done
