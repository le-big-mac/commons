# Referee's recomputation of the numbers a(k_X, k_X') of Statement U (iv) of R888, by brute force over all 65536 signings.
import itertools, sys, time
import numpy as np
from math import comb

t0 = time.time()
LISTS = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)]

def p(k, s):
    if (k + s) % 2 or abs(s) > k:
        return 0
    return comb(k, (k + s) // 2)

# all sign patterns of 16 elements
idx = np.arange(65536, dtype=np.int64)
SG = (1 - 2 * ((idx[:, None] >> np.arange(16)) & 1)).astype(np.int8)     # element e has bit e ; first eight = X

def brute(kX, kXp):
    # elements 0..7 = X laid in classes by kX ; 8..15 = X' by kXp
    cls = []
    for c in range(5):
        cls += [c] * kX[c]
    for c in range(5):
        cls += [c] * kXp[c]
    assert len(cls) == 16
    ind = np.zeros((16, 5), dtype=np.int8)
    for e, c in enumerate(cls):
        ind[e, c] = 1
    cs = SG.astype(np.int16) @ ind.astype(np.int16)
    eq = (cs == cs[:, :1]).all(axis=1) & (cs[:, 0] != 0)
    n5 = int(eq.sum())
    sums = set(int(x) for x in np.unique(cs[eq, 0]))
    parts = idx[eq] & 255
    cnt = np.bincount(parts, minlength=256)
    return n5, sums, int(cnt.max())

def formula(kX, kXp):
    best = 0
    ranges = [range(-kX[c], kX[c] + 1, 2) for c in range(5)]
    for sig in itertools.product(*ranges):
        v = 0
        for u in (1, -1):
            pr = 1
            for c in range(5):
                pr *= p(kXp[c], 2 * u - sig[c])
            v += pr
        best = max(best, v)
    return best

pairs = 0; n365 = 0; above = {}; by_list_max = {}
exc = 0
for L in LISTS:
    orders = sorted(set(itertools.permutations(L)))
    first = True
    for order in orders:
        for kX in itertools.product(*[range(order[c] + 1) for c in range(5)]):
            if sum(kX) != 8:
                continue
            kXp = tuple(order[c] - kX[c] for c in range(5))
            pairs += 1
            if first:
                n365 += 1
            n5, sums, ab = brute(kX, kXp)
            af = formula(kX, kXp)
            assert ab == af, (kX, kXp, ab, af)
            assert n5 == {LISTS[0]: 128, LISTS[1]: 120, LISTS[2]: 112}[L] and sums == {2, -2}
            by_list_max[L] = max(by_list_max.get(L, 0), ab)
            if ab > 30:
                c8 = order.index(8) if 8 in order else None
                kind = None
                if L == (8, 2, 2, 2, 2) and kXp[c8] == 8:
                    kind = 'Xp the class of eight'
                    assert ab == 56
                    # then a(kXp, kX) = 1
                    nb, _, ab2 = brute(kXp, kX)
                    assert ab2 == 1
                elif L == (8, 2, 2, 2, 2) and kXp[c8] == 7 and kX[c8] == 1:
                    kind = 'seven of Xp and one of X in the class of eight'
                    assert ab == 35
                assert kind is not None, ('an exception that the text does not name', L, kX, kXp, ab)
                above[(L, kind, ab)] = above.get((L, kind, ab), 0) + 1
                exc += 1
        first = False
print('orders of the three lists:', [len(set(itertools.permutations(L))) for L in LISTS])
print('pairs (k_X, k_X\') with a large sum, ordered classes:', pairs, '; with one order for each list:', n365)
print('largest a by list:', by_list_max)
print('values of a above 30 (list, kind, a): how many pairs:', above)
assert pairs == 4495 and n365 == 365
print(f'ck_a: every a recounted over all 65536 signings and equal to the formula; a <= 30 outside the two named cases: asserted   [{time.time()-t0:.0f} s]')
