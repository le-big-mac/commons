"""The sentence of N24's Proposition A24' that R20b takes ("Every other structure of level l has |A_7(B)| <= 1024"),
recounted from the definition.  By N24's (A7), A_7(B) is the set of the signings outside F_0(B) that are bad at 7^l
(l the first live level of 7), but for one structure (64 signings).  By (F1) with x = 1 a signing is bad at 7^l exactly
if every group at level l (a class modulo 7^(l-1)) has seven equal sums on its seven subclasses (the empty ones
included).  A structure of level l: the multiset of the groups with their seven sizes; level l is live: at least one
group is full.  For the groups that are not full every class has sum 0; for r elements in such groups the largest
number of such signings is C(r; 0) (all in one class).  So the largest number of signings outside F_0 bad at 7^l, for
given full groups g_1, ..., g_k with 24 - r elements, is  C(r; 0) * #{(w_1..w_k): sum w_j != 0} prod f_j(w_j),
f_j(w) = prod_q C(s_q; w).  All sets of one, two or three full groups are enumerated (a full group has seven elements
or more)."""
from math import comb
from itertools import combinations_with_replacement


def Cw(r, w):
    if (r + w) % 2 or abs(w) > r:
        return 0
    return comb(r, (r + w) // 2)


def parts7(k, mx=None, n=7):
    """partitions of k into exactly n positive parts, non-increasing"""
    if n == 0:
        if k == 0:
            yield ()
        return
    if mx is None:
        mx = k
    for a in range(min(mx, k - (n - 1)), 0, -1):
        for rest in parts7(k - a, a, n - 1):
            yield (a,) + rest


groups = [p for k in range(7, 25) for p in parts7(k)]
f = {}
for g in groups:
    d = {}
    for w in range(-max(g), max(g) + 1):
        v = 1
        for s in g:
            v *= Cw(s, w)
        if v:
            d[w] = v
    f[g] = d
print('full groups of at most 24 elements:', len(groups), '; with a signing of seven equal sums:', sum(1 for g in groups if f[g]))
res = []
for k in (1, 2, 3):
    for gs in combinations_with_replacement([g for g in groups if f[g]], k):
        tot = sum(sum(g) for g in gs)
        if tot > 24:
            continue
        r = 24 - tot
        if r % 2:
            continue
        # distribution of the sum of the w_j
        dist = {0: 1}
        for g in gs:
            nd = {}
            for a, va in dist.items():
                for w, vw in f[g].items():
                    nd[a + w] = nd.get(a + w, 0) + va * vw
            dist = nd
        cnt = sum(v for a, v in dist.items() if a != 0) * Cw(r, 0)
        if cnt:
            res.append((cnt, gs, r))
res.sort(reverse=True)
SEVEN = [(4, 4, 4, 4, 4, 2, 2), (6, 4, 4, 4, 2, 2, 2), (6, 6, 4, 2, 2, 2, 2), (8, 4, 4, 2, 2, 2, 2), (8, 6, 2, 2, 2, 2, 2), (10, 4, 2, 2, 2, 2, 2), (12, 2, 2, 2, 2, 2, 2)]
print('the largest numbers of signings outside F_0 bad at 7^l, by structure (full groups; elements outside full groups):')
for cnt, gs, r in res[:14]:
    print('   %5d  %s  rest %d' % (cnt, gs, r))
named = {gs[0]: cnt for cnt, gs, r in res if len(gs) == 1 and r == 0 and gs[0] in SEVEN}
print('the seven lists:', [(g, named.get(g)) for g in SEVEN])
assert [named[g] for g in SEVEN] == [2048, 1920, 1800, 1792, 1680, 1680, 1584]
others = [(cnt, gs, r) for cnt, gs, r in res if not (len(gs) == 1 and r == 0 and gs[0] in SEVEN)]
print('every other structure: at most %d, for %s with rest %d' % others[0])
assert others[0][0] == 1024
print('ASSERTED: 2048, 1920, 1800, 1792, 1680, 1680, 1584 for the seven lists, and at most 1024 for every other structure; 1024 + 252 + 76 + 6 + 2 =', 1024 + 252 + 76 + 6 + 2)
