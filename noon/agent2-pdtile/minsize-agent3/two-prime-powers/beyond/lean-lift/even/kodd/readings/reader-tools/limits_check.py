# Reader's check: rigorous enclosure of sqrt(2/pi) times the bounds for K_odd.  Exact integers only.
from fractions import Fraction as F
from math import isqrt
# pi by Machin: pi = 16 atan(1/5) - 4 atan(1/239); alternating series, enclosure by consecutive partial sums
def atan_inv_bounds(n, terms=40):
    s = F(0); lo = hi = None
    for k in range(terms):
        t = F(1, (2*k+1) * n**(2*k+1))
        s = s + t if k % 2 == 0 else s - t
        if k % 2 == 0: hi = s
        else: lo = s
    return lo, hi
a5lo, a5hi = atan_inv_bounds(5); a239lo, a239hi = atan_inv_bounds(239)
pilo = 16*a5lo - 4*a239hi; pihi = 16*a5hi - 4*a239lo
assert pilo < pihi and pihi - pilo < F(1, 10**40)
print('pi in [%.30f.., width < 1e-40]' % float(pilo))
N = 10**30
def sqrt_lo(x):  # floor(sqrt(x)*N)/N
    return F(isqrt((x.numerator * N * N) // x.denominator), N)
def sqrt_hi(x):
    return F(isqrt((x.numerator * N * N) // x.denominator) + 2, N)
clo = sqrt_lo(2 / pihi); chi = sqrt_hi(2 / pilo)
print('sqrt(2/pi) in [', float(clo), ',', float(chi), '] width', float(chi - clo))
def show(name, k):
    lo, hi = clo * k, chi * k
    from decimal import Decimal, getcontext
    getcontext().prec = 20
    d = lambda f: Decimal(f.numerator) / Decimal(f.denominator)
    print(name, 'K =', d(k), ' sqrt(2/pi)*K in [', d(lo), ',', d(hi), ']')
show('lower 0.660887   ', F(660887, 10**6))
show('lower 0.6608872609', F(6608872609, 10**10))
show('upper 0.661843   ', F(661843, 10**6))
show('upper 0.661842562', F(661842562, 10**9))
show('old lower 86549/131072', F(86549, 131072))
show('old lower 0.6582 ', F(6582, 10**4))
show('old upper 1.0131 ', F(10131, 10**4))
show('B-less 0.663990  ', F(663990, 10**6))
show('K_even lower 9876481/8388608', F(9876481, 8388608))
show('K_even upper 1.248953', F(1248953, 10**6))
print('0.661843-0.660887 =', F(661843,10**6)-F(660887,10**6), ' 0.663990-0.661843 =', float(F(663990,10**6)-F(661843,10**6)))
print('K_even width 1.248953 - 9876481/8388608 =', float(F(1248953,10**6)-F(9876481,8388608)))
print('even limits width', float(chi*F(1248953,10**6) - clo*F(9876481,8388608)))
for a,b in ((20737,131072),(5,32),(53643,131072),(13,32),(4381,8192),(1997,4096),(18561,65536),(617,2048),(337,512),(86549,131072),(354788671,536870912)):
    print('%d/%d = %.7f' % (a,b,a/b))
print('sum p-1 for primes 3..31:', sum(p-1 for p in (3,5,7,11,13,17,19,23,29,31)), 'primes:', len((3,5,7,11,13,17,19,23,29,31)))
