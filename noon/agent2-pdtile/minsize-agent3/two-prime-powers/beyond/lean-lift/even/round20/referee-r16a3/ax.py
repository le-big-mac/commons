# ax.py -- the multiset A_X of Lemma U18 (IV) and R16b's hypothesis (HU), by the referee's counter.
import numpy as np
import rc20 as rc
AX = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289]
n = 5005
bs = rc.badsets(AX, n)
divs = rc.divisors(n)
s1 = sum(1 << t for t in range(12, 18))       # + on the first twelve, - on the last six
print("signing + on the first twelve, - on the last six (sum 6): bad exactly at", [d for d in divs if bs[d][s1]])
print("eighteen equal signs: bad exactly at", [d for d in divs if bs[d][0]])
F0 = rc.sigma(18, range(18)) == 0
N = np.zeros(1 << 18, dtype=bool)
for d in divs: N |= bs[d]
NP = N & ~F0
exc = 0
for s in np.nonzero(NP)[0]:
    D = [d for d in divs if d > 1 and bs[d][s]]
    if not any(all(e % g == 0 for e in D) for g in D): exc += 1
print("|N'(A_X)| =", int(NP.sum()), "; signings of N' with no least divisor:", exc)
