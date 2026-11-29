# Referee: the inequalities (I), (II) of Theorem 1 with the TRUE probabilities of A_e, A_o, Z, Y_e, Y_o, for large first layers,
# from the exact joint law of (sum, set of flat levels) of each top class (tree.dist, checked against all signings),
# and the bounds P(N) <= prod p0, P(M) <= prod(p0+xi) - prod p0, left side of (I) <= Phi (all classes even).
import sys, random
from math import comb
from fractions import Fraction as Fr
src=open('tree.py').read().split('def main():')[0]
exec(src)
def kappa(p): return Fr(2,2**(p-1)*(2**(p-1)-1))
def P(n,w):
    if (n+w)%2 or abs(w)>n: return Fr(0)
    return Fr(comb(n,(n+w)//2),2**n)
def xi(p,n):
    if n<p or (n%2==0 and n<2*p): return Fr(0)
    return Fr(1,2**(p-1)) if n%2 else Fr(1,4**(p-1))
p=int(sys.argv[1]); b=int(sys.argv[2]); nmax=int(sys.argv[3]); N=int(sys.argv[4]); seed=int(sys.argv[5])
rng=random.Random(seed); al=kappa(p); be=Fr(1,2**(p-2))
st={'layers':0,'k=0':0,'k odd':0,'k even mixed':0,'k=p-1':0,'Jpos':0,'Mpos':0,'failI':0,'failII':0,'failN':0,'failM':0,'failPhi':0,'faildiv':0,'failT2':0}
best={'I':(Fr(0),None),'II':(Fr(0),None),'I_not_trivial':(Fr(0),None)}
seen=set()
for it in range(N):
    prof=rng.choice(['even','even','even','odd','mixed','pairs+','big'])
    if prof=='even': ns=[2*rng.randrange(0,nmax//2+1) for _ in range(p-1)]
    elif prof=='odd': ns=[2*rng.randrange(0,(nmax+1)//2)+1 for _ in range(p-1)]
    elif prof=='pairs+':
        ns=[2]*(p-1)
        for _ in range(rng.randrange(0,3)): ns[rng.randrange(p-1)]=rng.choice([0,4,6,2*p,2*p+2,p,1])
    elif prof=='big':
        ns=[rng.choice([2*p,2*p+2,4*p,p,p+2,2,4]) for _ in range(p-1)]
        ns=[min(n,max(nmax,2*p+2)) for n in ns]
    else: ns=[rng.randrange(0,nmax+1) for _ in range(p-1)]
    classes=[gen(rng,p,b,n,rng.choice(['mix','full','fullpairs','fullfours','fullodd','one'])) for n in ns]
    key=tuple(tuple(sorted(c.items())) for c in classes)
    if key in seen: continue
    seen.add(key)
    state=None
    for c,n in zip(classes,ns):
        dj=dist(p,b,c)
        if state is None:
            state={}
            for (s,m),cnt in dj.items(): k=(s,s,m); state[k]=state.get(k,0)+cnt
        else:
            new={}
            for (eq,tot,mk),cnt in state.items():
                for (s,m),c2 in dj.items():
                    k=(eq if eq==s else NONE,tot+s,mk&m); new[k]=new.get(k,0)+cnt*c2
            state=new
    tot2=2**sum(ns)
    pAe=pAo=pZ=pYe=pYo=pN=0
    for (eq,tot,mk),cnt in state.items():
        if eq!=NONE:
            if eq%2: pAo+=cnt
            elif eq!=0: pAe+=cnt
        if mk:
            if tot%p: st['faildiv']+=1; print('FAIL p | sigma(W)',key); continue
            g=tot//p
            if g==0: pZ+=cnt
            elif g%2==0: pYe+=cnt
            else: pYo+=cnt
    # N: J nonempty and all s_t = 0 : needs the joint law; recompute with a flag
    stN=None
    for c in classes:
        dj=dist(p,b,c); z0={}
        for (s,m),cnt in dj.items():
            if s==0: z0[m]=z0.get(m,0)+cnt
        if stN is None: stN=dict(z0)
        else:
            new={}
            for mk,cnt in stN.items():
                for m,c2 in z0.items(): new[mk&m]=new.get(mk&m,0)+cnt*c2
            stN=new
    pN=sum(cnt for mk,cnt in stN.items() if mk)
    pJ=pZ+pYe+pYo; pM=pJ-pN
    pAe,pAo,pZ,pYe,pYo,pN,pM,pJ=[Fr(x,tot2) for x in (pAe,pAo,pZ,pYe,pYo,pN,pM,pJ)]
    I=pAe+al*pZ+(1+al)*pYe+be*pYo; II=pAo+be*(pZ+pYe)+(1+al)*pYo
    k=sum(n%2 for n in ns); typ='k=0' if k==0 else ('k=p-1' if k==p-1 else ('k odd' if k%2 else 'k even mixed'))
    st['layers']+=1; st[typ]+=1
    if pJ>0: st['Jpos']+=1
    if pM>0: st['Mpos']+=1
    if I>al: st['failI']+=1; print('FAIL (I)',ns,key,I)
    if II>be: st['failII']+=1; print('FAIL (II)',ns,key,II)
    z=Fr(1); zz=Fr(1)
    for n in ns: z*=P(n,0); zz*=P(n,0)+xi(p,n)
    if pN>z: st['failN']+=1; print('FAIL N',ns,key)
    if pM>zz-z: st['failM']+=1; print('FAIL M',ns,key)
    if k==0:
        e=sum(prodP for prodP in [ (lambda w: __import__('functools').reduce(lambda a_,n: a_*P(n,w),ns,Fr(1)))(w) for w in range(-min(ns),min(ns)+1) if w!=0])
        Phi=e+al*z+(1+al)*(zz-z)
        if I>Phi or e!=pAe: st['failPhi']+=1; print('FAIL Phi',ns,key,I,Phi)
    # Theorem 2's first-layer bound for k even: (I)/alpha + P(A_o)/beta <= 1 (worst inner values)
    if k%2==0 and (pAe+al*pZ+(1+al)*pYe)/al+pAo/be>1: st['failT2']+=1; print('FAIL T2 layer',ns,key)
    if I/al>best['I'][0]: best['I']=(I/al,ns)
    if II/be>best['II'][0]: best['II']=(II/be,ns)
    if I/al>best['I_not_trivial'][0] and set(ns)-{0,2}: best['I_not_trivial']=(I/al,ns)
print('p',p,'depth of the classes',b,'sizes to',nmax,'seed',seed,st,'largest layer',max(sum(m for c in key for _,m in c) for key in seen))
for k_,(v,ns) in best.items(): print('  largest',k_,'/its bound:',v,float(v),'at sizes',ns)
