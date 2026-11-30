# second look: Remark L7' for q = 5 (thirteen elements) and q = 7 (nineteen), with cofactors that may hold 3 (and 5):
# level 1 of q: classes (q,2^(q-1)); level 2: the q in q classes, each pair in one class (mostly).
# Counted exactly (cnt19): the signings bad at some d with q^2 || d, any cofactor; asserted: at most 2^q.
import sys, time, random
import numpy as np
import cnt19 as C

SEED, SECONDS = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(SEED)


def crt(resmods):
    x, M = 0, 1
    for r, m in resmods:
        t = ((r - x) * pow(M, -1, m)) % m
        x, M = x + M * t, M * m
    return x


def pool_res(m, mod, groups):
    """residues modulo mod, constant on each group of indices with probability 0.8, from a small pool"""
    pool = [rng.randrange(mod) for _ in range(rng.choice([1, 2, 3]))]
    res = [None] * m
    for g in groups:
        if rng.random() < 0.8:
            r = rng.choice(pool)
            for i in g:
                res[i] = r
        else:
            for i in g:
                res[i] = rng.choice(pool + [rng.randrange(mod)])
    return res


t0 = time.time()
stats = {}
while time.time() - t0 < SECONDS:
    q = rng.choice([5, 7, 7])
    m = 3 * q - 2
    groups = [list(range(q))] + [[q + 2 * k, q + 2 * k + 1] for k in range(q - 1)]
    others = [3] if q == 5 else [3, 5]
    ex = {p: rng.choice([1, 2]) for p in others}
    # the q-tree
    rq = [None] * m
    c2 = list(range(q))
    rng.shuffle(c2)
    for j, i in enumerate(groups[0]):
        rq[i] = 0 + q * c2[j]
    for k, g in enumerate(groups[1:]):
        a = rng.randrange(q)
        split_pair = rng.random() < 0.1
        for t, i in enumerate(g):
            rq[i] = (k + 1) + q * ((a + (t if split_pair else 0)) % q)
    mods = [(rq, q * q)] + [(pool_res(m, p ** ex[p], groups), p ** ex[p]) for p in others]
    n = 1
    for _, md in mods:
        n *= md
    B = [crt([(r[i], md) for r, md in mods]) for i in range(m)]
    divs = [d for d in C.divisors(n) if d % (q * q) == 0]
    sets = C.bad_sets(B, n, divs)
    z = C.union(sets, sets.keys(), 2 ** (m - 1))
    cnt = 2 * int(z.sum())
    assert cnt <= 2 ** q, ("Remark L7' fails", q, cnt, B, n)
    s = stats.setdefault(q, {"multisets": 0, "with signings": 0, "largest": 0, "with signings at a divisor that holds 3": 0,
                             "signings bad at a divisor with 3 and at none without": 0})
    s["multisets"] += 1
    s["with signings"] += cnt > 0
    s["largest"] = max(s["largest"], cnt)
    with3 = C.union(sets, [d for d in sets if d % 3 == 0], 2 ** (m - 1))
    no3 = C.union(sets, [d for d in sets if d % 3], 2 ** (m - 1))
    s["with signings at a divisor that holds 3"] += bool(with3.any())
    s["signings bad at a divisor with 3 and at none without"] = max(s["signings bad at a divisor with 3 and at none without"],
                                                                 2 * int((with3 & ~no3).sum()))
print("seed", SEED, "seconds", round(time.time() - t0), "no assertion failed;", stats)
print("counter: filtered", C.Stats.filtered, "verified exactly", C.Stats.verified, "false positives", C.Stats.false_pos)
