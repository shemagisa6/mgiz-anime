#!/bin/bash
# voix.sh : makes the voices ahead, quietly (nice 10), while atelier.sh renders. Same list (shorts/atelier.txt), at most $1 folders ahead (12).
#   setsid nohup bash voix.sh >> /tmp/voix.log 2>&1 &     (one at a time: lock). Two failures on a folder -> work/voice.bad (remove it to try again)
K=$(cd "$(dirname "$0")/.." && pwd); S=$(cd "$K/../../../../shorts" && pwd); exec 7>/tmp/bws-voix.lock; flock -n 7 || { echo "already running"; exit 0; }
A=${1:-12}; declare -A t
while true; do
  todo=(); ready=0
  while read -r kind n p _; do
    case $kind in film) L=$(for i in $(seq $p); do echo film-$n-$i; done);; short) L=$n;; *) continue;; esac
    for s in $L; do w=$S/$s/work
      [ -f $w/video.ok ] || [ -f $w/voice.bad ] || ls $S/$s/out/*partie-$p.mp4 > /dev/null 2>&1 && continue
      if [ -f $w/voice.ok ]; then ready=$((ready+1)); else todo+=($s); fi
      [ $((ready + ${#todo[@]})) -ge $A ] && break 2; done
  done < $S/atelier.txt
  if [ ${#todo[@]} = 0 ]; then sleep 60; continue; fi
  nice -n 10 bash $K/tools/voices.sh "${todo[@]:0:4}" 7>&-
  for s in "${todo[@]:0:4}"; do [ -f $S/$s/work/voice.ok ] || { t[$s]=$((${t[$s]:-0}+1)); [ ${t[$s]} -ge 2 ] && touch $S/$s/work/voice.bad && echo "$s: voice.bad"; }; done
done
