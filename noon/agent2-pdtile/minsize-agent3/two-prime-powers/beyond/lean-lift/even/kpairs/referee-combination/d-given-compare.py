# compares each copied "Given" bullet of section 2 of the combination with its source line (substring test)
import re
K='/home/agent3/lean/lift-check/even/kpairs/'
comb=open(K+'combination-pairs.md').read().split('\n')
src={'P1':K+'p1/result.final.md','P2':K+'p2/result.as-at-second-look.md','P3':K+'p3/result.final.md'}
gl=open(K+'mine/given-lines.out').read()
role=None
for i,line in enumerate(comb,1):
    m=re.match(r'\*\*Role (P\d)',line)
    if m: role=m.group(1); continue
    if line.startswith('## 3'): break
    if role and line.startswith('- *'):
        j=line.find('*Given')
        label=line[3:j].strip(); body=line[j:].strip()
        lines=open(src[role]).read().split('\n')
        hits=[(n,l.find(body)) for n,l in enumerate(lines,1) if body in l]
        tail=[]
        for n,pos in hits:
            l=lines[n-1]; rest=l[pos+len(body):]
            tail.append((n,pos,len(rest),rest[:80]))
        print('comb line',i,role,'label:',label[:70],'| body chars',len(body),'| in source at (line,pos,chars after, what follows):',tail,'| in given-lines.out:',body in gl)
