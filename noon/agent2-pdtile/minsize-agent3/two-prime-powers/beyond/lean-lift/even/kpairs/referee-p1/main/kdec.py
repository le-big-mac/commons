# Referee's exact K_same, K_other of a decoration on Z_(p^a), from the definition:
#   signings grouped by the sum on each occupied residue (weight = product of binomials: exact),
#   v_(p^i) exists iff sum_x s_x X^x + v is divisible by Phi_(p^i)(X) = sum_t X^(t p^(i-1)).
# Checked against all signings with complex floats (brute()).
import sys, random, cmath, itertools
from math import comb, prod
from fractions import Fraction as Fr
import numpy as np
def brute(p,a,elems):
    r=len(elems); same=0; other=0
    roots=[[cmath.exp(2j*cmath.pi*e/(p**i)) for e in elems] for i in range(0,a+1)]
    for bits in range(2**r):
        signs=[1 if bits>>k&1 else -1 for k in range(r)]
        vals=set()
        for i in range(a+1):
            q=sum(s*z for s,z in zip(signs,roots[i]))
            if abs(q.imag)<1e-9 and abs(q.real-round(q.real))<1e-9: vals.add(-int(round(q.real)))
        for v in vals:
            if (v-r)%2==0: same+=1
            else: other+=1
    return Fr(same,2**r),Fr(other,2**r)
CH=1<<17
def kvals(p,a,mult):
    xs=sorted(x for x in mult if mult[x]>0); ms=[mult[x] for x in xs]; r=sum(ms)
    if r==0: return Fr(1),Fr(0)
    total=prod(m+1 for m in ms)
    binom=[np.array([comb(m,k) for k in range(m+1)],dtype=np.int64) for m in ms]
    same=0; other=0
    for start in range(0,total,CH):
        idx=np.arange(start,min(total,start+CH),dtype=np.int64); n=len(idx)
        w=np.ones(n,dtype=np.int64); S=[]
        for j,m in enumerate(ms):
            k=idx%(m+1); idx=idx//(m+1)
            S.append((2*k-m).astype(np.int32)); w*=binom[j][k]
        tot=np.zeros(n,dtype=np.int32)
        for s in S: tot+=s
        vs=[-tot]; ex=[np.ones(n,dtype=bool)]
        for i in range(1,a+1):
            q=p**i; h=p**(i-1); fold={}
            for j,x in enumerate(xs):
                y=x%q
                fold[y]=fold[y]+S[j] if y in fold else S[j].copy()
            ok=np.ones(n,dtype=bool)
            for c in set(y%h for y in fold):
                if c==0: continue
                cols=[fold.get(c+t*h) for t in range(p)]
                if any(col is None for col in cols):
                    for col in cols:
                        if col is not None: ok&=(col==0)
                else:
                    for col in cols[1:]: ok&=(col==cols[0])
            cols=[fold.get(t*h) for t in range(1,p)]
            if any(col is None for col in cols):
                u=np.zeros(n,dtype=np.int32)
                for col in cols:
                    if col is not None: ok&=(col==0)
            else:
                u=cols[0]
                for col in cols[1:]: ok&=(col==u)
            s0=fold.get(0)
            v=u-s0 if s0 is not None else u.copy()
            vs.append(v); ex.append(ok)
        for i in range(a+1):
            new=ex[i].copy()
            for j in range(i): new&=~(ex[j]&(vs[j]==vs[i]))
            par=((vs[i]-r)%2==0)
            same+=int(w[new&par].sum()); other+=int(w[new&~par].sum())
    return Fr(same,2**r),Fr(other,2**r)
def kappa(p): return Fr(2,2**(p-1)*(2**(p-1)-1))
def check(p,a,mult,st,tag):
    ks,ko=kvals(p,a,mult); al=kappa(p); be=Fr(1,2**(p-2)); psi=(ks-1)/al+ko/be
    st['n']+=1
    if ks>=1+al: st['failK']+=1; print('FAIL K_same',p,a,sorted(mult.items()),ks)
    if ko>be: st['failO']+=1; print('FAIL K_other',p,a,sorted(mult.items()),ko)
    if psi>1: st['failPsi']+=1; print('FAIL Psi',p,a,sorted(mult.items()),psi)
    if psi==1: st['psi1']+=1
    if ks>st['maxK'][0]: st['maxK']=(ks,tag,sorted(mult.items()))
    if ko>st['maxO'][0]: st['maxO']=(ko,tag)
    if psi<1 and psi>st['maxPsi<1'][0]: st['maxPsi<1']=(psi,tag,sorted(mult.items()))
    return ks,ko,psi
def newst(): return {'n':0,'failK':0,'failO':0,'failPsi':0,'psi1':0,'maxK':(Fr(0),None,None),'maxO':(Fr(0),None),'maxPsi<1':(Fr(0),None,None)}
# ---- shaped decorations ----
def place(rng,p,levels,t,n,how):
    """n elements in the class t (mod p) of Z_(p^levels), as a dict residue->mult."""
    L=p**levels; out={}
    if n==0: return out
    if how=='one' or levels==1:
        x=t+p*rng.randrange(L//p); out[x]=n; return out
    if how=='group':   # spread over a full group x, x+p^(levels-1)... at the next level: residues t + p*(c + j*?)
        base=rng.randrange(L//p)
        step=rng.choice([p**k for k in range(0,levels-1)])  # full group at some deeper level
        res=[(t+p*((base+j*step*1)%(L//p)))%L for j in range(p)]
        for i in range(n): out[res[i%p]]=out.get(res[i%p],0)+1
        return out
    if how=='grouppairs':
        base=rng.randrange(L//p); step=rng.choice([p**k for k in range(0,levels-1)])
        res=[(t+p*((base+j*step)%(L//p)))%L for j in range(p)]
        i=0; left=n
        while left>0:
            m=min(2,left); out[res[i%p]]=out.get(res[i%p],0)+m; left-=m; i+=1
        return out
    for _ in range(n):
        x=t+p*rng.randrange(L//p); out[x]=out.get(x,0)+1
    return out
def inner(rng,p,levels,kind,budget):
    """a decoration on Z_(p^levels)"""
    if levels==0 or kind=='empty': return {}
    if kind=='singles': d={t*p**(levels-1)%p**levels if rng.random()<0.5 else t:1 for t in range(1,p)}; return d
    if kind=='singles0': d={t:1 for t in range(1,p)}; d[0]=rng.randrange(1,3); return d
    if kind=='pairs': return {t:2 for t in range(1,p)}
    if kind=='chain':  # chain of pairs
        d={}
        for j in range(levels):
            for t in range(1,p): d[t*p**j]=2
        return d
    if kind=='shaped': return shaped(rng,p,levels,budget)
    d={}
    for _ in range(rng.randrange(1,max(2,budget))):
        x=rng.randrange(p**levels); d[x]=d.get(x,0)+1
    return d
ROWS5=[(2,2,2,2),(2,2,2,4),(2,2,4,4),(2,4,4,4),(4,4,4,4),(2,2,2,6),(2,2,2,10),(2,2,2,0),(1,1,1,1),(1,1,1,3),(3,3,3,3),(5,0,0,0),(5,2,2,2),(5,5,0,0),(5,1,1,1),(5,5,5,5),(10,0,0,0),(10,2,2,2),(7,0,0,0),(5,2,0,0),(1,2,2,2),(3,1,1,1),(5,5,5,1),(6,2,2,2),(4,4,2,0)]
def rows(p,rng):
    if p==5 and rng.random()<0.8: r=list(rng.choice(ROWS5))
    else:
        typ=rng.choice(['pairs','pairs4','singles','odd','one','mixed','twobig'])
        if typ=='pairs': r=[2]*(p-1)
        elif typ=='pairs4': r=[2]*(p-1); r[0]=4
        elif typ=='singles': r=[1]*(p-1)
        elif typ=='odd': r=[1]*(p-1); r[0]=3
        elif typ=='one': r=[0]*(p-1); r[0]=p
        elif typ=='twobig': r=[0]*(p-1); r[0]=p; r[1]=p
        else: r=[rng.choice([0,1,2]) for _ in range(p-1)]
    rng.shuffle(r); return r
def shaped(rng,p,levels,budget):
    r=rows(p,rng); d={}
    for t,n in enumerate(r,1):
        how=rng.choice(['one','group','grouppairs','rand']) if n>=p else rng.choice(['one','one','rand'])
        for x,m in place(rng,p,levels,t,n,how).items(): d[x]=d.get(x,0)+m
    ik=rng.choice(['empty','singles','singles0','pairs','chain','shaped','rand'])
    for x,m in inner(rng,p,levels-1,ik,budget).items(): d[p*x]=d.get(p*x,0)+m
    return d
def canon_units(p,a,mult):
    L=p**a; best=None
    for u in range(1,L):
        if u%p==0: continue
        k=tuple(sorted(((x*u)%L,m) for x,m in mult.items()))
        if best is None or k<best: best=k
    return best
def main():
    mode=sys.argv[1]
    if mode=='validate':
        rng=random.Random(int(sys.argv[2])); cnt=0; bad=0
        for (p,a,nmax,N) in ((3,2,10,60),(3,3,10,60),(5,1,10,60),(5,2,11,120),(5,3,11,80),(7,1,10,40),(7,2,11,60),(11,2,11,20)):
            for it in range(N):
                if it%2: mult=shaped(rng,p,a,4)
                else:
                    mult={}
                    for _ in range(rng.randrange(1,nmax+1)):
                        x=rng.randrange(p**a); mult[x]=mult.get(x,0)+1
                if sum(mult.values())>12: continue
                elems=[x for x,m in mult.items() for _ in range(m)]
                cnt+=1
                if brute(p,a,elems)!=kvals(p,a,mult): bad+=1; print('DIFFERENCE',p,a,mult)
        # chains of pairs against Proposition C
        for p,k in ((3,1),(3,2),(3,3),(5,1),(5,2),(7,1),(5,3)):
            d=inner(None,p,k,'chain',0); ks,ko=kvals(p,k,d)
            print('chain p',p,'depth',k,ks,'Prop C:',1+kappa(p)*(1-Fr(1,2**((p-1)*k))),ks==1+kappa(p)*(1-Fr(1,2**((p-1)*k))))
        print('validate: decorations',cnt,'differences',bad); return
    if mode=='shaped':
        p=int(sys.argv[2]); a=int(sys.argv[3]); N=int(sys.argv[4]); seed=int(sys.argv[5]); maxstates=int(sys.argv[6])
        rng=random.Random(seed); st=newst(); seen=set(); kcount={}
        for it in range(N):
            mult=shaped(rng,p,a,4); key=tuple(sorted(mult.items()))
            if key in seen or prod(m+1 for m in mult.values())>maxstates: continue
            seen.add(key)
            # parity type of the first layer
            ns=[sum(m for x,m in mult.items() if x%p==t) for t in range(1,p)]
            k=sum(n%2 for n in ns); typ='k=0' if k==0 else ('k=p-1' if k==p-1 else ('k odd' if k%2 else 'k even mixed'))
            kcount[typ]=kcount.get(typ,0)+1
            check(p,a,mult,st,typ)
        print('shaped p',p,'a',a,'seed',seed,'decorations',st['n'],'by first layer',kcount,'largest size',max(sum(m for _,m in k) for k in seen))
        print('  fails K_same/K_other/Psi:',st['failK'],st['failO'],st['failPsi'],' Psi=1:',st['psi1'])
        print('  largest K_same',st['maxK'][0],float(st['maxK'][0]),'vs 1+kappa',float(1+kappa(p)),st['maxK'][1:])
        print('  largest K_other',st['maxO'],' largest Psi below 1',float(st['maxPsi<1'][0]),st['maxPsi<1'][1:])
        return
    if mode=='exh':   # every multiset of exactly r elements on Z_(p^a), one from each orbit of the units
        p=int(sys.argv[2]); a=int(sys.argv[3]); r=int(sys.argv[4]); L=p**a; st=newst(); orbits=0; allc=0
        for combo in itertools.combinations_with_replacement(range(L),r):
            allc+=1
            mult={}
            for x in combo: mult[x]=mult.get(x,0)+1
            key=tuple(sorted(mult.items()))
            if canon_units(p,a,mult)!=key: continue
            orbits+=1; check(p,a,mult,st,'exh')
        print('exhaustive p',p,'a',a,'size',r,'multisets',allc,'orbits computed',orbits)
        print('  fails K_same/K_other/Psi:',st['failK'],st['failO'],st['failPsi'],' Psi=1 (orbits):',st['psi1'])
        print('  largest K_same',st['maxK'][0],'largest K_other',st['maxO'][0],' largest Psi below 1',st['maxPsi<1'][0],st['maxPsi<1'][2])
        return
main()
