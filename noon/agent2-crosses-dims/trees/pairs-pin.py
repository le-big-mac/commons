# pairs-pin.py K H [OUT.json] : does the pair form of the balance FIX the joinings between two points of the empty kind?  In exact fractions.
#
# Unknowns: the share pi(P) of every kind of column P, and the joinings E{P,Q} between every two kinds that can stand side by side (per
# point of the graph; a joining between two points of one kind is counted from both its ends).  Conditions, all true of every finite
# graph with K neighbours at every point and a perfect packing in H layers:
#   (z; P)   for every kind P and every layer z that P leaves uncovered: the joinings from P to kinds holding z number pi(P);
#   (all; P) for every kind P: the joinings from P number K pi(P);
#   (one)    the shares sum to 1.
# The program looks for multipliers y, one for each condition, such that the combination of the conditions with these multipliers reads
#        E{empty, empty} = y(one)                      (every other unknown cancels).
# If there are such multipliers, the conditions alone fix E{empty, empty}; the program then says what the formula of five.py gives
# (K (K-1) r(H+1) / Z).  A NEGATIVE value is a proof that no finite graph exists: joinings cannot be fewer than none.
# The multipliers are written to OUT.json and checked again there by plain multiplication.
import json, sys
from fractions import Fraction as F
K = int(sys.argv[1]); H = int(sys.argv[2]); OUT = sys.argv[3] if len(sys.argv) > 3 else None; A = F(1, K - 1)
def types(h):
    out = [()]
    def rec(start, cur):
        for z in range(start, h + 1):
            out.append(tuple(cur + [z])); rec(z + 3, cur + [z])
    rec(1, []); return out
T = types(H); n = len(T)
unc = []
for P in T:
    cov = set()
    for z in P: cov |= {z - 1, z, z + 1}
    unc.append([z for z in range(1, H + 1) if z not in cov])
pairs = [(i, j) for i in range(n) for j in range(i, n) if set(T[j]) <= set(unc[i]) and (i != j or not T[i])]
col = {('pi', i): i for i in range(n)}
for c, pq in enumerate(pairs): col[('E',) + pq] = n + c
ncol = n + len(pairs)
def E(i, j): return col[('E',) + ((i, j) if i <= j else (j, i))]
nb = [[] for _ in range(n)]
for i, j in pairs:
    nb[i].append(j)
    if i != j: nb[j].append(i)
rows = []; names = []                       # each row: a dict column -> coefficient; the right side is 0 but for the last row
for i in range(n):
    for z in unc[i]:
        r = {col[('pi', i)]: F(-1)}
        for j in nb[i]:
            if z in T[j]: r[E(i, j)] = r.get(E(i, j), 0) + 1
        rows.append(r); names.append(['layer', list(T[i]), z])
    r = {col[('pi', i)]: F(-K)}
    for j in nb[i]: r[E(i, j)] = r.get(E(i, j), 0) + 1
    rows.append(r); names.append(['all', list(T[i])])
rows.append({col[('pi', i)]: F(1) for i in range(n)}); names.append(['one']); m = len(rows)
# solve y^T M = e(target): Gaussian elimination on the transposed system, in fractions
target = E(0, 0); assert T[0] == ()
M = [[F(0)] * (m + 1) for _ in range(ncol)]                 # ncol equations in the m unknown multipliers
for ri, r in enumerate(rows):
    for c, v in r.items(): M[c][ri] = v
M[target][m] = F(1)
piv = []; row = 0
for c in range(m):
    p = next((i for i in range(row, ncol) if M[i][c] != 0), None)
    if p is None: continue
    M[row], M[p] = M[p], M[row]; d = M[row][c]; M[row] = [v / d for v in M[row]]
    for i in range(ncol):
        if i != row and M[i][c] != 0:
            f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[row])]
    piv.append(c); row += 1
solvable = all(M[i][m] == 0 for i in range(row, ncol))
r_ = [F(1), F(1), F(1)]
while len(r_) <= H + 3: r_.append(r_[-1] - A * r_[-2])
def pi(P):
    if not P: return F(K)
    w = (K * A if P[0] >= 3 else F(1)) * (K * A if P[-1] <= H - 2 else F(1))
    for a, b in zip(P, P[1:]): w *= (A if b - a == 3 else K * A * A)
    return w
form = K * (K - 1) * r_[H + 1] / sum(pi(P) for P in T)
if not solvable:
    print('k = %d, h = %d: %d kinds, %d pairs, %d conditions: the conditions do NOT fix the joinings of the empty kind with itself (the formula would give %s)' % (K, H, n, len(pairs), m, form)); sys.exit(0)
y = [F(0)] * m
for i, c in enumerate(piv): y[c] = M[i][m]
# check by plain multiplication: the combination has coefficient 1 at E{empty, empty} and 0 at every other unknown
comb = [F(0)] * ncol
for ri, r in enumerate(rows):
    for c, v in r.items(): comb[c] += y[ri] * v
assert comb[target] == 1 and all(comb[c] == 0 for c in range(ncol) if c != target)
val = y[m - 1]
print('k = %d, h = %d: %d kinds, %d pairs, %d conditions: a combination of %d of the conditions reads  E{empty, empty} = %s  (per point); the formula K (K-1) r(H+1) / Z gives %s: %s%s' % (
      K, H, n, len(pairs), m, sum(1 for v in y if v), val, form, 'THE SAME' if val == form else 'NOT the same', '; it is NEGATIVE: no finite graph' if val < 0 else ''))
if OUT:
    json.dump({'k': K, 'h': H, 'what': 'multipliers [condition, multiplier as "numerator/denominator"]; a condition is ["layer", P, z] (joinings from kind P to kinds holding the layer z, minus the share of P, is 0), ["all", P] (joinings from P minus k times the share of P is 0), or ["one"] (the shares sum to 1); the combination reads E{empty, empty} = value',
               'value': '%d/%d' % (val.numerator, val.denominator), 'multipliers': [[nm, '%d/%d' % (v.numerator, v.denominator)] for nm, v in zip(names, y) if v]}, open(OUT, 'w'))
