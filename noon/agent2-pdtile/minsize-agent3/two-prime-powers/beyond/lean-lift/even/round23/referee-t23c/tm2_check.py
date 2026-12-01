# second look: checks of O23's added statements (R2, R3, R4, R6, O23') and T23's C22' (a), by exact counts
import re, sys, time, random
from math import comb
import numpy as np
from ta_lib import Cnt
t0 = time.time()
def both(idx): return 2 * len(idx)
def union(*a):
    return np.unique(np.concatenate(a)) if a else np.zeros(0, dtype=np.int32)
def sums(c, idx):
    return c.signs(idx).astype(np.int32).sum(axis=1)

# (1) R2: the multiset on Z_35
B = [4, 4, 4, 9, 11, 11, 11, 11, 14, 18, 18, 19, 24, 25, 25, 25, 25, 29, 32, 32, 32, 32, 34]
c = Cnt(B, 35)
b5, b7, b35 = c.bad_at(5), c.bad_at(7), c.bad_at(35)
print('R2 multiset: classes mod 5', sorted([sum(1 for x in B if x % 5 == r) for r in range(5)], reverse=True),
      'mod 7', sorted([sum(1 for x in B if x % 7 == r) for r in range(7)], reverse=True))
print('R2: bad at 5:', both(b5), ' at 7:', both(b7), ' at 35:', both(b35), ' at 7 or 35:', both(union(b7, b35)))
assert both(b7) == 48620 and both(b35) == 3104 and both(union(b7, b35)) == 49132

# (2) Remark R7's multiset (22 elements, Z_35)
D = [28, 14, 0, 21, 22, 22, 22, 2, 2, 2, 17, 17, 17, 32, 32, 32, 12, 12, 12, 27, 27, 27]
c = Cnt(D, 35)
d5, d7, d35 = c.bad_at(5), c.bad_at(7), c.bad_at(35)
s35 = sums(c, d35)
print('R7 multiset: classes mod 7', sorted([sum(1 for x in D if x % 7 == r) for r in range(7)], reverse=True),
      'mod 5', sorted([sum(1 for x in D if x % 5 == r) for r in range(5)], reverse=True))
print('R7: bad at 5:', both(d5), ' at 7:', both(d7), ' at 35:', both(d35), ' of them with sum 0:', 2 * int((s35 == 0).sum()))
assert both(d35) == 1458 and both(d5) == 0 and both(d7) == 0 and int((s35 == 0).sum()) == 0

# (3) tb over partitions
om = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70, 12: 932, 13: 252, 14: 3466}
omp = {u: (om[u] if u % 2 else {10: 2, 12: 8, 14: 34}.get(u, 0)) for u in om}
def parts(n, mx, mn):
    if n == 0:
        yield ()
        return
    for k in range(min(n, mx), mn - 1, -1):
        for r in parts(n - k, k, mn):
            yield (k,) + r
def tb(p):
    tot = 0
    for j in range(len(p)):
        v = omp[p[j]]
        for k in range(len(p)):
            if k != j:
                v *= om[p[k]]
        tot += v
    return tot
allp = [p for p in parts(22, 14, 2) if len(p) >= 5]
best = sorted(((tb(p), p) for p in allp), reverse=True)
print('tb, all partitions of 22 into >= 5 parts >= 2: top', best[:3])
even = sorted(((tb(p), p) for p in allp if all(x % 2 == 0 for x in p)), reverse=True)
print('tb, even parts only: top', even[:5])
assert best[0][0] == 2240 and even[0] == (544, (14, 2, 2, 2, 2))

# (4) R6 and the table of O23 as revised
M = sum(comb(15, (15 + s) // 2) * comb(5, (5 + s) // 2) * comb(3, (3 + s) // 2) for s in (-3, -1, 1, 3))
print('R6: M =', M, ' II <=', M + 10 * 544, ' row =', 237866 + M + 10 * 544 + 4654 * 8 * 2)
assert M == 436150 and 237866 + M + 5440 + 74464 == 753920
o = open('../o23/result.as-at-second-look.md', encoding='utf-8').read()
rows = {}
for m in re.finditer(r'^\| \(([\d,]+)\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|', o, re.M):
    rows[tuple(int(x) for x in m.group(1).split(','))] = int(m.group(5))
print('O23 table rows:', len(rows), ' (15,5,3) in the table:', rows.get((15, 5, 3)))
rows[(15, 5, 3)] = 753920
print('five largest rows with R6:', sorted(((v, k) for k, v in rows.items()), reverse=True)[:6])

# (5) arithmetic
assert 145860 + 49132 + 4490 == 199482 and 705432 + 199482 == 904914
assert 947098 - 904914 == 42184 and 936492 - 904914 == 31578
assert 3 * 512 + 3432 + 432 == 5400 and 705432 + 184756 + 34320 + 4490 + 5400 == 934398
assert 7692 + 544 == 8236 and 3 * 3466 == 10398 and 8236 + 10398 + 432 == 19066 and 904914 + 19066 == 923980
print('arithmetic of R2, R3, R4, O23prime: holds; 947100 - 904914 =', 947100 - 904914)

rng = random.Random(2301)
# (6) R4 (a): (4,3^6) at 7 holding all of D, random residues modulo 5 or 25
mx = 0; n6 = 0; hist = {}
while time.time() - t0 < 150:
    mod5 = rng.choice([5, 5, 25])
    cls = list(range(7)); rng.shuffle(cls)
    sizes = [4, 3, 3, 3, 3, 3, 3]
    style = rng.randrange(4)
    r0 = rng.randrange(mod5)
    D = []
    for r7, s in zip(cls, sizes):
        for j in range(s):
            if style == 0:
                r5 = rng.randrange(mod5)
            elif style == 1:   # few residues
                r5 = rng.choice([r0, (r0 + 1) % mod5, (r0 + 5) % mod5])
            elif style == 2:   # the design: four on the other residues, threes on r0 (with noise)
                if s == 4:
                    r5 = (r0 + 1 + j) % 5 + 5 * rng.randrange(mod5 // 5)
                else:
                    r5 = r0 if rng.random() < 0.9 else rng.randrange(mod5)
            else:              # (3,1^4)-type inside U u T_j
                r5 = rng.choice([r0, r0, r0, rng.randrange(mod5)])
            n = 7 * mod5
            x = next(v for v in range(n) if v % 7 == r7 and v % mod5 == r5)
            D.append(x)
    n = 7 * mod5
    c = Cnt(D, n)
    ds = [7 * 5 ** k for k in range(0, 3) if n % (7 * 5 ** k) == 0]
    u = both(union(*[c.bad_at(d) for d in ds]))
    n6 += 1; hist[u] = hist.get(u, 0) + 1
    if u > mx: mx = u
    assert u <= 1458, (D, n, u)
print('R4 (a): (4,3^6) holding all twenty-two elements, moduli 35 and 175:', n6, 'multisets; largest number bad at some 7*5^k:', mx,
      '; values met from the top:', sorted(hist.items(), reverse=True)[:6])

# (7) R3 and T23's one-level argument: nineteen elements, pure powers of 7
mx = 0; n7 = 0; two = 0
t1 = time.time()
while time.time() - t1 < 60:
    n = rng.choice([49, 343])
    k = rng.choice([1, 2, 3])
    base = [rng.randrange(n) for _ in range(rng.choice([7, 8, 9, 13]))]
    A = [rng.choice(base) if rng.random() < 0.5 else (rng.choice(base) + 7 ** rng.randrange(1, 3) * rng.randrange(7)) % n for _ in range(19)]
    if rng.random() < 0.3:   # (13,1^6)-like
        r = rng.randrange(7); A = [r + 7 * rng.randrange(n // 7) for _ in range(13)] + [(r + j) % 7 + 7 * rng.randrange(n // 7) for j in range(1, 7)]
    c = Cnt(A, n)
    sets = [c.bad_at(7 ** j) for j in range(1, 4) if n % 7 ** j == 0]
    lev = sum(1 for s in sets if len(s))
    u = both(union(*sets))
    n7 += 1; mx = max(mx, u); two += (lev >= 2)
    assert u <= 3432 and lev <= 1, (A, n, u, lev)
print('R3: nineteen elements on Z_49, Z_343:', n7, 'multisets; largest number bad at a pure power of 7:', mx, '; with two levels:', two)

# (8) C22prime (a): twenty-two elements, signings outside sum 0 bad at pure powers of 7, levels
n8 = 0; mx8 = 0; withlev = 0
t1 = time.time()
while time.time() - t1 < 70:
    n = rng.choice([49, 343])
    kind = rng.randrange(4)
    if kind == 0:     # even classes modulo 7, inside them even or full structure modulo 49
        sizes = rng.choice([[10, 2, 2, 2, 2, 2, 2], [8, 4, 2, 2, 2, 2, 2], [6, 4, 4, 2, 2, 2, 2], [4, 4, 4, 4, 2, 2, 2], [8, 2, 2, 2, 2, 2, 2, 2], [7, 2, 2, 2, 2, 2, 2, 3], [9, 2, 2, 2, 2, 2, 2, 1], [14, 2, 2, 2, 2], [14, 8], [16, 6], [7, 7, 8], [22]])
    elif kind == 1:
        sizes = rng.choice([[3, 3, 3, 3, 3, 3, 3, 1], [5, 3, 3, 3, 3, 3, 2], [7, 3, 2, 2, 2, 2, 2, 2], [9, 3, 2, 2, 2, 2, 2], [15, 1, 1, 1, 1, 1, 1, 1], [16, 1, 1, 1, 1, 1, 1]])
    else:
        sizes = None
    D = []
    if sizes is None:
        base = [rng.randrange(n) for _ in range(rng.choice([7, 8, 11]))]
        D = [rng.choice(base) if rng.random() < 0.6 else (rng.choice(base) + 7 ** rng.randrange(1, 3) * rng.randrange(7)) % n for _ in range(22)]
    else:
        res = list(range(7)); rng.shuffle(res)
        for r, s in zip(res + [res[0]], sizes):
            mode = rng.randrange(3)
            d1 = list(range(7)); rng.shuffle(d1)
            for j in range(s):
                if mode == 0: dig = d1[0]
                elif mode == 1: dig = d1[j % 7]
                else: dig = d1[(j // 2) % 7]
                hi = rng.randrange(n // 49) if rng.random() < 0.5 else 0
                D.append((r + 7 * dig + 49 * hi) % n)
        D = D[:22]
        while len(D) < 22: D.append(D[0])
    c = Cnt(D, n)
    lv = 0; tot = []
    for j in range(1, 4):
        if n % 7 ** j: continue
        idx = c.bad_at(7 ** j)
        if len(idx):
            s = sums(c, idx); idx = idx[s != 0]
        if len(idx): lv += 1; tot.append(idx)
    u = both(union(*tot)) if tot else 0
    n8 += 1; mx8 = max(mx8, u); withlev += (lv >= 1)
    assert lv <= 1 and u <= 512, (D, n, lv, u)
print('C22prime (a): twenty-two elements on Z_49, Z_343:', n8, 'multisets;', withlev, 'with such signings; at two levels: 0 (ASSERTED); largest number:', mx8)
print('DONE, seconds', int(time.time() - t0))
