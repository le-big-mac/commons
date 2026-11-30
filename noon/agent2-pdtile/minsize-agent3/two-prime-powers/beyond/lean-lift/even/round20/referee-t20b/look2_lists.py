# second look: the lists behind Remark R1 and the numbers of Remark R4', recomputed from the statements
from math import comb
from functools import lru_cache
from itertools import combinations_with_replacement

def parts(n, k, lo=1, hi=None):
    # partitions of n into exactly k parts, each >= lo, non-increasing
    hi = n if hi is None else hi
    if k == 0:
        if n == 0:
            yield ()
        return
    for a in range(min(hi, n - lo * (k - 1)), lo - 1, -1):
        if a * k < n:
            break
        for rest in parts(n - a, k - 1, lo, a):
            yield (a,) + rest

# ---- Tool 2' at 7 with D = the powers of 5 (the numbers n, omega of the proof of Lemma C20, q = 7)
n7 = {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127, 10: 35, 11: 466, 12: 126, 13: 1733, 14: 462}
om = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70, 12: 932, 13: 252}
def gfac(sizes):
    f = 2
    for r in sizes:
        if r >= 2:
            f *= n7[r]
    return f
@lru_cache(None)
def W(R):
    # largest product over ways to distribute R elements over subclasses U (factor omega) and further full groups with a single element
    if R == 0:
        return 1
    best = 0
    for u in range(1, R + 1):
        if u in om:
            best = max(best, om[u] * W(R - u))
    for g in range(7, R + 1):
        for s in parts(g, 7):
            if s[-1] == 1:
                best = max(best, gfac(s) * W(R - g))
    return best
lst = []
for g in range(7, 21):
    for s in parts(g, 7):
        if s[-1] == 1 and max(s) <= 14:
            lst.append((gfac(s) * W(20 - g), s, 20 - g))
lst.sort(reverse=True)
print("Tool 2' at 7, D = powers of 5: the eight largest (number, sizes, R):", lst[:8])
print('   structures above 762:', [x for x in lst if x[0] > 762])

# ---- exact numbers of signings bad at ONE power 5^k, by the structure of the level ((F1) in both directions)
def gcount(sizes):
    # one group with these 5 subclass sizes (0 allowed): number of sign patterns with five equal sums
    if min(sizes) == 0:
        r = 1
        for a in sizes:
            if a % 2:
                return 0
            r *= comb(a, a // 2)
        return r
    tot = 0
    for s in range(-min(sizes), min(sizes) + 1):
        if all((a + s) % 2 == 0 for a in sizes):
            p = 1
            for a in sizes:
                p *= comb(a, (a + s) // 2)
            tot += p
    return tot
def structures(m):
    # multisets of groups (each: 5 sizes, non-increasing, total >= 1) with total m
    groups = {}
    for g in range(1, m + 1):
        groups[g] = [s + (0,) * (5 - len(s)) for k in range(1, 6) for s in parts(g, k)]
    def rec(rem, maxg, last):
        if rem == 0:
            yield ()
            return
        for g in range(min(rem, maxg), 0, -1):
            for s in groups[g]:
                if g == maxg and last is not None and s > last:
                    continue
                for rest in rec(rem - g, g, s):
                    yield (s,) + rest
    yield from rec(m, m, None)
def level_list(m, need_full=None):
    out = []
    for st in structures(m):
        full = any(min(s) > 0 for s in st)
        if need_full is True and not full:
            continue
        if need_full is False and full:
            continue
        c = 1
        for s in st:
            c *= gcount(s)
        out.append((c, st))
    out.sort(reverse=True)
    return out
l15 = [x for x in level_list(15) if x[0] > 0]
print('fifteen elements at one level of 5: the four largest:', l15[:4])
l12 = level_list(12, need_full=True)
print('twelve elements, a full group at the level: largest', l12[:2])
l12n = [x for x in level_list(12, need_full=False) if len(x[1]) > 1 or sum(1 for a in x[1][0] if a) > 1]
print('twelve elements, no full group, at least two classes modulo 5^k: largest', l12n[:2], '; Z(10)*Z(2) =', comb(10, 5) * 2)
for sizes in [(16, 1, 1, 1, 1), (11, 6, 1, 1, 1)]:
    print('one full group', sizes, ': signings bad at that power of 5:', gcount(sizes))
print('sums: 1024+762+92+26+2 =', 1024 + 762 + 92 + 26 + 2, '; 932+92+26+2 =', 932 + 92 + 26 + 2, '; 1584+112+128+2 =', 1584 + 112 + 128 + 2, '; 1584+128+128 =', 1584 + 128 + 128)

# ---- (R4) as returned and Remark R4'
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544}
M = lambda r: comb(r, r // 2)
def r4(x, y, z):
    def t(a, b, c):
        return NP[a + b] * NP[a + c] // 2
    def u(a, b, c):
        return min(t(a, b, c), NP[a + b] * M(c), NP[a + c] * M(b))
    tX, tY, tZ = t(x, y, z), t(y, x, z), t(z, x, y)
    uX, uY, uZ = u(x, y, z), u(y, x, z), u(z, x, y)
    old = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
    new = min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
    return old, new, (tX, tY, tZ), (uX, uY, uZ)
for p in [(16, 2, 2), (14, 4, 2), (12, 6, 2), (12, 4, 4), (10, 8, 2), (10, 6, 4), (8, 8, 4), (8, 6, 6)]:
    old, new, t, u = r4(*p)
    print('row %s: (R4) as returned %d; R4\' %d%s; t %s, u %s' % (p, old, new, '  CHANGED' if new != old else '', t, u))
print('rows: (10,6,4):', 26640 + 850 + 6 * 928 + 2178, '; (10,8,2):', 23520 + 1072 + 7008 + 2178, '; (8,8,4) outside (4,4,4,4,4) with 2048:', 26656 + 1120 + 4512 + 2048)
