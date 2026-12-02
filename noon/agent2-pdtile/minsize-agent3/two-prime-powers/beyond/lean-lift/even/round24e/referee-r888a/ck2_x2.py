# Second look, referee r888a: Remark X (X2) in its new form and Lemma S888 (i), against counts from the definition
# (the exact counter of refcyc.py, all 16777216 signings): for B one full group at a level i of 5 with the way k,
# the signings of S' that are bad at 3^(j_0) 5^i number Q_1 + Q_2 + Q_3, those of them in T_j number Q_j,
# none has sum 0, and there is none unless two unions are large at level i.   usage: ck2_x2.py SECONDS SEED
import sys, time, itertools
from math import comb
import numpy as np
import refcyc as rc

SECS = float(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2])); t0 = time.time()
LARGE = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)]
HEAVY = [(6, 6, 4, 4, 4), (8, 4, 4, 4, 4), (10, 4, 4, 4, 2), (6, 6, 6, 4, 2), (8, 6, 4, 4, 2), (12, 4, 4, 2, 2), (10, 6, 4, 2, 2),
         (14, 4, 2, 2, 2), (16, 2, 2, 2, 2), (8, 6, 6, 2, 2), (8, 8, 4, 2, 2), (12, 6, 2, 2, 2), (10, 8, 2, 2, 2)]

def p(k, s):
    return comb(k, (k + s) // 2) if (k + s) % 2 == 0 and abs(s) <= k else 0

def Q(ka, kb, kc):
    # pairs of N_5(A_ab) x N_5(A_ac) with one part on X_a, by the formula of Lemma S888 (d)
    tot = 0
    for u in (1, -1):
        for u2 in (1, -1):
            pr = 1
            for c in range(5):
                pr *= sum(p(ka[c], s) * p(kb[c], s - 2 * u) * p(kc[c], s - 2 * u2) for s in range(-ka[c], ka[c] + 1))
            tot += pr
    return tot

def is_large(x, y):
    return tuple(sorted((x[c] + y[c] for c in range(5)), reverse=True)) in LARGE

s16 = rc.SUM8.astype(np.int16)
c1 = np.tile(s16, 256); c2 = np.repeat(s16, 256)                    # index h1 + 256*h2
F0 = (c1[:, None] + c2[:, None] + s16[None, :]) == 0
EQ3 = (c1 == c2)[:, None] & (c1[:, None] == s16[None, :])
T = [((c1 != c2)[:, None]) & (c1[:, None] != s16[None, :]),         # sigma(X_1) differs from both others
     ((c2 != c1)[:, None]) & (c2[:, None] != s16[None, :]),
     (s16[None, :] != c1[:, None]) & (s16[None, :] != c2[:, None])]

def count(k, form):
    # form 0: Z_15, j_0 = 1, i = 1 ; form 1: Z_225 = 9*25, j_0 = 2, i = 2 ; form 2: Z_75 = 3*25, j_0 = 1, i = 1 with drawn second digits of 5
    rows = []
    for j in range(3):
        for c in range(5):
            for _ in range(k[j][c]):
                if form == 0:
                    rows.append((j, c))
                elif form == 1:
                    rows.append((3 * j, 5 * c))
                else:
                    rows.append((j, c + 5 * int(rng.integers(0, 5))))
    assert len(rows) == 24
    primes = [[(3, 1), (5, 1)], [(3, 2), (5, 2)], [(3, 1), (5, 2)]][form]
    ks = [(1, 1), (2, 2), (1, 1)][form]
    R = np.array(rows, dtype=np.int64)
    B = rc.bad24(R, primes, ks)
    assert not (B & ~EQ3 & F0).any(), 'a signing with three class sums not all equal, bad there, of sum 0'
    Sp = B & ~EQ3 & ~F0
    return int(Sp.sum()), [int((Sp & T[j]).sum()) for j in range(3)]

def check(k, form):
    n, tj = count(k, form)
    q = [Q(k[0], k[1], k[2]), Q(k[1], k[0], k[2]), Q(k[2], k[0], k[1])]
    assert n == sum(q) and tj == q, (k, form, n, tj, q)
    nl = sum([is_large(k[0], k[1]), is_large(k[0], k[2]), is_large(k[1], k[2])])
    assert n == 0 or nl >= 2, ('S5 > 0 with fewer than two large unions', k)
    for j, (a, b) in enumerate(((1, 2), (0, 2), (0, 1))):
        pass
    # Q_j is 0 unless both unions that hold X_j are large
    assert q[0] == 0 or (is_large(k[0], k[1]) and is_large(k[0], k[2]))
    assert q[1] == 0 or (is_large(k[1], k[0]) and is_large(k[1], k[2]))
    assert q[2] == 0 or (is_large(k[2], k[0]) and is_large(k[2], k[1]))
    return n, nl, q

comps8 = [c for c in itertools.product(range(9), repeat=5) if sum(c) == 8]
def draw_two_large():
    while True:
        pa = tuple(int(x) for x in rng.permutation(LARGE[int(rng.integers(0, 3))]))
        pb = tuple(int(x) for x in rng.permutation(LARGE[int(rng.integers(0, 3))]))
        cand = [c for c in comps8 if all(c[t] <= min(pa[t], pb[t]) for t in range(5))]
        if cand:
            k1 = cand[int(rng.integers(0, len(cand)))]
            return (k1, tuple(pa[t] - k1[t] for t in range(5)), tuple(pb[t] - k1[t] for t in range(5)))
def draw_sizes(sizes):
    # a way with the given sizes of B in the five classes: deal the 24 places to the three classes at random
    while True:
        slots = [c for c in range(5) for _ in range(sizes[c])]
        perm = rng.permutation(24)
        k = [[0] * 5 for _ in range(3)]
        for pos in range(24):
            k[pos // 8][slots[int(perm[pos])]] += 1
        return tuple(tuple(r) for r in k)

stats = {}
def run(kind, k, form):
    n, nl, q = check(k, form)
    key = (kind, 'S5 > 0' if n else 'S5 = 0')
    stats[key] = stats.get(key, 0) + 1
    return n, nl, q

# named ways
n, nl, q = run('named', ((8, 0, 0, 0, 0), (8, 0, 0, 0, 0), (0, 2, 2, 2, 2)), 0)
print('the kind of (f), k = ((8,0,0,0,0), (8,0,0,0,0), (0,2,2,2,2)) on Z_15: S5 =', n, ' Q =', q, ' large unions:', nl)
assert n == 6272 and q == [0, 0, 6272]
n, nl, q = run('named', ((0, 0, 0, 0, 8), (2, 2, 2, 2, 0), (2, 2, 2, 2, 0)), 0)
print('the way of the largest W, k = ((0,0,0,0,8), (2,2,2,2,0), (2,2,2,2,0)): S5 =', n, ' Q =', q, ' large unions:', nl)
n, nl, q = run('named', ((2, 0, 2, 2, 2), (0, 4, 0, 4, 0), (2, 2, 2, 0, 2)), 0)
print('the way of the map\'s multiset, k = ((2,0,2,2,2), (0,4,0,4,0), (2,2,2,0,2)): S5 =', n, ' Q =', q, ' large unions:', nl)
assert n == 896 and q == [384, 128, 384]
# a way that is not heavy with three large unions (the text's M6): (1,1,2,2,2), (3,1,2,2,0), (1,3,2,0,2)
n, nl, q = run('named', ((1, 1, 2, 2, 2), (3, 1, 2, 2, 0), (1, 3, 2, 0, 2)), 0)
print('not heavy, three large unions, k = ((1,1,2,2,2), (3,1,2,2,0), (1,3,2,0,2)): S5 =', n, ' Q =', q, ' large unions:', nl)
sys.stdout.flush()
big = (0, None)
while time.time() - t0 < SECS:
    u = rng.random()
    form = 0 if rng.random() < 0.7 else (1 if rng.random() < 0.5 else 2)
    if u < 0.45:
        kind = 'two unions large by draw'; k = draw_two_large()
    elif u < 0.75:
        kind = 'heavy list, drawn way'; L = HEAVY[int(rng.integers(0, 13))]; k = draw_sizes(tuple(int(x) for x in rng.permutation(L)))
    else:
        kind = 'one full group, not heavy'
        while True:
            sz = [1, 1, 1, 1, 1]
            for _ in range(19):
                sz[int(rng.integers(0, 5))] += 1
            if any(x % 2 for x in sz):
                break
        k = draw_sizes(tuple(sz))
    if any(sum(k[j][c] for j in range(3)) == 0 for c in range(5)):
        continue                                   # not one full group: a class of the five is empty
    n, nl, q = run(kind + (', Z_15' if form == 0 else (', Z_225 (levels 2, 2)' if form == 1 else ', Z_75 with second digits')), k, form)
    if n > big[0]:
        big = (n, k)
print('multisets counted, by kind and by S5:')
for key in sorted(stats):
    print('   ', key, stats[key])
print('largest S5 met:', big)
print('asserted on each: no signing with three class sums not all equal that is bad at 3^(j_0) 5^i has sum 0; their number is Q_1 + Q_2 + Q_3;')
print('   those of them in T_j number exactly Q_j; the number is 0 unless two unions are large at level i; Q_j = 0 unless both unions that hold X_j are large')
print('ck2_x2: every assertion passed   [%.0f s]' % (time.time() - t0))
