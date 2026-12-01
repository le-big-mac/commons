"""R1084: test of the step of Lemma S1084 that reads T12's Lemma N12: for twelve elements on a modulus prime to 3,
every signing of N' has sum +-10, or |N'| <= 6 (the kind N_7).  ASSERTED: |N'| <= 8; (all sums +-10) or |N'| <= 6.
usage: t_n12.py seed seconds"""
import sys, random, time
import numpy as np
import r1084lib as L

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed); t0 = time.time()
MODS = [5, 25, 35, 175, 55, 7, 49, 245, 385, 125, 65, 91]
sg = L.signs(12); sm = sg.sum(axis=1)
cnt = 0; hist = {}; other = 0; ex = {}
while time.time() - t0 < secs:
    n = rng.choice(MODS)
    r = rng.random()
    if r < 0.35 and n % 5 == 0:
        # one full group at 5 with given sizes, lifted at random
        sizes = rng.choice([(4, 2, 2, 2, 2), (4, 2, 2, 2, 2), (2, 2, 2, 2, 2), (3, 3, 2, 2, 2), (6, 2, 2, 1, 1), (4, 4, 2, 1, 1), (3, 1, 1, 1, 1), (6, 3, 1, 1, 1), (8, 1, 1, 1, 1), (7, 2, 1, 1, 1), (6, 2, 2, 2), (4, 4, 2, 2)])
        B = []
        reps = {}
        for c, s in enumerate(sizes):
            for _ in range(s):
                if c in reps and rng.random() < 0.7: B.append(rng.choice(reps[c]))
                else:
                    b = (c + 5 * rng.randrange(n // 5)) % n; reps.setdefault(c, []).append(b); B.append(b)
        while len(B) < 12: B.append(rng.randrange(n))
    elif r < 0.7:
        sup = [rng.randrange(n) for _ in range(rng.choice([5, 6, 7, 8, 9]))]
        B = [rng.choice(sup) for _ in range(12)]
    else:
        sup = [rng.randrange(n) for _ in range(6)]
        B = [b for b in sup for _ in (0, 1)]
    B = sorted(B)
    bad = np.zeros(4096, dtype=bool)
    for d in L.divisors(n):
        if d > 1: bad |= L.bad_at(B, d, sg)
    Np = bad & (sm != 0)
    k = int(Np.sum()); cnt += 1
    assert k <= 8, (n, B, k)
    s = sorted(set(abs(int(x)) for x in sm[Np]))
    assert s in ([], [10]) or k <= 6, (n, B, k, s)
    hist[k] = hist.get(k, 0) + 1
    if s not in ([], [10]):
        other += 1; ex.setdefault((k, tuple(s)), (n, B))
print('seed %d: %d multisets of twelve elements counted exactly, no assertion failed; |N\'| met: %s; with a signing of N\' of a sum other than +-10: %d' % (seed, cnt, ', '.join('%d: %d' % kv for kv in sorted(hist.items())), other))
for key in sorted(ex): print('   |N\'| = %d with the sums +-%s: Z_%d %s' % (key[0], list(key[1]), ex[key][0], ex[key][1]))
print('%d s' % (time.time() - t0))
