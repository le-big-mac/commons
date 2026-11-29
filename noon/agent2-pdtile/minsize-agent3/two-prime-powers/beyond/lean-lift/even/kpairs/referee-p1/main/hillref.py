# Referee: a search for Psi > 1 (Theorem 2) or K_same >= 1 + kappa_p (Theorem 1) from the equality cases and from random starts.
import sys, time, random
argv=sys.argv[:]; sys.argv=['x','none']
import kdec
from kdec import kvals,kappa
from fractions import Fraction as Fr
from math import prod
p=int(argv[1]); a=int(argv[2]); maxel=int(argv[3]); secs=float(argv[4]); seed=int(argv[5]); maxstates=int(argv[6])
L=p**a; rng=random.Random(seed); al=kappa(p); be=Fr(1,2**(p-2))
cache={}
def ev(d):
    key=tuple(sorted(d.items()))
    if key not in cache:
        ks,ko=kvals(p,a,d); cache[key]=((ks-1)/al+ko/be,(ks-1)/al,ks,ko)
    return cache[key]
def starts():
    out=[]
    out.append({t*p**(a-1):1 for t in range(1,p)})                      # singles at the last level
    out.append({t:1 for t in range(1,p)})
    if a>=2:
        d={t:2 for t in range(1,p)}; d.update({p*t:1 for t in range(1,p)}); out.append(d)   # pairs over singles
        d={t:2 for t in range(1,p)}; d.update({p*t:2 for t in range(1,p)}); out.append(d)   # chain of depth 2
        d={1+p*j:1 for j in range(p)}; d.update({p*t:1 for t in range(1,p)}); out.append(d) # a full group over singles
    if a>=3:
        d={t:2 for t in range(1,p)}; d.update({p*t:2 for t in range(1,p)}); d.update({p*p*t:1 for t in range(1,p)}); out.append(d)
        d={t:2 for t in range(1,p)}; d.update({p*t:2 for t in range(1,p)}); d.update({p*p*t:2 for t in range(1,p)}); out.append(d)
    return out
def move(d):
    d=dict(d); k=rng.randrange(7)
    def add(x,m=1): d[x]=d.get(x,0)+m
    def rem(x,m=1):
        if d.get(x,0)>=m:
            d[x]-=m
            if d[x]==0: del d[x]
    xs=list(d)
    if k==0: add(rng.randrange(L))
    elif k==1 and xs: rem(rng.choice(xs))
    elif k==2: add(rng.randrange(L),2)
    elif k==3 and xs: rem(rng.choice(xs),2)
    elif k==4 and xs:
        x=rng.choice(xs); rem(x); add((x+rng.choice([p**j for j in range(a)])*rng.randrange(1,p))%L)
    elif k==5:
        x=rng.randrange(L); st=p**rng.randrange(0,a)*(L//p)//(L//p) ; step=L//p if rng.random()<0.5 else p**rng.randrange(0,a)
        for j in range(p): add((x+j*step)%L)
    elif k==6 and xs:
        x=rng.choice(xs); m=d[x]; rem(x,m); add((x*rng.choice([u for u in range(2,p)]))%L,m)
    return d
t0=time.time(); best=(Fr(0),None); bestK=(Fr(0),None); viol=0; restarts=0; tried=0
S=starts()
while time.time()-t0<secs:
    restarts+=1
    cur=dict(rng.choice(S)) if rng.random()<0.7 else {}
    if not cur:
        for _ in range(rng.randrange(2,maxel)): x=rng.randrange(L); cur[x]=cur.get(x,0)+1
    if sum(cur.values())>maxel or prod(m+1 for m in cur.values())>maxstates: continue
    v=ev(cur)
    for step in range(300):
        if time.time()-t0>=secs: break
        n=move(cur)
        if not n or sum(n.values())>maxel or prod(m+1 for m in n.values())>maxstates: continue
        tried+=1; w=ev(n)
        if w[0]>1 or w[2]>=1+al or w[3]>be:
            viol+=1; print('VIOLATION',sorted(n.items()),w)
        if w[0]>=v[0] or rng.random()<0.05: cur,v=n,w
ps=[c[0] for c in cache.values()]
print('hill p',p,'Z_%d'%L,'at most',maxel,'elements, seed',seed,': restarts',restarts,'moves tried',tried,'different decorations evaluated',len(cache),
      '; largest Psi',max(ps),'; with Psi = 1:',sum(1 for x in ps if x==1),'; above 1:',sum(1 for x in ps if x>1),
      '; largest (K_same-1)/kappa',max(c[1] for c in cache.values()),'=',float(max(c[1] for c in cache.values())),'; violations',viol,'; %.0f s'%(time.time()-t0))
