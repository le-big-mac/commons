# Referee's recomputation of the numbers of road A (Theorem B, Corollaries C, D, E).  Exact fractions; every
# truncation is bounded here, in the comments, by hand.
#   f_p = 2^-(p-2).  Primes up to NP = 499 exactly.  T := sum over primes p > 499 of f_p
#   <= sum over odd n >= 501 of 2^-(n-2) = (4/3) 2^-499.   prod_{p>499}(1+f_p) <= exp(T) <= 1 + 2T.
#   For g <= G0 = 401 < 499 every prime q > 499 has J(q,g) = 1 + floor((g-1)/(q-1)) = 1, so the factor of the primes
#   above 499 in prod_q (1 + J(q,g) f_q) is at most 1 + 2T.
#   For g > 401: floor((g-1)/4) <= g, prod_q (1 + J f_q) <= exp(g*A5) with A5 < 0.15874, and 0.15874/ln 2 < 0.2291,
#   so the term (3/4) 2^-(g-1) * g * 2^(0.2291 g) <= (3/2) g 2^(-0.7709 g) <= (3/2) 2^(-0.73 g)   (g <= 2^(0.04 g), g >= 403)
#   and the sum over g >= 403 is at most (3/2) 2^(-0.73*403)/(1 - 2^-0.73) < 2^-290.  TAILG := 2^-290.
import sys
from fractions import Fraction as F
from math import isqrt
from itertools import product

NP, G0 = 499, 401
primes = [p for p in range(5, NP + 1) if all(p % q for q in range(2, isqrt(p) + 1))]
f = {p: F(1, 2 ** (p - 2)) for p in primes}
T = F(4, 3) / 2 ** 499
TAILG = F(1, 2 ** 290)


def dec(x, n=16):
    return '%.*f' % (n, float(x)) if abs(x) > 1e-300 else str(float(x))


def lo_hi(name, lo, hi, n=16):
    # print with the digits cut (lower) and raised (upper), from exact fractions
    s = 10 ** n
    a = (lo.numerator * s) // lo.denominator
    b = -((-hi.numerator * s) // hi.denominator)
    print('%-34s in [%s, %s]' % (name, F(a, s).__float__().__repr__() if n <= 15 else str(a), F(b, s).__float__().__repr__() if n <= 15 else str(b)), ' (units of 10^-%d)' % n)
    return a, b


A5_lo = sum(f.values()); A5_hi = A5_lo + T
prod_lo = F(1)
for p in primes:
    prod_lo *= 1 + f[p]
prod_hi = prod_lo * (1 + 2 * T)
sq_sum = sum(x * x for x in f.values())
corr_lo = (A5_lo ** 2 - sq_sum) / 4                 # pairs among the primes <= 499
corr_hi = (A5_hi ** 2 - sq_sum) / 4                 # all pairs: (S^2 - sum f^2)/4 <= ((A5_lo+T)^2 - sum_{<=499} f^2)/4
SQ_lo = F(1, 2) + prod_lo - 1 - corr_hi
SQ_hi = F(1, 2) + prod_hi - 1 - corr_lo
assert A5_hi < F(15874, 100000)
lo_hi('A_5', A5_lo, A5_hi)
lo_hi('prod (1+f_p), p>=5', prod_lo, prod_hi)
lo_hi('corr_S', corr_lo, corr_hi)
lo_hi('SQ', SQ_lo, SQ_hi)
print('claim 0.6608872971857 < SQ < 0.6608872971858 :', F(6608872971857, 10 ** 13) < SQ_lo, SQ_hi < F(6608872971858, 10 ** 13))
print('claim SQ < 0.6608872972 :', SQ_hi < F(6608872972, 10 ** 10))


def SQ_of(P):
    pr = F(1)
    for p in P:
        pr *= 1 + f[p]
    pairs = sum(f[P[i]] * f[P[j]] for i in range(len(P)) for j in range(i + 1, len(P)))
    return F(1, 2) + pr - 1 - F(pairs) / 2


for P in ([5], [5, 7], [5, 7, 11], [5, 7, 11, 13]):
    print('SQ(%s) = %s = %s' % (P, SQ_of(P), dec(SQ_of(P))))
print('SQ({5,7,11,13}) - 354788671/536870912 =', SQ_of([5, 7, 11, 13]) - F(354788671, 536870912), dec(SQ_of([5, 7, 11, 13]) - F(354788671, 536870912), 12))
# monotone: the increment when q is added
for P, q in (([5], 7), ([5, 7], 11), ([5, 7, 11], 13)):
    inc = SQ_of(P + [q]) - SQ_of(P)
    pr = F(1)
    for p in P: pr *= 1 + f[p]
    assert inc == f[q] * (pr - sum(f[p] for p in P) / 2) and inc >= f[q]


def J(q, g):
    return 1 + (g - 1) // (q - 1)


def prodJ(g, skip=None):
    pr = F(1)
    for q in primes:
        if q != skip:
            pr *= 1 + J(q, g) * f[q]
    return pr


U_lo = U_hi = F(0)
Om_lo = {5: F(0), 7: F(0), 11: F(0)}; Om_hi = dict(Om_lo)
S0_lo = S0_hi = F(0)          # all patterns on the primes >= 5 (for C_0)
for g in range(1, G0 + 1, 2):
    w = F(3, 4) / 2 ** (g - 1)
    pj = prodJ(g)
    S0_lo += w * (pj - 1); S0_hi += w * (pj * (1 + 2 * T) - 1)
    U_lo += w * ((g - 1) // 4) * (pj - 1)
    U_hi += w * ((g - 1) // 4) * (pj * (1 + 2 * T) - 1)
    for p in Om_lo:
        pjp = pj / (1 + J(p, g) * f[p])
        Om_lo[p] += w * (J(p, g) - 1) * f[p] * (pjp - 1)
        Om_hi[p] += w * (J(p, g) - 1) * f[p] * (pjp * (1 + 2 * T) - 1)
U_hi += TAILG
S0_hi += TAILG
for p in Om_hi:
    Om_hi[p] += TAILG   # (J(p,g)-1) f_p <= floor((g-1)/4)/8 <= g: the same tail bound covers it
lo_hi('U', U_lo, U_hi, 12)
print('claim U < 0.0214862 :', U_hi < F(214862, 10 ** 7), '  claim U < 0.0214861151 :', U_hi < F(214861151, 10 ** 10))
for p in Om_lo:
    lo_hi('Omega_%d' % p, Om_lo[p], Om_hi[p], 12)
    print('   Omega_%d / f_%d in [%s, %s];  (103/240) f_p = %s' % (p, p, dec(Om_lo[p] / f[p], 10), dec(Om_hi[p] / f[p], 10), dec(F(103, 240) * f[p], 10)))
    assert Om_hi[p] <= U_hi * f[p]
print('claims Omega_5 < 0.000362870750, Omega_7 < 0.000144007184 :', Om_hi[5] < F(362870750, 10 ** 12), Om_hi[7] < F(144007184, 10 ** 12))
print('103/240 - U_hi =', dec(F(103, 240) - U_hi, 10), ' > 0.40768 :', F(103, 240) - U_hi > F(40768, 100000))
print('137/240 + U_hi =', dec(F(137, 240) + U_hi, 10), ' < 0.592320 :', F(137, 240) + U_hi < F(592320, 10 ** 6))
print('27/64 + 1/15 + 1/240 == 473/960 :', F(27, 64) + F(1, 15) + F(1, 240) == F(473, 960), '; 1/2 + 1/15 + 1/240 == 137/240 :', F(1, 2) + F(1, 15) + F(1, 240) == F(137, 240))
# C_0 and its two parts
pp_lo = sum(f[p] / (1 - F(1, 2 ** (p - 1))) for p in primes)       # the prime power patterns, primes <= 499
C0_hi = S0_hi - pp_lo                 # upper: all patterns (upper) minus prime powers (lower)
C0_lo = S0_lo - pp_lo - 2 * T         # prime powers above 499 add at most 2T
r1_hi = prod_hi - 1 - A5_lo; r1_lo = prod_lo - 1 - A5_hi
lo_hi('C_0', C0_lo, C0_hi, 12)
lo_hi('all ranks 1, two primes or more', r1_lo, r1_hi, 12)
lo_hi('with a rank >= 2', C0_lo - r1_hi, C0_hi - r1_lo, 12)
lo_hi("1/2 + A_5 + C_0 - corr_S (Theorem A's number)", F(1, 2) + A5_lo + C0_lo - corr_hi, F(1, 2) + A5_hi + C0_hi - corr_lo, 10)

# a plain list of patterns: primes <= 23, G <= 21, for Omega_5 and Omega_7, against the formula with the same limits
small = [5, 7, 11, 13, 17, 19, 23]
for p0 in (5, 7):
    tot = F(0); n = 0
    ranges = [range(0, J(q, 21) + 1) for q in small]        # rank 0 = prime absent
    for ranks in product(*ranges):
        pat = [(q, j) for q, j in zip(small, ranks) if j > 0]
        if len(pat) < 2: continue
        jp = dict(pat).get(p0, 0)
        if jp < 2: continue
        G = max(1 + (j - 1) * (q - 1) for q, j in pat)
        assert G <= 21
        w = F(1, 2 ** (G - 1))
        for q, j in pat: w *= f[q]
        tot += w; n += 1
    form = F(0)
    for g in range(1, 22, 2):
        pr = F(1)
        for q in small:
            if q != p0: pr *= 1 + J(q, g) * f[q]
        Fg = (J(p0, g) - 1) * f[p0] * (pr - 1)
        prm = F(1)
        for q in small:
            if q != p0: prm *= 1 + J(q, g - 2) * f[q] if g >= 3 else 1
        Fgm = (J(p0, g - 2) - 1) * f[p0] * (prm - 1) if g >= 3 else 0
        form += F(1, 2 ** (g - 1)) * (Fg - Fgm)            # the sum before the summation by parts
    print('plain list, p = %d: %d patterns, sum %s; the product formula with the same limits: %s; equal: %s' % (p0, n, dec(tot, 15), dec(form, 15), tot == form))

# the family of the ten primes 3..31 by the sumset formula (Proposition P; NOT by listing signings)
def family(ps):
    tot = F(0)
    states = [(None, 1 - F(1, 2 ** (p - 2))) for p in ps]
    def rec(i, prob, even, odd):
        nonlocal tot
        if i == len(ps):
            tot += prob * len(odd); return
        p = ps[i]; fp = F(1, 2 ** (p - 2))
        rec(i + 1, prob * (1 - fp), even, odd)
        for e in (p, -p):
            ev2 = even | frozenset(x + e for x in odd)
            od2 = odd | frozenset(x + e for x in even)
            rec(i + 1, prob * fp / 2, ev2, od2)
    rec(0, F(1), frozenset([0]), frozenset())
    return tot

fam = {}
for ps in ([3, 5, 7], [3, 5, 7, 11], [3, 5, 7, 11, 13], [3, 5, 7, 11, 13, 17, 19, 23], [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]):
    fam[len(ps)] = family(ps)
    print('family', ps, fam[len(ps)] if len(ps) < 6 else '', dec(fam[len(ps)], 16))
K_lo = fam[10]
print('family(ten primes) > 0.6608872609462 :', K_lo > F(6608872609462, 10 ** 13), ' < 0.6608872609463 :', K_lo < F(6608872609463, 10 ** 13))
print('SQ_hi - family(ten) =', dec(SQ_hi - K_lo, 14), ' < 3.624e-8 :', SQ_hi - K_lo < F(3624, 10 ** 11), ' < 3.63e-8 :', F(6608872972, 10 ** 10) - F(6608872609, 10 ** 10) < F(363, 10 ** 10) + F(1, 10 ** 12))
print('0.6608872972 - 0.6608872609 =', F(6608872972, 10 ** 10) - F(6608872609, 10 ** 10))
print('SQ - f_p/4 against family(ten): f_23/4 =', dec(F(1, 2 ** 23), 12), '; f_29/4 =', dec(F(1, 2 ** 29), 12))
# the family without coincidences: (3 prod(1+f) - prod(1-f))/4 over the primes >= 5
pm_lo = F(1)
for p in primes: pm_lo *= 1 - f[p]
pm_hi = pm_lo; pm_lo2 = pm_lo * (1 - 2 * T)
nc_lo = (3 * prod_lo - pm_hi) / 4; nc_hi = (3 * prod_hi - pm_lo2) / 4
lo_hi('family without coincidences', nc_lo, nc_hi, 13)
print('SQ - (family without coincidences) <=', dec(SQ_hi - nc_lo, 14))

# pi by Machin's formula, alternating series: partial sums with an even number of terms are below, odd above
def atan_inv(n, terms):
    s = F(0)
    for k in range(terms):
        s += F((-1) ** k, (2 * k + 1) * n ** (2 * k + 1))
    return s
pi_lo = 16 * atan_inv(5, 40) - 4 * atan_inv(239, 11)    # even number of terms for 1/5 (below), odd for 1/239 (above)
pi_hi = 16 * atan_inv(5, 41) - 4 * atan_inv(239, 10)
assert pi_lo < pi_hi and pi_hi - pi_lo < F(1, 10 ** 40)
print('pi in [%s, %s]' % (dec(pi_lo, 30), dec(pi_hi, 30)), 'width', float(pi_hi - pi_lo))
def sqrt_lo(x, n=30):
    s = 10 ** n
    return F(isqrt((x.numerator * s * s) // x.denominator), s)
def sqrt_hi(x, n=30):
    s = 10 ** n
    return F(isqrt(-((-x.numerator * s * s) // x.denominator)) + 1, s)
c_lo = sqrt_lo(2 / pi_hi); c_hi = sqrt_hi(2 / pi_lo)
lo_hi('sqrt(2/pi)', c_lo, c_hi, 15)
print('claim 0.797884560802 < sqrt(2/pi) < 0.797884560803 :', F(797884560802, 10 ** 12) < c_lo, c_hi < F(797884560803, 10 ** 12))
lim_lo = c_lo * K_lo; lim_hi = c_hi * SQ_hi
lo_hi('limit of beta(m) sqrt(m), odd m', lim_lo, lim_hi, 13)
print('claim: between 0.5273117419 and 0.5273117709 :', lim_lo > F(5273117419, 10 ** 10), lim_hi < F(5273117709, 10 ** 10))
print('claim (Corollary C): between 0.5273117 and 0.5273118 :', lim_lo > F(5273117, 10 ** 7), lim_hi < F(5273118, 10 ** 7))
print('with the rounded ends 0.6608872609 and 0.6608872972:', dec(c_lo * F(6608872609, 10 ** 10), 13), dec(c_hi * F(6608872972, 10 ** 10), 13))
