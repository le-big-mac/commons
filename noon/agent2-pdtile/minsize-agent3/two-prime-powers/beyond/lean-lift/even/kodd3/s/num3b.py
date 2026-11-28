"""VARIANT after the referee's report (Lemma 4 (a')): in group 1 the deficit of a prime of type 3 is claimed only
against primes with the single structure.  Group 2 is unchanged (there S_6 is all good).  Head of num3.py follows.
Theorem 5 with the prime 23 added to S_6 = {5,7,11,13,17,19}.  Exact fractions.  (No arguments.)
Group 1: the configurations of S_6 other than the perfect one (all good, no edge): m2 = the least of their bounds
         (the bound of num2.py, which ignores 23: its deficits are >= 0).
Group 2: S_6 perfect, and 23 is  'ns': G(S_6) + f_23/4;  '3': G(S_6) + (f_23/4) sum_{x in S_6} f_x;
         good without neighbour: G(S_7);  good with the neighbours N (nonempty subset of S_6): the larger of
         (A) G(S_6) + the patterns {23,x} (x in N) at f f/2 and {23,x,y} (x in N, y in S_6) at f f f, and
         (B) SQ(S_7) - [K(V - 23) + K(V - N) - K(V - N - 23)],  V = {3} u S_7   (Proposition 6 for the star at 23).
m(S_7) = the least of all these."""
import itertools, sys, time
from fractions import Fraction as Fr
sys.argv = sys.argv[:1]
from num2 import f, K, SQ, dec, SQ_hi, SQ_lo, cs_lo, cs_hi
S6 = (5, 7, 11, 13, 17, 19); S7 = S6 + (23,)
def G(S): return SQ(S) - K((3,) + tuple(S))
def run_excluding_perfect(Sk):
    n = len(Sk); memoU = {}
    def U(S, E):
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
    worst = None
    for types in itertools.product(("good", "ns", "3"), repeat=n):
        good = tuple(q for q, t in zip(Sk, types) if t == "good")
        gp = list(itertools.combinations(good, 2))
        for emask in range(1 << len(gp)):
            if emask == 0 and len(good) == n: continue          # the perfect configuration
            E = frozenset(gp[i] for i in range(len(gp)) if emask >> i & 1)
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
    return worst
t0 = time.time()
m2, types, E, Sp = run_excluding_perfect(S6)
print("Group 1: least bound over the non-perfect configurations of S_6: m2 =", m2, "=", dec(m2, 24))
print("   at types", dict(zip(S6, types)), "edges", E, "S' =", Sp, "(%.0f s)" % (time.time() - t0))
g6, g7 = G(S6), G(S7)
print("G(S_6) =", g6, "=", dec(g6, 24)); print("G(S_7) =", g7, "=", dec(g7, 24))
print("m2 >= G(S_7):", m2 >= g7)
V = (3,) + S7; q = 23; least = None
vals = {"ns": g6 + f(q) / 4, "3": g6 + f(q) / 4 * sum(f(x) for x in S6), "good, no neighbour": g7}
for k in range(1, 7):
    for N in itertools.combinations(S6, k):
        A = g6 + sum(f(q) * f(x) / 2 for x in N) + sum(f(q) * f(x) * f(y) for x, y in itertools.combinations(S6, 2) if x in N or y in N)
        star = K(tuple(p for p in V if p != q)) + K(tuple(p for p in V if p not in N)) - K(tuple(p for p in V if p not in N and p != q))
        B = SQ(S7) - star
        vals["good, neighbours %s" % (N,)] = max(A, B)
for name, v in vals.items():
    if least is None or v < least[0]: least = (v, name)
bad = [name for name, v in vals.items() if v < g7]
print("Group 2:", len(vals), "cases; least", dec(least[0], 24), "at", least[1], "; cases below G(S_7):", bad)
m7 = min(m2, least[0])
print("m(S_7) =", m7, "=", dec(m7, 24), "; equal to G(S_7):", m7 == g7)
print("SQ - m(S_7) <", dec(SQ_hi - m7, 22), "; minus c*: between", dec(SQ_lo - m7 - cs_hi, 24), "and", dec(SQ_hi - m7 - cs_lo, 24))
