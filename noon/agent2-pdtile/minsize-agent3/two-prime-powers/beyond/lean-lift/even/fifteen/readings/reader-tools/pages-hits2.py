import re,sys
f=sys.argv[1]; secs=set(sys.argv[2].split(',')); w=int(sys.argv[3]); pats=sys.argv[4:]
s=open(f,encoding='utf-8').read()
lines=s.split('\n'); cur='head'; seen=set()
for i,l in enumerate(lines):
    m=re.match(r'^## (\d+)\.',l)
    if m: cur=m.group(1)
    elif l.startswith('## '): cur='x'
    if cur not in secs: continue
    for p in pats:
        for m in re.finditer(p,l):
            a=max(0,m.start()-w); b=min(len(l),m.end()+w)
            key=(i,a//(w))
            if key in seen: continue
            seen.add(key)
            print(f'[§{cur} line {i+1}] …{l[a:b]}…')
