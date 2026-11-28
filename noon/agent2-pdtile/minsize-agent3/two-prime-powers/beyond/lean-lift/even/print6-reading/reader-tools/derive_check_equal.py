# usage: python3 -I derive_check.py [trials_per_g]
# A numerical check (exact rational arithmetic) of the steps by which the rank bound (R) is derived, in the report,
# from the Dvornicich-Zannier dimension inequality.  Reads no download.
#   for random subsets O of Z_g (g odd squarefree):
#   (a) rank(O) = #coloops + sum of rank(U) over the connected components U of the linear matroid of {w^y : y in O}
#   (b) every component U with |U| >= 2 has rank(U) >= 1 + sum_{p | r(U)} (p-2), r(U) = order of the group of ratios
#       (this is the printed inequality, applied to a relation with full support U and no vanishing proper sub-sum)
#   (c) A(O) (primes with a relation of nonzero p-common value) is contained in the union of the prime sets of the r(U)
#   (d) (R) itself: rank(O) >= 1 + sum_{p in A(O)} (p-2)
import sys, random
from fractions import Fraction
from math import gcd

def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r

def polydiv(a, b):  # exact division of integer polynomials (lists, lowest degree first), b monic
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = a[i + len(b) - 1]
        for j, y in enumerate(b):
            a[i + j] -= q[i] * y
    assert not any(a), "inexact division"
    return q

def cyclotomic(n, cache={}):
    if n in cache:
        return cache[n]
    p = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            p = polydiv(p, cyclotomic(d))
    cache[n] = p
    return p

def power_vectors(g):
    phi = cyclotomic(g)
    deg = len(phi) - 1
    vecs = []
    cur = [1] + [0] * (deg - 1)
    for y in range(g):
        vecs.append(cur[:])
        nxt = [0] + cur
        top = nxt[deg]
        nxt = [nxt[i] - top * phi[i] for i in range(deg)]
        cur = nxt
    return vecs

def nullspace(cols):  # cols: list of integer vectors; returns list of relation vectors (Fractions), fundamental circuits
    n = len(cols)
    m = len(cols[0]) if n else 0
    M = [[Fraction(cols[j][i]) for j in range(n)] for i in range(m)]
    piv = []
    r = 0
    for c in range(n):
        pr = None
        for i in range(r, m):
            if M[i][c] != 0:
                pr = i
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        inv = 1 / M[r][c]
        M[r] = [x * inv for x in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == m:
            break
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        v = [Fraction(0)] * n
        v[f] = Fraction(1)
        for i, c in enumerate(piv):
            v[c] = -M[i][f]
        basis.append(v)
    return basis

def primes_of(n):
    ps = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            ps.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        ps.append(n)
    return ps

def main():
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    rng = random.Random(20261128)
    bad = 0
    total = 0
    tight = 0
    multi = 0
    neq = 0
    ncomp = 0
    nmulticomp = 0
    seen = set()
    seen_multi = set()
    seen_tight = set()
    for g in (15, 21, 35, 105):
        vecs = power_vectors(g)
        deg = len(vecs[0])
        gp = primes_of(g)
        for t in range(trials):
            size = rng.randint(2, min(g, 22))
            O = sorted(rng.sample(range(g), size))
            if rng.random() < 0.5:  # structured sets: unions of a few cosets of prime-order subgroups, plus a few points
                O = set()
                for _ in range(rng.randint(1, 3)):
                    p = rng.choice(gp)
                    s = rng.randrange(g)
                    O |= {(s + i * (g // p)) % g for i in range(p)}
                for _ in range(rng.randint(0, 3)):
                    O.discard(rng.choice(sorted(O)))
                for _ in range(rng.randint(0, 2)):
                    O.add(rng.randrange(g))
                O = sorted(O)
                if len(O) < 1:
                    continue
            cols = [vecs[y] for y in O]
            rel = nullspace(cols)
            rank = len(O) - len(rel)
            # components of the matroid from the fundamental circuits
            parent = list(range(len(O)))
            def find(i):
                while parent[i] != i:
                    parent[i] = parent[parent[i]]
                    i = parent[i]
                return i
            inrel = [False] * len(O)
            for v in rel:
                supp = [i for i, x in enumerate(v) if x != 0]
                for i in supp:
                    inrel[i] = True
                    parent[find(i)] = find(supp[0])
            comps = {}
            for i in range(len(O)):
                if inrel[i]:
                    comps.setdefault(find(i), []).append(i)
            coloops = inrel.count(False)
            ncomp += len(comps)
            nmulticomp += (1 if len(comps) >= 2 else 0)
            sumrank = coloops
            union_primes = set()
            okb = True
            for U in comps.values():
                ys = [O[i] for i in U]
                rU = len(ys) - len(nullspace([vecs[y] for y in ys]))
                sumrank += rU
                h = g
                for y in ys:
                    h = gcd(h, y - ys[0])
                PU = primes_of(g // h)
                union_primes |= set(PU)
                if rU < 1 + sum(p - 2 for p in PU):
                    okb = False
            A = set()
            for p in gp:
                for v in rel:
                    s = [Fraction(0)] * deg
                    for i, x in enumerate(v):
                        if x != 0 and O[i] % p == 0:
                            for k in range(deg):
                                s[k] += x * vecs[O[i]][k]
                    if any(s):
                        A.add(p)
                        break
            bound = 1 + sum(p - 2 for p in A)
            oka = (sumrank == rank)
            okc = A <= union_primes
            oke = (A == union_primes)
            neq += (0 if oke else 1)
            seen.add((g, tuple(O)))
            if len(rel) >= 2: seen_multi.add((g, tuple(O)))
            if rank == 1 + sum(p - 2 for p in A) and A: seen_tight.add((g, tuple(O)))
            okd = rank >= bound
            total += 1
            if len(rel) >= 2:
                multi += 1
            if rank == bound and A:
                tight += 1
            if not (oka and okb and okc and okd):
                bad += 1
                print("FAIL g", g, "O", O, "rank", rank, "A", sorted(A), "a,b,c,d:", oka, okb, okc, okd)
    print("variant: draws with A(O) != union of primes of r(U):", neq, "| components seen:", ncomp, "| draws with two or more components:", nmulticomp)
    print("variant: distinct (g, O) among the draws:", len(seen), "| distinct with two or more independent relations:", len(seen_multi), "| distinct where (R) is attained with A nonempty:", len(seen_tight))
    for gg in (15, 21, 35, 105): print("variant: distinct for g =", gg, ":", sum(1 for x in seen if x[0] == gg))
    print("sets tested:", total, "| with two or more independent relations:", multi, "| (R) attained with A nonempty:", tight, "| failures:", bad)

main()
