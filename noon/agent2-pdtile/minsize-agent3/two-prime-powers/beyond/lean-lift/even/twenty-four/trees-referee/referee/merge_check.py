# Referee: "merging two classes never lowers the best one-at-a-time sum" (so partings in two never help), on every state
# of even classes of at most MMAX elements: D(state with p and q replaced by p + q) >= D(state).
# usage: merge_check.py MMAX
import sys
from math import comb
from functools import lru_cache
sys.setrecursionlimit(100000)
MMAX = int(sys.argv[1])
def c0(s): return comb(s, s // 2) if s % 2 == 0 else 0
def ee(a, b, c):
    t = 0
    for u in range(-min(a, b, c), min(a, b, c) + 1):
        if u == 0 or (a - u) % 2 or (b - u) % 2 or (c - u) % 2: continue
        t += comb(a, (a + u) // 2) * comb(b, (b + u) // 2) * comb(c, (c + u) // 2)
    return t
def even_splits(x):
    for a in range(x - 2, 0, -2):
        for b in range(min(a, x - a), -1, -2):
            c = x - a - b
            if c > b or c < 0 or b == 0: continue
            yield (a, b, c)
@lru_cache(maxsize=None)
def val(state):
    best = 0; prev = None
    for i, x in enumerate(state):
        if x == prev or x < 2: continue
        prev = x
        rest = state[:i] + state[i + 1:]
        p = 1
        for s in rest: p *= c0(s)
        for sp in even_splits(x):
            v = ee(*sp) * p + val(tuple(sorted(rest + tuple(t for t in sp if t))))
            if v > best: best = v
    return best
def parts(n, most):
    if n == 0:
        yield ()
        return
    for y in range(min(n, most), 1, -2):
        for r in parts(n - y, y): yield (y,) + r
n = bad = 0
for m in range(4, MMAX + 1, 2):
    for st in parts(m, m):
        st = tuple(sorted(st))
        if len(st) < 2: continue
        seen = set()
        for i in range(len(st)):
            for j in range(i + 1, len(st)):
                if (st[i], st[j]) in seen: continue
                seen.add((st[i], st[j]))
                merged = tuple(sorted(st[:i] + st[i + 1:j] + st[j + 1:] + (st[i] + st[j],)))
                n += 1
                if val(merged) < val(st): bad += 1; print("MERGE LOWERS", st, merged, val(st), val(merged))
print(f"MERGECHECK states of even classes with 4 to {MMAX} elements, every pair of classes merged: {n} cases; the merged state has a smaller best sum in {bad}")
