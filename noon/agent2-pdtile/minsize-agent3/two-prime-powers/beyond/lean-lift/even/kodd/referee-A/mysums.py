# Referee A: the sums of section 7, from the text's definitions (not from sums.py).
# Patterns: finite nonempty sets of odd primes, a rank j_p >= 1 for each.
# G = max_p (1 + (j_p-1)(p-1)),  omega = 2^-(G-1) * prod f_p,  f_p = 2^-(p-2).
# Identity used here: 2^-(G-1) = sum_{t >= G} 2^-t, so
#   sum over patterns of omega = sum_{t>=1} 2^-t * F(t),  F(t) = sum over patterns with G <= t of prod f_p
#                                                              = prod_p (1 + J(p,t) f_p) - 1,
#   J(p,t) = #{ j >= 1 : 1 + (j-1)(p-1) <= t }.
from fractions import Fraction as Fr
import sys
def primes_upto(n):
    s=[True]*(n+1); s[0]=s[1]=False
    for i in range(2,int(n**0.5)+1):
        if s[i]:
            for j in range(i*i,n+1,i): s[j]=False
    return [i for i in range(3,n+1) if s[i]]
PMAX=211; TMAX=320
PR=primes_upto(PMAX)
def f(p): return Fr(1,2**(p-2))
def J(p,t):
    # number of j>=1 with 1+(j-1)(p-1) <= t
    if t<1: return 0
    return 1+(t-1)//(p-1)
def total(primes, upper=True):
    # sum_{t=1..TMAX} 2^-t F(t) (+ rigorous upper allowances when upper=True)
    tot=Fr(0)
    for t in range(1,TMAX+1):
        prod=Fr(1)
        for p in primes:
            prod*= 1+J(p,t)*f(p)
        if upper:
            # primes above PMAX: J<=t, sum_{odd n>PMAX} 2^-(n-2) <= 2^-(PMAX) * (4/3)*... crude: sum_{n>=PMAX+2, odd} 2^-(n-2) = 2^-PMAX*(4/3)
            # product over them <= exp(t * that) <= 1 + 2*t*that  (argument tiny)
            extra = Fr(4,3)*Fr(1,2**PMAX)*t
            prod*= 1+2*extra
        tot+= Fr(1,2**t)*(prod-1)
    if upper:
        # tail t > TMAX: F(t)+1 <= exp( sum_p f_p*(1+(t-1)/(p-1)) ) <= exp(0.67 + 0.29 t)  (sum f_p < 0.6588, sum f_p/(p-1) < 0.2867)
        # 2^-t * e^{0.29 t} = e^{-(0.6931-0.29)t} <= e^{-0.40 t};  sum_{t>TMAX} <= e^{0.67} e^{-0.40 TMAX} / (1-e^{-0.40}) < 10 * e^{-0.4*TMAX}
        # e^{-0.4*320} = e^{-128} < 10^-55
        tot+= Fr(1,10**50)
    return tot
allp = total(PR); allp_lo = total(PR,False)
no3  = total([p for p in PR if p!=3]); no3_lo = total([p for p in PR if p!=3],False)
# prime power patterns: sum_j 2^-((j-1)(p-1)) f_p = f_p/(1-2^-(p-1))
def pp(primes): return sum(f(p)/(1-Fr(1,2**(p-1))) for p in primes)
pp_all_lo = pp(PR); pp_no3_lo = pp([p for p in PR if p!=3])
# upper allowance for primes > PMAX in pp sums: < 2 * 2^-PMAX
eps = Fr(2,2**PMAX)
A5_lo = sum(f(p) for p in PR if p>=5); A5_hi = A5_lo+eps
H_lo = sum(Fr(1,2)*Fr(1,4**(p-2))/(2**(p-1)-1) for p in PR if p>=5); H_hi=H_lo+eps
corrS_lo = Fr(1,2)*sum(f(p)*f(q) for i,p in enumerate(PR) for q in PR[i+1:] if p>=5)
prod=Fr(1)
for p in PR:
    if p>=5: prod*=1+f(p)
corrM0_lo = Fr(1,4)*(prod-1)
C_all_hi = allp - pp_all_lo          # upper: all (upper) minus prime powers (lower)
C_all_lo = allp_lo - pp_all_lo - eps
C0_hi = no3 - pp_no3_lo
C0_lo = no3_lo - pp_no3_lo - eps
def d(x,n=12): return f"{float(x):.{n}f}"
print("all patterns        upper", d(allp), " lower", d(allp_lo))
print("minus 2/3           upper", d(allp-Fr(2,3)))
print("S0 (without 3)      upper", d(no3), " lower", d(no3_lo))
print("A5                  upper", d(A5_hi), " lower", d(A5_lo))
print("C_all               upper", d(C_all_hi), " lower", d(C_all_lo))
print("C_0                 upper", d(C0_hi), " lower", d(C0_lo))
print("H                   upper", d(H_hi), " lower", d(H_lo))
print("corr_S              lower", d(corrS_lo))
print("corr_M0             lower", d(corrM0_lo))
N = A5_hi + C0_hi
S11 = Fr(1,2)+A5_hi+H_hi+C0_hi-corrS_lo
S11_lo = Fr(1,2)+A5_lo+H_lo+C0_lo-corrS_lo-eps
S1n = Fr(3,8)+A5_hi+C0_hi+no3/2
OO = Fr(53,144)+A5_hi+C_all_hi
M0 = Fr(7,18)+A5_hi+C_all_hi-corrM0_lo
M2 = Fr(7,36)+A5_hi+C_all_hi
E0 = Fr(1,4)+A5_hi+C_all_hi
EE = Fr(1,8)+A5_hi+C_all_hi
for nm,x,claim in [("N",N,"0.163462"),("S11",S11,"0.661843"),("S1n",S1n,"0.624608"),("OO",OO,"0.656564"),("M0",M0,"0.636638"),("M2",M2,"0.482953"),("E0",E0,"0.538508"),("EE",EE,"0.413508")]:
    print(f"shape {nm:4s} upper {d(x)}  claimed < {claim}  ok={x<Fr(claim)}")
print("S11 lower value of the same expression", d(S11_lo))
print("(1.3) alone for S1n: ", d(Fr(3,8)+A5_hi+C_all_hi))
print("composite without 3 other than p*q (C0 - corrS):", d(C0_hi-corrS_lo))
print("second form: 1/2+A5+H+C0 =", d(Fr(1,2)+A5_hi+H_hi+C0_hi))
print("brief's road 1/2 + (all - 2/3) =", d(Fr(1,2)+allp-Fr(2,3)))
