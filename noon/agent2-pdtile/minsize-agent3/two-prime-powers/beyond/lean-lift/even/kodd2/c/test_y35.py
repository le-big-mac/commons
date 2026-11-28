"""Step 4 of Statement C2 at a divisor pq with p, q >= 5, on decorations built to have a new value of the other parity
there: E on Z_pq (pq = 35, 55), A = P(v_pq new at pq, v_pq != r mod 2) against f_p f_q / 2 (the text's Lemma Y).
All signings (bf.py).  usage: test_y35.py seed seconds"""
import sys, time, random
from fractions import Fraction as Fr
from bf import values, BIG
def crt(s, t, p, q): return next(x for x in range(p * q) if x % p == s and x % q == t)
def main(seed, secs):
    rng = random.Random(seed); t0 = time.time(); n = pos = 0; fails = []; best = {}
    while time.time() - t0 < secs:
        p, q = rng.choice([(5, 7), (5, 11), (7, 5), (11, 5)]); M = p * q; mode = rng.randrange(7); E = []
        if mode >= 5:
            # structure (II) of the text's Lemma Y: a full row s0 of single elements (sum u odd), a full column t1 of double
            # elements (sum w even), the crossing with 1 or 3 elements, the place (0,0) left out; then changed a little half the time
            if p * q == 55 and p == 11: p, q = 5, 11; M = 55
            s0 = rng.randrange(p); t1 = rng.randrange(q)
            if rng.random() < 0.5 or q > 7:      # singles along the row (q - 1 or q - 2 of them), doubles down the column
                E = [crt(s0, t, p, q) for t in range(q) if t != t1] + 2 * [crt(s, t1, p, q) for s in range(p) if s != s0]
            else:                                # doubles along the row, singles down the column
                E = 2 * [crt(s0, t, p, q) for t in range(q) if t != t1] + [crt(s, t1, p, q) for s in range(p) if s != s0]
            E += rng.choice([1, 3]) * [crt(s0, t1, p, q)]
            if mode == 6 and rng.random() < 0.7: E[rng.randrange(len(E))] = rng.randrange(M)
            E = [x for x in E if x % M != 0]
            if len(E) > 17: continue
        if mode == 0:                                   # a row and a column of the grid
            s0 = rng.randrange(p); t1 = rng.randrange(q)
            E = [crt(s0, t, p, q) for t in range(q) if rng.random() < 0.9] + [crt(s, t1, p, q) for s in range(p) if rng.random() < 0.9]
        elif mode == 1:                                 # the singles of both primes, changed a little
            E = [q * s % M for s in range(1, p)] + [p * t % M for t in range(1, q)]
            for _ in range(rng.randint(0, 2)): E[rng.randrange(len(E))] = rng.randrange(M)
        elif mode == 2:                                 # two blocks
            a = rng.sample(range(p), rng.randint(1, 2)); b = rng.sample(range(q), rng.randint(1, 3))
            E = [crt(s, t, p, q) for s in a for t in b] + [crt(s, t, p, q) for s in range(p) if s not in a for t in range(q) if t not in b and rng.random() < 0.25]
        elif mode == 3: E = [rng.randrange(M) for _ in range(rng.randint(4, 13))]
        elif mode == 4:                                 # a row and a column with a doubled element
            s0 = rng.randrange(p); t1 = rng.randrange(q)
            E = [crt(s0, t, p, q) for t in range(q)] + [crt(s, t1, p, q) for s in range(p) if s != s0]
            E.append(rng.choice(E))
        E = [x for x in E if x % M != 0] if mode >= 5 else [x for x in E if x % M != 0][:14]
        if len(E) < 2: continue
        r = len(E); v = values(M, E); N = len(v[1])
        new = (v[M] != BIG) & (v[M] != v[p]) & (v[M] != v[q]) & ((v[M] - r) % 2 != 0)
        A = Fr(int(new.sum()), N); bd = Fr(1, 2**(p + q - 3)); n += 1; pos += A > 0
        if A > bd: fails.append((M, E, A))
        if A > best.get(M, (Fr(0), None))[0]: best[M] = (A, E)
    print(f"seed {seed}: {n} decorations on Z_35 and Z_55 (2 to 17 elements): a new value of the other parity at pq with positive probability in {pos}")
    for M in sorted(best): print(f"  Z_{M}: largest A = {best[M][0]} at {best[M][1]}; the bound f_p f_q / 2 = {Fr(1, 2**(sum({35: (5, 7), 55: (5, 11)}[M]) - 3))}")
    print(f"  FAILURES: {len(fails)}"); [print("   ", x) for x in fails[:10]]
if __name__ == "__main__":
    main(int(sys.argv[1]), float(sys.argv[2]))
