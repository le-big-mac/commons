"""agent3, 29 November 2026.  For a multiset on Z_n: the bad signings outside "sum 0", sorted by the least divisor d > 1
at which each is bad, and by the sum of its signs.  Exact (the method of count14.py)."""
import sys, numpy as np
from collections import Counter
import eng
from count14 import signs, red
def run(B, n):
    r = len(B); A = signs(r); s = A.sum(axis=1); first = np.zeros(A.shape[0], dtype=np.int64)
    for d in eng.divisors(n):
        M = np.zeros((r, d), dtype=np.float64)
        for i, b in enumerate(B): M[i, b % d] += 1
        bad = ~np.any((A @ (M @ red(d))) != 0, axis=1)
        first[(first == 0) & bad] = d
    tot = 2 * int((first > 0).sum()); zero = 2 * int((first == 1).sum())
    byd = Counter((2 * first[first > 1]).tolist()); bys = Counter(np.abs(s[first > 1]).astype(int).tolist())
    print('%s on Z_%d: %d bad signings of %d; %d with sum 0; beyond them %d' % (B, n, tot, 2 ** r, zero, tot - zero))
    print('   by the least divisor at which bad: ' + ', '.join('%d: %d' % (d // 2, 2 * c) for d, c in sorted(byd.items())))
    print('   by the absolute sum of the signs: ' + ', '.join('%d: %d' % (v, 2 * c) for v, c in sorted(bys.items())))
    print('   classes modulo 3:', sorted(Counter(b % 3 for b in B).values(), reverse=True), ' modulo 9:', sorted(Counter(b % 9 for b in B).values(), reverse=True), ' modulo 5:', sorted(Counter(b % 5 for b in B).values(), reverse=True))
run([5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38], 45)
run([9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 87, 108, 110, 110], 135)
run([15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 128, 128, 133, 133], 135)
run([15, 15, 53, 53, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 133, 133], 135)
