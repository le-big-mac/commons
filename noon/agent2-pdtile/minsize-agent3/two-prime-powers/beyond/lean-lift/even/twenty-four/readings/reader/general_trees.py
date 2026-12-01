# Point 2(c): trees in which ANY number of classes may part at one level.
# Part A (a count): all trees of m elements with at most L levels are enumerated (a class has up to three subclasses of
#   any sizes, or stays whole for a level); for each the number of signings that are outside "sum 0" and bad at 3^j for
#   some j <= L is counted exactly by a table  (sum, set of levels at which the subtree is balanced) -> number.
#   Trees with the same table are kept once.  The largest count is compared with the one-at-a-time optimum of tree_dp.py.
# Part B (numbers for the proof's last step): for even x the bound Gb(x) on what a class of x elements can give after a
#   parting into parts of mixed parity, against D(x), the one-at-a-time optimum of one class of x elements.
import sys, math, itertools
from functools import lru_cache
from tree_dp import best, E0, C0, splits

def leaf(x, L):
    full = (1 << L) - 1
    F = {}
    for u in range(x + 1):
        s = 2 * u - x
        key = (s, full if s == 0 else 0)
        F[key] = F.get(key, 0) + math.comb(x, u)
    return F

def combine(F1, F2, F3, L):
    F = {}
    for (s1, m1), c1 in F1.items():
        for (s2, m2), c2 in F2.items():
            c12 = c1 * c2
            m12 = m1 & m2
            for (s3, m3), c3 in F3.items():
                mask = (1 if (s1 == s2 == s3) else 0) | ((m12 & m3) << 1)
                key = (s1 + s2 + s3, mask)
                F[key] = F.get(key, 0) + c12 * c3
    return F

def freeze(F):
    return tuple(sorted(F.items()))

@lru_cache(maxsize=None)
def gen(x, L):
    """all distinct tables of trees of x elements with L levels below"""
    if x == 0:
        return (freeze({(0, (1 << L) - 1): 1}),)
    if L == 0:
        return (freeze(leaf(x, 0)),)
    out = set()
    for c in range(0, x // 3 + 1):
        for b in range(c, (x - c) // 2 + 1):
            a = x - b - c
            if a < b:
                continue
            for f1 in gen(a, L - 1):
                for f2 in gen(b, L - 1):
                    for f3 in gen(c, L - 1):
                        out.add(freeze(combine(dict(f1), dict(f2), dict(f3), L)))
    return tuple(out)

def value(F):
    return sum(c for (s, mask), c in F if s != 0 and mask != 0)

if __name__ == "__main__":
    if sys.argv[1] == "A":
        L = int(sys.argv[2])
        for m in [int(x) for x in sys.argv[3:]]:
            tabs = gen(m, L)
            v = max(value(F) for F in tabs)
            d = best((m,))[0]
            print(f"ALLTREES m={m} levels<={L}: distinct tables {len(tabs)}, largest count outside sum 0 over all trees {v}; one-at-a-time optimum {d}; {'equal' if v == d else ('ALL TREES GIVE MORE' if v > d else 'less (fewer levels than the optimum needs)')}", flush=True)
    else:
        # Part B
        def odd_splits(a):
            for (p, q, r) in splits(a):
                if p % 2 and q % 2 and r % 2:
                    yield (p, q, r)
        @lru_cache(maxsize=None)
        def O(k, a):
            # most signings of an odd class of a elements that are balanced k levels down, all parts odd on the way
            if a < 3 ** k:
                return 0
            if k == 1:
                return max((E0(*sp) for sp in odd_splits(a)), default=0)
            return max((O(k - 1, sp[0]) * O(k - 1, sp[1]) * O(k - 1, sp[2]) for sp in odd_splits(a)), default=0)
        worst = 0
        for x in range(2, 41, 2):
            gb = 0
            for a in range(1, x, 2):
                for b in range(1, a + 1, 2):
                    c = x - a - b
                    if c < 0:
                        continue
                    tot = sum(O(k, a) * O(k, b) for k in range(1, 5))
                    gb = max(gb, tot * C0(c))
            d = best((x,))[0]
            print(f"MIXED x={x}: bound after a mixed parting Gb={gb}; one-at-a-time optimum D={d}; Gb<=D: {gb <= d}")
