r"""R1064, the row (12,4,4): the weights of N_5 of the sixteen elements A = X u Y for the three structures with one full
group, by brute force over the signings with five equal sums 2u and all vectors of the four elements of Y; and the sums."""
import itertools
from math import comb
def w4(tau): return comb(4, (4 + tau) // 2)
res = {}
for sizes in ((4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)):
    best = (0, None); n5 = 0
    per = {u: [[t for t in itertools.product((1, -1), repeat=r) if sum(t) == 2 * u] for r in sizes] for u in (1, -1)}
    n5 = sum(len(list(itertools.product(*per[u]))) for u in (1, -1))
    for k in itertools.product(*[range(min(r, 4) + 1) for r in sizes]):
        if sum(k) != 4: continue
        tot = 0
        for u in (1, -1):
            for sg in itertools.product(*per[u]):
                tau = -sum(sum(c[:kk]) for c, kk in zip(sg, k)); tot += w4(tau)
        if tot > best[0]: best = (tot, k)
    res[sizes] = (n5, best)
    print('one full group %s: |N_5| = %d; the largest weight is %d, with the vector %s of Y' % (sizes, n5, best[0], best[1]))
assert res[(4, 4, 4, 2, 2)][0] == 128 and res[(6, 4, 2, 2, 2)][0] == 120 and res[(8, 2, 2, 2, 2)][0] == 112
wmax = max(v[1][0] for v in res.values())
W = max(118 * 6, wmax + 48, 70 * 6 + 48)
E = sum(comb(12, (12 + s) // 2) * comb(4, (4 + s) // 2) ** 2 for s in (-4, -2, 2, 4))
h4 = res[(4, 4, 4, 2, 2)][1][0] + 48
tot = E + 36 * 146 + max(W + 2076, h4 + 2178)
print('W(A) <= max(118*6, %d + 48, 70*6 + 48) = %d; under (4,4,4,4,4): %d; |E| = %d; the row: %d + %d + %d = %d; with 184756: %d; to spare: %d' % (wmax, W, h4, E, E, 36 * 146, max(W + 2076, h4 + 2178), tot, tot + 184756, 34434 - tot))
assert E == 26334 and tot <= 34434
