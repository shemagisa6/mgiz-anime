import re,os
at=[l.split() for l in open('atelier.txt') if l.strip() and not l.startswith('#')]
s=open('series.md').read(); mk="\n## Stock de l'atelier (30/12/2026, tout en anglais)\n"
s=s.split(mk)[0]; o=[mk,"Écrit par machine depuis les textes : règle de départ, puis dernières phrases (ce que la partie 2 doit reprendre).\n"]
def T(x): return re.sub(r'\s+',' ',x.replace('^','')).strip()
for k,n,*r in at:
    p=f'lib_{n}.py' if k=='film' else f'{n}/make_story.py'
    if not os.path.exists(p): o.append(f'- **{n}** ({k})'); continue
    t=open(p).read(); i=max(t.find('CH ='),t.find('CH='),t.find('\ngo('),0) if k=='film' else t.find("go('''"); t=t[i:]
    L=[T(l.split('|')[0]) for l in t.splitlines() if l.count('|')>=3]
    L=[l.replace("go('''",'') for l in L if l]
    if not L:
        o.append(f'- **{n}** ({k})'); continue
    L2=[l for l in L if not l.startswith('Subscribe for')]
    o.append(f'- **{n}** ({k}) — {L[0]} … {" ".join(L2[-2:])}')
open('series.md','w').write(s+'\n'.join(o)+'\n')
print(len(o)); print('\n'.join(o[-6:]))
