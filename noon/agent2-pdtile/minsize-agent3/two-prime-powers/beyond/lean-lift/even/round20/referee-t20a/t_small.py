# Referee's exhaustive tests on small moduli (all multisets up to rotation), exact counts by refcnt.bad_at:
#  Z_5 and Z_7 with twenty elements (Tool 1's numbers, "more than 1024 only heavy", 128 exactly at (4,4,4,2,2,2,2));
#  Lemma A15 (fifteen elements: Z_5 all, Z_25 built and random); Fact E14 (fourteen: Z_7 all; Z_49, Z_77, Z_91, Z_143, Z_1001).
import sys, time, random
from math import comb
import numpy as np
from refcnt import bad_at, divisors, sums

rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
secs = float(sys.argv[2]) if len(sys.argv) > 2 else 40


def compositions(n, k):
    if k == 1:
        yield (n,)
        return
    for a in range(n + 1):
        for rest in compositions(n - a, k - 1):
            yield (a,) + rest


def canon(c):
    return min(c[i:] + c[:i] for i in range(len(c)))


def formula(c):
    # one group of p classes: signings with p equal sums, outside F_0
    if min(c) == 0 or len({r % 2 for r in c}) != 1:
        return 0
    tot = 0
    for s in range(-min(c), min(c) + 1):
        if s != 0 and (s - c[0]) % 2 == 0:
            pr = 1
            for r in c:
                pr *= comb(r, (r + s) // 2)
            tot += pr
    return tot


def lay(c):
    return [t for t, r in enumerate(c) for _ in range(r)]


for p, m in ((5, 20), (7, 20), (5, 15), (7, 14)):
    S = sums(m)
    t0 = time.time()
    seen, vals, cnt = set(), {}, 0
    for c in compositions(m, p):
        cc = canon(c)
        if cc in seen:
            continue
        seen.add(cc)
        x = bad_at(lay(cc), p) & (S != 0)
        v = int(x.sum())
        assert v == formula(cc), (p, m, cc, v, formula(cc))
        cnt += 1
        key = tuple(sorted(cc, reverse=True))
        vals[key] = max(vals.get(key, 0), v)
        if (p, m) == (7, 14) and v:
            assert set(np.abs(S[x]).tolist()) == {14}, cc
    top = sorted(vals.items(), key=lambda t: -t[1])[:9]
    print("Z_%d, %d elements: all %d multisets up to rotation counted from the definition, each equal to the formula of the equal sums (%.0f s); largest:" % (p, m, cnt, time.time() - t0), top, flush=True)
    if (p, m) == (5, 20):
        assert [v for _, v in top[:7]] == [2050, 1920, 1800, 1792, 1680, 1680, 1584] and all(len([r for r in k if r % 2 == 0 and r]) == 5 for k, _ in top[:7])
        assert max(v for k, v in vals.items() if not (min(k) > 0 and all(r % 2 == 0 for r in k))) <= 1024
    if (p, m) == (7, 20):
        assert top[0] == ((4, 4, 4, 2, 2, 2, 2), 128) and top[1][1] == 120 and top[2][1] == 112 and top[3][1] <= 70
    if (p, m) == (5, 15):
        assert top[0] == ((11, 1, 1, 1, 1), 924) and top[1][1] == 756
    if (p, m) == (7, 14):
        assert top[0] == ((2,) * 7, 2) and top[1][1] == 0

# Lemma A15 on Z_25 and Z_125: at most 924 signings bad at a power of 5, at most one level has one
t0 = time.time(); k = 0; best = 0; two = 0
shapes = [(3, 3, 3, 3, 3), (11, 1, 1, 1, 1), (9, 3, 1, 1, 1), (5, 5, 3, 1, 1), (7, 5, 1, 1, 1), (5, 3, 3, 3, 1), (13, 2, 0, 0, 0), (15, 0, 0, 0, 0), (10, 5, 0, 0, 0), (5, 5, 5, 0, 0)]
while time.time() - t0 < secs:
    c = rng.choice(shapes)
    B = []
    for t, r in enumerate(c):
        k2 = rng.random()
        if k2 < .4 and r >= 5:
            d1 = lay(rng.choice([q for q in [(r - 4, 1, 1, 1, 1), (1, 1, 1, 1, 1), (3, 1, 1, 1, 1), (3, 3, 1, 1, 1), (2, 2, 2, 2, 2)] if sum(q) <= r and min(q) > 0]))
            d1 = d1 + [0] * (r - len(d1))
        elif k2 < .7:
            d1 = [rng.randrange(5) for _ in range(r)]
        else:
            d1 = [0] * r
        d2 = [rng.choice([0, 0, 1, 2, 3, 4]) for _ in range(r)] if rng.random() < .3 else [0] * r
        B += [t + 5 * a + 25 * b for a, b in zip(d1, d2)]
    lev = [int(bad_at(B, d).sum()) for d in (5, 25, 125)]
    u = bad_at(B, 5) | bad_at(B, 25) | bad_at(B, 125)
    assert int(u.sum()) <= 924, (B, lev)
    assert sum(1 for v in lev if v) <= 1, (B, lev)
    best = max(best, int(u.sum())); k += 1
print("Lemma A15 on Z_125: %d built and random multisets of fifteen in %.0f s; at most 924 and at most one level asserted; largest met %d" % (k, time.time() - t0, best), flush=True)

# Fact E14: fourteen elements at divisors prime to 15
S = sums(14)
t0 = time.time(); k = 0; hits = 0


def crt(res, mods):
    x, n = 0, 1
    for r, mm in zip(res, mods):
        while x % mm != r:
            x += n
        n *= mm
    return x


while time.time() - t0 < secs:
    kind = rng.choice(["49a", "49b", "77", "91", "143", "1001", "rand"])
    if kind == "49a":      # two groups (1^7), or a group and a deeper one
        n = 49; B = [7 * t for t in range(7)] + [rng.choice([1, 0]) + 7 * t for t in range(7)]
    elif kind == "49b":    # (2^7) at level 1 or 2, with noise
        n = 49; B = [7 * t * rng.choice([1, 1, 1, 0]) + rng.choice([0, 0, 0, 1]) for t in range(7) for _ in range(2)]
    elif kind == "77":     # a full group of 11 with a class of four, three, or outside elements; residues of 7 by pattern
        n = 77
        sizes = rng.choice([(4,), (3,), (), (2,), (2, 2)])
        B = []
        for t, r in enumerate(sizes):
            B += [crt((rng.choice([0, 1, 2, 3, 4, 5, 6]), t + 1), (7, 11)) for _ in range(r)]
        B += [crt((0, t % 11), (7, 11)) for t in range(len(sizes) + 1, 12)]
        while len(B) < 14:
            B.append(crt((rng.randrange(7), rng.choice([0, 1])), (7, 11)))
    elif kind == "91":
        n = 91
        B = [crt((rng.choice([0, 0, 0, 1]), t), (7, 13)) for t in range(13)] + [crt((rng.randrange(7), rng.choice([0, 1])), (7, 13))]
    elif kind == "143":
        n = 143
        B = [crt((rng.choice([0, 0, 1]), t), (11, 13)) for t in range(13)] + [crt((rng.randrange(11), rng.choice([0, 1])), (11, 13))]
    elif kind == "1001":
        n = 1001
        B = [crt((rng.choice([0, 0, 1, 2]), min(t, 10) if rng.random() < .7 else rng.randrange(11), t), (7, 11, 13)) for t in range(13)]
        B.append(rng.choice(B) if rng.random() < .5 else rng.randrange(1001))
    else:
        n = rng.choice([49, 77, 91, 343])
        pal = rng.sample(range(n), rng.choice([2, 7, 8, 11]))
        B = [rng.choice(pal) for _ in range(14)]
    B = B[:14]
    for d in divisors(n):
        if d > 1:
            x = bad_at(B, d) & (S != 0)
            if x.any():
                hits += 1
                assert set(np.abs(S[x]).tolist()) == {14}, (n, B, d)
    k += 1
print("Fact E14: %d built and random multisets of fourteen on Z_49, Z_77, Z_91, Z_143, Z_343, Z_1001 in %.0f s; asserted: outside F_0 only fourteen equal signs; (multiset, divisor) pairs with such signings: %d" % (k, time.time() - t0, hits), flush=True)
print("all assertions passed")
