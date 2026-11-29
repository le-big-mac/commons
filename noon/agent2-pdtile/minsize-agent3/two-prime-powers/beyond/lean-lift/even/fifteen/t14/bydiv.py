"""T14.  For a multiset on Z_n: bad signings outside "sum 0" by the least divisor at which each is bad and by the sum of
signs; also by each divisor (not only the least).  Exact (count14's method).  Copied in method from fourteen/bydivisor.py."""
import sys, numpy as np
from collections import Counter
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fourteen')
import eng
from count14 import signs, red, count
def run(B, n):
    r = len(B); A = signs(r); s = A.sum(axis=1); first = np.zeros(A.shape[0], dtype=np.int64); per = {}
    for d in eng.divisors(n):
        M = np.zeros((r, d), dtype=np.float64)
        for i, b in enumerate(B): M[i, b % d] += 1
        bad = ~np.any((A @ (M @ red(d))) != 0, axis=1)
        per[d] = 2 * int((bad & (s != 0)).sum())
        first[(first == 0) & bad] = d
    tot = 2 * int((first > 0).sum()); zero = 2 * int((first == 1).sum())
    byd = Counter((2 * first[first > 1]).tolist()); bys = Counter(np.abs(s[first > 1]).astype(int).tolist())
    print('%s on Z_%d: %d bad signings of %d; %d with sum 0; beyond them %d; count14.count gives %d' % (sorted(B), n, tot, 2 ** r, zero, tot - zero, count(B, n)))
    print('   by the least divisor at which bad: ' + ', '.join('%d: %d' % (d // 2, 2 * c) for d, c in sorted(byd.items())))
    print('   bad at d and outside sum 0, each d: ' + ', '.join('%d: %d' % (d, c) for d, c in sorted(per.items()) if c))
    print('   by the absolute sum of the signs: ' + ', '.join('%d: %d' % (v, 2 * c) for v, c in sorted(bys.items())))
    for p, name in ((3, 'modulo 3'), (9, 'modulo 9'), (27, 'modulo 27'), (5, 'modulo 5'), (25, 'modulo 25'), (7, 'modulo 7')):
        if n % p == 0: print('   classes %s: %s' % (name, sorted(Counter(b % p for b in B).values(), reverse=True)), end='')
    print()
if __name__ == '__main__':
    n = int(sys.argv[1]); B = [int(x) for x in sys.argv[2:]]
    run(B, n)
