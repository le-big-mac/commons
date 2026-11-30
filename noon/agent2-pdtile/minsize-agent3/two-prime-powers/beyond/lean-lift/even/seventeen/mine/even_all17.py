"""agent3, 29 November 2026.  Seventeen elements on even moduli, all kinds at once (the method of
fifteen/mine/even_all15.py).  By T17's Theorem 2 (if it stands) a multiset with 17394 bad signings on an odd modulus
has: two single elements of 3 (U), four of 5 (S5), six of 7 (S7), twelve different elements, and five further elements
(Z5); the class of seven of 11 is U, S5 and ONE further element z (in Z5 or in S7), the ten others being single
elements of 11; a class of five of 13 (T13, the twelve others single), with not both elements of U in it; seventeen
classes of one at 17.  Its bad signings, as sign vectors, are then fixed (the proof of that theorem, "If"):
12870 (U has one sign w, the fifteen others add up to w), 3432 (S5 one sign v, the thirteen others add up to v),
924 (S7), 70 (the ten single elements of 11 one sign v, the seven others add up to v), 20 (the twelve of 13, T13),
the 2 with seventeen equal signs, 70 more (w on U, v' on S7, s on S5, the five of Z5 adding up to s + w + v') and
6 more (w on U, v'' on the ten single elements of 11, s on S5, z = s + w + v'' where that is a sign).
The freedom is z and T13.  On Z_(2L), L odd, a signing is bad iff it or its twist by the parities is bad modulo L; so
the lift by a parity pattern chi has 2*17394 - |Bad meet chi.Bad| bad signings.
This program goes through every kind of (z, T13) (one representative of each orbit of the symmetries that permute U,
S5, the rest of Z5 and the rest of S7 within themselves) and computes, by a Walsh transform, the least overlap
|Bad meet chi.Bad| over all parity patterns chi other than the two constant ones.  usage: even_all17.py"""
import sys, time
from itertools import product, combinations
from collections import Counter
import numpy as np
M = 17; Z5, U, S5, S7 = [0, 1, 2, 3, 4], [5, 6], [7, 8, 9, 10], [11, 12, 13, 14, 15, 16]
def code(eps): return sum(1 << i for i in range(M) if eps[i] < 0)
def bad_codes(z, T13):
    out = set(); n0 = 0
    def one_sign_rest_sum(fixed):
        free = [i for i in range(M) if i not in fixed]; k = len(free)
        for v in (1, -1):
            for minus in combinations(range(k), (k - v) // 2):       # the free signs add up to v
                eps = [v if i in fixed else 1 for i in range(M)]
                for j in minus: eps[free[j]] = -1
                out.add(code(eps))
    S11 = [i for i in range(M) if i not in U + S5 + [z]]; S13 = [i for i in range(M) if i not in T13]
    for fixed, want in ((U, 12870), (S5, 3432), (S7, 924), (S11, 70), (S13, 20)):
        one_sign_rest_sum(fixed); n0 += want; assert len(out) == n0, (len(out), n0, fixed)
    out.add(code([1] * M)); out.add(code([-1] * M)); n0 += 2; assert len(out) == n0
    y7 = set()
    for w, v7, s in product((1, -1), repeat=3):
        t = s + w + v7
        for sg in product((1, -1), repeat=5):
            if sum(sg) == t:
                eps = [0] * M
                for i in U: eps[i] = w
                for i in S7: eps[i] = v7
                for i in S5: eps[i] = s
                for i, x in zip(Z5, sg): eps[i] = x
                y7.add(code(eps))
    assert len(y7) == 70
    y11 = set()
    for w, v11, s in product((1, -1), repeat=3):
        t = s + w + v11
        if t in (1, -1):
            eps = [0] * M
            for i in U: eps[i] = w
            for i in S11: eps[i] = v11
            for i in S5: eps[i] = s
            eps[z] = t; y11.add(code(eps))
    assert len(y11) == 6
    both = out | y7 | y11
    return np.array(sorted(both), dtype=np.int64), len(both)
def wht(a):
    a = a.astype(np.float64).copy(); h = 1; n = len(a)
    while h < n:
        a = a.reshape(-1, 2, h); x = a[:, 0, :] + a[:, 1, :]; y = a[:, 0, :] - a[:, 1, :]
        a = np.stack([x, y], axis=1).reshape(n); h *= 2
    return a
def least_overlap(codes):
    f = np.zeros(1 << M); f[codes] = 1
    F = wht(f); c = np.rint(wht(F * F) / (1 << M)).astype(np.int64)        # c[chi] = |Bad meet chi.Bad|
    assert c[0] == len(codes)
    full = (1 << M) - 1; c[0] = c[full] = 10 ** 9
    k = int(np.argmin(c)); return int(c[k]), k, int((c == c[k]).sum())
def kinds():
    """z in Z5 (element 0) or in S7 (element 11); T13 by how many of its five lie in each class: z itself (0 or 1), the
    rest of z's class, the other of Z5 / S7, U (0 or 1: not both, condition (ix); both is listed too, to see 17392), S5"""
    reps = []
    for z in (0, 11):
        rest = {'Z5': [i for i in Z5 if i != z], 'S7': [i for i in S7 if i != z], 'U': U, 'S5': S5}
        for a in (0, 1):
            for nz in range(len(rest['Z5']) + 1):
                for n7 in range(len(rest['S7']) + 1):
                    for nu in (0, 1, 2):
                        for n5 in range(len(S5) + 1):
                            if a + nz + n7 + nu + n5 == 5:
                                T13 = ([z] if a else []) + rest['Z5'][:nz] + rest['S7'][:n7] + U[:nu] + S5[:n5]
                                reps.append((z, tuple(sorted(T13)), (a, nz, n7, nu, n5)))
    return reps
if __name__ == '__main__':
    t0 = time.time(); res = []
    for z, T13, comp in kinds():
        codes, n = least_overlap.__self__ if False else bad_codes(z, T13)
        lo, k, npat = least_overlap(codes); res.append((n, lo, z, T13, comp, k, npat))
    print('kinds of (z, T13): %d; %.0f s' % (len(res), time.time() - t0))
    print('by the number of bad signings (count: kinds): %s' % sorted(Counter(r[0] for r in res).items()))
    full = [r for r in res if r[0] == 17394]
    print('kinds with 17394 (both elements of U not in T13): %d; by their least overlap (overlap: kinds): %s' % (len(full), sorted(Counter(r[1] for r in full).items())))
    for n, lo, z, T13, comp, k, npat in sorted(full, key=lambda r: r[1])[:14]:
        chi = ''.join('-' if (k >> i) & 1 else '+' for i in range(M))
        print('   least overlap %d (for %d parity patterns): z = %d (%s), the five of 13 %s (z itself, others of Z5, others of S7, of U, of S5: %s); a pattern: %s' % (lo, npat, z, 'in Z5' if z == 0 else 'in S7', T13, comp, chi))
