# Referee sba: (1) the rank lemma 3 (b) by exact elimination over the rationals (fraction-free, Python integers);
# (2) the product lemma (c4) in the form used, with its monotony, in exact fractions.
import sys, random
from fractions import Fraction as Fr
from math import comb, gcd
from itertools import combinations

random.seed(20261202)


def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return out


def pdivexact(a, b):
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = a[i + len(b) - 1] // b[-1]
        for j, y in enumerate(b):
            a[i + j] -= q[i] * y
    assert all(x == 0 for x in a)
    return q


def mobius(n):
    r, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            r = -r
        p += 1
    if n > 1:
        r = -r
    return r


def cyclo(g):
    num, den = [1], [1]
    for d in range(1, g + 1):
        if g % d == 0:
            mu = mobius(g // d)
            f = [-1] + [0] * (d - 1) + [1]
            if mu == 1:
                num = pmul(num, f)
            elif mu == -1:
                den = pmul(den, f)
    return pdivexact(num, den)


def phi(g):
    return sum(1 for a in range(1, g + 1) if gcd(a, g) == 1)


def powers(g):
    """X^y mod Phi_g for y = 0..g-1, as integer vectors of length phi(g)"""
    P = cyclo(g)
    n = len(P) - 1
    assert n == phi(g) and P[-1] == 1
    v = [1] + [0] * (n - 1)
    out = []
    for y in range(g):
        out.append(tuple(v))
        top = v[-1]
        v = [0] + v[:-1]
        if top:
            for i in range(n):
                v[i] -= top * P[i]
    # check: X^g = 1
    assert tuple(v) == out[0]
    return out


def rank_exact(rows):
    """rank over Q by fraction-free (Bareiss-like) elimination on Python integers"""
    M = [list(r) for r in rows]
    rk = 0
    ncol = len(M[0]) if M else 0
    for col in range(ncol):
        piv = None
        for i in range(rk, len(M)):
            if M[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pr = M[rk]
        for i in range(rk + 1, len(M)):
            if M[i][col] != 0:
                a, b = pr[col], M[i][col]
                row = M[i]
                M[i] = [a * row[j] - b * pr[j] for j in range(ncol)]
                gg = 0
                for x in M[i]:
                    gg = gcd(gg, x)
                if gg > 1:
                    M[i] = [x // gg for x in M[i]]
        rk += 1
        if rk == len(M):
            break
    return rk


def check_set(g, ph, pw, O):
    rk = rank_exact([pw[y] for y in O])
    # rank >= #O phi/g   <=>   rk * g >= #O * phi
    assert rk * g >= len(O) * ph, (g, O, rk)
    return rk, rk * g == len(O) * ph


print("(1) rank lemma: dim span{w^y : y in O} >= #O phi(g)/g, exact elimination")
for g in (5, 7, 11, 13, 15, 17):
    ph, pw = phi(g), powers(g)
    n = eq = 0
    minrk = {}
    for t in range(1, g + 1):
        for O in combinations(range(g), t):
            if g >= 15 and 0 not in O:
                continue        # the rank is invariant under translation: sets with 0 suffice
            rk, e = check_set(g, ph, pw, O)
            n += 1
            eq += e
            minrk[t] = min(minrk.get(t, 99), rk)
    print("   g = %3d: every nonempty subset%s: %d sets, no failure, equality in %d; least rank by size: %s"
          % (g, " containing 0 (translation)" if g >= 15 else "", n, eq, [minrk[t] for t in sorted(minrk)]))
    sys.stdout.flush()


def shaped(g):
    """random and structured subsets of Z_g"""
    ps = [p for p in range(2, g + 1) if g % p == 0 and all(p % q for q in range(2, p))]
    out = []
    for _ in range(250):
        dens = random.choice([0.1, 0.25, 0.5, 0.75, 0.9, 0.97])
        O = [y for y in range(g) if random.random() < dens]
        if O:
            out.append(O)
    # unions of cosets of subgroups (the cases nearest to equality)
    for _ in range(250):
        O = set()
        for _ in range(random.randint(1, 6)):
            p = random.choice(ps + [g] if random.random() < 0.1 else ps)
            sub = g // p if p != g else 1
            step = g // (g // sub) if False else None
            # subgroup of order q (q | g): multiples of g/q
            q = random.choice([p] + [a * b for a in ps for b in ps if a < b])
            if g % q:
                q = p
            a = random.randrange(g)
            O |= {(a + i * (g // q)) % g for i in range(q)}
        if random.random() < 0.5:
            for _ in range(random.randint(0, 3)):
                O.discard(random.choice(sorted(O)))
                if not O:
                    O.add(0)
        out.append(sorted(O))
    # complements of a few points, and the whole group
    for _ in range(40):
        rem = set(random.sample(range(g), random.randint(0, 4)))
        out.append([y for y in range(g) if y not in rem])
    # unions of whole classes modulo a prime (lines)
    for p in ps:
        for _ in range(10):
            cl = random.sample(range(p), random.randint(1, p))
            out.append([y for y in range(g) if y % p in cl])
    return out


for g in (21, 35, 55, 77, 65, 91, 105, 165, 385):
    ph, pw = phi(g), powers(g)
    n = eq = 0
    lowest = 9.0
    sets = shaped(g)
    if g == 385:
        sets = sets[:60] + sets[250:290] + sets[500:520] + sets[-30:]
    for O in sets:
        rk, e = check_set(g, ph, pw, O)
        n += 1
        eq += e
        lowest = min(lowest, rk * g / (len(O) * ph))
    print("   g = %3d: %d random and shaped subsets, no failure, equality in %d, least rank/(#O phi/g) = %.4f" % (g, n, eq, lowest))
    sys.stdout.flush()

print("(2) product lemma in the form used")


def c(n):
    return Fr(comb(n, n // 2), 2 ** n)


def bnd(E, A):
    return Fr(1, 2 ** (E - 1)) * c(max(1, A - 2 * (E - 1)))


# pairs
for t in range(1, 121):
    for b in range(1, 121):
        assert c(t) * c(b) <= Fr(1, 2) * c(max(1, t + b - 2))
        assert c(t) * c(b) <= c(t + b)
ntup = 0


def tuples(E, mx, lo=1):
    if E == 0:
        yield ()
        return
    for a in range(lo, mx + 1):
        for rest in tuples(E - 1, mx, a):
            yield (a,) + rest


for E in range(1, 7):
    for tp in tuples(E, 16 if E <= 4 else 9):
        pr = Fr(1)
        for a in tp:
            pr *= c(a)
        assert pr <= bnd(E, sum(tp)), tp
        ntup += 1
for A in range(1, 400):
    for E in range(1, 60):
        assert bnd(E + 1, A) <= bnd(E, A)
        assert bnd(E, A + 1) <= bnd(E, A)
print("   c_t c_b <= c_(max(1,t+b-2))/2 and c_t c_b <= c_(t+b) for t, b <= 120; the product bound on %d sorted tuples of 1 to 6 sizes;" % ntup)
print("   the bound does not increase in E (E < 60) nor in A (A < 400): no failure")
