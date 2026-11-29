"""Adds up the outputs of the test runs (test_rec.py, test_rec2.py).  usage: counts.py file..."""
import sys, re, ast
from fractions import Fraction as Fr
tot={}; mx={}; heads=[]; fails=0; best=[]
for fn in sys.argv[1:]:
    for line in open(fn):
        line=line.rstrip('\n')
        if line.startswith('seed'):
            heads.append(fn+': '+line); fails+=int(re.search(r'failures (\d+)',line).group(1)); continue
        if line.startswith('FAIL'): print(fn,line); continue
        if line.startswith('largest K_same'): best.append(fn+': '+line); continue
        m=re.match(r"\s+(.*) (\S+)$",line)
        if not m: continue
        key,val=m.group(1),m.group(2)
        if key.startswith("('xmax'") or key.startswith("('N3max'") or key.startswith('largest'):
            v=Fr(val); mx[key]=max(mx.get(key,Fr(0)),v)
        else: tot[key]=tot.get(key,0)+int(val)
for h in heads: print(h)
print('failures in all runs:',fails)
def grp(prefix): return {k:v for k,v in tot.items() if k.startswith(prefix)}
for k in sorted(k for k in tot if not k.startswith('(')): print('  %-75s %d'%(k,tot[k]))
for pre,name in (("('sizes'",'by sizes (n1, n2)'),("('mod'",'by modulus'),("('r'",'by number of elements'),("('class 1 kind'",'by kind of the class 1'),("('class 2 kind'",'by kind of the class 2'),("('inner kind'",'by kind of the inner decoration')):
    g=grp(pre)
    def keyf(k):
        t=ast.literal_eval(k); return tuple(t[1:])
    print(name+': '+', '.join('%s: %d'%(' '.join(str(x) for x in keyf(k)) if len(keyf(k))==1 else str(keyf(k)).replace(' ',''),g[k]) for k in sorted(g,key=keyf))+'  (sum %d)'%sum(g.values()))
print('largest x met, by size of the class: '+', '.join('%d: %s'%(ast.literal_eval(k)[1],mx[k]) for k in sorted((k for k in mx if k.startswith("('xmax'")),key=lambda k:ast.literal_eval(k)[1])))
n3=sorted((k for k in mx if k.startswith("('N3max'")),key=lambda k:ast.literal_eval(k)[1:])
print('largest E N_3 met, by sizes: '+', '.join('%s: %s'%(str(ast.literal_eval(k)[1:]).replace(' ',''),mx[k]) for k in n3))
for k in mx:
    if k.startswith('largest'): print(k,mx[k])
for b in best: print(b)
