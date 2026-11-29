import re
K='/home/agent3/lean/lift-check/even/kpairs/'
rep=open(K+'report-referee-combination-2.md',encoding='utf-8').read()
fin=open(K+'combination-pairs.md',encoding='utf-8').read()
old=open(K+'combination-pairs.as-at-second-look.md',encoding='utf-8').read()
olds=re.findall(r'^- Old: "(.*)"$',rep,re.M); news=re.findall(r'^- New: "(.*)"$',rep,re.M)
print(len(olds),'Old strings;',len(news),'New strings')
for i,o in enumerate(olds): print('old',i+1,'in second-look state:',old.count(o),' in final:',fin.count(o))
for i,n in enumerate(news): print('new',i+1,'in final:',fin.count(n))
for m in re.findall(r'\*\*`@@(\w+)@@`:\*\* "(.*)"$',rep,re.M): print('mark',m[0],'in final:',fin.count(m[1]))
import difflib
a=old.split('\n'); b=fin.split('\n')
n=0
for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
    if tag!='equal':
        n+=1
        for k in range(i1,i2):
            sm=difflib.SequenceMatcher(None,a[k],b[j1+k-i1] if j1+k-i1<j2 else '',autojunk=False)
            ch=[(t,a[k][x1:x2][:160],(b[j1+k-i1][y1:y2] if j1+k-i1<j2 else '')[:200]) for t,x1,x2,y1,y2 in sm.get_opcodes() if t!='equal']
            print('line',k+1,len(ch),'changed spans')
print(n,'changed blocks of lines')
# the 14 Given lines of §2 against the final texts
sec=fin[fin.index('## 2. What is given'):fin.index('Behind these lines are')]
texts={r:open(K+r+'/result.final.md',encoding='utf-8').read() for r in ('p1','p2','p3')}
cur=None;ok=0;bad=0
for l in sec.split('\n'):
    m=re.match(r'\*\*Role (P\d)',l)
    if m: cur=m.group(1).lower()
    if l.startswith('- *') and cur:
        body=l[l.index('*Given:*'):]
        if body in texts[cur]: ok+=1
        else: bad+=1; print('NOT FOUND',cur,l[:80])
print('Given lines found word for word in the final texts:',ok,' not found:',bad)
