# Recompute the decimals of sec-more.tex, sec-intro.tex from fractions and constants, with rigorous enclosures.
from fractions import Fraction as F
from mpmath import mp, iv, mpf, sqrt, pi, binomial
mp.dps = 40
iv.dps = 40
s2pi = iv.sqrt(2/iv.pi)      # sqrt(2/pi) enclosure
spi2 = iv.sqrt(iv.pi/2)
print("sqrt(2/pi) in", s2pi)
print("sqrt(pi/2) in", spi2)
print("9876481/8388608 =", mp.nstr(mpf(9876481)/8388608, 15), " 8388608 = 2^", 8388608 .bit_length()-1)
print("86549/131072 =", mp.nstr(mpf(86549)/131072, 15))
print("1.248953 < sqrt(pi/2):", iv.mpf('1.248953') < spi2, " margin", spi2 - iv.mpf('1.248953'))
for name, lo, hi in [("even", F(9876481, 8388608), F('1.248953')), ("odd", F('0.660887'), F('0.661843')), ("odd-nine-place", F('0.660887'), F('0.661842562'))]:
    l = s2pi * iv.mpf([lo.numerator, lo.numerator]) / lo.denominator
    h = s2pi * iv.mpf([hi.numerator, hi.numerator]) / hi.denominator
    print(name, "lower end", l, " upper end", h)
print("even upper end < 1:", (s2pi*iv.mpf('1.248953')) < 1)
# shares 1-2beta
betas = [F(1,4), F(3,8), F(1,4), F(11,32), F(7,32), F(39,128)]
print("1-2beta, m=3..8:", [str(1-2*b) for b in betas])
print("1-2*47/128 =", 1-2*F(47,128), " 3/8 vs 47/128:", F(3,8) > F(47,128))
# c_m
for m in (1,2,4,6,8,10):
    c = F(int(binomial(m, m//2)), 2**m)
    print("m", m, "c_m", c, " c_m*sqrt m", float(c)*m**0.5, " 1/sqrt m", m**-0.5)
# beta(m) <= 1/sqrt m for m = 2,4,6,8 with exact values
for m, b in [(2, F(1,2)), (4, F(3,8)), (6, F(11,32)), (8, F(39,128))]:
    print("m", m, "beta^2*m =", b*b*m, "<1:", b*b*m < 1)
# odd m=3,5,7: beta < 1/sqrt m
for m, b in [(3, F(1,4)), (5, F(1,4)), (7, F(7,32))]:
    print("m", m, "beta^2*m =", b*b*m, "<1:", b*b*m < 1)
# 1.56 at small m: is 1.56/sqrt m >= known beta values? m=1: beta(1)=0; m=2: 1/2
for m, b in [(2, F(1,2)), (3, F(1,4)), (4, F(3,8)), (5, F(1,4)), (6, F(11,32)), (7, F(7,32)), (8, F(39,128))]:
    print("m", m, "beta*sqrt m =", float(b)*m**0.5)
# thresholds theorem C
print("12/sqrt(144) =", 12/144**0.5, " 6/sqrt(36) =", 6/36**0.5)
print("0.80/sqrt m: sqrt(2/pi) =", mp.nstr(sqrt(2/pi), 10))
# {0,0,0,1} on Z_2: count bad signings by brute force
import itertools
def bad_share(B, n):
    import cmath
    bad = 0
    for eps in itertools.product((1,-1), repeat=len(B)):
        isbad = False
        for j in range(n):
            s = sum(e*cmath.exp(2j*cmath.pi*j*b/n) for e, b in zip(eps, B))
            if abs(s) < 1e-9: isbad = True; break
        bad += isbad
    return F(bad, 2**len(B))
print("{0,0,0,1} on Z_2 good share:", 1-bad_share([0,0,0,1], 2))
print("{0,1,2} on Z_3 bad share:", bad_share([0,1,2], 3), " four equal on Z_3 bad share:", bad_share([0,0,0,0], 3))
print("{0,5} on Z_15 bad share:", bad_share([0,5], 15), " {0,0} on Z_3:", bad_share([0,0],3))
