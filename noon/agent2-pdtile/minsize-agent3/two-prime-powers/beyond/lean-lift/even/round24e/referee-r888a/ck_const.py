# Referee's recomputation of the constants of Statements 1, 2, 2' of R888 (written from the text's definitions).
import itertools, math, sys, time
import numpy as np

t0 = time.time()
# ---- Statement C: |E| = signings with three equal class sums other than 0, three classes of eight
E = sum(math.comb(8, (8 + s) // 2) ** 3 for s in range(-8, 9, 2) if s != 0)
print('|E| =', E, ' 2*(56^3+28^3+8^3+1) =', 2 * (56**3 + 28**3 + 8**3 + 1))
assert E == 396162
# brute force: all 256^3 class sums via histogram
h = [math.comb(8, k) for k in range(9)]           # sum = 2k-8
Eb = sum(h[k] ** 3 for k in range(9) if 2 * k - 8 != 0)
assert Eb == 396162
print('signings of 24 with sum 0:', math.comb(24, 12), '; 396162+57248+13824+30928 =', 396162 + 57248 + 13824 + 30928,
      '; 501954 - that =', 501954 - (396162 + 57248 + 13824 + 30928), '; 2704156 + 498162 =', 2704156 + 498162)
assert math.comb(24, 12) == 2704156

Z, OB, ZB = 70, 8, 24

def F_of(dists, L):
    # dists: three tuples o_t(v), v = 0..L-1 ; zeta_t(v) = Z below the least level of class t, ZB from it on (Z everywhere if o_t = 0)
    tot = 0
    zs = []
    for o in dists:
        m = next((v for v in range(L) if o[v] > 0), None)
        zs.append([Z if (m is None or v < m) else ZB for v in range(L)])
    for v in range(L):
        a = 1; b = 1
        for t in range(3):
            a *= dists[t][v] + zs[t][v]; b *= zs[t][v]
        tot += a - b
    return tot

# ---- the 13 weak orders: G(a1,a2,a3)
print('G by weak order:')
vals = {}
for ranks in itertools.product(range(3), repeat=3):
    s = sorted(set(ranks))
    if s != list(range(len(s))):
        continue
    L = len(s)
    d = [tuple(OB if v == r else 0 for v in range(L)) for r in ranks]
    vals[ranks] = F_of(d, L)
    print('   ', ranks, vals[ranks])
assert len(vals) == 13
assert max(vals.values()) == 57248
assert sorted(set(vals.values())) == [18944, 35968, 49952, 57248]
assert all((v == 57248) == (len(set(r)) == 3) for r, v in vals.items())
assert 8*70*70 + 8*24*70 + 8*24*24 == 57248 and 39200 + 24*(32*32 - 24*24) == 49952 and (32*32 - 24*24)*70 + 4608 == 35968 and 32**3 - 24**3 == 18944
# one class without O, two classes without O (concentrated)
g1 = max(F_of([tuple(OB if v == r1 else 0 for v in range(2)), tuple(OB if v == r2 else 0 for v in range(2)), (0, 0)], 2)
         for r1 in range(2) for r2 in range(2))
g2 = F_of([(OB,), (0,), (0,)], 1)
print('one class without O (concentrated):', g1, '; two:', g2)
assert g1 == 52640 == 8*70*70 + 8*24*70 and g2 == 39200

# ---- largest F over ALL distributions on L levels (o_t(v) >= 0, sum <= 8), by matrices
def all_dists(L, maxsupp=None):
    out = []
    for o in itertools.product(range(OB + 1), repeat=L):
        if sum(o) <= OB and (maxsupp is None or sum(1 for x in o if x) <= maxsupp):
            out.append(o)
    return out

def maxF(L, maxsupp=None, check=200):
    D = all_dists(L, maxsupp)
    n = len(D)
    A = np.zeros((n, L), dtype=np.int64); Zt = np.zeros((n, L), dtype=np.int64)
    for i, o in enumerate(D):
        m = next((v for v in range(L) if o[v] > 0), None)
        for v in range(L):
            z = Z if (m is None or v < m) else ZB
            Zt[i, v] = z; A[i, v] = o[v] + z
    best = -1; arg = None
    for i in range(n):
        M = (A * A[i]) @ A.T - (Zt * Zt[i]) @ Zt.T
        mx = int(M.max())
        if mx > best:
            j, k = np.unravel_index(int(M.argmax()), M.shape)
            best = mx; arg = (D[i], D[j], D[k])
    # spot check of the matrix form against the plain function
    rng = np.random.default_rng(1)
    for _ in range(check):
        i, j, k = (int(x) for x in rng.integers(0, n, 3))
        assert int((A[i] * A[j] * A[k]).sum() - (Zt[i] * Zt[j] * Zt[k]).sum()) == F_of([D[i], D[j], D[k]], L)
    assert F_of(list(arg), L) == best
    return n, best, arg

for L in (1, 2, 3, 4, 5):
    n, best, arg = maxF(L)
    print(f'L = {L}: {n} distributions for a class, {n**3} choices, largest F = {best} at {arg}   [{time.time()-t0:.0f} s]')
    sys.stdout.flush()
    assert best == {1: 39200, 2: 52640, 3: 57248, 4: 57248, 5: 57248}[L]
n, best, arg = maxF(6, maxsupp=2)
print(f'six levels, at most two levels in each class: {n} distributions, {n**3} choices, largest F = {best} at {arg}   [{time.time()-t0:.0f} s]')
assert best == 57248
if len(sys.argv) > 1 and sys.argv[1] == 'six':
    n, best, arg = maxF(6)
    print(f'six levels, ALL distributions: {n} for a class, {n**3} choices, largest F = {best} at {arg}   [{time.time()-t0:.0f} s]')
    assert best == 57248
print('ck_const: every assertion passed')
