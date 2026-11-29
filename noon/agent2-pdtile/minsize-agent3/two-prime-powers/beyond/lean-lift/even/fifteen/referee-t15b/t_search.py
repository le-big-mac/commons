# A search aimed at 4656 or more bad signings of fifteen elements: hill-climbing on the exact count
# (every divisor of the modulus, from the definition through rb.mask; first sign fixed, count doubled).
# usage: t_search.py seed seconds out
import sys, time, json, random
import numpy as np
import rb
seed = int(sys.argv[1]); secs = float(sys.argv[2]); out = sys.argv[3]
rng = random.Random(seed)
SH = rb.SIG(15)[: 1 << 14]          # the signings with last sign +
def count(B, n):
    tot = np.zeros(1 << 14, bool)
    for d in rb.divisors(n):
        tot |= rb.mask(B, d, SH)
    return 2 * int(tot.sum())
BR = [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 9240, 10010, 14805, 12375]
assert count(BR, 15015) == 4654
L3 = [[13,1,1],[13,1,1],[13,2],[11,3,1],[9,3,3],[5,5,5],[10,5],[7,7,1],[11,2,2],[9,5,1],[12,3],[7,5,3]]
L5 = [[11,1,1,1,1],[11,1,1,1,1],[9,3,1,1,1],[7,5,1,1,1],[10,2,1,1,1],[7,2,2,2,2],[5,4,2,2,2],[3,3,3,3,3],[15]]
L7 = [[9,1,1,1,1,1,1],[9,1,1,1,1,1,1],[7,3,1,1,1,1,1],[8,2,1,1,1,1,1],[6,4,1,1,1,1,1],[3,2,2,2,2,2,2],[15]]
L11 = [[5]+[1]*10,[5]+[1]*10,[3,3]+[1]*9,[4,2]+[1]*9,[15]]
L13 = [[3]+[1]*12,[3]+[1]*12,[2,2]+[1]*11,[15]]
LL = {3: L3, 5: L5, 7: L7, 11: L11, 13: L13}
MODS = [15015]*5 + [45045, 75075, 105105, 135135, 225225, 3465, 4725, 11025, 10395, 17325, 5775, 1155, 315, 1575, 945, 525, 2205, 14175, 33075, 51975]
def start(rng):
    r = rng.random()
    if r < 0.3:
        n = 15015
        return rb.perturb(BR, n, rng, rng.choice([2, 3, 4, 6])), n, "near the brief's multiset"
    n = rng.choice(MODS)
    cl = {}
    for p, _ in rb.factor(n):
        cl[p] = rb.rand_classes(15, rng.choice(LL[p]), rng) if rng.random() < 0.85 else None
    return rb.build(n, 15, cl, rng), n, "layouts"
def move(B, n, rng):
    f = rb.factor(n); mods = [p ** a for p, a in f]
    B = list(B)
    t = rng.randrange(15)
    p, a = rng.choice(f); q = p ** a
    r = rng.random()
    if r < 0.5:
        new = B[rng.randrange(15)] % q                      # join another element's class
    elif r < 0.8 and a > 1:
        k = rng.randrange(a)                                # change one digit
        new = (B[t] % q + rng.randrange(1, p) * p ** k) % q
    else:
        new = rng.randrange(q)
    B[t] = rb.crt([new if pp == p else B[t] % (pp ** aa) for pp, aa in f], mods)
    return B
t0 = time.time()
evals = 0; climbs = 0; best = 0; bestB = None; found = []
ends = {}; by_start = {}
while time.time() - t0 < secs:
    B, n, kind = start(rng)
    c = count(B, n); evals += 1; stale = 0
    while stale < 120 and time.time() - t0 < secs:
        B2 = move(B, n, rng)
        c2 = count(B2, n); evals += 1
        if c2 > 4654:
            found.append((c2, B2, n))
        if c2 >= c:
            stale = 0 if c2 > c else stale + 1
            B, c = B2, c2
        else:
            stale += 1
    climbs += 1
    ends[c] = ends.get(c, 0) + 1
    by_start[kind] = max(by_start.get(kind, 0), c)
    if c > best:
        best, bestB = c, (B, n)
res = dict(seed=seed, seconds=round(time.time() - t0, 1), evaluations=evals, climbs=climbs, best=best, best_multiset=bestB,
           above_4654=found, ends_of_climbs=dict(sorted(ends.items(), reverse=True)[:12]), best_by_start=by_start)
json.dump(res, open(out, "w"), indent=1)
print(json.dumps(res))
