# Checks of the two lemmas of author sb that are arithmetic or linear algebra: the merge lemma (M) and the rank lemma (D).
import itertools
import random
from fractions import Fraction
import numpy as np
from sblib import c, prime_factors

# ---- (M): prod c_{a_j} <= 2^-(E-1) c_{max(1, A - 2(E-1))};  c_a c_b <= c_{a+b};  the bound is not increasing in E
cnt = 0
for E in range(1, 6):
    for tup in itertools.combinations_with_replacement(range(1, 15), E):
        A = sum(tup)
        lhs = Fraction(1)
        for a in tup:
            lhs *= c(a)
        rhs = Fraction(1, 2 ** (E - 1)) * c(max(1, A - 2 * (E - 1)))
        assert lhs <= rhs, tup
        cnt += 1
for a in range(1, 80):
    for b in range(1, 80):
        assert c(a) * c(b) <= Fraction(1, 2) * c(max(1, a + b - 2))
        assert c(a) * c(b) <= c(a + b)
for A in range(1, 200):
    for E in range(1, 120):
        g0 = Fraction(1, 2 ** (E - 1)) * c(max(1, A - 2 * (E - 1)))
        g1 = Fraction(1, 2 ** E) * c(max(1, A - 2 * E))
        assert g1 <= g0
print("(M) merge lemma: %d tuples of 1 to 5 sizes up to 14, all pairs up to 79, monotony in E for A < 200: no failure" % cnt)

# ---- c_h / c_m < sqrt((m+1)/(h+1/2)), and c_{ceil(m/N)} <= sqrt(N) c_m
for m in range(2, 400, 2):
    for h in range(1, m + 1):
        assert c(h) ** 2 * (2 * h + 1) < c(m) ** 2 * (2 * m + 2)
print("c_h^2 (h + 1/2) < c_m^2 (m + 1) for even m < 400 and 1 <= h <= m: no failure")


# ---- (D): rank of {omega^y : y in O} over Q is at least #O * phi(g)/g
def cyclo(n, cache={}):
    if n in cache:
        return cache[n]
    num = [0] * (n + 1)
    num[0], num[n] = -1, 1                   # X^n - 1, coefficients from the constant term up
    for d in range(1, n):
        if n % d == 0:
            den = cyclo(d)
            q = [0] * (len(num) - len(den) + 1)
            r = num[:]
            for i in range(len(q) - 1, -1, -1):
                q[i] = r[i + len(den) - 1] // den[-1]
                for j, dj in enumerate(den):
                    r[i + j] -= q[i] * dj
            assert not any(r)
            num = q
    cache[n] = num
    return num


def vec_table(g):
    """X^y modulo Phi_g for y in Z_g, as integer vectors of length phi(g)"""
    phi = cyclo(g)
    deg = len(phi) - 1
    out = []
    v = [1] + [0] * (deg - 1)
    for y in range(g):
        out.append(v[:])
        w = [0] + v                          # times X
        top = w[deg]
        w = [w[i] - top * phi[i] for i in range(deg)]
        v = w
    assert v == [1] + [0] * (deg - 1)        # X^g = 1
    return np.array(out, dtype=float), deg


rnd = random.Random(3)
for g in (5, 7, 11, 35, 55, 77, 385):
    tab, deg = vec_table(g)
    sets = []
    if g <= 11:
        for r in range(1, g + 1):
            sets += [list(s) for s in itertools.combinations(range(g), r)]
    else:
        ps = list(prime_factors(g))
        for _ in range(1500 if g < 385 else 250):
            kind = rnd.randrange(3)
            if kind == 0:
                O = rnd.sample(range(g), rnd.randrange(1, g + 1))
            elif kind == 1:                  # a union of cosets of subgroups of prime order, some points more or fewer
                O = set()
                for _ in range(rnd.randrange(1, 6)):
                    p = rnd.choice(ps)
                    a = rnd.randrange(g)
                    O |= {(a + y * (g // p)) % g for y in range(p)}
                for _ in range(rnd.randrange(0, 3)):
                    O.add(rnd.randrange(g))
                O = list(O)
            else:                            # the complement of a few points
                O = [y for y in range(g) if rnd.random() < 0.93]
            if O:
                sets.append(O)
    eq = 0
    worst = None
    for O in sets:
        rk = int(np.linalg.matrix_rank(tab[O]))
        assert rk * g >= len(O) * deg, (g, O, rk)
        if rk * g == len(O) * deg:
            eq += 1
    print("(D) g = %d: %d sets, rank >= #O phi(g)/g in all, equality in %d" % (g, len(sets), eq))
