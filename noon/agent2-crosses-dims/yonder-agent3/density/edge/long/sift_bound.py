"""agent3, 15 Dec 2026.  HOME ONLY.  FLOORS FOR THE LEAST CONSTANT of the whole joint programme (every corner window,
the beam condition as a bounded column): the programme of shares with only SOME of the corner windows' columns has a
value that is at most the whole programme's (it is a largest value over fewer shares).  So each round's value, less
a seventh of the cube's cells, is a floor for the constant that numbers of this kind and depth can reach; the files
made so far give ceilings for it.  Each round: the kept programme by the interior point alone (no basis is wanted
here), the columns set aside priced with its duals, those that would come in added (at most ADDMAX), the kept
columns saved; the program stops by itself when its budget of seconds is used and goes on from the saved columns
when run again.  When no column would come in, the round's value is the whole programme's.
Floating point; a solver's values; nothing here makes a file of numbers.
usage: sift_bound.py D N M1,M2,M3 OUT SEED.pickle STATE.pickle BUDGET [DELTA [MU [ADDMAX]]]"""
import sys, os, time, itertools, collections, pickle, math, numpy as np
from fractions import Fraction
from scipy.sparse import coo_matrix, csc_matrix
from scipy.sparse.linalg import splu
from scipy.optimize._highspy import _core as hs
sys.path.insert(0, '/home/agent3/crosses/density/edge/long'); import lw_tools as lw
D = int(sys.argv[1]); Ms = [int(v) for v in sys.argv[2].split(',')]; Bs = [int(v) for v in sys.argv[3].split(',')]; outp = sys.argv[4]; Dc = D; seedp, statep, BUDGET = sys.argv[5], sys.argv[6], float(sys.argv[7]); DELTA = float(sys.argv[8]) if len(sys.argv) > 8 else 1e-3; MU = float(sys.argv[9]) if len(sys.argv) > 9 else 100.0; ADDMAX = int(sys.argv[10]) if len(sys.argv) > 10 else 60000; t0 = time.time(); assert D >= 1 and all(M >= 2 * D + 7 for M in Ms) and all(M >= 2 * D + 6 for M in Bs) and len(set(Bs)) == 3 and 0 <= Dc <= D
I, C = D + 1, D + 2
G = [(p, s) for p in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3)]; NG = len(G); gidx = {g: k for k, g in enumerate(G)}
ext, cellsA, idxA, cube, idxC, masksC, NP, NF = lw.ext, lw.cellsA, lw.idxA, lw.cube, lw.idxC, lw.masksC, lw.NP, lw.NF; masksA = {a: lw.masksA(a) for a in range(3)}
img_axis = {}; FmapA = {}; PmapC = {}
for gi, (p, s) in enumerate(G):
    for a in range(3):
        a2 = [i for i in range(3) if p[i] == a][0]; e = ext(a)
        perm = [idxA[a2][tuple((d[p[i]] if s[i] == 1 else e[p[i]] - 1 - d[p[i]]) for i in range(3))] for d in cellsA[a]]
        img_axis[(gi, a)] = a2; FmapA[(gi, a)] = lw.permute(masksA[a], perm, masksA[a2])
    PmapC[gi] = lw.permute(masksC, [idxC[tuple((d[p[i]] if s[i] == 1 else 2 - d[p[i]]) for i in range(3))] for d in cube], masksC)
offs = {a: lw.block_offsets(a) for a in range(3)}; sub = {(a, j): lw.sub_block(a, off) for a in range(3) for j, off in enumerate(offs[a])}
def goff(gi, a, off):
    p, s = G[gi]; e = ext(a); return tuple((off[p[i]] if s[i] == 1 else e[p[i]] - 3 - off[p[i]]) for i in range(3))
def glab(gi, lab, inner):          # the labels after the symmetry, or None if it mirrors an axis whose label is a number
    p, s = G[gi]; out = tuple(lab[p[i]] for i in range(3))
    if any(s[i] == -1 and out[i] != inner for i in range(3)): return None
    return out
cw_cache = {}; cb_cache = {}
def canon_w(a, lab):
    if (a, lab) not in cw_cache: cw_cache[(a, lab)] = canon_w0(a, lab)
    return cw_cache[(a, lab)]
def canon_b(lab):
    if lab not in cb_cache: cb_cache[lab] = canon_b0(lab)
    return cb_cache[lab]
def canon_w0(a, lab):
    best = None
    for gi in range(NG):
        l2 = glab(gi, lab, I)
        if l2 is not None:
            k = (img_axis[(gi, a)], l2)
            if best is None or k < best[0]: best = (k, gi)
    return best
def canon_b0(lab):
    best = None
    for gi in range(NG):
        l2 = glab(gi, lab, C)
        if l2 is not None and (best is None or l2 < best[0]): best = (l2, gi)
    return best
mapcache = {}; wstab = {}; bstab = {}; wn = collections.Counter(); bn = collections.Counter(); inc = collections.defaultdict(collections.Counter)
for M in Ms:
    def near_w(a, w):
        s = [1, 1, 1]; lab = [None, None, None]
        for i in range(3):
            e = ext(a)[i]
            if w[i] <= D: lab[i] = w[i]
            elif M - e - w[i] <= D: lab[i] = M - e - w[i]; s[i] = -1
            else: lab[i] = I
        return gidx[((0, 1, 2), tuple(s))], tuple(lab)
    def near_b(c):
        s = [1, 1, 1]; lab = [None, None, None]
        for i in range(3):
            if c[i] <= D + 1: lab[i] = c[i]
            elif M - 3 - c[i] <= D + 1: lab[i] = M - 3 - c[i]; s[i] = -1
            else: lab[i] = C
        return gidx[((0, 1, 2), tuple(s))], tuple(lab)
    bof = {}
    for c in itertools.product(range(M - 2), repeat=3):
        m, lab = near_b(c); k, g = canon_b(lab); bof[c] = (k, m, g); bn[k] += 1
        if k not in bstab: bstab[k] = [gi for gi in range(NG) if glab(gi, k, C) == k]
    for a in range(3):
        for w in itertools.product(*[range(M - e + 1) for e in ext(a)]):
            m, lab = near_w(a, w); k, g = canon_w(a, lab); wn[k] += 1; ac = k[0]
            if k not in wstab: wstab[k] = [gi for gi in range(NG) if glab(gi, k[1], I) == k[1] and img_axis[(gi, ac)] == ac]
            for off in offs[a]:
                c = (w[0] + off[0], w[1] + off[1], w[2] + off[2]); tk, mc, gc = bof[c]; j2 = offs[ac].index(goff(g, a, goff(m, a, off)))
                ck = (g, m, gc, mc)
                if ck not in mapcache: mapcache[ck] = (PmapC[gc][PmapC[mc]])[np.argsort(PmapC[g][PmapC[m]])].tobytes()
                inc[(k, j2)][(tk, mapcache[ck])] += 1
# the beams' counts of windows and blocks a layer, by the same classes (the beam along the third axis: I, or C, there)
wnb = collections.Counter(); bnb = collections.Counter()
for M in Bs:
    for c in itertools.product(range(M - 2), repeat=2):
        lab = tuple((c[i] if c[i] <= D + 1 else (M - 3 - c[i] if M - 3 - c[i] <= D + 1 else C)) for i in range(2)) + (C,); bnb[canon_b(lab)[0]] += 1
    for a in range(3):
        for w in itertools.product(*[range(M - e + 1) for e in ext(a)[:2]]):
            lab = tuple((w[i] if w[i] <= D else (M - ext(a)[i] - w[i] if M - ext(a)[i] - w[i] <= D else I)) for i in range(2)) + (I,); wnb[canon_w(a, lab)[0]] += 1
assert all(k in wstab for k in wnb) and all(k in bstab for k in bnb)
# the blocks' columns (classes of arrangements under the type's symmetries) and their whole-number charges times 216
hb = lambda q, d: 3 if q == C else min(q + d, 2) + 1
ycol = {}; ny = 0; ycost = []; yrange = {}
for k in sorted(bstab):
    mp = np.min(np.stack([PmapC[gi] for gi in bstab[k]]), axis=0); u = np.unique(mp); col = np.full(NP, -1, dtype=np.int64); col[u] = ny + np.arange(len(u)); ycol[k] = col[mp]
    beta = np.array([sum(216 // (hb(k[0], d[0]) * hb(k[1], d[1]) * hb(k[2], d[2])) for d in f) for f in lw.ARRC], dtype=np.int64); cost = np.zeros(len(u), dtype=np.int64); np.add.at(cost, ycol[k] - ny, beta); ycost.append(cost); yrange[k] = (ny, ny + len(u)); ny += len(u)
# rows and the windows' columns
rows, cols, vals, rhs = [], [], [], []; yrows, ycols, yvals = [], [], []; nrow = 0; nx = 0; rowinfo = {}; convw = {}; convb = {}; xcols = {}          # class -> (first link row, the row of each (j, P), the size of that row's class)
skipped = [k for k in wstab if I not in k[1] and max(k[1]) > Dc]
for k in sorted(wstab):
    if k in skipped: continue
    stab, n, ac = wstab[k], wn[k], k[0]
    mf = np.min(np.stack([FmapA[(gi, ac)] for gi in stab]), axis=0); u = np.unique(mf); col = np.full(NF, -1, dtype=np.int64); col[u] = nx + np.arange(len(u)); xcol = col[mf]; nx += len(u); xcols[k] = xcol
    rows.append(np.full(NF, nrow, dtype=np.int64)); cols.append(xcol); vals.append(np.ones(NF, dtype=np.int64)); rhs.append(n); convw[k] = nrow; nrow += 1
    img = []                                   # how each of the class's symmetries moves (j, P), written as 930 j + P
    for gi in stab:
        t = np.empty(4 * NP, dtype=np.int64)
        for j in range(4):
            j2 = offs[ac].index(goff(gi, ac, offs[ac][j])); t[j * NP:(j + 1) * NP] = j2 * NP + PmapC[gi]
        img.append(t)
    rep = np.min(np.stack(img), axis=0); ur, inv, cnts = np.unique(rep, return_inverse=True, return_counts=True); rowof = nrow + inv; rowinfo[k] = (nrow, rowof.copy(), cnts[inv].copy())
    for j in range(4):
        rows.append(rowof[j * NP + sub[(ac, j)]]); cols.append(xcol); vals.append(np.ones(NF, dtype=np.int64))          # every arrangement F, in the row of the class of (j, its part in the block j)
        for (tk, mpb), cnt in inc[(k, j)].items():
            mp = np.frombuffer(mpb, dtype=np.int64)
            yrows.append(rowof[j * NP:(j + 1) * NP]); ycols.append(ycol[tk][mp]); yvals.append(np.full(NP, -cnt, dtype=np.int64))          # divided by the number of blocks of the type below, after like entries are added up
    rhs.extend([0] * len(ur)); nrow += len(ur)
for k in sorted(bstab):          # a row for every type of block: its shares add up to 1 (needed where a block lies only in windows that are left without numbers)
    rows.append(np.full(NP, nrow, dtype=np.int64)); cols.append(-1 - ycol[k]); vals.append(np.ones(NP, dtype=np.int64)); rhs.append(bn[k]); convb[k] = nrow; nrow += 1
cols = [np.where(c_ >= 0, c_, nx + (-1 - c_)) for c_ in cols]; ncol = nx + ny + 1
mu_rows = [convw[k] for k in sorted(wnb)] + [convb[k] for k in sorted(bnb)]; mu_vals = [-7 * wnb[k] for k in sorted(wnb)] + [-7 * bnb[k] for k in sorted(bnb)]          # the last column: the beams' counts, times 7
rows.append(np.array(mu_rows, dtype=np.int64)); cols.append(np.full(len(mu_rows), nx + ny, dtype=np.int64)); vals.append(np.array(mu_vals, dtype=np.int64))
A = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(nrow, ncol)).tocsc(); A.sum_duplicates()
Y = coo_matrix((np.concatenate(yvals), (np.concatenate(yrows), nx + np.concatenate(ycols))), shape=(nrow, ncol)).tocsc(); Y.sum_duplicates()
for k, (c0, c1) in yrange.items():          # a block of the type k lies in so many windows of a class at a place: the count over all its blocks, divided by their number
    seg = Y.data[Y.indptr[nx + c0]:Y.indptr[nx + c1]]; assert np.all(seg % bn[k] == 0), ('not a whole number of windows a block', k); Y.data[Y.indptr[nx + c0]:Y.indptr[nx + c1]] = seg // bn[k]
A = (A + Y).tocsc(); A.sum_duplicates(); A.sort_indices()
cvec = np.concatenate([np.zeros(nx, dtype=np.int64), -np.concatenate(ycost), np.array([216 * sum(M * M for M in Bs)], dtype=np.int64)]); bvec = np.array(rhs, dtype=np.int64)
target = Fraction(216 * sum(M * M * M for M in Ms), 7)
print('depth %d, cubes of sides %s together under the condition for beams of sides %s, corner depth %d (%d classes of corner windows left without numbers): %d classes of windows (%d windows), %d types of blocks; %d columns, %d rows, %d entries; the sum of a seventh of the cells, times 216: %s = %.6f; built in %.0f s' % (D, Ms, Bs, Dc, len(skipped), len(wstab), sum(wn.values()), len(bstab), ncol, nrow, A.nnz, target, float(target), time.time() - t0), flush=True)
inf = hs.kHighsInf; ubnd = np.full(ncol, inf); ubnd[ncol - 1] = MU
def solver(tag, cols_sel):
    h = hs._Highs(); h.setOptionValue('output_flag', True); h.setOptionValue('log_to_console', False); h.setOptionValue('log_file', outp + '.' + tag + '.highs.log')
    As = A[:, cols_sel].tocsc(); lp = hs.HighsLp(); lp.num_col_ = len(cols_sel); lp.num_row_ = nrow; lp.col_cost_ = cvec[cols_sel].astype(np.float64); lp.col_lower_ = np.zeros(len(cols_sel)); lp.col_upper_ = ubnd[cols_sel]; lp.row_lower_ = bvec.astype(np.float64); lp.row_upper_ = bvec.astype(np.float64)
    lp.a_matrix_.format_ = hs.MatrixFormat.kColwise; lp.a_matrix_.start_ = As.indptr.astype(np.int32); lp.a_matrix_.index_ = As.indices.astype(np.int32); lp.a_matrix_.value_ = As.data.astype(np.float64)
    h.passModel(lp); return h
At = A.T.tocsr().astype(np.float64); cf = cvec.astype(np.float64)
if os.path.exists(statep):
    stt = pickle.load(open(statep, 'rb')); S = stt['S']; rounds = stt['rounds']; keep = np.zeros(ncol, dtype=bool); keep[S] = True
    print('going on from the columns kept after round %d: %d' % (rounds, len(S)), flush=True)
else:
    seed = pickle.load(open(seedp, 'rb'))['numbers']; keep = np.zeros(ncol, dtype=bool); keep[nx:] = True; ntight = 0; nrowbest = 0
    for k in sorted(wstab):
        ac = k[0]; xc = xcols[k]
        if I in k[1]: keep[xc] = True; continue
        v = sum(np.array([float(f) for f in seed[k][j]])[sub[(ac, j)]] for j in range(4)); slack = v.max() - v
        tight = slack < DELTA; keep[xc[tight]] = True; ntight += int(tight.sum())
        first, rowof, size = rowinfo[k]
        for j in range(4):          # for every link row of the class: the arrangement of least slack that touches it
            r = rowof[j * NP + sub[(ac, j)]] - first; order = np.argsort(slack, kind='stable'); rr = r[order]; uq, idx = np.unique(rr, return_index=True); keep[xc[order[idx]]] = True; nrowbest += len(uq)
    S = np.nonzero(keep)[0]; rounds = 0
    print('kept at first: %d of %d columns (corner arrangements within %g of their class\'s largest value in the seed: %d; one best arrangement for each of %d (row, block) places)' % (len(S), ncol, DELTA, ntight, nrowbest), flush=True)
while True:
    h = solver('bound-%d' % rounds, S); h.setOptionValue('solver', 'ipm'); h.setOptionValue('run_crossover', 'off'); h.run()
    st = h.getModelStatus(); assert st == hs.HighsModelStatus.kOptimal, ('the solver did not end with an optimal status', st)
    val = -h.getInfo().objective_function_value; pif = np.array(h.getSolution().row_dual); del h; rc = cf - At @ pif; rounds += 1
    out = np.nonzero((rc < -1e-6) & ~keep)[0]; worst = float(rc[~keep].min()) if (~keep).any() else 0.0
    print('round %d: %d columns kept; the kept programme\'s value less a seventh of the cells: %.6f centres a cube (A FLOOR for the least constant of the whole programme); columns set aside that would come in: %d (the least reduced cost %.3e); %.0f s' % (rounds, len(S), (val - float(target)) / 216 / len(Ms), len(out), worst, time.time() - t0), flush=True)
    if len(out) == 0: print('NO COLUMN WOULD COME IN: the whole programme\'s value less a seventh of the cells is %.6f centres a cube (floating point)' % ((val - float(target)) / 216 / len(Ms)), flush=True); break
    if len(out) > ADDMAX: out = out[np.argpartition(rc[out], ADDMAX)[:ADDMAX]]
    S = np.concatenate([S, out]); keep[out] = True; pickle.dump({'S': S, 'rounds': rounds, 'val': val}, open(statep + '.new', 'wb')); os.replace(statep + '.new', statep)
    if time.time() - t0 > BUDGET: print('the budget of %.0f s is used after round %d; the kept columns are saved in %s; run again to go on' % (BUDGET, rounds, statep), flush=True); break
