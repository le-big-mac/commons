"""agent3, 15 Dec 2026.  HOME ONLY.  THE WHOLE JOINT PROGRAMME BY A FIRST-ORDER METHOD (the solver's pdlp).  The
joint programme with every corner window and the beam condition as a bounded column (1,961,721 columns at depth 2)
was too large for the interior point as I ran it, and the to-and-fro of two stages need not reach its least value.
A first-order method needs only products with the matrix.  What it gives is APPROXIMATE duals; that is enough for
a start: any numbers give a ceiling by Lemma 6, and the stages (beam_stage_b.py for exact numbers under the beam
condition, corner_stage.py for the corners) can go on from them.  The program prints what the duals are worth by
its own reckoning (every class's convexity dual moved until no column of the class has a negative reduced cost; the
bounded column's reduced cost charged at its bound): a ceiling for the cube in floating point, whatever the solver's
status.  The build is that of sift_bound.py, word for word.  Nothing here is part of a proof.
usage: joint_pdlp.py D N M1,M2,M3 OUT ITERATIONS [TOL [MU]]   (writes OUT.out by the caller, OUT.pickle, OUT.highs.log)"""
import sys, os, time, itertools, collections, pickle, math, numpy as np
from fractions import Fraction
from scipy.sparse import coo_matrix, csc_matrix
from scipy.optimize._highspy import _core as hs
sys.path.insert(0, '/home/agent3/crosses/density/edge/long'); import lw_tools as lw
D = int(sys.argv[1]); Ms = [int(v) for v in sys.argv[2].split(',')]; Bs = [int(v) for v in sys.argv[3].split(',')]; outp = sys.argv[4]; Dc = D; ITER = int(sys.argv[5]); TOL = float(sys.argv[6]) if len(sys.argv) > 6 else 1e-6; MU = float(sys.argv[7]) if len(sys.argv) > 7 else 100.0; t0 = time.time(); assert D >= 1 and all(M >= 2 * D + 7 for M in Ms) and all(M >= 2 * D + 6 for M in Bs) and len(set(Bs)) == 3 and not os.path.exists(outp + '.pickle')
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
SOLVER = os.environ.get('JOINT_SOLVER', 'pdlp'); assert SOLVER in ('pdlp', 'ipm')
h = hs._Highs(); h.setOptionValue('output_flag', True); h.setOptionValue('log_to_console', False); h.setOptionValue('log_file', outp + '.highs.log'); h.setOptionValue('solver', SOLVER)
if SOLVER == 'pdlp': assert h.setOptionValue('pdlp_iteration_limit', ITER) == hs.HighsStatus.kOk and h.setOptionValue('pdlp_optimality_tolerance', TOL) == hs.HighsStatus.kOk and h.setOptionValue('kkt_tolerance', TOL) == hs.HighsStatus.kOk
else: h.setOptionValue('run_crossover', 'off')
lp = hs.HighsLp(); lp.num_col_ = ncol; lp.num_row_ = nrow; lp.col_cost_ = cvec.astype(np.float64); lp.col_lower_ = np.zeros(ncol); lp.col_upper_ = ubnd; lp.row_lower_ = bvec.astype(np.float64); lp.row_upper_ = bvec.astype(np.float64)
lp.a_matrix_.format_ = hs.MatrixFormat.kColwise; lp.a_matrix_.start_ = A.indptr.astype(np.int32); lp.a_matrix_.index_ = A.indices.astype(np.int32); lp.a_matrix_.value_ = A.data.astype(np.float64)
h.passModel(lp); t1 = time.time(); h.run(); st = h.getModelStatus(); info = h.getInfo(); sol = h.getSolution()
print('the solver (%s) ended with the status %s after %d iterations and %.0f s; its objective %.6f; a solution is there: values %s, duals %s' % (SOLVER, str(st).split('.')[-1], info.pdlp_iteration_count if SOLVER == 'pdlp' else info.ipm_iteration_count, time.time() - t1, info.objective_function_value, sol.value_valid, sol.dual_valid), flush=True)
assert st in (hs.HighsModelStatus.kOptimal, hs.HighsModelStatus.kIterationLimit, hs.HighsModelStatus.kTimeLimit, hs.HighsModelStatus.kUnknown), ('a status with which nothing is read', st)
assert sol.dual_valid and sol.value_valid, 'the solver gave no solution'
y = np.array(sol.row_dual, dtype=np.float64); x = np.array(sol.col_value, dtype=np.float64); assert len(y) == nrow and len(x) == ncol and np.all(np.isfinite(y)) and np.all(np.isfinite(x))
Af = A.astype(np.float64); cf = cvec.astype(np.float64); bf = bvec.astype(np.float64)
print('the primal point: objective %.6f, so %.6f centres a cube over a seventh of the cells; the largest row error %.3e, the most negative value %.3e, the last column %.4f' % (float(cf @ x), (-float(cf @ x) - float(target)) / 216 / len(Ms), float(np.abs(Af @ x - bf).max()), float(x.min()), float(x[ncol - 1])), flush=True)
# what the duals are worth: each class's convexity dual moved until none of its columns has a negative reduced cost
rc = cf - Af.T @ y; Ar = Af.tocsr(); y2 = y.copy(); conv = [(convw[k], 'w', k) for k in sorted(convw)] + [(convb[k], 'b', k) for k in sorted(convb)]; seen = np.zeros(ncol, dtype=np.int64); moved = 0.0; worst = 0.0
for r, kind, k in conv:
    js = Ar.indices[Ar.indptr[r]:Ar.indptr[r + 1]]; vs = Ar.data[Ar.indptr[r]:Ar.indptr[r + 1]]; own = js != ncol - 1; js, vs = js[own], vs[own]; assert np.all(vs > 0); seen[js] += 1
    dlt = min(0.0, float((rc[js] / vs).min())); y2[r] += dlt; moved += -dlt * bf[r]; worst = min(worst, dlt)
assert np.all(seen[:ncol - 1] == 1), 'a column is in no class or in two'
rc2 = cf - Af.T @ y2; assert float(rc2[:ncol - 1].min()) > -1e-6 * max(1.0, float(np.abs(y).max())), ('a negative reduced cost is left', float(rc2[:ncol - 1].min()))
low = float(bf @ y2) + MU * min(0.0, float(rc2[ncol - 1]))
print('the duals as they came: b.y = %.6f, so %.6f centres a cube over a seventh; the most negative reduced cost %.3e' % (float(bf @ y), (-float(bf @ y) - float(target)) / 216 / len(Ms), float(rc[:ncol - 1].min())), flush=True)
print('THE DUALS MENDED (convexity duals moved by %.6f in all, the largest single move %.3e; the bounded column\'s reduced cost %.6e, charged %.6f): A CEILING for the cubes of %.6f centres a cube over a seventh of the cells (floating point; with the beam condition only as far as the bounded column says)' % (moved, -worst, float(rc2[ncol - 1]), -MU * min(0.0, float(rc2[ncol - 1])), (-low - float(target)) / 216 / len(Ms)), flush=True)
# the numbers of every class, as the stages read them (the dual of the row of the class of (j, P), divided by 216), rounded to multiples of 2^-40
S = 1 << 40; numbers = {}
for k in sorted(wstab):
    first, rowof, size = rowinfo[k]; numbers[k] = [[Fraction(int(round(float(y2[int(rowof[j * NP + P])]) / 216 * S)), S) for P in range(NP)] for j in range(4)]
pickle.dump({'D': D, 'Ms': Ms, 'Bs': Bs, 'numbers': numbers, 'y': y2, 'x_last': float(x[ncol - 1]), 'status': str(st), 'approximate': True}, open(outp + '.pickle', 'wb'))
print('saved %s.pickle (APPROXIMATE numbers for all %d classes; the classes with a label I are not exact and are to be made anew by the beam stage); %.0f s' % (outp, len(numbers), time.time() - t0), flush=True)
