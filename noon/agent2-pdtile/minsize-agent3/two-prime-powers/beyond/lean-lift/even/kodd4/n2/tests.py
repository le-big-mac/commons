# Tests of the lemmas against exact values of N.   usage: tests.py seed seconds
#  [A] tree-like systems (the incidence graph primes-elements is a forest):  N(S) = sum_F P_fam(F) * nbar_G(F)
#  [C] merging one private element from each prime of a set J of primes that pairwise already share an element
#      never raises N   (N(merged) <= N(before))
#  [D] systems whose reduction is tree-like with a threshold sharing graph:  N(S) <= K_fam
#  [P] systems in which exactly one pair shares, m elements:  N(S) <= K_fam
import sys, time, random
from fractions import Fraction
from itertools import combinations
from nlib import N_exact, K_fam, family, adjacency, popcount, comps_of, count_values

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
SETS = [[3, 5, 7], [3, 5, 11, 13], [5, 7, 11, 13], [3, 5, 7, 11, 13], [3, 7, 11, 13, 17], [3, 5, 11, 13, 19], [5, 11, 13, 19], [7, 11, 13, 17],
        [5, 7, 11, 13, 17, 19], [3, 5, 7, 11, 13, 17], [11, 13, 17, 19, 23], [3, 5, 7, 11, 13, 19], [7, 11, 13, 17, 19, 23], [5, 7, 17, 19], [3, 13, 17, 23, 29]]
kc = {}
def K(v):
    t = tuple(v)
    if t not in kc:
        kc[t] = K_fam(v)
    return kc[t]

def elements(A):
    allm = 0
    for a in A:
        allm |= a
    return [x for x in range(allm.bit_length()) if allm >> x & 1]

def etype(A, x):
    return tuple(i for i in range(len(A)) if A[i] >> x & 1)

def treelike(v, rng, nmerge):
    """start from the family; nmerge times merge two elements lying in different components of the incidence graph"""
    A = family(v)
    n = len(v)
    comp = list(range(n))            # component label of each prime
    for _ in range(nmerge):
        els = elements(A)
        x = rng.choice(els)
        y = rng.choice(els)
        tx, ty = etype(A, x), etype(A, y)
        if comp[tx[0]] == comp[ty[0]]:
            continue
        cy = comp[ty[0]]; cx = comp[tx[0]]
        for i in ty:                 # y becomes x
            A[i] = (A[i] & ~(1 << y)) | (1 << x)
        comp = [cx if c == cy else c for c in comp]
    return A

def is_forest_incidence(A):
    n = len(A)
    els = elements(A)
    edges = sum(popcount(a) for a in A)
    adj = adjacency(A)
    c = len(comps_of((1 << n) - 1, adj, n))
    # vertices: n primes + elements; forest iff edges = vertices - components (each element lies in a prime's component)
    return edges == n + len(els) - c

def is_threshold(adj, n):
    mask = (1 << n) - 1
    while mask:
        k = popcount(mask)
        found = False
        for i in range(n):
            if mask >> i & 1:
                d = popcount(adj[i] & mask)
                if d == 0 or d == k - 1:
                    mask &= ~(1 << i)
                    found = True
                    break
        if not found:
            return False
    return True

def product_formula(v, A):
    n = len(v)
    adj = adjacency(A)
    f = [Fraction(1, 2 ** (popcount(a) - 1)) for a in A]
    tot = Fraction(0)
    for F in range(1, 1 << n):
        pr = Fraction(1)
        for i in range(n):
            pr *= f[i] if F >> i & 1 else 1 - f[i]
        cs = comps_of(F, adj, n)
        c = len(cs)
        acc = 0
        for em in range(1 << c):
            sign = [0] * n
            for j, cm in enumerate(cs):
                s = 1 if em >> j & 1 else -1
                for i in range(n):
                    if cm >> i & 1:
                        sign[i] = s
            acc += count_values(v, adj, n, F, sign)
        tot += pr * Fraction(acc, 2 ** c)
    return tot

def clique_merge(v, A, rng):
    """a set J (>= 2) of primes pairwise sharing an element, each with a private element: merge those privates. None if impossible"""
    n = len(v)
    adj = adjacency(A)
    els = elements(A)
    priv = {}
    for x in els:
        t = etype(A, x)
        if len(t) == 1:
            priv.setdefault(t[0], []).append(x)
    cands = []
    for size in (2, 3, 4):
        for J in combinations(range(n), size):
            if all(adj[a] >> b & 1 for a, b in combinations(J, 2)) and all(j in priv for j in J):
                cands.append(J)
    if not cands:
        return None
    J = rng.choice(cands)
    ys = [rng.choice(priv[j]) for j in J]
    B = list(A)
    for j, y in zip(J, ys):
        B[j] = (B[j] & ~(1 << y)) | (1 << ys[0])
    return B, J

t0 = time.time()
cA = fA = 0
cC = fC = eqC = 0; bigJ = 0
cD = fD = eqD = 0; multD = 0; maxn = 0
cP = fP = eqP = 0
from nlib import random_system
while time.time() - t0 < secs:
    v = rng.choice(SETS)
    n = len(v)
    # [A]
    A = treelike(v, rng, rng.choice([1, 2, 3, 5, 8]))
    adj = adjacency(A)
    if any(adj):
        assert is_forest_incidence(A)
        NA = N_exact(v, A)
        cA += 1
        if NA != product_formula(v, A):
            fA += 1
            if fA <= 3: print("A-FAIL", v, [bin(a) for a in A])
        # [D] threshold graph: tree-like, then multiplicities by clique merges
        if is_threshold(adj, n):
            B = A
            m = 0
            for _ in range(rng.choice([0, 0, 1, 2, 4])):
                r = clique_merge(v, B, rng)
                if r is None:
                    break
                B = r[0]; m += 1
            NB = N_exact(v, B) if m else NA
            cD += 1; multD += (m > 0); maxn = max(maxn, n)
            if NB > K(v):
                fD += 1
                if fD <= 3: print("D-FAIL", v, [bin(a) for a in B])
            elif NB == K(v):
                eqD += 1
    # [C] on arbitrary random systems (not tree-like in general)
    S = random_system(v, rng, share=rng.choice([0.1, 0.3, 0.6]))
    r = clique_merge(v, S, rng)
    if r is not None:
        B, J = r
        n1, n0 = N_exact(v, B), N_exact(v, S)
        cC += 1; bigJ += (len(J) > 2)
        if n1 > n0:
            fC += 1
            if fC <= 3: print("C-FAIL", v, [bin(a) for a in S], J)
        elif n1 == n0:
            eqC += 1
    # [P] one pair, m shared elements
    i, j = rng.sample(range(n), 2)
    m = rng.randint(1, min(v[i], v[j]) - 1)
    A = family(v)
    xi = [x for x in range(A[i].bit_length()) if A[i] >> x & 1][:m]
    xj = [x for x in range(A[j].bit_length()) if A[j] >> x & 1][:m]
    for a, b in zip(xi, xj):
        A[j] = (A[j] & ~(1 << b)) | (1 << a)
    NP = N_exact(v, A)
    cP += 1
    if NP > K(v):
        fP += 1
        if fP <= 3: print("P-FAIL", v, v[i], v[j], m)
    elif NP == K(v):
        eqP += 1
print(f"seed {seed}")
print(f"[A] tree-like systems with a shared element: {cA}; formula differs: {fA}")
print(f"[C] merges of private elements over a set J of pairwise sharing primes: {cC} (with #J >= 3: {bigJ}); N raised: {fC}; N equal: {eqC}")
print(f"[D] tree-like-with-threshold-graph systems, some with multiplicities ({multD}): {cD}; N > K_fam: {fD}; equal: {eqD}; most primes {maxn}")
print(f"[P] one sharing pair with m elements (random pair, random m): {cP}; N > K_fam: {fP}; equal: {eqP}")
