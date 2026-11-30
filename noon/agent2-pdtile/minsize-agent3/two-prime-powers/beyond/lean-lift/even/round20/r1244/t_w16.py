"""R1244: test of Lemma W20 (2) and of Statement N16+ on multisets A of sixteen elements on moduli prime to 3
(there N'(A) is the set of all bad signings outside F_0), for EVERY sub-multiset Y of four positions (1820 for each A).
W(A, Y) = sum over eta in N'(A) of w(tau), tau = -(sum of eta on Y), w = 6, 4, 1 for |tau| = 0, 2, 4.
N_5 = the signings outside F_0 bad at 5^(i_1), i_1 the first live level of 5; W_5 its part of the weight.
ASSERTED for every A and every Y:
  A1  W <= 600;
  A2  if N_5 is not empty: |N'| <= |N_5| + 8, W <= W_5 + 48, and W_5 <= 512 / 552 / 520 if level i_1 is one full group
      (4,4,4,2,2) / (6,4,2,2,2) / (8,2,2,2,2) that is all of A, W_5 <= 420 and |N_5| <= 70 otherwise;
  A3  if N_5 is empty: |N'| <= 96 (so W <= 576);
  A4  for the three heavy structures: W_5 equals the formula by the numbers of elements of Y in the classes (hand formula of the proof);
  A5  (added after the first run, for Remark W584) W <= 584, and W <= W_5 + 32 if N_5 is not empty.
Families: named, rand, two5 (two full groups with odd sizes at level 2 of 5), e5, cross (a shape at 5 against a shape at 7, 11 or 13),
and, added after the first run, even5R (a full group with even sizes at level 2 of 5 and R further elements in another class modulo 5).
usage: t_w16.py SEED SECONDS"""
import sys, time, random, itertools
import numpy as np
from collections import Counter
import lib20
from p20 import full_signs
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
COMB = np.array(list(itertools.combinations(range(16), 4)))          # 1820 x 4
LUT = np.array([6, 4, 1])
A16 = full_signs(16); SUM16 = A16.sum(axis=1, dtype=np.int64)
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x
def struct5(B, n):
    i = 1
    while n % 5 ** i == 0:
        groups = {}
        for b in B: groups.setdefault(b % 5 ** (i - 1), Counter())[b % 5 ** i] += 1
        full = sorted((tuple(sorted(c.values(), reverse=True)) for c in groups.values() if len(c) == 5), reverse=True)
        if full: return i, tuple(full), 16 - sum(sum(f) for f in full)
        i += 1
    return None, (), 16
def weights(R):
    """R: k x 16 signs; returns the vector of W over the 1820 sets Y"""
    if len(R) == 0: return np.zeros(len(COMB), dtype=np.int64)
    tau = np.abs(R[:, COMB].sum(axis=2, dtype=np.int64)) // 2
    return LUT[tau].sum(axis=0)
from math import comb
def formula(B, n, i1, sizes):
    """hand formula for W_5 under one full group with even sizes: for each u, the signings with five equal sums 2u have
    in a class of r elements exactly (r-2)/2 signs -u; m = number of signs -u on Y; weight 6, 4, 1 for m = 2, 1 or 3, 0 or 4"""
    cls = {}
    for k, b in enumerate(B): cls.setdefault(b % 5 ** i1, []).append(k)
    out = np.zeros(len(COMB), dtype=np.int64)
    for yi, Y in enumerate(COMB):
        Ys = set(Y.tolist()); dist = {0: 1}
        for c in cls.values():
            r = len(c); p = len(Ys & set(c)); neg = (r - 2) // 2; nd = {}
            for j in range(0, min(p, neg) + 1):
                ways = comb(p, j) * comb(r - p, neg - j)
                for m0, w0 in dist.items(): nd[m0 + j] = nd.get(m0 + j, 0) + w0 * ways
            dist = nd
        out[yi] = 2 * sum(w0 * {0: 1, 1: 4, 2: 6, 3: 4, 4: 1}[m0] for m0, w0 in dist.items())
    return out
SH5 = [(4, 4, 4, 2, 2)] * 6 + [(6, 4, 2, 2, 2)] * 5 + [(8, 2, 2, 2, 2)] * 4 + [(4, 4, 2, 2, 2, -2), (6, 2, 2, 2, 2, -2), (4, 2, 2, 2, 2, -4), (2, 2, 2, 2, 2, -6), (5, 5, 2, 2, 2), (4, 4, 4, 4), (4, 4, 4, 3, 1), (4, 4, 3, 3, 2), (4, 3, 3, 3, 3), (6, 6, 2, 2), (10, 2, 2, 2), (12, 1, 1, 1, 1), (10, 3, 1, 1, 1), (7, 3, 3, 2, 1), (3, 3, 3, 3, 4), (16,)]
SH7 = [(4, 2, 2, 2, 2, 2, 2)] * 5 + [(10, 1, 1, 1, 1, 1, 1)] * 4 + [(7, 4, 1, 1, 1, 1, 1), (8, 3, 1, 1, 1, 1, 1), (6, 5, 1, 1, 1, 1, 1), (6, 3, 3, 1, 1, 1, 1), (5, 4, 3, 1, 1, 1, 1), (4, 3, 3, 3, 1, 1, 1), (4, 4, 4, 1, 1, 1, 1), (3, 3, 2, 2, 2, 2, 2), (8, 8), (16,), (6, 6, 4), (2, 2, 2, 2, 2, 2, 2, -2), (8, 1, 1, 1, 1, 1, 1, -2), (6, 1, 1, 1, 1, 1, 1, -4), (1, 1, 1, 1, 1, 1, 1, -9), (3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)]
SH11 = [(6,) + (1,) * 10, (4, 3) + (1,) * 9, (4,) + (1,) * 10 + (-2,), (1,) * 11 + (-5,), (16,), (8, 8)]
SH13 = [(4,) + (1,) * 12, (16,), (8, 8)]
def labels(shape, q, units):
    """a list of 16 residues modulo q with the class sizes of shape; a negative entry -r: r further elements put into one of the classes used before (so they are not a new class)"""
    out = []; c = 0
    for s in shape:
        if s > 0: out += [c % q] * s; c += 1
        else: out += [rng.randrange(max(c, 1)) % q] * (-s)
    out = (out + out)[:16] if len(out) < 16 else out[:16]
    if units == 2 and all(out[2 * k] == out[2 * k + 1] for k in range(8)):
        pr = [out[2 * k] for k in range(8)]; rng.shuffle(pr); return [x for x in pr for _ in (0, 1)]
    rng.shuffle(out); return out
def gen():
    r = rng.random()
    if r < 0.12:
        n = rng.choice([35, 55, 65, 77, 91, 175, 245, 385, 455]); k = rng.randint(3, 10); pts = [rng.randrange(n) for _ in range(k)]
        B = [rng.choice(pts) for _ in range(8)]; B = [b for b in B for _ in (0, 1)] if rng.random() < 0.7 else B + [rng.choice(pts) for _ in range(8)]
        return B, n, 'rand'
    if r < 0.32 and r >= 0.24:                                    # even5R: a full group with even sizes at level 2 of 5 and R further elements
        n = rng.choice([25, 175, 175, 275]); m = n // 25; sh, R = rng.choice([((4, 4, 2, 2, 2), 2), ((6, 2, 2, 2, 2), 2), ((4, 2, 2, 2, 2), 4), ((2, 2, 2, 2, 2), 6)]); B = []
        l7 = labels(rng.choice(SH7), 7, 2 if rng.random() < 0.6 else 1) if m % 7 == 0 else [0] * 16; pm = [rng.randrange(m) for _ in range(3)]; k = 0
        for c, s in enumerate(sh):
            for _ in range(s): B.append(crt([(25, 5 * c), (m, l7[k] if m == 7 else rng.choice(pm))]) if m > 1 else 5 * c); k += 1
        x = 1 + 5 * rng.randrange(5)
        for t in range(R):
            if t % 2 == 0 and rng.random() < 0.3: x = 1 + 5 * rng.randrange(5)
            B.append(crt([(25, x), (m, l7[k] if m == 7 else rng.choice(pm))]) if m > 1 else x); k += 1
        return B, n, 'even5R'
    if r < 0.24:                                                  # two full groups at level 2 of 5
        n = rng.choice([25, 175, 275, 325]); m = n // 25
        sh = rng.choice([((7, 1, 1, 1, 1), (1, 1, 1, 1, 1), 0), ((5, 3, 1, 1, 1), (1, 1, 1, 1, 1), 0), ((5, 1, 1, 1, 1), (3, 1, 1, 1, 1), 0), ((3, 3, 3, 1, 1), (1, 1, 1, 1, 1), 0), ((3, 3, 1, 1, 1), (3, 1, 1, 1, 1), 0),
                         ((5, 1, 1, 1, 1), (1, 1, 1, 1, 1), 2), ((1, 1, 1, 1, 1), (1, 1, 1, 1, 1), 6), ((3, 1, 1, 1, 1), (3, 1, 1, 1, 1), 2), ((3, 1, 1, 1, 1), (1, 1, 1, 1, 1), 4), ((5, 5, 2, 2, 2), None, 0)])
        B = []; pm = [rng.randrange(m) for _ in range(rng.randint(1, 3))]
        if sh[1] is None:                                         # (5,5,2,2,2) at level 1, each five a full group at level 2: the set E_5
            for c, s in enumerate(sh[0]):
                y = rng.choice(pm)
                for k in range(s): B.append(crt([(25, c + 5 * (k if s == 5 else 0)), (m, y)]) if m > 1 else c + 5 * (k if s == 5 else 0))
            return B, n, 'e5'
        for g, shape in enumerate(sh[:2]):
            for c, s in enumerate(shape):
                y = rng.choice(pm)
                for k in range(s): B.append(crt([(25, g + 5 * c), (m, y if rng.random() < 0.8 else rng.randrange(m))]) if m > 1 else g + 5 * c)
        for k in range(sh[2] // 2):
            x = 2 + 5 * rng.randrange(2); y = rng.choice(pm); B += [crt([(25, x), (m, y)]) if m > 1 else x] * 2
        return B, n, 'two5'
    # cross: a shape at 5 against a shape at 7 (or 11, 13), aligned at random, other primes by a small palette
    q = rng.choice([7, 7, 7, 7, 11, 13]); n = 5 * q; ex = rng.choice([1, 1, 1, 5, 7, 11]) if q == 7 else 1
    if ex == 5 or ex == 7: n *= ex
    elif ex == 11: n *= 11
    s5 = rng.choice(SH5); sq = rng.choice({7: SH7, 11: SH11, 13: SH13}[q]); units = 2 if rng.random() < 0.6 else 1
    l5 = labels(s5, 5, units); lq = labels(sq, q, units)
    if units == 2 and rng.random() < 0.5:                         # align whole classes: sort both
        l5.sort(); lq.sort()
        if rng.random() < 0.5:                                    # class by class at random
            perm = list(range(max(l5) + 1)); rng.shuffle(perm); l5 = sorted(l5, key=lambda x: perm[x])
    B = []; pal = {}
    for a, b in zip(l5, lq):
        res = [(5, a), (q, b)]
        if n % 25 == 0: res[0] = (25, a + 5 * pal.setdefault(('25', a, b if rng.random() < 0.5 else 0), rng.randrange(5) if rng.random() < 0.3 else 0))
        if n % 49 == 0: res[1] = (49, b + 7 * pal.setdefault(('49', a if rng.random() < 0.5 else 0, b), rng.randrange(7) if rng.random() < 0.3 else 0))
        if n % 11 == 0 and q != 11: res.append((11, pal.setdefault(('11', a, b), rng.randrange(11) if rng.random() < 0.2 else 0)))
        B.append(crt(res))
    return B, n, 'cross'
NAMED = [([591, 591, 684, 684, 1176, 1176, 1227, 1227, 1275, 1275, 1467, 1467, 643, 643, 2533, 2533], 35, 'named'),
         ([591, 591, 684, 684, 1176, 1176, 1227, 1227, 1275, 1275, 1467, 1467, 1973, 1973, 1973, 1973], 35, 'named')]
t0 = time.time(); cnt = Counter(); top = {}; metcap = Counter(); k = 0
def note(key, val, B, n):
    if val > top.get(key, (-1,))[0]: top[key] = (val, n, B)
while time.time() - t0 < secs:
    if k < len(NAMED): B, n, fam = NAMED[k]; B = [b % n for b in B]
    else: B, n, fam = gen()
    k += 1; assert len(B) == 16, (fam, B)
    bad = {d: lib20.bad_at(B, d, A16) for d in lib20.divisors(n) if d > 1}
    Np = np.zeros(1 << 16, dtype=bool)
    for d in bad: Np |= bad[d]
    Np &= SUM16 != 0
    i1, full, R = struct5(B, n)
    N5 = (bad[5 ** i1] & (SUM16 != 0)) if i1 else np.zeros(1 << 16, dtype=bool)
    nN, n5 = int(Np.sum()), int(N5.sum())
    W = weights(A16[Np]); W5 = weights(A16[N5]); cnt[fam] += 1
    assert W.max() <= 600, ('A1', B, n, int(W.max()))
    assert W.max() <= 584 and (n5 == 0 or (W <= W5 + 32).all()), ('A5', B, n, int(W.max()))
    st = (full, R)
    if n5:
        assert nN <= n5 + 8 and (W <= W5 + 48).all(), ('A2 +8', B, n, nN, n5)
        heavy = {(((4, 4, 4, 2, 2),), 0): 512, (((6, 4, 2, 2, 2),), 0): 552, (((8, 2, 2, 2, 2),), 0): 520}
        if st in heavy:
            assert W5.max() <= heavy[st], ('A2 cap', B, n, st, int(W5.max()))
            if W5.max() == heavy[st]: metcap[st] += 1
            assert (W5 == formula(B, n, i1, full[0])).all(), ('A4 formula', B, n)
        else: assert n5 <= 70 and W5.max() <= 420, ('A2 other', B, n, st, n5)
        note(('W with N_5 not empty', st), int(W.max()), B, n); note(('W - W_5 with N_5 not empty', ''), int((W - W5).max()), B, n)
        note(('|N\'| - |N_5| with N_5 not empty', ''), nN - n5, B, n)
    else:
        assert nN <= 96, ('A3', B, n, nN)
        note(('W with N_5 empty', ''), int(W.max()), B, n); note(('|N\'| with N_5 empty', ''), nN, B, n)
    note(('W', ''), int(W.max()), B, n)
print('seed %d, %.0f seconds; multisets by family: %s (each with all 1820 sets Y); no assertion failed' % (seed, time.time() - t0, dict(cnt)))
print('multisets in which W_5 met its cap, by structure: %s' % dict(metcap))
for key in sorted(top, key=str): print('   largest %s %s: %d on Z_%d %s' % (key[0], key[1], top[key][0], top[key][1], sorted(top[key][2])))
