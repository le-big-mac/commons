# Referee b, for part E4 (mine, not the text's): twenty-two elements on moduli prime to 3.
# Asserted on exact counts: if N_7 outside F_0 has more than 2796 signings, then no signing outside F_0 is bad at a
# power of 5 and the classes at 5 are (18,1,1,1,1) or (13,6,1,1,1); a multiset that is not heavy has |N'| <= 7328.
import sys, random, time
import numpy as np
from cnt_b import *

HEAVY = [(6, 4, 4, 4, 4), (6, 6, 4, 4, 2), (8, 4, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (8, 8, 2, 2, 2), (10, 4, 4, 2, 2),
         (10, 6, 2, 2, 2), (12, 4, 2, 2, 2), (14, 2, 2, 2, 2)]
S7 = [(16, 1, 1, 1, 1, 1, 1), (13, 4, 1, 1, 1, 1, 1), (11, 6, 1, 1, 1, 1, 1), (11, 4, 3, 1, 1, 1, 1), (14, 3, 1, 1, 1, 1, 1),
      (9, 8, 1, 1, 1, 1, 1), (9, 5, 4, 1, 1, 1, 1), (12, 5, 1, 1, 1, 1, 1), (4, 4, 4, 4, 2, 2, 2), (10, 2, 2, 2, 2, 2, 2)]
fails = []
def check(cond, msg, B, n):
    if not cond:
        fails.append((msg, list(B), n))
        print("FAIL", msg, B, n, flush=True)

def analyse(B, n, stats):
    m = 22
    divs = [d for d in divisors(n) if d % 3 != 0]
    F0 = None
    Nall = np.zeros(1 << m, dtype=bool); N5 = Nall.copy(); N7 = Nall.copy()
    for d in divs:
        b = bad_at(B, d)
        if d == 1:
            F0 = b
            continue
        Nall |= b
        if all(live(B, p, a) for p, a in factorize(d)):
            q = factorize(d)[-1][0]
            if q == 5:
                N5 |= b
            if q == 7:
                N7 |= b
    Np = Nall & ~F0
    n5, n7, npr = int((N5 & ~F0).sum()), int((N7 & ~F0).sum()), int(Np.sum())
    i5, s5 = one_full_group(B, n, 5)
    heavy = s5 in HEAVY
    check(n7 <= 3466, "N22 C22 (7)", B, n)
    if n7 > 2796:
        stats["n7>2796"] = stats.get("n7>2796", 0) + 1
        stats.setdefault("values of n7 above 2796", set()).add(n7)
        check(n5 == 0, "E4: N_5 outside F_0 not empty with %d at 7" % n7, B, n)
        check(s5 in ((18, 1, 1, 1, 1), (13, 6, 1, 1, 1)), "E4: classes at 5 " + str(s5), B, n)
        stats.setdefault("structures at 5", set()).add(s5)
    if n7 in (2796, 2772):
        k = "n7 = %d, N_5 not empty: %s" % (n7, n5 > 0)
        stats[k] = stats.get(k, 0) + 1
    if not heavy:
        check(npr <= 7328, "E4: not heavy with |N'| = %d > 7328" % npr, B, n)
        stats["not heavy"] = stats.get("not heavy", 0) + 1
        stats["not heavy: max N'"] = max(stats.get("not heavy: max N'", 0), npr)
        if n5 > 0:
            stats["not heavy, N_5 not empty: max N_7"] = max(stats.get("not heavy, N_5 not empty: max N_7", 0), n7)
            stats["not heavy, N_5 not empty: max N'"] = max(stats.get("not heavy, N_5 not empty: max N'", 0), npr)
    else:
        stats["heavy"] = stats.get("heavy", 0) + 1
        stats["heavy: max N_7"] = max(stats.get("heavy: max N_7", 0), n7)
    stats["count"] = stats.get("count", 0) + 1

def gen(rng):
    n = rng.choice([35, 35, 35, 175, 245])
    order = list(range(22))
    st = rng.choice(S7[:8] if rng.random() < 0.85 else S7)
    ds = rng.sample(range(7), len(st))
    d7 = [0] * 22
    pos = 0
    subs = []
    for s, d in zip(st, ds):
        for k in order[pos:pos + s]:
            d7[k] = d
        subs.append(order[pos:pos + s])
        pos += s
    singles = [u[0] for u in subs if len(u) == 1]
    big = [k for k in order if k not in singles]
    c = rng.randrange(5)
    others = [d for d in range(5) if d != c]
    d5 = [c] * 22
    mode = rng.choice(["one", "one", "x", "bias", "heavy"])
    if mode == "x" and len(subs[0]) < 9:
        mode = "bias"
    if mode == "one":
        cands = [u for u in subs if len(u) >= 4]
        pick = rng.sample(rng.choice(cands), 4) if cands and rng.random() < 0.8 else rng.sample(big, 4)
        for k, d in zip(pick, others):
            d5[k] = d
    elif mode == "x":
        # the large subclass with one single element as a full group of 5 with given sizes
        T = subs[0]
        tot = len(T) + 1
        sizes = list(rng.choice([(tot - 4, 1, 1, 1, 1), (tot - 6, 3, 1, 1, 1), (tot - 8, 5, 1, 1, 1), (tot - 8, 3, 3, 1, 1)]))
        digs = rng.sample(range(5), 5)
        j0 = rng.randrange(5)
        sizes[j0] -= 1
        tb = T[:]
        rng.shuffle(tb)
        pos = 0
        for s, d in zip(sizes, digs):
            for k in tb[pos:pos + s]:
                d5[k] = d
            pos += s
        for k in order:
            if k not in T:
                d5[k] = digs[j0]
    elif mode == "bias":
        for k in big:
            if rng.random() < 0.3:
                d5[k] = rng.randrange(5)
    else:
        lst = rng.choice(HEAVY + [(4, 4, 4, 4, 4, 2), (5, 5, 4, 4, 4), (7, 5, 4, 4, 2), (16, 2, 2, 1, 1)])
        o5 = order[:]
        rng.shuffle(o5)
        digs = rng.sample(range(5), min(5, len(lst)))
        pos = 0
        for s, d in zip(lst, digs + digs):
            for k in o5[pos:pos + s]:
                d5[k] = d
            pos += s
    if rng.random() < 0.35:
        k = rng.randrange(22); d5[k] = rng.randrange(5)
    if rng.random() < 0.15:
        k = rng.randrange(22); d7[k] = rng.randrange(7)
    res = {}
    if n % 25 == 0:
        cc = rng.randrange(5); res[25] = [cc + 5 * d for d in d5]
    else:
        res[5] = d5
    if n % 49 == 0:
        cc = rng.randrange(7); res[49] = [cc + 7 * d for d in d7]
    else:
        res[7] = d7
    B = []
    for k in range(22):
        x = 0
        for q in res:
            Mq = n // q
            x += res[q][k] * Mq * pow(Mq, -1, q)
        B.append(x % n)
    return B, n

if __name__ == "__main__":
    seed = int(sys.argv[1]); budget = float(sys.argv[2])
    rng = random.Random(seed)
    stats = {}
    t0 = time.time()
    while time.time() - t0 < budget:
        B, n = gen(rng)
        analyse(B, n, stats)
    print("seed", seed, "seconds", round(time.time() - t0, 1))
    for k, v in sorted(stats.items(), key=lambda t: str(t[0])):
        print("   ", k, ":", v)
    print("FAILURES:", len(fails))
    for x in fails[:20]:
        print("  ", x)
