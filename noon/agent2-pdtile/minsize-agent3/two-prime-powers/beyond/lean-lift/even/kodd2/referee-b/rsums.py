# Referee's recomputation of the numbers (exact fractions, own tails).  Nothing imported from the author's folder.
from fractions import Fraction as Fr
from math import comb
import sys
def primes_upto(n):
    s=[True]*(n+1); s[0]=s[1]=False
    for i in range(2,int(n**0.5)+1):
        if s[i]:
            for j in range(i*i,n+1,i): s[j]=False
    return [i for i in range(n+1) if s[i]]
P=199
PR=[p for p in primes_upto(P) if p>=5]
f=lambda p: Fr(1,2**(p-2))
TP=Fr(4,3)*Fr(1,2**P)          # sum over odd n >= P+2 of 2^-(n-2)  (covers all primes > P)
# --- h(p,q): sum over rank vectors (jp,jq) != (1,1) of 2^-(G-1), G-1 = max((jp-1)(p-1),(jq-1)(q-1))
def h(p,q,N=80):
    a,b=p-1,q-1
    s=Fr(0)
    for j in range(N):
        for k in range(N):
            if (j,k)!=(0,0): s+=Fr(1,2**max(a*j,b*k))
    # tail: pairs with j>=N or k>=N.  sum_{j>=N} sum_k 2^-max(aj,bk) <= sum_{j>=N} (number of k with bk<=aj)*2^-aj + sum_{bk>aj}2^-bk
    #   <= sum_{j>=N} ( (aj/b+1) + 2 ) 2^-aj ; same with roles exchanged.  crude: <= sum_{j>=N} (aj+3) 2^-aj + sum_{k>=N} (bk+3) 2^-bk
    t=Fr(0)
    for (c,) in ((a,),(b,)):
        # sum_{j>=N} (c j+3) 2^{-c j} <= (cN+3) 2^{-cN} * sum_{i>=0} (1+i) 2^{-c i} <= (cN+3) 2^{-cN} * 4   (c>=4)
        t+=Fr((c*N+3)*4,2**(c*N))
    return s,s+t
lo,hi=h(5,7)
print("h(5,7) in [%.15f, %.15f]"%(float(lo),float(hi)), " 1/4+h <",float(Fr(1,4)+hi)," 9/32+h <",float(Fr(9,32)+hi), " < 1/2:", Fr(9,32)+hi<Fr(1,2), " h<0.1031:",hi<Fr(1031,10000))
for (p,q) in ((5,11),(7,11),(5,13),(7,13),(11,13)):
    lo2,hi2=h(p,q); print("h(%d,%d) < %.12f"%(p,q,float(hi2)), " <= h(5,7):",hi2<=lo)
# --- A_5, H, pairs
A5_lo=sum(f(p) for p in PR); A5_hi=A5_lo+TP
hp=lambda p: Fr(1,2)*Fr(1,4**(p-2))/(2**(p-1)-1)
H_lo=sum(hp(p) for p in PR); H_hi=H_lo+TP   # h_p < f_p
pairs_lo=sum(f(p)*f(q) for i,p in enumerate(PR) for q in PR[i+1:])
pairs_hi=pairs_lo+A5_hi*TP
print("A_5 in [%.12f, %.12f]"%(float(A5_lo),float(A5_hi)))
print("H   in [%.12f, %.12f]"%(float(H_lo),float(H_hi)))
print("pairs in [%.12f, %.12f]  half: [%.12f, %.12f]"%(float(pairs_lo),float(pairs_hi),float(pairs_lo/2),float(pairs_hi/2)))
# --- sums over patterns: W_k = sum over patterns (without 3) with >= k primes of 2^-(G-1) prod f_p
GMAX=401
def J(p,g): return 1+(g-1)//(p-1)
def esym012(xs):
    e0,e1,e2=Fr(1),Fr(0),Fr(0); prod=Fr(1)
    for x in xs:
        e2+=e1*x; e1+=x; prod*=(1+x)
    return prod,e1,e2
C0_lo=C0_hi=C3_lo=C3_hi=Fr(0)
sq3_lo=Fr(0)
# upper bound for exp(t)-1 for tiny t>=0:  <= 2t when t<=1
for g in range(1,GMAX+1,2):
    xs=[J(p,g)*f(p) for p in PR]
    prod,e1,e2=esym012(xs)
    wt=Fr(3,4)*Fr(1,2**(g-1))
    t=(1+Fr(g-1,P))*TP      # bound for the sum of x_p over primes > P
    assert t<1
    extra=2*t*prod          # (e^t - 1) * prod(small)
    C0_lo+=wt*(prod-1-e1);      C0_hi+=wt*(prod-1-e1+extra)
    C3_lo+=wt*(prod-1-e1-e2);   C3_hi+=wt*(prod-1-e1-e2+extra)
# tail g > GMAX: terms <= (3/4) 2^-(g-1) * exp(A5 + (g-1) c), c = sum f_p/(p-1)
c_hi=sum(f(p)/(p-1) for p in PR)+TP
assert A5_hi<Fr(16,100) and c_hi<Fr(37,1000)
# exp(0.16) < 1.1736 ; exp(0.037) < 1.0377 ; so each term <= 0.75*1.1736*(1.0377/2)^(g-1); ratio for g -> g+2 is < 0.27
rat=(Fr(10377,10000)/2)
tail=Fr(3,4)*Fr(11736,10000)*rat**(GMAX+1)/(1-rat**2)
C0_hi+=tail; C3_hi+=tail
print("tail in g beyond %d: < %.3e"%(GMAX,float(tail)))
print("C_0 in [%.12f, %.12f]"%(float(C0_lo),float(C0_hi)))
print("C_3 in [%.6e, %.6e]"%(float(C3_lo),float(C3_hi)))
# squarefree part of C_3: prod(1+f_p) -1 - e1 - e2
prod,e1,e2=esym012([f(p) for p in PR])
sq3_lo=prod-1-e1-e2; sq3_hi=sq3_lo+2*TP*prod
print("squarefree part of C_3 in [%.6e, %.6e]; rank>=2 part of C_3 < %.6e, > %.6e"%(float(sq3_lo),float(sq3_hi),float(C3_hi-sq3_lo),float(C3_lo-sq3_hi)))
two_rank2_hi=C0_hi-C3_lo-pairs_lo
print("two primes exactly, some rank>=2: C_0 - C_3 - pairs < %.12f (lower %.12f)"%(float(two_rank2_hi),float(C0_lo-C3_hi-pairs_hi)))
half=Fr(1,2)
textS=half+A5_hi+H_hi+C0_hi-pairs_lo/2
five=half+A5_hi+H_hi+pairs_hi/2+C3_hi
six=half+A5_hi+pairs_hi/2+C3_hi
sqf=half+(prod+2*TP*prod)-1-pairs_lo/2
print("text's (S11): < %.12f  (lower %.12f)"%(float(textS),float(half+A5_lo+H_lo+C0_lo-pairs_hi/2)))
print("(5): 1/2+A5+H+pairs/2+C3 < %.12f (lower %.12f);  < 0.661416955: %s ; < 0.661417: %s"%(float(five),float(half+A5_lo+H_lo+pairs_lo/2+C3_lo),five<Fr(661416955,10**9),five<Fr(661417,10**6)))
print("(6): 1/2+A5+pairs/2+C3 < %.12f (lower %.12f); < 0.660888369: %s ; < 0.6609: %s"%(float(six),float(half+A5_lo+pairs_lo/2+C3_lo),six<Fr(660888369,10**9),six<Fr(6609,10**4)))
print("squarefree: 1/2+prod(1+f_p)-1-pairs/2 < %.12f ; < 0.660887297186: %s ; (6) minus it: %.6e"%(float(sqf),sqf<Fr(660887297186,10**12),float(six-sqf)))
print("C_0 - corr_S (text 0.002583937): %.12f ; pairs/2 + C_3: %.12f ; gain %.12f"%(float(C0_hi-pairs_lo/2),float(pairs_hi/2+C3_hi),float(C0_hi-pairs_lo/2-(pairs_hi/2+C3_hi))))
# sqrt(2/pi) < 0.797884561 : check (0.797884561)^2 * pi > 2 using pi > 3.14159265358
s=Fr(797884561,10**9)
print("0.797884561^2*3.14159265358 > 2:", s*s*Fr(314159265358,10**11)>2, " products: %.9f %.9f"%(float(s*five),float(s*six)), s*five<Fr(527735,10**6))
