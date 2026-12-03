# cuts statement-level paragraphs out of both copies and compares them
import re, difflib, sys
B='/home/agent3/lean/lift-check/even/below/e/'
old=open(B+'result.as-at-second-look.md',encoding='utf-8').read().split('\n')
new=open(B+'result.final.md',encoding='utf-8').read().split('\n')
def kind(l):
    if l.startswith('# '): return 'TITLE'
    if l.startswith('**This is the role'): return 'FULL-STATEMENT'
    if l.startswith('### Theorem') or l.startswith('### Corollary'): return 'HEAD'
    if l.startswith('*Given:'): return 'GIVEN'
    if l.startswith('**(i)'): return 'CLAUSES'
    if l.startswith('*Proof'): return 'PROOF'
    if l.startswith('> '): return 'QUOTED-STATEMENT'
    return None
def pick(ls):
    return [(i+1,kind(l),l) for i,l in enumerate(ls) if kind(l)]
po,pn=pick(old),pick(new)
print('statement-level paragraphs: old',len(po),'new',len(pn))
so=[l for _,_,l in po]; sn=[l for _,_,l in pn]
sm=difflib.SequenceMatcher(None,so,sn,autojunk=False)
def sent(s):
    return re.split(r'(?<=[.;:])\s+',s)
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal':
        for k in range(i1,i2):
            print('SAME   ',po[k][1],'old line',po[k][0],'new line',pn[j1+k-i1][0],'|',po[k][2][:70].replace('\n',' '))
        continue
    print('=== CHANGED',tag,[ (po[k][1],po[k][0]) for k in range(i1,i2)],'->',[(pn[k][1],pn[k][0]) for k in range(j1,j2)])
    a=' '.join(so[i1:i2]); b=' '.join(sn[j1:j2])
    sa,sb=sent(a),sent(b)
    m2=difflib.SequenceMatcher(None,sa,sb,autojunk=False)
    for t,a1,a2,b1,b2 in m2.get_opcodes():
        if t=='equal': continue
        for x in sa[a1:a2]: print('   - ',x)
        for x in sb[b1:b2]: print('   + ',x)
# constants in statement-level paragraphs: all decimal numbers and integers > 3 digits
def consts(ls):
    out=[]
    for l in ls: out+=re.findall(r'\d+\.\d+|\d{4,}',l)
    return out
co,cn=consts(so),consts(sn)
from collections import Counter
print('constants only in old:',sorted((Counter(co)-Counter(cn)).items()))
print('constants only in new:',sorted((Counter(cn)-Counter(co)).items()))
# the bold claims
for name,pat in [('E1',r'### Theorem E1\.[^\n]*'),('E2',r'### Theorem E2\.[^\n]*'),('E3 clauses',r'\*\*\(i\) [^\n]*')]:
    a=re.findall(pat,'\n'.join(old)); b=re.findall(pat,'\n'.join(new))
    print(name,'old==new:',a==b,len(a),len(b)); print('   ',b)
