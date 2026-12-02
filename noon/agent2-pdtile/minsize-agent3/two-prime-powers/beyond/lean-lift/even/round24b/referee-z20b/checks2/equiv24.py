# equiv24.py -- checks copy of the second look.  Is referee z20b's multiset of twenty-four (w24.out) an affine image
# u*B + t (u a unit of Z_42525) of referee z20a's "alt" (b24.out)?  And the best of z20b's scan against z20a's "alt2"?
from math import gcd
from collections import Counter
n = 42525
mine = [5151, 16962, 16962, 17637, 17637, 22509, 22509, 27060, 28260, 28650, 30609, 30609, 31080, 31521, 35940, 36381, 37266, 38370, 38466, 40386, 9478, 9478, 4133, 4133]
alt = [153, 153, 7526, 7526, 7620, 7707, 10425, 11022, 11712, 12855, 14142, 20970, 21579, 21579, 23502, 24372, 26478, 26478, 27601, 27601, 34404, 34404, 39585, 42015]
alt2 = [153, 153, 7620, 7707, 10425, 11022, 11712, 12855, 13601, 13601, 14142, 20970, 21579, 21579, 23502, 24372, 26478, 26478, 27601, 27601, 34404, 34404, 39585, 42015]
C3 = mine[:20]
def images(A, Bt):
    cb = Counter(Bt); found = []
    a0 = A[0]
    for u in range(1, n):
        if gcd(u, n) != 1: continue
        for b in set(Bt):
            t = (b - u * a0) % n
            if Counter((u * a + t) % n for a in A) == cb:
                found.append((u, t))
    return found
f = images(mine, alt)
print("z20b's B (w24.out) is an affine image of z20a's alt:", bool(f), "; maps (u, t):", f[:4], "; number of maps:", len(f))
# the best of the scan: several rows of scan24-same.out with total 3205724; try each p, q listed there
best = [(42283, 4133), (41068, 2918), (39853, 1703), (34993, 39368), (33778, 38153), (32563, 36938), (31348, 35723), (26488, 30863), (25273, 29648), (24058, 28433), (22843, 27218), (17983, 22358)]
hits = []
for p, q in best:
    g = images(C3 + [p, p, q, q], alt2)
    if g: hits.append((p, q, g[0]))
print("rows of scan24-same.out (first twelve with 3205724) that are affine images of z20a's alt2:", len(hits), "of", len(best), "; first:", hits[:2])
