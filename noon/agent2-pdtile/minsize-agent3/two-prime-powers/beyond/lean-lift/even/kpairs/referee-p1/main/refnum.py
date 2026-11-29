# Referee's recomputation of the one-variable facts, the tables and the constants of Lemma X / Theorem 1 (exact fractions).
from fractions import Fraction as Fr
from math import comb
from itertools import combinations_with_replacement as cwr
import sys
def P(n,w):
    if (n+w)%2 or abs(w)>n: return Fr(0)
    return Fr(comb(n,(n+w)//2),2**n)
def p0(n): return P(n,0)
def c(n): return max(P(n,w) for w in range(-n,n+1))
def E(k,n): return sum(P(n,w)**k for w in range(-n,n+1) if w!=0)
def kappa(p): return Fr(2,2**(p-1)*(2**(p-1)-1))
NMAX=400
bad=0
# (V1)
for n in range(0,NMAX,2):
    if p0(n+2)!=p0(n)*Fr(n+1,n+2): bad+=1; print('V1 fails',n)
print('V1 values',p0(2),p0(4),p0(6),p0(10), 'ok to',NMAX)
# (V2)
for n in range(2,NMAX,2):
    m=max(P(n,w) for w in range(-n,n+1) if w!=0)
    if m!=P(n,2) or P(n,2)!=p0(n)*Fr(n,n+2): bad+=1; print('V2a fails',n)
    if P(n+2,2)!=P(n,2)*Fr((n+2)*(n+1),(n+4)*n) or P(n+2,2)>P(n,2): bad+=1; print('V2b fails',n)
print('V2 values',P(2,2),P(4,2),P(6,2),P(10,2),P(14,2))
# (V3)
for n in range(1,NMAX,2):
    if c(n+2)!=c(n)*Fr(n+2,n+3): bad+=1; print('V3 fails',n)
print('V3 values',c(1),c(5), 'max c_n n>=1:',max(c(n) for n in range(1,60)))
# (V4)
e3=[(m,E(3,m)) for m in range(2,NMAX+1,2)]
mx=max(e3,key=lambda t:t[1]); print('V4 max E3 at',mx[0],mx[1],'E3(2)=',E(3,2),'E3(4)=',E(3,4))
print('V4 tail: p0(20)^2=',p0(20)**2,'<65/2048?',p0(20)**2<Fr(65,2048), ' largest m<=18 over 65/2048:',[m for m,v in e3 if v>Fr(65,2048)])
# tail argument check: E3(m) <= maxP^2 * sum <= P_m(2)^2 <= p0(m)^2 (author uses p0(m)^2)
# (V5)
e4=[(m,E(4,m)) for m in range(6,NMAX+1,2)]
mx=max(e4,key=lambda t:t[1]); print('V5 max E4 (n>=6) at',mx[0],mx[1],'=',float(mx[1]))
print('V5 tail: P14(2)^3=',float(P(14,2)**3),'<E4(6)?',P(14,2)**3<E(4,6),'E4(8,10,12)/E4(6)=',[float(E(4,m)/E(4,6)) for m in (8,10,12)])
print('E4(2),E4(4) vs E4(6):',float(E(4,2)),float(E(4,4)),float(E(4,6)))
# kappa
for p in (5,7,11,13):
    k=kappa(p); print('kappa',p,k,'check (kappa):',k*(1-Fr(1,2**(p-1)))==2*Fr(1,4**(p-1)))
# G_p(n)
for p in (5,7,11,13,17,19):
    al=kappa(p)
    eqs=[];worst=None
    for n in range(0,202,2):
        G=E(p-1,n)+al*p0(n)**(p-1)
        if G>al: bad+=1; print('G fails',p,n)
        if G==al: eqs.append(n)
        elif worst is None or G>worst[1]: worst=(n,G)
    print('G_p<=kappa p=%d: equality at'%p,eqs,'next largest at n=%d ratio %.6f'%(worst[0],float(worst[1]/al)))
# the sub-case bound for n>=6: 25961/32768+625/65536
print('n>=6 bound',float(Fr(25961,32768)+Fr(625,65536)),' E4(6)=',E(4,6),' 256*E4(6)/2=',256*E(4,6)/2)
# Phi for p=5
def xi(p,n):
    if n<p or (n%2==0 and n<2*p): return Fr(0)
    return Fr(1,2**(p-1)) if n%2 else Fr(1,4**(p-1))
def Phi(p,ns):
    al=kappa(p)
    e=Fr(0)
    for w in range(-min(ns),min(ns)+1):
        if w==0: continue
        t=Fr(1)
        for n in ns: t*=P(n,w)
        e+=t
    z=Fr(1); zz=Fr(1)
    for n in ns: z*=p0(n); zz*=p0(n)+xi(p,n)
    return e+al*z+(1+al)*(zz-z)
al=kappa(5)
rows=[]
for ns in cwr((0,2,4,6,8),4):
    rows.append((Phi(5,ns)/al,ns))
rows.sort(reverse=True)
print('p=5 rows:',len(rows),' above alpha:',sum(1 for r in rows if r[0]>1),' equal:',[r[1] for r in rows if r[0]==1])
for r in rows[:8]: print('   ',r[1],r[0],float(r[0]))
mxs=int(sys.argv[1]) if len(sys.argv)>1 else 40
cnt=0;viol=0;eq=[];best10=None
for ns in cwr(range(0,mxs+1,2),4):
    v=Phi(5,ns)/al; cnt+=1
    if v>1: viol+=1; print('PHI VIOLATION',ns,v)
    if v==1: eq.append(ns)
    if max(ns)>=10 and (best10 is None or v>best10[0]): best10=(v,ns)
print('p=5 quadruples even sizes <=%d:'%mxs,cnt,'violations',viol,'equalities',eq,'largest with a size>=10:',best10[1],float(best10[0]))
# p=7 sextuples even <=14
al7=kappa(7);cnt=0;viol=0;eq=[];vals=[]
for ns in cwr(range(0,15,2),6):
    v=Phi(7,ns)/al7; cnt+=1
    if v>1: viol+=1; print('PHI7 VIOLATION',ns,v)
    if v==1: eq.append(ns)
    else: vals.append((v,ns))
vals.sort(reverse=True)
print('p=7 sextuples even sizes <=14:',cnt,'violations',viol,'equalities',eq,'next:',vals[0][1],vals[0][0])
# p=7 with a class >= 14 : sizes to 20
cnt=0;viol=0;best=None
for ns in cwr(range(0,21,2),6):
    if max(ns)<14: continue
    v=Phi(7,ns)/al7; cnt+=1
    if v>1: viol+=1; print('PHI7 VIOLATION',ns,v)
    if best is None or v>best[0]: best=(v,ns)
print('p=7 sextuples even sizes <=20 with a class>=14:',cnt,'violations',viol,'largest',best[1],float(best[0]))
# constants of case (ii)
print('6825/4096/2=',float(Fr(6825,4096)/2),' (105/512)*256*(65/2048)=',Fr(105,512)*256*Fr(65,2048))
print('2^-3*63/256=',float(Fr(63,256)/8),' (1+1/120)/16=',float(Fr(121,120)/16))
hand=(Fr(6825,4096)*Fr(1,256)+al*Fr(1,8)*Fr(63,256)+(1+al)*Fr(1,256)*Fr(1,8))
print('p=5 hand bound all>=2:',hand,float(hand/al),' claimed 114151/15728640:',hand==Fr(114151,15728640))
hand0=al*Fr(1,4)+(1+al)*Fr(1,256); print('p=5 with an empty class (as text: 1/4 and xi_e):',hand0,float(hand0/al),' claimed 23/3840 =',float(Fr(23,3840)/al))
hand0b=al*Fr(63,256)+(1+al)*Fr(1,256); print('   with 63/256:',hand0b,float(hand0b/al))
print('bad count',bad)
