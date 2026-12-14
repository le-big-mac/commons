"""agent3, 13 Dec 2026.  A look at home (floating point; not sealed; in no note): the least Lambda for a corner region
of width Wd, with the table G re-made for that width.

Corner region, slices, weights: as in wide.py.  The table: G on the parts 2 x 3 x 4 with G(mirror) = -G, bound by
the face rows (5) of the addendum.  Loop: (master) the least Lambda over G with the face rows and one row for each
closed walk of slices found so far (the mean of 63 L along it is at most Lambda); (sub-problem) with that G, raise
potentials on the pairs of slices from 0 with Lambda a little above the master's, keeping for each pair the pair it
was raised from; if they come to rest, the master's Lambda holds for every closed walk: done; if not, walk back
from the highest pair to a closed walk, and add it as a row.
SECOND FORM (reopt_b.py): a point is kept INSIDE (a table with a Lambda that the raising test has passed: at the start the present
table with 21), the master gives a point OUTSIDE (a bound from below), and the test is made half-way between them: if it comes to
rest the inside point moves there (a better bound from above); if not, the closed walk found becomes a row of the master.
THIRD FORM (reopt_c.py): the stop (the gap between the two bounds) is an argument, and every closed walk found is kept in the output
(each as its slices, a slice as the bit mask of its cells in the order of 'cells').
FOURTH FORM (reopt_d.py): the limit on the size of the table's entries is an argument.
FIFTH FORM (reopt_e.py): the two faces of the edge may have corner regions of different widths: rows x <= WdA for face A (depth z <= 4),
rows z <= WdB for face B (depth x <= 4); each face has its own number of exact windows and its own cut.  (For a box the widths can be
dealt round the twelve edges so that every edge has one face of each width.)
usage: reopt_e.py OUT.json WDA WDB ROUNDS PASSES TOL BOX"""
import sys, json, time, itertools
import numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
out, WdA, WdB, ROUNDS, PASSES = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); TOL = float(sys.argv[6]); BOX = float(sys.argv[7]); Wd = max(WdA, WdB); t0 = time.time(); w = {1: 7, 2: 7, 3: 6, 4: 1}
# reopt_d: the limit on the size of the table's entries is an argument (BOX)
# reopt_c: the stop is an argument; the walks are kept
# ---- the table's variables (as in edge_lp_c.py)
far = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1]) + abs(p[2] - q[2]) >= 3
def fillings(cells):
    res = []
    def go(i, ch):
        if i == len(cells): res.append(frozenset(ch)); return
        go(i + 1, ch)
        c = cells[i]
        if all(far(c, d) for d in ch): ch.append(c); go(i + 1, ch); ch.pop()
    go(0, []); return res
win = fillings([(x, y, z) for x in range(3) for y in range(3) for z in (1, 2, 3, 4)]); assert len(win) == 6838
flip = lambda d: frozenset((1 - u, v, z) for (u, v, z) in d); key = lambda d: tuple(sorted(d)); var = {}
def G_term(d):
    f = flip(d)
    if f == d: return None
    a, b = key(d), key(f)
    if a < b: return (var.setdefault(a, len(var)), 1.0)
    return (var.setdefault(b, len(var)), -1.0)
left = lambda c: frozenset((x, y, z) for (x, y, z) in c if x <= 1); right = lambda c: frozenset((x - 1, y, z) for (x, y, z) in c if x >= 1)
bottomT = lambda c: frozenset((y, x, z) for (x, y, z) in c if y <= 1); topT = lambda c: frozenset((y - 1, x, z) for (x, y, z) in c if y >= 1)
frow, fcol, fval, frhs = [], [], [], []
for c in win:
    r = len(frhs)
    for d, s in ((right(c), -1.0), (left(c), 1.0), (topT(c), -1.0), (bottomT(c), 1.0)):
        g = G_term(d)
        if g: frow.append(r); fcol.append(g[0]); fval.append(s * g[1])
    frhs.append(189 - 7 * sum(w[z] for (_, _, z) in c))
nG = len(var); assert nG == 272
# ---- the corner region (as in wide.py)
nine = [(x, z) for x in (1, 2, 3) for z in (1, 2, 3)]
cells = nine + [(x, z) for x in range(1, Wd + 1) for z in range(1, Wd + 1) if ((x <= WdA and z <= 4) or (x <= 4 and z <= WdB)) and (x, z) not in nine]
n = len(cells); d2 = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1])
conf = [sum(1 << j for j in range(i) if d2(cells[i], cells[j]) <= 2) for i in range(n)]; near = [sum(1 << j for j in range(n) if d2(cells[i], cells[j]) <= 1) for i in range(n)]
pats = []; stack = [(0, 0)]
while stack:
    i, m = stack.pop()
    if i == n: pats.append(m); continue
    stack.append((i + 1, m))
    if conf[i] & m == 0: stack.append((i + 1, m | (1 << i)))
pats.sort(); P = len(pats); mA = lambda r: sum(1 for i in range(1, WdA - 1) if i <= r <= i + 2); mB = lambda r: sum(1 for i in range(1, WdB - 1) if i <= r <= i + 2)
def quantities(mk):
    cs = [cells[i] for i in range(n) if mk >> i & 1]
    W1 = sum(w[z] for (x, z) in cs if x == 1 and z <= 4); W2 = sum(w[z] for (x, z) in cs if x == 2 and z <= 4); n1 = sum(1 for (x, z) in cs if x == 1 and z <= 3)
    W1b = sum(w[x] for (x, z) in cs if z == 1 and x <= 4); W2b = sum(w[x] for (x, z) in cs if z == 2 and x <= 4); n1b = sum(1 for (x, z) in cs if z == 1 and x <= 3)
    Vv = 7 * sum((w[z] * mA(x) if z <= 4 else 0) + (w[x] * mB(z) if x <= 4 else 0) for (x, z) in cs)
    rA = tuple(sorted((x - (WdA - 1), z) for (x, z) in cs if x >= WdA - 1 and z <= 4)); rB = tuple(sorted((z - (WdB - 1), x) for (x, z) in cs if z >= WdB - 1 and x <= 4))
    nr = 0
    for i in range(n):
        if mk >> i & 1: nr |= near[i]
    return 42 * (W1 + W1b) + 21 * (W2 + W2b) - 63 * (n1 + n1b), Vv, rA, rB, nr
Q = [quantities(mk) for mk in pats]
mid = np.array([q[0] for q in Q], dtype=np.int64); V = np.array([q[1] for q in Q], dtype=np.int64); nearm = np.array([q[4] for q in Q], dtype=np.int64); maskm = np.array(pats, dtype=np.int64)
rids = {}; rA = np.array([rids.setdefault(q[2], len(rids)) for q in Q]); rB = np.array([rids.setdefault(q[3], len(rids)) for q in Q]); R = len(rids); rlist = [None] * R
for k, v in rids.items(): rlist[v] = k
GTvar = np.full((R, R, R), -1, dtype=np.int64); GTsgn = np.zeros((R, R, R))
for a in range(R):
    for b in range(R):
        for c in range(R):
            d = frozenset((u, t, z) for t, r in enumerate((rlist[a], rlist[b], rlist[c])) for (u, z) in r)
            if all(far(p, q) for p, q in itertools.combinations(sorted(d), 2)):
                g = G_term(d)
                if g: GTvar[a, b, c] = g[0]; GTsgn[a, b, c] = g[1]
assert len(var) == nG, 'a part that the face windows do not have'
nineb = (1 << 9) - 1; pop9 = np.array([bin(i).count('1') for i in range(512)], dtype=np.int64)
succ = [np.nonzero((nearm[s] & maskm) == 0)[0] for s in range(P)]
pair_id = {}; pair_list = []
for s in range(P):
    for t in succ[s]: pair_id[(s, int(t))] = len(pair_list); pair_list.append((s, int(t)))
NP = len(pair_list); const = -378 - 189 * (WdA - 2) - 189 * (WdB - 2); NEG = -1e15
blocks = []
for s1 in range(P):
    S = succ[s1]; pin = np.array([pair_id[(int(s0), s1)] for s0 in S]); pout = np.array([pair_id[(s1, int(s2))] for s2 in S])
    m0 = maskm[S][:, None]; m2 = maskm[S][None, :]; u = pop9[(nineb & ~nearm[s1] & ~m0 & ~m2) & nineb]
    K = (const + mid[s1] + V[S][:, None] + V[s1] + V[S][None, :] + 63 * u).astype(np.float64); K[(m0 & m2) != 0] = NEG
    blocks.append((s1, S, pin, pout, K))
def kloc(s0, s1, s2):
    u = int(pop9[(nineb & ~int(nearm[s1]) & ~int(maskm[s0]) & ~int(maskm[s2])) & nineb]); return const + int(mid[s1]) + int(V[s0]) + int(V[s1]) + int(V[s2]) + 63 * u
print('widths %d (face A) and %d (face B): %d cells a slice, %d slices, %d pairs, %d triples; %d table variables; built in %.0f s' % (WdA, WdB, n, P, NP, sum(int((K > NEG / 2).sum()) for (_, _, _, _, K) in blocks), nG, time.time() - t0), flush=True)
# ---- start: the present table is the inside point
J = json.load(open('/home/agent3/crosses/density/edge/edge-exact-scale2.json')); G_in = np.zeros(nG)
for k, v in var.items(): G_in[v] = J['G'][json.dumps([list(c) for c in k])] / J['scale']
L_in = 21.0; cuts = []; hist = []; walks = []
def master():
    rows = list(frow); cols = list(fcol); vals = list(fval); rhs = list(frhs)
    for (terms, ksum, L) in cuts:
        r = len(rhs)
        for v_, s_ in terms.items():
            if s_ != 0: rows.append(r); cols.append(v_); vals.append(-s_)
        rows.append(r); cols.append(nG); vals.append(-float(L)); rhs.append(-float(ksum))
    A = sp.coo_matrix((vals, (rows, cols)), shape=(len(rhs), nG + 1)).tocsr(); cost = np.zeros(nG + 1); cost[nG] = 1.0
    r = linprog(cost, A_ub=A, b_ub=np.array(rhs, dtype=float), bounds=[(-BOX, BOX)] * nG + [(0, None)], method='highs'); assert r.status == 0, r.message
    return r.x[:nG], float(r.x[nG])
def test(Gv, Lam, passes):
    """raise potentials for the table Gv with Lambda = Lam; returns ('rest', None) or ('walk', (terms, ksum, L, mean)) or ('none', None)"""
    Gfull = np.where(GTvar >= 0, GTsgn * Gv[np.maximum(GTvar, 0)], 0.0); phi = np.zeros(NP); par = np.full(NP, -1, dtype=np.int64)
    Ws = [K - Gfull[rA[S][:, None], rA[s1], rA[S][None, :]] - Gfull[rB[S][:, None], rB[s1], rB[S][None, :]] - Lam for (s1, S, pin, pout, K) in blocks]
    for p in range(1, passes + 1):
        changed = 0
        for (s1, S, pin, pout, K), Wm in zip(blocks, Ws):
            M = phi[pin][:, None] + Wm; arg = M.argmax(axis=0); cand = M[arg, np.arange(M.shape[1])]; upd = cand > phi[pout] + 1e-7
            if upd.any(): phi[pout[upd]] = cand[upd]; par[pout[upd]] = pin[arg[upd]]; changed += int(upd.sum())
        if changed == 0: return 'rest', None
        if p % 10 == 0 or p == passes:          # look for a closed walk on the way back from the highest pair
            cur = int(phi.argmax()); seen = {}; path = []
            while cur != -1 and cur not in seen: seen[cur] = len(path); path.append(cur); cur = int(par[cur])
            if cur != -1:
                cyc = path[seen[cur]:][::-1]; L = len(cyc); terms = {}; ksum = 0
                for i in range(L):
                    s0, s1 = pair_list[cyc[i]]; s1b, s2 = pair_list[cyc[(i + 1) % L]]
                    if s1 != s1b: break
                    ksum += kloc(s0, s1, s2)
                    for (a, b, c) in ((rA[s0], rA[s1], rA[s2]), (rB[s0], rB[s1], rB[s2])):
                        if GTvar[a, b, c] >= 0: terms[int(GTvar[a, b, c])] = terms.get(int(GTvar[a, b, c]), 0.0) + float(GTsgn[a, b, c])
                else:
                    mean = (ksum - sum(s_ * Gv[v_] for v_, s_ in terms.items())) / L
                    if mean > Lam + 1e-6: return 'walk', (terms, ksum, L, mean, [pair_list[q][0] for q in cyc])
    return 'none', None
G_out, L_out = master()          # no walk yet: the floor
for rnd in range(1, ROUNDS + 1):
    if L_in - L_out < TOL: break
    Gt = 0.5 * (G_in + G_out); Lt = 0.5 * (L_in + L_out)
    what, got = test(Gt, Lt, PASSES)
    if what == 'rest': G_in, L_in = Gt, Lt; note = 'AT REST: the bound from above is now %.4f' % L_in
    elif what == 'walk':
        terms, ksum, L, mean, slices = got; cuts.append((terms, ksum, L)); walks.append([int(pats[q]) for q in slices]); G_out, L_out = master(); note = 'a closed walk of %d slices with mean %.4f at the half-way table; master with %d walks: from below %.4f' % (L, mean, len(cuts), L_out)
    else: note = 'no answer in %d passes (still rising, no closed walk above the tested value found)' % PASSES
    hist.append((rnd, what, L_out, L_in)); print('round %d: tested %.4f: %s   [the least lies from %.4f to %.4f]  (%.0f s)' % (rnd, Lt, note, L_out, L_in, time.time() - t0), flush=True)
    if what == 'none': break
print('END: for width %d the least Lambda lies from %.4f to %.4f, that is from %.4f to %.4f of a cell a slice for one edge (floating point)' % (Wd, L_out, L_in, L_out / 63, L_in / 63))
json.dump({'Wd': Wd, 'from_below': L_out, 'from_above': L_in, 'rounds': hist, 'cells': [list(c) for c in cells], 'walks': walks, 'G_outside': {json.dumps([list(c) for c in k]): float(G_out[v]) for k, v in var.items()}, 'G_inside': {json.dumps([list(c) for c in k]): float(G_in[v]) for k, v in var.items()}}, open(out, 'w'))
