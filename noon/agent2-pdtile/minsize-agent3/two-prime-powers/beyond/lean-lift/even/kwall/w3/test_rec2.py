"""Tests of Theorem R (the recursion for all even layers), Lemma L (a class and its third), the route P, signing by
signing, all 2^r signings, exact integers; expectations as exact fractions.   usage: test_rec.py seed count [minutes]"""
import sys, random, time
import numpy as np
from fractions import Fraction as Fr
from ev import *
from layer import c, t1, X, xi, P as Pn
seed=int(sys.argv[1]); count=int(sys.argv[2]); minutes=float(sys.argv[3]) if len(sys.argv)>3 else 12
rnd=random.Random(seed); T0=time.time()
MODS=[9,27,45,63,81,135,225,315,405]
SIZES=[(2,6),(6,2),(4,6),(6,4),(6,6),(6,6),(2,8),(8,2),(0,6),(6,0),(6,8),(8,6),(2,10),(10,2),(4,8),(8,4),(4,10),(0,12),(2,12),(12,2)]
def v3(n):
    k=0
    while n%3==0: n//=3;k+=1
    return k
def layer(L,t,n,kind):
    cls=[x for x in range(L) if x%3==t]
    if n==0: return []
    if kind=='copies': return [rnd.choice(cls)]*n
    if kind=='pairs': return sorted(sum(([x,x] for x in (rnd.choice(cls) for _ in range(n//2))),[]))
    if kind=='few':
        a,b=rnd.choice(cls),rnd.choice(cls); return [rnd.choice((a,b)) for _ in range(n)]
    if kind=='random': return [rnd.choice(cls) for _ in range(n)]
    if kind=='triples':            # triples x, x+s, x+2s with s = L/3^k (s = 0 mod 3), filled up with pairs or copies
        out=[]
        while len(out)+3<=n:
            k=rnd.randint(1,v3(L)-1); s=L//3**k; x=rnd.choice(cls) if rnd.random()<0.5 or not out else out[0]
            out+=[x%L,(x+s)%L,(x+2*s)%L]
        while len(out)<n:
            x=rnd.choice(cls); out+=[x,x]
        return out[:n]
    if kind=='penta' and L%45==0 and n>=6:   # four vertices of a pentagon and two of a triangle, around y: flat with sum +-2
        L1=L//3; y=rnd.randrange(L1)
        Tp=[(y+j*L1//5)%L1 for j in range(1,5)]+[(y+L1//3)%L1,(y+2*L1//3)%L1]
        out=[t+3*b for b in Tp]
        while len(out)<n:
            x=rnd.choice(cls); out+=[x,x]
        return out[:n]
    return [rnd.choice(cls) for _ in range(n)]
def inner(L1,r0,kind):
    if r0==0: return []
    if kind=='rand': return [rnd.randrange(L1) for _ in range(r0)]
    if kind=='pairs': return sum(([x,x] for x in (rnd.randrange(L1) for _ in range(r0//2))),[])+([rnd.randrange(L1)] if r0%2 else [])
    if kind=='mult3': return [3*rnd.randrange(L1//3) for _ in range(r0)] if L1%3==0 else [rnd.randrange(L1) for _ in range(r0)]
    if kind=='few':
        a,b=rnd.randrange(L1),rnd.randrange(L1); return [rnd.choice((a,b)) for _ in range(r0)]
    if kind=='layered' and L1%3==0:
        out=[]
        for t in (1,2):
            x=3*rnd.randrange(L1//3)+t; out+=[x,x]
        while len(out)<r0: out.append(3*rnd.randrange(L1//3))
        return out[:r0]
    return [rnd.randrange(L1) for _ in range(r0)]
LK=['copies','pairs','triples','triples','triples','penta','penta','random']; IK=['rand','pairs','mult3','few','layered']
stat={}
def bump(k,n=1): stat[k]=stat.get(k,0)+n
fail=[]
maxK=Fr(0); bykind={}; bysize={}
ndec=0
while ndec<count and time.time()-T0<minutes*60:
    L=rnd.choice(MODS); n1,n2=rnd.choice(SIZES)
    rmax=14 if L<=135 else 13
    if n1+n2>rmax: continue
    r0=rnd.randint(0,rmax-n1-n2)
    k1,k2,k0=rnd.choice(LK),rnd.choice(LK),rnd.choice(IK)
    D1=layer(L,1,n1,k1); D2=layer(L,2,n2,k2); L1=L//3; Dp=inner(L1,r0,k0); D0=[3*b for b in Dp]
    D=D0+D1+D2; r=len(D); S=signings(r)
    c0=list(range(0,r0)); c1=list(range(r0,r0+n1)); c2=list(range(r0+n1,r))
    ds=divisors(L); vals=values(S,list(range(r)),D,L)
    s1=S[:,c1].sum(axis=1) if n1 else np.zeros(1<<r,dtype=np.int64); s2=S[:,c2].sum(axis=1) if n2 else np.zeros(1<<r,dtype=np.int64)
    lhs=count_distinct(vals,ds,r%2)
    ex1,v1=vals[1]; ex3,vv3=vals[3]
    a3=(s1==s2)&(s1!=0)
    if not np.array_equal(a3,ex3&(vv3!=v1)): fail.append(('v3',L,D))
    if np.any(ex3&(vv3-v1!=3*s1)): fail.append(('v3 value',L,D))
    NA=np.zeros(1<<r,dtype=np.int64)
    for d in ds:
        if d%9!=0 and d not in (1,3):
            ex,v=vals[d]; NA+=(new_at(vals,d)&((v-r)%2==0))
    # flatness of the classes at d with 9 | d, and Lemma L
    flat1={};flat2={}
    T1p=[(b-1)//3 for b in D1]; T2p=[(b-2)//3 for b in D2]
    for d in ds:
        if d%9==0:
            flat1[d]=~np.any(Qat(S,c1,D1,L,d)!=0,axis=1); flat2[d]=~np.any(Qat(S,c2,D2,L,d)!=0,axis=1)
            g1=~np.any(Qat(S,c1,T1p,L1,d//3)!=0,axis=1); g2=~np.any(Qat(S,c2,T2p,L1,d//3)!=0,axis=1)
            bump('L: pairs of a class and a divisor',2)
            if flat1[d].any() and n1: bump('L: with a flat signing')
            if flat2[d].any() and n2: bump('L: with a flat signing')
            if not (np.array_equal(flat1[d],g1) and np.array_equal(flat2[d],g2)): fail.append(('L',L,D,d))
    F1=np.zeros(1<<r,dtype=bool);F2=F1.copy();F=F1.copy()
    for d in flat1: F1|=flat1[d]; F2|=flat2[d]; F|=(flat1[d]&flat2[d])
    # the inner decoration
    valsp=values(S,c0,Dp,L1); dsp=divisors(L1)
    cntp=count_distinct(valsp,dsp,r%2)
    # Lemma 1 of e1 (stripping), used in Theorem R
    for d in ds:
        if d%9==0:
            ex,v=vals[d]; exp_,vp=valsp[d//3]
            if not np.array_equal(ex,flat1[d]&flat2[d]&exp_) or np.any(ex&(v!=vp)): fail.append(('strip',L,D,d))
    # sharpest form: values of D' at multiples d' of 3 with W flat at 3d', other than v_1(D)
    em={dp:(flat1[3*dp]&flat2[3*dp]&(valsp[dp][1]!=v1)) for dp in dsp if dp%3==0}
    cntF=count_distinct(valsp,[dp for dp in dsp if dp%3==0],r%2,em)
    sw0=(s1+s2==0); Zs=F&(s1==0)&(s2==0); Zp=F&sw0
    rhs_sharp=1+a3+NA+cntF
    rhs_R=1+a3+NA+F*(cntp-sw0)
    rhs_Z=1+a3+NA+F*(cntp-((s1==0)&(s2==0)))
    if np.any(lhs>rhs_sharp): fail.append(('R sharp',L,D))
    if np.any(rhs_sharp>rhs_R): fail.append(('R',L,D))
    if np.any(rhs_R>rhs_Z): fail.append(('R with Z',L,D))
    # route P: values at powers of 3, and new values at divisors that are not powers of 3
    p3=[d for d in ds if d>1 and d==3**v3(d)]
    emv={d:(vals[d][1]!=v1) for d in p3}
    N3=count_distinct(vals,p3,r%2,emv)
    Nnp=np.zeros(1<<r,dtype=np.int64)
    for d in ds:
        if d>1 and d!=3**v3(d):
            ex,v=vals[d]; Nnp+=(new_at(vals,d)&((v-r)%2==0))
    if np.any(lhs>1+N3+Nnp): fail.append(('P',L,D))
    # expectations, exact
    tot=1<<r
    K=Fr(int(lhs.sum()),tot); Kp=Fr(int(cntp.sum()),tot); uA=Fr(int(NA.sum()),tot)
    pF=Fr(int(F.sum()),tot); pZ=Fr(int(Zs.sum()),tot); pZp=Fr(int(Zp.sum()),tot); pG=pF-pZ; pGp=pF-pZp
    if Fr(int(a3.sum()),tot)!=t1(n1,n2) if (n1 and n2) else int(a3.sum())!=0: fail.append(('t1',L,D))
    bound=1+(t1(n1,n2) if (n1 and n2) else 0)+uA+pZp*(Kp-1)+pGp*Kp
    if K>bound: fail.append(('R expectation',L,D))
    if K==bound: bump('R: equality in expectation')
    if K==bound and pGp>0: bump("R: equality in expectation, with P(G') > 0")
    if pGp>0: stat['largest P(G) met']=max(stat.get('largest P(G) met',Fr(0)),pG)
    if Fr(int((F*cntp).sum()),tot)!=pF*Kp: fail.append(('independence',L,D))
    x1=Fr(int((F1&(s1!=0)).sum()),tot); x2=Fr(int((F2&(s2!=0)).sum()),tot)
    z1=Fr(int((F1&(s1==0)).sum()),tot); z2=Fr(int((F2&(s2==0)).sum()),tot)
    if pZ>z1*z2 or z1>c(n1) or z2>c(n2): fail.append(('Z bound',L,D))
    if pG>x1*z2+z1*x2+x1*x2: fail.append(('G bound',L,D))
    for n,x in ((n1,x1),(n2,x2)):
        if n>=2:
            bump('x: classes')
            if x>0: bump('x: classes with x > 0'); stat[('xmax',n)]=max(stat.get(('xmax',n),Fr(0)),x)
            if x>X(n,'B'): fail.append(('x above X_B',L,D,n,x))
    if n1 and n2:
        # the layer bound for the powers of 3 (the third text's Phi, with its xi and with quarter/one's)
        def Phi(n1,n2,xf):
            a=Fr(1,6); c1,c2=c(n1),c(n2); y1,y2=xf(n1),xf(n2); h1,h2=min(Fr(1,4),c1),min(Fr(1,4),c2)
            return t1(n1,n2)+a*(c1*c2+y1*y2)+(1+a)*(max(h1*y2+y1*c2,c1*y2+y1*h2)+y1*y2)
        EN3=Fr(int(N3.sum()),tot)
        if EN3>Phi(n1,n2,xi): fail.append(('Phi',L,D,EN3))
        stat[('N3max',n1,n2)]=max(stat.get(('N3max',n1,n2),Fr(0)),EN3)
    if pG>0: bump('decorations with P(G) > 0')
    if pGp>0: bump("decorations with P(G') > 0")
    if pZp>pZ: bump('decorations with sigma_1 = -sigma_2 != 0 and both flat at a common d')
    if np.any(F&~Zs&(lhs==rhs_Z)&(cntp>0)): bump('decorations where (R with Z) is an equality at a signing in G')
    ndec+=1; bump('decorations'); bump(('sizes',n1,n2)); bump(('class 1 kind',k1)); bump(('class 2 kind',k2)); bump(('inner kind',k0)); bump(('mod',L)); bump(('r',r))
    bump('signings',tot)
    if K>maxK: maxK=K; best=(L,D)
print('seed',seed,'decorations',ndec,'failures',len(fail),'seconds %.0f'%(time.time()-T0))
for f in fail[:10]: print('FAIL',f)
for k in sorted(stat,key=str): print(' ',k,stat[k])
print('largest K_same met:',maxK,float(maxK),best)
