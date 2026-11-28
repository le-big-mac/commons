"""Is the recursion U(H) of Proposition 5 always <= K_fam?  Every graph H on S (3 added as an isolated vertex), exact.
usage: ucheck.py p1,p2,..."""
import sys, itertools
from fractions import Fraction as Fr
args = sys.argv[1:]; sys.argv = sys.argv[:1]
from num2 import K
S = tuple(int(x) for x in args[0].split(","))
memoU = {}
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
        low = max(K((3,) + I) for k in range(len(R0) + 1) for I in itertools.combinations(R0, k)
                  if not any((a, b) in ER0 for a, b in itertools.combinations(I, 2)))
        val = U(R, ER) + U(tuple(sorted(R0 + (q,))), ER0) - low
        if best is None or val < best: best = val
    memoU[key] = best; return best
pairs = list(itertools.combinations(S, 2)); kf = K((3,) + S); above = 0; worst = None; n = 0
for mask in range(1, 1 << len(pairs)):
    E = frozenset(pairs[i] for i in range(len(pairs)) if mask >> i & 1); u = U(S, E); n += 1
    if u > kf: above += 1
    if worst is None or u - kf > worst[0]: worst = (u - kf, sorted(E))
print("S =", S, ": graphs with an edge:", n, "; U(H) > K_fam in", above, "; largest U(H) - K_fam =", worst[0], "=", float(worst[0]), "at", worst[1])
