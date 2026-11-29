# Referee, second look: each entry of the new §9 against the two files.
import re
ret=open('/home/agent3/lean/lift-check/even/kpairs/p1/result.as-returned.md',encoding='utf-8').read()
now=open('/home/agent3/lean/lift-check/even/kpairs/p1/result.md',encoding='utf-8').read()
i9=now.index('## 9. Changes after the referee')
body=now[:i9]; sec9=now[i9:]
entries=[l for l in sec9.split('\n') if l.startswith('- **(')]
print('entries:',len(entries)); bychange={}
allok=True
for k,l in enumerate(entries,1):
    m=re.match(r'- \*\*\((\d)\)\*\* \*Place:\* (.*?) \*Old:\* "(.*)" \*New:\* "(.*)"(.*)$',l,flags=re.S)
    if not m: print(k,'NOT PARSED:',l[:200]); allok=False; continue
    n,place,old,new,rest=m.groups(); bychange[n]=bychange.get(n,0)+1
    old=old.replace('⏎','\n'); new=new.replace('⏎','\n')
    oin=ret.count(old); nin=body.count(new); ostill=body.count(old); nwas=ret.count(new)
    flag='' if (oin>=1 and nin>=1) else '   <-- LOOK'
    if flag: allok=False
    print('%2d change %s | old in returned: %d | new in present text (before §9): %d | old still in present text: %d | new already in returned: %d | tail after the closing quote: %r | %s%s'%(k,n,oin,nin,ostill,nwas,rest[:60],place[:70],flag))
print('by change:',dict(sorted(bychange.items())),'all found:',allok)
