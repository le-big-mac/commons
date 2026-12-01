# Referee t23a, second look: my own table of the standard levels of q = 11, 13, 17, 19 for twenty-three elements,
# written from Proposition M2 (b), (c), (d) of T23 (not from the author's zq23.py or after23.py, not opened):
#  - |Z°_q| over all placements of pairwise disjoint S_3, S_5, S_7 (the two top values, for Proposition E'),
#  - for Proposition D': the largest, over the structures, of |F_q(empty)| + the sum over the pairs outside M of the
#    largest |F_q(pair)| with that pair placed alone; and the seven totals.
import itertools, sys
from math import comb

SZ = {3: 2, 5: 4, 7: 6}
PAIRS = [(3, 5), (3, 7), (5, 7)]

def parts(n, mn, mx=None):
    """partitions of n into parts >= mn (nonincreasing), any number of parts"""
    if mx is None: mx = n
    if n == 0:
        yield (); return
    for a in range(min(mx, n), mn - 1, -1):
        for r in parts(n - a, mn, a): yield (a,) + r

def parts_k(n, k, mn, mx=None):
    """partitions of n into exactly k parts >= mn"""
    if mx is None: mx = n
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(min(mx, n - mn*(k-1)), mn - 1, -1):
        if a*k < n: break
        for r in parts_k(n - a, k - 1, mn, a): yield (a,) + r

def N(f, s):
    if f < 0 or (f + s) % 2 or abs(s) > f: return 0
    return comb(f, (f + s)//2)

def structures(q):
    out = []
    for k in range(max(1, 2*q - 23), q + 1):
        t = q - k
        for sumT in range(2*t, 23 - k + 1):
            R = 23 - k - sumT
            if R == 1: continue
            for T in parts_k(sumT, t, 2):
                for U in parts(R, 2):
                    out.append((k, T, U))
    return out

def F_empty(pieces):
    tot = 0
    for v in (1, -1):
        pr = 1
        for size, isT in pieces: pr *= N(size, v*isT)
        tot += pr
    return tot

def F_pair(pieces, p, i, p2, j):
    """|F_q({p,p2})| with S_p inside piece i and S_p2 inside piece j (disjoint sets)"""
    need = {}
    need[i] = need.get(i, 0) + SZ[p]; need[j] = need.get(j, 0) + SZ[p2]
    for m, x in need.items():
        if pieces[m][0] < x: return 0
    tot = 0
    for v in (1, -1):
        for e in (1, -1):
            for e2 in (1, -1):
                pr = 1
                for m, (size, isT) in enumerate(pieces):
                    free = size - (SZ[p] if m == i else 0) - (SZ[p2] if m == j else 0)
                    target = v*isT + (e if m == i else 0) + (e2 if m == j else 0)
                    pr *= N(free, target)
                    if pr == 0: break
                tot += pr
    return tot

def main():
    res = {}
    for q in (11, 13, 17, 19):
        vals = {}       # value of |Z°_q| -> one description (pairwise disjoint)
        best_loose = {} # frozenset of excluded pairs -> best sum
        nst = 0
        for k, T, U in structures(q):
            nst += 1
            pieces = [(s, 1) for s in T] + [(s, 0) for s in U]
            f0 = F_empty(pieces)
            np_ = len(pieces)
            # representatives of piece indices: pieces of equal (size, type) are alike; keep up to three of each kind
            reps = []; seen = {}
            for m, pc in enumerate(pieces):
                seen[pc] = seen.get(pc, 0) + 1
                if seen[pc] <= 3: reps.append(m)
            fp = {}
            for (p, p2) in PAIRS:
                for i in reps:
                    for j in reps:
                        fp[(p, i, p2, j)] = F_pair(pieces, p, i, p2, j)
            # each pair alone
            mx = {pr: max([fp[(pr[0], i, pr[1], j)] for i in reps for j in reps] + [0]) for pr in PAIRS}
            for r in range(0, 4):
                for M in itertools.combinations(PAIRS, r):
                    s = f0 + sum(mx[pr] for pr in PAIRS if pr not in M)
                    key = frozenset(M)
                    if s > best_loose.get(key, (-1,))[0]: best_loose[key] = (s, (k, T, U), f0, {pr: mx[pr] for pr in PAIRS if pr not in M})
            # pairwise disjoint: all placements (None = in no piece)
            opts = reps + [None]
            for i3 in opts:
                for i5 in opts:
                    for i7 in opts:
                        need = {}
                        for p, i in ((3, i3), (5, i5), (7, i7)):
                            if i is not None: need[i] = need.get(i, 0) + SZ[p]
                        if any(pieces[m][0] < x for m, x in need.items()): continue
                        val = f0
                        if i3 is not None and i5 is not None: val += fp[(3, i3, 5, i5)]
                        if i3 is not None and i7 is not None: val += fp[(3, i3, 7, i7)]
                        if i5 is not None and i7 is not None: val += fp[(5, i5, 7, i7)]
                        if val not in vals: vals[val] = ((k, T, U), tuple(None if i is None else pieces[i] for i in (i3, i5, i7)))
        top = sorted(vals, reverse=True)[:5]
        print('q = %d: structures (no outside class of one element) %d; |Z°_q| from the top, pairwise disjoint: %s' % (q, nst, top))
        for v in top[:2]: print('    %d at (k, T, U) = %s with S_3, S_5, S_7 in pieces (size, T-piece?) %s' % (v, vals[v][0], vals[v][1]))
        res[q] = best_loose
        print('    each pair alone, no pair excluded: %s' % (best_loose[frozenset()],))
    print('Proposition D\': the totals 938808 + b_11 + (b_13 + 2) + b_17 + b_19 + 2 by the set of pairs that meet:')
    for r in range(1, 4):
        for M in itertools.combinations(PAIRS, r):
            key = frozenset(M)
            b = {q: res[q][key][0] for q in res}
            tot = 938808 + b[11] + (b[13] + 2) + b[17] + b[19] + 2
            print('    pairs that meet %s: b_11 %d, b_13 %d, b_17 %d, b_19 %d: total %d' % (list(M), b[11], b[13], b[17], b[19], tot))
    b = {q: res[q][frozenset()][0] for q in res}
    print('    (no pair excluded: b_11 %d, b_13 %d, b_17 %d, b_19 %d; with 938808: %d, the crude 943702 of case (D))' % (
        b[11], b[13], b[17], b[19], 938808 + b[11] + (b[13] + 2) + b[17] + b[19] + 2))

if __name__ == '__main__':
    main()
