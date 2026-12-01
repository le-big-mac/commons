"""R1444: the finite parts of Lemma W18 (2), Lemma W7 and Lemma S64, by enumeration (no multiset is counted here).
(1) W_5: the weight of the signings with five equal sums 2u under one full group with sizes (4,4,4,4,2), (6,4,4,2,2),
    (6,6,2,2,2), (8,4,2,2,2), (10,2,2,2,2) (eighteen elements), for every vector p of the numbers of elements of Y in the
    five classes; formula (as round20/r1244/hw.py) ASSERTED equal to brute force over all 2^18 signings; ASSERTED: the
    largest values are 2048, 2208, 2070, 2080, 1944.
(2) Lemma S64: B one full group (6,4,4,4,4); for every pair of vectors (y, z) of Y and Z (four elements each, disjoint)
    the number of signings with sigma(C_t) - sigma(Y_t) = 2u for all t, sigma(C_t) - sigma(Z_t) = 2u' for all t and
    sigma(Y) = sigma(Z): product formula, ASSERTED equal to brute force over 2^22 signings for sampled pairs; ASSERTED:
    the largest value is 1024.
(3) Tool 2 for the first live level of 7 of eighteen elements with D = the powers of 5 and the numbers n(.), omega(.) of
    T18's proof of Lemma C18 (q = 7): ASSERTED: more than 210 only for ((9,4,1^5); 0) (254) and ((12,1^6); 0) (252).
(4) Tool 1: the exact number of signings bad at 5^k, k >= 1, by the structure of level k, for thirteen and for ten
    elements: ASSERTED: more than 210 only for one full group (9,1,1,1,1) (thirteen: 252) and for ten elements in one
    class modulo 5^k (252)."""
import itertools, sys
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
idx = np.arange(1 << 18, dtype=np.int64); A18 = (1 - 2 * ((idx[:, None] >> np.arange(18)[None, :]) & 1)).astype(np.int8)
def brute(sizes, p):
    pos = []; k = 0
    for r in sizes: pos.append(list(range(k, k + r))); k += r
    sums = np.array([A18[:, c].sum(axis=1, dtype=np.int64) for c in pos]); ok = (np.abs(sums[0]) == 2) & (sums == sums[0][None, :]).all(axis=0)
    Y = [c[t] for c, pt in zip(pos, p) for t in range(pt)]; tau = np.abs(A18[ok][:, Y].sum(axis=1, dtype=np.int64)) // 2
    return int(np.array([6, 4, 1])[tau].sum()), int(ok.sum())
CAP = {(4, 4, 4, 4, 2): 2048, (6, 4, 4, 2, 2): 2208, (6, 6, 2, 2, 2): 2070, (8, 4, 2, 2, 2): 2080, (10, 2, 2, 2, 2): 1944}
N5 = {(4, 4, 4, 4, 2): 512, (6, 4, 4, 2, 2): 480, (6, 6, 2, 2, 2): 450, (8, 4, 2, 2, 2): 448, (10, 2, 2, 2, 2): 420}
print('(1) W_5 for eighteen elements')
for sizes, cap in CAP.items():
    rows = []
    for p in itertools.product(*[range(0, min(r, 4) + 1) for r in sizes]):
        if sum(p) != 4: continue
        a = w5(sizes, p); b, n5 = brute(sizes, p); assert a == b and n5 == N5[sizes], (sizes, p, a, b, n5); rows.append((a, p))
    rows.sort(reverse=True); assert rows[0][0] == cap
    seen = {}
    for a, p in rows:
        key = tuple(sorted(zip(sizes, p), reverse=True)); seen.setdefault(key, a)
    top = sorted(seen.items(), key=lambda t: -t[1])[:6]
    print('  sizes %s: |Pure \\ F_0| = %d; largest W_5 = %d (asserted; formula = brute force for all %d vectors p, asserted); the six largest by p: %s'
          % (sizes, n5, rows[0][0], len(rows), ', '.join('%s: %d' % (tuple(x[1] for x in key), a) for key, a in top)), flush=True)
# (2)
SZ = (6, 4, 4, 4, 4)
def cls_count(c, y, z, u):
    """signings of a class with c elements of C, y of Y, z of Z: sigma(C) - sigma(Y) = 2u and sigma(Y) = sigma(Z)"""
    n = 0
    for sc in range(-c, c + 1, 2):
        for sy in range(-y, y + 1, 2):
            if sc - sy != 2 * u: continue
            if abs(sy) > z or (z - sy) % 2: continue
            n += comb(c, (c + sc) // 2) * comb(y, (y + sy) // 2) * comb(z, (z + sy) // 2)
    return n
def two_sided(y, z):
    tot = 0
    for u in (1, -1):
        pr = 1
        for t in range(5): pr *= cls_count(SZ[t] - y[t] - z[t], y[t], z[t], u)
        tot += pr
    return tot
vecs = [v for v in itertools.product(range(5), repeat=5) if sum(v) == 4]
pairs = [(y, z) for y in vecs for z in vecs if all(y[t] + z[t] <= SZ[t] for t in range(5))]
vals = {}
for y, z in pairs: vals[(y, z)] = two_sided(y, z)
mx = max(vals.values()); assert mx == 1024
nz = sorted(set((v, tuple(sorted(zip(SZ, y, z), reverse=True))) for (y, z), v in vals.items() if v), reverse=True)
print('(2) Lemma S64: %d pairs (y, z); the two-sided number is not 0 for %d of them; largest %d (asserted 1024); the values with (size, y_t, z_t) by class, up to exchange of the classes of four:' % (len(pairs), sum(1 for v in vals.values() if v), mx))
for v, key in nz: print('     %d: %s' % (v, key))
for (y, z), v in vals.items():
    if v: assert all((SZ[t] - z[t]) > 0 and (SZ[t] - z[t]) % 2 == 0 and (SZ[t] - y[t]) > 0 and (SZ[t] - y[t]) % 2 == 0 for t in range(5)), (y, z)
print('     (asserted: the number is 0 unless both vectors (6,4,4,4,4) - y and (6,4,4,4,4) - z have five positive even entries)')
if len(sys.argv) > 1 and sys.argv[1] == 'brute':
    idx = np.arange(1 << 21, dtype=np.int64); A = np.ones((1 << 21, 22), dtype=np.int8); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(21)[None, :]) & 1)
    rng = np.random.default_rng(3); sample = [p for p in pairs if vals[p]]; sample = [sample[i] for i in rng.permutation(len(sample))[:10]] + [pairs[i] for i in rng.permutation(len(pairs))[:4]]
    for y, z in sample:
        k = 0; cC, cY, cZ = [], [], []
        for t in range(5):
            c = SZ[t] - y[t] - z[t]
            cC.append(list(range(k, k + c))); k += c; cY.append(list(range(k, k + y[t]))); k += y[t]; cZ.append(list(range(k, k + z[t]))); k += z[t]
        assert k == 22
        S = lambda cl: np.array([A[:, c].sum(axis=1, dtype=np.int16) if c else np.zeros(1 << 21, dtype=np.int16) for c in cl])
        sC, sY, sZ = S(cC), S(cY), S(cZ); e = sC - sY; e2 = sC - sZ
        ok = (np.abs(e[0]) == 2) & (e == e[0][None, :]).all(axis=0) & (np.abs(e2[0]) == 2) & (e2 == e2[0][None, :]).all(axis=0) & (sY.sum(axis=0) == sZ.sum(axis=0))
        b = 2 * int(ok.sum()); assert b == vals[(y, z)], (y, z, b, vals[(y, z)])
        print('     brute force over 2^22 signings, y = %s, z = %s: %d = the product formula (asserted)' % (y, z, b), flush=True)
# (3)
n7 = {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127, 10: 35, 11: 466, 12: 126}
om = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70}
def parts(total, k, mx):
    if k == 0:
        if total == 0: yield ()
        return
    for a in range(min(mx, total - (k - 1)), 0, -1):
        for rest in parts(total - a, k - 1, a): yield (a,) + rest
def gnum(sz):
    pr = 2
    for r in sz:
        if r >= 2: pr *= n7[r]
    return pr
FULL1 = [(sz, gnum(sz)) for g in range(7, 19) for sz in parts(g, 7, 12) if sz[-1] == 1]
Wm = {0: 1}
for R in range(1, 12):
    best = 0
    for u in range(1, R + 1): best = max(best, om[u] * Wm[R - u])
    for sz, num in FULL1:
        if sum(sz) <= R: best = max(best, num * Wm[R - sum(sz)])
    Wm[R] = best
tab = sorted(((num * Wm[18 - sum(sz)], sz, 18 - sum(sz)) for sz, num in FULL1), reverse=True)
big = [t for t in tab if t[0] > 210]
assert [(t[0], t[1], t[2]) for t in big] == [(254, (9, 4, 1, 1, 1, 1, 1), 0), (252, (12, 1, 1, 1, 1, 1, 1), 0)], big
print('(3) Tool 2, level of 7, eighteen elements, D = powers of 5: %d structures with a single element; the largest numbers: %s; asserted: above 210 only the first two' % (len(tab), ', '.join('%d at (%s; %d)' % (a, sz, R) for a, sz, R in tab[:8])))
# (4)
def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def evenparts(R):
    """the largest product of Z over the splits of R elements into subclasses, with the split"""
    if R == 0: return [(1, ())]
    out = []
    for p in parts_any(R): out.append((int(np.prod([Z(u) for u in p])), p))
    return out
def parts_any(total, mx=None):
    mx = total if mx is None else mx
    if total == 0: yield (); return
    for a in range(min(mx, total), 0, -1):
        for rest in parts_any(total - a, a): yield (a,) + rest
def full5(g):
    """full groups of 5 with g elements: (sizes, dict s -> number of signings with five equal sums s)"""
    out = []
    for sz in parts(g, 5, g):
        if len(set(r % 2 for r in sz)) > 1: out.append((sz, {})); continue
        d = {}
        for s in range(-sz[-1], sz[-1] + 1, 2):
            d[s] = int(np.prod([comb(r, (r + s) // 2) for r in sz]))
        out.append((sz, d))
    return out
def tool1(m):
    """all structures of one level of 5 for m elements (at most two full groups): (number of signings bad at 5^k, structure)"""
    res = []
    for g in [0] + list(range(5, m + 1)):
        for g2 in [0] + list(range(5, m - g + 1)):
            if g == 0 and g2: continue
            if g2 > g: continue
            R = m - g - g2
            G1 = full5(g) if g else [((), {0: 1})]; G2 = full5(g2) if g2 else [((), {0: 1})]
            for sz1, d1 in G1:
                for sz2, d2 in G2:
                    num_full = sum(a * b for a in d1.values() for b in d2.values())
                    for pr, p in evenparts(R): res.append((num_full * pr, (sz1, sz2, p)))
    return sorted(res, reverse=True)
t13 = tool1(13); t10 = tool1(10)
assert [x for x in t13 if x[0] > 210] == [(252, ((9, 1, 1, 1, 1), (), ()))], t13[:4]
assert [x for x in t10 if x[0] > 210] == [(252, ((), (), (10,)))], t10[:4]
print('(4) Tool 1, one level of 5: thirteen elements: largest %s; ten elements: largest %s; asserted: above 210 only the first of each' % (t13[:4], t10[:4]))
print('no assertion failed')
