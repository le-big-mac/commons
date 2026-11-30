# place5.py -- the ten pairs of the brief's multiset keep their residues modulo 81 and modulo 7; they are placed in ALL ways
# into five classes modulo 5, two pairs each (945 placements up to the names of the classes); the count outside sum 0 by
# the test counter hc.py; every placement at 34434 or above is counted again exactly (rc20.py).  Then the same with the
# residues modulo 5 kept and ALL 3150 placements into classes of sizes (4,4,4,2,2,2,2) modulo 7.
import random, time
from collections import Counter
import rc20 as rc, hc, famtest
REC = [36, 36, 60, 60, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598, 59, 59, 94, 94]
pairs = [REC[2 * t] for t in range(10)]          # 8 pairs of C, then P (59), P' (94)
n = 2835
cnt = hc.Hc(n, random.Random(3))
t0 = time.time()
def matchings(items):
    if not items:
        yield []
        return
    a = items[0]
    for k in range(1, len(items)):
        rest = items[1:k] + items[k + 1:]
        for m in matchings(rest):
            yield [(a, items[k])] + m
dist = Counter(); top = []
for m in matchings(list(range(10))):
    r5 = [0] * 10
    for ci, (a, b) in enumerate(m):
        r5[a] = ci; r5[b] = ci
    B = []
    for t in range(10):
        x = famtest.crt([pairs[t] % 81, r5[t], pairs[t] % 7], [81, 5, 7])
        B += [x, x]
    c = cnt.count(B)
    fill = (8, 9) in m
    dist[(c, fill)] += 1
    if c >= 34434:
        ex = rc.count_all(B, n)[0] - 184756
        top.append((c, ex, fill))
print("945 placements modulo 5 (7 as in the record): %d counted, %.0f s" % (sum(dist.values()), time.time() - t0))
print("  largest test counts (value, P and P' fill a class of 5): number of placements:", sorted(dist.items(), reverse=True)[:8])
print("  placements with P and P' in one class:", sum(v for (c, f), v in dist.items() if f), "; largest count when they are NOT in one class:", max(c for (c, f) in dist if not f))
print("  at 34434 or above (test, exact, fill):", Counter(top))
# modulo 7: classes of sizes (4,4,4,2,2,2,2) = pairs (2,2,2,1,1,1,1)
t0 = time.time()
from itertools import combinations
dist7 = Counter(); top7 = []
idx = list(range(10))
seen = set()
def place7():
    for a in combinations(idx, 2):
        r1 = [t for t in idx if t not in a]
        for b in combinations(r1, 2):
            if b < a: continue
            r2 = [t for t in r1 if t not in b]
            for c in combinations(r2, 2):
                if c < b: continue
                r3 = [t for t in r2 if t not in c]
                yield [a, b, c] + [(t,) for t in r3]
for cl in place7():
    r7 = [0] * 10
    for ci, grp in enumerate(cl):
        for t in grp: r7[t] = ci
    B = []
    for t in range(10):
        x = famtest.crt([pairs[t] % 81, pairs[t] % 5, r7[t]], [81, 5, 7])
        B += [x, x]
    c = cnt.count(B)
    in4 = (r7[8] < 3, r7[9] < 3, 'P and P-prime in ONE class of 7' if r7[8] == r7[9] else 'in two classes of 7')
    dist7[(c, in4)] += 1
    if c >= 34434:
        top7.append((c, rc.count_all(B, n)[0] - 184756, in4))
print("placements modulo 7 with sizes (4,4,4,2,2,2,2) (5 as in the record): %d counted, %.0f s" % (sum(dist7.values()), time.time() - t0))
print("  (test count, (P in a class of four, P' in a class of four)): number:", sorted(dist7.items(), reverse=True)[:8])
print("  at 34434 or above (test, exact, in a class of four):", Counter(top7))
