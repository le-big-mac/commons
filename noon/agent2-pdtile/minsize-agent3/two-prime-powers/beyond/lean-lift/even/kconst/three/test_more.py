"""Further tests of result.md (exact; kmult.analyse computes K from the definition).

 C    Proposition C: for chains with every top class on one residue, p = 3, 5, 7 and random class sizes,
      K_same - 1 = e_1 + z_1 (e_2 + z_2 (...)) against kmult; and the pairs: 1 + kappa_p (1 - 2^(-(p-1)k)).
 COR2 Corollary 2 on moduli with several primes (overlay): for random decorations on Z_L, L = 15, 45, 105, 135, 315,
      the values credited to the divisors 3^i by kmult add up to at most K_same(D mod 3^a) - 1, which is < 1/6
      (kmult credits a value to the smallest divisor at which it is met, so the credited sum can only be smaller).
 O    the overlay term at 3q (section 6): pairs at two residues = 1, 2 mod 3 in one class A mod q, a pair = 0 mod 3
      in every other nonzero class mod q: K_same = 1 + 1/8 + 2 4^(-(q-1)) + 2 4^(-q), q = 5, 7, 11.
 G    the number prod_p (1 + kappa_p).
usage: test_more.py seed count
"""
import sys, random
from fractions import Fraction as F
from math import comb
from kmult import analyse


def P(n, w):
    if (n + w) % 2 or abs(w) > n:
        return F(0)
    return F(comb(n, (n + w) // 2), 2 ** n)


def chain_formula(p, sizes):
    """sizes[j][t-1] = n_(j+1, t); returns K_same - 1 by Proposition C"""
    val = F(0)
    for layer in reversed(sizes):
        e = F(0)
        for w in range(-max(layer), max(layer) + 1):
            if w != 0 and w % 2 == 0:
                x = F(1)
                for n in layer:
                    x *= P(n, w)
                e += x
        z = F(1)
        for n in layer:
            z *= P(n, 0)
        val = e + z * val
    return val


if __name__ == '__main__':
    seed = int(sys.argv[1]); count = int(sys.argv[2])
    rng = random.Random(seed)
    nC = 0
    for _ in range(count):
        p = rng.choice((3, 3, 5, 7))
        k = rng.randint(1, {3: 4, 5: 2, 7: 2}[p])
        while True:
            sizes = [[rng.choice((0, 2, 2, 2, 4, 1, 3)) for _ in range(p - 1)] for _ in range(k)]
            st = 1
            for layer in sizes:
                for n in layer:
                    st *= n + 1
            if st <= 300000 and sum(map(sum, sizes)) <= 40:
                break
        D = [(t * p ** j, sizes[j][t - 1]) for j in range(k) for t in range(1, p) if sizes[j][t - 1]]
        if rng.random() < 0.3:
            D.append((0, rng.randint(1, 3)))                    # elements = 0 as well
        ks = analyse(p ** k, D)[0] if D else F(1)
        assert ks - 1 == chain_formula(p, sizes), (p, sizes, ks)
        nC += 1
    for p, kmax in ((3, 6), (5, 3), (7, 2)):
        kap = F(2, 4 ** (p - 1)) / (1 - F(1, 2 ** (p - 1)))
        for k in range(1, kmax + 1):
            D = [(t * p ** j, 2) for j in range(k) for t in range(1, p)]
            ks = analyse(p ** k, D)[0]
            assert ks == 1 + kap * (1 - F(1, 2 ** ((p - 1) * k))), (p, k, ks)
            nC += 1
    print(f"C: {nC} chains, Proposition C agrees with the definition")
    n2 = 0; big = F(0)
    for _ in range(count):
        L = rng.choice((15, 45, 105, 135, 315))
        a = 0
        while L % 3 ** (a + 1) == 0:
            a += 1
        r = rng.randint(2, 12)
        style = rng.random()
        if style < 0.4:
            D = [rng.randrange(L) for _ in range(r)]
        else:
            pool = [rng.randrange(L) for _ in range(rng.randint(2, 6))]
            D = []
            while len(D) < r - 1:
                b = rng.choice(pool); D += [b, b]
        ks, ko, per = analyse(L, [(b, 1) for b in D])
        credited = sum(per.get(3 ** i, (F(0), F(0)))[0] for i in range(1, a + 1))
        k3 = analyse(3 ** a, [(b % 3 ** a, 1) for b in D])[0]
        assert credited <= k3 - 1 < F(1, 6), (L, D, credited, k3)
        big = max(big, credited)
        n2 += 1
    print(f"COR2: {n2} decorations on Z_15, 45, 105, 135, 315: no failure; largest sum credited to the powers of 3: {big} = {float(big):.6f}")
    for q in (5, 7, 11):
        L = 3 * q
        A = 1
        x1 = next(x for x in range(L) if x % 3 == 1 and x % q == A)
        x2 = next(x for x in range(L) if x % 3 == 2 and x % q == A)
        D = [(x1, 2), (x2, 2)] + [(next(x for x in range(L) if x % 3 == 0 and x % q == B), 2) for B in range(2, q)]
        ks, ko, per = analyse(L, D)
        want = 1 + F(1, 8) + F(2, 4 ** (q - 1)) + F(2, 4 ** q)
        assert ks == want and per[L][0] == F(2, 4 ** q), (q, ks, want, per)
        print(f"O: q = {q}: Z_{L}, {2 * q} elements, K_same = {ks}; the divisor {L} adds {per[L][0]} = 2*4^(-{q}) (a product would add 4^(-{q}))")
    g = F(1)
    for p in (3, 5, 7, 11, 13, 17, 19, 23):
        g *= 1 + F(2, 4 ** (p - 1)) / (1 - F(1, 2 ** (p - 1)))
    print(f"G: prod over p <= 23 of (1 + kappa_p) = {float(g):.9f}; the primes beyond add less than 1e-12")
