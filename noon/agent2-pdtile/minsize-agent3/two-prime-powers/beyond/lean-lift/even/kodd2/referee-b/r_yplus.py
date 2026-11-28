# Referee: Lemma Y+ on Z_pq by exact counts (rb.py), and Corollary Y+ with exactly two cells on Z_(p^2 q).
# usage: r_yplus.py grid p q seed seconds   |   r_yplus.py k2 p q seed seconds
import sys, random, time, math
from fractions import Fraction as Fr
from rb import new_count, cells
mode,p,q,seed,secs=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])
rng=random.Random(seed)
f=Fr(1,2**(p-2))*Fr(1,2**(q-2)); g=p*q
ip=pow(q,-1,p); iq=pow(p,-1,q)
def pl(x,y): return (x%p*q*ip+y%q*p*iq)%g
MAXR=34
def mult(kind):
    if kind=='one': return 1
    if kind=='two': return 2
    if kind=='mixed': return rng.choice([1,1,1,2,2,3])
    return rng.choice([1,2])
def structure(force_zero_free=False):
    """a multiset of places of Z_p x Z_q with a graph of empty places of a chosen shape; returns (list of places, name)"""
    name=rng.choice(['II','II','I','b12','b21','b11c','b11r','rand','IIx','two'])
    rows=list(range(p)); cols=list(range(q)); rng.shuffle(rows); rng.shuffle(cols)
    if name in('II','IIx'): blocks=[([rows[0]],[]),([],[cols[0]]),(rows[1:],cols[1:])]
    elif name=='I': blocks=[([rows[0]],[cols[0]]),(rows[1:],cols[1:])]
    elif name=='b12': blocks=[([rows[0]],cols[:2]),(rows[1:],cols[2:])]
    elif name=='b21': blocks=[(rows[:2],[cols[0]]),(rows[2:],cols[1:])]
    elif name=='b11c': blocks=[([rows[0]],[cols[0]]),([],[cols[1]]),(rows[1:],cols[2:])]
    elif name=='b11r': blocks=[([rows[0]],[cols[0]]),([rows[1]],[]),(rows[2:],cols[1:])]
    elif name=='two':
        i=rng.randint(1,2); j=rng.randint(1,3); blocks=[(rows[:i],cols[:j]),(rows[i:],cols[j:])]
    else:
        blocks=None
    if blocks is None:
        k=rng.randint(p+q-4,MAXR-2)
        return [pl(rng.randrange(p),rng.randrange(q)) for _ in range(k)],name
    comp_r={}; comp_c={}
    for i,(rs,cs) in enumerate(blocks):
        for s in rs: comp_r[s]=i
        for t in cs: comp_c[t]=i
    mk=rng.choice(['one','one','one','mixed','rowtwo','coltwo','any'])
    rowm={s:rng.choice([1,2]) for s in range(p)}; colm={t:rng.choice([1,2]) for t in range(q)}
    out=[]
    for s in range(p):
        for t in range(q):
            if comp_r[s]!=comp_c[t]:
                if (s,t)==(0,0) and not force_zero_free:
                    n=rng.choice([0,0,1,2])
                elif mk=='rowtwo': n=2 if len(blocks[comp_r[s]][0])==1 else 1
                elif mk=='coltwo': n=2 if len(blocks[comp_c[t]][1])==1 else 1
                else: n=mult(mk)
                out+=[pl(s,t)]*n
            elif name=='IIx' and rng.random()<0.08:
                out+=[pl(s,t)]*rng.choice([1,2])
    return out,name+'/'+mk
t0=time.time(); n=0; fails=0; kinds={}; pos=0; posoth=0; mx=Fr(0); mxo=Fr(0); arg=None; maxr=0
bound=Fr(1,2**(min(p,q)-2))
if mode=='grid':
    while time.time()-t0<secs:
        D,name=structure()
        r=len(D)
        if r>MAXR or r<2: continue
        n+=1; kinds[name.split('/')[0]]=kinds.get(name.split('/')[0],0)+1; maxr=max(maxr,r)
        Nex,Nnew,par=new_count(D,g)
        sh=Fr(Nnew,2**r)
        if sh>0: pos+=1
        if sh>f: fails+=1; print("FAIL C2",D,sh/f)
        mx=max(mx,sh/f)
        if par!=r%2 and sh>0:
            posoth+=1
            if sh/f>bound: fails+=1; print("FAIL Y+",D,sh/f)
            if sh/f>mxo: mxo=sh/f; arg=(sorted(D),name)
    print("Z_%d (p, q = %d, %d), seed %d: %d decorations by kind %s, at most %d elements; new value possible in %d, of the other parity in %d; largest P(new) = %s f_p f_q; largest P(new, other parity) = %s f_p f_q (bound of Lemma Y+: %s); FAILURES %d"%(g,p,q,seed,n,dict(sorted(kinds.items())),maxr,pos,posoth,mx,mxo,bound,fails))
    print("  largest at",arg)
else:
    d=p*p*q; cases={}
    while time.time()-t0<secs:
        # zero cell: p * (places); other cell: c + p * (places)
        zk=rng.choice(['point','struct','struct','pline','qline','cross'])
        ok=rng.choice(['point','struct','pline','qline','cross','struct'])
        def part(kind,zero):
            if kind=='point': return [pl(0,0) if zero else pl(rng.randrange(p),rng.randrange(q))]*rng.choice([1,2,2,3,4]) if not zero else [0]*rng.choice([0,1,2])
            if kind=='struct': return structure(force_zero_free=not zero)[0]
            m=rng.choice(['one','two','mixed'])
            if kind=='pline':
                y0=0 if zero else rng.randrange(q); return [pl(x,y0) for x in range(p) for _ in range(mult(m)) if not (zero and x==0)]
            if kind=='qline':
                x0=0 if zero else rng.randrange(p); return [pl(x0,y) for y in range(q) for _ in range(mult(m)) if not (zero and y==0)]
            x0=0 if zero else rng.randrange(p); y0=0 if zero else rng.randrange(q)
            m2=rng.choice(['one','two'])
            out=[pl(x0,y) for y in range(q) if y!=y0 for _ in range(mult(m))]+[pl(x,y0) for x in range(p) if x!=x0 for _ in range(mult(m2))]
            if not zero: out+=[pl(x0,y0)]*rng.choice([1,2,3])
            return out
        Z=part(zk,True); O=part(ok,False)
        c=rng.randrange(1,p)
        D=[(p*y)%d for y in Z]+[(c+p*y)%d for y in O]
        r=len(D)
        if r>MAXR or r<2 or not O: continue
        if cells(D,d)!=2: continue
        n+=1; maxr=max(maxr,r)
        Nex,Nnew,par=new_count(D,d)
        sh=Fr(Nnew,2**r)
        if sh>0: pos+=1
        if sh>f/2: fails+=1; print("FAIL C",D,sh/f)
        mx=max(mx,sh/f)
        if par!=r%2 and sh>0:
            posoth+=1; cases[(zk,ok)]=cases.get((zk,ok),0)+1
            if sh>f/4: fails+=1; print("FAIL Y+ k=2",D,sh/f)
            if sh/f>mxo: mxo=sh/f; arg=(D,zk,ok)
    print("Z_%d, d = %d = %d^2 * %d, exactly two cells, seed %d: %d decorations of at most %d elements; new value possible in %d, of the other parity in %d; largest P(new) = %s f_p f_q (Lemma C: 1/2); largest P(new, other parity) = %s f_p f_q (bound 1/4); FAILURES %d"%(d,d,p,q,seed,n,maxr,pos,posoth,mx,mxo,fails))
    print("  positive other-parity cases by (zero cell, other cell):",dict(sorted(cases.items())))
    print("  largest at",arg)
