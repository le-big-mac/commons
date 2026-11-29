"""agent3, 29 November 2026.  Fifteen elements on even moduli, all kinds at once.  By T15's Theorem 2 (if it stands) a
multiset with 4654 bad signings on an odd modulus has: two single elements of 3 (U), four of 5 (S5), six of 7 (S7),
twelve different elements, three further elements (Z); a class of five modulo a power of 11 (T11, the ten others
single); a class of three modulo a power of 13 (T13, the twelve others single); and its bad signings, as sign vectors,
are then fixed: 3432 (the two of U have one sign w, the thirteen others add up to w), 924 (S5 one sign v, the eleven
others add up to v), 252 (S7), 20 (the ten single elements of 11 one sign v, T11 adds up to v), 6 (the twelve of 13,
T13), and 20 more (w on U, v' on S7, s on S5, the three of Z adding up to s + w + v'; fifteen equal signs among them).
The only freedom is T11 and T13.  On Z_(2L), L odd, a signing is bad iff it or its twist by the parities is bad
modulo L; so the lift by a parity pattern chi has 2*4654 - |Bad meet chi.Bad| bad signings.
This program goes through every kind of (T11, T13) (one representative of each orbit of the symmetries that permute
Z, U, S5 and S7 within themselves) and computes, by a Walsh transform, the least overlap |Bad meet chi.Bad| over all
parity patterns chi other than the two constant ones.  It prints the kinds by their least overlap.
usage: even_all15.py"""
import sys, time
from itertools import combinations, product
import numpy as np
M = 15; Z, U, S5, S7 = [0, 1, 2], [3, 4], [5, 6, 7, 8], [9, 10, 11, 12, 13, 14]
CLS = [Z, U, S5, S7]
def code(eps): return sum(1 << i for i in range(M) if eps[i] < 0)
def bad_codes(T11, T13):
    out = set()
    def one_sign_rest_sum(fixed):
        free = [i for i in range(M) if i not in fixed]
        for v in (1, -1):
            for sg in product((1, -1), repeat=len(free)):
                if sum(sg) == v:
                    eps = [0] * M
                    for i in fixed: eps[i] = v
                    for i, s in zip(free, sg): eps[i] = s
                    out.add(code(eps))
    n0 = 0
    for fixed, want in ((U, 3432), (S5, 924), (S7, 252), ([i for i in range(M) if i not in T11], 20), ([i for i in range(M) if i not in T13], 6)):
        one_sign_rest_sum(fixed); n0 += want; assert len(out) == n0, (len(out), n0)
    for w, v7, s in product((1, -1), repeat=3):
        t = s + w + v7
        for sg in product((1, -1), repeat=3):
            if sum(sg) == t:
                eps = [0] * M
                for i in U: eps[i] = w
                for i in S7: eps[i] = v7
                for i in S5: eps[i] = s
                for i, x in zip(Z, sg): eps[i] = x
                out.add(code(eps))
    assert len(out) == 4654, len(out)
    return np.array(sorted(out), dtype=np.int64)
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
    """one representative for each orbit: for each class, how many of its elements are in T11 only, in T13 only, in both"""
    reps = []
    per = []
    for C in CLS:
        opts = [(a, b, c) for a in range(len(C) + 1) for b in range(len(C) + 1 - a) for c in range(len(C) + 1 - a - b)]   # T11 only, T13 only, both
        per.append(opts)
    for combo in product(*per):
        if sum(a + c for a, b, c in combo) == 5 and sum(b + c for a, b, c in combo) == 3:
            T11, T13 = [], []
            for C, (a, b, c) in zip(CLS, combo):
                T11 += C[:a] + C[a + b:a + b + c]; T13 += C[a:a + b] + C[a + b:a + b + c]
            reps.append((combo, tuple(sorted(T11)), tuple(sorted(T13))))
    return reps
if __name__ == '__main__':
    t0 = time.time(); reps = kinds(); res = []
    for combo, T11, T13 in reps:
        lo, k, n = least_overlap(bad_codes(T11, T13)); res.append((lo, combo, T11, T13, k, n))
    res.sort()
    from collections import Counter
    print('kinds of (T11, T13): %d; by their least overlap (overlap: kinds): %s; %.0f s' % (len(res), sorted(Counter(r[0] for r in res).items()), time.time() - t0))
    for lo, combo, T11, T13, k, n in res[:12]:
        chi = ''.join('-' if (k >> i) & 1 else '+' for i in range(M))
        print('   least overlap %d (for %d parity patterns): five of 11 %s, three of 13 %s (by class Z, U, S5, S7: in the five only, in the three only, in both: %s); a pattern: %s' % (lo, n, T11, T13, combo, chi))
