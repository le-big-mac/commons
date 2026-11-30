"""Referee r10b, for part E of the report (what follows and is not drawn).  NOT a test on multisets: a finite count.
GIVEN Lemma W (1) and Lemma H of the text (taken as stated, with the descriptions in the proof of Lemma H):
every eps in S', apart from the 2 signings "u on C, -u on Y u Z", has
   eta = (eps|C, -eps|Y) in N°(A), eta' = (eps|C, -eps|Z) in N°(A'), sigma(Y) = sigma(Z) != sigma(C),
and N°(A) lies in an explicit set D(a) that depends only on the vector a = s - k_Z of A (k_Z the vector of Z):
   all entries even and positive:   five equal sums +2 or five equal sums -2 on the sets A n c_t      (Lemma H (a))
   a = (6,3,3,1,1), (6,5,1,1,1):    the single elements have one sign v, a set of three or five has sum v,
                                    the set of six has six signs -v                                    (proof of (b))
   s = (6,6,2,2,2), a = (5,5;2,2,0): ten equal signs on the two sets of five, opposite signs in each pair (proof of (c))
   the other exceptions ((8,3,1,1,1), (10,1,1,1,1), (10;2,2,0,0)) are not explicit in the text: pairs with them are
   NOT counted here and are listed as 'open'
   every other vector: empty.
For each heavy structure s and each pair (k_Z, k_Y) this program counts ALL signings eps of the eighteen elements with
eta in D(a), eta' in D(a') and the three conditions on the sums: 2 + (the largest count) bounds |S'|."""
import numpy as np
from itertools import product

idx = np.arange(1 << 18, dtype=np.int64)
EPS = (1 - 2 * ((idx[:, None] >> np.arange(18)[None, :]) & 1)).astype(np.int8)

def vectors(s):
    return [k for k in product(*[range(min(4, x) + 1) for x in s]) if sum(k) == 4]

def kind(s, a):
    if min(a) > 0 and all(x % 2 == 0 for x in a): return "even"
    sa = tuple(sorted(a, reverse=True))
    if s == (6, 4, 4, 2, 2) and sa == (6, 3, 3, 1, 1): return "odd"
    if s == (6, 6, 2, 2, 2) and sa == (6, 5, 1, 1, 1): return "odd"
    if s == (6, 6, 2, 2, 2) and sa == (5, 5, 2, 2, 0) and a[0] == 5 and a[1] == 5: return "c"
    if s == (8, 4, 2, 2, 2) and sa == (8, 3, 1, 1, 1): return "open"
    if s == (10, 2, 2, 2, 2) and sa in ((10, 1, 1, 1, 1), (10, 2, 2, 0, 0)): return "open"
    return "empty"

def member(kd, eta, cls_sets):
    """eta: matrix of signs on all eighteen places (0 outside A); cls_sets: for each class the places of A in it"""
    if kd == "even":
        sums = np.stack([eta[:, c].sum(axis=1) for c in cls_sets], axis=1)
        return (np.abs(sums[:, 0]) == 2) & (sums == sums[:, :1]).all(axis=1)
    if kd == "odd":
        singles = [c[0] for c in cls_sets if len(c) == 1]
        v = eta[:, singles[0]]
        ok = np.ones(len(eta), dtype=bool)
        for b in singles[1:]: ok &= (eta[:, b] == v)
        for c in cls_sets:
            if len(c) in (3, 5): ok &= (eta[:, c].sum(axis=1) == v)
            elif len(c) == 6: ok &= (eta[:, c] == -v[:, None]).all(axis=1)
        return ok
    if kd == "c":
        ten = cls_sets[0] + cls_sets[1]
        ok = (eta[:, ten] == eta[:, ten[:1]]).all(axis=1)
        for c in cls_sets[2:]:
            if len(c) == 2: ok &= (eta[:, c].sum(axis=1) == 0)
        return ok
    raise ValueError(kd)

def run(s):
    vs = vectors(s); best = (0, None); opens = set(); table = {}
    global bestout
    bestout = [0, None]
    start = [sum(s[:t]) for t in range(5)]
    for kZ in vs:
        for kY in vs:
            kC = tuple(s[t] - kZ[t] - kY[t] for t in range(5))
            if min(kC) < 0: continue
            a = tuple(s[t] - kZ[t] for t in range(5)); a2 = tuple(s[t] - kY[t] for t in range(5))
            k1, k2 = kind(s, a), kind(s, a2)
            if "empty" in (k1, k2): continue
            if "open" in (k1, k2): opens.add((kZ, kY)); continue
            Cs = [list(range(start[t], start[t] + kC[t])) for t in range(5)]
            Ys = [list(range(start[t] + kC[t], start[t] + kC[t] + kY[t])) for t in range(5)]
            Zs = [list(range(start[t] + kC[t] + kY[t], start[t] + s[t])) for t in range(5)]
            C = sum(Cs, []); Y = sum(Ys, []); Z = sum(Zs, [])
            eta = EPS.copy(); eta[:, Y] *= -1; eta[:, Z] = 0
            eta2 = EPS.copy(); eta2[:, Z] *= -1; eta2[:, Y] = 0
            ok = member(k1, eta, [Cs[t] + Ys[t] for t in range(5)]) & member(k2, eta2, [Cs[t] + Zs[t] for t in range(5)])
            sC = EPS[:, C].sum(axis=1); sY = EPS[:, Y].sum(axis=1); sZ = EPS[:, Z].sum(axis=1)
            ok &= (sY == sZ) & (sC != sY)
            # the two signings "u on C, -u on Y u Z" are counted apart (their eta has fourteen equal signs)
            n = int(ok.sum())
            # of these, the signings with five equal sums on the five classes of B (not 0) are bad at 5^i: they lie in N'(B)
            bs = np.stack([EPS[:, start[t]:start[t] + s[t]].sum(axis=1) for t in range(5)], axis=1)
            inN = (bs == bs[:, :1]).all(axis=1) & (bs[:, 0] != 0)
            nout = int((ok & ~inN).sum())
            key = (tuple(sorted(zip(kZ, kY, kC), reverse=True)))
            table[key] = max(table.get(key, (0, 0)), (n, nout))
            if n > best[0]: best = (n, (kZ, kY))
            if nout > bestout[0]: bestout[0] = nout; bestout[1] = (kZ, kY)
    return best, opens, table

for s in ((4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)):
    best, opens, table = run(s)
    vals = sorted(set(table.values()), reverse=True)
    print("s = %s: largest two-sided count %d at (k_Z, k_Y) = %s, so |S'| <= %d over the counted pairs; largest count outside 'five equal sums on the classes of B' %d at %s; (count, count outside) met: %s; pairs not counted (an exception of Lemma H that the text does not make explicit): %d"
          % (s, best[0], best[1], best[0] + 2, bestout[0], bestout[1], vals, len(opens)), flush=True)
