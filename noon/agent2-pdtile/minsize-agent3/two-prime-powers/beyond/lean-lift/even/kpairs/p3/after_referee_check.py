"""Role P3, after the referee's report: the decorations that the report names, evaluated here with my own evaluator (ev3.py)
and, for repeated elements, with a weighted variant written here (one row for each vector of sign sums of the distinct
residues, with its number of signings as weight)."""
import itertools
from math import comb, gcd
from fractions import Fraction as Fr
from ev3 import *
# ---- (1) layers (3, 2) on Z_15 (the decoration of W2's referee): u_3
D = [1, 7, 13, 14, 5, 3, 6, 12]; L = 15; r = len(D); S = signings(r); ALL = list(range(r))
val = {d: value(S, ALL, D, d) for d in divisors(L)}
par = lambda v, rr: (v != NONE) & ((v - rr) % 2 == 0)
new15 = par(val[15], r) & (val[15] != val[5]) & (val[15] != val[3])
print('(1) Z_15, D = %s, classes modulo 3: %s: u_3 = P(v_15 new at 15, = r mod 2) = %s; T3A = 0.007235...' % (D, [sum(1 for b in D if b % 3 == t) for t in (0, 1, 2)], Fr(int(new15.sum()), 2**r)))
# ---- (2) the 63 elements on Z_105 with a coincidence: two signings only
L = 105; a, a2, b, b2 = 70, 1, 50, 56
D0 = [36] * 9 + [72] * 10 + [3] * 10 + [39] * 10 + [96] * 4 + [12] * 4 + [75] * 2 + [48] * 4 + [69] * 4 + [90] * 2
M0 = 35; g1 = gcd(M0, gcd(b - a, b2 - a2)); g2 = gcd(M0, gcd(b - a2, b2 - a)); g = gcd(g1, g2)
print('(2) Z_105: %d elements; g_1 = %d, g_2 = %d, g = %d; all of D_0 = 0 mod 3: %s; a, a\' = 1 mod 3: %s; b, b\' = 2 mod 3: %s' % (len(D0) + 4, g1, g2, g, all(x % 3 == 0 for x in D0), a % 3 == 1 and a2 % 3 == 1, b % 3 == 2 and b2 % 3 == 2))
def one(elems, signs, d):
    C = np.array(signs, dtype=np.int64) @ redmat(d)[[e % d for e in elems], :]
    return int(-C[0]) if (C[1:] == 0).all() else None
Ft = D0 + [a, a2]; sF = [1] * len(D0) + [-1, 1]          # F~: D_0 all plus, a reversed from + to -, a' reversed from - to +
for m in (5, 7):
    cs = [sum(sg for e, sg in zip(Ft, sF) if e % m == c) for c in range(m)]
    print('    class sums of F~ modulo %d (classes 0..%d): %s' % (m, m - 1, cs))
print('    values of F~ at 1, 5, 7, 35:', [one(Ft, sF, d) for d in (1, 5, 7, 35)])
for name, sb, sb2 in (('pattern eps_b = eps_a, eps_b\' = eps_a\'', 1, -1), ('pattern eps_b = eps_a\', eps_b\' = eps_a', -1, 1)):
    Dall = D0 + [a, a2, b, b2]; sg = [1] * len(D0) + [1, -1, sb, sb2]
    v = {d: one(Dall, sg, d) for d in divisors(L)}
    A = {v[d] for d in (1, 5, 7, 35) if v[d] is not None and (v[d] - len(Dall)) % 2 == 0}
    T = {v[d] for d in (3, 15, 21, 105) if v[d] is not None and (v[d] - len(Dall)) % 2 == 0} - A
    print('    %s: values of D by divisor: %s; A = %s; T = %s' % (name, v, sorted(A), sorted(T)))
# ---- weighted evaluator
def weighted(res_mult, L, divs):
    """rows: one for each vector of sign sums; returns (sums matrix, weights, values by divisor)"""
    opts = [[(s, comb(k, (k + s) // 2)) for s in range(-k, k + 1, 2)] for _, k in res_mult]
    rows = list(itertools.product(*opts))
    SM = np.array([[s for s, w in row] for row in rows], dtype=np.int64)
    W = np.array([int(np.prod([w for s, w in row], dtype=object)) for row in rows], dtype=np.int64)
    res = [x for x, _ in res_mult]
    vals = {}
    for d in divs:
        C = SM @ redmat(d)[[x % d for x in res], :]
        vals[d] = np.where((C[:, 1:] == 0).all(axis=1), -C[:, 0], NONE)
    return SM, W, vals
def cnt(vals, lst, rr):
    V = np.stack([vals[d] for d in lst], axis=1); return count_distinct(V, par(V, rr))
# ---- (3) the 24 elements on Z_15 in which v_3 is a value at a divisor prime to 3
RM = [(1, 6), (7, 4), (8, 6), (14, 4), (12, 2), (9, 2)]; r = sum(k for _, k in RM)
SM, W, vals = weighted(RM, 15, [1, 3, 5, 15]); den = 2**r; assert int(W.sum()) == den
cA = cnt(vals, [1, 5], r); VA = np.stack([vals[1], vals[5]], axis=1)
V1 = np.stack([vals[3], vals[15]], axis=1)
M1 = par(V1, r) & ~np.stack([isin_rows(V1[:, j], VA, par(VA, r)) for j in range(2)], axis=1)
ET = Fr(int((W * count_distinct(V1, M1)).sum()), den)
t1 = sum(Fr(comb(10, (10 + w) // 2), 2**10)**2 for w in range(-10, 11, 2) if w != 0)
v3inA = par(vals[3], r) & isin_rows(vals[3], VA, par(VA, r)) & (vals[3] != vals[1])
print('(3) Z_15, 24 elements %s, layers (10, 10): E#T = %s; t_1(10, 10) = %s; E#T < t_1: %s; P(v_3 exists, differs from v_1 and is a value at 1 or 5) = %s' % (RM, ET, t1, ET < t1, Fr(int((W * v3inA).sum()), den)))
# ---- (4) the 28 elements on Z_45: the recursion for K_3 with D' itself
RM = [(1, 1), (10, 1), (2, 1), (20, 1), (3, 6), (21, 4), (36, 2), (24, 6), (42, 4), (27, 2)]; r = sum(k for _, k in RM); L = 45
SM, W, vals = weighted(RM, L, divisors(L)); den = 2**r; assert int(W.sum()) == den
K = Fr(int((W * cnt(vals, divisors(L), r)).sum()), den); Kbar = Fr(int((W * cnt(vals, [1, 5], r)).sum()), den); K3 = K - Kbar
VA = np.stack([vals[1], vals[5]], axis=1); V1 = np.stack([vals[3], vals[15]], axis=1)
M1 = par(V1, r) & ~np.stack([isin_rows(V1[:, j], VA, par(VA, r)) for j in range(2)], axis=1)
ET = Fr(int((W * count_distinct(V1, M1)).sum()), den)
new15 = par(vals[15], r) & (vals[15] != vals[5]) & (vals[15] != vals[3]); u3 = Fr(int((W * new15).sum()), den)
# D' = D_0 / 3 on Z_15, with the sign sums of D_0 (columns 4..9)
resp = [x // 3 for x, _ in RM[4:]]; valp = {}
for d in (1, 3, 5, 15):
    C = SM[:, 4:] @ redmat(d)[[x % d for x in resp], :]
    valp[d] = np.where((C[:, 1:] == 0).all(axis=1), -C[:, 0], NONE)
Kp = Fr(int((W * cnt(valp, [1, 3, 5, 15], r)).sum()), den); Kp5 = Fr(int((W * cnt(valp, [1, 5], r)).sum()), den); K3p = Kp - Kp5
f = gcd(L, gcd(10 - 1, 20 - 2)); K3pp = Fr(int((W * cnt(valp, [1, 3], r)).sum()), den) - 1      # D'' = D' mod f/3 = D' mod 3, f_0 = 1
rhs = Fr(1, 8) + u3 + K3p / 4
print('(4) Z_45, 28 elements: K_same(D) = %s; K_same(D mod 5) = %s; K_3(D) = %s = %s/33554432; t_1 = 1/8; u_3 = %s; K_same(D\') = %s; K_3(D\') = %s' % (K, Kbar, K3, K3 * 33554432, u3, Kp, K3p))
print('    t_1 + u_3 + (1/4) K_3(D\') = %s = %s/33554432;  K_3(D) <= that: %s' % (rhs, rhs * 33554432, K3 <= rhs))
print('    Proposition 5 there: f = %d; E#T = %s; K_3(D\'\') = %s; E#T + K_3(D\'\')/4 = %s; equal to K_3(D): %s' % (f, ET, K3pp, ET + K3pp / 4, K3 == ET + K3pp / 4))
