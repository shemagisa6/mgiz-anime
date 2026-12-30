import sys,re
bad=0
for f in sys.argv[1:]:
    for n,l in enumerate(open(f),1):
        if l.count('|')<4 or '@' not in l: continue
        p=[a.strip() for a in re.split(r' \|(?= )',l.rstrip('\n'))]; t=p[0]; x=p[4] if len(p)>4 else ''
        w={re.sub(r"[^a-z0-9']","",a.lower()).strip("'") for a in re.split(r"[\s…]+",t)}
        w={a.replace('^','') for a in w}
        for m in re.findall(r'@(\w+)',x):
            if m.lower() not in w: bad+=1; print(f'{f}:{n}: @{m} not in: {t[:90]}')
sys.exit(bad>0)
