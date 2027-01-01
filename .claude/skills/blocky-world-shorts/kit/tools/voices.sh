#!/bin/bash
# voices.sh <slug> [slug...] : for each shorts/<slug>, make the Conteur voice, align it and tighten it. Skips the ones already done.
K=$(cd "$(dirname "$0")/.." && pwd); S=$(cd "$K/../../../../shorts" && pwd)
for s in "$@"; do
  cd "$S/$s" || continue
  [ -f work/voice.ok ] && continue
  mkdir -p work out; l=$(cat lang 2>/dev/null || echo fr)
  python3 $K/tools/tts_voicestudio.py script.txt voice.mp3 --lang $l > tts.log 2>&1 && ! grep -E "CHECK|WARNING" tts.log | { [ -f long ] && grep -vE "probably too (short|long)" || { [ $l = en ] && grep -v "probably too short" || cat; }; } | grep -q . &&
  python3 $K/tools/align.py voice.mp3 --script script.txt --lang $l --out work >> tts.log 2>&1 &&
  python3 $K/tools/tighten.py voice.mp3 work/words.json $([ $l = en ] && echo --max $([ -f long ] && echo 0.55 || awk -v d="$(ffprobe -v error -show_entries format=duration -of csv=p=0 voice.mp3)" 'BEGIN{print (d > 72 ? 0.36 : 0.5)}') --min-total $([ -f long ] && echo 15 || echo 26)) >> tts.log 2>&1 &&
  { [ $l = fr ] || [ -f long ] || python3 $K/tools/pace.py voice.mp3 work/words.json >> tts.log 2>&1; } &&
  { [ $l = fr ] || python3 $K/tools/breathe.py voice.mp3 work/words.json $([ -f long ] && echo --target 78 --max-add 0.38) >> tts.log 2>&1; } && touch work/voice.ok
  echo "$s: $([ -f work/voice.ok ] && echo ok || echo FAILED) $(ffprobe -v error -show_entries format=duration -of csv=p=0 voice.mp3) s"
done
voicestudio stop; echo "voices done"
