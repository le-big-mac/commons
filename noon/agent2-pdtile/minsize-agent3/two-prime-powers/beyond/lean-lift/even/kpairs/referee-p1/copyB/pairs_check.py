# Copy B of the referee.  The step of Corollary 5 from the triangle to its corners, with the TRUE pairs (K_same - 1, K_other)
# of decorations on powers of 5, 7, 11, 13 (all signings, from the definition), and Theorems 1 and 2 on each of them.
import itertools, random
from fractions import Fraction as Fr
from vals import K, kappa

rng = random.Random(77)
def multisets(L, r):
    return itertools.combinations_with_replacement(range(L), r)

decs = {5: [], 7: [], 11: [], 13: []}
kinds = {}
def add(p, L, D, kind):
    decs[p].append((L, tuple(sorted(D)))); kinds[(p, L, kind)] = kinds.get((p, L, kind), 0) + 1
for r in range(1, 10):
    for D in multisets(5, r): add(5, 5, D, 'every multiset of 1 to 9 elements')
for r in range(1, 8):
    for D in multisets(7, r): add(7, 7, D, 'every multiset of 1 to 7 elements')
nz5 = [1, 2, 3, 4]
add(5, 25, nz5 * 2 + [5 * t for t in nz5] * 2, 'shaped')            # chain of pairs, depth 2
add(5, 25, nz5 * 2 + [5 * t for t in nz5], 'shaped')                # pairs over singles
add(5, 25, nz5 + [5 * t for t in nz5], 'shaped')                    # singles over singles
add(5, 25, [1, 6, 11, 16, 21] + [5 * t for t in nz5], 'shaped')     # a full group over singles
add(5, 25, nz5 + [5 * t for t in nz5] * 2, 'shaped')                # singles over pairs
add(5, 25, nz5 * 3 + [5 * t for t in nz5], 'shaped')                # threes over singles
add(5, 25, nz5 * 4, 'shaped'); add(5, 25, nz5 * 2 + [1, 1], 'shaped'); add(5, 25, nz5 * 2 + [1, 1, 2, 2], 'shaped')
for _ in range(60):
    add(5, 25, [t + 5 * rng.randrange(5) for t in nz5] + [5 * t for t in nz5][:rng.randint(0, 4)], 'lifted singles over a part of 5{1..4}')
for _ in range(60):
    add(5, 25, [t + 5 * rng.randrange(5) for t in nz5 for _ in range(2)] + [5 * rng.randrange(5) for _ in range(rng.randint(0, 5))], 'lifted pairs over multiples of 5')
for _ in range(200):
    add(5, 25, [rng.randrange(25) for _ in range(rng.randint(2, 11))], 'random')
nz7 = list(range(1, 7))
add(7, 7, nz7 * 2, 'shaped'); add(7, 7, nz7 * 2 + [0], 'shaped'); add(7, 7, nz7 + [1, 1], 'shaped'); add(7, 7, nz7 * 2 + [1, 1], 'shaped')
add(7, 49, nz7 + [7 * t for t in nz7], 'shaped'); add(7, 49, nz7 * 2 + [7 * t for t in nz7], 'shaped')
add(7, 49, [1 + 7 * j for j in range(7)] + [7 * t for t in nz7], 'shaped')
nz11 = list(range(1, 11))
add(11, 11, nz11, 'shaped'); add(11, 11, nz11 + [0], 'shaped'); add(11, 11, nz11 + [1, 1], 'shaped'); add(11, 11, nz11 * 2, 'shaped'); add(11, 11, nz11 + [1, 2], 'shaped')
nz13 = list(range(1, 13))
add(13, 13, nz13, 'shaped'); add(13, 13, nz13 + [0], 'shaped'); add(13, 13, nz13 + [1, 1], 'shaped')

pairs = {}
fails = 0; neq = 0; n = 0
for p in decs:
    S = set()
    al = kappa(p); be = Fr(1, 2 ** (p - 2))
    for L, D in decs[p]:
        ks, ko = K(list(D), L); n += 1
        a = ks - 1; b = ko
        psi = a / al + b / be
        if not (a >= 0 and a < al and b <= be and psi <= 1):
            fails += 1; print("FAILURE of Theorem 1 or 2:", p, L, D, ks, ko, psi, flush=True)
        if psi == 1: neq += 1
        S.add((a, b))
    pairs[p] = sorted(S)
    print("prime", p, ":", len(decs[p]), "decorations,", len(S), "different pairs (K_same - 1, K_other); largest K_same - 1:", max(a for a, b in S), "; largest K_other:", max(b for a, b in S))
print("decorations in all:", n, "; failures of K_same - 1 < kappa, K_other <= beta, Psi <= 1:", fails, "; Psi = 1 in", neq)
print("by kind:", {str(k): v for k, v in sorted(kinds.items())})

def f(pr):
    tot = Fr(0)
    for S in itertools.product((0, 1), repeat=len(pr)):
        if sum(S) % 2 == 0:
            t = Fr(1)
            for s_, (a, b) in zip(S, pr): t *= b if s_ else 1 + a
            tot += t
    return tot
def front(S):
    return [x for x in S if not any((y[0] >= x[0] and y[1] >= x[1] and y != x) for y in S)]
for primes in ((5, 7), (5, 7, 11), (5, 7, 11, 13)):
    full = Fr(1)
    for p in primes: full *= 1 + kappa(p)
    fr = [front(pairs[p]) for p in primes]
    cnt = 0; worst = Fr(0); at = None; bad = 0
    for combo in itertools.product(*fr):
        cnt += 1; v = f(combo)
        if v > full: bad += 1
        if v > worst: worst = v; at = combo
    allc = 1
    for p in primes: allc *= len(pairs[p])
    print("primes", primes, ": combinations of the undominated pairs:", cnt, "(they dominate all", allc, "combinations); f > prod(1+kappa):", bad,
          "; largest f:", worst, "=", float(worst), "at", [(str(a), str(b)) for a, b in at], "; prod(1+kappa) =", float(full))
