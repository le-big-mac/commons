"""The table of the recursion for ALL pairs of even layer sizes (role W3).  Exact fractions.
For a pair (n1,n2), with K' - 1 <= kappa for the inner decoration:
  V1 (plain recursion, Theorem R + Lemma L):   rho = t1 + U + c1 c2 kappa + gamma (1 + kappa)
  V2 (hybrid, Theorem R'):                     rho = t1 + U + c1 c2 kappa + min( gamma (1+kappa), gamma3 * 7/6 + U2 )
  both capped by the combination text's 0.247776 for shape (1b).
  gamma  = x1 c2 + c1 x2 + x1 x2   (x = bound for 'flat at some d with 9 | d, sum != 0', every odd modulus)
  gamma3 = the same with xi (flat at some power of 3)
  U = U_1* if n1, n2 <= 4, else U_1 (or the hypothetical U of the run).
usage: table.py which[A|B|B0|H:<file>] version[V1|V2] N [Uall]
"""
import sys
from fractions import Fraction as Fr
from layer import *
which=sys.argv[1]; ver=sys.argv[2]; N=int(sys.argv[3]); Uall=Fr(sys.argv[4]) if len(sys.argv)>4 else None
HX=None
if which.startswith('H:'):           # hypothetical x_n = h * c_n
    h=Fr(which[2:]); HX=lambda n: Fr(0) if n<=4 else h*c(n)
def Xn(n): return HX(n) if HX else X(n,which)
def Usmall(n1,n2):
    if Uall is not None: return min(Uall,U1S) if max(n1,n2)<=4 else Uall
    return U1S if max(n1,n2)<=4 else U1
CAP=K1B
def parts(n1,n2):
    c1,c2=c(n1),c(n2); x1,x2=Xn(n1),Xn(n2); y1,y2=xi(n1),xi(n2)
    if HX: y1,y2=min(y1,x1),min(y2,x2)
    g=x1*c2+c1*x2+x1*x2; g3=y1*c2+c1*y2+y1*y2
    return t1(n1,n2),Usmall(n1,n2),c1*c2,g,g3
def rho_from(p,kap):
    t,U,cc,g,g3=p
    r=t+U+cc*kap+g*(1+kap)
    if ver=='V2': r=min(r,t+U+cc*kap+g3*Fr(7,6)+U2)
    return min(r,CAP)
PARTS={(a,b):parts(a,b) for a in range(2,N+1,2) for b in range(a,N+1,2)}
# rows at infinity: n2 > N, n1 <= N;  and both > N.  Uniform bounds: c_{n2} <= c_N, x_{n2} <= XINF, xi <= 309/8192,
# t1 <= max_{w != 0} P_{n2}(w) * (1 - c_{n1}) <= c_N (1 - c_{n1})
cN=c(N); XINF=(XI_ALL+WP_INF) if not HX else Xn(N); YINF=XI_ALL if not HX else min(XI_ALL,Xn(N))
def parts_inf(n1):
    if n1 is None: c1,x1,y1=cN,XINF,YINF; t=cN
    else: c1,x1,y1=c(n1),Xn(n1),xi(n1); t=cN*(1-c1)
    if HX and n1 is not None: y1=min(y1,x1)
    c2,x2,y2=cN,XINF,YINF
    g=x1*c2+c1*x2+x1*x2; g3=y1*c2+c1*y2+y1*y2
    return t,(Uall if Uall is not None else U1),c1*c2,g,g3
PINF={n1:parts_inf(n1) for n1 in list(range(2,N+1,2))+[None]}
def sup_rho(kap):
    best=None
    for k,p in PARTS.items():
        r=rho_from(p,kap)
        if best is None or r>best[0]: best=(r,k)
    for k,p in PINF.items():
        r=rho_from(p,kap)
        if r>best[0]: best=(r,('inf',k))
    return best
# iterate downward from Theorem K's bound; each kappa_j is a valid bound (monotone)
kap=Fr(248953,10**6)
for it in range(200):
    r,k=sup_rho(kap); new=max(KE2,r)
    # keep the fractions small: round UP to 12 places
    new=Fr(int(new*10**12)+1,10**12)
    if new>=kap: break
    kap=new
print('inputs %s, accounting %s, exact pairs up to N = %d, U for larger layers = %s'%(which,ver,N,('%.7f'%float(Uall)) if Uall is not None else 'U_1 = %.6f'%float(U1)))
print('kappa* <= %.6f  (K_even <= %.6f); binding: %s after %d steps'%(float(kap)+5e-7,1+float(kap)+5e-7,k,it))
# the table at kappa*: the worst pairs, and the fixed point of each pair alone
rows=[]
for k2,p in list(PARTS.items())+[(('inf',a),b) for a,b in PINF.items()]:
    t,U,cc,g,g3=p
    r=rho_from(p,kap)
    # own fixed point of the pair (if every inner decoration had the same sizes), uncapped
    f1=(t+U+g)/(1-cc-g)
    f2=min(f1,(t+U+g3*Fr(7,6)+U2)/(1-cc)) if ver=='V2' else f1
    rows.append((r,k2,t,U,cc,g,g3,f2))
rows.sort(key=lambda z:-z[0])
print('the 16 largest rho at kappa* (pair; t1; U; c1c2; gamma; gamma3; rho(kappa*); own fixed point):')
for r,k2,t,U,cc,g,g3,f2 in rows[:16]:
    print('  %-12s t1=%.6f U=%.6f cc=%.6f g=%.6f g3=%.6f  rho=%.6f  own=%.6f'%(str(k2),float(t),float(U),float(cc),float(g),float(g3),float(r),float(f2)))
print('rows at infinity (n2 > N): largest rho = %.6f at n1 = %s'%max((float(rho_from(p,kap)),str(a)) for a,p in PINF.items()))
small=[(2,2),(2,4),(4,4),(2,6),(4,6),(6,6),(2,8),(4,8),(6,8),(8,8),(2,10),(6,10),(10,10),(2,12),(12,12),(2,14),(14,14),(2,16),(16,16),(2,20),(20,20),(2,26),(26,26),(2,40),(40,40)]
print('selected pairs:')
for k2 in small:
    if k2 in PARTS:
        t,U,cc,g,g3=PARTS[k2]; f1=(t+U+g)/(1-cc-g); f2=min(f1,(t+U+g3*Fr(7,6)+U2)/(1-cc)) if ver=='V2' else f1
        print('  %-9s t1=%-14s=%.6f U=%.6f c1c2=%.6f gamma=%.6f gamma3=%.6f rho(kappa*)=%.6f own fixed point=%.6f'%(str(k2),t,float(t),float(U),float(cc),float(g),float(g3),float(rho_from(PARTS[k2],kap)),float(f2)))
