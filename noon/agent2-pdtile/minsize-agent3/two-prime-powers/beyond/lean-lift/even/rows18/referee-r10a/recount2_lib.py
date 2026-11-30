# recount2.py -- second look: (i) build a multiset under (6,6,2,2,2) with |S' u N'| = 548 (cells C (4,0,2,2,2),
# Y (0,4,0,0,0), Z (2,2,0,0,0); modulo 7 the classes (4,4,2,2,2,2,2) with Y and Z alike), (ii) count it and any
# multisets given on the command line as "n:b1,b2,..." by rfc.pieces and by the second method of recount.py's kind.
import sys, cmath, math, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/rows18/referee-r10a')
import numpy as np
import rfc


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
    F0 = tot == 0
    alleq = np.ones(len(idx), dtype=bool)
    for s in sums[1:]:
        alleq &= (s == sums[0])
    Sp = II & ~F0 & ~alleq
    return dict(bad=2 * int(bad.sum()), S1=2 * int(Sp.sum()), N1=2 * int((N & ~F0).sum()), S1uN1=2 * int(((Sp | N) & ~F0).sum()),
                SoutN=2 * int((Sp & ~N).sum()))


def show(name, n, B):
    r = rfc.pieces(B, n)
    a = dict(bad=r['bad'], S1=r['S1'], N1=r['N1'], S1uN1=r['S1uN1'], SoutN=r['S1'] - r['S1nN1'])
    b = second(B, n)
    cl5 = tuple(sorted((sum(1 for x in B if x % 5 == t) for t in range(5)), reverse=True))
    print(name, 'Z_%d' % n, sorted(B), 'split', r['split'], 'at level', r['j0'], 'classes modulo 5', cl5)
    print('    exact:', a, '; second method:', b, '; equal:', a == b)
    assert a == b
    return a


