# Referee's own enumeration of the structures of a level of 5 of twenty-four elements, from the text's definitions
# (Statement 5 and "Words of this text"), and Tool 1's number from its definition.  Not the author's tabh24.py.
from math import comb
from itertools import combinations_with_replacement

def Z(r):
    return comb(r, r // 2)

def five_tuples(maxsum):
    out = []
    def rec(prefix, left, last):
        if len(prefix) == 5:
            out.append(tuple(prefix)); return
        need = 5 - len(prefix) - 1
        for s in range(min(last, left - need), 0, -1):
            if prefix and (s - prefix[0]) % 2:
                continue
            rec(prefix + [s], left - s, s)
    rec([], maxsum, maxsum)
    return out

def even_partitions(R):
    # partitions of R into even parts, largest first
    out = []
    def rec(left, last, acc):
        if left == 0:
            out.append(tuple(acc)); return
        for p in range(min(last, left), 1, -1):
            if p % 2 == 0:
                rec(left - p, p, acc + [p])
    rec(R, R, [])
    return out

def tool1(full, outside):
    """Number of the signings outside 'sum 0' with five equal sums in every group: full = list of 5-tuples of sizes,
    outside = sizes of the classes in groups that are not full."""
    if not full:
        return 0
    if any(u % 2 for u in outside):
        return 0
    dist = {0: 1}
    for g in full:
        if len({s % 2 for s in g}) != 1:
            return 0
        par = g[0] % 2
        m = min(g)
        w = {}
        for s in range(-m, m + 1):
            if (s - par) % 2 == 0:
                p = 1
                for r in g:
                    p *= comb(r, (r + s) // 2)
                w[s] = p
        nd = {}
        for a, x in dist.items():
            for s, y in w.items():
                nd[a + s] = nd.get(a + s, 0) + x * y
        dist = nd
    tot = sum(v for k, v in dist.items() if k != 0)
    for u in outside:
        tot *= Z(u)
    return tot

def all_structures(m=24):
    """(full groups (sorted, largest first), outside classes, number g of groups that are not full) with a pure signing."""
    tuples = sorted(five_tuples(m), reverse=True)
    res = []
    odd_outside = 0
    for k in range(1, 5):
        for combo in combinations_with_replacement(tuples, k):
            tot = sum(sum(g) for g in combo)
            if tot > m:
                continue
            if any(len({s % 2 for s in g}) != 1 for g in combo):
                continue
            R = m - tot
            if R % 2:
                odd_outside += 1
                continue
            for part in even_partitions(R):
                c = len(part)
                if c == 0:
                    res.append((tuple(combo), (), 0))
                else:
                    for g in range((c + 3) // 4, c + 1):
                        res.append((tuple(combo), part, g))
    return res, odd_outside

EXC_M = {  # Statement 2 (c): x(S)
    (((15, 1, 1, 1, 1), (1, 1, 1, 1, 1)), ()): 16,
    (((13, 3, 1, 1, 1), (1, 1, 1, 1, 1)), ()): 12,
    (((13, 1, 1, 1, 1), (3, 1, 1, 1, 1)), ()): 12,
    (((13, 1, 1, 1, 1), (1, 1, 1, 1, 1)), (2,)): 8,
    (((1, 1, 1, 1, 1), (1, 1, 1, 1, 1)), (14,)): 8,
}
C5_KEYS = {
    (((9, 1, 1, 1, 1), (1, 1, 1, 1, 1)), (2, 2, 2), 3): (1202, (13, 5, 2, 2, 2)),
    (((1, 1, 1, 1, 1), (1, 1, 1, 1, 1)), (10, 2, 2), 3): (420, (10, 5, 5, 2, 2)),
}

def case_of(full, outside, g):
    nfull = len(full)
    R = sum(outside)
    has_one = any(min(G) == 1 for G in full)
    ngroups = nfull + g
    if nfull == 1:
        if R == 0:
            return 'heavy'
        return 'E24' if R <= 6 else 'E+'
    if not has_one:
        return 'V'
    if ngroups <= 4:
        if (full, outside) == (((15, 1, 1, 1, 1), (1, 1, 1, 1, 1)), ()):
            return 'O24'
        return 'M'
    if (full, outside, g) in C5_KEYS:
        return 'C5'
    return 'C'

def eplus_parts(full, outside):
    """Statement 3: (bound for T+, bound for T'')."""
    H = full[0]
    allc = list(H) + list(outside)
    big = [c for c in allc if c >= 10]
    tplus = 0
    if big:
        n = {10: 2, 12: 8, 14: 34}[big[0]]
        prod = 1
        rest = list(allc)
        rest.remove(big[0])
        for c in rest:
            prod *= Z(c)
        tplus = n * prod
    tpp = 68 if (H == (2, 2, 2, 2, 2) and outside == (14,)) else 0
    return tplus, tpp
