"""Test of the rank lemma (KC): for a nonempty set O of residues modulo a squarefree odd g,
   rk(O) := dim_Q span{omega^y : y in O} >= 1 + sum over p in A(O) of (p - 2),
where A(O) is the set of primes p | g for which some rational relation supported on O has a nonzero p-common value;
by the slicing formula p is in A(O) iff rk_g(O) < sum over x mod p of rk_(g/p)(O_x), O_x the slice y = x mod p read mod g/p.
A(O) is ALSO computed directly from the definition (null space of the relations, slices evaluated at a root of order g/p)
for the smaller cases, and the two are compared.  Ranks: exact, fraction-free elimination on Python integers."""
import sys, random, itertools
from fractions import Fraction as Fr
from dec import redmat, prime_factors
def rank_int(rows):
    M = [list(map(Fr, r)) for r in rows]; rk = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = M[rk][c]
        for i in range(rk + 1, len(M)):
            if M[i][c] != 0:
                f = M[i][c] / pv
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
        if rk == len(M): break
    return rk
def nullspace_left(rows):
    """basis of {a : sum_i a_i rows[i] = 0} over Q"""
    n = len(rows); m = len(rows[0])
    A = [[Fr(rows[i][j]) for i in range(n)] for j in range(m)]          # m x n, solve A a = 0
    piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, m) if A[i][c] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]; pv = A[r][c]; A[r] = [x / pv for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                f = A[i][c]; A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
        if r == m: break
    free = [c for c in range(n) if c not in piv]; basis = []
    for fcol in free:
        v = [Fr(0)] * n; v[fcol] = Fr(1)
        for i, c in enumerate(piv): v[c] = -A[i][fcol]
        basis.append(v)
    return basis
def rk(g, O):
    if not O: return 0
    if g == 1: return 1
    R = redmat(g, g)
    return rank_int([[int(R[i, y]) for i in range(R.shape[0])] for y in O])
def A_by_formula(g, O):
    out = []
    for p in prime_factors(g):
        gp = g // p
        s = sum(rk(gp, sorted({y % gp for y in O if y % p == x})) for x in range(p))
        if rk(g, O) < s: out.append(p)
    return out
def A_by_definition(g, O):
    """p in A(O) iff some relation a on O has a p-slice whose value at a root of order g/p is not 0"""
    O = list(O); R = redmat(g, g)
    rel = nullspace_left([[int(R[i, y]) for i in range(R.shape[0])] for y in O])
    out = []
    for p in prime_factors(g):
        gp = g // p; found = False
        Rp = redmat(gp, gp) if gp > 1 else None
        for a in rel:
            for x in range(p):
                if gp == 1: val = [sum(a[i] for i, y in enumerate(O) if y % p == x)]
                else:
                    val = [sum(a[i] * int(Rp[t, y % gp]) for i, y in enumerate(O) if y % p == x) for t in range(Rp.shape[0])]
                if any(val): found = True; break
            if found: break
        if found: out.append(p)
    return out
def check(g, O, stats, direct):
    r = rk(g, O); A = A_by_formula(g, O)
    if direct:
        A2 = A_by_definition(g, O)
        assert A == A2, (g, O, A, A2)
        stats['direct'] += 1
    bound = 1 + sum(p - 2 for p in A)
    stats['n'] += 1; stats['byA'][len(A)] = stats['byA'].get(len(A), 0) + 1
    if r == bound: stats['eq'] += 1
    if r < bound:
        stats['fail'] += 1; print("FAIL", g, O, r, A)
if __name__ == '__main__':
    random.seed(20261128)
    for g, mode in [(3, 'all'), (5, 'all'), (7, 'all'), (15, 'all'), (21, 'rand'), (35, 'rand'), (105, 'rand'), (33, 'rand'), (165, 'rand')]:
        stats = {'n': 0, 'eq': 0, 'fail': 0, 'byA': {}, 'direct': 0}
        if mode == 'all':
            for m in range(1, 2**g):
                O = [y for y in range(g) if m >> y & 1]
                check(g, O, stats, direct=(g <= 7 or m % 7 == 0))
        else:
            pf = prime_factors(g); N = {21: 4000, 35: 2500, 105: 700, 33: 1200, 165: 250}[g]
            for it in range(N):
                kind = it % 5
                if kind == 0: O = [y for y in range(g) if random.random() < random.choice([0.3, 0.6, 0.85, 0.95])]
                elif kind == 1:      # union of cosets of prime-order subgroups ("axes" moved about), plus a few points
                    O = set()
                    for _ in range(random.randint(1, 4)):
                        p = random.choice(pf); y0 = random.randrange(g)
                        O |= {(y0 + (g // p) * t) % g for t in range(p)}
                    for _ in range(random.randint(0, 3)): O.add(random.randrange(g))
                    O = sorted(O)
                elif kind == 2:      # the axes through 0 for a subset of the primes, some points removed or added
                    O = {0}
                    for p in pf:
                        if random.random() < 0.8: O |= {(g // p) * t % g for t in range(p)}
                    if random.random() < 0.5: O.discard(random.choice(sorted(O)))
                    if random.random() < 0.5: O.add(random.randrange(g))
                    O = sorted(O) or [0]
                elif kind == 3:      # product-like sets: a union of full lines in one direction over a random base
                    p = random.choice(pf); gp = g // p
                    base = [z for z in range(gp) if random.random() < 0.3] or [0]
                    O = sorted({y for y in range(g) if y % gp in base} | {random.randrange(g) for _ in range(random.randint(0, 2))})
                else:                # complement of a few points
                    rem = {random.randrange(g) for _ in range(random.randint(1, 6))}
                    O = [y for y in range(g) if y not in rem]
                if O: check(g, O, stats, direct=(g <= 35 and it % 4 == 0) or (g == 105 and it % 25 == 0))
        print(f"g = {g} ({mode}): {stats['n']} sets, failures {stats['fail']}, equality {stats['eq']}, sets by size of A(O): {dict(sorted(stats['byA'].items()))}, A(O) also from the definition: {stats['direct']} (all equal)", flush=True)
