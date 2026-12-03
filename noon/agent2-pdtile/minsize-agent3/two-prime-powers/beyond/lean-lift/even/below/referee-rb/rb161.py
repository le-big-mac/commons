# second look, change 1: the rows whose pairs of classes all have at most 24 elements (own count)
from rblib import *
nums = Nums()
for lo in (2, 1):
    rows = []
    for m in range(3, 73):
        for s in splits(m):
            if len(s) != 3 or min(s) < lo or len({c % 2 for c in s}) != 1:
                continue
            if max(s[0] + s[1], s[0] + s[2], s[1] + s[2]) > 24:
                continue
            rows.append(s)
    small = []
    changed = []
    for s in rows:
        p = ptab(s, nums)
        t, u, delta = sprime_terms(s, p)
        a = sprime_bound(s, p, useD=False)
        b = sprime_bound(s, p, useD=True)
        if delta < min(t):
            small.append(s)
            if b == a:
                # a bound of (R4') is not above the one with delta
                r4p = min(t[0] + u[1] + u[2], t[1] + u[0] + u[2], t[2] + u[0] + u[1])
                assert r4p <= sum(u) + delta, s
        if b < a:
            changed.append((s, int(a), int(b)))
    ms = [sum(s) for s in rows]
    print("each class of at least %d: %d rows, of %d to %d elements; delta below every t in %d: %s; bound smaller in %d: %s"
          % (lo, len(rows), min(ms), max(ms), len(small), sorted(small, key=sum), len(changed), changed))
    le24 = [s for s in rows if sum(s) <= 24]
    print("   of them with at most 24 elements in all: %d (three even %d, three odd %d)" % (len(le24), sum(1 for s in le24 if s[0] % 2 == 0), sum(1 for s in le24 if s[0] % 2)))
