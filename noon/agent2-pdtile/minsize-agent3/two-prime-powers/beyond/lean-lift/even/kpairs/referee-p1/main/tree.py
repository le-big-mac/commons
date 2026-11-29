# Referee's test of Lemma X and Lemma Y.
# (1) brute(): from the definition, all signings, Q(zeta_i) by complex floats.
# (2) dist(): the joint law of (sigma, set of flat levels) by the recursion over the classes modulo p
#     (flat at level 1 iff the p class sums are equal; at level i>=2 iff every class, divided, is flat at level i-1),
#     checked against (1) on small multisets before it is used on large ones.
import sys, random, cmath
from math import comb
from fractions import Fraction as Fr
def brute(p,b,elems):
    n=len(elems)
    roots=[[cmath.exp(2j*cmath.pi*e/(p**i)) for e in elems] for i in range(1,b+1)]
    res={}
    for bits in range(2**n):
        signs=[1 if bits>>k&1 else -1 for k in range(n)]
        sig=sum(signs); mask=0
        for i in range(b):
            q=sum(s*r for s,r in zip(signs,roots[i]))
            if abs(q)<1e-9: mask|=1<<i
        res[(sig,mask)]=res.get((sig,mask),0)+1
    return res
NONE=10**6
def dist(p,b,mult):
    n=sum(mult.values())
    if b==0:
        return {(2*k-n,0):comb(n,k) for k in range(n+1)}
    if n==0:
        return {(0,(1<<b)-1):1}
    classes=[{} for _ in range(p)]
    for x,m in mult.items():
        if m: classes[x%p][x//p]=classes[x%p].get(x//p,0)+m
    full=(1<<(b-1))-1
    state=None
    for j in range(p):
        dj=dist(p,b-1,classes[j])
        if state is None:
            state={}
            for (s,m),c in dj.items():
                k=(s,s,m); state[k]=state.get(k,0)+c
        else:
            new={}
            for (eq,tot,mk),c in state.items():
                for (s,m),c2 in dj.items():
                    k=(eq if eq==s else NONE, tot+s, mk&m)
                    new[k]=new.get(k,0)+c*c2
            state=new
    out={}
    for (eq,tot,mk),c in state.items():
        k=(tot,(mk<<1)|(1 if eq!=NONE else 0))
        out[k]=out.get(k,0)+c
    return out
def quantities(d,n,b):
    tot=2**n
    X=Fr(sum(c for (s,m),c in d.items() if s!=0 and m!=0),tot)
    z=Fr(sum(c for (s,m),c in d.items() if s==0 and m!=0),tot)
    Y=sum(Fr(sum(c for (s,m),c in d.items() if m>>i&1),tot) for i in range(b))
    return X,z,Y
def p0(n): return Fr(comb(n,n//2),2**n) if n%2==0 else Fr(0)
# generators of multisets on Z_(p^b): dict residue -> multiplicity
def gen(rng,p,b,n,style):
    if n==0: return {}
    if b==0: return {0:n}
    kinds=['one','full','two','rand','fullpairs','fullfours','fullodd','few']
    k=rng.choice(kinds) if style=='mix' else style
    if k=='one' or (k in('full','fullpairs','fullfours','fullodd') and n<p):
        parts=[0]*p; parts[rng.randrange(p)]=n
    elif k=='full':
        parts=[1]*p; rest=n-p
        for _ in range(rest):
            parts[rng.randrange(p)]+=1
        if rng.random()<0.6:   # equalise parities where possible
            base=n//p; parts=[base]*p; 
            for i in range(n-base*p): parts[i]+=1
            rng.shuffle(parts)
    elif k=='fullpairs':
        parts=[2]*p if n>=2*p else [1]*p
        rest=n-sum(parts)
        while rest>=2:
            parts[rng.randrange(p)]+=2; rest-=2
        if rest: parts[rng.randrange(p)]+=rest
    elif k=='fullfours':
        parts=[4]*p if n>=4*p else ([2]*p if n>=2*p else [1]*p)
        rest=n-sum(parts)
        while rest>=2:
            parts[rng.randrange(p)]+=2; rest-=2
        if rest: parts[rng.randrange(p)]+=rest
    elif k=='fullodd':
        parts=[1]*p; rest=n-p
        while rest>=2:
            parts[rng.randrange(p)]+=2; rest-=2
        if rest: parts[rng.randrange(p)]+=rest
    elif k=='two':
        a_=rng.randrange(1,n) if n>1 else n
        parts=[0]*p; i,j=rng.sample(range(p),2); parts[i]=a_; parts[j]=n-a_
    elif k=='few':
        parts=[0]*p; cls=rng.sample(range(p),rng.randrange(2,p))
        for _ in range(n): parts[rng.choice(cls)]+=1
    else:
        parts=[0]*p
        for _ in range(n): parts[rng.randrange(p)]+=1
    out={}
    for j in range(p):
        sub=gen(rng,p,b-1,parts[j],'mix' if style=='mix' or rng.random()<0.7 else style)
        for x,m in sub.items(): out[j+p*x]=out.get(j+p*x,0)+m
    return out
def main():
    mode=sys.argv[1]
    if mode=='validate':
        seed=int(sys.argv[2]); rng=random.Random(seed); cnt=0; bad=0; pos=0
        for (p,b,nmax,N) in ((3,1,10,40),(3,2,11,80),(3,3,11,80),(5,1,11,40),(5,2,12,120),(5,3,12,120),(7,1,12,30),(7,2,12,60)):
            for _ in range(N):
                n=rng.randrange(1,nmax+1); mult=gen(rng,p,b,n,'mix')
                elems=[x for x,m in mult.items() for _ in range(m)]
                d1=brute(p,b,elems); d2=dist(p,b,mult); cnt+=1
                if d1!=d2: bad+=1; print('DIFFERENCE',p,b,mult)
                if any(m for (s,m) in d1): pos+=1
        print('validate: multisets',cnt,'with a flat level for some signing',pos,'differences',bad)
        return
    p=int(sys.argv[2]); b=int(sys.argv[3]); nlo=int(sys.argv[4]); nhi=int(sys.argv[5]); N=int(sys.argv[6]); seed=int(sys.argv[7])
    rng=random.Random(seed)
    xo=Fr(1,2**(p-1)); xe=Fr(1,4**(p-1)); lam=Fr(1,2**(p-1)-1)
    seen=set(); stats={'n':0,'odd':0,'even':0,'Xpos_odd':0,'Xpos_even':0,'fail_a':0,'fail_b':0,'fail_c':0,'fail_z':0,'fail_Y':0,'even_ge_2p':0}
    best={'Xodd':(Fr(0),None),'Xeven':(Fr(0),None),'Y':(Fr(0),None)}
    styles=['mix','full','fullpairs','fullfours','fullodd','two','few','rand']
    for it in range(N):
        n=rng.randrange(nlo,nhi+1); st=styles[it%len(styles)]
        mult=gen(rng,p,b,n,st); key=tuple(sorted(mult.items()))
        if key in seen: continue
        seen.add(key)
        d=dist(p,b,mult); X,z,Y=quantities(d,n,b)
        stats['n']+=1
        if z>p0(n): stats['fail_z']+=1; print('FAIL z',mult)
        if (n<p or (n%2==0 and n<2*p)) and X!=0: stats['fail_a']+=1; print('FAIL (a)',mult,X)
        if n%2:
            stats['odd']+=1
            if X>0: stats['Xpos_odd']+=1
            if p>=5 and X>xo: stats['fail_b']+=1; print('FAIL (b)',mult,X)
            if p>=5 and Y>lam: stats['fail_Y']+=1; print('FAIL Y',mult,Y)
            if X>best['Xodd'][0]: best['Xodd']=(X,key)
            if Y>best['Y'][0]: best['Y']=(Y,key)
        else:
            stats['even']+=1
            if n>=2*p: stats['even_ge_2p']+=1
            if X>0: stats['Xpos_even']+=1
            if p>=5 and X>xe: stats['fail_c']+=1; print('FAIL (c)',mult,X)
            if X>best['Xeven'][0]: best['Xeven']=(X,key)
    print('p',p,'depth',b,'sizes',nlo,'to',nhi,'seed',seed,stats)
    for k,(v,key) in best.items(): print('  largest',k,v,float(v),'bound',{'Xodd':xo,'Xeven':xe,'Y':lam}[k],'at',key)
main()
