# forms the numbers of the changed sentences again, in integers and fractions
import re, math
from fractions import Fraction as F
EV='/home/agent3/lean/lift-check/even/'
b17=[0,2,2,6,8,22,28,78,96,292,344,1078,1260,4046,4654,15218,17394]
b={i+1:v for i,v in enumerate(b17)}
# the list against T24's "Given" (line breaks out)
t24=re.sub(r'\s+',' ',open(EV+'round24e/t24/result.final.md',encoding='utf-8').read())
print('list of seventeen stands in T24 final:', t24.count(', '.join(map(str,b17))))
rows={}
for line in open(EV+'below/t200/numbers-200-circ.tsv',encoding='utf-8'):
    c=line.rstrip('\n').split('\t')
    if c[0].isdigit(): rows[int(c[0])]=c
print('rows of the circ file:',len(rows),min(rows),max(rows))
for m in range(18,201): b[m]=int(rows[m][3])
assert sorted(b)==list(range(1,201))
Z=lambda m: math.comb(m,m//2) if m%2==0 else 0
M=lambda m: math.comb(m,m//2)
def fails(c): return [m for m in range(1,201) if not b[m]**2*m*10**12 < c**2*4**m]
print('E3 (i) with 997356 failing:',fails(997356),'; with 997355 failing:',fails(997355))
# largest share rounded up to 5 places
def share_up(m,d=5):
    # least k/10^d with b*sqrt(m)/2^m <= k/10^d
    k=0; lo,hi=0,10**d
    while lo<hi:
        mid=(lo+hi)//2
        if b[m]**2*m*10**(2*d) <= mid**2*4**m: hi=mid
        else: lo=mid+1
    return lo
s=max(range(1,201),key=lambda m:F(b[m]**2*m,4**m)); print('largest share at',s,share_up(s))
ev=[m for m in range(2,201,2)]
print('E3 (ii) lower Z<=b failing:',[m for m in ev if not Z(m)<=b[m]],'; upper 4(b-Z)<=Z failing:',[m for m in ev if not 4*(b[m]-Z(m))<=Z(m)])
e=max(ev,key=lambda m:F(b[m]-Z(m),Z(m))); x=F(b[e]-Z(e),Z(e)); print('largest excess at',e,'rounded up',math.ceil(x*10**6),'/10^6')
print('b(m)^2 m < 4^m failing at m<=200:',[m for m in range(1,201) if not b[m]**2*m<4**m])
od=[m for m in range(1,200,2)]
print('5b<=4M failing odd:',[m for m in od if not 5*b[m]<=4*M(m)],'equality at',[m for m in od if 5*b[m]==4*M(m)])
# the constant: (25/16)(2/pi) against the three squares, with pi between two fractions
plo,phi=F(31415926535,10**10),F(31415926536,10**10)
for c in ['0.997356','0.997355','0.99736']:
    cc=F(c)
    print('constant',c,': (25/16)(2/pi) < c^2 for every pi in the bracket:',F(25,16)*2/plo<cc*cc,'; > c^2 for every pi in the bracket:',F(25,16)*2/phi>cc*cc)
for c in ['0.598414','0.598413']:
    cc=F(c); print('constant',c,':',F(9,16)*2/plo<cc*cc, F(9,16)*2/phi>cc*cc)
# Theorem Q's values
tq=[F(1,4),F(3,8),F(1,4),F(11,32),F(7,32),F(39,128)]
print('Theorem Q six values equal b(3..8)/2^m:',[F(b[m],2**m)==tq[m-3] for m in range(3,9)])
print('(3/8)^2*m<1 at m=3..9:',[(m,F(9,64)*m<1) for m in range(3,10)])
print('b(1)=0, b(2)=2, b(4)=Z(4):',b[1]==0,b[2]==2,b[4]==Z(4))
# which m<=17 have b(m) = Z(m) or trivial
print('sizes m<=17 other than 1,2,4:',[m for m in range(1,18) if m not in (1,2,4)])
# the threshold of 0.997355
def below(m,c=997355): 
    z=math.comb(m,m//2); return 25*z*z*m*10**12 < 16*c*c*4**m
for m in (355686,355688,355690,355692): print('threshold: m =',m,'below 0.997355:',below(m))
print('at 355690 below 0.997356:',below(355690,997356))
# monotony: c_(m+2)^2 (m+2) / (c_m^2 m) = (m+1)^2/(m(m+2)) > 1 ; checked as an identity at even m up to 2000
ok=all(F(Z(m+2),4**(m+2))**2*(m+2)/(F(Z(m),4**m)**2*m)==F((m+1)**2,m*(m+2)) for m in range(2,2001,2)); print('ratio identity at even m<=2000:',ok)
# across the parities c_m sqrt m does not rise
c=lambda r:F(M(r),2**r)
print('c_r^2 r rising from r to r+1 at r=200..205:',[(r,c(r+1)**2*(r+1)>c(r)**2*r) for r in range(200,206)])
