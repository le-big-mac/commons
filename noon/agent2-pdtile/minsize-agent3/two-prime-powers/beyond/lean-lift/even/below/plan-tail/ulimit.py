# ulimit.py : the share U(m)/M(m) of R's Statement 3 for large odd m, and its limit
#   u_inf = sum over the patterns e prime to 3 of 2^(1-kappa+(e))   (every c*_(m-2k+2)/c_m tends to 1).
# Patterns counted by (q, s, one prime or more) as in tailtab.U_of.  Exact fractions for the weights by kappa+;
# u(m) in exact integers through tailtab.U_of for m <= 801, and by the weights with kappa+ <= K for larger m (floating point,
# the rest bounded by its weight times (1/2)/c_m).
from fractions import Fraction
from math import comb, sqrt, pi
import tailtab as tt

K = 400
ps = [p for p in tt.primes_upto(K + 2) if p >= 5]
wt = {}          # kappa+ -> number of patterns prime to 3 with that kappa+
for qi, q in enumerate(ps):
    prev = 0
    s = 0
    while s + q - 1 <= K:
        A = 1 + s // (q - 1)
        for p in ps[:qi]:
            A *= 2 + s // (p - 1)
        G = A - prev
        prev = A
        single = 1 if s % (q - 1) == 0 else 0
        if single:
            wt[s + q - 1] = wt.get(s + q - 1, 0) + 1
        if G - single and s + q <= K:
            wt[s + q] = wt.get(s + q, 0) + G - single
        s += 1
tot = Fraction(0)
for k in sorted(wt):
    tot += Fraction(wt[k], 2 ** (k - 1))
print('patterns prime to 3 by kappa+ (first values):', [(k, wt[k]) for k in sorted(wt)[:14]])
part = [(kk, float(sum(Fraction(wt[k], 2 ** (k - 1)) for k in wt if k <= kk))) for kk in (20, 40, 80, 160, 300, 400)]
print('partial sums of 2^(1-kappa+) up to kappa+ <= K:', part)
print('RESULT u_inf (patterns with kappa+ <= %d) = %.9f; last increments show the rest is below 1e-12: %s' % (
    K, float(tot), part[-1][1] - part[-2][1] < 1e-12))


def c(r):
    return tt.M(r) / 2 ** r if r >= 1 else 0.5


print('m, U(m)/M(m) exact (tailtab.U_of), the same from the weights with kappa+ <= %d (need(e) <= m not imposed: an upper bound)' % K)
for m in (25, 51, 101, 201, 401, 601, 801):
    ex = tt.U_of(m) / tt.M(m)
    ap = sum(wt[k] * 2.0 ** (1 - k) * c(m - 2 * k + 2) for k in wt) / c(m)
    print('  %5d  %.7f  %.7f' % (m, ex, ap))
for m in (1001, 2001, 3001, 4001, 5001, 10001, 20001, 100001):
    cm = sqrt(2 / (pi * m)) * (1 - 1 / (4 * m))    # c_m for odd m is c_(m+1); asymptotic, good to 1e-7 here
    def cc(r):
        if r < 1:
            return 0.5
        r2 = r + (r % 2)
        return sqrt(2 / (pi * r2)) * (1 - 1 / (4 * r2) + 1 / (32 * r2 * r2)) if r2 > 60 else tt.M(r) / 2 ** r
    ap = sum(wt[k] * 2.0 ** (1 - k) * cc(m - 2 * k + 2) for k in wt) / cc(m)
    print('  %6d  (weights)  %.7f' % (m, ap))
