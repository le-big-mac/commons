# Referee: climbs for the largest |N'(B)| among multisets of twenty on Z_175 (and Z_875) that are NOT one full group
# with five even classes at a level of 5 ("not heavy").  Counts by refcnt.bad_at.  usage: t_climb.py SEED SECONDS
import sys, time, random
import numpy as np
from collections import Counter
from refcnt import bad_at, divisors, sums

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
OUT0 = sums(20) != 0


def heavy(B, amax):
    for a in range(1, amax + 1):
        if len({b % 5 ** (a - 1) for b in B}) == 1:
            c = Counter(b % 5 ** a for b in B)
            if len(c) == 5 and all(v % 2 == 0 for v in c.values()):
                return True
    return False


def nprime(B, n):
    u = np.zeros(1 << 20, dtype=bool)
    for d in divisors(n):
        if d > 1:
            u |= bad_at(B, d)
    return int((u & OUT0).sum())


def crt(x, y, m5):
    z = x % m5
    while z % 7 != y % 7:
        z += m5
    return z


def start(m5):
    def lay(sizes):
        return [t for t, s in enumerate(sizes) for _ in range(s)]
    kind = rng.choice(["mid", "mid", "two5", "tool", "rand"])
    if kind == "mid":
        sizes, R = rng.choice([((4, 4, 4, 4, 2), 2), ((6, 4, 4, 2, 2), 2), ((6, 6, 2, 2, 2), 2), ((8, 4, 2, 2, 2), 2), ((4, 4, 4, 2, 2), 4), ((4, 4, 4, 4, 3), 1)])
        r5 = [5 * t for t in lay(sizes)] + [1] * R
    elif kind == "two5":
        g = rng.choice([((11, 1, 1, 1, 1), (1, 1, 1, 1, 1)), ((9, 3, 1, 1, 1), (1, 1, 1, 1, 1)), ((9, 1, 1, 1, 1), (3, 1, 1, 1, 1)), ((7, 1, 1, 1, 1), (5, 1, 1, 1, 1)), ((2, 2, 2, 2, 2), (2, 2, 2, 2, 2))])
        r5 = [5 * t for t in lay(g[0])] + [1 + 5 * t for t in lay(g[1])]
    elif kind == "tool":
        r5 = rng.choice([[0] * 16 + [1, 2, 3, 4], [0] * 11 + [1] * 6 + [2, 3, 4], [0] * 12 + [1, 2, 3, 4] * 2])
    else:
        pal = rng.sample(range(25), 6)
        r5 = [rng.choice(pal) for _ in range(20)]
    r7 = lay(rng.choice([(4, 4, 4, 2, 2, 2, 2), (4, 4, 4, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2, 2), (14, 1, 1, 1, 1, 1, 1), (11, 4, 1, 1, 1, 1, 1), (9, 6, 1, 1, 1, 1, 1), (5, 5, 2, 2, 2, 2, 2)]))
    if kind != "tool":
        rng.shuffle(r7)
    return [crt(x, y, m5) for x, y in zip(r5, r7)]


t0 = time.time()
best = (0, None, None)
tops = Counter()
counts = climbs = 0
while time.time() - t0 < secs:
    m5 = rng.choice([25, 25, 125])
    n = m5 * 7
    B = start(m5)
    if heavy(B, 2 if m5 == 25 else 3):
        continue
    v = nprime(B, n); counts += 1
    stale = 0
    while stale < 30 and time.time() - t0 < secs:
        C = list(B)
        for _ in range(rng.choice([1, 1, 2])):
            j = rng.randrange(20)
            if rng.random() < .5:
                C[j] = crt(rng.choice([C[j] % m5, rng.randrange(m5), rng.choice(B) % m5, (C[j] + 5 * rng.randrange(5)) % m5]), C[j] % 7, m5) if rng.random() < .5 else crt(C[j] % m5, rng.randrange(7), m5)
            else:
                C[j] = rng.choice(B)
        if heavy(C, 2 if m5 == 25 else 3):
            continue
        w = nprime(C, n); counts += 1
        if w >= v:
            stale = 0 if w > v else stale + 1
            B, v = C, w
        else:
            stale += 1
    climbs += 1
    tops[v] += 1
    if v > best[0]:
        best = (v, n, sorted(B))
        print("  %d s: %d on Z_%d %s" % (time.time() - t0, v, n, sorted(B)), flush=True)
print("climbs seed %d: %d climbs, %d counts in %.0f seconds; the largest |N'| met among multisets that are not heavy: %d on Z_%d %s" % (seed, climbs, counts, time.time() - t0, best[0], best[1], best[2]))
print("   ends of the climbs (value: number), the eight largest:", sorted(tops.items(), reverse=True)[:8])
