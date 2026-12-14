"""agent3, 13 Dec 2026.  A look at home, not sealed: what is ONE EDGE of a box worth?

Setting (see NOTES of 14:35 and after).  A box with every side 6 or more; C cells pairwise three steps apart;
phi = for every centre the number of faces it lies on; U = cells in no cross.  7|C| - cells = sum(phi) - U.
For each face, its shell is the three layers next to it; face weights w = (7, 7, 6, 1) for layers 1..4 from the face.
Windows of 3 x 3 columns on the face, four layers deep.  A table G on the parts 2 x 3 (two columns wide, three long),
with G(part mirrored across its width) = -G(part) and H = G of the transposed part, valid if for every filling c
    7 val(c) <= 189 + G(right) - G(left) + H(top) - H(bottom).                                       (*)
Summed over a face, (*) leaves one term at each of the four walls, -G(the two columns next to the wall, read from
the wall inward, three long), and with the count of what a centre near a wall covers this gives for an edge where
faces A and B meet, for each slice y along it (c = the corner beam, 4 x 4 cells across, slices y-1, y, y+1):
    63 L(c) = -378 + 42 (W1 + W1') + 21 (W2 + W2') - 63 (n1 + n1') + 63 u - G(part_A) - G(part_B)
W1, W2: the face weights of the centres of slice y in the first and second column from the wall, for face A; n1: the
centres of slice y on the wall within A's shell; primes: the same for B; u: the uncovered cells of slice y among the
9 cells within three of both faces.  Then  sum(phi) - U <= const + sum over the 12 edges and their slices of L,
and sum of L along an edge <= (slices) * Lambda/63 + const, Lambda the least number with potentials Phi on the
two-slice states:  63 L(c) + Phi(first two slices) - Phi(last two slices) <= Lambda  for every corner-beam filling.
This program minimises Lambda over the table G and Phi together (one linear programme, floating point), and then
tests the whole reckoning on the reader's beam of 6 by 6 columns (period 52), where sum(phi) - U = 4 exactly.
THIRD FORM (edge_lp_c.py): in 63 L the term -G(part_A) is replaced by (7 val - 189) of the two windows nearest A's wall, taken exactly, and -G of the
part of columns 3 and 4 (the cut after them); likewise for B.  For a face six columns wide the two walls' cut terms cancel, so on the reader's
beam the test must give exactly 252.
FOURTH FORM (edge_exact.py): no linear programme; a solver is asked for whole numbers G and Phi with Lambda given.
usage: edge_exact_b.py OUT.json SECONDS GBOUND LAMBDA WORKERS SCALE      (LAMBDA already times SCALE)"""
import sys, json, time, itertools
import numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
out, secs = sys.argv[1], float(sys.argv[2]); GB = int(sys.argv[3]); LAMBDA = int(sys.argv[4]); workers = int(sys.argv[5]); SCALE = int(sys.argv[6]); t0 = time.time()          # edge_exact_b: every constant times SCALE, so that G and Phi may be fractions with that denominator; LAMBDA is given already scaled          # edge_exact: whole numbers by a solver, Lambda fixed          # edge_lp_b: the box for G is an argument; the best fillings are printed
W = {1: 7, 2: 7, 3: 6, 4: 1}
far = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1]) + abs(p[2] - q[2]) >= 3
def fillings(cells):
    res = []
    def go(i, ch):
        if i == len(cells): res.append(frozenset(ch)); return
        go(i + 1, ch)
        c = cells[i]
        if all(far(c, d) for d in ch): ch.append(c); go(i + 1, ch); ch.pop()
    go(0, []); return res
# ---- the face window: columns (x, y) in 3 x 3, layers 1..4
win = fillings([(x, y, z) for x in range(3) for y in range(3) for z in (1, 2, 3, 4)]); assert len(win) == 6838
# a part: frozenset of (u, v, z), u in {0,1} (across), v in {0,1,2} (along)
flip = lambda d: frozenset((1 - u, v, z) for (u, v, z) in d)
key = lambda d: tuple(sorted(d))
var = {}          # canonical part -> variable number
def G_term(d):
    """returns (variable number, sign) or None when G(d) must be 0"""
    f = flip(d)
    if f == d: return None
    a, b = key(d), key(f)
    if a < b: return (var.setdefault(a, len(var)), 1.0)
    return (var.setdefault(b, len(var)), -1.0)
left = lambda c: frozenset((x, y, z) for (x, y, z) in c if x <= 1); right = lambda c: frozenset((x - 1, y, z) for (x, y, z) in c if x >= 1)
bottomT = lambda c: frozenset((y, x, z) for (x, y, z) in c if y <= 1); topT = lambda c: frozenset((y - 1, x, z) for (x, y, z) in c if y >= 1)          # transposed: across = y, along = x
rows, cols, vals, rhs = [], [], [], []
def add_row(terms, b):
    r = len(rhs)
    for (v, s) in terms: rows.append(r); cols.append(v); vals.append(s)
    rhs.append(b)
for c in win:          # (*):  -G(right) + G(left) - H(top) + H(bottom) <= 189 - 7 val
    t = []
    for d, s in ((right(c), -1.0), (left(c), 1.0), (topT(c), -1.0), (bottomT(c), 1.0)):
        g = G_term(d)
        if g: t.append((g[0], s * g[1]))
    add_row(t, 189 - 7 * sum(W[z] for (_, _, z) in c))
nG = len(var); n_face = len(rhs)
# ---- the corner beam: cells (x, y, z), x and z in 1..4 (across), y in 0..2 (along)
beam = fillings([(x, y, z) for y in range(3) for x in (1, 2, 3, 4) for z in (1, 2, 3, 4)]); assert len(beam) == 90372
st = {}
def state(c, y0):
    k = tuple(sorted((x, y - y0, z) for (x, y, z) in c if y in (y0, y0 + 1)))
    return st.setdefault(k, len(st))
def local(c):
    """the part of 63 L that does not hang on G, and the two parts"""
    mid = [p for p in c if p[1] == 1]
    W1 = sum(W[z] for (x, y, z) in mid if x == 1); W2 = sum(W[z] for (x, y, z) in mid if x == 2); n1 = sum(1 for (x, y, z) in mid if x == 1 and z <= 3)
    W1b = sum(W[x] for (x, y, z) in mid if z == 1); W2b = sum(W[x] for (x, y, z) in mid if z == 2); n1b = sum(1 for (x, y, z) in mid if z == 1 and x <= 3)
    cov = set()
    for (x, y, z) in c:
        for (a, b_, d) in ((x, y, z), (x + 1, y, z), (x - 1, y, z), (x, y + 1, z), (x, y - 1, z), (x, y, z + 1), (x, y, z - 1)): cov.add((a, b_, d))
    u = sum(1 for x in (1, 2, 3) for z in (1, 2, 3) if (x, 1, z) not in cov)
    # edge_lp_c: the two windows nearest each wall are taken exactly (columns 1-3 and 2-4 from the wall, all three slices, four layers);
    # the table's weight enters at the cut after them: the part of columns 3 and 4
    vA1 = sum(W[z] for (x, y, z) in c if x <= 3); vA2 = sum(W[z] for (x, y, z) in c if x >= 2)
    vB1 = sum(W[x] for (x, y, z) in c if z <= 3); vB2 = sum(W[x] for (x, y, z) in c if z >= 2)
    pA = frozenset((x - 3, y, z) for (x, y, z) in c if x >= 3); pB = frozenset((z - 3, y, x) for (x, y, z) in c if z >= 3)
    return -378 + 42 * (W1 + W1b) + 21 * (W2 + W2b) - 63 * (n1 + n1b) + 63 * u + 7 * (vA1 + vA2 + vB1 + vB2) - 4 * 189, pA, pB
B = []
for c in beam:
    k, pA, pB = local(c); B.append((k, pA, pB, state(c, 0), state(c, 1)))
nS = len(st); assert nS == 3445, nS
nG = len(var)          # the corner parts may bring parts that no face window has?  (they are the same boxes 2 x 3 x 4: no new ones expected)
NV = nG + nS + 1; LAM = NV - 1
for (k, pA, pB, s0, s1) in B:          # k - G(pA) - G(pB) + Phi(s0) - Phi(s1) - Lambda <= 0
    t = []
    for d in (pA, pB):
        g = G_term(d)
        if g: t.append((g[0], -g[1]))
    assert len(var) == nG, 'a part that the face windows do not have'
    t += [(nG + s0, 1.0), (nG + s1, -1.0), (LAM, -1.0)]
    add_row(t, -k)
# ---- edge_exact.py: the same rows, now asked of a solver in WHOLE NUMBERS with Lambda fixed (usage: edge_exact_b.py OUT.json SECONDS GBOUND LAMBDA WORKERS SCALE      (LAMBDA already times SCALE))
from ortools.sat.python import cp_model
M = cp_model.CpModel(); V = [M.NewIntVar(-GB, GB, '') for _ in range(nG)] + [M.NewIntVar(-40 * GB, 40 * GB, '') for _ in range(nS)]
import collections
byrow = collections.defaultdict(list)
for r_, c_, v_ in zip(rows, cols, vals): byrow[r_].append((c_, int(v_)))
for r_ in range(len(rhs)):
    terms = collections.Counter()
    const = 0
    for c_, v_ in byrow[r_]:
        if c_ == LAM: const += v_ * LAMBDA
        else: terms[c_] += v_
    lhs = sum(V[c_] * v_ for c_, v_ in terms.items() if v_ != 0)
    if isinstance(lhs, int):
        assert const <= SCALE * int(rhs[r_]), ('a row without variables fails', r_); continue
    M.Add(lhs + const <= SCALE * int(rhs[r_]))
M.Add(V[nG + st[()]] == 0)
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_search_workers = workers; res = sv.Solve(M)
print('whole numbers with scale %d, Lambda = %d (that is %s), box %d: %s (%.0f s)' % (SCALE, LAMBDA, LAMBDA / SCALE, GB, sv.StatusName(res), time.time() - t0), flush=True)
if res in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    Gi = [sv.Value(V[i]) for i in range(nG)]; Ph = [sv.Value(V[nG + i]) for i in range(nS)]
    # written out in full: G for EVERY part of 2 x 3 x 4 that the windows have (with its sign), and Phi for every two-slice state
    full = {}
    for c in win:
        for d in (left(c), right(c), bottomT(c), topT(c)):
            g = G_term(d); full[json.dumps(sorted(d))] = 0 if g is None else int(g[1]) * Gi[g[0]]
    json.dump({'Lambda': LAMBDA, 'scale': SCALE, 'G': full, 'Phi': {json.dumps(list(k)): Ph[v] for k, v in st.items()}}, open(out, 'w'))
    print('written', out, '; parts', len(full), '; states', len(st), '; largest |G|', max(abs(v) for v in full.values()), '; largest |Phi|', max(abs(v) for v in Ph))
