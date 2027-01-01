# sec.sh slug... : checks the storyboard with made-up word times, without a voice (copy in /tmp/sec/shorts)
cd /home/user/bws-repo/shorts; mkdir -p /tmp/sec; ln -sfn /home/user/bws-repo/.claude /tmp/sec/.claude; mkdir -p /tmp/sec/shorts; cp lib*.py /tmp/sec/shorts/; for d in *.json *.txt; do [ -f "$d" ] && cp "$d" /tmp/sec/shorts/; done
for s in "$@"; do mkdir -p /tmp/sec/shorts/$s/work; cp $s/make_story.py $s/script.txt /tmp/sec/shorts/$s/; cp $s/lang /tmp/sec/shorts/$s/ 2>/dev/null
python3 - /tmp/sec/shorts/$s <<'P'
import sys,json
d=sys.argv[1]; w=open(d+'/script.txt').read().split(); json.dump({"words":[{"w":x,"s":round(.33*i,2),"e":round(.33*i+.3,2)} for i,x in enumerate(w)],"duration":.33*len(w)},open(d+'/work/words.json','w'))
P
(cd /tmp/sec/shorts/$s; python3 make_story.py > log 2>&1 && echo "$s ok $(tail -1 log | cut -c1-90)" || { echo "$s ECHEC"; tail -3 log | cut -c1-200; }); done
