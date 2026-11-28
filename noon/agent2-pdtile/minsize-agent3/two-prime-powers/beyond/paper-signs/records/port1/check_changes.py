# Checks for the changes made after the referee's report:
# (1) the example of section 2.2: exponents 0, 3, 6 and n = 9 give D*(9) = {9} and 9-flat = 3;
# (2) d-flat divides d for every d (random families);
# (3) the lemma on pivot sets: the set J built as in its proof satisfies (P1), (P2) and has at least
#     (p - 1) * rank_p(i) elements, for every live level (random families).
import random
from check_statements import live, rank, vp, primes_of, flat

def dstar(e, n):
    return [d for d in range(2, n + 1) if n % d == 0 and all(live(e, p, vp(p, d)) for p in primes_of(d))]

e = [0, 3, 6]
print("exponents 0, 3, 6, n = 9: D*(9) =", dstar(e, 9), " flat(9) =", flat(e, 9))
assert dstar(e, 9) == [9] and flat(e, 9) == 3

rng = random.Random(7)
ndiv = 0
npiv = 0
for _ in range(20000):
    n = rng.choice([8, 9, 12, 16, 18, 25, 27, 36, 45, 64, 75, 81, 125, 225])
    m = rng.randint(1, 14)
    if rng.random() < 0.5:
        e = [rng.randrange(3 * n) for _ in range(m)]
    else:
        base = rng.sample(range(n), min(n, rng.randint(1, 4)))
        e = [rng.choice(base) + rng.choice([0, n // primes_of(n)[0]]) for _ in range(m)]
    for d in range(1, n + 1):
        if n % d == 0:
            assert d % flat(e, d) == 0
            ndiv += 1
    for p in primes_of(n):
        for i in range(1, vp(p, n) + 1):
            if not live(e, p, i):
                continue
            L, M = p ** (i - 1), p ** i
            chosen = {}
            for k, x in enumerate(e):
                chosen.setdefault(x % M, k)          # one element in every occupied class modulo p^i
            occ = set(chosen)
            for c in range(L):
                if all((c + t * L) in occ for t in range(p)):   # a full class: discard one chosen element
                    del chosen[c + rng.randrange(p) * L]
            J = set(chosen.values())
            # (P1)
            assert len(set(e[k] % M for k in J)) == len(J)
            # (P2)
            inJ = set(e[k] % M for k in J)
            assert all(any((c + t * L) not in inJ for t in range(p)) for c in range(L))
            assert len(J) >= (p - 1) * rank(e, p, i), (e, p, i)
            npiv += 1
print("pairs (family, d | n) with d-flat dividing d:", ndiv)
print("triples (family, p, live level i) with a pivot set of the stated size:", npiv)
print("no failure")
