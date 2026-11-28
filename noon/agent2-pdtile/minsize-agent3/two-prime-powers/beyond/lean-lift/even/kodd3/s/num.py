"""The numbers of Theorems 3 to 5, in exact fractions.
K_fam(V): expected number of different sums  sum_{p in T} e_p p  over the odd subsets T of the flat primes (each p of V
flat with probability f_p = 2^-(p-2), signs e_p uniform, all independent) -- computed from this definition, and compared
with Road C's formula (1/2) E[sigma(F); F nonempty] and with the fractions of the texts.
SQ(S) = 1/2 + prod_{p in S}(1+f_p) - 1 - (1/2) sum_{p<q in S} f_p f_q;   G(S) = SQ(S) - K_fam({3} u S).
Then, for a set S_k of primes >= 5, the minimum over the 'ways to fail' of  G(S) + sum of deficits  (Theorem 5)."""
import itertools, sys
from fractions import Fraction as Fr

def f(p): return Fr(1, 2**(p - 2))
def kfam_def(V):
    tot = Fr(0)
    for k in range(1, len(V) + 1):
        for F in itertools.combinations(V, k):
            pr = Fr(1)
            for p in V: pr *= f(p) if p in F else 1 - f(p)
            cnt = 0
            for e in itertools.product((1, -1), repeat=k):
                sums = set()
                for mask in range(1, 1 << k):
                    if bin(mask).count("1") % 2: sums.add(sum(e[i] * F[i] for i in range(k) if mask >> i & 1))
                cnt += len(sums)
            tot += pr * Fr(cnt, 2**k)
    return tot
def kfam_sigma(V):
    tot = Fr(0)
    for k in range(1, len(V) + 1):
        for F in itertools.combinations(V, k):
            sums = {0}
            for p in F: sums |= {s + p for s in sums}
            pr = Fr(1)
            for p in V: pr *= f(p) if p in F else 1 - f(p)
            tot += pr * len(sums)
    return tot / 2
def SQ(S):
    pr = Fr(1); e2 = Fr(0)
    for p in S: pr *= 1 + f(p)
    for p, q in itertools.combinations(S, 2): e2 += f(p) * f(q)
    return Fr(1, 2) + pr - 1 - e2 / 2
_G = {}
def G(S):
    S = tuple(sorted(S))
    if S not in _G: _G[S] = SQ(S) - kfam_sigma((3,) + S)
    return _G[S]

print("checks of K_fam (definition = sigma formula = the texts' fractions):")
for V, known in [((3, 5), Fr(5, 8)), ((3, 5, 7), Fr(337, 512)), ((3, 5, 7, 11), Fr(86549, 131072)),
                 ((3, 5, 11, 13), Fr(21058579, 33554432)), ((3, 5, 7, 11, 13), Fr(354788671, 536870912))]:
    a, b = kfam_def(V), kfam_sigma(V); print(" ", V, a, a == b == known)
V8 = (3, 5, 7, 11, 13, 17, 19); print(" ", V8, "definition = sigma formula:", kfam_def(V8) == kfam_sigma(V8))
print("G(S) = SQ(S) - K_fam(3 u S):")
for S in [(5,), (5, 7), (5, 7, 11), (5, 11, 13), (5, 7, 11, 13), (5, 7, 11, 13, 17), (5, 7, 11, 13, 19),
          (5, 7, 11, 13, 17, 19), (5, 7, 11, 13, 17, 19, 23)]:
    g = G(S); print("  S =", S, " G =", g, "= %.6e" % float(g), " SQ(S) =", SQ(S))

# SQ: enclosure from the texts (Road C, C2 (c), with the primes up to 73)
SQ_lo, SQ_hi = Fr(66088729718573642562, 10**20), Fr(66088729718573642563, 10**20)
cstar_lo, cstar_hi = Fr(660887260980332245939973, 10**24), Fr(660887260980332245940468, 10**24)

def best_bound(Sk):
    """min over the maximal good sets S (all subsets tried) and over the types of the primes outside S of
    G(S) + sum of deficits.  Types of q outside S: 'ns' (not in the modulus, or no single structure): f_q/4, claims the
    pattern {q}; '3' (single, shares an element with the two singles of 3): (f_q/4) * sum of f_x over x in S and over the
    earlier primes outside S, claims the patterns {q,x}; 'inc' (single, compatible with 3, shares an element with the
    singles of some x in S): f_q f_x (1/2 + sum_{y in S, y != x} f_y), claims {q,x} and {q,x,y}; needs S nonempty."""
    Sk = tuple(sorted(Sk)); worst = None
    for k in range(len(Sk) + 1):
        for S in itertools.combinations(Sk, k):
            out = [q for q in Sk if q not in S]
            for types in itertools.product(("ns", "3", "inc"), repeat=len(out)):
                if not S and "inc" in types: continue
                tot = G(S); okay = True
                for i, (q, t) in enumerate(zip(out, types)):
                    if t == "ns": tot += f(q) / 4
                    elif t == "3": tot += f(q) / 4 * sum(f(x) for x in list(S) + out[:i])
                    else: tot += min(f(q) * f(x) * (Fr(1, 2) + sum(f(y) for y in S if y != x)) for x in S)
                # a decoration all of whose primes of S_k are of type '3' or 'ns' with S empty: allowed, tot as computed
                if worst is None or tot < worst[0]: worst = (tot, S, tuple(zip(out, types)))
    return worst
print("Theorem 5: for every D of shape (S11), K_other(D) <= SQ - m(S_k), m(S_k) = the minimum below")
for Sk in [(5, 7, 11, 13), (5, 7, 11, 13, 17), (5, 7, 11, 13, 19), (5, 7, 11, 13, 17, 19), (5, 7, 11, 13, 17, 19, 23)]:
    m, S, types = best_bound(Sk); g = G(Sk)
    print("  S_k =", Sk, ": m =", m, "= %.6e" % float(m), "; G(S_k) = %.6e" % float(g), "; m = G(S_k):", m == g,
          "; attained at S =", S, "types", types)
    print("      SQ - m < %.13f ;  SQ - m - c* in (%.4e, %.4e)" % (float(SQ_hi - m) + 1e-13, float(SQ_lo - m - cstar_hi), float(SQ_hi - m - cstar_lo)))
print("SQ in (%.20f, %.20f); c* in (%.22f, %.22f)" % (float(SQ_lo), float(SQ_hi), float(cstar_lo), float(cstar_hi)))
print("SQ - c* in (%.6e, %.6e)" % (float(SQ_lo - cstar_hi), float(SQ_hi - cstar_lo)))
m4 = G((5, 7, 11, 13)); print("19/2^29 =", Fr(19, 2**29), "= G({5,7,11,13}):", m4 == Fr(19, 2**29))
from decimal import Decimal, getcontext
getcontext().prec = 30
for Sk in [(5, 7, 11, 13), (5, 7, 11, 13, 19), (5, 7, 11, 13, 17, 19)]:
    m = best_bound(Sk)[0]; ub = SQ_hi - m
    print("  S_k =", Sk, " SQ_hi - m =", Decimal(ub.numerator) / Decimal(ub.denominator))
