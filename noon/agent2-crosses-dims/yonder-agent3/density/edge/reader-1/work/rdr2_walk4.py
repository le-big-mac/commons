# Reader, second look: does one closed walk of three slices by itself force 21 at width 4, for every table
# with (4) and (5)?  A linear programme of the reader's own (floating point), then the same in fractions
# from the rows that carry it.
# usage: python -I -B rdr2_walk4.py RESULT.json(with "cells" and "walks")
import sys, json, itertools
import numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
from fractions import Fraction as Fr
J = json.load(open(sys.argv[1]))
cells = [tuple(c) for c in J["cells"]]
WD = J["Wd"]; W = WD - 2
w = {1: 7, 2: 7, 3: 6, 4: 1}
def dist(a, b): return abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])
def fillings(cs):
    out = []; cur = []
    def rec(k):
        if k == len(cs): out.append(tuple(cur)); return
        rec(k + 1)
        if all(dist(cs[k], d) >= 3 for d in cur):
            cur.append(cs[k]); rec(k + 1); cur.pop()
    rec(0); return out
key = lambda d: tuple(sorted(d))
var = {}
def term(d):
    """G(d) = sign * g[variable]; None if G(d) = 0 by (4)"""
    d = key(d); f = key([(1 - u, v, z) for (u, v, z) in d])
    if f == d: return None
    if d < f: return (var.setdefault(d, len(var)), 1)
    return (var.setdefault(f, len(var)), -1)
wins = fillings([(x, y, z) for x in (0, 1, 2) for y in (0, 1, 2) for z in (1, 2, 3, 4)])
rows = []          # each: (dict var -> coefficient, right side):   sum coef * g  >=  rhs      ((5): G(R) - G(L) + G(T) - G(B) >= 7 val - 189)
for c in wins:
    co = {}
    for d, s in (([(x - 1, y, z) for (x, y, z) in c if x >= 1], 1), ([(x, y, z) for (x, y, z) in c if x <= 1], -1),
                 ([(y - 1, x, z) for (x, y, z) in c if y >= 1], 1), ([(y, x, z) for (x, y, z) in c if y <= 1], -1)):
        t = term(d)
        if t: co[t[0]] = co.get(t[0], 0) + s * t[1]
    rows.append((co, 7 * sum(w[z] for (_, _, z) in c) - 189))
nG = len(var); print("table variables:", nG, " rows (5):", len(rows))

def walk_row(masks):
    """for the closed walk of slices: (sum of the parts of 63 L that do not hang on G, dict var -> coefficient c with  sum over the walk of 63 L = ksum - sum c*g)"""
    sl = [[cells[i] for i in range(len(cells)) if m >> i & 1] for m in masks]
    L = len(sl); ksum = 0; co = {}
    for j in range(L):
        reg = [(x, t, z) for t in (0, 1, 2) for (x, z) in sl[(j + t) % L]]
        assert all(dist(p, q) >= 3 for p, q in itertools.combinations(reg, 2)), "not a filling"
        for face in ("A", "B"):
            cc = [(x, t, z) for (x, t, z) in reg if z <= 4] if face == "A" else [(z, t, x) for (x, t, z) in reg if x <= 4]
            W1 = sum(w[d] for (r, t, d) in cc if r == 1 and t == 1); W2 = sum(w[d] for (r, t, d) in cc if r == 2 and t == 1)
            n1 = sum(1 for (r, t, d) in cc if r == 1 and t == 1 and d <= 3)
            ksum += -189 + 42 * W1 + 21 * W2 - 63 * n1
            for i in range(1, W + 1):
                ksum += 7 * sum(w[d] for (r, t, d) in cc if i <= r <= i + 2) - 189
            t_ = term([(r - W - 1, t, d) for (r, t, d) in cc if r >= W + 1])
            if t_: co[t_[0]] = co.get(t_[0], 0) + t_[1]
        cs = set(reg)
        for x in (1, 2, 3):
            for z in (1, 2, 3):
                if not any(q in cs for q in ((x, 1, z), (x - 1, 1, z), (x + 1, 1, z), (x, 0, z), (x, 2, z), (x, 1, z - 1), (x, 1, z + 1))):
                    ksum += 63
    return ksum, co, L

def least(walks, bound=None):
    """the least Lambda with: (5), and for each walk  (ksum - sum c g)/L <= Lambda"""
    n = len(var) + 1
    R = []; C = []; V = []; b = []
    for (co, rhs) in rows:          # -sum co g <= -rhs
        r = len(b)
        for v, s in co.items():
            if s: R.append(r); C.append(v); V.append(-float(s))
        b.append(-float(rhs))
    for (ksum, co, L) in walks:     # ksum - sum c g - L Lambda <= 0
        r = len(b)
        for v, s in co.items():
            if s: R.append(r); C.append(v); V.append(-float(s))
        R.append(r); C.append(n - 1); V.append(-float(L)); b.append(-float(ksum))
    A = sp.coo_matrix((V, (R, C)), shape=(len(b), n)).tocsr(); cost = np.zeros(n); cost[n - 1] = 1.0
    bd = [(None, None) if bound is None else (-bound, bound)] * (n - 1) + [(None, None)]
    r = linprog(cost, A_ub=A, b_ub=np.array(b), bounds=bd, method="highs")
    return r

for wk in J["walks"]:
    for name, masks in (("as it stands", wk), ("read backwards", wk[::-1])):
        _ = walk_row(masks)          # makes sure every variable is known before the programme is built
for wk in J["walks"]:
    for name, masks in (("as it stands", wk), ("read backwards", wk[::-1])):
        ksum, co, L = walk_row(masks)
        for bound in (5000.0, None):
            r = least([(ksum, co, L)], bound)
            print("walk of %d slices %s (%s): sum without G %d; entries held to %s: status %d, least Lambda %s" % (
                L, masks, name, ksum, bound, r.status, ("%.9f" % r.x[-1]) if r.status == 0 else r.message[:60]))
            if r.status == 0 and bound is None and L == 3:
                # the rows that carry it, and the same in fractions: sum over rows of y_r * (row r) must give the walk's G-combination
                y = -np.asarray(r.ineqlin.marginals)          # multipliers, >= 0
                used = [(i, y[i]) for i in range(len(rows)) if y[i] > 1e-9]
                print("   rows (5) with a share:", len(used), " share of the walk's row: %.9f" % y[len(rows)])
                yw = Fr(y[len(rows)]).limit_denominator(1000)
                ys = [(i, Fr(v).limit_denominator(1000)) for i, v in used]
                tot = {}
                for i, f in ys:
                    for v, s in rows[i][0].items(): tot[v] = tot.get(v, 0) + f * s
                rhs = sum(f * rows[i][1] for i, f in ys)
                # yw * (ksum - sum c g) <= yw * L * Lambda   and   sum_r y_r (sum co g) >= sum_r y_r rhs_r ;  if  sum_r y_r co = yw * c  (as rows in g) then
                # yw * L * Lambda >= yw * ksum - sum_r y_r co . g ... the g's cancel only if the two combinations agree:
                same = all(tot.get(v, 0) == yw * co.get(v, 0) for v in set(tot) | set(co))
                print("   in fractions: share of the walk's row", yw, "; the rows' combination equals the walk's G-terms:", same,
                      "; then Lambda >= (ksum - (sum of shares * right sides)/share)/L =", (ksum - rhs / yw) / L if same else None)
