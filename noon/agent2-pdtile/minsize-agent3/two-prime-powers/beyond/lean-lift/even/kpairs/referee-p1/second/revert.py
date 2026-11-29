# Referee, second look: undo the 28 listed replacements in the present text (before §9) and compare with the text as returned;
# what is left must be exactly the additions that the text itself lists.
import re,difflib
ret=open('/home/agent3/lean/lift-check/even/kpairs/p1/result.as-returned.md',encoding='utf-8').read()
now=open('/home/agent3/lean/lift-check/even/kpairs/p1/result.md',encoding='utf-8').read()
i9=now.index('## 9. Changes after the referee')
body=now[:i9]; sec9=now[i9:]
n=0
for l in sec9.split('\n'):
    if not l.startswith('- **('): continue
    m=re.match(r'- \*\*\((\d)\)\*\* \*Place:\* (.*?) \*Old:\* "(.*)" \*New:\* "(.*)"(.*)$',l,flags=re.S)
    old=m.group(3).replace(' ⏎ ','\n').replace('⏎','\n'); new=m.group(4).replace(' ⏎ ','\n').replace('⏎','\n')
    assert body.count(new)==1,(n,body.count(new))
    body=body.replace(new,old); n+=1
print('replacements undone:',n)
A=ret.split('\n'); B=body.split('\n')
left=0
for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
    if tag=='equal': continue
    if tag=='replace' and i2-i1==j2-j1:
        for a,b in zip(A[i1:i2],B[j1:j2]):
            wa=re.findall(r'\S+|\s+',a); wb=re.findall(r'\S+|\s+',b)
            for t,x1,x2,y1,y2 in difflib.SequenceMatcher(None,wa,wb,autojunk=False).get_opcodes():
                if t!='equal':
                    left+=1; print('LEFT %d (in a line of the returned text beginning %r): OLD «%s» NEW «%s»'%(left,a[:40],''.join(wa[x1:x2])[:200],''.join(wb[y1:y2])[:260]))
    else:
        for a in A[i1:i2]: left+=1; print('LEFT %d: line of the returned text gone: %r'%(left,a[:120]))
        for b in B[j1:j2]: left+=1; print('LEFT %d: line added (%d characters): %r'%(left,len(b),b[:110]))
print('differences left after undoing the 28:',left)
