# sparse.py : the rows that are NOT heavy (two or three classes above 200), at a large even size m, on a grid of rows,
# for the kinds without a sum for E: two even classes, two odd classes, (a, c, 1), one even class and two odd classes.
# Sizes <= 200 take the table's numbers (state-MODE.pkl); every larger size takes the hypothesis
#   O = U*Z, b = W*M, os = V*M, NP = nu*Z, NU = u(r)*M (u(r) from the weights by kappa+, or a constant).
# usage: sparse.py MODE nu u|w U W V -- m1 m2 ...
import sys, pickle
from fractions import Fraction
from math import lgamma, log, exp, sqrt
import tailtab as tt
import __main__
__main__.Tab = tt.Tab

args = sys.argv[1:]
sep = args.index('--')
mode, nu, uarg = args[0], Fraction(args[1]), args[2]
U, W, V = [Fraction(t) for t in args[3:6]]
ms = [int(t) for t in args[sep + 1:]]
with open('state-%s.pkl' % mode, 'rb') as fh:
    T, _ = pickle.load(fh)

KMAX = 300
ps = [p for p in tt.primes_upto(KMAX + 2) if p >= 5]
wt = {}
for qi, q in enumerate(ps):
    prev = 0
    s = 0
    while s + q - 1 <= KMAX:
        A = 1 + s // (q - 1)
        for p in ps[:qi]:
            A *= 2 + s // (p - 1)
        G = A - prev
        prev = A
        single = 1 if s % (q - 1) == 0 else 0
        if single:
            wt[s + q - 1] = wt.get(s + q - 1, 0) + 1
        if G - single and s + q <= KMAX:
            wt[s + q] = wt.get(s + q, 0) + G - single
        s += 1


def lc(r):
    if r < 1:
        return log(0.5)
    return lgamma(r + 1) - lgamma(r // 2 + 1) - lgamma(r - r // 2 + 1) - r * log(2)


def u_of(r):
    if uarg != 'w':
        return Fraction(uarg)
    l0 = lc(r)
    v = sum(wt[k] * 2.0 ** (1 - k) * exp(lc(r - 2 * k + 2) - l0) for k in wt)
    return Fraction(v + 1e-9).limit_denominator(10 ** 12)


def fl(fr, x):
    v = fr.numerator * x // fr.denominator
    return v - v % 2


class Lazy(dict):
    def __init__(self, base, f):
        dict.__init__(self, {r: v for r, v in base.items() if r <= 200})
        self.f = f

    def __missing__(self, r):
        v = self.f(r)
        self[r] = v
        return v


H = tt.Tab()
H.b = Lazy(T.b, lambda r: tt.Z(r) + fl(U, tt.Z(r)) if r % 2 == 0 else fl(W, tt.M(r)))
H.NP = Lazy(T.NP, lambda r: fl(nu, tt.Z(r)))
H.NUo = Lazy(T.NUo, lambda r: fl(u_of(r), tt.M(r)))
H.os = Lazy(T.os, lambda r: fl(V, tt.M(r)))


def grid(lo, hi, par):
    """values of parity par from lo to hi: all up to lo+40, then growing by a tenth."""
    out = []
    v = lo + ((par - lo) % 2)
    while v <= hi:
        out.append(v)
        v2 = v + 2 if v < lo + 40 else v + max(2, (v // 10) // 2 * 2)
        v = v2
    return out


print('# table %s below 201; hypothesis U=%s W=%s V=%s nu=%s u=%s' % (mode, U, W, V, nu, uarg))
for m in ms:
    Zm = tt.Z(m)
    npm = H.NP[m]
    best = {}

    def note(kind, sp, v):
        if kind not in best or v > best[kind][0]:
            best[kind] = (v, sp)
    # two classes, the smaller above 200
    for c in grid(201, m // 2, 0):
        a = m - c
        note('2even', (a, c), H.b[a] * H.b[c] - tt.Z(a) * tt.Z(c))
    for c in grid(201, m // 2, 1):
        note('2odd', (m - c, c), H.PP(m - c, c))
    # (a, c, 1)
    for c in grid(200, (m - 1) // 2, 0) + grid(201, (m - 1) // 2, 1):
        a = m - 1 - c
        if a >= c:
            note('ac1', (a, c, 1), H.R5(a, c))
    # one even class and two odd classes, the two smaller classes together above 200: the smallest class z on a grid
    # from 2 (even) or 3 (odd) up, the middle class on a grid
    n = 0
    for z in grid(2, m // 3, 0) + grid(3, m // 3, 1):
        for y in grid(max(z, 201 - z), (m - z) // 2, 0) + grid(max(z, 201 - z), (m - z) // 2, 1):
            x = m - y - z
            tr = (x, y, z)
            odd = [t for t in tr if t % 2]
            if len(odd) != 2 or x < y:
                continue
            ev = [t for t in tr if t % 2 == 0][0]
            yy, zz = odd
            ii, by = H.R6(ev, yy, zz)
            n += 1
            note('e2odd', tr, ii + tt.Z(ev) * H.PP(yy, zz) + H.O(ev) * H.b[yy] * H.b[zz])
            note('e2odd, II alone', tr, ii)
    room = exp(-lc(m)) / sqrt(m) - 1
    print('m = %d (room %.5f; %d rows of one even and two odd classes): ' % (m, room, n) + '; '.join(
        '%s %.5f %s' % (k, (npm + v[0]) / Zm if k != 'e2odd, II alone' else v[0] / Zm, v[1]) for k, v in sorted(best.items())))
