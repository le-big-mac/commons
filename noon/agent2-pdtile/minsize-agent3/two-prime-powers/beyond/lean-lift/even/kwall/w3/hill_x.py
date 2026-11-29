"""A small hill-climb for x(T') = P(T' vanishes at some d' | L' with 3 | d', sum of signs != 0): how large is x_n?
(Lemma L: this is the x of the class T = t + 3 T'.)  Exact; all signings.  usage: hill_x.py n L' seed minutes"""
import sys, random, time
import numpy as np
from fractions import Fraction as Fr
from ev import *
n=int(sys.argv[1]); L1=int(sys.argv[2]); seed=int(sys.argv[3]); minutes=float(sys.argv[4])
rnd=random.Random(seed); S=signings(n); sig=S.sum(axis=1); cols=list(range(n)); T0=time.time()
ds=[d for d in divisors(L1) if d%3==0]
def score(T):
    bad=np.zeros(1<<n,dtype=bool)
    for d in ds: bad|=~np.any(Qat(S,cols,T,L1,d)!=0,axis=1)
    return int((bad&(sig!=0)).sum())
def start():
    k=rnd.random()
    if k<0.3: return [rnd.randrange(L1) for _ in range(n)]
    out=[]
    while len(out)<n:
        y=rnd.randrange(L1); j=rnd.random()
        if j<0.5: out+=[y,(y+L1//3)%L1,(y+2*L1//3)%L1]
        elif j<0.7 and L1%5==0: out+=[(y+i*L1//5)%L1 for i in range(1,5)]+[(y+L1//3)%L1,(y+2*L1//3)%L1]
        else: out+=[y,y]
    return out[:n]
best=(-1,None); evals=0
while time.time()-T0<minutes*60:
    T=start(); s=score(T); evals+=1; stall=0
    while stall<300 and time.time()-T0<minutes*60:
        U=list(T); i=rnd.randrange(n); m=rnd.random()
        if m<0.4: U[i]=rnd.randrange(L1)
        elif m<0.6: U[i]=U[rnd.randrange(n)]
        elif m<0.8: U[i]=(U[rnd.randrange(n)]+rnd.choice([1,2])*L1//3)%L1
        else: U[i]=(U[i]+rnd.choice([L1//3,L1//9 if L1%9==0 else L1//3,L1//5 if L1%5==0 else L1//3]))%L1
        s2=score(U); evals+=1
        if s2>=s:
            if s2>s: stall=0
            else: stall+=1
            T,s=U,s2
        else: stall+=1
        if s>best[0]: best=(s,sorted(T))
print('n = %d on Z_%d (divisors with 3 | d: %s), seed %d, %d evaluations: largest x found = %s = %.6f = %.4f c_n at %s'%(n,L1,ds,seed,evals,Fr(best[0],1<<n),best[0]/(1<<n),best[0]/(1<<n)/float(Fr(__import__('math').comb(n,n//2),1<<n)),best[1]))
