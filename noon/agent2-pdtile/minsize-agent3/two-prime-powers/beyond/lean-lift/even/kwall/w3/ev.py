"""Evaluator written here from the definitions (role W3): Q_eps(zeta_d) as the remainder of sum eps_b X^b modulo
Phi_d, exact integers, all 2^r signings at once (numpy int64, one thread)."""
import numpy as np
from fractions import Fraction as Fr
def divisors(L): return [d for d in range(1,L+1) if L%d==0]
def primes_of(d):
    ps=[];p=2;x=d
    while p*p<=x:
        if x%p==0:
            ps.append(p)
            while x%p==0: x//=p
        p+=1
    if x>1: ps.append(x)
    return ps
def polydiv_exact(a,b):
    a=list(a);q=[0]*(len(a)-len(b)+1)
    for i in range(len(q)-1,-1,-1):
        q[i]=a[i+len(b)-1]//b[-1]
        for j,bj in enumerate(b): a[i+j]-=q[i]*bj
    assert not any(a); return q
_phi={}
def cyclo(d):
    if d in _phi: return _phi[d]
    a=[-1]+[0]*(d-1)+[1]
    for e in divisors(d):
        if e<d: a=polydiv_exact(a,cyclo(e))
    _phi[d]=a; return a
_tab={}
def powtab(L,d):
    """rows: X^b mod Phi_d for b = 0..L-1 (integer vectors of length phi(d))"""
    if (L,d) in _tab: return _tab[(L,d)]
    ph=cyclo(d); n=len(ph)-1
    T=np.zeros((L,n),dtype=np.int64); cur=np.zeros(n,dtype=np.int64); cur[0]=1 if n>0 else 0
    low=np.array(ph[:-1],dtype=np.int64)
    for b in range(L):
        T[b]=cur; top=cur[-1]; cur=np.roll(cur,1); cur[0]=0; cur=cur-top*low
    _tab[(L,d)]=T; return T
def signings(r):
    idx=np.arange(1<<r,dtype=np.int64)[:,None]
    return (1-2*((idx>>np.arange(r))&1)).astype(np.int64)      # 2^r x r, entries +-1
def Qat(S,cols,elems,L,d):
    """matrix 2^r x phi(d): sum over the listed elements (columns cols of S) of eps_b X^b mod Phi_d"""
    if len(elems)==0: return np.zeros((S.shape[0],len(cyclo(d))-1),dtype=np.int64)
    return S[:,cols]@powtab(L,d)[np.array(elems)%L]
def values(S,cols,elems,L):
    """for each divisor d of L: (exists mask, value array) of the multiset 'elems' with signs S[:,cols]"""
    out={}
    for d in divisors(L):
        Q=Qat(S,cols,elems,L,d)
        ex=~np.any(Q[:,1:]!=0,axis=1); out[d]=(ex,-Q[:,0])
    return out
BIG=10**6
def count_distinct(vals,ds,parity,extra_mask=None):
    """per signing: number of distinct values v == parity (mod 2) among the v_d, d in ds (extra_mask[d] restricts)"""
    cols=[]
    for d in ds:
        ex,v=vals[d]; ok=ex&((v-parity)%2==0)
        if extra_mask is not None: ok=ok&extra_mask[d]
        cols.append(np.where(ok,v,BIG))
    if not cols: return np.zeros(len(next(iter(vals.values()))[0]),dtype=np.int64)
    M=np.sort(np.stack(cols,axis=1),axis=1)
    first=(M[:,0]!=BIG).astype(np.int64)
    return first+np.sum((M[:,1:]!=M[:,:-1])&(M[:,1:]!=BIG),axis=1)
def new_at(vals,d):
    ex,v=vals[d]; ok=ex.copy()
    for p in primes_of(d):
        e2,v2=vals[d//p]; ok&=~(e2&(v2==v))
    return ok
if __name__=='__main__':
    # self-test on values quoted in the texts
    def K(D,L):
        r=len(D);S=signings(r);vals=values(S,list(range(r)),D,L)
        c=count_distinct(vals,divisors(L),r%2); return Fr(int(c.sum()),1<<r)
    print('fours on Z_3 {1,1,1,1,2,2,2,2}:',K([1,1,1,1,2,2,2,2],3),'(145/128)')
    print('{1,1,2,2,3,3,6,6} on Z_9:',K([1,1,2,2,3,3,6,6],9),'(37/32)')
    print('{3,5,6,9,10,12} on Z_15:',K([3,5,6,9,10,12],15),'(17/16)')
    print('ten single elements on Z_35:',K([7,14,21,28,5,10,15,20,25,30],35),'(257/256)')
    print('pairs at 1,2 over 3*{3,5,6,9,10,12} on Z_45:',K([1,1,2,2,9,15,18,27,30,36],45),'(73/64)')
