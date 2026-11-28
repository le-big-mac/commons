# Reader's check: the author's test before fixing (tests-before-fixing/test_pieces.py and test_pieces_all_n.py) run again
# with the same seeds, the same order of calls to `random`, and one thing more counted: for which primes p, which
# levels i and which m the cases of C1 (pieces) occur, and the parity of n in the cases of D1 (one divisor).
# usage: primes_in_pretest.py SEED TRIALS odd|all
import sys, random
from math import comb
from collections import Counter
def cyclo(n, _c={}):
    if n in _c: return _c[n]
    num=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            den=cyclo(d)
            q=[0]*(len(num)-len(den)+1); r=num[:]
            for k in range(len(q)-1,-1,-1):
                q[k]=r[k+len(den)-1]//den[-1]
                for j,c in enumerate(den): r[k+j]-=q[k]*c
            num=q
    _c[n]=num; return num
def bad_at(e,signs,d):
    poly=[0]*d
    for x,s in zip(e,signs): poly[x%d]+=s
    den=cyclo(d); r=poly[:]
    for k in range(len(r)-len(den),-1,-1):
        q=r[k+len(den)-1]
        if q:
            for j,c in enumerate(den): r[k+j]-=q*c
    return not any(r)
def primes_of(n):
    ps=[];q=2
    while n>1:
        if n%q==0:
            ps.append(q)
            while n%q==0:n//=q
        q+=1
    return ps
def vp(n,p):
    v=0
    while n%p==0:n//=p;v+=1
    return v
def live(e,p,i):
    cl={x%p**i for x in e}
    return any(all(c+t*p**(i-1) in cl for t in range(p)) for c in range(p**(i-1)))
def rank(e,p,i): return sum(1 for j in range(1,i+1) if live(e,p,j))
def cells(e,p,j): return len({x%p**j for x in e})
def mu(t): return max(((p-1)*vp(t,p) for p in primes_of(t)),default=0)
def flat(e,d):
    r=1
    for p in primes_of(d): r*=p**rank(e,p,vp(d,p))
    return r
def count_bad(e,d):
    m=len(e); c=0
    for bits in range(1<<m):
        signs=[1 if bits>>k&1 else -1 for k in range(m)]
        if bad_at(e,signs,d): c+=1
    return c
random.seed(int(sys.argv[1])); trials=int(sys.argv[2]); mode=sys.argv[3]
nC=nD=0; byp=Counter(); byi=Counter(); eqC=0; mmax=0; Dpar=Counter(); notdiv=0
for _ in range(trials):
    n=random.choice([9,15,21,27,45,63,75,105,135,225,6,12,18,30,36,90])
    m=random.randint(1,10)
    kind=random.random()
    if kind<0.5: e=[random.randrange(n) for _ in range(m)]
    elif kind<0.8:
        base=[random.randrange(n) for _ in range(random.randint(1,4))]
        e=[random.choice(base) for _ in range(m)]
    else: e=[random.randrange(3*n) for _ in range(m)]
    for d in [x for x in range(2,2*n+1) if n%x==0 or random.random()<0.02]:
        for p in primes_of(d):
            i=vp(d,p); M=d//p**i
            if not live(e,p,i): continue
            N=cells(e,p,i-1)+p-1
            b=count_bad(e,d); nC+=1; byp[p]+=1; byi[i]+=1; mmax=max(mmax,m); notdiv+= (n%d!=0)
            s=-(-m//N)
            lhs=b*2**(N-2); rhs=comb(s,s//2)*2**(m-s)
            if b: eqC+= (lhs==rhs)
            if lhs>rhs: print("C1 FAILS"); sys.exit(1)
    if n%2==1 or mode=="all":
        for d in range(2,n+1):
            if n%d: continue
            if not all(live(e,p,vp(d,p)) for p in primes_of(d)): continue
            mm=mu(flat(e,d)); b=count_bad(e,d); nD+=1; Dpar[n%2]+=1
            if b*b*m*4**(mm-1)>(mm+1)*4**m: print("D1 FAILS"); sys.exit(1)
print("seed",sys.argv[1],"trials",trials,mode,"C1 cases",nC,"by p",sorted(byp.items()),"by i",sorted(byi.items()),
      "largest m",mmax,"d not dividing n",notdiv,"equalities",eqC,"| D1 cases",nD,"n odd / even",Dpar[1],Dpar[0])
