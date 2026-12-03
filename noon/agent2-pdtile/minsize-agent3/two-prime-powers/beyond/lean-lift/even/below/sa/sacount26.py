# sacount26.py -- (1) the search's multiset of 26 elements on Z_25025 (family A of the search report), counted
# divisor by divisor by the values of its thirteen pairs (3^13 tuples, each with its number of signings);
# (2) referee saa's signing of 26 different elements of Z_385; (3) Z_35 with every residue once, all signs +;
# (4) the five elements 0..4 of Z_5.   Whole numbers throughout.
import itertools
from fractions import Fraction as F
from math import gcd
import numpy as np


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def prime_factors(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def polydiv_exact(num, den):
    num = num[:]
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = num[i + len(den) - 1] // den[-1]
        for j, dc in enumerate(den):
            num[i + j] -= q[i] * dc
    assert not any(num)
    return q


_PHI = {}


def cyclo(d):
    if d not in _PHI:
        num = [-1] + [0] * (d - 1) + [1]
        for e in divisors(d):
            if e < d:
                num = polydiv_exact(num, cyclo(e))
        _PHI[d] = num
    return _PHI[d]


def vec(q, b):
    """coefficients of X^b modulo Phi_q (q a prime power or any modulus), as a list"""
    phi = cyclo(q)
    deg = len(phi) - 1
    cur = [0] * deg
    cur[0] = 1
    for _ in range(b % q):
        top = cur[-1]
        cur = [0] + cur[:-1]
        if top:
            for i in range(deg):
                cur[i] -= top * phi[i]
    return cur


def tensor_vec(d, b):
    """X^b at a primitive d-th root that is a product of primitive roots of the prime powers of d:
    the tensor product of the vectors modulo the prime powers (the fields are linearly disjoint)."""
    v = np.array([1], dtype=np.int64)
    for p, a in sorted(prime_factors(d).items()):
        v = np.kron(v, np.array(vec(p ** a, b), dtype=np.int64))
    return v


def column_basis(V):
    """V: k x n integer matrix (rows = elements).  Returns the list of the indices of a largest set of
    linearly independent columns (exact, fraction-free elimination on the distinct nonzero columns)."""
    cols = {}
    for j in range(V.shape[1]):
        c = tuple(int(x) for x in V[:, j])
        if any(c) and c not in cols:
            cols[c] = j
    basis = []      # (pivot row, reduced vector)
    chosen = []
    for c, j in cols.items():
        v = list(c)
        for (pr, bv) in basis:
            if v[pr]:
                a, b = bv[pr], v[pr]
                v = [a * x - b * y for x, y in zip(v, bv)]
                g = 0
                for x in v:
                    g = gcd(g, x)
                if g > 1:
                    v = [x // g for x in v]
        if any(v):
            pr = next(i for i, x in enumerate(v) if x)
            basis.append((pr, v))
            chosen.append(j)
    return chosen


def structure(B, d):
    pf = prime_factors(d)
    g = 1
    for p in pf:
        g *= p
    d0 = d // g
    cells = {}
    for b in B:
        bb = b % d
        cc = bb % d0
        y = ((bb - cc) // d0) % g
        cells.setdefault(cc, {})
        cells[cc][y] = cells[cc].get(y, 0) + 1
    return cells, g, d0, pf


def fully_live(B, d):
    cells, g, d0, pf = structure(B, d)
    return all(any(len(set(y % p for y in pl)) == p for pl in cells.values()) for p in pf)


def live_level(B, p, i):
    groups = {}
    for b in B:
        groups.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
    return any(len(s) == p for s in groups.values())


def pattern(B, d):
    pf = prime_factors(d)
    return tuple((p, sum(1 for i in range(1, pf[p] + 1) if live_level(B, p, i))) for p in sorted(pf))


# ---------------------------------------------------------------- (1)
n = 25025
els = [0, 3427, 4427, 5004, 6004, 6930, 10935, 15151, 16151, 16728, 17728, 17865, 21870]
B = [b for b in els for _ in range(2)]
assert len(B) == 26
T = np.array(list(itertools.product((-1, 0, 1), repeat=len(els))), dtype=np.int64)
w = (2 ** (T == 0).sum(axis=1)).astype(np.int64)
assert int(w.sum()) == 2 ** 26
divs = divisors(n)
bad = {}
for d in divs:
    if d == 1:
        bad[1] = T.sum(axis=1) == 0
        continue
    V = np.array([tensor_vec(d, b) for b in els], dtype=np.int64)
    R = V[:, column_basis(V)]
    bad[d] = ~(T @ R).any(axis=1)
anyb = np.zeros(len(T), dtype=bool)
union = np.zeros(len(T), dtype=bool)
tot_nd = 0
print('(1) the search multiset of 26 elements on Z_25025; classes modulo 5:', sorted(sum(1 for b in B if b % 5 == r) for r in range(5)),
      'modulo 7:', sorted(sum(1 for b in B if b % 7 == r) for r in range(7)))
print('signings of sum 0:', int(w[bad[1]].sum()))
for d in divs:
    if d == 1:
        continue
    o = bad[d].copy()
    for e in divs:
        if e < d and d % e == 0:
            o &= ~bad[e]
    nd = int(w[o].sum())
    tot_nd += nd
    anyb |= bad[d]
    union |= o
    fl = fully_live(B, d)
    print('d = %5d  fully live %-5s pattern %-28s cells %2d  n_d = %d   bad at d: %d' % (d, fl, pattern(B, d) if fl else '-', len(structure(B, d)[0]), nd, int(w[bad[d]].sum())))
    assert nd == 0 or fl
Nprime = anyb & ~bad[1]
assert (Nprime == union).all()
print('|N-prime| =', int(w[Nprime].sum()), ' sum of the n_d =', tot_nd, ' (equal: the sets of least divisors are disjoint here)' if tot_nd == int(w[Nprime].sum()) else ' (not equal)')

# ---------------------------------------------------------------- (2)
S = [(7, -1), (33, 1), (34, 1), (66, 1), (67, 1), (68, 1), (70, -1), (126, -1), (155, 1), (156, 1), (209, 1), (217, -1), (242, 1), (243, 1), (244, 1), (245, -1), (273, -1), (275, 1), (276, 1), (277, 1), (329, -1), (330, 1), (331, 1), (332, 1), (336, -1), (365, 1)]
assert len(S) == 26 and len(set(b for b, s in S)) == 26
badat = []
for d in divisors(385):
    if d == 1:
        tot = sum(s for b, s in S)
        if tot == 0:
            badat.append(1)
        continue
    acc = [0] * (len(cyclo(d)) - 1)
    for b, s in S:
        v = vec(d, b)
        acc = [x + s * y for x, y in zip(acc, v)]
    if not any(acc):
        badat.append(d)
least = [d for d in badat if not any(e != d and d % e == 0 for e in badat)]
BS = [b for b, s in S]
print('(2) referee saa\'s signing of 26 different elements of Z_385: sum of the signs', sum(s for b, s in S), '; bad at exactly', badat, '; least divisors', least,
      '; fully live:', [d for d in least if fully_live(BS, d)])

# ---------------------------------------------------------------- (3)
badat = []
for d in divisors(35):
    if d == 1:
        continue
    acc = [0] * (len(cyclo(d)) - 1)
    for b in range(35):
        acc = [x + y for x, y in zip(acc, vec(d, b))]
    if not any(acc):
        badat.append(d)
print('(3) Z_35, every residue once, all signs +: sum 35; bad at exactly', badat, '; least divisors', [d for d in badat if not any(e != d and d % e == 0 for e in badat)])

# ---------------------------------------------------------------- (4)
cnt = 0
for signs in itertools.product((1, -1), repeat=5):
    acc = [0] * 4
    for b, s in zip(range(5), signs):
        acc = [x + s * y for x, y in zip(acc, vec(5, b))]
    if not any(acc) and sum(signs) != 0:
        cnt += 1
cntM = 0
for eta in itertools.product((1, -1), repeat=4):
    acc = [0] * 4
    for b, s in zip(range(1, 5), eta):
        acc = [x + s * y for x, y in zip(acc, vec(5, b))]
    if not any(acc[1:]):
        v5 = -acc[0]
        v1 = -sum(eta)
        if v5 != v1 and (v5 - 4) % 2 == 0:
            cntM += 1
print('(4) the five elements 0, 1, 2, 3, 4 of Z_5 (m = 5): n_5 =', cnt, '; signings eta of the four others in M_5 with v_5 = r (mod 2):', cntM)
