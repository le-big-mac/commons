# Twenty-two elements with first split (10,8,4) (and twenty with (10,8,2)): every signing, every divisor, exact.
# III° = III minus (F_0 u N') held against 6 |Pi(X, Y)| (2 |Pi| for a class of two), 17952 (5984), and the whole count against 836930.
import sys, time, math
import numpy as np
from rf_lib import *

rng = np.random.default_rng(11)

def lift(n, X, Y, Z0, zsize):
    """the pair (X, Y) on Z_n put under a first split at level 1 on Z_3n: b -> 3b + c"""
    N = 3 * n
    return N, [(3 * b) % N for b in X] + [(3 * b + 1) % N for b in Y] + [(3 * z + 2) % N for z in Z0[:zsize]]

def count_row(label, n, B, sizes):
    t0 = time.time()
    m = len(B); h = m // 2
    j0, split, parts = split_info(B, n)
    assert split == sizes, (split, sizes)
    X = [B[i] for i in parts[0]]; Y = [B[i] for i in parts[1]]; Z = [B[i] for i in parts[2]]
    idx = np.arange(1 << m, dtype=np.int64)
    def csum(part):
        s = np.zeros(1 << m, dtype=np.int8)
        for i in part: s += (((idx >> i) & 1) * 2 - 1).astype(np.int8)
        return s
    sx, sy, sz = csum(parts[0]), csum(parts[1]), csum(parts[2])
    tot = sx.astype(np.int16) + sy + sz
    F0 = tot == 0
    N = np.zeros(1 << m, bool); II = N.copy(); III = N.copy(); low = N.copy()
    for d in divisors(n):
        mk = bad_mask_big(B, d, rng)
        v = v3(d)
        if v == 0: N |= mk
        elif v < j0: low |= mk
        elif v == j0: II |= mk
        else: III |= mk
    assert (F0 == bad_mask_big(B, 1, rng)).all()
    bad = N | low | II | III
    Np = N & ~F0
    IIIo = III & ~F0 & ~N
    E = (sx == sy) & (sy == sz) & (sx != 0)
    Sp = II & ~F0 & ~E
    out = bad & ~F0
    cover = out & ~(E | Sp | IIIo | Np)
    ix = info_class(X, n); iy = info_class(Y, n)
    P, P1 = pi_set(X, Y, n, ix['masks'], iy['masks'])
    pi = int(P.sum()); fac = math.comb(len(Z), len(Z) // 2)
    print("%s: Z_%d, %d elements, first split %s at level %d: %d bad signings of %d (%d outside F_0)" % (label, n, m, split, j0, int(bad.sum()), 1 << m, int(out.sum())))
    print("   E %d (E inside II: %s), S' %d, III° %d, N' %d, III outside F_0 %d; outside the cover: %d; |N'(X)| %d, |W(Y)| %d, |Pi(X, Y)| %d, %d |Pi| = %d; III° <= %d |Pi|: %s; seconds %d" % (
        int(E.sum()), bool((E & ~II).sum() == 0), int(Sp.sum()), int(IIIo.sum()), int(Np.sum()), int((III & ~F0).sum()), int(cover.sum()),
        int(ix['Np'].sum()), int(iy['W'].sum()), pi, fac, fac * pi, fac, int(IIIo.sum()) <= fac * pi, time.time() - t0), flush=True)
    return int(bad.sum()), int(IIIo.sum()), pi

if __name__ == "__main__":
    which = sys.argv[1]
    res = []
    Z0 = [0, 0, 0, 0]
    pairs = {
        'p2932': (81, [0, 0, 1, 1, 2, 2, 9, 9, 18, 18], [44, 44, 47, 47, 50, 50, 50, 50]),
        'p2956': (2835, [0, 0, 504, 504, 756, 756, 1512, 1512, 1953, 1953], [7, 652, 1057, 1702, 2107, 2107, 2107, 2437]),
        'p2952': (2835, [0, 0, 1386, 1386, 2772, 2772, 1218, 1218, 1869, 1869], [2430, 2430, 2430, 1701, 1540, 1, 2675, 1946]),
        'p2992': (2297295, [0, 0, 1072071, 1072071, 2144142, 2144142, 663663, 663663, 2246244, 2246244],
                  [1007370, 1007370, 1007370, 302940, 1446445, 459460, 1458380, 1043120]),
    }
    if which == 'text':   # the text's multisets of Remark L (two elements at each place)
        for lab, n, pl in (("Remark L (2), 832316", 8505, [540, 2431, 2436, 3162, 3404, 5373, 6320, 7048, 7290, 7309, 8272]),
                           ("Remark L (1), 832472", 8505, [2214, 2440, 2675, 3651, 3890, 5103, 5106, 6580, 6805, 7587, 8020])):
            B = sorted(pl + pl)
            res.append(count_row(lab, n, B, (10, 8, 4)))
    elif which in pairs:
        n, X, Y = pairs[which]
        zs = int(sys.argv[2])
        N, B = lift(n, X, Y, Z0, zs)
        res.append(count_row("the pair %s with a class of %d equal elements" % (which, zs), N, B, (10, 8, zs)))
    for r in res:
        assert r[0] <= 836930
