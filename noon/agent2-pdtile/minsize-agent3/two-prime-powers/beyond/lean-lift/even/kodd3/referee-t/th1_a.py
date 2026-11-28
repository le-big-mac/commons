# Theorem 1 on two primes: EVERY subset of Z_g, g = p*q.  Referee's own program.
# usage: th1_a.py p q [direct]
#   rank exactly (rank modulo 2^61 - 1; dimension (p-1)(q-1) <= 24, see th1_lib), by a depth-first walk over all subsets
#   A(O) by the rank criterion; with "direct" also from the definition (relations in fractions, common values) and
#   the rank also by X^y modulo the cyclotomic polynomial in fractions.
import sys, itertools
from fractions import Fraction
from collections import Counter
import th1_lib as L

p, q = int(sys.argv[1]), int(sys.argv[2])
direct = len(sys.argv) > 3
ps = (p, q)
g = p * q
dim = (p - 1) * (q - 1)
assert dim <= 24
pts = [(a, b) for a in range(p) for b in range(q)]          # index i = a*q + b
vec = [[x % L.P for x in L.tv(pt, ps)] for pt in pts]

# tables of ranks of subsets of Z_q and of Z_p, by the generic routine
rkq = [L.rank([(b,) for b in range(q) if m >> b & 1], (q,)) for m in range(1 << q)]
rkp = [L.rank([(a,) for a in range(p) if m >> a & 1], (p,)) for m in range(1 << p)]
qm = (1 << q) - 1

least = 1 + (p - 2) + (q - 2)
cnt_all = 0
cnt_Afull = 0
lemmaR_fail = []
eq_sets = set()
eq_by_size = Counter()
excess = Counter()
Acount = Counter()
rank_of = {} if direct else None

def leaf(mask, r):
    global cnt_all, cnt_Afull
    cnt_all += 1
    if mask == 0:
        return
    chunks = [(mask >> (a * q)) & qm for a in range(p)]
    tot_p = 0
    for c in chunks:
        tot_p += rkq[c]
    tot_q = 0
    for b in range(q):
        col = 0
        for a in range(p):
            col |= ((chunks[a] >> b) & 1) << a
        tot_q += rkp[col]
    A = ()
    bound = 1
    if tot_p > r:
        A += (p,); bound += p - 2
    if tot_q > r:
        A += (q,); bound += q - 2
    Acount[A] += 1
    if r < bound:
        lemmaR_fail.append(mask)
    if len(A) == 2:
        cnt_Afull += 1
        if r == least:
            eq_sets.add(mask)
            eq_by_size[bin(mask).count("1")] += 1
        else:
            excess[r - least] += 1
    if rank_of is not None:
        rank_of[mask] = (r, A)

def rec(i, basis, mask):
    if i == g:
        leaf(mask, len(basis))
        return
    rec(i + 1, basis, mask)
    v = L.reduce_modp(vec[i], basis)
    for j, x in enumerate(v):
        if x:
            inv = pow(x, L.P - 2, L.P)
            rec(i + 1, basis + [(j, [(y * inv) % L.P for y in v])], mask | (1 << i))
            return
    rec(i + 1, basis, mask | (1 << i))

sys.setrecursionlimit(10000)
rec(0, [], 0)

# the trees of lines minus multiple points, from the definition
tm, ntrees = L.trees_minus(ps)
idx = {pt: i for i, pt in enumerate(pts)}
tree_masks = set()
tree_by_size = Counter()
for O in tm:
    m = 0
    for pt in O:
        m |= 1 << idx[pt]
    tree_masks.add(m)
    tree_by_size[len(O)] += 1

print(f"Z_{g} (primes {p}, {q}): every subset: {cnt_all} subsets (the empty one included)")
print(f"  A(O) by kind (number of nonempty subsets with that A): {dict(sorted(Acount.items()))}")
print(f"  Lemma R (rk >= 1 + sum over A(O) of (p-2)) fails for {len(lemmaR_fail)} subsets")
print(f"  subsets with A(O) = both primes: {cnt_Afull}; of the least rank {least}: {len(eq_sets)}, by size {dict(sorted(eq_by_size.items()))}")
print(f"  rank excess among the other subsets with A(O) = both primes: {dict(sorted(excess.items()))}")
print(f"  trees of lines: {ntrees}; different sets T minus N (N any set of multiple points): {len(tree_masks)}, by size {dict(sorted(tree_by_size.items()))}")
print(f"  the sets of least rank with A(O) = both primes are EXACTLY the trees minus multiple points: {eq_sets == tree_masks}")
if eq_sets != tree_masks:
    print("   least rank but not tree:", sorted(eq_sets - tree_masks)[:10])
    print("   tree but not least rank:", sorted(tree_masks - eq_sets)[:10])

if direct:
    # cross-check 1: A(O) from the definition (relations and common values in fractions), every nonempty subset
    bad = 0; n = 0
    # cross-check 2: rank by X^y modulo the cyclotomic polynomial Phi_g, in fractions
    def polymod_xpow(g):
        # Phi_g for g = p*q by division: Phi_g = (X^g - 1)(X - 1)/((X^p - 1)(X^q - 1))
        def mul(a, b):
            r = [0] * (len(a) + len(b) - 1)
            for i, x in enumerate(a):
                for j, y in enumerate(b):
                    r[i + j] += x * y
            return r
        def divexact(a, b):
            a = a[:]; out = [0] * (len(a) - len(b) + 1)
            for k in range(len(out) - 1, -1, -1):
                c = a[k + len(b) - 1] // b[-1]
                out[k] = c
                for j, y in enumerate(b):
                    a[k + j] -= c * y
            assert not any(a)
            return out
        xg = [-1] + [0] * (g - 1) + [1]
        num = mul(xg, [-1, 1])
        den = mul([-1] + [0] * (p - 1) + [1], [-1] + [0] * (q - 1) + [1])
        phi = divexact(num, den)
        deg = len(phi) - 1
        assert deg == dim and phi[-1] == 1
        res = []
        cur = [1] + [0] * (deg - 1)
        for y in range(g):
            res.append(cur[:])
            nxt = [0] + cur
            c = nxt[deg]
            nxt = [nxt[j] - c * phi[j] for j in range(deg)]
            cur = nxt
        return res
    xp = polymod_xpow(g)
    # the residue y of the point (a, b): y = a mod p, b mod q
    res_of = {}
    for y in range(g):
        res_of[(y % p, y % q)] = y
    badrank = 0
    for mask in range(1, 1 << g):
        O = [pts[i] for i in range(g) if mask >> i & 1]
        r, A = rank_of[mask]
        A2, kdim = L.A_direct(O, ps)
        n += 1
        if A2 != A or kdim != len(O) - r:
            bad += 1
        r2 = L.rank_exact_fraction([xp[res_of[pt]] for pt in O])
        if r2 != r:
            badrank += 1
    print(f"  cross-checks on all {n} nonempty subsets: A(O) from the definition (relations in fractions, common values; the slice values of every basis relation are equal) differs from the rank criterion, or the dimension of the relations differs, in {bad}; the rank by X^y modulo Phi_{g} in fractions differs in {badrank}")
