# Referee's own tables: Tool 1 (levels of 5) and Tool 2 (levels of q >= 7), written from the text's definitions.
from math import comb
from itertools import combinations_with_replacement
import sys

def Z(r): return comb(r, r//2) if r % 2 == 0 else 0

def parts_exact(total, k, least=1, largest=None):
    # partitions of total into exactly k parts >= least, non-increasing
    if largest is None: largest = total
    if k == 0:
        if total == 0: yield ()
        return
    for first in range(min(largest, total - least*(k-1)), least-1, -1):
        if first*k < total: break
        for rest in parts_exact(total-first, k-1, least, first):
            yield (first,)+rest

def groups5(maxsize):
    out = []
    for t in range(5, maxsize+1):
        for p in parts_exact(t, 5): out.append(p)
    return out

def tool1(groups, R, outside=True):
    # number of the first tool for full groups `groups` (each 5 sizes) and R other elements
    # sum over (s_j), s_j of the parity of group j, |s_j| <= least size, of prod C(r,(r+s)/2); times Z(R)
    for g in groups:
        if len({r % 2 for r in g}) > 1: return 0
    def rec(j, tot):
        if j == len(groups):
            if outside and tot == 0: return 0
            return 1
        g = groups[j]; m = min(g); par = g[0] % 2; s = 0
        for sj in range(-m, m+1):
            if (sj - par) % 2: continue
            w = 1
            for r in g: w *= comb(r, (r+sj)//2)
            if w: s += w*rec(j+1, tot+sj)
        return s
    return rec(0, 0)*Z(R)

def structures5(m):
    G = groups5(m)
    res = []
    def rec(start, chosen, used):
        if chosen:
            res.append((tuple(chosen), m-used))
        for a in range(start, len(G)):
            if used+sum(G[a]) <= m:
                rec(a, chosen+[G[a]], used+sum(G[a]))
    rec(0, [], 0)
    return res

def table5(m, outside=True):
    t = []
    for gs, R in structures5(m):
        v = tool1(gs, R, outside)
        if v: t.append((v, gs, R))
    t.sort(reverse=True)
    return t

def tool2_table(q, m, n, om):
    # n[r], om[u] dictionaries (missing = not allowed to be needed -> error)
    # value of a full group with a single element: 2*prod n(r_t), r_t>=2
    def gval(g):
        v = 2
        for r in g:
            if r >= 2: v *= n[r]
        return v
    allg = []
    for t in range(q, m+1):
        for p in parts_exact(t, q):
            if p[-1] == 1: allg.append(p)
    from functools import lru_cache
    @lru_cache(None)
    def W(R, cap):
        # largest product over ways to split R into parts <= cap: a subclass U (om) or a further full group (gval)
        if R == 0: return 1
        best = 0
        for a in range(min(R, cap), 0, -1):
            cands = []
            if a in om: cands.append(om[a])
            else: raise KeyError(('om', a))
            for g in allg:
                if sum(g) == a: cands.append(gval(g))
            best = max(best, max(cands)*W(R-a, a))
        return best
    t = []
    for g in allg:
        R = m-sum(g)
        v = gval(g)*W(R, R) if R else gval(g)
        if v: t.append((v, g, R))
    t.sort(reverse=True)
    return t

if __name__ == '__main__':
    print('== Tool 1, thirteen elements, all signings bad at the level (sum is odd):')
    t = table5(13, outside=False)
    for v, gs, R in t[:8]: print('  ', v, gs, R)
    print('== Tool 1, eighteen elements, outside sum 0: number of structures with a number > 0:', end=' ')
    t = table5(18)
    print(len(t))
    for v, gs, R in t:
        if v > 100: print('  ', v, gs, R)
    print('   above 256:', [(v, gs, R) for v, gs, R in t if v > 256])
    print('   in (168,256]:', len([1 for v, gs, R in t if 168 < v <= 256]), [(v, gs, R) for v, gs, R in t if 168 < v <= 256])
    print('   largest at most 168:', max(v for v, gs, R in t if v <= 168))
    # the three properties of (d)
    for v, gs, R in t:
        if 168 < v <= 256:
            p1 = len(gs) <= 2 and R <= 4
            p2 = all(g[0]+g[1] <= 12 for g in gs)
            p3 = any(min(g) == 1 for g in gs) or (len(gs) == 1 and all(r % 2 == 0 and r <= 8 for r in gs[0]))
            assert p1 and p2 and p3, (v, gs, R)
    print('   the three properties of (d) hold for each of them (asserted)')
    # Tool 2, D = all e prime to 3
    nA = {2: 0, 3: 3, 4: 1, 5: 10, 6: 4, 7: 35, 8: 13}
    oA = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8}
    for q in (17, 13, 11):
        t = tool2_table(q, 18, nA, oA)
        print('== Tool 2, q =', q, 'D = all prime to 3:', t)
    n5 = {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127, 10: 35, 11: 466, 12: 126}
    o5 = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70}
    t = tool2_table(7, 18, n5, o5)
    print('== Tool 2, q = 7, D = powers of 5: first twelve:', t[:12], 'number of structures with a number > 0:', len(t))
    n7 = {2: 0, 3: 3, 4: 0, 5: 10, 6: 1, 7: 35, 8: 3}
    o7 = {1: 0, 2: 2, 3: 0, 4: 6, 5: 0, 6: 20, 7: 2}
    for q in (11, 13):
        t = tool2_table(q, 18, n7, o7)
        print('== Tool 2, q =', q, 'D = powers of 7 (for (a)):', t)
