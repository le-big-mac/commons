# Referee: the number of signings of twenty-four elements outside "sum 0" that are bad at 7^l (l the first live level), by the structure
# of level l (Tool 1: every full group has seven equal sums, every occupied subclass outside the full groups has sum 0).
# Purpose: "every structure other than one full group with one of seven lists has at most 1024" (N24, Proposition A24', last sentence).
from math import comb
from functools import lru_cache
def Zr(r): return comb(r, r // 2)
@lru_cache(maxsize=None)
def ZR(R):
    # largest product of Z over the ways to split R elements into subclasses of even size
    if R == 0: return 1
    return max(Zr(p) * ZR(R - p) for p in range(2, R + 1, 2))
def parts(total, k, mx=None, parity=None):
    # partitions of total into exactly k parts >= 1 (non-increasing), all of the given parity if parity is not None
    if mx is None: mx = total
    if k == 0:
        if total == 0: yield ()
        return
    for p in range(min(mx, total - (k - 1)), 0, -1):
        if parity is not None and p % 2 != parity: continue
        for rest in parts(total - p, k - 1, p, parity): yield (p,) + rest
def cnt(sizes, s):
    v = 1
    for r in sizes:
        if (r + s) % 2 or abs(s) > r: return 0
        v *= comb(r, (r + s) // 2)
    return v
rows = []
for R in range(0, 12, 2):
    for sz in parts(24 - R, 7, parity=0):
        c = sum(cnt(sz, s) for s in range(-24, 25) if s != 0)
        rows.append((c * ZR(R), 'one full group %s, %d others' % (sz, R)))
for R in range(0, 12, 2):
    tot = 24 - R
    for n1 in range(7, tot - 6):
        n2 = tot - n1
        if n1 < n2: continue
        for s1 in parts(n1, 7, parity=1):
            for s2 in parts(n2, 7, parity=1):
                c = sum(cnt(s1, a) * cnt(s2, b) for a in range(-23, 24, 2) for b in range(-23, 24, 2) if a + b != 0)
                if c: rows.append((c * ZR(R), 'two full groups %s, %s, %d others' % (s1, s2, R)))
rows.sort(reverse=True)
for r in rows[:14]: print(r)
print('structures with a positive number:', sum(1 for r in rows if r[0] > 0))
