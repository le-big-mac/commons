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
FOURTH FORM (exact5.py): WHOLE NUMBERS.  A solver is asked for a table G times S in whole numbers, exact for the face rows and for the
closed walks kept so far, with Lambda times S = LAMS given, as near as may be to the floating-point table of START (a file of reopt_c.py);
then potentials in whole numbers are raised from 0 over ALL triples of slices; at rest they are the second half of the table; if they do
not rest, the closed walk found is added and the solver asked again.
FIFTH FORM (exact5_b.py): the limit on the size of the table's entries is an argument.
SIXTH FORM (exact_e.py): two widths, WdA for face A (rows x) and WdB for face B (rows z), as in reopt_e.py.
usage: exact_e.py OUT.json WDA WDB ROUNDS PASSES S LAMS START.json BOX"""
import sys, json, time, itertools
import numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
out, WdA, WdB, ROUNDS, PASSES = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); S = int(sys.argv[6]); LAMS = int(sys.argv[7]); START = sys.argv[8]; BOX = int(sys.argv[9]); Wd = max(WdA, WdB); t0 = time.time(); w = {1: 7, 2: 7, 3: 6, 4: 1}
# exact5_b: the limit on the size of the table's entries (true units) is an argument (BOX)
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
NP = len(pair_list); const = -378 - 189 * (WdA - 2) - 189 * (WdB - 2); NEGI = -10 ** 13
blocks = []
for s1 in range(P):
    Sx = succ[s1]; pin = np.array([pair_id[(int(s0), s1)] for s0 in Sx]); pout = np.array([pair_id[(s1, int(s2))] for s2 in Sx])
    m0 = maskm[Sx][:, None]; m2 = maskm[Sx][None, :]; u = pop9[(nineb & ~nearm[s1] & ~m0 & ~m2) & nineb]
    K = (const + mid[s1] + V[Sx][:, None] + V[s1] + V[Sx][None, :] + 63 * u).astype(np.int64); K[(m0 & m2) != 0] = NEGI
    blocks.append((s1, Sx, pin, pout, K))
def kloc(s0, s1, s2):
    u = int(pop9[(nineb & ~int(nearm[s1]) & ~int(maskm[s0]) & ~int(maskm[s2])) & nineb]); return const + int(mid[s1]) + int(V[s0]) + int(V[s1]) + int(V[s2]) + 63 * u
print('width %d: %d slices, %d pairs; %d table variables; built in %.0f s' % (Wd, P, NP, nG, time.time() - t0), flush=True)
# ---- whole numbers
from ortools.sat.python import cp_model
J = json.load(open(START)); assert J['Wd'] == Wd; Gf = np.zeros(nG)
for k, v in var.items(): Gf[v] = J['G_inside'][json.dumps([list(c) for c in k])]
maskid = {int(m): i for i, m in enumerate(pats)}; assert [tuple(c) for c in J['cells']] == cells
def walk_row(slices):          # slices: slice numbers in forward order (cyclic)
    L = len(slices); terms = {}; ksum = 0
    for i in range(L):
        s0, s1, s2 = slices[i], slices[(i + 1) % L], slices[(i + 2) % L]; ksum += kloc(s0, s1, s2)
        for (a, b, c) in ((rA[s0], rA[s1], rA[s2]), (rB[s0], rB[s1], rB[s2])):
            if GTvar[a, b, c] >= 0: terms[int(GTvar[a, b, c])] = terms.get(int(GTvar[a, b, c]), 0) + int(GTsgn[a, b, c])
    return terms, ksum, L
walks = [[maskid[m] for m in wk] for wk in J['walks']]; rowsW = [walk_row(wk) for wk in walks]
frows = {}
for r_, c_, v_ in zip(frow, fcol, fval): frows.setdefault(r_, []).append((c_, int(v_)))
target = [int(round(S * x)) for x in Gf]; GB = S * BOX; hint = None
def solve():
    M = cp_model.CpModel(); X = [M.NewIntVar(-GB, GB, '') for _ in range(nG)]
    for r_ in range(len(frhs)):
        t = {}
        for c_, v_ in frows.get(r_, []): t[c_] = t.get(c_, 0) + v_
        lhs = sum(X[c_] * v_ for c_, v_ in t.items() if v_ != 0)
        if isinstance(lhs, int): assert 0 <= S * int(frhs[r_]); continue
        M.Add(lhs <= S * int(frhs[r_]))
    for (terms, ksum, L) in rowsW: M.Add(S * ksum - sum(X[v_] * s_ for v_, s_ in terms.items() if s_ != 0) <= L * LAMS)
    devs = []
    for i in range(nG):
        d = M.NewIntVar(0, 2 * GB, ''); M.AddAbsEquality(d, X[i] - target[i]); devs.append(d)
    M.Minimize(sum(devs)); sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = 300; sv.parameters.num_search_workers = 8
    if hint is not None:
        for i in range(nG): M.AddHint(X[i], int(hint[i]))
    st = sv.Solve(M); assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE), sv.StatusName(st)
    return np.array([sv.Value(x) for x in X], dtype=np.int64), sv.StatusName(st), int(sv.ObjectiveValue())
done = False
for rnd in range(1, ROUNDS + 1):
    Gi, stn, dev = solve(); hint = Gi
    Gfull = np.where(GTvar >= 0, GTsgn.astype(np.int64) * Gi[np.maximum(GTvar, 0)], 0).astype(np.int64)
    Ws = [np.where(K > NEGI // 2, S * K - Gfull[rA[Sx][:, None], rA[s1], rA[Sx][None, :]] - Gfull[rB[Sx][:, None], rB[s1], rB[Sx][None, :]] - LAMS, NEGI) for (s1, Sx, pin, pout, K) in blocks]
    phi = np.zeros(NP, dtype=np.int64); par = np.full(NP, -1, dtype=np.int64); rest = False; found = None
    for p in range(1, PASSES + 1):
        changed = 0
        for (s1, Sx, pin, pout, K), Wm in zip(blocks, Ws):
            Mx = phi[pin][:, None] + Wm; arg = Mx.argmax(axis=0); cand = Mx[arg, np.arange(Mx.shape[1])]; upd = cand > phi[pout]
            if upd.any(): phi[pout[upd]] = cand[upd]; par[pout[upd]] = pin[arg[upd]]; changed += int(upd.sum())
        if changed == 0: rest = True; break
        if p % 10 == 0 or p == PASSES:
            cur = int(phi.argmax()); seen = {}; path = []
            while cur != -1 and cur not in seen: seen[cur] = len(path); path.append(cur); cur = int(par[cur])
            if cur != -1:
                cyc = path[seen[cur]:][::-1]; sl = [pair_list[q][0] for q in cyc]
                if all(pair_list[cyc[i]][1] == pair_list[cyc[(i + 1) % len(cyc)]][0] for i in range(len(cyc))):
                    terms, ksum, L = walk_row(sl)
                    if S * ksum - sum(int(Gi[v_]) * s_ for v_, s_ in terms.items()) > L * LAMS: found = (sl, (terms, ksum, L)); break
    if rest:
        print('round %d: the solver\'s table (%s, %d away from the floating one in all) comes to REST after %d passes with Lambda = %d/%d; largest potential %d, least %d   (%.0f s)' % (rnd, stn, dev, p, LAMS, S, int(phi.max()), int(phi.min()), time.time() - t0), flush=True); done = True; break
    if found is None: print('round %d: no rest and no closed walk above the target in %d passes; stop' % (rnd, PASSES), flush=True); break
    walks.append(found[0]); rowsW.append(found[1]); print('round %d: table %s, %d away; not at rest: a closed walk of %d slices above the target added (%d walks now)   (%.0f s)' % (rnd, stn, dev, found[1][2], len(rowsW), time.time() - t0), flush=True)
if done:
    full = {}
    for c in win:
        for d in (left(c), right(c), bottomT(c), topT(c)):
            g = G_term(d); full[json.dumps(sorted([list(x) for x in d]))] = 0 if g is None else int(g[1]) * int(Gi[g[0]])
    cellsof = lambda mk: [cells[i] for i in range(n) if mk >> i & 1]
    Phi = {}
    for q, (sa, sb) in enumerate(pair_list):
        Phi[json.dumps(sorted([[x, 0, z] for (x, z) in cellsof(pats[sa])] + [[x, 1, z] for (x, z) in cellsof(pats[sb])]))] = int(phi[q])
    json.dump({'WdA': WdA, 'WdB': WdB, 'scale': S, 'Lambda': LAMS, 'G': full, 'Phi': Phi}, open(out, 'w'))
    print('written', out, '; parts', len(full), '; states', len(Phi), '; largest |G|', max(abs(v) for v in full.values()), '; largest |Phi|', max(abs(v) for v in Phi.values()))
