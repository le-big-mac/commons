# Referee: the graph of the empty places, directly on occupancy patterns of the p x q grid (not on block families):
# components by union-find; checks the identity |O| - m + 1 = (p+q-4) + (1-tau) + iota + delta of (Y3) and
# "delta = 0 only for the structures (I), (II); otherwise delta >= min(p,q) - 2", for patterns with at least two components
# containing rows and two containing columns.
import random, sys, time
def analyse(p,q,occ):
    # occ: set of places (s,t) != (0,0) that hold elements.  vertices: rows 0..p-1, columns p..p+q-1
    par=list(range(p+q))
    def find(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for s in range(p):
        for t in range(q):
            if (s,t)!=(0,0) and (s,t) not in occ:
                a,b=find(s),find(p+t)
                if a!=b: par[a]=b
    comp={}
    for v in range(p+q): comp.setdefault(find(v),[]).append(v)
    blocks=sorted((sum(1 for v in c if v<p),sum(1 for v in c if v>=p)) for c in comp.values())
    m=len(blocks)
    nrow=sum(1 for r,c in blocks if r); ncol=sum(1 for r,c in blocks if c)
    Phi=sum(r*c for r,c in blocks)+m
    delta=(p-1)*(q-1)+3-Phi
    tau=1 if find(0)!=find(p) else 0
    iota=sum(1 for (s,t) in occ if find(s)==find(p+t))
    return blocks,m,nrow,ncol,delta,tau,iota
rng=random.Random(int(sys.argv[1])); secs=float(sys.argv[2])
for (p,q) in ((5,7),(7,5),(5,11),(7,11)):
    t0=time.time(); n=0; bad=0; elig=0; hist={}; nI=nII=0
    while time.time()-t0<secs/4:
        kind=rng.random()
        occ=set()
        if kind<0.25:
            dens=rng.choice([0.1,0.2,0.3,0.5,0.7])
            occ={(s,t) for s in range(p) for t in range(q) if (s,t)!=(0,0) and rng.random()<dens}
        else:
            # start from a block structure and flip a few places
            rows=list(range(p)); cols=list(range(q)); rng.shuffle(rows); rng.shuffle(cols)
            k=rng.choice([2,2,3,3,4])
            cutr=sorted(rng.sample(range(0,p+1),k-1)); cutc=sorted(rng.sample(range(0,q+1),k-1))
            br=[rows[a:b] for a,b in zip([0]+cutr,cutr+[p])]; bc=[cols[a:b] for a,b in zip([0]+cutc,cutc+[q])]
            cr={s:i for i,b in enumerate(br) for s in b}; cc={t:i for i,b in enumerate(bc) for t in b}
            occ={(s,t) for s in range(p) for t in range(q) if (s,t)!=(0,0) and cr[s]!=cc[t]}
            for _ in range(rng.choice([0,0,0,1,1,2,3])):
                s,t=rng.randrange(p),rng.randrange(q)
                if (s,t)!=(0,0): occ^={(s,t)}
        blocks,m,nrow,ncol,delta,tau,iota=analyse(p,q,occ)
        n+=1
        if len(occ)-m+1!=(p+q-4)+(1-tau)+iota+delta: bad+=1; print("IDENTITY FAILS",p,q,sorted(occ))
        if nrow<2 or ncol<2: continue
        elig+=1
        isI=blocks==sorted([(1,1),(p-1,q-1)]); isII=blocks==sorted([(1,0),(0,1),(p-1,q-1)])
        nI+=isI; nII+=isII
        if (delta==0)!=(isI or isII): bad+=1; print("DELTA 0 FAILS",p,q,blocks)
        if not (isI or isII) and delta<min(p,q)-2: bad+=1; print("SMALL DELTA",p,q,blocks,delta)
        hist[delta]=hist.get(delta,0)+1
    print("p,q = %d,%d: %d occupancy patterns, %d with two components with rows and two with columns (structure (I): %d, (II): %d); least deficits met %s; failures %d"%(p,q,n,elig,nI,nII,sorted(hist)[:4],bad))
