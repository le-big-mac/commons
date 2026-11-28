import numpy as np, itertools, random, time, math
from math import gcd
def vals(D, L, signs):
    # dict d -> array over signings of value or nan ; own code, complex roots
    D=np.array(D); out={}
    for d in range(1,L+1):
        if L%d: continue
        z=np.exp(2j*np.pi*((D*(L//d))%L)/L)
        Q=signs@z
        ok=(abs(Q.imag)<1e-7)&(abs(Q.real-np.round(Q.real))<1e-7)
        # must hold at all primitive d-th roots: integer value at one primitive root => same at all (Galois)
        out[d]=np.where(ok,-np.round(Q.real),np.nan)
    return out
random.seed(5); t0=time.time(); n=0; nx=0; bad=0
while time.time()-t0<70:
    L=random.choice([15,45,75,105,135,225,315,525,63,21,35*9])
    a=0; Lp=L
    while Lp%3==0: Lp//=3; a+=1
    r0=random.randint(0,7)
    b1=random.choice([x for x in range(L) if x%3==1]); 
    if random.random()<0.7:
        b2=random.choice([x for x in range(L) if x%3==2 and (x-b1)%random.choice([e for e in range(1,Lp+1) if Lp%e==0])==0])
    else: b2=random.choice([x for x in range(L) if x%3==2])
    D0=[3*random.randrange(L//3) if random.random()<.5 else (3*random.choice([1,2,5,7,10,14,15,25,35])*random.randrange(1,5))%L for _ in range(r0)]
    D=D0+[b1,b2]; r=len(D)
    S=np.array(list(itertools.product([1,-1],repeat=r)))
    V=vals(D,L,S)
    Vo=vals([x%Lp for x in D],Lp,S)
    L2=gcd(Lp,(b1-b2)%L)
    Ss=S[:,:r-1].copy(); Ss[:,r-2]*=-1
    Vs=vals([x%L2 for x in D0+[b1]],L2,Ss)
    eq=(S[:,r-2]==S[:,r-1])
    for i in range(len(S)):
        A={v for d in V for v in [V[d][i]] if not np.isnan(v)}
        B={v for d in Vo for v in [Vo[d][i]] if not np.isnan(v)}
        if eq[i]: B|={v for d in Vs for v in [Vs[d][i]] if not np.isnan(v)}
        if A!=B: bad+=1; print('T FAIL',L,D,S[i]); break
    for d in V:
        if d%9==0 and not np.isnan(V[d]).all(): bad+=1; print('9|d FAIL',L,D,d)
    for e in Vs:
        if e>1:
            x=Vo[e][~np.isnan(Vo[e])]; y=Vs[e][~np.isnan(Vs[e])]
            if len(x) and len(y):
                nx+=1
                if b1%e!=0 or (x[0]-r-(y[0]-(r-1)))%2!=0: bad+=1; print('X FAIL',L,D,e)
    n+=1
print('decorations',n,'X pairs',nx,'failures',bad)
