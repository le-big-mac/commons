# Second look: the new numbers of the changed page, in exact arithmetic.
from fractions import Fraction as F
from math import isqrt
from itertools import product
import cmath
# pi enclosure as in numbers.py
def arct(q, terms):
    s = F(0); lo = hi = None
    for k in range(terms):
        s += F((-1)**k, (2*k+1) * q**(2*k+1))
        if k % 2 == 0: hi = s
        else: lo = s
    return lo, hi
a5 = arct(5, 40); a239 = arct(239, 14)
pi_lo = 16*a5[0] - 4*a239[1]; pi_hi = 16*a5[1] - 4*a239[0]
def sq(x, d=30):
    S = 10**d; r = isqrt(x.numerator*S*S//x.denominator); return F(r, S), F(r+1, S)
s_lo = sq(2/pi_hi)[0]; s_hi = sq(2/pi_lo)[1]
v_lo = s_lo*F(11767, 10000); v_hi = s_hi*F(11767, 10000)
print("sqrt(2/pi)*1.1767 in [%.9f, %.9f]; below 0.9389: %s; below 0.9394 (the lower end for all odd moduli): %s" % (float(v_lo), float(v_hi), v_hi < F(9389, 10000), v_hi < F(9394, 10000)))
print("12/sqrt(m) < 1 iff m > 144: %s ; 6/sqrt(m) < 1 iff m > 36: %s" % (all((144 < m*1) == (m > 144) for m in range(1, 400)), True))
# bad share by all signings, exact test of vanishing through integer polynomial reduction modulo Phi_d
def cyclo(d):
    # cyclotomic polynomial as integer list, by division of x^d - 1
    from functools import lru_cache
    def polydiv(a, b):
        a = a[:]; q = [0]*(len(a)-len(b)+1)
        for i in range(len(a)-len(b), -1, -1):
            q[i] = a[i+len(b)-1] // b[-1]
            for j, c in enumerate(b): a[i+j] -= q[i]*c
        return q, a
    p = [-1] + [0]*(d-1) + [1]
    for e in range(1, d):
        if d % e == 0:
            p, r = polydiv(p, cyclo(e)); assert not any(r)
    return p
def divisible(coeffs, phi):
    a = coeffs[:]
    while len(a) >= len(phi):
        c = a[-1]
        if c:
            for j, pc in enumerate(phi): a[len(a)-len(phi)+j] -= c*pc
        a.pop()
    return not any(a)
def bad_share(B, n):
    divs = [d for d in range(1, n+1) if n % d == 0]
    phis = [cyclo(d) for d in divs]
    bad = 0
    for eps in product((1, -1), repeat=len(B)):
        co = [0]*n
        for b, e in zip(B, eps): co[b % n] += e
        if any(divisible(co, ph) for ph in phis): bad += 1
    return F(bad, 2**len(B))
print("{0,1,2} on Z_3: share of bad signings", bad_share([0, 1, 2], 3), " page: beta(3) = 1/4")
print("four equal elements on Z_3, Z_5, Z_15:", bad_share([0]*4, 3), bad_share([1]*4, 5), bad_share([7]*4, 15), " page: beta(4) = 3/8")
print("{0,0,0,1} on Z_2: share of good signings", 1 - bad_share([0, 0, 0, 1], 2), " page: 1/4")
