# exact counts of bad signings on Z_15 (five and seven elements) and Z_21 (seven elements), multisets containing 0
import itertools, numpy as np
def polydiv(a,b):  # integer polynomials, low degree first, b monic; returns quotient, remainder
    a=a[:]; q=[0]*(max(len(a)-len(b)+1,1))
    for i in range(len(a)-len(b),-1,-1):
        c=a[i+len(b)-1]; q[i]=c
        if c:
            for j,bj in enumerate(b): a[i+j]-=c*bj
    return q,a[:len(b)-1]
def cyclo(n):
    out={}
    for d in range(1,n+1):
        if n%d: continue
        p=[-1]+[0]*(d-1)+[1]
        for e in out:
            if d%e==0: p,r=polydiv(p,out[e]); assert not any(r)
        out[d]=p
    return out
def redmat(n):
    mats=[]
    for d,phi in cyclo(n).items():
        k=len(phi)-1; M=np.zeros((n,k),dtype=np.int64)
        for b in range(n):
            _,r=polydiv([0]*b+[1],phi) if b>=k else (None,[0]*b+[1]+[0]*(k-b-1))
            M[b,:]=r
        mats.append(M)
    return mats
def badcount_batch(n,m,multisets,mats,S):
    H=np.zeros((len(multisets),m,n),dtype=np.int64)
    idx=np.array(multisets)
    H[np.arange(len(multisets))[:,None],np.arange(m)[None,:],idx]=1
    V=np.einsum('sm,kmn->ksn',S,H)
    bad=np.zeros(V.shape[:2],dtype=bool)
    for M in mats: bad|=~((V@M)!=0).any(axis=2)
    return bad.sum(axis=1)
def run(n,m):
    mats=redmat(n); S=np.array(list(itertools.product([1,-1],repeat=m)),dtype=np.int64)
    best=-1; arg=None; cnt=0; batch=[]
    def flush():
        nonlocal best,arg,batch
        if not batch: return
        c=badcount_batch(n,m,batch,mats,S); i=int(c.argmax())
        if c[i]>best: best=int(c[i]); arg=batch[i]
        batch=[]
    for rest in itertools.combinations_with_replacement(range(n),m-1):
        batch.append((0,)+rest); cnt+=1
        if len(batch)==2000: flush()
    flush(); return cnt,best,arg
mats=redmat(15); S=np.array(list(itertools.product([1,-1],repeat=5)),dtype=np.int64)
print('{0,6,12,13,14} on Z_15: bad signings',int(badcount_batch(15,5,[(0,6,12,13,14)],mats,S)[0]),'of 32')
for n,m in [(15,5),(15,7),(21,7)]:
    cnt,best,arg=run(n,m); print(f'Z_{n}, {m} elements: multisets containing 0: {cnt}; most bad signings: {best} at {arg}')
