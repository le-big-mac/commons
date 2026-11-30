"""R884, ADDED AFTER THE REPORT (the referee's E3; this program is mine): the set S' on Z_15 for EVERY multiset of twenty elements of
Z_15 with classes (8,8,4) modulo 3, up to the order of the five classes modulo 5.  Such a multiset is five cells (x_t, y_t, z_t), the
numbers of elements of X, Y, Z in the class t modulo 5 (empty classes allowed), with sums 8, 8, 4.
By Statement Z15 of the text: S' = the signings with s_Y(t) - s_X(t) = d1 and s_Z(t) - s_X(t) = d2 for all five t, where (d1, d2) is
one of +-(2,0) [Y has the odd sum], +-(0,2) [Z has the odd sum], +-(2,2) [X has the odd sum]; N' on Z_15 = five equal class sums
other than 0; S' and N' meet in the signings that have, besides, s_X(t) the same for all t.  So every number here is a product over
the five cells.  ASSERTED: no signing has the differences (2,-2) (three different sums); for the triples under (4,4,4,4,4) the numbers
of Lemma Q (3); and, on a sample of triples (random ones, and the largest of every heavy list), that |S'|, its kinds, |N'| and
|S' u N'| by these formulas are EQUAL to the exact counts over all 2^20 signings (fast20.bad_sets).
usage: census15r.py SEED SAMPLE"""
import sys, time, random
from math import comb, prod
import numpy as np
seed, nsample = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
def Nk(k, s): return comb(k, (k + s) // 2) if abs(s) <= k and (k + s) % 2 == 0 else 0
CELLS = [(x, y, z) for x in range(9) for y in range(9) for z in range(5)]
KIND = {'Y': (2, 0), 'Z': (0, 2), 'X': (2, 2)}
G = {}; H = {}; G3 = {}
for c in CELLS:
    x, y, z = c
    for k, (d1, d2) in KIND.items():
        h = [Nk(x, a) * Nk(y, a + d1) * Nk(z, a + d2) for a in range(-8, 9)]
        H[c, k] = h; G[c, k] = sum(h)
    G3[c] = sum(Nk(x, a) * Nk(y, a + 2) * Nk(z, a - 2) for a in range(-8, 9))
def numbers(cols):
    """|S'|, by kind (X, Y, Z odd), |N'|, |S' n N'|, |S' u N'| on Z_15, and the count for the differences (2,-2)"""
    k = {q: 2 * prod(G[c, q] for c in cols) for q in KIND}
    s = k['X'] + k['Y'] + k['Z']
    sizes = [sum(c) for c in cols]
    n = sum(prod(Nk(m, v) for m in sizes) for v in range(-12, 13) if v != 0)
    inter = 2 * sum(prod(H[c, q][a] for c in cols) for q in KIND for a in range(17))
    three = prod(G3[c] for c in cols)
    return s, k['X'], k['Y'], k['Z'], n, inter, s + n - inter, three
triples = []
def rec(start, left, acc):
    if len(acc) == 4:
        if min(left) < 0: return
        c = left
        if CELLS.index(c) >= start: triples.append(tuple(acc) + (c,))
        return
    for i in range(start, len(CELLS)):
        x, y, z = CELLS[i]
        if x > left[0] or y > left[1] or z > left[2]: continue
        rec(i, (left[0] - x, left[1] - y, left[2] - z), acc + [CELLS[i]])
rec(0, (8, 8, 4), [])
print('%d triples of vectors (kX, kY, kZ) up to the order of the five classes; %d seconds' % (len(triples), time.time() - t0), flush=True)
HEAVY = [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2), (10, 4, 2, 2, 2), (12, 2, 2, 2, 2)]
best = {}; bestU = {}; lists = set(); vals = {}; q444 = []; nonempty = 0
for cols in triples:
    s, kx, ky, kz, n, inter, u, three = numbers(cols)
    assert three == 0, cols
    L = tuple(sorted((sum(c) for c in cols), reverse=True)); lists.add(L)
    if s > best.get(L, (-1,))[0]: best[L] = (s, cols, kx, ky, kz)
    if u > bestU.get(L, (-1,))[0]: bestU[L] = (u, cols, s, n)
    vals[s] = vals.get(s, 0) + 1; nonempty += s > 0
    if L == (4, 4, 4, 4, 4):
        q444.append(s); assert s <= 72 and kx <= 32 and ky <= 32 and kz <= 8, cols
print('%d lists of sizes of the five classes; triples with S\' not empty on Z_15: %d' % (len(lists), nonempty))
top = sorted(vals, reverse=True)[:4]
print('the largest values of |S\'| on Z_15 with the numbers of triples: %s; the lists of sizes that have the largest: %s' % ([(v, vals[v]) for v in top], sorted(L for L in best if best[L][0] == top[0])))
print('no triple has a signing with three different sums (the differences (2,-2): asserted 0 for every triple)')
hq = {}
for s in q444: hq[s] = hq.get(s, 0) + 1
print('under (4,4,4,4,4): %d triples up to order; the values of |S\'| with the numbers of triples: %s' % (len(q444), sorted(hq.items())))
assert len(q444) == 149 and sorted(hq.items()) == [(0, 145), (8, 1), (32, 2), (72, 1)]
print('the largest |S\'| on Z_15 by heavy list: %s' % [(L, best[L][0]) for L in HEAVY])
assert [best[L][0] for L in HEAVY] == [72, 64, 128, 128, 192, 240, 448]
mu = max(bestU.values())
print('the largest |S\' u N\'| on Z_15: %d under %s (|S\'| %d, |N\'| %d); by heavy list: %s' % (mu[0], tuple(sorted((sum(c) for c in mu[1]), reverse=True)), mu[2], mu[3], [(L, bestU[L][0]) for L in HEAVY]))
notheavy = max((best[L][0], L) for L in best if L not in HEAVY)
print('the largest |S\'| on Z_15 outside the seven heavy lists: %d under %s' % notheavy)
# the sample against exact counts
import fast20
XI, YI, ZI = list(range(8)), list(range(8, 16)), list(range(16, 20))
A = fast20.signsf(20); sX = A[:, XI].sum(axis=1); sY = A[:, YI].sum(axis=1); sZ = A[:, ZI].sum(axis=1)
def exact(cols):
    B = []
    for q, col in ((0, 0), (1, 1), (2, 2)):
        for t, c in enumerate(cols): B += [(10 * q + 6 * t) % 15] * c[col]     # residue q modulo 3 and t modulo 5
    assert [b % 3 for b in B] == [0] * 8 + [1] * 8 + [2] * 4
    bs = fast20.bad_sets(B, 15); F0 = bs[1]
    II = bs[3] | bs[15]; Np = bs[5] & ~F0
    E = (sX == sY) & (sY == sZ) & (sX != 0); S = II & ~F0 & ~E; c = lambda v: 2 * int(v.sum())
    return c(S), c(S & (sY == sZ)), c(S & (sX == sZ)), c(S & (sX == sY)), c(Np), c(S & Np), c(S | Np)
sample = [best[L][1] for L in HEAVY] + [bestU[L][1] for L in HEAVY] + [best[notheavy[1]][1]] + rng.sample([t for t in triples if numbers(t)[0] > 0], nsample // 2) + rng.sample(triples, nsample - nsample // 2)
for cols in sample:
    got = exact(cols); want = numbers(cols)[:7]
    assert got == want, (cols, got, want)
print('%d triples counted over all 2^20 signings on Z_15 (the largest of each heavy list for |S\'| and for the union, the largest outside the heavy lists, %d random ones with S\' not empty, %d random ones): |S\'|, its three kinds, |N\'|, |S\' n N\'| and |S\' u N\'| EQUAL to the formulas for every one (asserted); %d seconds' % (len(sample), nsample // 2, nsample - nsample // 2, time.time() - t0))
