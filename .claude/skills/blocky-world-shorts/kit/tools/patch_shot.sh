#!/bin/bash
# patch_shot.sh <shot n°> <partie> : from shorts/<slug>, renders one shot again (after a fix in make_story.py) and puts it back into the finished video.
# Only for a shot whose timing did not change. Needs work/video.mp4, work/words.json and voice.mp3.
set -e
K=$(cd "$(dirname "$0")/.." && pwd); n=$1; o=out/$(basename "$PWD" | sed 's/-[0-9]*$//')-partie-$2.mp4
[ -n "$KEEP_SHOT" ] || node $K/tools/render.mjs blender story.json work/words.json work/shot_$n.mp4 --shot $n | tee work/shot_$n.log | grep "^shot"   # KEEP_SHOT=1: use the work/shot_N.mp4 already rendered
read a b < <(sed -n 's/^shot [0-9]*: frames \([0-9]*\)-\([0-9]*\) .*/\1 \2/p' work/shot_$n.log)
N=$(ffprobe -v error -count_frames -show_entries stream=nb_read_frames -of csv=p=0 work/video.mp4)
[ $a -gt 0 ] && F="[0:v]trim=end_frame=$a,setpts=PTS-STARTPTS[p0];" P="[p0]" c=1 || c=0
[ $((b + 1)) -lt $N ] && G="[0:v]trim=start_frame=$((b + 1)),setpts=PTS-STARTPTS[p2];" Q="[p2]" d=1 || d=0
ffmpeg -v error -y -i work/video.mp4 -i work/shot_$n.mp4 -filter_complex "$F$G${P}[1:v]${Q}concat=n=$((c + d + 1)):v=1[v]" -map "[v]" -r 24 -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p work/video_new.mp4
[ "$N" = "$(ffprobe -v error -count_frames -show_entries stream=nb_read_frames -of csv=p=0 work/video_new.mp4)" ]
mv work/video_new.mp4 work/video.mp4
python3 $K/tools/finish.py story.json work/words.json work/video.mp4 voice.mp3 "$o.tmp.mp4" > work/finish.log 2>&1 && mv "$o.tmp.mp4" "$o" && echo "ok $o"
