"""Test of the formula and of the gap used in Statement C4:
for a decoration E of r elements on Z_M and a prime p | M (p^2 not dividing M), with n_t the number of elements = t (mod p),
   A_p := P(v_p(E) new at p, v_p != r mod 2)  =  sum over odd u of prod_{t=1}^{p-1} P_{n_t}(u)       (formula)
   and A_p = f_p if n_1 = ... = n_(p-1) = 1, and A_p <= (3/4) f_p otherwise.                           (gap)
The left side by all signings (bf.py), the right side by binomials.  usage: test_c5.py seed seconds"""
import sys, time, random, itertools
from math import comb
from fractions import Fraction as Fr
from bf import values, prime_factors, BIG
def Pn(n, u):
    if (n - u) % 2 or abs(u) > n: return Fr(0)
    return Fr(comb(n, (n + u) // 2), 2**n)
def formula(ns):
    return sum((Fr(1) if False else __prod([Pn(n, u) for n in ns])) for u in range(-max(ns) - 1, max(ns) + 2) if u % 2)
def __prod(xs):
    x = Fr(1)
    for y in xs: x *= y
    return x
def main(seed, secs):
    rng = random.Random(seed); t0 = time.time(); n = 0; cases = 0; pos = 0; eq = 0; fails = []; largest_non = {}
    # (a) the gap by the formula alone: every vector of odd sizes in {1,3,5,7,9} for p = 5, 7
    for p in (5, 7):
        fp = Fr(1, 2**(p - 2)); mx = Fr(0)
        for ns in itertools.combinations_with_replacement((1, 3, 5, 7, 9), p - 1):
            a = formula(ns)
            if all(x == 1 for x in ns):
                if a != fp: fails.append(("singles", p, ns))
            else:
                mx = max(mx, a)
                if a > Fr(3, 4) * fp: fails.append(("gap", p, ns))
        print(f"p = {p}: by the formula, over all odd sizes in {{1,3,5,7,9}}: singles give f_p; the largest other value is {mx} = {mx / fp} f_p")
    # (b) the formula against all signings
    mods = [5, 7, 11, 13, 35, 55, 65, 77, 385, 15, 21, 105]
    while time.time() - t0 < secs:
        M = rng.choice(mods); r = rng.randint(1, 13 if M < 100 else 11)
        mode = rng.randrange(4)
        if mode == 0: E = [rng.randrange(M) for _ in range(r)]
        elif mode == 1:
            p = rng.choice(prime_factors(M)); E = [(M // p) * t for t in range(1, p)]
            for _ in range(rng.randint(0, 3)):
                w = rng.randrange(3)
                if w == 0: E.append(rng.randrange(M))
                elif w == 1: E.append(rng.choice(E))
                else: E[rng.randrange(len(E))] = rng.randrange(M)
            E = E[:13]
        elif mode == 2:
            p = rng.choice(prime_factors(M)); E = [rng.choice([t, t + p * rng.randrange(M // p)]) % M for t in range(1, p)] + [p * rng.randrange(M // p) for _ in range(rng.randint(0, 2))]
            E = E[:13]
        else:
            pool = rng.sample(range(M), min(M, rng.randint(2, 5))); E = [rng.choice(pool) for _ in range(r)]
        r = len(E); v = values(M, E); N = len(v[1]); n += 1
        for p in prime_factors(M):
            if M % (p * p) == 0: continue
            A = Fr(int(((v[p] != BIG) & (v[p] != v[1]) & ((v[p] - r) % 2 != 0)).sum()), N)
            ns = [sum(1 for b in E if b % p == t) for t in range(1, p)]
            F = formula(ns) if all(ns) else Fr(0)
            fp = Fr(1, 2**(p - 2)); cases += 1; pos += A > 0
            if A != F: fails.append(("formula", M, E, p, A, F))
            if all(x == 1 for x in ns):
                eq += 1
                if A != fp: fails.append(("singles", M, E, p))
            elif A > Fr(3, 4) * fp: fails.append(("gap", M, E, p))
            else:
                if A > largest_non.get(p, Fr(0)): largest_non[p] = A
    print(f"seed {seed}: {n} decorations, {cases} pairs (decoration, prime): A_p by all signings equals the formula; positive in {pos}; singles (A_p = f_p) in {eq}")
    print("  largest A_p / f_p met without singles:", {p: str(a * 2**(p - 2)) for p, a in sorted(largest_non.items())})
    print(f"  FAILURES: {len(fails)}"); [print("   ", x) for x in fails[:10]]
if __name__ == "__main__":
    main(int(sys.argv[1]), float(sys.argv[2]))
