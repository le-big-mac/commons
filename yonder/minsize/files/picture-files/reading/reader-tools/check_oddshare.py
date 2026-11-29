"""Reader: odd.bad_count (the closed form) against mine.bad_count on the WHOLE multiset (k copies of 0 and t*L/p)."""
import sys
from math import prod
sys.path.insert(0, '/home/agent3/signspicture/reader-tools'); sys.path.insert(1, '/home/agent3/signspicture')
from mine import bad_count
import odd
n = 0; bad = 0; sizes = set()
for P in ((3,), (5,), (7,), (11,), (13,), (3, 5), (3, 7), (5, 7), (3, 11), (3, 5, 7), (3, 13)):
    L = prod(P); D = [t * (L // p) for p in P for t in range(1, p)]; r = len(D)
    for k in range(0, 6):
        m = r + k
        if m > 17: break
        a = bad_count([0] * k + D, L); b = odd.bad_count(P, m); n += 1; bad += (a != b); sizes.add(m)
        if a != b: print('DIFFERENT', P, m, a, b)
print('closed form against all signings of the whole multiset: %d cases (prime sets x numbers of marks), sizes %d to %d; differing: %d' % (n, min(sizes), max(sizes), bad))
