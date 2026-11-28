# SECOND FORM (r_pairs2.py): generator aimed at decorations with a positive term at the pattern p.q AND at a deeper divisor;
# adds the checks of the proof's own case list (live levels, ranks, G, the bound (9/32 + h) f when a deeper e is positive).
# Referee: Theorem P, Lemma J (as stated, for EVERY pair d_1, e that satisfies its hypotheses), Corollary Y+ and Lemma C,
# in the setting of Lemma T / Proposition S on L' = p^a q^b, by exact counts over all signings (rb.py).
# usage: r_pairs.py p a q b seed seconds [maxr]
import sys, random, time, math
from fractions import Fraction as Fr
from rb import new_count, cells, factor
p,a,q,b,seed,secs=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6])
MAXR=int(sys.argv[7]) if len(sys.argv)>7 else 34
rng=random.Random(seed)
Pa,Qb=p**a,q**b; L=Pa*Qb
ip=pow(Qb,-1,Pa); iq=pow(Pa,-1,Qb)
def el(x,y): return (x%Pa*Qb*ip + y%Qb*Pa*iq)%L       # element with residues x mod p^a, y mod q^b
f=Fr(1,2**(p-2))*Fr(1,2**(q-2))
E=[(i,j) for i in range(1,a+1) for j in range(1,b+1)]
def gen():
    if rng.random()<0.75: i1,j1=1,1
    else: i1=rng.randint(1,a); j1=rng.randint(1,b)
    deeper=[(i,j) for (i,j) in E if i>=i1 and j>=j1 and (i,j)!=(i1,j1)]
    if not deeper: i1,j1=1,1; deeper=[(i,j) for (i,j) in E if (i,j)!=(1,1)]
    i2,j2=rng.choice(deeper)
    P1,Q1=p**(i1-1),q**(j1-1)
    kind=rng.choice(['II','II','II','I','IIc'])
    c=rng.random()
    if c<0.7: s0,t0=0,0
    elif c<0.8: s0,t0=0,rng.randrange(1,q)
    elif c<0.95: s0,t0=rng.randrange(1,p),0
    else: s0,t0=rng.randrange(1,p),rng.randrange(1,q)
    def types(pi,n,deep,other_deep):
        # the kinds of the n groups of one arm; pi = the prime whose digit varies along the arm
        if deep:
            if pi<=5: nl=rng.choice([n,n-1,n-1,n-1,n-2,0,0,0,1])
            else: nl=rng.choice([0,0,1,2,2,3])
            nl=max(0,min(n,nl))
            rest=n-nl
            exc=rng.choice(['none','none','pair','single','pair']) if rest>0 else 'none'
            fill=rng.choice(['pair','pair','pair','pair','four'])
            out=['line']*nl
            if exc!='none': out.append(exc if exc!='pair' else 'pair'); rest-=1
            for _ in range(rest): out.append(fill if fill!='mixed' else rng.choice(['pair','four','single','triple']))
        elif other_deep:
            w=rng.random()
            if w<0.85: out=['single']*n
            elif w<0.95: out=['pair']*n
            else: out=[rng.choice(['single','pair','triple']) for _ in range(n)]
        else: out=['single']*n
        rng.shuffle(out); return out
    tu=types(q,q-1,j2>j1,i2>i1)      # groups along the row s0 (columns vary)
    tw=types(p,p-1,i2>i1,j2>j1)      # groups along the column t0 (rows vary)
    clean=rng.random()<0.92
    def group(s,t,ty,arm):
        x0=s*P1; y0=t*Q1
        if not clean:
            if i1<a: x0+=rng.choice([0,0,rng.randrange(p)])*p**i1
            if j1<b: y0+=rng.choice([0,0,rng.randrange(q)])*q**j1
        if ty=='line':
            if arm=='w': return [el(x0+u*p**(i2-1),y0) for u in range(p)]
            return [el(x0,y0+u*q**(j2-1)) for u in range(q)]
        if ty=='pair': return [el(x0,y0)]*2
        if ty=='triple': return [el(x0,y0)]*3
        if ty=='four':
            if arm=='w' and i2>i1: x1=x0+rng.randrange(p)*p**(i2-1); return [el(x0,y0)]*2+[el(x1,y0)]*2
            if arm=='u' and j2>j1: y1=y0+rng.randrange(q)*q**(j2-1); return [el(x0,y0)]*2+[el(x0,y1)]*2
            return [el(x0,y0)]*4
        return [el(x0,y0)]
    D=[]; k=0
    for t in range(q):
        if t!=t0:
            if (s0,t)!=(0,0): D+=group(s0,t,tu[k],'u')
            k+=1
    k=0
    for s in range(p):
        if s!=s0:
            if (s,t0)!=(0,0): D+=group(s,t0,tw[k],'w')
            k+=1
    if kind!='I' and (s0,t0)!=(0,0) and (kind=='IIc' or rng.random()<0.7):
        D+=[el(s0*P1,t0*Q1)]*rng.choice([1,1,2,2,3])
    z=rng.random()
    if z<0.6:
        if i2>i1 and rng.random()<0.8:
            for s in range(1,p): D+=[el(s*p**(i2-1),0)]*rng.choice([1,1,1,2])
        if j2>j1 and rng.random()<0.8:
            for t in range(1,q): D+=[el(0,t*q**(j2-1))]*rng.choice([1,1,1,2])
    elif z<0.45:
        D+=[0]*rng.choice([1,2])
    if len(D)<2: return None
    w=rng.random()
    rng.shuffle(D)
    if w<0.45:
        zs=[x for x in D if x%(p*q)==0]
        b1=rng.choice(zs) if (zs and rng.random()<0.5) else rng.choice(D)
        D.remove(b1); b2=b1; how='copy'
    elif w<0.55:
        b1=D.pop(rng.randrange(len(D))); m=rng.choice([p**i*q**j for i in range(a+1) for j in range(b+1)]); b2=(b1+m*rng.randrange(1,7))%L; how='shift'
    elif w<0.93:
        b1=D.pop(rng.randrange(len(D)))
        same=[i for i,x in enumerate(D) if x==b1]
        if same: b2=D.pop(same[0]); how='inside-equal'
        else: b2=D.pop(rng.randrange(len(D))); how='inside-any'
    else:
        b1=D.pop(rng.randrange(len(D))); b2=rng.randrange(L); how='free'
    return D+[b1,b2],(i1,j1,i2,j2,kind,'-',how)
def live(B,pi,amax):
    out=[]
    for i in range(1,amax+1):
        sub={}
        for x in B: sub.setdefault(x%pi**(i-1),set()).add(x%pi**i)
        if any(len(v)==pi for v in sub.values()): out.append(i)
    return out
hh=sum(Fr(1,2**max((p-1)*j,(q-1)*k)) for j in range(40) for k in range(40) if (j,k)!=(0,0))+Fr(1,2**100)
nDeepTrue=0; maxTdeepTrue=Fr(0); argDeepTrue=None; nG=0; caseB=0; caseA=0; maxB1=Fr(0); maxA1=Fr(0)
t0=time.time(); n=0; pos=0; fails=0
maxT=Fr(0); maxTdeep=Fr(0); argT=None; argTdeep=None; maxA=Fr(0); maxA1=Fr(0)
nJ=0; nJpos=0; maxJ=Fr(0); argJ=None; nDeep=0; nDeepB1=0; maxB1deep=Fr(0)
hows={}; sizes=[]; Ls={}; ny2=0; maxY2=Fr(0); maxY2k={}
while time.time()-t0<secs:
    gg=gen()
    if gg is None: continue
    D0,info=gg
    r=len(D0)
    if r>MAXR or r<3: continue
    b1,b2=D0[-2],D0[-1]
    L2=math.gcd(L,(b1-b2)%L) if b1!=b2 else L
    Ds=[x%L2 for x in D0[:-1]]
    n+=1; sizes.append(r); hows[info[6]]=hows.get(info[6],0)+1; Ls[L2]=Ls.get(L2,0)+1
    A={}; B={}; An={}; Bn={}; exA={}; exB={}; kA={}; kB={}
    T=Fr(0)
    for (i,j) in E:
        e=p**i*q**j
        Nex,Nnew,par=new_count(D0,e)
        exA[e]=Nex; An[e]=Fr(Nnew,2**r); A[e]=An[e] if par!=r%2 else Fr(0); kA[e]=cells(D0,e)
        if L2%e==0:
            Nex2,Nnew2,par2=new_count(Ds,e)
            exB[e]=Nex2; Bn[e]=Fr(Nnew2,2**(r-1)); B[e]=Bn[e] if par2==(r-1)%2 else Fr(0); kB[e]=cells(Ds,e)
            Bother=Bn[e]-B[e]
        else:
            exB[e]=0; Bn[e]=Fr(0); B[e]=Fr(0); kB[e]=None; Bother=Fr(0)
        T+=A[e]+B[e]/2
        # Lemma C, Corollary Y+ (for D0, and for D* as a decoration of its own), Lemma X's consequence
        for (nw,oth,k,nm) in ((An[e],A[e],kA[e],'D0'),(Bn[e],Bother,kB[e],'D*')):
            if k is None: continue
            if nw>Fr(1,2**(k-1))*f: fails+=1; print("FAIL C",nm,D0,e,nw/f,k)
            lim=f/8 if k==1 else f/4
            if oth>lim: fails+=1; print("FAIL Y+",nm,D0,e,oth/f,k)
            if k==2 and oth>0:
                ny2+=1; maxY2=max(maxY2,oth/f)
            if oth>0: maxY2k[min(k,3)]=max(maxY2k.get(min(k,3),Fr(0)),oth/f)
        if A[e]*B[e]!=0: fails+=1; print("FAIL X",D0,e)
        maxA=max(maxA,A[e]/f)
    if T>f/2: fails+=1; print("FAIL TP",D0,T/f)
    if T>0: pos+=1
    if T>maxT: maxT=T; argT=(D0,info,{e:(str(A[e]/f),str(B[e]/f)) for e in A})
    # Lemma J as stated: every d1 | L'' with k(d1)=1 for B*, every e with levels >= and one strictly, a value at e possible
    for (i,j) in E:
        d1=p**i*q**j
        if L2%d1 or kB[d1]!=1: continue
        for (i2,j2) in E:
            if i2<i or j2<j or (i2,j2)==(i,j): continue
            e=p**i2*q**j2
            if exA[e]>0 or exB[e]>0:
                nJ+=1
                cand=[]
                if i2>i: cand.append(max(Fr(1,2),Fr(3,4)**(p-3)))
                if j2>j: cand.append(max(Fr(1,2),Fr(3,4)**(q-3)))
                bound=min(cand)*f
                if Bn[d1]>0:
                    nJpos+=1
                    if Bn[d1]/f>maxJ: maxJ=Bn[d1]/f; argJ=(D0,d1,e,info)
                if Bn[d1]>bound: fails+=1; print("FAIL J",D0,d1,e,Bn[d1]/f)
    B0=[0]+D0
    lp=live(B0,p,a); lq=live(B0,q,b)
    d1t=p**lp[0]*q**lq[0] if (lp and lq) else None
    deeppos=False
    for (i,j) in E:
        e=p**i*q**j
        if A[e]>0 or B[e]>0:
            if i not in lp or j not in lq: fails+=1; print("FAIL LIVE",D0,e); continue
            G=max(1+lp.index(i)*(p-1),1+lq.index(j)*(q-1)); nG+=1
            if kA[e]<G: fails+=1; print("FAIL T5",D0,e,kA[e],G)
            if max(A[e],B[e]/2)>Fr(1,2**(G-1))*f: fails+=1; print("FAIL OMEGA",D0,e)
            if e!=d1t: deeppos=True
    if deeppos:
        nDeepTrue+=1
        if T>(Fr(9,32)+hh)*f: fails+=1; print("FAIL CASE BOUND",D0,T/f)
        if T>maxTdeepTrue: maxTdeepTrue=T; argDeepTrue=(D0,info,{e:(str(A[e]/f),str(B[e]/f)) for e in A})
        if d1t is not None:
            if B[d1t]>0: caseB+=1; maxB1=max(maxB1,B[d1t]/f)
            if A[d1t]>0: caseA+=1; maxA1=max(maxA1,A[d1t]/f)
    deep=[e for e in A if (A[e]>0 or B[e]>0)]
    posall=sorted(deep)
    if len(posall)>=1 and any(e!=posall[0] for e in posall):
        pass
    # "deeper" in the sense of Theorem P: a positive term at an e that is not the least positive one is not the definition;
    # simply record decorations with a positive term at two or more e, and with a positive term at an e with an exponent >= 2
    if len(posall)>=2:
        nDeep+=1
        if T>maxTdeep: maxTdeep=T; argTdeep=(D0,info,{e:(str(A[e]/f),str(B[e]/f)) for e in A})
print("L' = %d = %d^%d * %d^%d, seed %d: %d decorations of %d to %d elements; a positive term in %d; FAILURES %d"%(L,p,a,q,b,seed,n,min(sizes),max(sizes),pos,fails))
print("  how b_2 was chosen:",dict(sorted(hows.items())),"; L'':",dict(sorted(Ls.items())))
print("  largest sum T = %s f_p f_q (bound 1/2) at %s"%(maxT/f,argT))
print("  decorations with a positive term at two or more e: %d ; largest T among them = %s f_p f_q at %s"%(nDeep,maxTdeep/f,argTdeep))
print("  largest A_e = %s f_p f_q (bound 1/4); other-parity new share by number of cells (3 = three or more): %s ; cases with two cells and a positive other-parity share: %d"%(maxA,{k:str(v) for k,v in sorted(maxY2k.items())},ny2))
print("  Lemma J: hypotheses hold at %d triples (decoration, d_1, e); P(new at d_1 for D*) > 0 in %d of them; largest = %s f_p f_q (bound 9/16 for the prime 5, 1/2 else) at %s"%(nJ,nJpos,maxJ,argJ))
print("  the proof's case list: %d pairs (decoration, e) with a positive term, each with live levels, k(e) >= G and term <= 2^-(G-1) f; a deeper e (pattern other than p.q for B0) positive in %d decorations: largest T among them = %s f_p f_q (proved: 9/32 + h = %.6f) at %s"%(nG,nDeepTrue,maxTdeepTrue/f,float(Fr(9,32)+hh),argDeepTrue))
print("  among these, B at the pattern p.q positive in %d (largest %s f_p f_q), A at the pattern p.q positive in %d (largest %s f_p f_q)"%(caseB,maxB1,caseA,maxA1))
