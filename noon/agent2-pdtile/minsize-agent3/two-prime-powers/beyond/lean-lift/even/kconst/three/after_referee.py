"""Computations made after the referee's report, to check three of its points with programs of my own (exact).

 A  change 1: with xi(n) = 0 (n <= 4), 1/32 (n = 6) and ONE uniform bound x for every even n >= 8, for which x does
    the table of section 4 (even sizes <= 100) still hold?  (Phi does not decrease when x grows.)  And the tail.
 B  change 3: Proposition C when each top class lies on an ARBITRARY single residue (any lift of t p^(j-1) modulo
    p^k), with copies of 0, against the definition (kmult.analyse).
 C  change 4: what the PRODUCT of the same structures adds: pairs for 3 at 0 mod q with a pair in every nonzero class
    mod q (q = 5, 7, 11), at the divisor 3q; and the chain of 3 of depth 4 (at 0 mod 5) with pairs for 5 at 0 mod 81,
    at the divisors 15, 45, 135, 405.
usage: after_referee.py seed count
"""
import sys, random
from fractions import Fraction as F
import ineq3
from kmult import analyse
from test_more import chain_formula
from fam import build, chain

seed = int(sys.argv[1]); count = int(sys.argv[2])
rng = random.Random(seed)
a = F(1, 6)

# A
def worst(x, N=100):
    ineq3.xi = lambda n: F(0) if n <= 4 else (F(1, 32) if n == 6 else x)
    return max((ineq3.Phi(n1, n2, a), n1, n2) for n1 in range(0, N + 1, 2) for n2 in range(n1, N + 1, 2) if (n1, n2) not in ((0, 0), (2, 2)))

for x in (F(309, 8192), F(474, 10000), F(475, 10000), F(476, 10000), F(48, 1000)):
    v, n1, n2 = worst(x)
    print(f"A: uniform bound x = {x} = {float(x):.6f} from eight elements on: largest Phi off (0,0), (2,2) is {float(v):.6f} at ({n1},{n2}); "
          f"{'holds' if v <= a else 'FAILS'} (room {float(a - v):.6f})")
lo, hi = F(309, 8192), F(1, 10)
for _ in range(40):
    mid = (lo + hi) / 2
    if worst(mid)[0] <= a:
        lo = mid
    else:
        hi = mid
print(f"A: the table holds for x up to about {float(lo):.6f} (bisection), limited by the pair {worst(lo)[1:]}")
c2 = 0.0791
for x in (0.0474,):
    print(f"A: tail (n_2 > 100) with x = {x}: c_2 + (7/6) x (1 + c_2) + (4/3) x^2 = {c2 + 7 / 6 * x * (1 + c2) + 4 / 3 * x * x:.4f} < 1/6")

# B
nB = 0; nzero = 0; nlift = 0
for _ in range(count):
    p = rng.choice((3, 3, 5, 7))
    k = rng.randint(2, {3: 4, 5: 3, 7: 2}[p])
    while True:
        sizes = [[rng.choice((0, 2, 2, 2, 4, 1, 3)) for _ in range(p - 1)] for _ in range(k)]
        st = 1
        for layer in sizes:
            for n in layer:
                st *= n + 1
        if st <= 200000:
            break
    D = []
    lifted = False
    for j in range(k):
        for t in range(1, p):
            if sizes[j][t - 1]:
                u = rng.randrange(p ** (k - j - 1))
                lifted |= u != 0
                D.append((t * p ** j + p ** (j + 1) * u, sizes[j][t - 1]))
    z = rng.random() < 0.5
    if z:
        D.append((0, rng.randint(1, 3)))
    ks = analyse(p ** k, D)[0] if D else F(1)
    assert ks - 1 == chain_formula(p, sizes), (p, k, sizes, D, ks)
    nB += 1; nzero += z; nlift += lifted
print(f"B: {nB} chains with each top class on an arbitrary single residue (p = 3, 5, 7; {nlift} with a residue other than t p^(j-1), "
      f"{nzero} with copies of 0): Proposition C's formula agrees with the definition")

# C
for q in (5, 7, 11):
    L = 3 * q
    pick = lambda r3, rq: next(x for x in range(L) if x % 3 == r3 and x % q == rq)
    D = [(pick(1, 0), 2), (pick(2, 0), 2)] + [(pick(0, B), 2) for B in range(1, q)]
    ks, ko, per = analyse(L, D)
    assert per[L][0] == F(1, 4 ** q) and ks == 1 + F(1, 8) + F(2, 4 ** (q - 1)) + F(1, 4 ** q), (q, ks, per)
    print(f"C: q = {q}: the product (pairs for 3 at 0 mod {q}, a pair in every nonzero class mod {q}; {2 * q + 2} elements on Z_{L}): "
          f"K_same = {ks}; the divisor {L} adds {per[L][0]} = 4^(-{q}); the overlay of Proposition O adds {F(2, 4 ** q)}")
L, D = build(4, chain(4, []) + [(0, 0, B, 0, 2) for B in (1, 2, 3, 4)])
ks, ko, per = analyse(L, D)
cross = [per.get(d, (F(0), F(0)))[0] for d in (15, 45, 135, 405)]
print(f"C: chain of 3 of depth 4 (at 0 mod 5) times pairs for 5 (at 0 mod 81), 24 elements on Z_{L}: K_same = {ks} = {float(ks):.6f}; "
      f"15, 45, 135, 405 add {', '.join(map(str, cross))}, together {sum(cross)} = {float(sum(cross)):.6f}; "
      f"(1/8)(1/128)(1 + 1/4 + 1/16 + 1/64) = {F(1, 1024) * F(85, 64)}; limit kappa_3/128 = {F(1, 768)} = {float(F(1, 768)):.6f}; overlay term 1/512 = {float(F(1, 512)):.6f}")
print("   all divisors: " + "; ".join(f"{d}:{s}" for d, (s, o) in per.items() if s))
