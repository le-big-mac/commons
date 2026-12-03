"""Two last checks: from how many cells the term of the pattern 5 comes at 72..98; my comb formula against counts of signings."""
import sys
import io
import itertools
import contextlib
from fractions import Fraction as F
from math import comb, prod

with contextlib.redirect_stdout(io.StringIO()):
    import reftau as R

cells = {}
for m in range(24, 102, 2):
    cells.setdefault(R.term5_star(m)[1], []).append(m)
print("the term of the pattern 5 in tau* comes from k cells at the even sizes 24..100:", cells)
print("tau*(m) <= 0.0034766 for every even m from 34 to 100:", all(R.tau_star(m) <= F(34766, 10 ** 7) for m in range(34, 102, 2)))


def Pn(n, u):
    if n == 0:
        return F(1) if u == 0 else F(0)
    if (n + u) % 2 or abs(u) > n:
        return F(0)
    return F(comb(n, (n + u) // 2), 2 ** n)


def comb_share(rows, col):
    tot = F(0)
    for be in range(-min(col), min(col) + 1):
        if be == 0:
            continue
        pc = prod(Pn(n, be) for n in col)
        if pc == 0:
            continue
        full, zero = F(1), F(1)
        for corner, sizes in rows:
            full *= sum(Pn(corner, al + be) * prod(Pn(n, al) for n in sizes) for al in range(-min(sizes), min(sizes) + 1))
            zero *= Pn(corner, be) * prod(Pn(n, 0) for n in sizes)
        tot += pc * (full - zero)
    return tot


XA = {a: next(y for y in range(35) if y % 5 == a and y % 7 == 0) for a in range(5)}
XB = {b: next(y for y in range(35) if y % 5 == 0 and y % 7 == b) for b in range(7)}


def crt(a, b):
    return next(x for x in range(35) if x % 5 == a and x % 7 == b)


def brute(elems):
    """signings bad at 35 and neither at 5 nor at 7, by class sums in integers:
    bad at 35 iff the class sums are lam[b] + mu[a]; bad at 5 iff the five sums modulo 5 are equal; the same for 7"""
    cnt = 0
    for signs in itertools.product((1, -1), repeat=len(elems)):
        s = [0] * 35
        for e, sg in zip(elems, signs):
            s[e] += sg
        base = s[0]
        if any(s[x] != s[XA[x % 5]] + s[XB[x % 7]] - base for x in range(35)):
            continue
        s5 = [sum(s[x] for x in range(35) if x % 5 == a) for a in range(5)]
        s7 = [sum(s[x] for x in range(35) if x % 7 == b) for b in range(7)]
        if len(set(s5)) == 1 or len(set(s7)) == 1:
            continue
        cnt += 1
    return cnt


def build(rows, col):
    elems = []
    for bi, (corner, sizes) in enumerate(rows):
        elems += [crt(0, bi)] * corner
        for a, n in zip(range(1, 5), sizes):
            elems += [crt(a, bi)] * n
    for b, n in zip(range(len(rows), 7), col):
        elems += [crt(0, b)] * n
    return elems


for rows, col in (([(0, (1, 1, 1, 1)), (0, (1, 1, 1, 1))], (1, 1, 1, 1, 1)),
                  ([(2, (1, 1, 1, 1)), (0, (1, 1, 1, 1))], (1, 1, 1, 1, 1)),
                  ([(1, (2, 1, 1, 2)), (0, (1, 1, 1, 1))], (1, 1, 1, 1, 1)),
                  ([(1, (2, 2, 2, 2)), (2, (1, 1, 1, 1))], (1, 1, 1, 1, 1)),
                  ([(0, (1, 1, 1, 1))], (3, 1, 1, 1, 1, 1)),
                  ([(2, (1, 1, 1, 1))], (1, 1, 1, 1, 1, 1))):
    el = build(rows, col)
    b = brute(el)
    f = comb_share(rows, col) * 2 ** len(el)
    print("comb", rows, col, ":", len(el), "elements; count over all signings", b, "; formula", f, "; equal:", b == f)
