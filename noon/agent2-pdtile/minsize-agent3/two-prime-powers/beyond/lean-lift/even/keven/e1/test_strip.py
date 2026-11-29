"""Tests of Lemma 1 (stripping the first layer of 3 on any odd modulus), Lemma 2 (layers of 2 or 4 elements) and
of the counting inequality behind Theorem A, by all signings.   usage: test_strip.py seed count [kind]"""
import sys, random
import numpy as np
from fractions import Fraction as Fr
from tools import *
seed = int(sys.argv[1]); count = int(sys.argv[2]); only = sys.argv[3] if len(sys.argv) > 3 else None
rnd = random.Random(seed)
MODS = [9, 27, 45, 63, 81, 135, 225, 315, 405, 675, 189, 99, 495]
def cls(L, t): return [x for x in range(L) if x % 3 == t]
def layer(L, t, n):          # n elements = t mod 3
    c = cls(L, t); k = rnd.randrange(4)
    if k == 0: return [rnd.choice(c)] * n
    if k == 1: return [x for x in rnd.sample(c, n // 2) for _ in range(2)]
    if k == 2: return [rnd.choice(c) for _ in range(n)]
    x = rnd.choice(c); return [(x + 3 * rnd.randrange(L // 3) * rnd.choice([0, 0, 1])) % L for _ in range(n)]
def inner(Lp, m):            # a decoration of m elements on Z_Lp
    k = rnd.randrange(5)
    if k == 0: return [rnd.randrange(Lp) for _ in range(m)]
    if k == 1: return [x for x in [rnd.randrange(Lp) for _ in range(m // 2)] for _ in range(2)] + [0] * (m % 2)
    if k == 2:               # pairs at the nonzero classes of a prime of Lp, or a chain of 3
        ps = [p for p in (3, 5, 7, 11) if Lp % p == 0]
        if not ps: return [rnd.randrange(Lp) for _ in range(m)]
        p = rnd.choice(ps); out = []
        for t in range(1, p):
            if len(out) + 2 <= m: out += [(t * (Lp // p) * rnd.choice([1, 1, 2]) + p * rnd.randrange(Lp // p) * rnd.choice([0, 1])) % Lp] * 2
        return out
    if k == 3:               # few residues with repetition
        res = [rnd.randrange(Lp) for _ in range(rnd.randint(1, 3))]; return [rnd.choice(res) for _ in range(m)]
    out = []; j = 1          # chain of pairs of 3, residues modulo the other primes at random
    while len(out) + 4 <= m and Lp % (3**j) == 0:
        for t in (1, 2):
            x = t * 3**(j - 1) + 3**j * rnd.randrange(Lp // 3**j); out += [x % Lp] * 2
        j += 1
    return out
def gen():
    L = rnd.choice(MODS); kind = only or rnd.choice(['small', 'small', 'small', 'any', 'six'])
    if kind == 'any':
        r = rnd.randint(2, 12); D = [rnd.randrange(L) for _ in range(r)] if rnd.random() < .5 else layer(L, 1, rnd.randint(0, 4)) + layer(L, 2, rnd.randint(0, 4)) + [3 * x for x in inner(L // 3, rnd.randint(0, 6))]
        return L, D, kind
    if kind == 'six':        # layers that are flat with a nonzero sum: triples x, x + L/3... seen from 9
        D = []
        for t in (1, 2):
            if rnd.random() < .6:
                x = rnd.choice(cls(L, t)); tri = [x, (x + L // 9 * 3) % L, (x + L // 9 * 6) % L]; D += tri + (tri if rnd.random() < .5 else [(y + 9 * rnd.randrange(L // 9)) % L for y in tri])
            else: D += layer(L, t, rnd.choice([2, 4]))
        return L, D + [3 * x for x in inner(L // 3, rnd.randint(0, 13 - len(D)))], kind
    n1 = rnd.choice([2, 2, 4]); n2 = rnd.choice([2, 2, 4])
    D = layer(L, 1, n1) + layer(L, 2, n2)
    return L, D + [3 * x for x in inner(L // 3, rnd.randint(0, 13 - n1 - n2))], kind
stat = dict(decs=0, strip_pairs=0, strip_pos=0, small_layers=0, small_flat=0, ineq=0, ineq_small=0, eq=0, fl_nonzero=0, fail=0)
bykind = {}
best = Fr(0); worst = None
for it in range(count):
    L, D, kind = gen(); r = len(D)
    if r == 0 or r > 13: continue
    S = signs(r); idx = list(range(r))
    c = {t: [i for i in idx if D[i] % 3 == t] for t in (0, 1, 2)}
    D0 = [D[i] // 3 for i in c[0]]; Lp = L // 3; W = c[1] + c[2]
    V = allvalues(S, D, L); Vp = {d: value(S, D0, c[0], d) for d in divisors(Lp)}
    stat['decs'] += 1; bykind[kind] = bykind.get(kind, 0) + 1
    # Lemma 1
    Fl = np.zeros(1 << r, dtype=bool)
    for d in divisors(L):
        if d % 9: continue
        fw = flat(S, [D[i] for i in c[1]], c[1], d) & flat(S, [D[i] for i in c[2]], c[2], d)
        Fl |= fw
        ex, v = V[d]; exp_, vp = Vp[d // 3]
        stat['strip_pairs'] += 1; stat['strip_pos'] += int(ex.any())
        if not (np.array_equal(ex, fw & exp_) and np.array_equal(v[ex], vp[ex])):
            stat['fail'] += 1; print("FAIL Lemma 1", L, D, d)
    # Lemma 2
    sig = {t: S[:, c[t]].sum(axis=1) if c[t] else np.zeros(1 << r, dtype=np.int64) for t in (1, 2)}
    for t in (1, 2):
        if len(c[t]) in (2, 4):
            stat['small_layers'] += 1
            for d in divisors(L):
                f = flat(S, [D[i] for i in c[t]], c[t], d)
                stat['small_flat'] += int(f.any())
                if (f & (sig[t] != 0)).any(): stat['fail'] += 1; print("FAIL Lemma 2", L, D, d, t)
    # the counting inequality (general form), every signing
    par = lambda v: (v - r) % 2 == 0
    cntD = count_distinct([(ex & par(v), v) for ex, v in V.values()])
    cntA = count_distinct([(ex & par(v), v) for d, (ex, v) in V.items() if d % 9])
    cntP = count_distinct([(ex & par(v), v) for ex, v in Vp.values()])
    sw = sig[1] + sig[2]
    rhs = cntA + Fl * (cntP - (sw == 0))
    stat['ineq'] += 1; stat['fl_nonzero'] += int((Fl & (sw != 0)).any())
    if (cntD > rhs).any(): stat['fail'] += 1; print("FAIL counting", L, D)
    if len(c[1]) in (2, 4) and len(c[2]) in (2, 4):
        Z = (sig[1] == 0) & (sig[2] == 0)
        rhs2 = cntA + Z * (cntP - 1)
        stat['ineq_small'] += 1
        if (cntD > rhs2).any(): stat['fail'] += 1; print("FAIL counting, small layers", L, D)
        if int(cntD.sum()) == int(rhs2.sum()): stat['eq'] += 1
        k = Fr(int(cntD.sum()), 1 << r)
        if k > best: best = k; worst = (L, sorted(D))
print("seed", seed, stat, bykind, "largest K_same with small layers", best, float(best), worst)
