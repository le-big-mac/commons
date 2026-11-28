"""Referee, second look: the author's new numbers again, and Corollary 2's own count, directly on Z_L.

 A  the table of section 4 with xi(6) = 1/32 and ONE uniform bound x for every even n >= 8: x = 0.0474 and 0.0475
    (exact fractions, sizes <= 100), and the tail n_2 > 100 with x = 0.0474 and c_102 exact.
 B  Proposition C in its new wording: each top class on one arbitrary residue of its class, copies of 0, p = 3, 5, 7.
 C  the product of the chain of 3 of depth 4 (at 0 mod 5) with pairs for 5 (at 0 mod 81) on Z_405; the product of the
    odd structures {1, 2} on Z_3 and {1, 2, 3, 4} on Z_5.
 D  Corollary 2's count itself: on Z_L, for every signing (grouped by the sums of the copies of each residue modulo L),
    the number of DISTINCT values among the v_(3^i), 1 <= i <= a, that differ from v_1, by parity; its expectation
    against 1/6 (and 1/2), against K_same(D mod 3^a) - 1 (and K_other(D mod 3^a)) computed separately on Z_(3^a), and
    against what K(L, D) credits to the divisors 3^i (a value is credited to the smallest divisor of L where it is
    met, so a value met at 5 before 9 is not credited to 9: that sum can be smaller than the corollary's count).
    The value at a root of order 3^i is also evaluated in floating point at the L-th root of unity exp(2 pi i / 3^i)
    with the residues modulo L, and compared with the exact test, state by state.
usage: second.py seed count"""
import sys, random, math
from fractions import Fraction as F
from math import comb
from collections import Counter
import numpy as np
from kk import K, vec, factorize

rng = random.Random(int(sys.argv[1])); cnt = int(sys.argv[2])
def Pn(n, w): return F(comb(n, (n + w) // 2), 2 ** n) if (n + w) % 2 == 0 and abs(w) <= n else F(0)
def c(n): return F(comb(n, n // 2), 2 ** n)

# A
def e(n1, n2): return sum(Pn(n1, w) * Pn(n2, w) for w in range(-min(n1, n2), min(n1, n2) + 1) if w != 0)
def Phi(n1, n2, x):
    xi = lambda n: F(0) if n <= 4 else (F(1, 32) if n == 6 else x)
    c1, c2, x1, x2 = c(n1), c(n2), xi(n1), xi(n2); h1, h2 = min(F(1, 4), c1), min(F(1, 4), c2)
    return e(n1, n2) + F(1, 6) * (c1 * c2 + x1 * x2) + F(7, 6) * (max(h1 * x2 + x1 * c2, c1 * x2 + x1 * h2) + x1 * x2)
ev = list(range(0, 101, 2))
for x in (F(474, 10000), F(475, 10000)):
    vals = sorted(((Phi(n1, n2, x), n1, n2) for i, n1 in enumerate(ev) for n2 in ev[i:] if (n1, n2) not in ((0, 0), (2, 2))), reverse=True)
    above = [(n1, n2) for v, n1, n2 in vals if v > F(1, 6)]; eq = [(n1, n2) for v, n1, n2 in vals if v == F(1, 6)]
    v, n1, n2 = vals[0]
    print(f"A: uniform bound {float(x):.4f} from eight elements on: largest Phi off (0,0), (2,2): {float(v):.6f} at ({n1},{n2}), 1/6 - it = {float(F(1,6)-v):.6f}; "
          f"pairs above 1/6: {above}; equal to 1/6: {eq}")
x = F(474, 10000); c102 = c(102); tail = c102 + F(7, 6) * x * (1 + c102) + F(4, 3) * x * x
print(f"A: tail with 0.0474 and c_102 exact: {float(tail):.6f} < 1/6: {tail < F(1, 6)}; with c_102 replaced by 0.0791: {0.0791 + 7/6*0.0474*1.0791 + 4/3*0.0474**2:.6f}")

# B
nB = 0; badB = 0; nz = 0; nl = 0; byp = Counter()
for _ in range(cnt):
    p, kmax, nmax = rng.choice([(3, 4, 4), (5, 3, 2), (7, 2, 2), (3, 3, 6), (5, 2, 4)]); k = rng.randrange(1, kmax + 1); q = p ** k
    sizes = [[rng.choice([0, 2, 2, 1, 3, 4, 6][:(5 if nmax < 6 else 7)]) if nmax >= 4 else rng.choice([0, 1, 2, 2]) for _ in range(p - 1)] for _ in range(k)]
    st = 1
    for row in sizes:
        for m in row: st *= m + 1
    if st > 600_000: continue
    D = []; lifted = False
    for j, row in enumerate(sizes):
        for t, m in zip(range(1, p), row):
            u = rng.randrange(q // p ** (j + 1)); lifted |= (u != 0 and m > 0)
            D += [(t * p ** j + p ** (j + 1) * u) % q] * m
    z = rng.random() < 0.5
    if z: D += [0] * rng.randrange(1, 4)
    val = F(0)
    for row in reversed(sizes):
        ee = F(0)
        for w in range(-max(row), max(row) + 1):
            if w and w % 2 == 0:
                y = F(1)
                for m in row: y *= Pn(m, w)
                ee += y
        zz = F(1)
        for m in row: zz *= Pn(m, 0)
        val = ee + zz * val
    s, o, _ = K(q, D); nB += 1; nz += z; nl += lifted; byp[p] += 1
    if s != 1 + val: badB += 1; print("B DIFFERS", q, sorted(D), s, 1 + val)
print(f"B: Proposition C, new wording: {nB} chains ({dict(sorted(byp.items()))} by prime; depth 1 included; {nl} with a residue other than t p^(j-1), {nz} with copies of 0): {badB} differ from the formula")

# C
def crt(L, conds): return next(x for x in range(L) if all(x % m == r % m for m, r in conds))
D = [crt(405, [(81, y), (5, 0)]) for y in (1, 2, 3, 6, 9, 18, 27, 54) for _ in range(2)] + [crt(405, [(81, 0), (5, B)]) for B in (1, 2, 3, 4) for _ in range(2)]
s, o, per = K(405, D)
print(f"C: chain of 3 of depth 4 (at 0 mod 5) with pairs for 5 (at 0 mod 81), {len(D)} elements on Z_405: K_same = {s}; "
      + "; ".join(f"{d}:{a}" for d, (a, b) in per.items()) + f"; 15, 45, 135, 405 together: {sum(per.get(d, (F(0), 0))[0] for d in (15, 45, 135, 405))}")
s, o, per = K(15, [5, 10, 3, 6, 9, 12])
print(f"C: the product of {{1, 2}} on Z_3 and {{1, 2, 3, 4}} on Z_5, that is {{5, 10}} with {{3, 6, 9, 12}} on Z_15: K_same = {s}, K_other = {o}; "
      + "; ".join(f"{d}: same {a}, other {b}" for d, (a, b) in per.items()))

# D
def cor2(L, D):
    """Corollary 2's count on Z_L: (E #distinct v_(3^i) != v_1 of the parity of r, the same of the other parity), and the number of states where float and exact differ"""
    a3 = ([k for pp, k in factorize(L) if pp == 3] + [0])[0]
    cn = Counter(b % L for b in D); res = sorted(cn); mult = [cn[b] for b in res]; r = sum(mult); n = len(res)
    ns = 1
    for k in mult: ns *= k + 1
    C = np.zeros((ns, n), dtype=np.int64); W = np.ones(ns, dtype=np.int64); rep = ns
    for j in range(n):
        m = mult[j] + 1; rep //= m
        C[:, j] = np.tile(np.repeat(np.arange(-mult[j], mult[j] + 1, 2), rep), ns // (rep * m))
        W *= np.tile(np.repeat(np.array([comb(mult[j], t) for t in range(m)], dtype=np.int64), rep), ns // (rep * m))
    v1 = -C.sum(axis=1); seen = []; same = 0; other = 0; disagree = 0
    for i in range(1, a3 + 1):
        d = 3 ** i
        A = np.stack([vec(d, b) for b in res], axis=1)
        ok = np.ones(ns, dtype=bool)                                   # every coordinate but that of 1 must vanish
        if A.shape[0] > 1:
            for row in np.unique(A[1:], axis=0):                       # (row by row over the distinct rows: memory)
                if row.any(): ok &= (C @ row == 0)
        v = -(C @ A[0])
        z = C.astype(np.float64) @ np.exp(2j * np.pi * (np.array(res) * (L // d) % L) / L)       # at the L-th root of unity of order 3^i
        okf = (np.abs(z.imag) < 1e-9) & (np.abs(z.real - np.round(z.real)) < 1e-9)
        disagree += int((okf != ok).sum()) + int((ok & (-np.round(z.real).astype(np.int64) != v)).sum())
        new = ok & (v != v1)
        for ok2, v2 in seen: new &= ~(ok2 & (v2 == v))
        par = (v - r) % 2 == 0
        same += int(W[new & par].sum()); other += int(W[new & ~par].sum()); seen.append((ok, v))
    return F(same, 2 ** r), F(other, 2 ** r), disagree, a3
def pairs(xs): return [x for x in xs for _ in range(2)]
def mult_spec(spec):
    out = []
    for t in spec.split(','):
        b, _, k = t.partition('^'); out += [int(b)] * (int(k) if k else 1)
    return out
st = Counter(); big = F(0); bigo = F(0); kinds = Counter()
def one(L, D, kind):
    global big, bigo
    cs, co, dis, a3 = cor2(L, D)
    s3, o3, _ = K(3 ** a3, [b % 3 ** a3 for b in D]) if a3 else (F(1), F(0), None)
    s, o, per = K(L, D)
    t = sum(x for d, (x, y) in per.items() if d > 1 and 3 ** a3 % d == 0)
    st['decorations'] += 1; kinds[kind] += 1
    st['count >= 1/6 or other > 1/2 (FAILURE)'] += int(not (cs < F(1, 6) and co <= F(1, 2)))
    st['count differs from K_same(D mod 3^a) - 1, or the other from K_other(D mod 3^a)'] += int(cs != s3 - 1 or co != o3)
    st['states where the floating-point and the exact test differ'] += dis
    st['with a positive count'] += int(cs > 0)
    st['credited sum above the count'] += int(t > cs)
    st['credited sum below the count'] += int(t < cs)
    st['with an element not = 0 modulo another prime of L'] += int(any(b % (L // 3 ** a3) != 0 for b in D))
    big = max(big, cs); bigo = max(bigo, co)
    return cs, t
for _ in range(cnt):                                                   # the three kinds of the first look, and overlays
    L = rng.choice([15, 45, 105, 135, 315, 21, 63, 75, 225]); r = rng.randrange(2, 13); kind = rng.randrange(5)
    if kind == 0: D = [rng.randrange(L) for _ in range(r)]
    elif kind == 1: D = [x for _ in range(r // 2) for x in [rng.randrange(L)] * 2]
    elif kind == 2:
        pool = [rng.randrange(L) for _ in range(4)]; D = [rng.choice(pool) for _ in range(r)]
    else:                                                              # the chain of 3 (pairs or fours), each residue lifted at random modulo the other primes
        a3 = [k for pp, k in factorize(L) if pp == 3][0]; M = L // 3 ** a3; D = []
        for j in range(a3):
            for t in (1, 2):
                x = crt(L, [(3 ** a3, t * 3 ** j), (M, rng.randrange(M))]); D += [x] * rng.choice([2, 2, 4] if kind == 3 else [1, 2, 3])
        D += [crt(L, [(3 ** a3, 0), (M, rng.randrange(M))]) for _ in range(rng.randrange(0, 4))]
        if len(D) > 16: D = D[:16]
    one(L, D, ['random', 'pairs', 'few residues', 'chain of 3 lifted, even classes', 'chain of 3 lifted, any classes'][kind])
named = [("Proposition O, q = 5", 15, pairs([1, 11, 12, 3, 9])), ("Proposition O, q = 7", 21, pairs([1, 8, 9, 3, 18, 12, 6])),
         ("table, Z_405", 405, pairs([6, 18, 27, 164, 244, 246, 297, 333])),
         ("table, Z_3645", 3645, mult_spec("6^2,18^2,27^2,738^2,810^2,1215^2,1459^2,1461^2,1512^2,1620^2,2189^2,2430^2")),
         ("table, Z_25515", 25515, pairs([738, 810, 3672, 5104, 6075, 7296, 9479, 14598, 19686, 19737, 23085, 23490])),
         ("table, Z_127575", 127575, pairs([5104, 6075, 9479, 17502, 24840, 26253, 45201, 48600, 102870, 110835, 111555, 125550])),
         ("brief's record, Z_2835", 2835, [406, 2107, 2513, 1379, 651, 2352, 168, 1869, 171, 1467, 2448, 909, 351, 1647, 108, 1404, 1755, 1350, 540, 135]),
         ("16 elements on Z_315 (section 8)", 315, mult_spec("35^2,45,63,70^2,90,105,126,135,180,189,210,225,252,270")),
         ("twelve on Z_105 (type OO)", 105, [15, 30, 45, 60, 75, 90, 21, 42, 63, 84, 35, 70])]
for name, L, D in named:
    cs, t = one(L, D, 'named')
    print(f"D: {name}: Corollary 2's count = {cs} = {float(cs):.6f}; credited to the divisors 3^i by K(L, D): {t}")
print(f"D: {st['decorations']} decorations ({dict(kinds)}): " + "; ".join(f"{k}: {v}" for k, v in st.items() if k != 'decorations')
      + f"; largest count of the parity of r: {big} = {float(big):.6f}; largest of the other parity: {bigo}")
