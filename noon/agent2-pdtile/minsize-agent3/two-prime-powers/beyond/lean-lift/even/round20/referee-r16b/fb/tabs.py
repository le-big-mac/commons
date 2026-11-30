# Copy B: the tables of Lemma E20 recomputed from the statement's formulas (my own program).
from math import comb
from itertools import combinations_with_replacement

def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0

def partitions(n, k, lo=1, hi=None):
    # partitions of n into exactly k parts, each >= lo, non-increasing
    if hi is None:
        hi = n
    if k == 0:
        if n == 0:
            yield ()
        return
    for first in range(min(hi, n - lo * (k - 1)), lo - 1, -1):
        if first * k < n:
            break
        for rest in partitions(n - first, k - 1, lo, first):
            yield (first,) + rest

def allparts(n, hi=None):
    if hi is None:
        hi = n
    if n == 0:
        yield ()
        return
    for first in range(min(hi, n), 0, -1):
        for rest in allparts(n - first, first):
            yield (first,) + rest

M = 20
# ---- level of 7: full groups G_1..G_k (k <= 2), R others; number = sum over (s_j), sum s_j != 0, of products, times Z(R)
def ways(sizes, s):
    out = 1
    for r in sizes:
        if (r + s) % 2 or abs(s) > r:
            return 0
        out *= comb(r, (r + s) // 2)
    return out

res7 = []
for tot in range(7, M + 1):
    for g in partitions(tot, 7):
        R = M - tot
        num = sum(ways(g, s) for s in range(-min(g), min(g) + 1) if s != 0) * Z(R)
        res7.append((num, (g,), R))
for t1 in range(7, M - 6):
    for g1 in partitions(t1, 7):
        for t2 in range(7, min(t1, M - t1) + 1):
            for g2 in partitions(t2, 7):
                if t2 == t1 and g2 > g1:
                    continue
                R = M - t1 - t2
                num = 0
                for s1 in range(-min(g1), min(g1) + 1):
                    for s2 in range(-min(g2), min(g2) + 1):
                        if s1 + s2 != 0:
                            num += ways(g1, s1) * ways(g2, s2)
                num *= Z(R)
                res7.append((num, (g1, g2), R))
assert 3 * 7 > M
res7.sort(reverse=True)
print("level of 7, twenty elements: structures", len(res7), " with a positive number", sum(1 for x in res7 if x[0] > 0))
print("the largest:", res7[:12])
pos = [x for x in res7 if x[0] > 0]
print("largest class in a structure with a positive number (full groups):", max(max(max(g) for g in x[1]) for x in pos),
      " largest R with a positive number:", max(x[2] for x in pos))
print("structures above 120:", [x for x in res7 if x[0] > 120])
print("all positive values:", sorted(set(x[0] for x in pos), reverse=True))

# ---- numbers n(r), omega(u) for D = powers of 7 (from the definitions in the proof)
def bound_pow7(m):
    # the largest number of signings of m elements bad at 1 or at 7^j, j live, by structure (the proof's count)
    if m % 2 == 0:
        return Z(m)     # Fact E: sum 0   (m <= 12)
    best = 0
    # one live level (m <= 11 < 13 = 1 + 2*6), one full group (two need 14), odd sizes; the rest in subclasses of even size, sum 0
    for tot in range(7, m + 1, 2):
        for g in partitions(tot, 7):
            if any(r % 2 == 0 for r in g):
                continue
            num = sum(ways(g, s) for s in (-1, 1) if True)
            # common sum s odd with |s| <= least size; least size may be 3 only if all >= 3 (needs 21)
            num = sum(ways(g, s) for s in range(-min(g), min(g) + 1) if s % 2)
            best = max(best, num * Z(m - tot))
    return best
bnd = {m: bound_pow7(m) for m in range(1, 12)}
print("bound for m elements at powers of 7 (bad at 1 included):", bnd)
n = {r: bnd[r + 1] // 2 for r in range(2, 11)}
om = {u: bnd[u] for u in range(1, 10)}
print("n(r):", n)
print("omega(u):", om)
assert n == {2: 0, 3: 3, 4: 0, 5: 10, 6: 1, 7: 35, 8: 3, 9: 126, 10: 10}, n
assert om == {1: 0, 2: 2, 3: 0, 4: 6, 5: 0, 6: 20, 7: 2, 8: 70, 9: 6}, om

def W(R, omega):
    best = 0
    for p in allparts(R):
        v = 1
        for u in p:
            v *= omega.get(u, 0)
        best = max(best, v)
    return best

for q in (11, 13, 17, 19):
    rows = []
    for tot in range(q, M + 1):
        for g in partitions(tot, q):
            assert g[-1] == 1
            R = M - tot
            maxT = max(g)
            v = 2
            for r in g:
                if r >= 2:
                    assert r + 1 <= 22 - q
                    v *= n.get(r, 0) if r in n else 0
            v *= W(R, om) if R <= 20 - q else 0
            assert R <= 20 - q
            rows.append((v, g, R, sum(1 for r in g if r == 1)))
    rows.sort(reverse=True)
    posq = [x for x in rows if x[0] > 0]
    print("q =", q, ": structures", len(rows), " positive:", [(x[0], tuple(r for r in x[1] if r > 1), x[2], "singles", x[3]) for x in posq])
    if posq:
        print("   least number of single elements among positive structures:", min(x[3] for x in posq))
