"""agent3, 29 November 2026.  The step "spread by three and add two pairs" once more: from a multiset A on Z_135 to
B = 3A u {x, x, y, y} on Z_405, x = 1 and y = 2 modulo 3, for placements with x and y in one class modulo 5 (and a few
with two classes, for comparison) and a few classes modulo 81.  Counts are exact (the method of count14.py, with the
signings taken in pieces).  usage: grow2.py NAME   (NAME: eighteen | twenty)"""
import sys, time
import numpy as np
import eng
from count14 import red
def count_big(B, n, piece=1 << 15):
    r = len(B); mats = []
    for d in eng.divisors(n):
        M = np.zeros((r, d), dtype=np.float64)
        for i, b in enumerate(B): M[i, b % d] += 1
        mats.append(M @ red(d))
    tot = 0; sh = np.arange(r - 1)[None, :]
    for s in range(0, 1 << (r - 1), piece):
        idx = np.arange(s, min(s + piece, 1 << (r - 1)), dtype=np.int64)
        A = np.ones((len(idx), r), dtype=np.float64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> sh) & 1)
        bad = np.zeros(len(idx), dtype=bool)
        for M in mats: bad |= ~np.any((A @ M) != 0, axis=1)
        tot += int(bad.sum())
    return 2 * tot
BASES = {'eighteen': [[9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 87, 108, 110, 110], [6, 27, 45, 54, 60, 63, 66, 93, 99, 117, 128, 128, 133, 133]],
         'twenty': [[15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 128, 128, 133, 133], [15, 15, 53, 53, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 133, 133]]}
PICTURE = {'eighteen': (57554, 262144), 'twenty': (218838, 1048576)}
name = sys.argv[1]; n = 135; N = 405; t0 = time.time()
assert count_big([5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38], 45) == 1078 and count_big([9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 87, 108, 110, 110], 135) == 4038
X81 = [1, 4, 7, 28] if name == 'eighteen' else [1, 4]; Y81 = [2, 5, 8, 29] if name == 'eighteen' else [2, 5]
def crt(a81, a5): return next(x for x in range(N) if x % 81 == a81 and x % 5 == a5)
res = []
for bi, A in enumerate(BASES[name]):
    base = count_big(A, n); print('%s, base %d: A = %s on Z_135 has %d bad signings of %d' % (name, bi, A, base, 2 ** len(A)), flush=True)
    pl = [(crt(a, c), crt(b, c)) for c in range(5) for a in X81 for b in Y81] + [(crt(1, 0), crt(2, 1)), (crt(1, 1), crt(2, 3)), (crt(4, 2), crt(5, 4))]
    for x, y in pl:
        B = sorted([3 * a % N for a in A] + [x, x, y, y]); c = count_big(B, N); res.append((c, bi, x, y, B))
    print('   base %d: %d placements, %.0f s, best so far %d' % (bi, len(pl), time.time() - t0, max(r[0] for r in res)), flush=True)
res.sort(reverse=True); m = len(BASES[name][0]) + 4; best = res[0][0]; pc, pt = PICTURE[name]
from collections import Counter
print('%s: best count %d of %d (the picture has %d of %d): %s' % (name, best, 2 ** m, pc, pt, 'MORE' if best > pc else 'NOT MORE'))
print('   counts met, largest first:', sorted(Counter(r[0] for r in res).items(), reverse=True)[:8])
for r in res[:4]: print('   %d: base %d, x = %d, y = %d (mod 5: %d, %d; mod 81: %d, %d): %s' % (r[0], r[1], r[2], r[3], r[2] % 5, r[3] % 5, r[2] % 81, r[3] % 81, r[4]))
