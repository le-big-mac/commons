"""The table of inequalities for ALL pairs of even layer sizes (role W3).  Exact fractions.
For a divided decoration D of shape (1b) with layer sizes (n1, n2) and K_same(D') - 1 <= kappa:
  route R (Theorem R + Lemma G):  K_same(D) - 1 <= R(kappa) = t1 + U + c1 c2 kappa + g (1 + kappa),
                                   g = x1 c2 + c1 x2 + x1 x2
  route P (Theorem P):            K_same(D) - 1 <= Phi(n1,n2) + U + U2      (no kappa)
  U = U_1* if n1, n2 <= 4, else U_1 (or the hypothetical U given on the command line)
kappa* = the least kappa >= 0.176773 (e2) with  min(R(kappa), P) <= kappa  for every pair.
usage: table2.py inputs[A|B|H:h] routes[R|P|RP] N [Uall] [full]
"""
import sys
from fractions import Fraction as Fr
from layer import *
which=sys.argv[1]; routes=sys.argv[2]; N=int(sys.argv[3])
Uall=Fr(sys.argv[4]) if len(sys.argv)>4 and sys.argv[4]!='-' else None
full=len(sys.argv)>5
HX=None
if which.startswith('H:'):
    h=Fr(which[2:]); HX=lambda n: Fr(0) if n<=4 else (Fr(1,32) if n in (6,8) and h*c(n)>Fr(1,32) else h*c(n))
CX={}
if which.startswith("C:"):
    for item in which[2:].split(","):
        a,b=item.split("="); CX[int(a)]=Fr(b)
def Xn(n):
    if HX: return HX(n)
    if which.startswith("C:"): return min(CX[n],X(n,"B")) if n in CX else X(n,"B")
    return X(n,which)
def Uof(n1,n2):
    if max(n1,n2)<=4: return U1S if Uall is None else min(U1S,Uall)
    return U1 if Uall is None else Uall
A6=Fr(1,6)
def Phi_parts(tt,c1,c2,y1,y2):
    h1,h2=min(Fr(1,4),c1),min(Fr(1,4),c2)
    return tt+A6*(c1*c2+y1*y2)+(1+A6)*(max(h1*y2+y1*c2,c1*y2+y1*h2)+y1*y2)
def row(n1,n2):
    c1,c2=c(n1),c(n2); x1,x2=Xn(n1),Xn(n2); tt=t1(n1,n2)
    return dict(t=tt,U=Uof(n1,n2),cc=c1*c2,g=x1*c2+c1*x2+x1*x2,Phi=Phi_parts(tt,c1,c2,xi(n1),xi(n2)))
cN=c(N); XINF=(XI_ALL+WP_INF) if not HX else max(Xn(n) for n in range(6,N+1,2))
def row_inf(n1):
    """n2 > N (and n1 > N too if n1 is None): c_{n2} <= c_N, x_{n2} <= XINF, xi <= 309/8192, t1 <= c_N (1 - c_{n1})"""
    if n1 is None: c1,x1,y1,tt=cN,XINF,XI_ALL,cN
    else: c1,x1,y1,tt=c(n1),Xn(n1),xi(n1),cN*(1-c(n1))
    c2,x2,y2=cN,XINF,XI_ALL
    return dict(t=tt,U=(U1 if Uall is None else Uall),cc=c1*c2,g=x1*c2+c1*x2+x1*x2,Phi=Phi_parts(tt,c1,c2,y1,y2))
ROWS={(a,b):row(a,b) for a in range(2,N+1,2) for b in range(a,N+1,2)}
ROWS.update({(a,'>%d'%N):row_inf(a) for a in range(2,N+1,2)}); ROWS[('>%d'%N,'>%d'%N)]=row_inf(None)
def Rv(p,k): return p['t']+p['U']+p['cc']*k+p['g']*(1+k)
def Pv(p): return p['Phi']+p['U']+U2
def rho(p,k):
    if routes=='R': return min(Rv(p,k),K1B)
    if routes=='P': return min(Pv(p),K1B)
    return min(Rv(p,k),Pv(p),K1B)
kap=Fr(248953,10**6)       # Theorem K
for it in range(500):
    r,key=max((rho(p,kap),str(k)) for k,p in ROWS.items())
    new=max(KE2,r); new=Fr(int(new*10**12)+1,10**12)
    if new>=kap: break
    kap=new
print('inputs %s, routes %s, exact pairs up to N = %d, U for layers above four: %s'%(which,routes,N,'U_1 = %.9f'%float(U1) if Uall is None else '%.9f (hypothesis)'%float(Uall)))
chk=max(rho(p,kap) for p in ROWS.values()); assert it==0 or (chk<=kap and kap>=KE2), "not a post-fixed point"
print("kappa* < %.6f   K_even < %.6f   binding pair %s   (%d steps down from Theorem K); checked: max over all rows of min(R(kappa*),P) = %.9f <= kappa* = %.9f"%(float(kap)+1e-6,1+float(kap)+1e-6,key,it,float(chk),float(kap)))
def own(p):
    """the pair's own bound: least kappa with min(R(kappa),P) <= kappa when the inner decoration is bounded by kappa* """
    return rho(p,kap)
lst=sorted(ROWS.items(),key=lambda kv:-rho(kv[1],kap))
print('pair          t1        U         c1c2      g=P(G)bd  Phi       R(kappa*) P         min       R own fixed point')
def line(k,p):
    fp=(p['t']+p['U']+p['g'])/(1-p['cc']-p['g'])
    return '%-12s  %.6f  %.6f  %.6f  %.6f  %.6f  %.6f  %.6f  %.6f  %.6f'%(str(k).replace("'",''),float(p['t']),float(p['U']),float(p['cc']),float(p['g']),float(p['Phi']),float(Rv(p,kap)),float(Pv(p)),float(rho(p,kap)),float(fp))
for k,p in lst[:14]: print(line(k,p))
print('largest over the rows with a size above N: %.6f'%max(float(rho(p,kap)) for k,p in ROWS.items() if isinstance(k[1],str)))
nR=sum(1 for k,p in ROWS.items() if Rv(p,kap)<=Pv(p)); print('pairs (with the rows above N) where route R is the smaller: %d of %d'%(nR,len(ROWS)))
bad=[k for k,p in ROWS.items() if (p['t']+p['U']+p['g'])/(1-p['cc']-p['g'])>Fr(4,3)*(Fr(1,8)+Uof(2,2))+Fr(1,10**9)]
print('pairs whose route-R fixed point is above that of pairs, (4/3)(1/8+U) = %.6f: %d'%(float(Fr(4,3)*(Fr(1,8)+Uof(2,2))),len(bad)), [str(k).replace("'",'') for k in bad][:40])
if full:
    print('ALL ROWS (n1 <= n2):')
    for k,p in ROWS.items(): print(line(k,p))
