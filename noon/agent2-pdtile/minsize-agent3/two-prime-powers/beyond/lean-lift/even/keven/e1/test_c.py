"""Proposition C (decorations with elements in only one of the classes 1, 2 modulo 3; the form of shape (1c) after
division), by all signings.   usage: test_c.py seed count"""
import sys, random
import numpy as np
from fractions import Fraction as Fr
from tools import *
seed = int(sys.argv[1]); count = int(sys.argv[2]); rnd = random.Random(seed)
MODS = [9, 27, 45, 63, 81, 135, 225, 315, 405, 189, 15, 105]
def inner(Lp, m):
    k = rnd.randrange(5)
    if k == 0: return [rnd.randrange(Lp) for _ in range(m)]
    if k == 1: return [x for x in [rnd.randrange(Lp) for _ in range(m // 2)] for _ in range(2)] + [0] * (m % 2)
    if k == 2:
        ps = [p for p in (3, 5, 7) if Lp % p == 0]
        if not ps: return [rnd.randrange(Lp) for _ in range(m)]
        p = rnd.choice(ps); out = []
        for t in range(1, p):
            if len(out) + 2 <= m: out += [(t * (Lp // p) + p * rnd.randrange(Lp // p) * rnd.choice([0, 1])) % Lp] * 2
        return out
    if k == 3:
        res = [rnd.randrange(Lp) for _ in range(rnd.randint(1, 3))]; return [rnd.choice(res) for _ in range(m)]
    out = []; j = 1
    while len(out) + 4 <= m and Lp % (3**j) == 0:
        for t in (1, 2): out += [(t * 3**(j - 1) + 3**j * rnd.randrange(Lp // 3**j)) % Lp] * 2
        j += 1
    return out
def gen():
    L = rnd.choice(MODS); t = rnd.choice([1, 2]); n = rnd.choice([1, 2, 2, 3, 4, 4, 5, 6]); c = [x for x in range(L) if x % 3 == t]; k = rnd.randrange(4)
    if k == 0: T = [rnd.choice(c)] * n
    elif k == 1: T = [rnd.choice(c) for _ in range(n)]
    elif k == 2 or L % 9: x = rnd.choice(c); T = [(x + 3 * rnd.randrange(L // 3) * rnd.choice([0, 0, 1])) % L for _ in range(n)]
    else:                    # triples x, x + L/3, x + 2L/3 (in the class of x when 9 | L)
        x = rnd.choice(c); tri = [x, (x + L // 3) % L, (x + 2 * (L // 3)) % L]; T = (tri + tri + [x, x])[:n] if n != 4 else tri + [x]
    assert all(b % 3 == t for b in T)
    return L, T, [3 * x for x in inner(L // 3, rnd.randint(0, 13 - n))]
stat = dict(decs=0, i_pairs=0, i_pos=0, ii_pairs=0, ii_pos=0, ineq24=0, ineq3=0, one=0, flat3=0, eq24=0, fail=0); sizes = {}
for it in range(count):
    L, T, E0 = gen(); D = T + E0; r = len(D); n = len(T)
    S = signs(r); ct = list(range(n)); c0 = list(range(n, r)); par = lambda v: (v - r) % 2 == 0
    V = allvalues(S, D, L); V0 = {d: value(S, E0, c0, d) for d in divisors(L)}
    stat['decs'] += 1; sizes[n] = sizes.get(n, 0) + 1
    Fl9 = np.zeros(1 << r, dtype=bool)
    for d in divisors(L):
        ex, v = V[d]
        if d % 3 == 0 and d % 9:
            m = d // 3; f = flat(S, T, ct, m); e0, v0 = V0[m]; em, vm = V[m]
            stat['i_pairs'] += 1; stat['i_pos'] += int(ex.any())
            if not (np.array_equal(ex, f & e0) and np.array_equal(v[ex], v0[ex]) and not (ex & ~(em & (vm == v))).any()): stat['fail'] += 1; print("FAIL (i)", L, D, d)
        if d % 9 == 0:
            f = flat(S, T, ct, d); e0, v0 = V0[d]; Fl9 |= f
            stat['ii_pairs'] += 1; stat['ii_pos'] += int(ex.any())
            if not (np.array_equal(ex, f & e0) and np.array_equal(v[ex], v0[ex])): stat['fail'] += 1; print("FAIL (ii)", L, D, d)
    cntE = count_distinct([(ex & par(v), v) for ex, v in V.values()])
    cntM = count_distinct([(ex & par(v), v) for d, (ex, v) in V.items() if d % 3])
    cnt0 = count_distinct([(ex & par(v), v) for ex, v in V0.values()])
    sg = S[:, ct].sum(axis=1)
    if n in (2, 4):
        stat['ineq24'] += 1; rhs = cntM + (sg == 0) * (cnt0 - 1)
        if (Fl9 & (sg != 0)).any() or (cntE > rhs).any(): stat['fail'] += 1; print("FAIL 2/4", L, D)
        stat['eq24'] += int(cntE.sum()) == int(rhs.sum())
    elif n == 3:
        stat['ineq3'] += 1; stat['flat3'] += int(Fl9.any())
        if (Fl9 & (np.abs(sg) != 3)).any() or (cntE > cntM + (np.abs(sg) == 3) * cnt0).any(): stat['fail'] += 1; print("FAIL 3", L, D)
    elif n == 1:
        stat['one'] += 1
        if Fl9.any() or (cntE != cntM).any(): stat['fail'] += 1; print("FAIL 1", L, D)
print("seed", seed, stat, "layer sizes:", dict(sorted(sizes.items())))
