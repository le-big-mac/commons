# Random trees of m elements (any parities, any number of classes parting at a level, up to L levels), m from 22 to 32:
# the exact number of signings outside "sum 0" that are bad at some power of 3 (table method, validated against the
# exact counter by table_vs_count.py) against the one-at-a-time optimum D(m) of tree_dp.py.
import sys, random, math, time
from tree_dp import best
from general_trees import leaf, combine
def combine2(F1, F2, F3, L):
    G = {}
    for (s1, m1), c1 in F1.items():
        for (s2, m2), c2 in F2.items():
            key = (s1 if s1 == s2 else None, s1 + s2, m1 & m2)
            G[key] = G.get(key, 0) + c1 * c2
    F = {}
    for (eq, s12, m12), c in G.items():
        for (s3, m3), c3 in F3.items():
            mask = (1 if (eq is not None and eq == s3) else 0) | ((m12 & m3) << 1)
            key = (s12 + s3, mask)
            F[key] = F.get(key, 0) + c * c3
    return F
def empty(L): return {(0, (1 << L) - 1): 1}
def rand_split(x, rng):
    r = rng.random()
    if r < 0.25 and x >= 6 and x % 2 == 0:
        return (x - 4, 2, 2)
    if r < 0.6 and x >= 6:
        # three even parts if x even, three odd parts if x odd
        while True:
            a = rng.randrange(1, x - 1); b = rng.randrange(1, x - a)
            c = x - a - b
            if c >= 1 and (a % 2 == b % 2 == c % 2): return (a, b, c)
    if r < 0.75:
        return (x, 0, 0)                       # waits a level
    a = rng.randrange(0, x + 1); b = rng.randrange(0, x - a + 1)
    return (a, b, x - a - b)
def rand_table(x, L, rng, stats):
    if x == 0: return empty(L)
    if L == 0: return leaf(x, 0)
    if x == 1 or rng.random() < 0.04: 
        sp = (x, 0, 0)
    else:
        sp = rand_split(x, rng)
    if sum(1 for t in sp if t) > 1:
        stats["partings"][L] = stats["partings"].get(L, 0) + 1
        if any(t % 2 for t in sp): stats["odd"] = True
    tabs = [rand_table(t, L - 1, rng, stats) for t in sp]
    return combine2(tabs[0], tabs[1], tabs[2], L)
if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1])); secs = float(sys.argv[2]); t0 = time.time()
    # self-test of combine2 against combine
    for _ in range(200):
        L = rng.randint(1, 3); xs = [rng.randint(0, 4) for _ in range(3)]
        tabs = [leaf(x, L - 1) if x else empty(L - 1) for x in xs]
        assert combine(*tabs, L) == combine2(*tabs, L)
    n = 0; more = 0; equal = 0; two = 0; odd = 0; closest = {}
    while time.time() - t0 < secs:
        m = rng.choice([22, 24, 26, 28, 30, 32]); L = rng.randint(3, 7)
        stats = {"partings": {}, "odd": False}
        F = rand_table(m, L, rng, stats)
        v = sum(c for (s, mask), c in F.items() if s != 0 and mask != 0)
        d = best((m,))[0]
        n += 1
        if any(k >= 2 for k in stats["partings"].values()): two += 1
        if stats["odd"]: odd += 1
        if v > d: more += 1; print("MORE THAN THE OPTIMUM", m, L, v, d, flush=True)
        if v == d: equal += 1
        closest[m] = max(closest.get(m, 0), v / d)
    print(f"RANDOMTREES seed {sys.argv[1]}: trees {n} (with two or more classes parting at some level {two}; with odd classes {odd}); more than the one-at-a-time optimum: {more}; equal to it: {equal}; the largest share of the optimum met, by size: " + ", ".join(f"{m}: {closest[m]:.4f}" for m in sorted(closest)))
