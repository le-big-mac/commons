import numpy as np, itertools
from fractions import Fraction as Fr
def el(s,t): return next(x for x in range(35) if x%5==s and x%7==t)
def val(D,d,S):
    D=np.array(D); z=np.exp(2j*np.pi*D/d); Q=S@z
    ok=(abs(Q.imag)<1e-7)&(abs(Q.real-np.round(Q.real))<1e-7)
    return np.where(ok,-np.round(Q.real),np.nan)
def share(D):
    r=len(D); S=np.array(list(itertools.product([1,-1],repeat=r)))
    v35,v5,v7=val(D,35,S),val(D,5,S),val(D,7,S)
    ev=~np.isnan(v35)&~(v35==v5)&~(v35==v7)
    oth=ev&((v35-r)%2==1)
    return Fr(int(ev.sum()),2**r),Fr(int(oth.sum()),2**r)
A=[el(0,t) for t in range(1,7)]+[el(s,0) for s in range(1,5) for _ in (0,1)]
B=[el(0,t) for t in range(2,7)]+[el(0,1)]+[el(s,1) for s in range(1,5) for _ in (0,1)]
C=[el(1,t) for t in range(1,7)]+[el(1,0)]+[el(s,0) for s in range(2,5) for _ in (0,1)]
A2=[el(0,t) for t in range(1,7) for _ in (0,1)]+[el(s,0) for s in range(1,5)]
B2=[el(0,t) for t in range(2,7) for _ in (0,1)]+[el(0,1)]+[el(s,1) for s in range(1,5)]
for n,D in [('A',A),('B',B),('C',C),('A2',A2),('B2',B2)]:
    print(n,len(D),share(D),'bound 1/512; Y5 bounds 1/2048 (w even), 1/8192 (u even)')
