# Referee, second look: Proposition M2 (c) as returned (stated for every P) against the definition of F_q(P; v, e),
# for P that are not admissible, at the level of 11 with structure ((9,1^10); 0).  All 2^19 signings.
import itertools
from math import comb
import numpy as np
from tens19 import signs_full
M = 19
S = signs_full(M)

def n_sum(k, s):
    return 0 if (k + s) % 2 or abs(s) > k else comb(k, (k + s) // 2)

def by_definition(Sq, T, Sp, P, v, e):
    ok = np.ones(S.shape[0], dtype=bool)
    for j in Sq:
        ok &= S[:, j] == v
    for p in P:
        for j in Sp[p]:
            ok &= S[:, j] == e[p]
    ok &= S[:, T].sum(axis=1) == v + sum(e[p] * p for p in P if set(Sp[p]) <= set(T))
    return int(ok.sum())

def formula_as_returned(Sq, T, Sp, P, v, e):
    inside = [p for p in P if set(Sp[p]) <= set(T)]
    free = [j for j in T if all(j not in Sp[p] for p in P)]
    return n_sum(len(free), v + sum(e[p] for p in inside))

cases = [
 ("the first report's example: S_3 inside the class of nine, S_5 among the single elements, P = {3,5}",
  {3: [0, 1], 5: [9, 10, 11, 12]}, (3, 5)),
 ("S_3 and S_5 among the single elements, P = {3,5}", {3: [9, 10], 5: [11, 12, 13, 14]}, (3, 5)),
 ("S_5 and S_7 are the ten single elements, P = {5,7}", {5: [9, 10, 11, 12], 7: [13, 14, 15, 16, 17, 18]}, (5, 7)),
 ("S_3 cut: one element in the class of nine, one single element; S_5 inside the class of nine, P = {3,5}",
  {3: [0, 9], 5: [1, 2, 3, 4]}, (3, 5)),
]
T = list(range(9)); Sq = list(range(9, 19))
for name, Sp, P in cases:
    print(name)
    for v in (1, -1):
        for es in itertools.product((1, -1), repeat=2):
            e = dict(zip(P, es))
            d, f = by_definition(Sq, T, Sp, P, v, e), formula_as_returned(Sq, T, Sp, P, v, e)
            print(f"   v = {v:+d}, e = {es}: by the definition {d}, by the formula of (c) as returned {f}" + ("" if d == f else "   DIFFERENT"))
