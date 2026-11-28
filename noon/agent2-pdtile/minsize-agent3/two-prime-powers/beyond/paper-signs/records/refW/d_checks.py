from fractions import Fraction as F
from math import comb, isqrt
# 1. Theorem C against the trivial bound and against the paper's own shares
def first_m(c, share):  # least m with c/sqrt(m) < share  <=>  m > (c/share)^2
    x = (F(c)/share)**2
    m = int(x)+1
    return x, m
print("12/sqrt m < 1      : m >", *first_m(12, F(1)))
print("6/sqrt m  < 1      : m >", *first_m(6, F(1)))
print("12/sqrt m < 15/16  : m >", float(first_m(12, F(15,16))[0]), first_m(12, F(15,16))[1])
print("6/sqrt m  < 15/16  : m >", float(first_m(6, F(15,16))[0]), first_m(6, F(15,16))[1])
print("6/sqrt m  < 0.84448: m >", float(first_m(6, F(84448,100000))[0]), first_m(6, F(84448,100000))[1])
# equality at m=144, m=36
print("12/sqrt(144) =", F(12, isqrt(144)), " 6/sqrt(36) =", F(6, isqrt(36)))
# 2. m copies of one element: bad signings = signings with sum 0 (brute force small m, n irrelevant)
from itertools import product
for m in range(1, 13):
    cnt = sum(1 for e in product((1,-1), repeat=m) if sum(e) == 0)
    assert cnt == (comb(m, m//2) if m % 2 == 0 else 0), m
print("m copies of one element: #bad = C(m,m/2) for even m, 0 for odd m, checked m=1..12")
# central share times sqrt m
from math import sqrt, pi
print("sqrt(2/pi) =", sqrt(2/pi))
for m in (10, 100, 1000):
    print(m, comb(m, m//2)/2**m*sqrt(m))
# 3. shares of thm:Aodd and thm:A(c) quoted in my report
print("1-5/8,1-13/16,1-119/128,1-245/256,1-1001/1024 =", [1-F(5,8),1-F(13,16),1-F(119,128),1-F(245,256),1-F(1001,1024)])
print("17/16 - 429/2048 =", F(17,16)-F(429,2048), " 11/16+1/4 =", F(11,16)+F(1,4), " 5/16-1/4 =", F(5,16)-F(1,4))
# 4. pair a,b: brute force Theorem A statement for m<=2 and small n, plus Theorem B for small cases, via exact cyclotomic test
import sympy as sp
X = sp.symbols('X')
def bad_on(exps, eps, n):
    S = sp.Poly(sum(s*X**e for s, e in zip(eps, exps)), X, domain='ZZ')
    for d in sp.divisors(n):
        if S.is_zero or S.rem(sp.Poly(sp.cyclotomic_poly(d, X), X, domain='ZZ')).is_zero:
            return True
    return False
def nbad(exps, n):
    return sum(1 for eps in product((1,-1), repeat=len(exps)) if bad_on(exps, eps, n))
import itertools
viol = 0; cases = 0
for n in range(1, 13):
    K = 0
    while n % 2**(K+1) == 0: K += 1
    npr = n // 2**K
    for m in (1, 2, 3):
        for exps in itertools.combinations_with_replacement(range(n), m):
            cases += 1
            b = nbad(exps, n)
            exceptional = (m == 2 and (exps[0]-exps[1]) % 2**K != 0)
            if exceptional != (b == 2**m): viol += 1
            b2 = nbad([e % npr for e in exps], npr)
            if b > 2*b2: viol += 1
print("Theorems A and B, intro wording: multisets of 1,2,3 elements on Z_n, n=1..12: cases", cases, "violations", viol)
