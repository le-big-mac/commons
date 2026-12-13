# rho.py : for h layers and n unbounded directions, and every class r of primes mod 2(h+1) (r prime to 2(h+1)):
# is there a vector l of whole numbers, every entry from -2 to 2n+3, with   M l = (2n+1) 1 + v_r ,
# where M is the h-by-h matrix with 2n+1 on the diagonal and 1 beside it, and v_r(z) = w(z+r) + w(z-r), w the all-ones column continued oddly?
# (If a perfect packing exists, such a vector exists for every class: that is the argument.)  Exact fractions throughout.
import sys
from fractions import Fraction as F
from math import gcd
def w(z, m):
    t = z % (2 * m); return 0 if t in (0, m) else (1 if t < m else -1)
def solve(h, a, rhs):
    """M y = rhs by the tridiagonal sweep, exact"""
    cp = [F(0)] * h; dp = [F(0)] * h; cp[0] = F(1, a); dp[0] = F(rhs[0], a)
    for i in range(1, h):
        den = a - cp[i - 1]; cp[i] = F(1) / den; dp[i] = (rhs[i] - dp[i - 1]) / den
    y = [F(0)] * h; y[-1] = dp[-1]
    for i in range(h - 2, -1, -1): y[i] = dp[i] - cp[i] * y[i + 1]
    return y
def classes(h, n):
    m = h + 1; a = 2 * n + 1; out = {}
    for r in range(1, 2 * m):
        if gcd(r, 2 * m) != 1: continue
        v = [w(z + r, m) + w(z - r, m) for z in range(1, h + 1)]; y = solve(h, a, [a + x for x in v])
        chk = [a * y[i] + (y[i - 1] if i else 0) + (y[i + 1] if i < h - 1 else 0) for i in range(h)]; assert chk == [a + x for x in v]
        out[r] = all(t.denominator == 1 and -2 <= t <= 2 * n + 3 for t in y)
    return out
HMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 60; NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 12
print('h layers, n directions: classes r mod 2(h+1) for which the whole-numbered vector exists ("fits"); a class that does not fit refutes a packing')
none_refutes = []; only_some = []; tot = 0
for h in range(1, HMAX + 1):
    for n in range(1, NMAX + 1):
        c = classes(h, n); m = h + 1; fits = sorted(r for r in c if c[r]); tot += 1
        triv = sorted(set(x % (2 * m) for x in (1, -1)))
        if h <= 2: assert len(fits) == len(c), (h, n)        # one and two layers have packings: every class must fit
        else:
            if len(fits) == len(c): none_refutes.append((h, n))
            if fits != triv: only_some.append((h, n, fits))
print('pairs (h, n) tried: %d (h to %d, n to %d).  One and two layers: every class fits, as it must.' % (tot, HMAX, NMAX))
print('h >= 3: pairs where NO class refutes: %s' % (none_refutes or 'none'))
print('h >= 3: pairs where some class besides +1 and -1 fits (so not every prime class refutes): %d' % len(only_some))
for t in only_some[:40]: print('   h = %d, n = %d: fits for r in %s' % t)
