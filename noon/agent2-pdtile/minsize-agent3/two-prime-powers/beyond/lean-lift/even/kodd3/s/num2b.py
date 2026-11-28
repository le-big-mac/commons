"""VARIANT after the referee's report (Lemma 4 (a')): the deficit of a prime q of type 3 is claimed only against
primes x WITH the single structure (x in S', or a smaller x outside S' of type 3 or good), not against type ns.
Everything else as in num2.py, whose head follows.
Theorem 5: the unconditional bound, by a complete case list over the 'configurations' of a decoration D of shape (S11)
at the primes of a set S_k.  Exact fractions.
A configuration: each q of S_k is 'ns' (q does not divide L', or D has not the single structure at q), or '3' (single
structure; b_1 or b_2 is one of its singles), or 'good' (single structure, its singles are not b_1, b_2); and a graph H
on the good primes (an edge: the two primes share a single element).
For a configuration and a set S' of good primes, Theorem 3' gives
   K_other(D) <= SQ - [SQ(S') - U(S')] - deficits,      U(S') >= E|W_odd| of the system on {3} u S',
 U by the recursion of Proposition 6:  U = K_fam if H[S'] has no edge; else, for a vertex q of S' with a neighbour,
   U(S') <= U(S' - q) + U(S' - nb(q)) - max over the independent sets I of S' - nb(q) - q of K_fam(3 u I)   (the best q).
 deficits of the primes q outside S': 'ns': f_q/4 (pattern {q});  '3': (f_q/4) sum of f_x over x in S' and over the
 earlier primes outside S' (patterns {q,x});  good with neighbours in S': the patterns {q,x} (x a neighbour in S') at
 f_q f_x/2 and {q,x,y} (x a neighbour, y in S') at f_q f_x f_y, each pattern once.
m(S_k) = min over the configurations of the max over S' of [SQ(S') - U(S') + deficits]; then K_other(D) <= SQ - m(S_k)."""
import itertools, sys, time
from fractions import Fraction as Fr
def f(p): return Fr(1, 2**(p - 2))
_K = {}
def K(V):
    V = tuple(sorted(V))
    if V in _K: return _K[V]
    tot = Fr(0)
    for k in range(1, len(V) + 1):
        for F in itertools.combinations(V, k):
            sums = {0}
            for p in F: sums |= {s + p for s in sums}
            pr = Fr(1)
            for p in V: pr *= f(p) if p in F else 1 - f(p)
            tot += pr * len(sums)
    _K[V] = tot / 2; return _K[V]
_SQ = {}
def SQ(S):
    S = tuple(sorted(S))
    if S not in _SQ:
        pr = Fr(1); e2 = Fr(0)
        for p in S: pr *= 1 + f(p)
        for p, q in itertools.combinations(S, 2): e2 += f(p) * f(q)
        _SQ[S] = Fr(1, 2) + pr - 1 - e2 / 2
    return _SQ[S]

def run(Sk):
    Sk = tuple(sorted(Sk)); n = len(Sk); t0 = time.time()
    pairs = list(itertools.combinations(Sk, 2))
    memoU = {}
    def U(S, E):
        """S: tuple of primes (sorted), E: frozenset of edges inside S"""
        key = (S, E)
        if key in memoU: return memoU[key]
        if not E: memoU[key] = K((3,) + S); return memoU[key]
        best = None
        for q in S:
            nb = {a if b == q else b for (a, b) in E if q in (a, b)}
            if not nb: continue
            R = tuple(x for x in S if x != q); ER = frozenset(e for e in E if q not in e)
            R0 = tuple(x for x in R if x not in nb); ER0 = frozenset(e for e in ER if e[0] in R0 and e[1] in R0)
            R0q = tuple(sorted(R0 + (q,)))
            low = max(K((3,) + I) for k in range(len(R0) + 1) for I in itertools.combinations(R0, k)
                      if not any((a, b) in ER0 for a, b in itertools.combinations(I, 2)))
            val = U(R, ER) + U(R0q, ER0) - low
            if best is None or val < best: best = val
        memoU[key] = best; return best
    worst = None; nconf = 0
    for types in itertools.product(("good", "ns", "3"), repeat=n):
        good = tuple(q for q, t in zip(Sk, types) if t == "good")
        gp = list(itertools.combinations(good, 2))
        for emask in range(1 << len(gp)):
            E = frozenset(gp[i] for i in range(len(gp)) if emask >> i & 1); nconf += 1
            best = None
            for k in range(len(good) + 1):
                for Sp in itertools.combinations(good, k):
                    Ein = frozenset(e for e in E if e[0] in Sp and e[1] in Sp)
                    tot = SQ(Sp) - U(Sp, Ein)
                    out = [q for q in Sk if q not in Sp]
                    for i, q in enumerate(out):
                        t = types[Sk.index(q)]
                        if t == "ns": tot += f(q) / 4
                        elif t == "3": tot += f(q) / 4 * sum(f(x) for x in list(Sp) + [x for x in out[:i] if types[Sk.index(x)] in ("3", "good")])
                        else:
                            nb = {a if b == q else b for (a, b) in E if q in (a, b)} & set(Sp)
                            tot += sum(f(q) * f(x) / 2 for x in nb)
                            tot += sum(f(q) * f(x) * f(y) for x, y in itertools.combinations(Sp, 2) if x in nb or y in nb)
                    if best is None or tot > best[0]: best = (tot, Sp)
            if worst is None or best[0] < worst[0]: worst = (best[0], types, sorted(E), best[1])
    return worst, nconf, time.time() - t0

SQ_hi = Fr(66088729718573642563, 10**20); SQ_lo = Fr(66088729718573642562, 10**20)
cs_lo, cs_hi = Fr(660887260980332245939973, 10**24), Fr(660887260980332245940468, 10**24)
from decimal import Decimal, getcontext
getcontext().prec = 40
def dec(x, places=22): return str((Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(10) ** -places))
for Sk in [tuple(int(x) for x in a.split(",")) for a in sys.argv[1:]]:
    (m, types, E, Sp), nconf, secs = run(Sk)
    g = SQ(Sk) - K((3,) + Sk)
    print("S_k =", Sk, ":", nconf, "configurations, %.0f s" % secs)
    print("   m(S_k) =", m, "=", dec(m, 24), "; G(S_k) =", g, "=", dec(g, 24), "; m = G(S_k):", m == g)
    print("   the minimum is at types", dict(zip(Sk, types)), "edges", E, "with S' =", Sp)
    print("   SQ - m(S_k) <", dec(SQ_hi - m, 22), "(upper end of SQ used); minus c*: between", dec(SQ_lo - m - cs_hi, 22), "and", dec(SQ_hi - m - cs_lo, 22), flush=True)
