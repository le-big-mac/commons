# Referee's own numbers: E0 against a count over signings; Lemma 1, Lemma 2; D(m) by a search of my own;
# the table G(x) of Step B by an enumeration of my own (partitions into odd parts, no recursion shared with the author).
# usage: own_numbers.py MMAX [FULLMAX: up to which size the search with every parity is run; default 26]
import sys, itertools
from math import comb
from functools import lru_cache
sys.setrecursionlimit(1000000)
MMAX = int(sys.argv[1])

def c0(s):
    return comb(s, s // 2) if s % 2 == 0 else 0

def e0(a, b, c):
    """signings of three blocks of sizes a, b, c (an empty block has sum 0) with three equal block sums"""
    t = 0
    lo = min(a, b, c)
    for u in range(-lo, lo + 1):
        if (a - u) % 2 or (b - u) % 2 or (c - u) % 2:
            continue
        t += comb(a, (a + u) // 2) * comb(b, (b + u) // 2) * comb(c, (c + u) // 2)
    return t

def zz(a, b, c):
    return c0(a) * c0(b) * c0(c)

def ee(a, b, c):
    return e0(a, b, c) - zz(a, b, c)

# ---- 0. e0 and ee against a true count over signings
def brute_e0(a, b, c):
    n = a + b + c
    tot = 0; nz = 0
    for bits in range(1 << n):
        s = [0, 0, 0]
        for i in range(n):
            blk = 0 if i < a else (1 if i < a + b else 2)
            s[blk] += 1 if (bits >> i) & 1 else -1
        if s[0] == s[1] == s[2]:
            tot += 1
            if s[0] != 0: nz += 1
    return tot, nz
nb = bad = 0
for n in range(1, 13):
    for a in range(n, -1, -1):
        for b in range(min(a, n - a), -1, -1):
            c = n - a - b
            if c > b: continue
            nb += 1
            t, nz = brute_e0(a, b, c)
            if t != e0(a, b, c) or nz != ee(a, b, c): bad += 1
print(f"E0CHECK partings (a >= b >= c >= 0) of 1 to 12 elements counted over all signings: {nb}; formula differs in {bad}")

# ---- 1. Lemma 1 and Lemma 2, by the formulas, up to large sizes
n1 = b1 = 0
for a in range(0, 81, 2):
    for b in range(0, a + 1, 2):
        n1 += 1
        if c0(a) * c0(b) > c0(a + b): b1 += 1
print(f"LEMMA1(i) pairs of even a >= b >= 0, a <= 80: {n1}; C0(a)C0(b) > C0(a+b) in {b1}")
n2 = b2 = b2b = 0; tight = None
for x in range(0, 81, 2):
    for a in range(x, -1, -2):
        for b in range(min(a, x - a), -1, -2):
            c = x - a - b
            if c > b or c < 0: continue
            n2 += 1
            if 3 * ee(a, b, c) + zz(a, b, c) > c0(x): b2 += 1
            if e0(a, b, c) > c0(x): b2b += 1
print(f"LEMMA1(ii) even partings (a >= b >= c >= 0) of even x <= 80: {n2}; 3E + Z > C0(x) in {b2}; E0 > C0(x) in {b2b}")
def odd3(y):
    """partings of odd y into three odd parts a >= b >= c >= 1"""
    for a in range(1, y + 1, 2):
        for b in range(1, a + 1, 2):
            c = y - a - b
            if c < 1 or c > b or c % 2 == 0: continue
            yield (a, b, c)
n3 = b3 = b3a = 0
E0odd = {y: [(e0(*sp), sp) for sp in odd3(y)] for y in range(3, 60, 2)}
for y in E0odd:
    for (v, (a, b, c)) in E0odd[y]:
        # the inner bound of Lemma 2 for each choice of the part taken out
        for (p, q, r) in ((a, b, c), (a, c, b), (b, c, a)):
            if v > comb(r, (r + 1) // 2) * c0(p + q): b3a += 1
for y in E0odd:
    for y2 in E0odd:
        if y2 > y or y + y2 > 80: continue
        for v, _ in E0odd[y]:
            for v2, _ in E0odd[y2]:
                n3 += 1
                if 2 * v * v2 > c0(y + y2): b3 += 1
print(f"LEMMA2 pairs of partings into three odd parts, y + y' <= 80: {n3}; 2*E0*E0' > C0(y+y') in {b3}; E0 > C(c,(c+1)/2)*C0(a+b) (any part taken as c) in {b3a}")

# ---- 2. D(m): the largest one-at-a-time sum.  State: the sorted sizes of the classes.  One class parts into (a, b, c),
#         a >= b >= c >= 0, b >= 1, any parities; gain ee(a, b, c) times the product of c0 over the other classes.
def all_splits(x):
    for a in range(x - 1, 0, -1):
        for b in range(min(a, x - a), 0, -1):
            c = x - a - b
            if c > b or c < 0: continue
            yield (a, b, c)
def even3_splits(x):
    for sp in all_splits(x):
        if sp[2] >= 2 and not (sp[0] % 2 or sp[1] % 2 or sp[2] % 2): yield sp

def make_search(splitter, prune_odd):
    @lru_cache(maxsize=None)
    def val(state):
        if prune_odd and any(s % 2 for s in state):
            return 0
        best = 0; prev = None
        for i, x in enumerate(state):
            if x == prev or x < 2: continue
            prev = x
            rest = state[:i] + state[i + 1:]
            p = 1
            for s in rest: p *= c0(s)
            for sp in splitter(x):
                new = tuple(sorted(rest + tuple(t for t in sp if t)))
                v = ee(*sp) * p + val(new)
                if v > best: best = v
        return best
    return val
D_full = make_search(all_splits, False)       # every parity, two parts or three: nothing left out
D_three = make_search(even3_splits, True)     # three even parts only (the search of tree3.py, written again)
D_even = make_search(lambda x: (sp for sp in all_splits(x) if not (sp[0] % 2 or sp[1] % 2 or sp[2] % 2)), True)  # even parts, two or three
claimed = {16: 2208, 18: 8432, 20: 31776, 22: 121244, 24: 463024, 26: 1778268, 28: 6844384, 30: 26428472, 32: 102261856}
D = {}
FULLMAX = int(sys.argv[2]) if len(sys.argv) > 2 else min(MMAX, 26)
for m in range(2, MMAX + 1, 2):
    d3 = D_three((m,)); de = D_even((m,))
    df = D_full((m,)) if m <= FULLMAX else None
    D[m] = de
    note = ""
    if m in claimed: note = f"; the text's number {claimed[m]}: {'equal' if claimed[m] == de else 'DIFFERENT'}"
    print(f"DNUM m={m}: three even parts only {d3}; even parts, two or three {de}; every parity, two or three {df if df is not None else '(not run)'}; all equal: {d3 == de and (df is None or df == de)}{note}", flush=True)

# ---- 3. the table of Step B
def O1(y):
    return max((e0(*sp) for sp in odd3(y)), default=0)
def odd_partitions(t, least=3, most=None):
    """partitions of t into odd parts >= 3, as non-increasing tuples"""
    if most is None: most = t
    if t == 0:
        yield ()
        return
    y = most if most % 2 else most - 1
    while y >= least:
        for rest in odd_partitions(t - y, least, min(y, t - y)):
            yield (y,) + rest
        y -= 2
@lru_cache(maxsize=None)
def F(a, rmin):
    best = 0
    for t in range(3, a + 1):
        if (a - t) % 2: continue
        for part in odd_partitions(t):
            r = len(part)
            if r < rmin or r % 2 == 0: continue
            v = c0(a - t)
            for y in part: v *= O1(y)
            if v > best: best = v
    return best
print("O1(y) = C0(y-1) for odd y from 3 to 51:", all(O1(y) == c0(y - 1) for y in range(3, 52, 2)))
allok = True
for x in range(6, MMAX + 1, 2):
    g = 0; arg = None; g1 = 0
    for a in range(1, x, 2):
        for b in range(1, a + 1, 2):
            c = x - a - b
            if c < 0: continue
            v = c0(c) * (F(a, 1) * F(b, 1) + F(a, 3) * F(b, 3))
            if v > g: g, arg = v, (a, b, c)
            g1 = max(g1, c0(c) * F(a, 1) * F(b, 1))
    if x >= 12:
        ok = g <= D[x]
    else:
        ok = g // 2 <= D[x]
    allok = allok and ok
    print(f"GTABLE x={x}: G={g} at {arg}; first such level alone {g1}; D={D[x]}; G <= D: {g <= D[x]}; G/2 <= D: {g // 2 <= D[x]}; D - G = {D[x] - g}")
print(f"GTABLE passes for every even x from 6 to {MMAX} (G <= D from 12 on, G/2 <= D for 6, 8, 10): {allok}")
