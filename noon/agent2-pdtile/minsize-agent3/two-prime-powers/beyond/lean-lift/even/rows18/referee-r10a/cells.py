# cells.py -- the finite enumerations of Lemma H and Lemma S, written by the referee from the text's definitions.
# No multisets of Z_n here: only vectors, shapes, weights, and for every 3 x 5 matrix of cell sizes the set of
# signings that satisfy the NECESSARY conditions of Lemma H on both sides (the two-sided truth, if Lemma H holds).
import sys, itertools
from math import comb
sys.path.insert(0, '/home/agent3/lean/lift-check/even/rows18/referee-r10a')
import numpy as np
import rfc

HEAVY = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]


def short_pair(v):
    for i in range(len(v)):
        for j in range(len(v)):
            if i != j and v[i] > 0 and v[j] > 0 and v[i] % 2 == 0 and v[j] % 2 == 1 and v[i] + v[j] <= 5:
                return True
    return False


def comps(total, parts):
    if parts == 1:
        yield (total,)
        return
    for x in range(total + 1):
        for r in comps(total - x, parts - 1):
            yield (x,) + r


def partitions(g, k, mx=None):
    if mx is None:
        mx = g
    if k == 0:
        if g == 0:
            yield ()
        return
    for x in range(min(g, mx), 0, -1):
        for r in partitions(g - x, k - 1, x):
            yield (x,) + r


print('(1) weights, by brute force over the signings with five equal sums +-2')
# one full group (4,4,2,2,2), p and q elements of Y in the two classes of four
def wt(tau):
    return comb(4, (4 + tau) // 2)
best = 0
for p in range(5):
    for q in range(5 - p):
        # Y's other 4-p-q elements go to the classes of two (as many as fit), their place must not matter: try all
        vals = set()
        for rest in comps(4 - p - q, 3):
            if max(rest) > 2:
                continue
            sizes = [4, 4, 2, 2, 2]
            ycnt = [p, q] + list(rest)
            # elements: per class, first the Y elements
            isY = []
            cls = []
            for t in range(5):
                for j in range(sizes[t]):
                    cls.append(t)
                    isY.append(j < ycnt[t])
            tot = 0
            for sg in itertools.product((1, -1), repeat=14):
                sums = [0] * 5
                for i, s in enumerate(sg):
                    sums[cls[i]] += s
                if sums[0] in (2, -2) and all(x == sums[0] for x in sums):
                    tau = -sum(s for i, s in enumerate(sg) if isY[i])
                    tot += wt(tau)
            vals.add(tot)
        assert vals == {2 * (16 + 12 * (p + q) - p * q)}, (p, q, vals)
        best = max(best, 2 * (16 + 12 * (p + q) - p * q))
print('    (4,4,2,2,2): 2*(16 + 12(p+q) - pq) confirmed for all p + q <= 4 and every place of the other elements of Y; largest', best)
tab = {}
for p in range(5):
    vals = set()
    for rest in comps(4 - p, 4):
        if max(rest) > 2:
            continue
        sizes = [6, 2, 2, 2, 2]
        ycnt = [p] + list(rest)
        isY = []
        cls = []
        for t in range(5):
            for j in range(sizes[t]):
                cls.append(t)
                isY.append(j < ycnt[t])
        tot = 0
        for sg in itertools.product((1, -1), repeat=14):
            sums = [0] * 5
            for i, s in enumerate(sg):
                sums[cls[i]] += s
            if sums[0] in (2, -2) and all(x == sums[0] for x in sums):
                tau = -sum(s for i, s in enumerate(sg) if isY[i])
                tot += wt(tau)
        vals.add(tot)
    assert len(vals) == 1
    tab[p] = vals.pop()
print('    (6,2,2,2,2): weight by the number of elements of Y in the class of six:', tab)

print('(2) vectors a = s - k (k >= 0 of four elements)')
VEC = {}
for s in HEAVY:
    ev, odd_ok, zero = [], [], []
    for k in comps(4, 5):
        a = tuple(x - y for x, y in zip(s, k))
        if min(a) < 0:
            continue
        if min(a) == 0:
            zero.append(a)
        elif all(x % 2 == 0 for x in a):
            ev.append(a)
        elif not short_pair(a):
            odd_ok.append(a)
    VEC[s] = (ev, odd_ok, zero)
    print('   ', s, 'all even and positive:', sorted(set(tuple(sorted(a, reverse=True)) for a in ev)), len(ev), 'vectors;',
          'positive, an odd entry, no short pair:', odd_ok, '; with an entry 0:', len(zero), 'vectors')

print('(3) five positive parts of g <= 10 without a short pair:')
for g in range(5, 11):
    print('    g =', g, [p for p in partitions(g, 5) if not short_pair(p)])
print('    and for g = 11, 12 (not needed, |c_t| <= 10):', {g: [p for p in partitions(g, 5) if not short_pair(p)] for g in (11, 12)})

print('(4) the weight bounds of Lemma S, all pairs (k_Z, k_Y) with k_Z + k_Y <= s')
EXC_B = {((6, 4, 4, 2, 2), (6, 3, 3, 1, 1)): 18, ((8, 4, 2, 2, 2), (8, 3, 1, 1, 1)): 18,
         ((6, 6, 2, 2, 2), (6, 5, 1, 1, 1)): 20, ((6, 6, 2, 2, 2), (5, 6, 1, 1, 1)): 20, ((10, 2, 2, 2, 2), (10, 1, 1, 1, 1)): 22}


def wbound(s, kz, ky):
    a = tuple(x - y for x, y in zip(s, kz))
    srt = tuple(sorted(a, reverse=True))
    if min(a) > 0 and all(x % 2 == 0 for x in a):
        if srt == (4, 4, 2, 2, 2):
            p, q = [ky[t] for t in range(5) if a[t] == 4]
            return 2 * (16 + 12 * (p + q) - p * q)
        if srt == (6, 2, 2, 2, 2):
            p = [ky[t] for t in range(5) if a[t] == 6][0]
            return tab[p]
        raise ValueError
    if (s, a) in EXC_B:
        return 6 * EXC_B[(s, a)]
    if s == (6, 6, 2, 2, 2) and a[0] == 5 and a[1] == 5 and sorted(a[2:]) == [0, 2, 2]:
        return 48
    if s == (10, 2, 2, 2, 2) and a[0] == 10 and sorted(a[1:]) == [0, 0, 2, 2]:
        return 48
    return 0


for s in HEAVY:
    one = two = 0
    arg = None
    for kz in comps(4, 5):
        for ky in comps(4, 5):
            if any(x + y > z for x, y, z in zip(kz, ky, s)):
                continue
            w1, w2 = wbound(s, kz, ky), wbound(s, ky, kz)
            one = max(one, w1)
            if min(w1, w2) > two:
                two, arg = min(w1, w2), (kz, ky)
    print('   ', s, 'one-sided', one, '; two-sided (min of the two weights)', two, 'at (k_Z, k_Y) =', arg, '; so |S\'| <=', 2 + two)

print('(5) the two-sided NECESSARY sets, by brute force over the signings, for every matrix of cell sizes')
print('    (rows C, Y, Z with 10, 4, 4 elements; columns the five classes modulo 5); T(M) = the signings with')
print('    eta in H(a), eta\' in H(a\') and sigma(Y) = sigma(Z), where H is the superset that Lemma H gives:')
print('    five equal sums +-2 if the vector is all even; (-6v, v, v, v, v) for (6,3,3,1,1); empty otherwise')
S18 = rfc.signs(18)
for s in HEAVY[:2]:
    results = []
    nmat = 0
    for ky in comps(4, 5):
        for kz in comps(4, 5):
            c = tuple(z - x - y for x, y, z in zip(ky, kz, s))
            if min(c) < 0:
                continue
            nmat += 1
            cols = []
            pos = 0
            cell = {}
            for t in range(5):
                for r, cnt in enumerate((c[t], ky[t], kz[t])):
                    cell[(r, t)] = list(range(pos, pos + cnt))
                    pos += cnt
            sig = {key: (S18[:, idx].sum(axis=1) if idx else np.zeros(S18.shape[0], dtype=np.int64)) for key, idx in cell.items()}

            def hset(other):  # other = 1 (Y) or 2 (Z): the signing (eps|C, -eps|other)
                a = tuple(c[t] + (ky[t] if other == 1 else kz[t]) for t in range(5))
                D = [sig[(0, t)] - sig[(other, t)] for t in range(5)]
                ok = np.zeros(S18.shape[0], dtype=bool)
                if min(a) > 0 and all(x % 2 == 0 for x in a):
                    for u in (2, -2):
                        m = np.ones(S18.shape[0], dtype=bool)
                        for t in range(5):
                            m &= (D[t] == u)
                        ok |= m
                elif s == (6, 4, 4, 2, 2) and a == (6, 3, 3, 1, 1):
                    for v in (1, -1):
                        m = (D[0] == -6 * v)
                        for t in range(1, 5):
                            m &= (D[t] == v)
                        ok |= m
                return ok
            h1, h2 = hset(1), hset(2)
            sY = sum(sig[(1, t)] for t in range(5))
            sZ = sum(sig[(2, t)] for t in range(5))
            T = h1 & h2 & (sY == sZ)
            # the count on Z_15 by formula: bad at 15 iff the matrix of cell sums is a_X + b_t
            results.append((2 * int(T.sum()), 2 * int(h1.sum()), 2 * int(h2.sum()), c, ky, kz))
    results.sort(reverse=True)
    print('   ', s, ':', nmat, 'matrices (ordered pairs k_Y, k_Z);', sum(1 for r in results if r[0] > 0), 'with T(M) not empty; sizes of T(M) met:',
          sorted(set(r[0] for r in results)), '; largest |T(M)|', results[0][0])
    for r in results[:6]:
        print('        |T| %d  (|H(a)| %d, |H(a\')| %d)  C %s  Y %s  Z %s' % r)
    kinds = {}
    for r in results:
        if r[0] > 0:
            kinds.setdefault(r[0], []).append(r[3:])
    for k, v in sorted(kinds.items()):
        print('        |T| = %d: %d ordered matrices, e.g. C, Y, Z = %s' % (k, len(v), v[0]))
print('done')
