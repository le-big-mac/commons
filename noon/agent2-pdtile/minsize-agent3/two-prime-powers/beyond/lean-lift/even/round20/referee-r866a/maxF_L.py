# maxF_L.py -- the largest value of the text's F when only L different exponents of 3 are available for the levels
# (all first levels m_t, "no level" included; all distributions of o_t on the levels from m_t on with sum <= obar_t).
import numpy as np


def comps(total, parts):
    if parts == 0:
        yield ()
        return
    for x in range(total + 1):
        for r in comps(total - x, parts - 1):
            yield (x,) + r


def choices(L, Z, ob, zb):
    ze, oo = [], []
    for m in range(L + 1):
        zeta = [Z if v < m else zb for v in range(L)]
        for tail in comps(ob, L - m):
            ze.append(zeta)
            oo.append((0,) * m + tail)
    return np.array(ze, dtype=np.int64), np.array(oo, dtype=np.int64)


def maxF(L, cls):
    arrs = [choices(L, Z, ob, zb) for (Z, ob, zb) in cls]
    letters = 'ijk'[:len(arrs)]
    sub = ','.join(l + 'v' for l in letters) + '->' + letters
    F = np.einsum(sub, *[ze + o for ze, o in arrs]) - np.einsum(sub, *[ze for ze, o in arrs])
    return int(F.max()), int(F.size)


for L in (1, 2, 3, 4):
    print("L = %d levels: eight, six, six: largest F = %d (%d choices);  eight, eight: %d;  eight, six: %d;  six, six, six: %d" % (
        (L,) + maxF(L, [(70, 8, 24), (20, 2, 8), (20, 2, 8)]) + (maxF(L, [(70, 8, 24), (70, 8, 24)])[0], maxF(L, [(70, 8, 24), (20, 2, 8)])[0],
                                                              maxF(L, [(20, 2, 8)] * 3)[0])))
