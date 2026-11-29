"""agent3, 29 November 2026.  Thirteen elements on EVEN moduli: can a multiset on Z_(2^k L), L odd, have twice the 1260
bad signings that its reduction modulo L can have at most (by T13's Theorem 1, if that stands)?

By T13's Theorem 2 (if it stands) a reduction with 1260 has the structure: u1, u2 the single elements of 3; S5 (four)
of 5; S7 (six) of 7, twelve different elements, and a thirteenth z; ten single elements of 11 (all but a triple T11);
thirteen classes at 13.  Its bad signings, as sign vectors, are then fixed by the structure (the six kinds below), and
the only freedom is the triple T11.  For a multiset on Z_(2^k L) that splits modulo 2 into classes P0, P1:
  bad signings = L0 u L1 u L2 u ..., L0 = Bad, L1 = chi.Bad (chi = -1 on P1), |L2| = |F1|, and the union has at most
  2*1260 - (|Bad meet chi.Bad| - |F1|) signings, where F1 = the bad signings whose two restrictions (to P0 and to P1)
  both vanish at the roots of one order e (Corollary U of section 16 and its proof; my reading of it).
This program computes, for every triple T11 and every proper split {P0, P1}, the overlap |Bad meet chi.Bad| and |F1|,
and prints the least value of their difference."""
import sys
from itertools import combinations, product
import numpy as np
Z, U, S5, S7 = [0], [1, 2], [3, 4, 5, 6], [7, 8, 9, 10, 11, 12]
M = 13
def code(eps): return sum(1 << i for i in range(M) if eps[i] < 0)
def bad_signings(T11):
    """list of (sign vector, divisor at which it is bad, heavy class there or None)"""
    out = []
    def rest_sum_one(fixed, v):
        free = [i for i in range(M) if i not in fixed]
        for sg in product((1, -1), repeat=len(free)):
            if sum(sg) == v:
                eps = [0] * M
                for i in fixed: eps[i] = v
                for i, s in zip(free, sg): eps[i] = s
                yield eps, free
    for v in (1, -1):
        for eps, free in rest_sum_one(U, v): out.append((eps, 3, free))
        for eps, free in rest_sum_one(S5, v): out.append((eps, 5, free))
        for eps, free in rest_sum_one(S7, v): out.append((eps, 7, free))
        singles11 = [i for i in range(M) if i not in T11]
        for eps, free in rest_sum_one(singles11, v): out.append((eps, 11, free))
        out.append(([v] * M, 13, None))
    for w, v7, s in product((1, -1), repeat=3):
        if w == v7 == s: continue
        eps = [0] * M
        for i in U: eps[i] = w
        for i in S7: eps[i] = v7
        for i in S5: eps[i] = s
        eps[0] = s + w + v7; assert abs(eps[0]) == 1
        out.append((eps, 105, None))
    assert len(out) == 1260 and len({code(e) for e, d, h in out}) == 1260
    return out
def vanish105(w):
    """does the weight w (dict element -> integer) vanish at the primitive 105th roots, for the structure above?
    slices at 3: u1, u2 alone, the rest in one class; the three slices must be equal as elements of Z[zeta_35], and so on:
    done here with residues: element i has residue (r3, r5, r7)."""
    res = {0: (0, 0, 0), 1: (1, 0, 0), 2: (2, 0, 0)}
    for k, i in enumerate(S5): res[i] = (0, k + 1, 0)
    for k, i in enumerate(S7): res[i] = (0, 0, k + 1)
    def van(wt, ps):
        if not ps: return sum(wt.values()) == 0
        p = ps[0]; sl = [dict() for _ in range(p)]
        for key, c in wt.items():
            if c: s = sl[key[0]]; s[key[1:]] = s.get(key[1:], 0) + c
        for t in range(1, p):
            d = dict(sl[0])
            for k, c in sl[t].items(): d[k] = d.get(k, 0) - c
            if not van(d, ps[1:]): return False
        return True
    wt = {}
    for i, c in w.items(): wt[res[i]] = wt.get(res[i], 0) + c
    return van(wt, [3, 5, 7])
def analyse(T11):
    bad = bad_signings(T11)
    codes = np.array([code(e) for e, d, h in bad], dtype=np.int64)
    cnt = np.zeros(1 << M, dtype=np.int64)
    for c in codes: cnt += np.bincount(codes ^ c, minlength=1 << M)      # cnt[chi] = |Bad meet chi.Bad|
    f1 = np.zeros(1 << M, dtype=np.int64)                                  # f1[P1 as a bit set] = |F1|, for both names of a split
    full = (1 << M) - 1
    for eps, d, heavy in bad:
        if d in (3, 5, 7, 11):
            # both restrictions vanish at d iff one class of the split is a nonempty subset of the heavy class with sign sum 0
            plus = [i for i in heavy if eps[i] > 0]; minus = [i for i in heavy if eps[i] < 0]
            for k in range(1, min(len(plus), len(minus)) + 1):
                for a in combinations(plus, k):
                    ma = sum(1 << i for i in a)
                    for b in combinations(minus, k):
                        q = ma | sum(1 << i for i in b); f1[q] += 1; f1[full ^ q] += 1
        elif d == 105:
            for q in range(1, 1 << (M - 1)):                              # splits {q, complement}, q without the last element
                w0 = {i: eps[i] for i in range(M) if q >> i & 1}; w1 = {i: eps[i] for i in range(M) if not q >> i & 1}
                if vanish105(w0) and vanish105(w1): f1[q] += 1; f1[full ^ q] += 1
    gap = cnt - f1
    assert (gap >= 0).all()
    proper = np.arange(1, full)                                            # chi = -1 on a nonempty proper set
    g = gap[proper]; least = int(g.min()); arg = int(proper[int(g.argmin())])
    return least, arg, int(cnt[arg]), int(f1[arg]), int(cnt[proper].min())
if __name__ == '__main__':
    kinds = {}
    names = {0: 'z', 1: 'u', 2: 'u'}; names.update({i: '5' for i in S5}); names.update({i: '7' for i in S7})
    worst = None
    for T11 in combinations(range(M), 3):
        kind = ''.join(sorted(names[i] for i in T11))
        if kind in kinds: continue                                          # the elements of one kind are interchangeable
        least, arg, ov, f, minov = analyse(T11)
        kinds[kind] = (least, T11, arg, ov, f, minov)
        print('triple of 11 of kind %s (elements %s): least overlap %d; least (overlap - |F1|) over all proper splits: %d (at a split with overlap %d, |F1| %d); so at most %d bad signings of 8192 on any even modulus'
              % (kind, T11, minov, least, ov, f, 2520 - least), flush=True)
    print('kinds of triples:', len(kinds), '; the least difference over all kinds:', min(v[0] for v in kinds.values()))
