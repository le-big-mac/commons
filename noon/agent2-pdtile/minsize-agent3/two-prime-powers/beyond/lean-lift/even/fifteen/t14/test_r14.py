"""T14.  Lemma R14 on multisets of fourteen elements built with TWO live levels of 5 (or of 7): the classes at the first level
all occupied, one class of five or more spread again at the second level; the other digits from small pools.  Asserted:
no signing (sum 0 included) is bad at a divisor d prime to 3 whose level of 5 (of 7) is live while a lower level is live.
Counts how many multisets had two live levels and how many pairs (multiset, divisor) were examined, so that the test is seen
not to be empty.  Exact (t14lib.badmasks).  usage: test_r14.py SEED SECONDS"""
import sys, time, random
from t14lib import badmasks, live_levels, v
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
done = 0; two5 = 0; two7 = 0; pairs = 0; fails = 0; shapes = {}
def comp(total, parts, least):
    while True:
        c = [least] * parts
        for _ in range(total - least * parts): c[rng.randrange(parts)] += 1
        return c
def build(p, n):
    a = v(p, n); other = n // p ** a
    least = rng.choice([1, 2, 2, 2]); sizes = comp(14, p, least) if least * p <= 14 else comp(14, p, 1)
    res = []
    for cls, k in enumerate(sizes):
        if k >= p and rng.random() < 0.8:          # spread again at level 2: all p second digits occupied
            dig = list(range(p)) + [rng.randrange(p) for _ in range(k - p)]
        elif rng.random() < 0.6: dig = [rng.randrange(p)] * k            # one subclass
        else:
            pool = rng.sample(range(p), rng.randint(1, 3)); dig = [rng.choice(pool) for _ in range(k)]
            if rng.random() < 0.5: dig = sorted(dig); dig = [dig[i - i % 2] for i in range(k)]     # pairs
        third = [0] * k if a < 3 or rng.random() < 0.6 else [rng.randrange(p) for _ in range(k)]
        res += [(cls + p * d + p * p * t) % p ** a for d, t in zip(dig, third)]
    q = p ** a; inv = pow(other, -1, q) if other > 1 else 0
    pool = rng.sample(range(other), rng.randint(1, min(3, other))) if other > 1 else [0]
    return [next(x for x in range(r, n, q) if x % other == o) for r, o in zip(res, [rng.choice(pool) for _ in range(14)])]
while time.time() - t0 < secs:
    p, n = rng.choice([(5, 25), (5, 125), (5, 175), (5, 275), (5, 875), (7, 49), (7, 245), (7, 343)])
    B = build(p, n); A, bm = badmasks(B, n); done += 1
    lv = live_levels(B, n, p)
    if len(lv) >= 2:
        if p == 5: two5 += 1
        else: two7 += 1
        key = (p, tuple(lv[min(lv)][0])); shapes[key] = shapes.get(key, 0) + 1
        for d, mk in bm.items():
            k = v(p, d)
            if d % 3 and k in lv and k > min(lv):
                pairs += 1
                if mk.any(): fails += 1; print('FAILURE', n, sorted(B), 'bad at', d, 'live levels', sorted(lv), flush=True)
print('seed %d: multisets %d; with two live levels of 5: %d, of 7: %d; pairs (multiset, divisor at a second live level) examined: %d; failures %d; seconds %.0f' % (seed, done, two5, two7, pairs, fails, time.time() - t0))
print('   structures of the first live level among them (prime, full groups: multisets), the most frequent: ' + '; '.join('%d %s: %d' % (k[0], list(k[1]), c) for k, c in sorted(shapes.items(), key=lambda kv: -kv[1])[:8]))
