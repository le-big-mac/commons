# Second look: the second referee's planted pair on Z_189 (same residues modulo 27), counted with rc.py:
# |III \ F_0| by the definition (bad at some d with 3^(j_0+1) | d, signs not adding up to 0).
import numpy as np
import rc

n = 189
PAIR = [[0, 0, 0, 0, 0, 0, 84, 168] + [28] * 6 + [56] * 4,
        [0, 162, 135, 108, 81, 54, 111, 6] + [28] * 6 + [56] * 4]
S = rc.signs(18)
print('residues modulo 27 equal as multisets: %s' % (sorted(b % 27 for b in PAIR[0]) == sorted(b % 27 for b in PAIR[1])))
for B in PAIR:
    j0 = 1
    while len(set(b % 3 ** j0 for b in B)) == 1:
        j0 += 1
    cls = {}
    for b in B:
        cls[b % 3 ** j0] = cls.get(b % 3 ** j0, 0) + 1
    divs = rc.divisors(n)
    bm = rc.bad_masks(B, divs)
    F0 = S.sum(axis=1) == 0
    III = np.zeros(S.shape[0], dtype=bool); bad = III.copy()
    for d in divs:
        bad |= bm[d]
        if rc.vp(d, 3) > j0:
            III |= bm[d]
    print('Z_%d %s: first split %s at level %d; III outside F_0: %d; bad signings: %d'
          % (n, B, tuple(sorted(cls.values(), reverse=True)), j0, 2 * int((III & ~F0).sum()), 2 * int(bad.sum())))
