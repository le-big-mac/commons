# The named multisets, by the referee's own counter rf.py: the brief's record and R16a's B_X and A_X.
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r16a2')
import numpy as np
import rf

rng = np.random.default_rng(7)

def order(B, n):
    j0, cl = rf.split3(B, n)
    assert [len(c) for c in cl] == [16, 2, 2], [len(c) for c in cl]
    return [B[i] for c in cl for i in c]

which = sys.argv[1]
t = time.time()
if which == 'rec':
    n = 2835
    B = [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]
    Bo = order(B, n)
    r = rf.analyse20(Bo, n, rng)
    print('record on Z_2835, ordered', Bo); print(r)
    # by least divisor
    bad = rf.badsets(Bo, n, rng)
    N = 1 << 20; K = np.arange(N); F0 = (20 - 2 * rf.popc(K)) == 0
    seen = F0.copy(); least = {1: int(F0.sum())}
    for d in sorted(bad):
        new = bad[d] & ~seen; least[d] = int(new.sum()); seen |= bad[d]
    print('by least divisor', {d: c for d, c in least.items() if c}, 'all bad', int(seen.sum()))
if which == 'bx':
    n = 15015
    B = [13860, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 10725, 6435, 9867, 11583, 13299, 11935, 13156, 12155, 7931]
    Bo = order(B, n)
    print('B_X ordered', Bo)
    r = rf.analyse20(Bo, n, rng)
    print(r)
    # which members of N'(A) are not met by S, and the divisors
    n0 = 5005
    rA = rf.analyseA(Bo[:18], n0, rng)
    print("N'(A):", rA['n'], 'Exc:', len(rA['exc']), 'D of Exc:', sorted(set(tuple(rA['D'][k]) for k in rA['exc'])))
    from collections import Counter
    print('D over N\'(A):', Counter(tuple(v) for v in rA['D'].values()))
if which == 'ax':
    n = 5005
    A = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289]
    rA = rf.analyseA(A, n, rng)
    from collections import Counter
    print("A_X: |N'| =", rA['n'], '|Exc| =', len(rA['exc']))
    print('D over N\'(A_X):', Counter(tuple(v) for v in rA['D'].values()))
    k = sum(1 << i for i in range(12, 18))
    print('signing + on the first twelve, - on the last six: bad exactly at', rA['D'].get(k))
    print('eighteen equal signs: bad exactly at', rA['D'].get(0))
print('seconds', round(time.time() - t, 1))
