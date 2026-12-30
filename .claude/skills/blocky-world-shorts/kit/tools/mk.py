# mk.py < file : "@@ slug" starts a story folder (make_story.py body follows, header added)
import sys, os
H='import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))\nfrom lib_go import *\n'
for blk in sys.stdin.read().split('\n@@ ')[1:]:
    slug, body = blk.split('\n',1); d='/home/user/bws-repo/shorts/'+slug.strip(); os.makedirs(d,exist_ok=True)
    open(d+'/make_story.py','w').write(H+body.rstrip('\n')+'\n'); print(slug, end=' ', flush=True); os.system(f'cd {d} && python3 make_story.py script')
