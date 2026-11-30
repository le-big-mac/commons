"""R1244: the finite parts of Lemma W20 (2) and of Lemma S44, by enumeration (no multiset is counted here).
(1) The weight W_5 of the signings with five equal sums 2u under one full group with sizes (4,4,4,2,2), (6,4,2,2,2),
    (8,2,2,2,2), for every vector p of the numbers of elements of Y in the five classes: in a class of r elements such a
    signing has (r-2)/2 signs -u; m = the number of signs -u on Y; weight 1, 4, 6, 4, 1 for m = 0, ..., 4.
    ASSERTED: the largest W_5 is 512, 552, 520; printed: the list by p.
(2) The same weight by brute force over the signings themselves (all 2^16), for every p: ASSERTED equal to (1).
(3) Lemma S44: for B one full group (4,4,4,4,4), Y and Z each two elements in each of two classes, the number of signings
    with five equal sums 2u of eta on the classes of C u Y, five equal sums 2u' of eta' on the classes of C u Z and
    sigma(Y) = sigma(Z): by brute force over the 2^20 signings for j = 0, 1, 2 common classes.  ASSERTED: 128 each time,
    and equal to the product 2 * 64 of the proof."""
import itertools
import numpy as np
from math import comb
WM = {0: 1, 1: 4, 2: 6, 3: 4, 4: 1}
def w5(sizes, p):
    dist = {0: 1}
    for r, pt in zip(sizes, p):
        neg = (r - 2) // 2; nd = {}
        for j in range(0, min(pt, neg) + 1):
            ways = comb(pt, j) * comb(r - pt, neg - j)
            for m0, c0 in dist.items(): nd[m0 + j] = nd.get(m0 + j, 0) + c0 * ways
        dist = nd
    return 2 * sum(c0 * WM[m0] for m0, c0 in dist.items())
def brute(sizes, p):
    idx = np.arange(1 << 16, dtype=np.int64); A = 1 - 2 * ((idx[:, None] >> np.arange(16)[None, :]) & 1)
    pos = []; k = 0
    for r in sizes: pos.append(list(range(k, k + r))); k += r
    sums = np.array([A[:, c].sum(axis=1) for c in pos]); ok = (np.abs(sums[0]) == 2) & (sums == sums[0][None, :]).all(axis=0)
    Y = [c[t] for c, pt in zip(pos, p) for t in range(pt)]; tau = np.abs(A[ok][:, Y].sum(axis=1)) // 2
    return int(np.array([6, 4, 1])[tau].sum()), int(ok.sum())
CAP = {(4, 4, 4, 2, 2): 512, (6, 4, 2, 2, 2): 552, (8, 2, 2, 2, 2): 520}
for sizes, cap in CAP.items():
    rows = []
    for p in itertools.product(*[range(0, min(r, 4) + 1) for r in sizes]):
        if sum(p) != 4: continue
        a = w5(sizes, p); b, n5 = brute(sizes, p); assert a == b, (sizes, p, a, b); rows.append((a, p))
    rows.sort(reverse=True); assert rows[0][0] == cap
    seen = {}
    for a, p in rows:
        key = tuple(sorted(zip(sizes, p), reverse=True)); seen.setdefault(key, a)
    print('sizes %s: |N_5| = %d; largest W_5 = %d (asserted; formula = brute force for all %d vectors p, asserted); W_5 by the vector p (elements of Y in the classes, classes of equal size exchanged): %s'
          % (sizes, n5, rows[0][0], len(rows), ', '.join('%s: %d' % (tuple(x[1] for x in key), a) for key, a in sorted(seen.items(), key=lambda t: -t[1]))))
# (3)
idx = np.arange(1 << 19, dtype=np.int64); A = np.ones((1 << 19, 20), dtype=np.int8); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(19)[None, :]) & 1)
def two_sided(clsC, clsY, clsZ):
    """clsC, clsY, clsZ: for each of the five classes the positions of C, Y, Z in it"""
    sC = np.array([A[:, c].sum(axis=1, dtype=np.int64) if c else np.zeros(1 << 19, dtype=np.int64) for c in clsC])
    sY = np.array([A[:, c].sum(axis=1, dtype=np.int64) if c else np.zeros(1 << 19, dtype=np.int64) for c in clsY])
    sZ = np.array([A[:, c].sum(axis=1, dtype=np.int64) if c else np.zeros(1 << 19, dtype=np.int64) for c in clsZ])
    e = sC - sY; e2 = sC - sZ
    ok = (np.abs(e[0]) == 2) & (e == e[0][None, :]).all(axis=0) & (np.abs(e2[0]) == 2) & (e2 == e2[0][None, :]).all(axis=0) & (sY.sum(axis=0) == sZ.sum(axis=0))
    inN = ok & ((sC + sY + sZ) == (sC + sY + sZ)[0][None, :]).all(axis=0)
    return 2 * int(ok.sum()), 2 * int(inN.sum())
for j in (0, 1, 2):
    PY = [0, 1]; PZ = {0: [2, 3], 1: [1, 2], 2: [0, 1]}[j]; k = 0; clsC, clsY, clsZ = [], [], []
    for t in range(5):
        y = 2 if t in PY else 0; z = 2 if t in PZ else 0; x = 4 - y - z
        clsC.append(list(range(k, k + x))); k += x; clsY.append(list(range(k, k + y))); k += y; clsZ.append(list(range(k, k + z))); k += z
    assert k == 20
    n, nin = two_sided(clsC, clsY, clsZ); prod = 2 * 1 ** j * 2 ** (4 - 2 * j) * 4 ** (1 + j)
    assert n == 128 == prod
    print('Lemma S44, %d common classes of Y and Z: two-sided set %d (asserted 128 = the product); of them with five equal class sums of B (so in N\'(B)): %d' % (j, n, nin))
