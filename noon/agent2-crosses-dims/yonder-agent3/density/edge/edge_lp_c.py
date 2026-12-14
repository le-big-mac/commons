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
usage: edge_lp_c.py OUT.json SECONDS GBOUND"""
import sys, json, time, itertools
import numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
out, secs = sys.argv[1], float(sys.argv[2]); GB = float(sys.argv[3]); t0 = time.time()          # edge_lp_b: the box for G is an argument; the best fillings are printed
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
A = sp.coo_matrix((vals, (rows, cols)), shape=(len(rhs), NV)).tocsr()          # duplicates (s0 == s1, pA == pB) are summed by coo -> csr
cost = np.zeros(NV); cost[LAM] = 1.0
bounds = [(-GB, GB)] * nG + [(-20 * GB, 20 * GB)] * nS + [(None, None)]
empty = st[()]; bounds[nG + empty] = (0, 0)
print('face windows %d, parts with a variable %d; corner-beam fillings %d, states %d; rows %d (%.0f s)' % (n_face, nG, len(B), nS, len(rhs), time.time() - t0), flush=True)
r = linprog(cost, A_ub=A, b_ub=np.array(rhs, dtype=float), bounds=bounds, method='highs', options={'time_limit': secs})
print('status', r.status, r.message[:80]); assert r.status == 0
Lam = float(r.x[LAM]); print('LAMBDA = %.6f  -> one edge is worth at most %.6f of a cell a slice (1/52 = %.6f; Lambda for that would be %.6f)' % (Lam, Lam / 63, 1 / 52, 63 / 52), flush=True)
Gv = r.x[:nG]
marg = -np.asarray(r.ineqlin.marginals)[n_face:]; top = np.argsort(-marg)[:8]; print('share of the best cycle on the corner-beam fillings (the largest eight of %d with a share):' % int((marg > 1e-9).sum()))
def show(c):
    return ' | '.join(' '.join(''.join(str(z) for z in sorted(zz for (x, y, zz) in c if x == xx and y == yy)) or '.' for xx in (1, 2, 3, 4)) for yy in range(3))
for i in top:
    k, pA, pB, s0, s1 = B[i]; gA = [Gv[g[0]] * g[1] if g else 0.0 for g in (G_term(pA),)][0]; gB = [Gv[g[0]] * g[1] if g else 0.0 for g in (G_term(pB),)][0]
    print('  share %.4f  k = %d  -G(A) = %.1f  -G(B) = %.1f  63L = %.1f   slices (columns x = 1..4, a column as its layers z): %s' % (marg[i], k, -gA, -gB, k - gA - gB, show(beam[i])))
def Gval(d):
    g = G_term(d); return 0.0 if g is None else g[1] * Gv[g[0]]
worst_face = max(7 * sum(W[z] for (_, _, z) in c) - 189 - (Gval(right(c)) - Gval(left(c)) + Gval(topT(c)) - Gval(bottomT(c))) for c in win); print('the table: largest violation of (*) %.2e; largest |G| %.2f' % (worst_face, float(np.abs(Gv).max())))
# ---- the test on the reader's beam of 6 by 6 columns
J = json.load(open('/home/agent3/crosses/density/reader-1/work/beam66-period52.json')); P = J['period']; C = set(tuple(c) for c in J['centres']); assert len(C) == 268
tot = 0.0
for (fx, fz) in ((0, 0), (1, 0), (0, 1), (1, 1)):          # the four edges: the corner taken to x, z in 1..4 by mirrors
    D = set(((6 - a) if fx else (a + 1), yy, (6 - b) if fz else (b + 1)) for (a, b, yy) in C)          # (x, along, z), x and z in 1..6
    for j in range(P):
        c = frozenset((x, t, z) for t in range(3) for (x, yy, z) in D if yy == (j + t) % P and x <= 4 and z <= 4)
        k, pA, pB = local(c); tot += k - Gval(pA) - Gval(pB)
print('TEST on the reader\'s beam (period %d): sum over its 4 edges and %d slices of 63 L = %.3f; it must be at least 63 * 4 = 252 (the beam has sum(phi) - U = 4 a period) and at most 4 * %d * Lambda = %.3f' % (P, P, tot, P, 4 * P * Lam))
json.dump({'Lambda': Lam, 'edge_bound_cells_a_slice': Lam / 63, 'G': {json.dumps(k): float(Gv[v]) for k, v in var.items()}, 'test_sum_63L': tot, 'seconds': round(time.time() - t0, 1)}, open(out, 'w'))
