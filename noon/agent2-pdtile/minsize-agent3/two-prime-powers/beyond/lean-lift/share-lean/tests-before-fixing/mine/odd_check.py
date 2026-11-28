"""Is "sharing never helps" true for sets of distinct ODD numbers from 3 on that are not all primes?
Exact N(S) by listing all signings of the ground set (at most 16 elements), K_fam by the product law on states.
Random systems with much sharing.  Exact fractions."""
import sys, random, itertools
from fractions import Fraction as Fr
def kfam(V):
    V=list(V); tot=Fr(0)
    for st in itertools.product((0,1,-1), repeat=len(V)):
        w=Fr(1)
        for p,s in zip(V,st):
            f=Fr(4, 2**p)           # 2^-(p-2)
            w*= (1-f) if s==0 else f/2
        flat=[(p,s) for p,s in zip(V,st) if s]
        vals=set()
        for k in range(1,len(flat)+1,2):
            for T in itertools.combinations(flat,k):
                vals.add(sum(p*s for p,s in T))
        tot+=w*len(vals)
    return tot
def nsys(V, A, n):
    V=list(V); tot=0
    masks={p:sum(1<<x for x in A[p]) for p in V}
    comp={(p,q): masks[p]&masks[q]==0 for p in V for q in V}
    for eps in range(1<<n):
        flat=[]
        for p in V:
            m=masks[p]; b=eps&m
            if b==m: flat.append((p,1))
            elif b==0: flat.append((p,-1))
        vals=set()
        for k in range(1,len(flat)+1,2):
            for T in itertools.combinations(flat,k):
                if all(comp[(a[0],b[0])] for a,b in itertools.combinations(T,2)):
                    vals.add(sum(p*s for p,s in T))
        tot+=len(vals)
    return Fr(tot, 1<<n)
random.seed(int(sys.argv[2]))
V=[int(x) for x in sys.argv[1].split(',')]; trials=int(sys.argv[3]); cap=int(sys.argv[4])
K=kfam(V); bad=0; done=0; eq=0; best=None
while done<trials:
    n=random.randint(max(p-1 for p in V), cap)
    A={p:set(random.sample(range(n), p-1)) for p in V}
    used=sorted(set().union(*A.values())); ren={x:i for i,x in enumerate(used)}
    A={p:{ren[x] for x in A[p]} for p in V}; n=len(used)
    if all(not (A[p]&A[q]) for p,q in itertools.combinations(V,2)): continue
    N=nsys(V,A,n); done+=1
    if N>K: bad+=1; print('ABOVE THE FAMILY', V, A, N, K)
    if N==K: eq+=1
    if best is None or K-N<best: best=K-N
print(V, 'K_fam =', K, '; systems with a shared element:', done, '; above the family:', bad, '; equal:', eq, '; least K_fam - N:', best)
