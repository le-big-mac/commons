"""Decorations with a planted relation at a divisor d, so that v_d exists for some signing and is, as a rule, new:
for d | L, in each of 1 to 3 cells (the zero cell among them) a vector kappa = sum of a few 'cycles' (+1 or -1 on a
coset of the subgroup of order p of Z_g, g = rad(d), for primes p of d); the decoration gets |kappa_y| elements at the
place y of the cell (sometimes two more), none at the place 0 of the zero cell.  All tests of test_lemma.test are run
on each decoration (every divisor of L).   usage: test_planted.py SEED N"""
import sys, random
from dec import prime_factors, rad, divisors
import test_lemma as T
def planted(L, rng, rmax):
    ds = [d for d in divisors(L) if d > 1]
    for _ in range(200):
        d = rng.choice(ds) if rng.random() < 0.3 else rng.choice([x for x in ds if len(prime_factors(x)) > 1] or ds)
        g = rad(d); d0 = d // g; pf = prime_factors(d)
        cs = [0] + rng.sample(range(1, d0), min(d0 - 1, rng.choice([0, 0, 0, 1, 1, 2]))) if d0 > 1 else [0]
        D = []
        for c in cs:
            kap = [0] * g
            primes_here = pf if (c == 0 or rng.random() < 0.5) else rng.sample(pf, rng.randint(1, len(pf)))
            for p in primes_here:
                if c == 0 and rng.random() < 0.15: continue
                for _ in range(rng.choice([1, 1, 1, 2])):
                    y0 = 0 if (c == 0 and rng.random() < 0.7) else rng.randrange(g); sgn = rng.choice([1, -1])
                    for t in range(p): kap[(y0 + (g // p) * t) % g] += sgn
            for y in range(g):
                if c == 0 and y == 0: continue
                n = abs(kap[y]) + (2 if rng.random() < 0.06 else 0)
                b = (c + d0 * y) % d
                for _ in range(n): D.append((b + d * rng.randrange(L // d)) % L)
        if 2 <= len(D) <= rmax: return sorted(D)
    return None
if __name__ == '__main__':
    seed = int(sys.argv[1]); N = int(sys.argv[2]); rng = random.Random(seed)
    for L, rmax in [(15, 14), (21, 14), (35, 14), (45, 13), (63, 13), (75, 13), (105, 13), (135, 12), (225, 12), (315, 12), (165, 12), (1155, 11)]:
        seen = set(); before = dict(T.ST)
        for _ in range(N):
            D = planted(L, rng, rmax)
            if D is None or tuple(D) in seen: continue
            seen.add(tuple(D)); T.test(L, D)
        print(f"planted Z_{L}: {len(seen)} decorations; composite pairs with a new value: {T.ST['comp_pos'] - before['comp_pos']}; with P(v_d exists) equal to the bound (all d): {T.ST['eqC'] - before['eqC']}", flush=True)
    print("counts:", T.ST)
    for kk, (v, where) in T.MAXK.items(): print(f"largest K_same, {kk}: {v} = {float(v):.6f} at {where}")
