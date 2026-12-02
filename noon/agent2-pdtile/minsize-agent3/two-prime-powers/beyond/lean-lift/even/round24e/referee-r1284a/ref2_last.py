# Referee r1284a, second look: (1) the pair (r1) written out; (2) the author's pair (g2) counted by my counter;
# (3) the formulas of Remark V (as my ref2_v5.py has them) held against a count over all 16777216 signings on Z_15,
#     badness of the whole signing from the definition, on four structures.
import sys, time, itertools
from math import comb, factorial
import numpy as np
from reflib import *
from ref_named import report

m = [81, 5]
Xd = [0, 0, 27, 27, 81, 81, 84, 84, 249, 249, 378, 378]
Y5 = [crt([a, c], m) for a, c in zip([0, 0, 0, 2, 1, 1, 0, 2], [0, 0, 0, 0, 1, 0, 1, 1])]
print('(r1) Z_405: X =', Xd, ' Y =', Y5, ' Y modulo 81:', [y % 81 for y in Y5], ' modulo 5:', [y % 5 for y in Y5])
report('(g2) of the revised text', 405, [0, 0, 3, 81, 81, 84, 108, 168, 189, 249, 297, 297], [0, 0, 0, 0, 245, 245, 325, 325], True)

def C(mm, s):
    if (mm + s) % 2 or abs(s) > mm:
        return 0
    return comb(mm, (mm + s) // 2)

def formulas(x, y, z):
    def prod(k1, k2):
        p = 1
        for c in range(5):
            p *= sum(C(z[c], s) * C(x[c], s + k1) * C(y[c], s + k2) for s in range(-4, 5))
        return p
    sx = prod(2, 0) + prod(-2, 0)
    sy = prod(0, 2) + prod(0, -2)
    szd = prod(2, 2) + prod(-2, -2) + prod(2, -2) + prod(-2, 2)
    npr = 0
    for t in range(-24, 25):
        if t:
            p = 1
            for c in range(5):
                p *= C(x[c] + y[c] + z[c], t)
            npr += p
    both = 0
    for k1 in (-2, 0, 2):
        for k2 in (-2, 0, 2):
            if (k1, k2) != (0, 0):
                for s in range(-4, 5):
                    if 3 * s + k1 + k2:
                        p = 1
                        for c in range(5):
                            p *= C(z[c], s) * C(x[c], s + k1) * C(y[c], s + k2)
                        both += p
    return sx, sy, szd, npr, sx + sy + szd + npr - both

def whole(x, y, z):
    """B on Z_15: X in the class 0, Y in 1, Z in 2 modulo 3; x_c, y_c, z_c elements in the class c modulo 5"""
    X = [crt([0, c], [3, 5]) for c in range(5) for _ in range(x[c])]
    Y = [crt([1, c], [3, 5]) for c in range(5) for _ in range(y[c])]
    Z = [crt([2, c], [3, 5]) for c in range(5) for _ in range(z[c])]
    B = X + Y + Z
    EX, EY, EZ = signmat(12), signmat(8), signmat(4)
    sX, sY, sZ = EX.sum(axis=1).astype(np.int8), EY.sum(axis=1).astype(np.int8), EZ.sum(axis=1).astype(np.int8)
    bad = {}
    for d in (1, 3, 5, 15):
        ps = prime_factors(d)
        shifts = []
        for r in range(len(ps) + 1):
            for S in itertools.combinations(ps, r):
                shifts.append((sum(d // p for p in S) % d, -1 if r % 2 else 1))
        pos = {}
        cols = []
        for b in B:
            c = {}
            for s, sg in shifts:
                q = (b + s) % d
                if q not in pos:
                    pos[q] = len(pos)
                c[pos[q]] = c.get(pos[q], 0) + sg
            cols.append(c)
        M = np.zeros((len(pos), 24), dtype=np.int32)
        for i, c in enumerate(cols):
            for p, vv in c.items():
                M[p, i] += vv
        RX = np.ascontiguousarray(EX @ M[:, :12].T)
        RY = EY @ M[:, 12:20].T
        RZ = EZ @ M[:, 20:].T
        table = {}
        for i in range(4096):
            table.setdefault(RX[i].tobytes(), []).append(i)
        bd = np.zeros((4096, 256, 16), dtype=bool)
        for zz in range(16):
            T = np.ascontiguousarray(-(RY + RZ[zz][None, :]))
            assert T.dtype == RX.dtype
            for k in range(256):
                hit = table.get(T[k].tobytes())
                if hit:
                    bd[hit, k, zz] = True
        bad[d] = bd
    a = sX[:, None, None] + 0 * sY[None, :, None] + 0 * sZ[None, None, :]
    b = 0 * sX[:, None, None] + sY[None, :, None] + 0 * sZ[None, None, :]
    c = 0 * sX[:, None, None] + 0 * sY[None, :, None] + sZ[None, None, :]
    f0 = (a + b + c) == 0
    assert (bad[1] == f0).all()
    ii = bad[3] | bad[15]
    sp = ii & ~f0 & ~((a == b) & (b == c))
    sx = sp & (b == c)
    sy = sp & (a == c) & ~(b == c)
    szd = sp & (a != c) & (b != c)
    npr = bad[5] & ~f0
    return int(sx.sum()), int(sy.sum()), int(szd.sum()), int(npr.sum()), int((sp | npr).sum())

t0 = time.time()
for x, y, z in (((4, 4, 2, 2, 0), (0, 0, 0, 0, 8), (0, 0, 0, 0, 4)),
                ((8, 1, 1, 1, 1), (4, 1, 1, 1, 1), (0, 1, 1, 1, 1)),
                ((4, 2, 2, 2, 2), (8, 0, 0, 0, 0), (4, 0, 0, 0, 0)),
                ((4, 4, 4, 0, 0), (4, 2, 2, 0, 0), (0, 0, 0, 2, 2))):
    f = formulas(x, y, z)
    w = whole(x, y, z)
    print('Z_15, x = %s, y = %s, z = %s: |S_X|, |S_Y|, |S_ZD|, |N\'|, |S\' u N\'| by the formulas %s, by the count over all signings %s: %s  [%d s]'
          % (x, y, z, f, w, 'EQUAL' if f == w else 'DIFFERENT', time.time() - t0))
    assert f == w
    sys.stdout.flush()
