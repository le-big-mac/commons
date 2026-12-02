# renum.py -- referee z20ba, second look: the enumeration of Statement 7 (b), (b'), (b'') of Z20b, written from the proof of (b)
# (not from enum3.py): feasible triples of class sums, the bound "sum over the three pairs of eps(k_s+k_t) times the largest
# number of signings of the third class", least over the six orders of the pairs.
from math import comb
from itertools import permutations, product
SIGE = {14: {14}, 16: {14, 4}, 18: {14, 4, 18, 6}}
EPS = {14: 2, 16: 8, 18: 32}
ROWS = [(16, 2, 2), (14, 4, 2), (12, 6, 2), (12, 4, 4), (10, 8, 2), (10, 6, 4), (8, 8, 4), (8, 6, 6)]
PAIRS = [(0, 1), (0, 2), (1, 2)]
def isE(k, a, p): return abs(a[p[0]] - a[p[1]]) in SIGE.get(k[p[0]] + k[p[1]], set())
def feasible(k, a, X, rule):
    if len(set(a)) == 1 or sum(a) == 0: return False
    nx = 0
    for p in PAIRS:
        d = abs(a[p[0]] - a[p[1]])
        if d == 0 or isE(k, a, p): continue
        if d in X and k[p[0]] + k[p[1]] >= 10: nx += 1
        else: return False
    if rule == 'one' and nx > 1: return False
    if rule == 'none-beside-E' and nx > 0 and any(isE(k, a, p) for p in PAIRS): return False
    return True
def bound(k, X, rule):
    sums = [range(-x, x + 1, 2) for x in k]
    F = [a for a in product(*sums) if feasible(k, a, X, rule) and any(isE(k, a, p) for p in PAIRS)]
    best = None
    for order in permutations(PAIRS):
        tot = 0
        for pos, p in enumerate(order):
            r = 3 - p[0] - p[1]
            if k[p[0]] + k[p[1]] not in EPS: continue
            per = {}
            for a in F:
                if isE(k, a, p) and not any(isE(k, a, q) for q in order[:pos]):
                    key = (a[p[0]], a[p[1]]); per[key] = per.get(key, 0) + comb(k[r], (k[r] + a[r]) // 2)
            tot += EPS[k[p[0]] + k[p[1]]] * max(per.values(), default=0)
        best = tot if best is None else min(best, tot)
    mixed = sorted(a for a in F if sum(1 for p in PAIRS if a[p[0]] != a[p[1]] and not isE(k, a, p)) == 1)
    return best, mixed
out = {}
for name, X, rule in [("no difference +-10, +-2", set(), 'any'), ("+-10 and +-2, any number (b)", {10, 2}, 'any'), ("at most one such difference (b')", {10, 2}, 'one'), ("none beside a pair of the kind E (b'')", {10, 2}, 'none-beside-E')]:
    res = [bound(k, X, rule) for k in ROWS]
    out[name] = [b for b, m in res]
    print(name, ":", [b for b, m in res])
    if rule == 'one':
        for k, (b, m) in zip(ROWS, res): print("   ", k, "triples with a pair of the kind E and exactly one pair with unequal sums not of the kind E:", m)
assert out["no difference +-10, +-2"] == [64, 48, 30, 48, 0, 8, 0, 2]
assert out["+-10 and +-2, any number (b)"] == [64, 48, 30, 48, 32, 32, 32, 2]
assert out["at most one such difference (b')"] == [64, 48, 30, 48, 0, 8, 0, 2]
assert out["none beside a pair of the kind E (b'')"] == [64, 48, 30, 48, 0, 8, 0, 2]
cells = {(10, 6, 4): (26640, 4968, 8, 0, 31616), (8, 8, 4): (26656, 4512, 0, 0, 31168), (10, 8, 2): (23520, 7008, 0, 0, 30528)}
for k, (E, III, a, b, c) in cells.items(): assert E + III + a + b == c
print("the three cells 31616, 31168, 30528 are E + III + |Y_E| + |Y_new| with 8, 0, 0 and 0, 0, 0: hold")
