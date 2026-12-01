# Referee: the criterion of point 1 against the definition.  A signing of a multiset B on Z_n (n odd, 3^j | n) is bad at
# 3^j if the cyclotomic polynomial of order 3^j divides the signed mask sum(sign_i * X^(b_i)), that is, if the mask
# vanishes at exp(2 pi i / 3^j).  Criterion: in every class modulo 3^(j-1) the three sums over its subclasses modulo 3^j
# are equal.  Compared on random multisets, every signing; and the number of bad signings against the product of E0.
# usage: criterion_check.py SEED N
import sys, random, math, cmath
from itertools import product
rng = random.Random(int(sys.argv[1])); N = int(sys.argv[2])
def e0(a, b, c):
    t = 0
    for u in range(-min(a, b, c), min(a, b, c) + 1):
        if (a - u) % 2 or (b - u) % 2 or (c - u) % 2: continue
        t += math.comb(a, (a + u) // 2) * math.comb(b, (b + u) // 2) * math.comb(c, (c + u) // 2)
    return t
cases = signings = differ = prod_differ = levels = 0
for _ in range(N):
    n = rng.choice([9, 27, 81, 45, 63, 135, 243, 189])
    m = rng.randint(2, 11)
    pool = [rng.randrange(n) for _ in range(rng.randint(2, 7))]
    B = [rng.choice(pool) if rng.random() < 0.8 else rng.randrange(n) for _ in range(m)]
    cases += 1
    j = 1
    while n % 3 ** j == 0:
        q = 3 ** (j - 1); zeta = cmath.exp(2j * cmath.pi / 3 ** j)
        vals = [zeta ** (b % 3 ** j) for b in B]
        nbad = 0
        for eps in product((1, -1), repeat=m):
            by_def = abs(sum(e * v for e, v in zip(eps, vals))) < 1e-9
            W = {}
            for e, b in zip(eps, B):
                W[b % (3 * q)] = W.get(b % (3 * q), 0) + e
            by_crit = all(W.get(t, 0) == W.get(t + q, 0) == W.get(t + 2 * q, 0) for t in range(q))
            signings += 1
            if by_def != by_crit: differ += 1
            nbad += by_crit
        pr = 1
        cl = {}
        for b in B: cl.setdefault(b % q, [0, 0, 0])[(b // q) % 3] += 1
        for sizes in cl.values(): pr *= e0(*sizes)
        levels += 1
        if pr != nbad: prod_differ += 1
        j += 1
print(f"CRITERION seed {sys.argv[1]}: multisets {cases} (2 to 11 elements, moduli 9, 27, 81, 243, 45, 63, 135, 189); (multiset, power of 3) pairs {levels}; signings tested {signings}; "
      f"criterion differs from 'the mask vanishes at a root of unity of order 3^j' in {differ}; number of bad signings differs from the product of E0 over the classes in {prod_differ}")
