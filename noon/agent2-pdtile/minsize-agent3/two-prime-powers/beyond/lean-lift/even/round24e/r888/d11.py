"""Role R888.  The multiset D0 of walk24.py (Z_14175: 3190822) with a level of 11: twelve pairs, (4,2^10) modulo 11
(two pairs in one class, the ten others alone).  All 66 choices of the two pairs, fast counts (shapes/fastmulti2), the
distribution of the counts, and the EXACT recount of the best (twenty-four/exactmulti) and its pieces (pieces888.analyse)."""
import sys, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/shapes'); sys.path.insert(0, '/home/agent3/lean/lift-check/even/twenty-four')
import fastmulti2, exactmulti
from walk24 import D0, crt, exact
from pieces888 import analyse
n = 81 * 25 * 7 * 11; C = fastmulti2.Counter(n); hist = {}; best = (-1, None)
for a, b in itertools.combinations(range(12), 2):
    r11 = {}; nxt = 1
    for q in range(12):
        if q in (a, b): r11[q] = 0
        else: r11[q] = nxt; nxt += 1
    B = []
    for q, r in enumerate(D0): B += [crt(r + (r11[q],), (81, 25, 7, 11))] * 2
    v = C.count(B); hist[v] = hist.get(v, 0) + 1
    if v > best[0]: best = (v, B, (a, b))
print('D0 with (4,2^10) at 11 on Z_%d: the 66 choices of the two pairs that share a class, fast counts (value, how often):' % n, sorted(hist.items(), reverse=True))
v, B, ab = best; tot, first = exact(B, n)
print('best: the pairs', ab, 'of D0 share the class; fast count', v, ', EXACT', tot, '; least divisors', sorted(first.items()))
print('D11 ' + ','.join(str(x) for x in sorted(B)))
assert tot == v
analyse(n, B, 'D0 with 11 (the best choice)')
B14 = []
for r in D0: B14 += [crt(r, (81, 25, 7))] * 2
analyse(81 * 25 * 7, B14, 'D0 on Z_14175')
