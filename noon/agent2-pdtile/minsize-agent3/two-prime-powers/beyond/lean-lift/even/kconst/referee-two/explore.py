# Referee: decorations that are NOT products ("overlays": the same pairs serve several primes), to compare with the
# supremum of the products of chains of pairs, prod_p (1 + kappa_p) = 1.1769748...
# A decoration is a list of pairs; pair i has a role for 3 (level j, t in {1,2}: residue t*3^(j-1) mod 3^a),
# a residue modulo 5^b and a residue modulo 7^c.  K by kpairs2.Kpairs (exact).
# usage: explore.py A | explore.py hill seed evals a b c
import sys, random, time, math
from fractions import Fraction as Fr
from kpairs2 import Kpairs

PROD_ALL = 1.1769748031


def crt(mods, ress):
    L = math.prod(mods)
    b = 0
    for m, r in zip(mods, ress):
        M = L // m
        b += r * M * pow(M, -1, m) if m > 1 else 0
    return b % L


def build(a, b, c, r5, r7):
    mods = [3 ** a, 5 ** b, 7 ** c]
    L = math.prod(mods)
    items = {}
    i = 0
    for j in range(1, a + 1):
        for t in (1, 2):
            x = crt(mods, [t * 3 ** (j - 1), r5[i] % mods[1], r7[i] % mods[2]])
            items[x] = items.get(x, 0) + 2
            i += 1
    return L, sorted(items.items())


def show(tag, a, b, c, r5, r7):
    t0 = time.time()
    L, items = build(a, b, c, r5, r7)
    ks, ko, per = Kpairs(L, items)
    print("%s L=%d r5=%s r7=%s K_same=%s = %.7f K_other=%s  [%s]  (%.0fs)" % (
        tag, L, r5, r7, ks, float(ks), ko, " ".join("%d:%s" % (d, v) for d, v in per.items() if d > 1), time.time() - t0), flush=True)
    print("     elements (residue:multiplicity):", ",".join("%d:%d" % it for it in items), flush=True)
    return ks


if __name__ != "__main__":
    pass
elif sys.argv[1] == "A":
    # depth 4 on Z_405: the decoration of the other text (levels share a class modulo 5)
    show("Z_405 ", 4, 1, 0, [4, 4, 1, 1, 3, 3, 2, 2], [0] * 8)
    # depth 6 on Z_3645: four levels take the classes 1..4 modulo 5, two levels are 0 modulo 5
    import itertools
    best = None
    for zero in itertools.combinations(range(6), 2):
        cls = iter([4, 1, 3, 2])
        r5 = []
        for lev in range(6):
            x = 0 if lev in zero else next(cls)
            r5 += [x, x]
        ks = show("Z_3645 zero levels %s" % (tuple(z + 1 for z in zero),), 6, 1, 0, r5, [0] * 12)
        if best is None or ks > best[0]:
            best = (ks, r5)
    print("best on Z_3645:", best[0], float(best[0]), best[1], " ; (7/6)(121/120) =", float(Fr(7, 6) * Fr(121, 120)), " prod over all primes", PROD_ALL)
else:
    seed, evals, a, b, c = [int(x) for x in sys.argv[2:7]]
    rng = random.Random(seed)
    n = 2 * a
    opt5 = [0, 1, 2, 3, 4] + ([5, 10, 15, 20] if b >= 2 else []) if b >= 1 else [0]
    opt7 = list(range(7)) if c >= 1 else [0]
    # start: the Z_405 shape for the first four levels; the next levels at level 2 of 5 (if b = 2) or 0; 7: one pair per class
    r5 = []
    start5 = [4, 1, 3, 2] + ([5, 10, 15, 20] if b >= 2 else [0, 0, 0, 0])
    for lev in range(a):
        x = start5[lev] if lev < len(start5) else 0
        r5 += [x, x]
    r7 = ([1, 6, 2, 5, 3, 4] + [0] * n)[:n] if c >= 1 else [0] * n
    cur = show("start", a, b, c, r5, r7)
    best = cur
    for it in range(evals):
        s5, s7 = list(r5), list(r7)
        kind = rng.random()
        if kind < 0.4 and len(opt5) > 1:
            lev = rng.randrange(a); x = rng.choice(opt5); s5[2 * lev] = x; s5[2 * lev + 1] = x
        elif kind < 0.6 and len(opt5) > 1:
            i = rng.randrange(n); s5[i] = rng.choice(opt5)
        elif kind < 0.8 and len(opt7) > 1:
            i = rng.randrange(n); s7[i] = rng.choice(opt7)
        elif len(opt7) > 1:
            lev = rng.randrange(a); x = rng.choice(opt7); s7[2 * lev] = x; s7[2 * lev + 1] = (-x) % 7 if rng.random() < 0.5 else x
        else:
            i, j = rng.sample(range(n), 2); s5[i], s5[j] = s5[j], s5[i]
        if (s5, s7) == (r5, r7):
            continue
        L, items = build(a, b, c, s5, s7)
        ks, ko, per = Kpairs(L, items)
        if ks >= cur:
            if ks > cur:
                print("it %d: K_same %s = %.7f  r5=%s r7=%s" % (it, ks, float(ks), s5, s7), flush=True)
            r5, r7, cur = s5, s7, ks
    show("final", a, b, c, r5, r7)
    print("compare: prod over all odd primes of (1+kappa_p) =", PROD_ALL, "; the other text's value 9876481/8388608 =", 9876481 / 8388608)
