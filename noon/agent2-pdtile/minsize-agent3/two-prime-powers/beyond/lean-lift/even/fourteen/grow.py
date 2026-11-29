"""agent3, 29 November 2026.  The step "spread by three and add two pairs": from a multiset A of m elements on Z_n to
B = 3A u {x, x, y, y} on Z_(3n), x = 1 and y = 2 modulo 3, for every x and y (n values each).  Prints the best
placements with their counts (exact, count14.count).  usage: grow.py NAME   (NAME: fourteen | sixteen)"""
import sys, time
from count14 import count
A10 = [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]                       # the worst ten elements, on Z_45 (section 30)
A12 = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]               # the worst twelve, on Z_45 (section 31)
name = sys.argv[1]
A, n = {'fourteen': (A10, 45), 'sixteen': (A12, 45)}[name]
base = count(A, n); print('%s: A = %s on Z_%d has %d bad signings of %d' % (name, A, n, base, 2 ** len(A)), flush=True)
N = 3 * n; t0 = time.time(); res = []
for x in range(1, N, 3):
    for y in range(2, N, 3):
        B = sorted([3 * a % N for a in A] + [x, x, y, y]); res.append((count(B, N), x, y, B))
    if (x // 3) % 9 == 0: print('   x = %d done, %.0f s, best so far %d' % (x, time.time() - t0, max(r[0] for r in res)), flush=True)
res.sort(reverse=True)
best = res[0][0]; m = len(A) + 4
print('%s: placements tried: %d; best count %d of %d; placements with the best count: %d' % (name, len(res), best, 2 ** m, sum(1 for r in res if r[0] == best)))
from collections import Counter
c = Counter(r[0] for r in res); print('   counts met, largest first:', sorted(c.items(), reverse=True)[:8])
for r in res[:6]: print('   %d: x = %d, y = %d (x mod 5 = %d, y mod 5 = %d, x mod 9 = %d, y mod 9 = %d): %s' % (r[0], r[1], r[2], r[1] % 5, r[2] % 5, r[1] % 9, r[2] % 9, r[3]))
