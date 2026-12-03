# Test (a): the counters against the plain count over all 2^m signings, random multisets of up to 16 elements.
# usage: python -B test_a.py SEED PER_MODULUS
import sys, random, time
import nlib

seed = int(sys.argv[1])
per = int(sys.argv[2])
rng = random.Random(seed)
moduli = [5, 7, 25, 35, 55, 175, 385, 65, 77, 49, 125, 455, 275, 1001, 105, 15, 11, 13, 245, 5005, 625, 875, 1925, 1225, 539, 343]
t0 = time.time()
tot = 0
nonzero = 0
fails = 0
by = {}
for n in moduli:
    L = nlib.part3(n)
    f = nlib.prime_factors(L)
    ps = sorted(f)
    cnt = 0
    nz = 0
    for it in range(per):
        m = rng.choice([6, 8, 10, 11, 12, 13, 14, 15, 16])
        kind = rng.choice([0, 1, 2, 2, 3, 3, 3, 3, 4, 5, 5])
        if kind == 0:
            B = [rng.randrange(n) for _ in range(m)]
        elif kind == 1:
            # pairs
            B = []
            while len(B) < m:
                x = rng.randrange(n)
                B += [x, x] if len(B) + 2 <= m else [x]
        elif kind == 2:
            # even list at a prime of n, random lifts
            p = rng.choice(ps)
            if m >= 2 * p:
                sizes = [2] * p
                for _ in range((m - 2 * p) // 2):
                    sizes[rng.randrange(p)] += 2
                B = [c + p * rng.randrange(n // p) for c in range(p) for _ in range(sizes[c])]
                B += [rng.randrange(n) for _ in range(m - len(B))]
            else:
                B = [rng.randrange(p) * (n // p) + rng.randrange(2) for _ in range(m)]
        elif kind == 3:
            # few distinct residues, structured: cosets of the subgroups of prime order, doubled
            B = []
            while len(B) < m:
                p = rng.choice(ps)
                x = rng.randrange(n)
                co = [(x + t * (n // p)) % n for t in range(p)]
                B += co
            B = B[:m]
        elif kind == 5:
            # cosets of subgroups of prime order, each element doubled or single, plus a few repeated elements
            B = []
            while len(B) < m - 2:
                p = rng.choice(ps)
                x = rng.randrange(n)
                co = [(x + t * (n // p)) % n for t in range(p)]
                B += co * rng.choice([1, 1, 2])
            B = B[:m]
            if B and len(B) < m:
                B += [rng.choice(B) for _ in range(m - len(B))]
            if len(B) > 16:
                B = B[:16]
        else:
            # small support
            sup = [rng.randrange(n) for _ in range(rng.randrange(2, 7))]
            B = [rng.choice(sup) for _ in range(m)]
        m = len(B)
        ref = nlib.brute(n, B)
        res, mult = nlib.to_resmult(B, n)
        v1 = nlib.count_vec(n, res, mult)
        try:
            v2 = nlib.count(n, res, mult)
        except AssertionError as ex:
            v2 = ('assert', str(ex))
        cnt += 1
        tot += 1
        if ref:
            nz += 1
            nonzero += 1
        if v1 != ref or v2 != ref:
            fails += 1
            print('FAIL n=%d B=%s plain=%d count_vec=%s count=%s' % (n, sorted(B), ref, v1, v2), flush=True)
    by[n] = (cnt, nz)
    print('modulus %5d: %4d multisets, %4d with N\' != 0, failures so far %d, %.1f s' % (n, cnt, nz, fails, time.time() - t0), flush=True)
print('TOTAL multisets %d, with N\' != 0: %d, failures: %d' % (tot, nonzero, fails))
