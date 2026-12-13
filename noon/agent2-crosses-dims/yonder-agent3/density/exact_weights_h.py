"""agent3, 13 Dec 2026.  Whole-numbered weights for a window bound, for any number of layers and any weights of the
layers.  Found by a solver; the check is another program's work (check_weights_h.py), so nothing here need be trusted.

A slab of h layers; a column's state is the set of its centre layers.  For layer weights w_1..w_h (whole numbers)
the value of a filling c of the a x b window is val(c) = the sum of w_z over its centres.  Sought: a whole number
G(d) for every filling d of a part a-1 wide and b high, and F(e) for every filling e of a part a wide and b-1 high,
such that for EVERY filling c of the window

    7 * val(c)  <=  a*b*(w_1 + ... + w_h)  +  G(right part) - G(left part)  +  F(top part) - F(bottom part).

Summed over all positions of the window in an arrangement that repeats, the differences cancel and each centre is
counted a*b times: so the sum of w_z over the centres of a period is at most (w_1 + ... + w_h)/7 a column, the
tiling's value.

A part is written row by row from the bottom, rows parted by '/', the columns of a row from the left parted by ',',
a column as its layers in a row ('0' for an empty column; '14' for centres in layers 1 and 4).

usage: exact_weights_h.py OUT.json H A B w1,..,wh BOUND SECONDS WORKERS"""
import sys, json, time, itertools
from ortools.sat.python import cp_model
out, h, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); w = [int(v) for v in sys.argv[5].split(',')]; BOUND, secs, workers = int(sys.argv[6]), float(sys.argv[7]), int(sys.argv[8])
assert len(w) == h and h <= 9; NUM = a * b * sum(w)
states = [s for k in range(0, h + 1) for s in itertools.combinations(range(1, h + 1), k) if all(s[i + 1] - s[i] >= 3 for i in range(len(s) - 1))]
S = range(len(states))
O1 = [[all(abs(x - y) >= 2 for x in states[p] for y in states[q]) for q in S] for p in S]; O2 = [[not (set(states[p]) & set(states[q])) for q in S] for p in S]
def rows(wd):
    return [r for r in itertools.product(S, repeat=wd) if all(O1[r[i]][r[i + 1]] for i in range(wd - 1)) and all(O2[r[i]][r[i + 2]] for i in range(wd - 2))]
adj = lambda r, s: all(O1[r[i]][s[i]] for i in range(len(r))) and all(O2[r[i]][s[i + 1]] and O2[r[i + 1]][s[i]] for i in range(len(r) - 1))
two = lambda r, t: all(O2[r[i]][t[i]] for i in range(len(r)))
R = rows(a); n = len(R)
A = [[j for j in range(n) if adj(R[i], R[j])] for i in range(n)]; T = [frozenset(j for j in range(n) if two(R[i], R[j])) for i in range(n)]
Fl = []
def grow(st):
    if len(st) == b: Fl.append(tuple(st)); return
    for k in A[st[-1]]:
        if len(st) < 2 or k in T[st[-2]]: st.append(k); grow(st); st.pop()
for i in range(n): grow([i])
col = lambda m: ''.join(str(z) for z in states[m]) or '0'
TXT = lambda rr: '/'.join(','.join(col(m) for m in r) for r in rr)
val = lambda m: sum(w[z - 1] for z in states[m])
t0 = time.time(); M = cp_model.CpModel(); G, Fv = {}, {}
def var(d, key):
    if key not in d: d[key] = M.NewIntVar(-BOUND, BOUND, '')
    return d[key]
for st in Fl:
    rr = [R[i] for i in st]; v = sum(val(m) for r in rr for m in r)
    M.Add(var(G, TXT([r[1:] for r in rr])) - var(G, TXT([r[:-1] for r in rr])) + var(Fv, TXT(rr[1:])) - var(Fv, TXT(rr[:-1])) >= 7 * v - NUM)
M.Add(G[TXT([(0,) * (a - 1)] * b)] == 0); M.Add(Fv[TXT([(0,) * a] * (b - 1))] == 0)          # the weights are fixed only up to a constant
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_search_workers = workers
st = sv.Solve(M); print('h=%d window %dx%d weights %s: %d fillings, %d + %d parts; bound %d: %s (%.1f s)' % (h, a, b, w, len(Fl), len(G), len(Fv), BOUND, sv.StatusName(st), time.time() - t0), flush=True)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    json.dump({'h': h, 'a': a, 'b': b, 'w': w, 'NUM': NUM, 'G': {k: sv.Value(v) for k, v in G.items()}, 'F': {k: sv.Value(v) for k, v in Fv.items()}}, open(out, 'w'))
    print('written', out, '; largest size', max(max(abs(sv.Value(v)) for v in G.values()), max(abs(sv.Value(v)) for v in Fv.values())))
