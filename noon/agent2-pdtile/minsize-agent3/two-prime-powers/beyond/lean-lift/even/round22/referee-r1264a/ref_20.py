"""Referee: Remark P's consequence for twenty elements with 3-split (12,6,2): III minus (F_0 u N') at most 2 * 3112 = 6224.
Counted from the definition on built multisets (the pair with 3112 and a pair of equal elements in the third class)."""
import numpy as np
import ref_lib as L
import ref_pairs as RP

crt = RP.crt
x5 = [0, 1, 2, 3, 4, 4]


def analyse(B, n, label):
    M0 = L.Mod(n)
    j0, sp, parts = L.split(B, M0)
    assert sp == (12, 6, 2), sp
    Bs = [B[i] for i in parts[0] + parts[1] + parts[2]]
    M, bad = L.count22(Bs, n)
    size = 1 << len(Bs)
    F0 = bad[1]
    N = np.zeros(size, dtype=bool)
    III = np.zeros(size, dtype=bool)
    ALL = np.zeros(size, dtype=bool)
    for d, fl in bad.items():
        ALL |= fl
        if L.v3(d) == 0:
            N |= fl
        if L.v3(d) > j0:
            III |= fl
    cnt, case, info = RP.check(Bs[:12], Bs[12:18], n)
    print('%s Z_%d %s: bad %d of %d; III minus F_0: %d; III minus (F_0 u N\'): %d; pairs of the proof\'s set %d (twice: %d), case %s'
          % (label, n, sorted(B), int(ALL.sum()), size, int((III & ~F0).sum()), int((III & ~F0 & ~N).sum()), cnt, 2 * cnt, case))
    assert int((III & ~F0 & ~N).sum()) <= 2 * cnt <= 6224


x3 = [0, 0, 9, 18, 3, 6]
for zc in (0, 1):
    B = [crt(r, 81, a, 5) for r, a in zip(x3, x5) for _ in (0, 1)] + [crt(r, 81, 0, 5) for r in (1, 28, 55) for _ in (0, 1)] + [crt(2, 81, zc, 5)] * 2
    analyse(B, 405, 'twenty elements, (12,6,2), the pair with 3112, the class of two in the class %d modulo 5:' % zc)
B = [crt(r, 81, 0, 5) for r in x3 for _ in (0, 1)] + [crt(r, 81, 0, 5) for r in (1, 28, 55) for _ in (0, 1)] + [crt(2, 81, 0, 5)] * 2
analyse(B, 405, 'twenty elements, (12,6,2), all congruent modulo 5:')
