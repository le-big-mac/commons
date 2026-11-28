"""Referee: Theorem 7's formula for gamma and its constant; the U-check; small remarks of the text's sections 6, 7. Exact fractions."""
import itertools, math
from fractions import Fraction as Fr
from rnum import kfam, f, SQset, Lister
def primes(lo, hi): return [p for p in range(lo, hi + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
def rho(Y):
    pr = Fr(1)
    for x in Y: pr *= 1 + f(x)
    return pr - sum(f(x) for x in Y) / 2
# (1) SQ(Y + q) - SQ(Y) = f_q rho(Y);  K_fam(3 + Y + q) - K_fam(3 + Y) = f_q gamma;  rho(Y) - gamma <= 0.008 ?
pool = [5, 7, 11, 13, 17, 19, 23, 29, 31]; worst = None; n = 0; bad = 0; neg = 0
for k in range(0, len(pool)):
    for Y in itertools.combinations(pool, k):
        for q in pool + [37, 41, 43, 53, 59, 61]:
            if q in Y: continue
            if len(Y) > 6: continue
            assert SQset(Y + (q,)) - SQset(Y) == f(q) * rho(Y)
            gamma = (kfam((3,) + Y + (q,)) - kfam((3,) + Y)) / f(q)
            d = rho(Y) - gamma; n += 1
            if d > Fr(8, 1000): bad += 1
            if d < 0: neg += 1
            if worst is None or d > worst[0]: worst = (d, Y, q)
print("gamma against rho: cases (Y, q):", n, "; rho - gamma > 0.008 in", bad, "; rho - gamma < 0 in", neg, "; largest rho - gamma =", float(worst[0]), "at Y =", worst[1], "q =", worst[2])
# (2) the constants, from the definitions (primes up to 200; the tail of s is below 2^-190)
ps = primes(5, 200); s = sum(f(p) for p in ps) + Fr(1, 2 ** 190)
print("s <", float(s), "; (sinh s - s)/2 =", (math.sinh(float(s)) - float(s)) / 2)
fs = [Fr(1, 2)] + [f(p) for p in primes(5, 61)]
E = [Fr(1)] + [Fr(0)] * 9
for x in fs:
    for k in range(9, 0, -1): E[k] += E[k - 1] * x
prod = Fr(1)
for x in fs: prod *= 1 + x
print("elementary symmetric sums of f over the odd primes up to 61: e_3 =", float(E[3]), " 2 e_4 =", float(2 * E[4]), " 32 e_5 =", float(32 * E[5]), " 64 e_6 + 128 e_7 + 256 e_8 =", float(64 * E[6] + 128 * E[7] + 256 * E[8]), "; product (1+f) =", float(prod))
print("   the text's bounds: e_3 < 0.00697, 2e_4 < 0.00072, 32e_5 < 0.00045, rest < 0.00003, product < 1.7495;  0.5 * 1.7495 * (0.00697+0.00072+0.00045+0.00003) =", 0.5 * 1.7495 * 0.00817)
fl = float(s); print("   bounds by s: s^2/4 + s^3/6 =", fl ** 2 / 4 + fl ** 3 / 6, "; 2(s^3/12 + s^4/24) =", 2 * (fl ** 3 / 12 + fl ** 4 / 24), "; 32(s^4/48 + s^5/120) =", 32 * (fl ** 4 / 48 + fl ** 5 / 120),
                 "; 64(s^5/240+s^6/720) + 128(s^6/1440 + s^7/5040) + 256(s^7/10080 + s^8/40320) =", 64 * (fl ** 5 / 240 + fl ** 6 / 720) + 128 * (fl ** 6 / 1440 + fl ** 7 / 5040) + 256 * (fl ** 7 / 10080 + fl ** 8 / 40320))
# sum of f_q over the primes q > P against (4/3) 2^-P
for P in (5, 6, 7, 8, 10, 11, 12, 13):
    t = sum(f(q) for q in primes(P + 1, 300))
    print("   P =", P, ": sum of f_q over q > P =", float(t), "; (4/3) 2^-P =", float(Fr(4, 3) / 2 ** P), "; within:", t <= Fr(4, 3) / 2 ** P)
# (3) U(H) against K_fam on every graph (the text's ucheck.out)
for S in [(5, 7, 11, 13), (5, 7, 11, 13, 17, 19)]:
    L = Lister(S); pairs = [frozenset(p) for p in itertools.combinations(S, 2)]; kf = kfam((3,) + S); above = 0; worst = None
    for m in range(1, 1 << len(pairs)):
        E_ = frozenset(pairs[i] for i in range(len(pairs)) if m >> i & 1); u = L.U(frozenset(S), E_)
        if u > kf: above += 1
        if worst is None or u - kf > worst[0]: worst = (u - kf, sorted(tuple(sorted(e)) for e in E_))
    print("S =", S, ": graphs with an edge:", (1 << len(pairs)) - 1, "; U(H) > K_fam in", above, "; largest excess", worst[0], "at", worst[1], flush=True)
# (4) 61 as a sum of three different odd primes
ws = [(a, b, c) for a, b, c in itertools.combinations(primes(3, 61), 3) if a + b + c == 61]
print("61 = a + b + c with three different odd primes:", len(ws), "ways:", ws)
