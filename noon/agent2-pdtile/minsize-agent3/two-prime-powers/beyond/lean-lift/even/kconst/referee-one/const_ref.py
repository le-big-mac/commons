# Referee's recomputation of the constants that the proofs of Lemmas E-circle (17/128), E5, E9, P', par. 7b rest on.
# Exact fractions; P(n, w) = probability that n signs add up to w.
from fractions import Fraction as Fr
from math import comb
from itertools import combinations_with_replacement as cwr, product

NMAX = 60


def P(n, w):
    if n < 0 or (n + w) % 2 or abs(w) > n:
        return Fr(0)
    return Fr(comb(n, (n + w) // 2), 2 ** n)


def cst(n):
    return max(P(n, w) for w in range(1, n + 1))


def c(n):
    return Fr(comb(n, n // 2), 2 ** n)


# c*_n
cs = {n: cst(n) for n in range(2, 4002, 2)}
print("c*_2 = %s, c*_4 = %s; c*_n <= 1/4 for even n <= 4000: %s; strictly decreasing from n = 4 to 4000: %s" % (
    cs[2], cs[4], all(v <= Fr(1, 4) for v in cs.values()), all(cs[n + 2] < cs[n] for n in range(4, 4000, 2))))
print("   (in general c*_(n+2)/c*_n = (n+2)(n+1)/((n+4)n) < 1 for n > 2, = 1 for n = 2)")
print("c*_12 = %s, c*_16 = %s, c*_32 = %s = %.6f" % (cs[12], cs[16], cs[32], float(cs[32])))

# Lemma E' / E-circle: sum over w != 0 of P_a(w) P_b(w), a, b even
best = max((sum(P(a, w) * P(b, w) for w in range(-NMAX, NMAX + 1) if w), a, b) for a, b in cwr(range(2, NMAX + 2, 2), 2))
print("17/128: largest sum_(w != 0) P_a(w) P_b(w), even a, b <= %d: %s at (%d, %d); beyond: <= c*_max(a,b) <= c*_32 = %.6f < 17/128 = %.6f: %s (even a or b >= 32)" % (
    NMAX, best[0], best[1], best[2], float(cs[32]), 17 / 128, cs[32] < Fr(17, 128)))
# odd a, b: w odd, never 0 -- the parity of r then excludes them; print for the record
besto = max((sum(P(a, w) * P(b, w) for w in range(-NMAX, NMAX + 1) if w), a, b) for a, b in cwr(range(1, NMAX, 2), 2))
print("   (odd a, b, not of the parity of r: largest %s at (%d, %d))" % besto)
print("   P_4 P_2: %s;  P_2 P_2: %s" % (sum(P(4, w) * P(2, w) for w in (-2, 2)), sum(P(2, w) ** 2 for w in (-2, 2))))

# Lemma E5
h = {n: sum(P(n, w) ** 4 for w in range(-n, n + 1) if w) for n in range(2, NMAX + 2, 2)}
print("E5: h(n) = sum_(w != 0) P_n(w)^4: h(2) = %s, h(4) = %s, h(6) = %s; largest over even n <= %d: %s at n = %d; (c*_12)^3 = %.7f < 257/32768 = %.7f: %s" % (
    h[2], h[4], h[6], NMAX, max(h.values()), max(h, key=h.get), float(cs[12] ** 3), 257 / 32768, cs[12] ** 3 < Fr(257, 32768)))
best = max((sum(P(a, w) * P(b, w) * P(cc_, w) * P(d, w) for w in range(-24, 25) if w), (a, b, cc_, d)) for a, b, cc_, d in cwr(range(2, 26, 2), 4))
print("   directly: largest sum_(w != 0) of the product of four, even sizes <= 24: %s at %s" % best)
print("   k >= 2 by Lemma E-circle: 1/128 = 256/32768 < 257/32768")

# par. 7b
h3 = {n: sum(P(n, w) ** 3 for w in range(-n, n + 1) if w) for n in range(2, NMAX + 2, 2)}
print("7b: sum_(b != 0) P_n(b)^3: n = 2: %s, n = 4: %s; largest over even n <= %d: %s at n = %d; (c*_16)^2 = %.6f < 65/2048 = %.6f: %s" % (
    h3[2], h3[4], NMAX, max(h3.values()), max(h3, key=h3.get), float(cs[16] ** 2), 65 / 2048, cs[16] ** 2 < Fr(65, 2048)))
# the column bounds pi <= 1/8 of par. 7b, k = 1, for even b != 0
mx = {}
for n0 in range(0, 41):
    for b in range(-40, 41, 2):
        if b == 0:
            continue
        for (m1, m2) in ((2, 0), (0, 2), (2, 2), (1, 1)):
            pi = sum(P(n0, u + b) * P(m1, u) * P(m2, u) for u in range(-2, 3))
            if pi > mx.get((m1, m2), (Fr(0),))[0]:
                mx[(m1, m2)] = (pi, n0, b)
print("   column in T: largest pi_x(b), even b != 0, n_0 <= 40:", {k: "%s (n_0 = %d, b = %d)" % v for k, v in mx.items()}, " all <= 1/8:", all(v[0] <= Fr(1, 8) for v in mx.values()))

# Lemma P': pi_x(b) <= 1/4 for b != 0 even, column sizes of one parity, and the a != 0 case c* <= 1/4
worst = Fr(0)
arg = None
for n0, n1, n2 in product(range(0, 13), repeat=3):
    if (n0 - n1) % 2 or (n1 - n2) % 2:
        continue
    for b in range(-12, 13, 2):
        if b == 0:
            continue
        pi = sum(P(n0, u + b) * P(n1, u) * P(n2, u) for u in range(-12, 13))
        if pi > worst:
            worst, arg = pi, (n0, n1, n2, b)
print("P': largest pi_x(b) = sum_u P_n0(u+b) P_n1(u) P_n2(u), b != 0 even, sizes of one parity <= 12: %s at %s (the proof uses 1/4)" % (worst, arg))

# Lemma E9, three cells: zero cell (a, b), side cells (al, be, ga); all even (odd sizes give probability 0 in the parity of r)
EV = range(0, 14, 2)


def cell(t):
    a = sum(P(t[0], u) * P(t[1], u) * P(t[2], u) for u in range(-12, 13))
    b = P(t[0], 0) * P(t[1], 0) * P(t[2], 0)
    return a, b


side = [(cell(t), t) for t in cwr(EV, 3) if sum(t) > 0]
zero = [((sum(P(a, w) * P(b, w) for w in range(-12, 13)), P(a, 0) * P(b, 0)), (a, b)) for a, b in cwr(EV, 2)]
best = (Fr(0), None)
n = 0
for (a0, b0), z in zero:
    for i, ((a1, b1), s1) in enumerate(side):
        for (a2, b2), s2 in side[i:]:
            n += 1
            v = a0 * a1 * a2 - b0 * b1 * b2
            if v > best[0]:
                best = (v, (z, s1, s2))
print("E9: largest a0 a1 a2 - b0 b1 b2 over %d configurations (even sizes <= 12, side cells not empty): %s at %s; 17/512 = %s" % (n, best[0], best[1], Fr(17, 512)))
# the pieces of the proof of E9
print("   full side cell, classes >= 2 even <= 12: largest a = %s (proof: 3/16), largest x = a - b = %s (proof: 17/512)" % (
    max(cell(t)[0] for t in cwr(range(2, 14, 2), 3)), max(cell(t)[0] - cell(t)[1] for t in cwr(range(2, 14, 2), 3))))
print("   561/32768 = %.6f, 17/1024 = %.6f, 17/512 = %.6f" % (561 / 32768, 17 / 1024, 17 / 512))
# Lemma S constants
print("Lemma S: c_2 = %s, c_4 = %s; 4 c_4 c_4 = %s, 4 c_4 c_2 = %s; (9/16)(17/512) = %s" % (c(2), c(4), 4 * c(4) * c(4), 4 * c(4) * c(2), Fr(9, 16) * Fr(17, 512)))
import math
print("sqrt(2/pi) * 1.267958 = %.7f; sqrt(pi/2) = %.9f" % (math.sqrt(2 / math.pi) * 1.267958, math.sqrt(math.pi / 2)))
