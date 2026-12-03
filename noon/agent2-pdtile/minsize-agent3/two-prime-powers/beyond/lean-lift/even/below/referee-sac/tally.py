import re
t=open('fam.out').read().split('\n')
fam=0
for ln in t:
    m=re.search(r': (\d+) multisets, t =',ln)
    if m: fam+=int(m.group(1))
tot=int(re.search(r'multisets counted: (\d+)',open('fam.out').read()).group(1))
print('multisets in the listed families:',fam,' counted in all:',tot,' new ones met in the climb:',tot-fam)
kinds={}
for ln in t:
    f=ln.split(' | ')
    if len(f)>=4 and f[1].strip().isdigit():
        k=re.sub(r' k=\d+','',f[0]); c=int(f[1]); r=float(f[2])
        a=kinds.setdefault(k,[0,0.0]); a[0]+=c; a[1]=max(a[1],r)
for k in sorted(kinds): print(k,kinds[k])
print('all divisors with a signing:',sum(v[0] for v in kinds.values()))
