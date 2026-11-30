# Referee's by-product (not my part): what Proposition M2 (c), (d) give for |Z_q| over ALL structures of the first live
# level of q for twenty-one elements, written from the statement (not from the author's zq21.py, which I did not open).
#   structure: k >= 1 single elements, q - k T-pieces (sizes >= 2), U-pieces (sizes >= 2; a U-piece of one element: Z_q empty)
#   |F_q(empty)| and |F_q(pair)| for a placement of the two sets of the pair in pieces: the products of (c), summed over the signs
#   (1) S_3, S_5, S_7 pairwise disjoint: each set in one piece or in none, sets in one piece need room together:
#       |Z_q| = |F(empty)| + the sum over the pairs with both sets placed     -> the values from the top
#   (2) not pairwise disjoint: at most TWO pairs are admissible (three admissible pairs are three pairwise disjoint sets):
#       |Z_q| <= |F(empty)| + the two largest of the three "pair placed alone" maxima   -> a bound
#   (3) the text's (Z0): |F(empty)| + all three maxima
from math import comb
from itertools import product, combinations

M = 21


def ways(n, t):
    if n < 0 or (n + t) % 2 or abs(t) > n:
        return 0
    return comb(n, (n + t) // 2)


def parts(total, least, most=None):
    """partitions of total into parts >= least, as non-increasing tuples"""
    if most is None:
        most = total
    if total == 0:
        yield ()
        return
    for first in range(min(total, most), least - 1, -1):
        for rest in parts(total - first, least, first):
            yield (first,) + rest


def structures(q):
    for k in range(1, q + 1):
        r = q - k
        for t in range(2 * r, M - k + 1):
            u = M - k - t
            if u == 1:
                continue
            for T in parts(t, 2):
                if len(T) != r:
                    continue
                for U in parts(u, 2):
                    yield k, T, U


def fval(pieces, placed):
    """sum over v and the signs of the product of (c); placed: dict p -> index of its piece"""
    P = sorted(placed)
    tot = 0
    for v in (1, -1):
        for e in product((1, -1), repeat=len(P)):
            pr = 1
            for i, (size, isT) in enumerate(pieces):
                inside = [(p, ee) for p, ee in zip(P, e) if placed[p] == i]
                pr *= ways(size - sum(p - 1 for p, ee in inside), v * isT + sum(ee for p, ee in inside))
                if not pr:
                    break
            tot += pr
    return tot


for q in (11, 13, 17, 19):
    best1 = {}
    best2 = (-1, None)
    best3 = (-1, None)
    nstruct = 0
    nplace = 0
    for k, T, U in structures(q):
        nstruct += 1
        pieces = [(s, 1) for s in T] + [(s, 0) for s in U]
        f0 = fval(pieces, {})
        pairval = {}
        alone = {}
        for P in combinations((3, 5, 7), 2):
            m = 0
            for i in range(len(pieces)):
                for j in range(len(pieces)):
                    need = {}
                    need[i] = need.get(i, 0) + P[0] - 1
                    need[j] = need.get(j, 0) + P[1] - 1
                    if any(need[x] > pieces[x][0] for x in need):
                        continue
                    val = fval(pieces, {P[0]: i, P[1]: j})
                    pairval[(P, i, j)] = val
                    m = max(m, val)
            alone[P] = m
        srt = sorted(alone.values(), reverse=True)
        v2 = f0 + srt[0] + srt[1]
        v3 = f0 + sum(srt)
        if v2 > best2[0]:
            best2 = (v2, (k, T, U, f0, dict(alone)))
        if v3 > best3[0]:
            best3 = (v3, (k, T, U, f0, dict(alone)))
        # (1) joint placements of the three pairwise disjoint sets
        opts = [None] + list(range(len(pieces)))
        seen = set()
        for pl in product(opts, repeat=3):
            need = {}
            for p, x in zip((3, 5, 7), pl):
                if x is not None:
                    need[x] = need.get(x, 0) + p - 1
            if any(need[x] > pieces[x][0] for x in need):
                continue
            # placements that differ only by pieces of equal kind give equal values; they are all gone through
            nplace += 1
            val = f0
            for (a, pa), (b, pb) in combinations(list(zip((3, 5, 7), pl)), 2):
                if pa is not None and pb is not None:
                    val += pairval[((a, b), pa, pb)]
            key = (k, T, U)
            if val not in best1:
                best1[val] = set()
            if len(best1[val]) < 4:
                best1[val].add((key, tuple(None if x is None else pieces[x] for x in pl)))
    top = sorted(best1, reverse=True)[:5]
    print("q = %d: structures without a U-piece of one element: %d; the values of |Z_q| from the top when S_3, S_5, S_7 are pairwise disjoint: %s" % (q, nstruct, top))
    for val in top[:2]:
        for key, pl in sorted(best1[val], key=str)[:3]:
            print("   %d at k = %d single elements, T-pieces %s, U-pieces %s; S_3, S_5, S_7 in the pieces (size, T?) %s" % ((val,) + key + (pl,)))
    print("   not pairwise disjoint: |Z_q| <= %d (|F(empty)| + the two largest pair maxima; at k = %d, T %s, U %s: %d + %s);  with all three maxima (the text's (Z0)): %d" % (
        best2[0], best2[1][0], best2[1][1], best2[1][2], best2[1][3], sorted(best2[1][4].values(), reverse=True), best3[0]))
