"""agent3, 13 Dec 2026.  Whole-numbered weights for the 4 x 4 window (three layers), found by a solver; the check is
another program's work (check_weights.py), so nothing here need be trusted.

Sought: a whole number G(d) for every filling d of a part 3 wide and 4 high, and F(e) for every filling e of a part
4 wide and 3 high, such that for EVERY filling c of the 4 x 4 window

    7 * weight(c)  <=  NUM  +  G(right part of c) - G(left part of c)  +  F(top part of c) - F(bottom part of c),

where for W: weight(c) = the number of filled columns of c and NUM = 48 (so weight/16 <= 3/7 + differences/112),
and for V: weight(c) = the number of cells covered by the centres of c and NUM = 304 (weight/16 <= 19/7 + ...).
Summed over all positions of a window in an arrangement that repeats, the differences cancel.

usage: exact_weights.py W|V OUT.json BOUND SECONDS WORKERS"""
import sys, json, time, itertools
from ortools.sat.python import cp_model
kind, out, BOUND, secs, workers = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
assert kind in ('W', 'V'); h, a, b = 3, 4, 4; NUM = {'W': 48, 'V': 304}[kind]
ok1 = lambda p, q: p == 0 or q == 0 or abs(p - q) >= 2
ok2 = lambda p, q: p == 0 or q == 0 or p != q
def rows(w):
    return [r for r in itertools.product(range(h + 1), repeat=w)
            if all(ok1(r[i], r[i + 1]) for i in range(w - 1)) and all(ok2(r[i], r[i + 2]) for i in range(w - 2))]
def adj(r, s): return all(ok1(r[i], s[i]) for i in range(len(r))) and all(ok2(r[i], s[i + 1]) and ok2(r[i + 1], s[i]) for i in range(len(r) - 1))
def two(r, t): return all(ok2(r[i], t[i]) for i in range(len(r)))
R = rows(a); n = len(R)
A = [[j for j in range(n) if adj(R[i], R[j])] for i in range(n)]; T = [frozenset(j for j in range(n) if two(R[i], R[j])) for i in range(n)]
F4 = []
def grow(st):
    if len(st) == b: F4.append(tuple(st)); return
    for k in A[st[-1]]:
        if len(st) < 2 or k in T[st[-2]]: st.append(k); grow(st); st.pop()
for i in range(n): grow([i])
assert len(F4) == 90372
cover = lambda m: 0 if m == 0 else 5 + (1 if m > 1 else 0) + (1 if m < h else 0)
wt = (lambda m: 1 if m else 0) if kind == 'W' else cover
S = lambda rr: '/'.join(''.join(str(m) for m in r) for r in rr)          # a part as text: rows from the bottom, marks from the left
t0 = time.time(); M = cp_model.CpModel(); G, Fv = {}, {}
def var(d, key):
    if key not in d: d[key] = M.NewIntVar(-BOUND, BOUND, '')
    return d[key]
for st in F4:
    rr = [R[i] for i in st]; w = sum(wt(m) for r in rr for m in r)
    L = S([r[:-1] for r in rr]); Rt = S([r[1:] for r in rr]); Bo = S(rr[:-1]); To = S(rr[1:])
    M.Add(var(G, Rt) - var(G, L) + var(Fv, To) - var(Fv, Bo) >= 7 * w - NUM)
assert len(G) == 6838 and len(Fv) == 6838
zero = S([(0, 0, 0)] * 4); M.Add(G[zero] == 0); M.Add(Fv[S([(0, 0, 0, 0)] * 3)] == 0)          # the weights are fixed only up to a constant
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_search_workers = workers
st = sv.Solve(M); name = sv.StatusName(st); print(kind, 'bound', BOUND, name, '%.1f s' % (time.time() - t0), flush=True)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    json.dump({'kind': kind, 'NUM': NUM, 'G': {k: sv.Value(v) for k, v in G.items()}, 'F': {k: sv.Value(v) for k, v in Fv.items()}}, open(out, 'w'))
    print('written', out, 'largest |G|', max(abs(sv.Value(v)) for v in G.values()), 'largest |F|', max(abs(sv.Value(v)) for v in Fv.values()))
