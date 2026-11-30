# zmine.py -- referee's own table for Lemma Z, written from the STATEMENT of Proposition M2 (not from zq19.py).
# A structure of the live level of q for nineteen elements: k single elements, r = q - k T-pieces (sizes >= 2),
# U-pieces (a partition of the R = 19 - k - sum(T) elements outside the full group).  Z_q is empty when a U-piece has
# one element.  |F_q(P; v, e)| by (c): product over the pieces of the number of signings of the free elements with sum
# (v for a T-piece, 0 for a U-piece) + the sum of e_p over the S_p inside the piece.
import sys
from math import comb
from itertools import product, combinations

M = 19
SIZE = {3: 2, 5: 4, 7: 6}
PAIRS = [(3, 5), (3, 7), (5, 7)]


def parts(n, k, lo, hi=None):
    """non-increasing sequences of k parts >= lo with sum n"""
    if hi is None:
        hi = n
    if k == 0:
        if n == 0:
            yield ()
        return
    for a in range(min(hi, n - lo * (k - 1)), lo - 1, -1):
        if a * k < n:
            break
        for rest in parts(n - a, k - 1, lo, a):
            yield (a,) + rest


def allparts(n, lo):
    for k in range(0, n // lo + 1):
        yield from parts(n, k, lo)


def nsign(f, s):
    if f < 0 or abs(s) > f or (f + s) % 2:
        return 0
    return comb(f, (f + s) // 2)


def structures(q):
    out = []
    for k in range(0, q + 1):
        r = q - k
        for t in range(2 * r, M - k + 1):
            for T in parts(t, r, 2):
                R = M - k - t
                for U in allparts(R, 1):
                    out.append((k, T, U))
    return out


def fsize(T, U, P, place):
    """|F_q(P)| = sum over v and e; place[p] = ('T', i) or ('U', i); the sets of P in one piece are disjoint"""
    tot = 0
    for v in (1, -1):
        for e in product((1, -1), repeat=len(P)):
            val = 1
            for kind, sizes, base in (('T', T, v), ('U', U, 0)):
                for i, sz in enumerate(sizes):
                    ins = [j for j, p in enumerate(P) if place[p] == (kind, i)]
                    free = sz - sum(SIZE[P[j]] for j in ins)
                    val *= nsign(free, base + sum(e[j] for j in ins))
                    if val == 0:
                        break
                if val == 0:
                    break
            tot += val
    return tot


# least number of elements of one piece that holds the three sets with the pairs of D disjoint
MINUNION3 = {frozenset(): 6, frozenset([(3, 5)]): 6, frozenset([(3, 7)]): 8, frozenset([(5, 7)]): 10,
             frozenset([(3, 5), (3, 7)]): 8, frozenset([(3, 5), (5, 7)]): 10, frozenset([(3, 7), (5, 7)]): 10,
             frozenset(PAIRS): 12}


def values(q, k, T, U):
    """returns (F_empty, best value with pairwise disjoint sets, its placement, best value in general, its placement,
    loose value (each pair alone at its best), list of all disjoint values)"""
    if any(u == 1 for u in U):
        return 0, 0, None, 0, None, 0, [0]
    pieces = [('T', i) for i in range(len(T))] + [('U', i) for i in range(len(U))]
    size = {('T', i): T[i] for i in range(len(T))}
    size.update({('U', i): U[i] for i in range(len(U))})
    f0 = fsize(T, U, (), {})
    fpair = {}
    for P in PAIRS:
        for a in pieces:
            for b in pieces:
                if size[a] < SIZE[P[0]] or size[b] < SIZE[P[1]]:
                    continue
                if a == b and size[a] < SIZE[P[0]] + SIZE[P[1]]:
                    continue
                fpair[(P, a, b)] = fsize(T, U, P, {P[0]: a, P[1]: b})
    loose = f0 + sum(max([v for (PP, a, b), v in fpair.items() if PP == P] + [0]) for P in PAIRS)
    bestd, wd, bestg, wg = f0, (None, None, None), f0, (None, None, None)
    alld = set([f0])
    opts = {p: [None] + [a for a in pieces if size[a] >= SIZE[p]] for p in (3, 5, 7)}
    for l3 in opts[3]:
        for l5 in opts[5]:
            for l7 in opts[7]:
                loc = {3: l3, 5: l5, 7: l7}
                # pairwise disjoint sets: the sets in one piece need room for all of them
                ok = True
                for a in pieces:
                    if sum(SIZE[p] for p in (3, 5, 7) if loc[p] == a) > size[a]:
                        ok = False
                cross = [P for P in PAIRS if loc[P[0]] is not None and loc[P[1]] is not None]
                if ok:
                    val = f0 + sum(fpair[(P, loc[P[0]], loc[P[1]])] for P in cross)
                    alld.add(val)
                    if val > bestd:
                        bestd, wd = val, (l3, l5, l7)
                # in general: pairs in different pieces are disjoint; pairs in one piece may be chosen disjoint if room
                diff = [P for P in cross if loc[P[0]] != loc[P[1]]]
                same = [P for P in cross if loc[P[0]] == loc[P[1]]]
                base = f0 + sum(fpair[(P, loc[P[0]], loc[P[1]])] for P in diff)
                if len(same) == 3:
                    a = l3
                    cand = 0
                    for D, need in MINUNION3.items():
                        if need <= size[a]:
                            cand = max(cand, sum(fpair.get((P, a, a), 0) for P in D))
                    val = base + cand
                else:
                    val = base + sum(fpair.get((P, loc[P[0]], loc[P[1]]), 0) for P in same)
                if val > bestg:
                    bestg, wg = val, (l3, l5, l7)
    return f0, bestd, wd, bestg, wg, loose, sorted(alld, reverse=True)


def name(k, T, U):
    return '((%s%s1^%d); %s)' % (','.join(map(str, T)), ',' if T else '', k, '+'.join(map(str, U)) if U else '0')


def main():
    for q in (11, 13, 17, 19):
        st = structures(q)
        nall = len(st)
        nu2 = sum(1 for (k, T, U) in st if all(u >= 2 for u in U))
        rows = []
        dvals = set()
        for (k, T, U) in st:
            f0, bd, wd, bg, wg, loose, alld = values(q, k, T, U)
            rows.append((bd, bg, loose, f0, k, T, U, wd, wg))
            dvals.update(alld)
        print('q = %d: structures (k; T; U as a partition): %d; of them with no U-piece of one element: %d' % (q, nall, nu2))
        print('   pairwise disjoint: the values (sum over P) from the top:', sorted(dvals, reverse=True)[:10])
        rows.sort(key=lambda r: (-r[0], -r[1]))
        for r in rows[:6]:
            print('   disjoint best %d, general best %d, loose %d, F(empty) %d : %s ; disjoint placement (S3,S5,S7) %s ; general placement %s'
                  % (r[0], r[1], r[2], r[3], name(r[4], r[5], r[6]), r[7], r[8]))
        gb = sorted(set(r[1] for r in rows), reverse=True)[:6]
        lb = sorted(set(r[2] for r in rows), reverse=True)[:6]
        print('   in general (joint placements with overlaps allowed): best values by structure from the top:', gb)
        print('   loose (each pair alone): best values by structure from the top:', lb)
        top = max(r[1] for r in rows)
        print('   structures whose general best is the top %d:' % top, [name(r[4], r[5], r[6]) for r in rows if r[1] == top])
        topd = max(r[0] for r in rows)
        print('   structures whose disjoint best is the top %d:' % topd, [name(r[4], r[5], r[6]) for r in rows if r[0] == topd])
        # second values in detail for the top structure
        for r in rows[:1]:
            f0, bd, wd, bg, wg, loose, alld = values(q, r[4], r[5], r[6])
            print('   top structure %s: all values with pairwise disjoint sets: %s' % (name(r[4], r[5], r[6]), alld))
        # the largest disjoint value among structures other than the top one
        if len(rows) > 1:
            print('   largest disjoint value over the other structures: %d (%s); largest general value over the other structures: %d'
                  % (rows[1][0], name(rows[1][4], rows[1][5], rows[1][6]), max(r[1] for r in rows[1:])))


if __name__ == '__main__':
    main()
