# rnums.py -- referee z20ba: the constants of Statements 1, 3, 4 and of the head of part 2, recomputed (no counting of signings here).
from math import comb
from itertools import product, combinations_with_replacement
import random
def E(k):
    tot = 0
    for u in range(-max(k), max(k) + 1):
        if u == 0: continue
        t = 1
        for x in k:
            t *= comb(x, (x + u) // 2) if (x + u) % 2 == 0 and abs(u) <= x else 0
        tot += t
    return tot
assert E((16, 2, 2)) == 22880 == 2 * comb(16, 9)
assert E((6, 6, 4)) == 1872 == 2 * (15 * 15 * 4 + 6 * 6 * 1)
assert 6 * 56 == 336 and 1872 + 336 == 2208 and 2208 + 18 == 2226 and 4 * 2226 == 8904 and 4 * 2208 == 8832
assert 22880 + 544 + 8904 == 32328 and 22880 + 544 + 8832 == 32256
assert 484 + 34 == 518 <= 544 and 168 + 254 + 26 + 8 == 456 and 256 + 32 == 288 and 420 + 32 + 32 == 484 and 512 + 32 == 544
rows = {(16, 2, 2): (1088, 8904, 32872), (10, 6, 4): (738, 4968, 32346), (12, 4, 4): (708, 5256, 32298), (8, 6, 6): (468, 4544, 32244),
        (8, 8, 4): (976, 4512, 32144), (12, 6, 2): (680, 7408, 31848), (14, 4, 2): (816, 6960, 31800), (10, 8, 2): (1072, 7008, 31600)}
Es = {(16, 2, 2): 22880, (10, 6, 4): 26640, (12, 4, 4): 26334, (8, 6, 6): 27232, (8, 8, 4): 26656, (12, 6, 2): 23760, (14, 4, 2): 24024, (10, 8, 2): 23520}
for k, (S, III, tot) in rows.items():
    assert E(k) == Es[k], (k, E(k)); assert Es[k] + S + III == tot, k
z1 = 32328
above = [k for k, (S, III, tot) in rows.items() if k != (16, 2, 2) and tot > z1]
assert above == [(10, 6, 4)] and max(tot for k, (S, III, tot) in rows.items() if k != (16, 2, 2)) == 32346 and 30688 < z1
assert 32428 - z1 == 100 and 32346 - z1 == 18
print("constants: 22880, 1872, 336, 2208, 2226, 8904, 8832, 32328, 32256, 518, 456, 288, 484; Theorem 7's eight rows (E by the formula, the sums); above 32328 only (10,6,4): all hold")
# Statement 4: full groups with a subclass of one element, sizes from {1, 3, 5, 6} (r = 2, 4 impossible, r >= 7 too large), at most ten elements
lists = sorted(set(tuple(sorted(c, reverse=True)) for c in product([1, 3, 5, 6], repeat=5) if 1 in c and sum(c) <= 10))
print("full groups with a single element, sizes in {1,3,5,6}, at most ten elements:", lists, [sum(c) for c in lists])
assert lists == sorted([(1,1,1,1,1), (3,1,1,1,1), (3,3,1,1,1), (5,1,1,1,1), (6,1,1,1,1)])
# without the exclusions: all full groups (five occupied subclasses) of at most ten elements, and which have an even number of elements
allg = sorted(set(tuple(sorted(c, reverse=True)) for c in product(range(1, 7), repeat=5) if sum(c) <= 10))
print("all lists of five sizes >= 1 with sum <= 10:", len(allg), "; with sum 10:", [c for c in allg if sum(c) == 10])
# sums: sizes 1 -> v, 3 -> v, 5 -> v, 6 -> -6v
for c in lists:
    s = sum({1: 1, 3: 1, 5: 1, 6: -6}[x] for x in c)
    print("  ", c, "elements", sum(c), "sum", s, "v")
# the head of part 2: at most one pair (structure, k) for ten elements; digits of 5 at four levels, random and built
def structs(D, levels):
    out = []
    for k in range(1, levels + 1):
        lo = {}; hi = {}
        for d in D:
            lo[d[:k-1]] = lo.get(d[:k-1], 0) + 1; hi[d[:k]] = hi.get(d[:k], 0) + 1
        sz = sorted(hi.values(), reverse=True)
        if len(lo) == 2 and sorted(lo.values()) == [5, 5] and len(hi) == 10: out.append(('a', k))
        if len(lo) == 1 and sz == [2, 2, 2, 2, 2]: out.append(('b', k))
        if len(lo) == 1 and sz == [6, 1, 1, 1, 1]: out.append(('c', k))
    return out
rng = random.Random(5); cnt = {}; mx = 0; n = 0
for trial in range(400000):
    L = 4
    # built: a random tree of small branching
    D = []
    mode = rng.randrange(4)
    for z in range(10):
        if mode == 0: D.append(tuple(rng.randrange(5) for _ in range(L)))
        elif mode == 1: D.append(tuple(rng.choice([0, 0, 0, 1, 2, 3, 4]) for _ in range(L)))
        elif mode == 2: D.append((0,) * rng.randrange(3) + tuple(rng.randrange(5) for _ in range(L)))
        else: D.append(((z % 2) if rng.random() < 0.9 else rng.randrange(5), z // 2 if rng.random() < 0.9 else rng.randrange(5), z % 5, rng.randrange(5)))
    D = [d[:L] for d in D]
    s = structs(D, L); n += 1
    mx = max(mx, len(s))
    for x in s: cnt[x] = cnt.get(x, 0) + 1
assert mx <= 1
print(f"at most one pair (structure, k): {n} sets of ten elements with four digits of 5; pairs met {sorted(cnt.items())}; largest number of pairs for one set: {mx}")
