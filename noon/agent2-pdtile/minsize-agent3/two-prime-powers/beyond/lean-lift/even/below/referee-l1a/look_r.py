import re,sys
p='/home/agent3/lean/lift-check/even/below/r/result.final.md'
L=open(p,encoding='utf-8').read().split('\n')
pats=[r'even s', r'\(R4\)[^′]', r's ≠ 0', r'odd s']
for i,l in enumerate(L,1):
    if i<41 or i>103: continue
    for pt in pats:
        for m in re.finditer(pt,l):
            a=max(0,m.start()-300); b=min(len(l),m.end()+400)
            print(i,pt,'::',l[a:b].replace('\n',' '))
            print('---')
