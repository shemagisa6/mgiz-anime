# qa1.sh slug [partie] : quick checks + one sheet (one image per caption beat, 32 images)
S=/tmp/claude-0/s/436841346967/scratchpad; K=/home/user/bws-repo/.claude/skills/blocky-world-shorts/kit; s=$1; p=${2:-1}
V=/home/user/bws-repo/shorts/$s/out/${s%-[0-9]}-partie-$p.mp4; D=$S/qa/$s; mkdir -p $D
python3 -I $K/tools/short_qa.py $V $D | grep -E "SPECS|LOUD|SILEN|FRAMES"; rm -f $D/sheet_*.jpg
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $V)
ffmpeg -nostdin -v error -y -i $V -vf "fps=32/$d,scale=230:-1,tile=8x4" -frames:v 1 -q:v 4 $S/qa/$s.jpg; echo "$s bytes=$(stat -c %s $V) ms=$(awk -v d=$d 'BEGIN{print int(d*1000)}') $S/qa/$s.jpg"
