# A test of Lemma 3 (d) (and of Lemmas 2, 3 (c)) beyond eighteen elements, at the pattern {5, 7} with one cell, by an exact
# formula in integers: "combs" on Z_35 = Z_5 x Z_7: j full rows (cosets of order 5, y = 0..j-1) across one column (the coset
# of order 7, x = 0).  j = 1 is referee sbb's family of crosses; j = 2 is a second family.
# Bad at 35 iff the class sums have the form a_(x,y) = f_x + g_y with 0 at the empty places (kconst/one (1.3), twice):
# rows y < j: the sums at x != 0 are equal (alpha_y) and the corner (0, y) has alpha_y + beta; column y >= j: every sum is beta.
# Then bad at 5 iff beta = 0, bad at 7 iff every alpha_y = 0.  So the number of signings bad at 35 and at neither 5 nor 7 is
#   sum over beta != 0 of  prod_{y >= j} C(col_y; beta) * ( prod_{y < j} R_y(beta) - prod_{y < j} R0_y(beta) ),
#   R_y(beta) = sum_alpha C(corner_y; alpha + beta) prod_{x != 0} C(n_xy; alpha),  R0_y(beta) = C(corner_y; beta) prod_{x != 0} C(n_xy; 0),
# C(n; u) the number of signings of n signs with sum u (C(0; u) = 1 for u = 0, else 0).
# usage: sbcomb.py SEED DRAWS
import sys
import random
from fractions import Fraction
from math import comb
import numpy as np
from sblib import c, three_bounds, T

SEED, DRAWS = int(sys.argv[1]), int(sys.argv[2])
rnd = random.Random(SEED)
P57 = ((5, 1), (7, 1))


def Ci(n, u):
    if (n + u) % 2 or abs(u) > n:
        return 0
    return comb(n, (n + u) // 2)


def count_formula(rows, col):
    """rows: list of j lists of 5 sizes (x = 0..4; the corner x = 0 may be 0); col: the 7 - j sizes of the column, y >= j."""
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


def multiset(rows, col):
    B = []
    j = len(rows)
    for y, r in enumerate(rows):
        for x, n in enumerate(r):
            B += [(21 * x + 15 * y) % 35] * n
    for i, n in enumerate(col):
        B += [(15 * (j + i)) % 35] * n
    return B


def count_signings(B):
    m = len(B)
    bad = {}
    for d in (35, 7, 5):
        z = np.exp(2j * np.pi * (np.array(B) % d) / d)
        vals = np.zeros(1, dtype=np.complex128)
        for t in range(m):
            vals = np.concatenate((vals + z[t], vals - z[t]))
        bad[d] = np.abs(vals) < 1e-8
    return int(np.count_nonzero(bad[35] & ~bad[7] & ~bad[5]))


def draw(m, j):
    """a random comb of m elements with j rows, with the parities that a signing needs (the column of the parity of beta, a
    row of the parity of its alpha, a corner of the parity of alpha + beta); small sizes, the rest at one or two heavy places"""
    while True:
        pb = rnd.randrange(2)
        col = [rnd.choice((1, 1, 1, 3)) if pb else rnd.choice((2, 2, 2, 4)) for _ in range(7 - j)]
        rows = []
        for _ in range(j):
            pa = rnd.randrange(2)
            r = [rnd.choice((1, 1, 1, 3)) if pa else rnd.choice((2, 2, 4)) for _ in range(4)]
            corner = rnd.choice((1, 1, 3)) if (pa + pb) % 2 else rnd.choice((0, 0, 2))
            rows.append([corner] + r)
        left = m - sum(sum(r) for r in rows) - sum(col)
        if left < 0 or left % 2:
            continue
        places = [("r", y, x) for y in range(j) for x in range(5)] + [("c", i) for i in range(7 - j)]
        k = 1 if rnd.random() < 0.7 else 2
        for t in range(k):
            add = left if t == k - 1 else 2 * rnd.randrange(left // 2 + 1)
            left -= add
            p = rnd.choice(places)
            if p[0] == "r":
                rows[p[1]][p[2]] += add
            else:
                col[p[1]] += add
        return rows, col


# 1. the formula against counts of signings, small sizes
chk = pos = 0
for j, sizes in ((1, (10, 12, 14, 16)), (2, (18,))):
    for m in sizes:
        for _ in range(12):
            rows, col = draw(m, j)
            f = count_formula(rows, col)
            assert f == count_signings(multiset(rows, col)), (rows, col)
            chk += 1
            pos += f > 0
print("the formula equals the count of signings (bad at 35, not at 5, not at 7) in %d combs of 10 to 18 elements (%d with a signing)" % (chk, pos))

# 2. referee sbb's best cross: the column (m - 9, 1, 1, 1, 1, 1), four singles in the row, an empty corner: share c_(m-9)/256
for m in range(10, 61, 2):
    f = count_formula([[0, 1, 1, 1, 1]], [m - 9, 1, 1, 1, 1, 1])
    assert Fraction(f, 2 ** m) == c(m - 9) / 256
print("the cross with an empty corner, four singles and the column (m - 9, 1, 1, 1, 1, 1) has the share c_(m-9)/256 for every even m from 10 to 60")

# 3. the bounds at 26 to 44 elements
print("  m  j  combs  with a signing  largest share   /Lemma 2 (true h)  /Lemma 3 (c)  /Lemma 3 (d)  /the least with ceil(m/N)  /T(m; {5,7})")
for j in (1, 2):
    for m in range(26, 45, 2):
        n = npos = 0
        best = [Fraction(0)] * 6
        Tm = T(m, P57)[0]
        seen = set()
        for it in range(DRAWS):
            rows, col = draw(m, j)
            key = (tuple(tuple(r) for r in rows), tuple(col))
            if key in seen:
                continue
            seen.add(key)
            f = count_formula(rows, col)
            n += 1
            if f == 0:
                continue
            npos += 1
            share = Fraction(f, 2 ** m)
            sizes = [x for r in rows for x in r if x > 0] + list(col)
            N, h = len(sizes), max(sizes)
            b1, b2, b3 = three_bounds(m, P57, 1, N, h=h)
            assert share <= b1 and share <= b2 and share <= b3, ("a bound exceeded", rows, col)
            t = min(three_bounds(m, P57, 1, N))
            assert share <= t and share <= Tm
            for i, q in enumerate((share, share / b1, share / b2, share / b3, share / t, share / Tm)):
                if q > best[i]:
                    best[i] = q
        print(" %3d %2d %6d %6d          %.3e       %.4f           %.4f        %.4f        %.4f                  %.4f"
              % (m, j, n, npos, float(best[0]), float(best[1]), float(best[2]), float(best[3]), float(best[4]), float(best[5])), flush=True)
