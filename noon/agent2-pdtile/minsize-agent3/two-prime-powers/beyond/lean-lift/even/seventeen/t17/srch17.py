"""A short search for a multiset of seventeen elements with many bad signings (role T17): annealing on the exact
count (from the definition, all divisors), from starts drawn by the generators of the tests; every new best of a
start is also put through check17 (all assertions of the lemmas).  usage: srch17.py MODULUS SEED SECONDS"""
import sys, time, random, math
from test17 import *
def total(B, n):
    bv = badvecs(B, n); bad = None
    for d in bv: bad = bv[d] if bad is None else (bad | bv[d])
    return 2 * int(bad.sum())
def main(n, seed, secs):
    rng = random.Random(seed); t0 = time.time(); f = factor(n); primes = list(f)
    starts = 0; evals = 0; best_all = (0, None); bests = []
    while time.time() - t0 < secs:
        mode = rng.random()
        if mode < 0.5: B = random_tree_multiset(rng, 17, n, heavy_bias=rng.choice([0.5, 0.7, 0.9]))
        elif mode < 0.8 and n % 255255 == 0:
            B0, n0 = gen_near(rng); B = [crt([b % 255255, rng.randrange(n // 255255) if n > 255255 else 0], [255255, n // 255255]) if n > 255255 else b for b in B0]
        else: B = [rng.randrange(n) for _ in range(17)]
        cur = total(B, n); evals += 1; best = (cur, B[:]); starts += 1
        Tm = 30.0; stale = 0
        while stale < 60 and time.time() - t0 < secs:
            C = B[:]; i = rng.randrange(17); mv = rng.random()
            if mv < 0.5:      # change the residue of one element modulo one prime power
                p = rng.choice(primes); q = p ** f[p]; r = rng.randrange(q)
                C[i] = crt([r, C[i] % (n // q)], [q, n // q])
            elif mv < 0.75:   # copy the residue of another element modulo one prime power
                p = rng.choice(primes); q = p ** f[p]; j = rng.randrange(17)
                C[i] = crt([C[j] % q, C[i] % (n // q)], [q, n // q])
            elif mv < 0.9:    # exchange the residues of two elements modulo one prime power
                p = rng.choice(primes); q = p ** f[p]; j = rng.randrange(17)
                ci = crt([C[j] % q, C[i] % (n // q)], [q, n // q]); cj = crt([C[i] % q, C[j] % (n // q)], [q, n // q]); C[i], C[j] = ci, cj
            else: C[i] = rng.randrange(n)
            c = total(C, n); evals += 1
            if c >= cur or rng.random() < math.exp((c - cur) / Tm):
                if c > cur: stale = 0
                B, cur = C, c
            else: stale += 1
            Tm = max(1.0, Tm * 0.97)
            if cur > best[0]:
                best = (cur, B[:])
        r = check17(best[1], n, 'srch'); assert r['total'] == best[0]
        bests.append(best[0])
        if best[0] > best_all[0]: best_all = best
    assert best_all[0] <= 17394
    print('srch Z_%d seed %d: %d starts, %d exact counts; best count of each start, sorted: %s' % (n, seed, starts, evals, sorted(bests, reverse=True)[:12]), '...' if len(bests) > 12 else '')
    print('  best multiset:', best_all[1], 'with', best_all[0], 'bad signings; 3-split', split3(best_all[1], n)[1])
if __name__ == '__main__': main(int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]))
