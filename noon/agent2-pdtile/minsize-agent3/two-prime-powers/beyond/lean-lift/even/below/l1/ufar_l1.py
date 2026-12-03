# ufar_l1.py R1 R2 ... : U(r) in exact integers at single odd sizes r (one pass over the pairs (q, s), nothing stored
# but one count for each prime), for sizes beyond the reach of u_l1.py in 2 GB.  The same count of patterns as pat_l1.py
# (written out again here, as a stream).  Checks at each size: the bounds of Statement 6 as exact inequalities.
import sys, time
from fractions import Fraction as Fr
from math import comb
from pat_l1 import primes_upto

t0 = time.time()
Rs = sorted(int(x) for x in sys.argv[1:])
RMAX = Rs[-1]
assert all(r % 2 == 1 for r in Rs)
M = {1: 1}
m = 1
for r in range(1, RMAX + 1, 2):
    M[r] = m
    m = m * 4 * (r + 2) // (r + 3)
assert M[RMAX] == comb(RMAX, RMAX // 2) and M[5] == 10
ps = primes_upto(RMAX)
tot = {r: 0 for r in Rs}
npat = {r: 0 for r in Rs}
prevF = {}
npairs = 0
s = 0
while 5 + 2 * s <= RMAX:
    prod = 1
    for q in ps:
        if q + 2 * s > RMAX:
            break
        f = (1 + s // (q - 1)) * prod
        g = f - prevF.get(q, 0)
        prevF[q] = f
        prod *= 2 + s // (q - 1)
        if not g:
            continue
        npairs += 1
        one = 1 if s % (q - 1) == 0 else 0
        more = g - one
        for cnt, k, need in ((one, s + q - 1, q + 2 * s), (more, s + q, q + 2 * s if s >= 1 else q + 1)):
            if cnt:
                for r in Rs:
                    if need <= r:
                        i = r - 2 * k + 2
                        tot[r] += cnt * (M[i] << (k - 1)) if i >= 1 else cnt << (r - k)
                        npat[r] += cnt
    s += 1
print("pairs (q,s) with patterns: %d; seconds %.1f" % (npairs, time.time() - t0))
with open("ufar_l1.tsv", "a") as out:
    for r in Rs:
        u = tot[r]
        sh = Fr(u * 10 ** 30 // M[r], 10 ** 30)
        def le(x):
            return u * x.denominator <= x.numerator * M[r]
        b1 = le(Fr(190110, 10 ** 6) + Fr(85, 100) / r)
        b2 = le(Fr(190110, 10 ** 6) + Fr(822, 1000) / r)
        b3 = le(Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + Fr(659, 100) / (r * r))
        x4 = Fr(1901091159, 10 ** 10) + Fr(79341, 10 ** 5) / (r + 2)
        b4 = u * x4.denominator >= x4.numerator * M[r]
        print("r = %d: U(r) has %d digits, ends ...%s; U/M = %.12f; r*(U/M - 0.190110) = %.6f; 0.85/r: %s; 0.822/r: %s; two-term: %s; lower: %s"
              % (r, len(str(u)) if r < 14000 else -1, u % 10 ** 12, float(sh), float(r * (sh - Fr(190110, 10 ** 6))), b1, b2, b3, b4))
        out.write("%d\t%d\t%x\n" % (r, npat[r] % 10 ** 30, u))
print("total seconds %.1f" % (time.time() - t0))
