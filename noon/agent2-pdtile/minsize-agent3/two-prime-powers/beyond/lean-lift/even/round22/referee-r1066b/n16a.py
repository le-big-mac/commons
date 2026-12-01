# Referee: Lemma N16 (a) recomputed: for sixteen elements, the signings outside sum 0 that are bad at 5^i for one level i are, by (F1)
# with x = 1, those with five equal subclass sums in every group at level i (a group with fewer than five subclasses: sums 0).
# Over ALL lists of groups of sixteen elements: the number of such signings with total sum not 0.
from math import comb
from collections import defaultdict
def p(k, s):
    if abs(s) > k or (k + s) % 2: return 0
    return comb(k, (k + s) // 2)
def parts(n, k, mx=None):
    if mx is None: mx = n
    if n == 0: yield (); return
    if k == 0: return
    for a in range(min(n, mx), 0, -1):
        for r in parts(n - a, k - 1, a): yield (a,) + r
def gdist(shape):
    # distribution of the total sum of the group over its signings with equal subclass sums
    d = {}
    if len(shape) < 5:
        c = 1
        for a in shape: c *= p(a, 0)
        if c: d[0] = c
        return d
    for s in range(-shape[0], shape[0] + 1):
        c = 1
        for a in shape: c *= p(a, s)
        if c: d[5 * s] = d.get(5 * s, 0) + c
    return d
SH = {g: [(sh, gdist(sh)) for sh in parts(g, 5) if gdist(sh)] for g in range(1, 17)}
res = []
def rec(m, mxg, lastidx, groups, dist):
    if m == 0:
        cnt = sum(c for s, c in dist.items() if s != 0)
        if cnt: res.append((cnt, tuple(groups)))
        return
    for g in range(min(m, mxg), 0, -1):
        for idx, (sh, gd) in enumerate(SH[g]):
            if g == mxg and idx < lastidx: continue      # non-increasing order of (size, index): each list once
            nd = defaultdict(int)
            for s1, c1 in dist.items():
                for s2, c2 in gd.items(): nd[s1 + s2] += c1 * c2
            rec(m - g, g, idx if g == mxg or True else 0, groups + [sh], nd)
def rec2(m, prev, groups, dist):
    # prev = (g, idx) of the previous group; next group must be <= prev in (g, -idx) order
    if m == 0:
        cnt = sum(c for s, c in dist.items() if s != 0)
        if cnt: res.append((cnt, tuple(groups)))
        return
    for g in range(min(m, prev[0]), 0, -1):
        for idx, (sh, gd) in enumerate(SH[g]):
            if g == prev[0] and idx < prev[1]: continue
            nd = defaultdict(int)
            for s1, c1 in dist.items():
                for s2, c2 in gd.items(): nd[s1 + s2] += c1 * c2
            rec2(m - g, (g, idx), groups + [sh], nd)
rec2(16, (16, 0), [], {0: 1})
# file by (full groups; R): the structure of Lemma N16 (a)
by = defaultdict(int)
for cnt, groups in res:
    full = tuple(sorted((g for g in groups if len(g) == 5), reverse=True))
    R = sum(sum(g) for g in groups if len(g) < 5)
    by[(full, R)] = max(by[(full, R)], cnt)
rows = sorted(by.items(), key=lambda kv: -kv[1])
print("lists of groups of sixteen elements with a signing outside sum 0 bad at the level:", len(res), "; structures (full groups; R):", len(rows))
for (full, R), cnt in rows: print("  full groups", full, " R =", R, ": at most", cnt)
big = [(k, c) for k, c in rows if c > 70]
print("more than 70:", big)
assert sorted(big) == sorted([((((4,4,4,2,2),), 0), 128), ((((6,4,2,2,2),), 0), 120), ((((8,2,2,2,2),), 0), 112)])
N16a = {(((4,4,4,2,2),),0):128, (((6,4,2,2,2),),0):120, (((8,2,2,2,2),),0):112, (((4,4,2,2,2),),2):64, (((6,2,2,2,2),),2):60, (((4,2,2,2,2),),4):48, (((2,2,2,2,2),),6):40,
        (((7,1,1,1,1),(1,1,1,1,1)),0):70, (((5,3,1,1,1),(1,1,1,1,1)),0):60, (((5,1,1,1,1),(3,1,1,1,1)),0):60, (((3,3,3,1,1),(1,1,1,1,1)),0):54, (((3,3,1,1,1),(3,1,1,1,1)),0):54,
        (((5,1,1,1,1),(1,1,1,1,1)),2):40, (((1,1,1,1,1),(1,1,1,1,1)),6):40, (((3,3,1,1,1),(1,1,1,1,1)),2):36, (((3,1,1,1,1),(3,1,1,1,1)),2):36, (((3,1,1,1,1),(1,1,1,1,1)),4):36}
mine = {k: c for k, c in rows}
diff = [(k, mine.get(k), N16a.get(k)) for k in set(mine) | set(N16a) if mine.get(k) != N16a.get(k)]
print("against the seventeen structures and numbers of Lemma N16 (a): differences:", diff)
print("ASSERTED: more than 70 only for one full group (4,4,4,2,2), (6,4,2,2,2), (8,2,2,2,2) that is all of the sixteen (128, 120, 112)")
