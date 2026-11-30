# Copy B: T18's Lemma N18 (|N'| <= 544 for eighteen elements at divisors prime to 3) and T19's Lemma C18 (2412)
# against exact counts with my counter, on built multisets of eighteen elements on moduli prime to 3
# (Z_35, Z_175, Z_245, Z_385).  usage: fb_n18.py SEED SECONDS.  ASSERTS |N'| <= 544 in every multiset.
import sys, time, random
import numpy as np
import fb_count as fc
def parts_even(total, k, rng):
    # k sizes, mostly even, adding up to total
    while True:
        s = [rng.choice([0, 2, 2, 4, 4, 6, 1, 3]) for _ in range(k)]
        if sum(s) == total:
            return s
def build(n, rng):
    ps = []
    if n % 25 == 0: ps.append((25, 5))
    elif n % 5 == 0: ps.append((5, 5))
    if n % 49 == 0: ps.append((49, 7))
    elif n % 7 == 0: ps.append((7, 7))
    if n % 11 == 0: ps.append((11, 11))
    res = []
    for q, p in ps:
        sizes = parts_even(18, p, rng)
        r = []
        for cls, k in enumerate(sizes):
            for i in range(k):
                if q == p: r.append(cls)
                else: r.append(cls + p * rng.choice([0, 0, 1, rng.randrange(p)]))
        rng.shuffle(r)
        if rng.random() < 0.7:
            # keep pairs together: sort then pair up
            r.sort(); idx = list(range(0, 18, 2)); rng.shuffle(idx)
            r = [v for i in idx for v in (r[i], r[i + 1])]
        res.append((q, r))
    B = []
    for i in range(18):
        x = [v for v in range(n) if all(v % q == r[i] for q, r in res)][0]
        B.append(x)
    return B
if __name__ == "__main__":
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
    met = {}; best = (0, None, None); n_done = 0
    while time.time() - t0 < secs:
        n = rng.choice([35, 35, 35, 175, 245, 385])
        B = build(n, rng)
        bs = fc.bad_sets(B, n)
        N = np.zeros(1 << 17, bool)
        for d, s in bs.items(): N |= s
        npr = 2 * int((N & ~bs[1]).sum())
        assert npr <= 544, (n, B, npr)
        n_done += 1; met[n] = met.get(n, 0) + 1
        if npr > best[0]: best = (npr, n, sorted(B))
    print("seed", seed, ": multisets of eighteen elements counted exactly:", n_done, "by modulus:", sorted(met.items()),
          "; largest |N'| met:", best, "; asserted in each: |N'| <= 544; no assertion failed")
