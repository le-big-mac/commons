# the class of eight with two levels, 3-split (3,3,2), built; and triples with it
import itertools
from reftrip import profile, check_class, check_triple, new_stats, crt, zge
stats = new_stats()
for (k, q) in [(3, 5), (4, 5), (3, 25), (3, 35)]:
    n = 3 ** k * q
    T = [(0, 0), (9, 1), (18, 2)]
    T2 = [(1, 0), (10, 1), (19, 2)]
    P = [(2, 3), (2, 4)]
    def mk(pairs):
        out = []
        for (r3, r5) in pairs:
            if q == 5:
                out.append(crt([r3, r5], [3 ** k, 5]))
            elif q == 25:
                out.append(crt([r3, 5 * r5], [3 ** k, 25]))
            else:
                out.append(crt([r3, 7 * r5], [3 ** k, 35]))
        return out
    C = mk(T + T2 + P)
    p = profile(C, n)
    check_class(p, stats)
    print("n = %d: class %s: 3-split %s at level %s; |O| = %d, o by level %s; sum-0 bad by level %s; from the first level on %d"
          % (n, sorted(C), p.split, p.j, len(p.O), dict(p.o), dict(p.z), zge(p, p.Olevels[0])))
    assert dict(p.o) == {1: 2, 3: 4}
    # triples with it: C' a class (4,2,2) at each level, K a class (2,2,2) at each level
    mult = n // 3 ** k
    best = 0
    for a in itertools.product(range(1, k + 1), repeat=2):
        C2 = [(mult * x * 3 ** (a[0] - 1)) % n for x in [0, 0, 0, 0, 1, 1, 2, 2]]
        K = [(mult * x * 3 ** (a[1] - 1)) % n for x in [0, 0, 1, 1, 2, 2]]
        cnt, F, Gm, E = check_triple([p, profile(C2, n), profile(K, n)], stats, tag='332')
        best = max(best, cnt)
    print("   triples with a class (4,2,2) and a class (2,2,2) at every pair of levels: largest count", best)
print("ALL ASSERTIONS HELD;", dict(stats['triples']))
