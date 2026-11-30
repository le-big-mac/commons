# recount.py -- the multisets that the report cites, counted twice: by rfc.pieces (exact) and by a second method
# written apart from it (complex floating point: |sum eps_b zeta_d^b| < 1e-7 for one primitive d-th root, all
# signings with first sign +), with the pieces E, S', N', III cut again from the definition.
import sys, cmath, math
sys.path.insert(0, '/home/agent3/lean/lift-check/even/rows18/referee-r10a')
import numpy as np
import rfc

CASES = [
    ('(4,4,4,4,2)', 105, [12, 13, 20, 20, 24, 24, 33, 42, 42, 55, 57, 58, 78, 81, 81, 86, 86, 100]),
    ('(6,4,4,2,2)', 735, [6, 100, 100, 101, 102, 147, 153, 246, 249, 294, 296, 393, 395, 590, 640, 640, 642, 642]),
    ('(6,6,2,2,2)', 315, [9, 15, 15, 21, 21, 45, 81, 105, 105, 108, 117, 153, 180, 207, 246, 246, 261, 279]),
    ('(8,4,2,2,2)', 105, [5, 5, 20, 20, 21, 24, 24, 40, 40, 42, 51, 51, 55, 55, 78, 78, 81, 102]),
    ('(10,2,2,2,2)', 1365, [50, 50, 85, 85, 213, 396, 520, 520, 549, 795, 810, 987, 1083, 1176, 1182, 1220, 1220, 1329]),
    ('third referee, 57558', 2835, [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468]),
]


def second(B, n):
    m = len(B)
    idx = np.arange(1 << (m - 1))
    S = np.ones((1 << (m - 1), m))
    for j in range(1, m):
        S[:, j] = 1 - 2 * ((idx >> (j - 1)) & 1)
    j0 = 1
    while len(set(b % 3 ** j0 for b in B)) == 1:
        j0 += 1
    cls = {}
    for i, b in enumerate(B):
        cls.setdefault(b % 3 ** j0, []).append(i)
    sums = [S[:, c].sum(axis=1) for c in cls.values()]
    tot = S.sum(axis=1)
    bad = np.zeros(len(idx), dtype=bool)
    N = np.zeros(len(idx), dtype=bool)
    II = np.zeros(len(idx), dtype=bool)
    III = np.zeros(len(idx), dtype=bool)
    for d in range(1, n + 1):
        if n % d:
            continue
        z = np.array([cmath.exp(2j * math.pi * (b % d) / d) for b in B])
        mk = np.abs(S @ z) < 1e-7
        bad |= mk
        v = 0
        dd = d
        while dd % 3 == 0:
            dd //= 3
            v += 1
        if v == 0:
            N |= mk
        if v == j0:
            II |= mk
        if v > j0:
            III |= mk
    F0 = tot == 0
    alleq = np.ones(len(idx), dtype=bool)
    for s in sums[1:]:
        alleq &= (s == sums[0])
    return dict(bad=2 * int(bad.sum()), E=2 * int((alleq & ~F0).sum()), S1=2 * int((II & ~F0 & ~alleq).sum()), N1=2 * int((N & ~F0).sum()),
                III=2 * int((III & ~F0).sum()), S1uN1=2 * int(((II & ~alleq | N) & ~F0).sum()), split=tuple(sorted((len(c) for c in cls.values()), reverse=True)))


for name, n, B in CASES:
    r = rfc.pieces(B, n)
    a = {k: r[k] for k in ('bad', 'E', 'S1', 'N1', 'III', 'S1uN1', 'split')}
    b = second(B, n)
    cl5 = tuple(sorted((sum(1 for x in B if x % 5 == t) for t in range(5)), reverse=True))
    print(name, 'Z_%d' % n, B, 'classes modulo 5', cl5, 'split level', r['j0'])
    print('    exact:', a)
    print('    second method:', b, '; equal:', a == b)
    assert a == b
print('all equal')
