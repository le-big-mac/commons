# Referee's library: values of a decoration at a divisor, from the definition, exact.
# v_d exists for a signing eps iff sum_b eps_b X^b = -v (mod Phi_d) for an integer v.
# Counts over ALL 2^r signings, either by plain listing (brute) or by meeting two halves of the signs (mitm);
# both count the same set.  Nothing is imported from the author's folder.
import numpy as np, math, itertools
from fractions import Fraction as Fr
from functools import lru_cache

def factor(n):
    out={}; p=2
    while p*p<=n:
        while n%p==0: out[p]=out.get(p,0)+1; n//=p
        p+=1
    if n>1: out[n]=out.get(n,0)+1
    return out

@lru_cache(None)
def cyclo(n):
    # Phi_n as a tuple of ints, low degree first: divide X^n - 1 by Phi_d, d | n, d < n
    num=[0]*(n+1); num[0]=-1; num[n]=1
    for d in range(1,n):
        if n%d==0:
            den=cyclo(d); q=[0]*(len(num)-len(den)+1); rem=num[:]
            for i in range(len(q)-1,-1,-1):
                c=rem[i+len(den)-1]; q[i]=c
                if c:
                    for j,x in enumerate(den): rem[i+j]-=c*x
            assert not any(rem); num=q
    return tuple(num)

@lru_cache(None)
def table(d):
    # T[b] = coefficients of X^b mod Phi_d (b = 0..d-1), int64 array d x phi(d)
    ph=cyclo(d); m=len(ph)-1
    T=np.zeros((d,m),dtype=np.int64); v=np.zeros(m,dtype=np.int64); v[0]=1 if m>0 else 0
    low=np.array(ph[:m],dtype=np.int64)
    for b in range(d):
        T[b]=v
        top=v[m-1]; v=np.roll(v,1); v[0]=0
        if top: v-=top*low
    return T

def row_basis(rows,r):
    basis=[]; chosen=[]
    seen=set()
    for row in rows:
        row=tuple(int(x) for x in row)
        if not any(row): continue
        # normalise sign for dedupe
        f=next(x for x in row if x)
        key=row if f>0 else tuple(-x for x in row)
        if key in seen: continue
        seen.add(key)
        v=list(key)
        for pc,bv in basis:
            if v[pc]:
                a,b=bv[pc],v[pc]
                v=[a*x-b*y for x,y in zip(v,bv)]
        g=0
        for x in v: g=math.gcd(g,x)
        if g==0: continue
        v=[x//g for x in v]
        pc=next(i for i,x in enumerate(v) if x)
        basis.append((pc,v)); chosen.append(key)
        if len(basis)==r: break
    return chosen

_signs={}
def signs(h):
    if h not in _signs:
        a=np.arange(1<<h,dtype=np.int64)[:,None]
        _signs[h]=(((a>>np.arange(h))&1)*2-1).astype(np.int16)
    return _signs[h]

def count_zero(M,r):
    # number of eps in {+1,-1}^r with M eps = 0 ; M is a list/array of integer rows of length r
    R=row_basis(M,r)
    if len(R)==0: return 1<<r
    if len(R)>=r: return 0
    R=np.array(R,dtype=np.int16)
    h=r//2
    VA=signs(h)@R[:,:h].T
    VB=-(signs(r-h)@R[:,h:].T)
    def kv(a):
        a=np.ascontiguousarray(a.astype(np.int16))
        return a.view(np.dtype((np.void,a.dtype.itemsize*a.shape[1]))).ravel()
    ua,ca=np.unique(kv(VA),return_counts=True)
    ub,cb=np.unique(kv(VB),return_counts=True)
    com,ia,ib=np.intersect1d(ua,ub,assume_unique=True,return_indices=True)
    return int(sum(int(x)*int(y) for x,y in zip(ca[ia],cb[ib])))

def rows_for(D,d):
    T=table(d); A=T[[b%d for b in D]]       # r x phi(d)
    return A[:,1:].T, A[:,0]                # rows that must vanish; coefficient of X^0 (v = - c0 . eps)

def new_count(D,d):
    """(N_exist, N_new, parity of the value at d) for the multiset D (residues modulo a multiple of d); counts over all signings.
    new: v_d exists and differs from v_(d/p) for every prime p | d (a missing v_(d/p) counts as different)."""
    r=len(D)
    if r==0: return (1,0,0)
    M,c0=rows_for(D,d); M=[tuple(x) for x in M]
    par=int(c0.sum())%2
    Nex=count_zero(M,r)
    if Nex==0: return (0,0,par)
    ps=sorted(factor(d))
    ext={}
    for p in ps:
        Mp,c0p=rows_for(D,d//p)
        ext[p]=[tuple(x) for x in Mp]+[tuple(c0-c0p)]
    Nnew=Nex
    for k in range(1,len(ps)+1):
        for S in itertools.combinations(ps,k):
            MM=M[:]
            for p in S: MM+=ext[p]
            Nnew+=(-1)**k*count_zero(MM,r)
    return (Nex,Nnew,par)

def brute_new(D,d):
    r=len(D); S=signs(r).astype(np.int64)
    def vals(dd):
        T=table(dd); A=T[[b%dd for b in D]]
        V=S@A
        ok=~np.any(V[:,1:]!=0,axis=1) if A.shape[1]>1 else np.ones(len(S),bool)
        return ok,-V[:,0]
    ok,v=vals(d); new=ok.copy()
    for p in factor(d):
        okp,vp=vals(d//p)
        new&=~(okp&(vp==v))
    par=None
    if ok.any():
        ps=set(int(x)%2 for x in v[ok]); assert len(ps)==1; par=ps.pop()
    return int(ok.sum()),int(new.sum()),par

def cells(D,d):
    g=1
    for p in factor(d): g*=p
    d0=d//g
    return len(set([0]+[b%d0 for b in D]))

if __name__=="__main__":
    import random
    rng=random.Random(5)
    # known values: {1,2,3,7,9,11} on Z_15: new value of the other parity at 15 with share 1/32
    D=[1,2,3,7,9,11]; print("Z_15",new_count(D,15),brute_new(D,15))
    D=[0,3,5,7,8,12,13,14,18,19,21,23,26]; print("Z_35 thirteen",new_count(D,35),brute_new(D,35), "2^13/2048 =",2**13//2048)
    bad=0; n=0; pos=0
    for L in (15,21,35,45,75,175,245,105,225):
        ds=[d for d in range(2,L+1) if L%d==0]
        for _ in range(60):
            r=rng.randint(1,13)
            kind=rng.random()
            if kind<0.4: D=[rng.randrange(L) for _ in range(r)]
            elif kind<0.7:
                few=[rng.randrange(L) for _ in range(4)]; D=[rng.choice(few) for _ in range(r)]
            else:
                p=rng.choice(sorted(factor(L))); D=[(L//p)*rng.randrange(1,p) for _ in range(r//2)]+[rng.randrange(L) for _ in range(r-r//2)]
            for d in ds:
                a=new_count(D,d); b=brute_new(D,d); n+=1
                if a[0]!=b[0] or a[1]!=b[1] or (b[2] is not None and a[2]!=b[2]): bad+=1; print("DIFF",L,D,d,a,b)
                if b[1]: pos+=1
    print("mitm against plain listing: %d pairs (decoration, divisor), new value possible in %d, differences %d"%(n,pos,bad))
