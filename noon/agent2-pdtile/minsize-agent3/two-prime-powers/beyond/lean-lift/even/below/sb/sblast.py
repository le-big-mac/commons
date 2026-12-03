# Checks made at the last revision (after the referees' second looks): each of the referees' own findings formed again.
import itertools
from fractions import Fraction
from math import comb
import numpy as np
import sblib
import sbfive
from sblib import c, omega_base, ceil_div

LIST = [((5, 1),), ((7, 1),), ((5, 2),), ((5, 1), (7, 1)), ((5, 3),), ((5, 2), (7, 1)), ((5, 1), (11, 1)), ((11, 1),),
        ((7, 2),), ((5, 1), (7, 2)), ((5, 1), (13, 1)), ((7, 1), (11, 1)), ((5, 4),), ((5, 3), (7, 1)), ((13, 1),),
        ((5, 1), (7, 1), (11, 1)), ((5, 2), (11, 1)), ((5, 2), (7, 2))]
REST = (Fraction(14671, 10 ** 6) - sum(omega_base(p) for p in LIST)) / 2
P5, P57 = ((5, 1),), ((5, 1), (7, 1))
sbfive.fill_tables(100)
sbfive.fill_two(100)

# 1. from how many cells the term of the pattern 5 in tau* comes
by = {}
t5 = {}
for m in range(24, 101, 2):
    v, wh = sbfive.T5star(m)
    t5[m] = v
    by.setdefault(wh[0], []).append(m)
print("1. the term of the pattern 5 in tau* comes from k cells at the sizes:", {k: by[k] for k in sorted(by)})

# 2. referee sba's estimate for the second lead of Remark (g): the terms of 5 and {5,7} replaced by
#    max(T(m; {5,7}), term of 5 + min(T(m; {5,7}), W'_alpha(1)/2)),  W'_alpha(1) = 4097/16777216 (P2's Lemma J')
W = Fraction(4097, 16777216)
taus = {}
for m in (26, 28, 30, 32, 34, 40):
    terms = {pat: sblib.T(m, pat)[0] for pat in LIST}
    taus[m] = (sum(terms.values()) + REST - terms[P5] + t5[m], terms)
    T57 = terms[P57]
    est = taus[m][0] - t5[m] - T57 + max(T57, t5[m] + min(T57, W / 2))
    print("2. m = %d: tau* = %.7f; with the two terms replaced: %.7f" % (m, float(taus[m][0]), float(est)))

# 3. the loss without Lemma 3 (d), and the part of it at the pattern {5,7}
orig = sblib.three_bounds
def three_nod(m, pat, k, N, h=None):
    b = list(orig(m, pat, k, N, h))
    b[2] = Fraction(10)
    return tuple(b)
sblib.three_bounds = three_nod
sbfive.three_bounds = three_nod
for m in (34, 40):
    terms = {pat: sblib.T(m, pat)[0] for pat in LIST}
    tn = sum(terms.values()) + REST - terms[P5] + sbfive.T5star(m)[0]
    print("3. m = %d: tau* without Lemma 3 (d) is larger by %.9f; of this the pattern {5,7} has %.9f"
          % (m, float(tn - taus[m][0]), float(terms[P57] - taus[m][1][P57])))
sblib.three_bounds = orig
sbfive.three_bounds = orig

# 4. the bound of Lemma 3 (d) at small sizes
print("4. Lemma 3 (d) at the pattern 5, one cell (N = 5), m = 10..18:", [str(orig(m, P5, 1, 5)[2]) for m in range(10, 19, 2)])
print("   Lemma 3 (d) at the pattern {5,7}, one cell, N <= 13, m = 10..30:", [str(orig(m, P57, 1, 11)[2]) for m in range(10, 31, 2)])

# 5. the rank of the occupied places of a comb with two rows on Z_35, against E of Lemma 3 (d)
def cyclo(n, cache={}):
    if n in cache:
        return cache[n]
    num = [0] * (n + 1)
    num[0], num[n] = -1, 1
    for d in range(1, n):
        if n % d == 0:
            den = cyclo(d)
            q = [0] * (len(num) - len(den) + 1)
            r = num[:]
            for i in range(len(q) - 1, -1, -1):
                q[i] = r[i + len(den) - 1] // den[-1]
                for j, dj in enumerate(den):
                    r[i + j] -= q[i] * dj
            assert not any(r)
            num = q
    cache[n] = num
    return num
phi = cyclo(35)
deg = len(phi) - 1
tab = []
v = [1] + [0] * (deg - 1)
for y in range(35):
    tab.append(v[:])
    w = [0] + v
    top = w[deg]
    v = [w[i] - top * phi[i] for i in range(deg)]
tab = np.array(tab, dtype=float)
for corners in ((), ((0, 0),), ((0, 0), (0, 1))):
    places = [(x, y) for y in (0, 1) for x in (1, 2, 3, 4)] + [(0, y) for y in range(2, 7)] + list(corners)
    idx = [(21 * x + 15 * y) % 35 for x, y in places]
    rk = int(np.linalg.matrix_rank(tab[idx]))
    N = len(places)
    E = max(ceil_div(N * 24, 35), 1 + 8)
    print("5. comb with two rows, %d occupied corners: N = %d classes, rank %d, E of Lemma 3 (d) = %d" % (len(corners), N, rk, E))

# 6. all crosses of 10 to 24 elements, and referee sbb's comb of 44 elements
def Ci(n, u):
    if (n + u) % 2 or abs(u) > n:
        return 0
    return comb(n, (n + u) // 2)

def count_formula(rows, col):
    bmax = min(col)
    tot = 0
    for beta in range(-bmax, bmax + 1):
        if beta == 0:
            continue
        pc = 1
        for n in col:
            pc *= Ci(n, beta)
        if pc == 0:
            continue
        pr, pr0 = 1, 1
        for r in rows:
            amax = min(r[1:])
            R = 0
            for alpha in range(-amax, amax + 1):
                t = Ci(r[0], alpha + beta)
                if t:
                    for n in r[1:]:
                        t *= Ci(n, alpha)
                    R += t
            R0 = Ci(r[0], beta)
            for n in r[1:]:
                R0 *= Ci(n, 0)
            pr *= R
            pr0 *= R0
        tot += pc * (pr - pr0)
    return tot

def parts_exact(total, k, mx):
    if k == 0:
        if total == 0:
            yield ()
        return
    for a in range(min(mx, total - (k - 1)), 0, -1):
        if a * k < total:
            break
        for rest in parts_exact(total - a, k - 1, a):
            yield (a,) + rest

for m in range(10, 25, 2):
    n = 0
    best, args = -1, []
    for corner in range(0, m - 9):
        for rsum in range(4, m - corner - 5):
            csum = m - corner - rsum
            for row in parts_exact(rsum, 4, rsum):
                for col in parts_exact(csum, 6, csum):
                    n += 1
                    f = count_formula([[corner] + list(row)], list(col))
                    if f > best:
                        best, args = f, [(corner, row, col)]
                    elif f == best:
                        args.append((corner, row, col))
    print("6. m = %d: %d crosses; the largest share is c_(m-9)/256: %s; attained at (corner, row, column) = %s"
          % (m, n, Fraction(best, 2 ** m) == c(m - 9) / 256, args[:3]))
rows, col = [[26, 1, 1, 1, 1], [1, 2, 2, 2, 2]], [1, 1, 1, 1, 1]
f = count_formula(rows, col)
b = orig(44, P57, 1, 15, h=26)
print("   referee sbb's comb of 44 elements (a row of singles with a corner of 26, a row of pairs with a corner of 1, a column of singles): share/(Lemma 3 (d)) = %.4f" % float(Fraction(f, 2 ** 44) / b[2]))

# 7. the two examples on Z_25 for part 0, item 1
B = [r for r in range(25) for _ in range(2)]
s25 = abs(sum(np.exp(2j * np.pi * b / 25) for b in B))
s5 = abs(sum(np.exp(2j * np.pi * b / 5) for b in B))
print("7. every residue modulo 25 twice, all signs +: |S(zeta_25)| = %.1e, |S(zeta_5)| = %.1e, sum of the signs %d" % (s25, s5, len(B)))
B = [5, 10, 15, 20, 0] + [1, 6, 11, 16, 21]
cnt = cnt0 = 0
for signs in itertools.product((1, -1), repeat=10):
    a25 = abs(sum(s * np.exp(2j * np.pi * b / 25) for s, b in zip(signs, B)))
    a5 = abs(sum(s * np.exp(2j * np.pi * b / 5) for s, b in zip(signs, B)))
    if a25 < 1e-9 and a5 > 1e-9:
        cnt += 1
        cnt0 += sum(signs) == 0
print("   two cells of five singles on Z_25: %d signings bad at 25 and not at 5, %d of them with sum 0" % (cnt, cnt0))
