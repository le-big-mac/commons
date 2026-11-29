import re,sys
f=sys.argv[1]; pats=sys.argv[2:]
s=open(f,encoding='utf-8').read()
lines=s.split('\n')
# section of each line
sec=[]; cur='(head)'
for l in lines:
    m=re.match(r'^## (\d+)\.',l)
    if m: cur='§'+m.group(1)
    elif l.startswith('## '): cur=l[3:25]
    sec.append(cur)
for p in pats:
    rx=re.compile(p)
    print('#### pattern',p)
    n=0
    for i,l in enumerate(lines):
        for m in rx.finditer(l):
            n+=1
            a=max(0,m.start()-230); b=min(len(l),m.end()+230)
            print(f'[{sec[i]} line {i+1} col {m.start()}] …{l[a:b]}…\n')
    print('#### hits:',n,'\n')
