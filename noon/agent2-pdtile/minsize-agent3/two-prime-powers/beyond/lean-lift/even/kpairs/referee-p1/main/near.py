# Referee: decorations built from the near-equality rows of the table, each top class on one residue, layer over layer
# (chains with unequal rows), by exact counts with kdec.kvals; and the equality cases of Theorem 2.
import sys
argv=sys.argv[:]; sys.argv=['x','none']
import kdec
from kdec import kvals,kappa
from fractions import Fraction as Fr
from math import prod
import itertools
def layered(p,rows,zeros=0):
    d={}
    for j,row in enumerate(rows):
        for t,n in enumerate(row,1):
            if n: d[t*p**j]=n
    if zeros: d[0]=zeros
    return d
def report(p,a,d,tag,st):
    ks,ko=kvals(p,a,d); al=kappa(p); be=Fr(1,2**(p-2)); psi=(ks-1)/al+ko/be
    st['n']+=1
    if ks>=1+al or ko>be or psi>1: st['fail']+=1; print('FAIL',tag,sorted(d.items()),ks,ko,psi)
    if psi==1: st['psi1']+=1
    if ks>st['best'][0]: st['best']=(ks,tag)
    return ks,ko,psi
mode=argv[1]
if mode=='special':
    for p in (5,7):
        pairs_same={t:2 for t in range(1,p)}; 
        for t in range(1,p): pairs_same[p*t]=1
        ks,ko=kvals(p,2,pairs_same); al=kappa(p); be=Fr(1,2**(p-2))
        print('p',p,'two copies of t in each class over p*{1..p-1}:',ks-1,ko,'Psi',(ks-1)/al+ko/be)
        pairs_diff={}
        for t in range(1,p): pairs_diff[t]=1; pairs_diff[t+p]=1; pairs_diff[p*t]=1
        ks,ko=kvals(p,2,pairs_diff)
        print('p',p,'t and t+p in each class over p*{1..p-1}:',ks-1,ko,'Psi',(ks-1)/al+ko/be)
        ks,ko=kvals(p,1,{t:1 for t in range(1,p)}); print('p',p,'{1..p-1}:',ks-1,ko,'Psi',(ks-1)/al+ko/be)
        full={j:1 for j in range(p)}; ks,ko=kvals(p,1,full); print('p',p,'{0..p-1} on Z_p: K_same-1,K_other',ks-1,ko)
    # k odd candidates for p=5: a full group in one class over {1,2,3,4}
    d={1:1,6:1,11:1,16:1,21:1,5:1,10:1,15:1,20:1}; ks,ko=kvals(5,2,d); print('full group in class 1 over 5*{1,2,3,4}:',ks-1,ko,'Psi',(ks-1)*120+ko*8)
    d={1:3,6:3,11:3,16:3,21:3,5:1,10:1,15:1,20:1}; ks,ko=kvals(5,2,d); print('triples on a full group over 5*{1,2,3,4}:',ks-1,ko,'Psi',(ks-1)*120+ko*8)
    d={1:1,6:1,11:1,16:1,21:1,5:2,10:2,15:2,20:2}; ks,ko=kvals(5,2,d); print('full group in class 1 over pairs:',ks-1,ko,'Psi',(ks-1)*120+ko*8)
if mode=='rows':
    p=int(argv[2]); depth=int(argv[3]); maxstates=int(argv[4])
    if p==5: R=[(2,2,2,2),(2,2,2,4),(2,2,4,4),(2,4,4,4),(4,4,4,4),(2,2,2,6),(2,2,4,6),(1,1,1,1),(2,2,2,10)]
    elif p==7: R=[(2,)*6,(2,)*5+(4,),(2,)*4+(4,4),(4,)*6,(1,)*6,(2,)*5+(6,)]
    else: R=[(2,)*(p-1),(2,)*(p-2)+(4,),(1,)*(p-1)]
    st={'n':0,'fail':0,'psi1':0,'best':(Fr(0),None)}; skipped=0; out=[]
    for rows in itertools.product(R,repeat=depth):
        d=layered(p,rows)
        if prod(m+1 for m in d.values())>maxstates: skipped+=1; continue
        ks,ko,psi=report(p,depth,d,rows,st); out.append((ks,rows,ko,psi))
    out.sort(reverse=True)
    print('rows p',p,'depth',depth,'decorations',st['n'],'skipped (too many states)',skipped,'fails',st['fail'],'Psi=1:',st['psi1'])
    al=kappa(p)
    for ks,rows,ko,psi in out[:6]: print('   ',rows,'K_same-1 =',ks-1,'= %.6f kappa'%float((ks-1)/al),'K_other',ko,'Psi %.6f'%float(psi))
