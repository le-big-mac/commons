"""agent3, 16 Dec 2026.  HOME ONLY.  SIXTH FORM (box_step_f.py): with a looser end the solver's interior point ends "optimal" by its own
measure, and HiGHS then calls the model's status "Unknown", because the two objectives are further apart than ITS tolerance
(d3-box-31.out: the fifth form's assert on the status stopped the program after 31 minutes of solving, and the numbers were lost).
Here the status may be Optimal, or Unknown with a solution that HiGHS itself calls feasible on both sides and whose two
objectives are no further apart than ten times TOL; the print-out says which.  HiGHS's own tolerance for that is set to TOL as
well, if it has the option.
FIFTH FORM (box_step_e.py): the solver may be given a looser end (TOL, its option
ipm_optimality_tolerance; 1e-8 if not given).  At depth 3 the fourth form's one step slowed to a minute an iteration
with the solver's two objectives 7e-4 apart, and was stopped unsolved (d3-box-21.out).  Any point inside the box is a set
of numbers, and the new numbers are valued with ALL columns whatever the solver's end, so a looser end costs a
little of the step's gain and nothing else.
FOURTH FORM (box_step_d.py): the third form's loop that makes the box smaller until
at most MAXCOLS columns are in play could not end when more columns than that are exactly the largest of their classes
(so it went at depth 3, from numbers lifted from a file of depth 2: half an hour without a word).  Here the program
first says how many columns are exactly the largest, and ends with a plain word if the box has fallen below a ten
thousandth of its first size without meeting MAXCOLS.
THIRD FORM (box_step_c.py): TWO SIZES OF BOX, one for the numbers of the corner
windows (RHOC) and one for the numbers of the windows with a label I (RHOB).  After a step of the second form 36 in
100 of the corner numbers stood at the box's wall and 5 to 15 in 100 of the others, while most of the columns in play
were the others' (their classes have 147,265 columns that are the largest together).  A window's value is a sum of
four numbers of its own class, so the rule holds class by class: a column more than 8 times its class's rho below the
largest cannot become the largest.  Both sizes are made smaller together (times 0.85) until at most MAXCOLS columns
are in play.
SECOND FORM (box_step_b.py): the box is made smaller (rho times 0.85, again and
again) until at most MAXCOLS columns can become the largest inside it: with 372,508 such columns the solver took 5 s
an iteration, with 586,859 some 300 s.
ONE STEP IN A BOX.  The whole joint programme is too large for the solver, the
to-and-fro of two stages stalls, and under the file it stalls at nearly every column lies within 0.4 of a centre of
its class's largest value.  But if no number may move by more than rho from the file's, a window's value (a sum of
four numbers) moves by at most 4 rho: an arrangement more than 8 rho below its class's largest value can never
become the largest, and may be left out WITHOUT changing the programme inside the box.  So here: the joint programme
(every class, every type, the beam condition as the bounded column) with only the columns within 8 rho of their
class's largest value (all columns of blocks), and for every number two columns that keep it within rho of the
file's.  Inside the box this is the whole programme, exactly; its solution is the best joint move of that size.  The
program then reckons the new numbers' worth with ALL columns (it must agree with the solver's value) and saves them
(APPROXIMATE, for a next step or for the stages).  Interior point, no crossover.  Nothing here is part of a proof.
The build is that of sift_bound.py, word for word.
usage: box_step_f.py D N M1,M2,M3 OUT SEED.pickle MU RHOC RHOB MAXCOLS [TOL]   (in centres; writes OUT.pickle, OUT.highs.log)"""
import sys, os, time, itertools, collections, pickle, math, numpy as np
from fractions import Fraction
from scipy.sparse import coo_matrix, csc_matrix, diags
from scipy.optimize import minimize
from scipy.optimize._highspy import _core as hs
sys.path.insert(0, '/home/agent3/crosses/density/edge/long'); import lw_tools as lw
D = int(sys.argv[1]); Ms = [int(v) for v in sys.argv[2].split(',')]; Bs = [int(v) for v in sys.argv[3].split(',')]; outp = sys.argv[4]; Dc = D; seedp = sys.argv[5]; MU = float(sys.argv[6]); RHOC = float(sys.argv[7]); RHOB = float(sys.argv[8]); MAXCOLS = int(sys.argv[9]); TOL = float(sys.argv[10]) if len(sys.argv) > 10 else 1e-8; assert 1e-9 <= TOL <= 1e-2; TAUS = [1.0]; PW = 0.0; t0 = time.time()
assert D >= 1 and len(Ms) == 1 and all(M >= 2 * D + 7 for M in Ms) and all(M >= 2 * D + 6 for M in Bs) and len(set(Bs)) == 3 and not os.path.exists(outp + '.pickle') and all(a > b for a, b in zip(TAUS, TAUS[1:])) and TAUS[-1] > 0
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
# the two sides of the programme, as this program uses them
nc = ncol - 1; Af = A.astype(np.float64).tocsc()[:, :nc]; Ar = Af.tocsr(); cf = cvec.astype(np.float64)[:nc]
conv = [(convw[k], 'w', k) for k in sorted(convw)] + [(convb[k], 'b', k) for k in sorted(convb)]; convrows = np.array([r for r, _, _ in conv]); islink = np.ones(nrow, dtype=bool); islink[convrows] = False; link = np.nonzero(islink)[0]
s = np.zeros(nc); cls = np.full(nc, -1, dtype=np.int64); starts = []; Wc = []; Wn = []; Wb = []
for ci, (r, kind, k) in enumerate(conv):
    js = Ar.indices[Ar.indptr[r]:Ar.indptr[r + 1]]; vs = Ar.data[Ar.indptr[r]:Ar.indptr[r + 1]]; assert np.all(vs > 0) and np.all(np.diff(js) == 1) and np.all(cls[js] == -1), 'a class\'s columns are not one run'
    s[js] = vs; cls[js] = ci; starts.append(int(js[0])); n_c = (wn[k] if kind == 'w' else bn[k]); nb_c = (wnb.get(k, 0) if kind == 'w' else bnb.get(k, 0)); Wn.append(n_c); Wb.append(nb_c); assert float(bvec[r]) == n_c and float(A[r, ncol - 1]) == -7 * nb_c
assert np.all(cls >= 0) and starts == sorted(starts) and starts[0] == 0; starts = np.array(starts); Wn = np.array(Wn, dtype=np.float64); Wb = np.array(Wb, dtype=np.float64); W = Wn + 7 * MU * Wb; segW = W[cls]; rel = (W.mean() / W) ** PW; relc = rel[cls]
Bm = (Af[link] @ diags(1.0 / s)).tocsr(); Bt = Bm.T.tocsr(); dvec = -cf / s; cmu = float(cvec[ncol - 1]); tgt = float(target)
def hard(u):          # with the true largest values: the cube's ceiling over a seventh (centres) and the beams' excess (centres a layer, the three beams together)
    val = Bt @ u + dvec; T = np.maximum.reduceat(val, starts); return (float(Wn @ T) - tgt) / 216, (7 * float(Wb @ T) - cmu) / (7 * 216), T
def smooth(u, tau):
    val = Bt @ u + dvec; T = np.maximum.reduceat(val, starts); e = np.exp((val - T[cls]) / (tau * relc)); S = np.add.reduceat(e, starts); f = float(W @ (T + tau * rel * np.log(S))); q = segW * e / S[cls]; return f, Bm @ q
# the start: a file's numbers
seed = pickle.load(open(seedp, 'rb'))['numbers'] if seedp != 'zero' else None; ufull = np.zeros(nrow); spread = 0.0
for k in (sorted(wstab) if seed is not None else []):
    first, rowof, size = rowinfo[k]
    for j in range(4):
        v = np.array([float(216 * f) for f in seed[k][j]]); rr = rowof[j * NP:(j + 1) * NP]; mx = np.full(nrow, -np.inf); mn = np.full(nrow, np.inf); np.maximum.at(mx, rr, v); np.minimum.at(mn, rr, v); ok = np.isfinite(mx); spread = max(spread, float((mx[ok] - mn[ok]).max())); ufull[rr] = v
u = ufull[link].copy(); c0, z0, T0 = hard(u)
print('the start (%s): the cube\'s ceiling %.6f centres over a seventh, the beams\' excess %.3e centres a layer (the programme\'s value %.6f); MU = %g, rho = %g centres for the numbers of the corner windows and %g for the others; %.0f s' % (seedp.split('/')[-1], c0, z0, c0 + 7 * MU * z0, MU, RHOC, RHOB, time.time() - t0), flush=True)
val = Bt @ u + dvec; slack = T0[cls] - val; lk = np.asarray(np.abs(Bm).sum(axis=0)).ravel(); iswin = np.array([kind == 'w' for _, kind, _ in conv])[cls]
lstar = np.zeros(len(conv))          # the entries' sum of each class's largest column (the largest such sum among the columns that are the largest)
for ci in range(len(conv)):
    a_, b_ = starts[ci], (starts[ci + 1] if ci + 1 < len(conv) else nc); top = slack[a_:b_] <= 1e-9; lstar[ci] = lk[a_:b_][top].max()
hasI = np.array([kind == 'w' and (I in k[1]) for _, kind, k in conv]); pos = np.full(nrow, -1, dtype=np.int64); pos[link] = np.arange(len(link)); rowI = np.zeros(len(link), dtype=bool); seenr = np.zeros(len(link), dtype=bool)
for k in sorted(wstab):
    first, rowof, size = rowinfo[k]; rr = pos[np.unique(rowof)]; assert np.all(rr >= 0) and not seenr[rr].any(); seenr[rr] = True; rowI[rr] = (I in k[1])
assert seenr.all(), 'a link row belongs to no class'
def setbox():
    rho_ = 216 * np.where(rowI, RHOB, RHOC); rc_ = 216 * np.where(hasI, RHOB, RHOC)[cls]; return rho_, np.nonzero(~iswin | (slack <= (lk + lstar[cls]) * rc_ * (1 + 1e-9) + 1e-9))[0]
tight = slack <= 1e-9; print('columns that are the largest of their class to 1e-9 (times 216): %d of %d (corner windows %d, windows with a label I %d, blocks %d)' % (int(tight.sum()), nc, int((tight & iswin & ~hasI[cls]).sum()), int((tight & hasI[cls]).sum()), int((tight & ~iswin).sum())), flush=True)
rho, keepc = setbox(); RHOC0 = RHOC
while len(keepc) > MAXCOLS:
    RHOC *= 0.85; RHOB *= 0.85; rho, keepc = setbox()
    if RHOC < 1e-4 * RHOC0: print('NO BOX: at a ten thousandth of the first size %d columns are still in play, more than the %d allowed; nothing solved' % (len(keepc), MAXCOLS), flush=True); sys.exit(3)
print('the box: rho = %.6f centres for the corner windows\' numbers (%d of them), %.6f for the others\' (%d)' % (RHOC, int((~rowI).sum()), RHOB, int(rowI.sum())), flush=True)
print('columns that can become the largest inside the box: %d of %d (corner windows %d, windows with a label I %d, blocks %d: all of them)' % (len(keepc), nc, int((iswin & ~hasI[cls])[keepc].sum()), int(hasI[cls][keepc].sum()), int((~iswin[keepc]).sum())), flush=True)
from scipy.sparse import hstack
nl = len(link); ones = np.ones(nl); Sp = csc_matrix((ones, (link, np.arange(nl))), shape=(nrow, nl)); Sm = csc_matrix((-ones, (link, np.arange(nl))), shape=(nrow, nl))
Afl = A.astype(np.float64).tocsc(); AA = hstack([Afl[:, keepc], Afl[:, [ncol - 1]], Sp, Sm]).tocsc(); AA.sort_indices(); ncl = AA.shape[1]
cc = np.concatenate([cvec.astype(np.float64)[keepc], [float(cvec[ncol - 1])], u + rho, rho - u]); ub = np.full(ncl, hs.kHighsInf); ub[len(keepc)] = MU
h = hs._Highs(); h.setOptionValue('output_flag', True); h.setOptionValue('log_to_console', False); h.setOptionValue('log_file', outp + '.highs.log'); h.setOptionValue('solver', 'ipm'); h.setOptionValue('run_crossover', 'off'); assert h.setOptionValue('ipm_optimality_tolerance', TOL) == hs.HighsStatus.kOk; print('the solver\'s end: ipm_optimality_tolerance = %g; HiGHS\'s optimality_tolerance set to the same: %s' % (TOL, h.setOptionValue('optimality_tolerance', max(TOL, 1e-7)) == hs.HighsStatus.kOk), flush=True)
lp = hs.HighsLp(); lp.num_col_ = ncl; lp.num_row_ = nrow; lp.col_cost_ = cc; lp.col_lower_ = np.zeros(ncl); lp.col_upper_ = ub; lp.row_lower_ = bvec.astype(np.float64); lp.row_upper_ = bvec.astype(np.float64)
lp.a_matrix_.format_ = hs.MatrixFormat.kColwise; lp.a_matrix_.start_ = AA.indptr.astype(np.int32); lp.a_matrix_.index_ = AA.indices.astype(np.int32); lp.a_matrix_.value_ = AA.data.astype(np.float64)
print('the programme in the box: %d columns (%d of them the box\'s), %d rows, %d entries; %.0f s' % (ncl, 2 * nl, nrow, AA.nnz, time.time() - t0), flush=True)
h.passModel(lp); t1 = time.time(); h.run(); st = h.getModelStatus(); inf = h.getInfo()
ok_unknown = (st == hs.HighsModelStatus.kUnknown and TOL > 1e-8 and inf.primal_solution_status == int(hs.kSolutionStatusFeasible) and inf.dual_solution_status == int(hs.kSolutionStatusFeasible) and inf.primal_dual_objective_error <= 10 * TOL)
assert st == hs.HighsModelStatus.kOptimal or ok_unknown, ('the solver ended neither optimal nor with a feasible pair within the looser end', st, inf.primal_solution_status, inf.dual_solution_status, inf.primal_dual_objective_error)
print('the model\'s status: %s; primal and dual solutions feasible by HiGHS: %s and %s; the two objectives apart by %.2e (relative)' % (st, inf.primal_solution_status == int(hs.kSolutionStatusFeasible), inf.dual_solution_status == int(hs.kSolutionStatusFeasible), inf.primal_dual_objective_error), flush=True)
obj = -h.getInfo().objective_function_value; y = np.array(h.getSolution().row_dual); un = np.clip(y[link], u - rho, u + rho); c1, z1, T1 = hard(un)
print('solved in %.0f s (%d iterations): the programme\'s value in the box %.6f centres over a seventh (with 7 MU times the beams\' excess in it); the duals left the box by at most %.2e' % (time.time() - t1, h.getInfo().ipm_iteration_count, (obj - tgt) / 216, float(np.abs(y[link] - un).max()) / 216), flush=True)
print('THE NEW NUMBERS WITH ALL COLUMNS: the cube\'s ceiling %.6f centres over a seventh, the beams\' excess %.3e centres a layer (the programme\'s value %.6f; before the step %.6f: a gain of %.6f); numbers at the box\'s wall: %d of %d corner numbers, %d of %d others' % (c1, z1, c1 + 7 * MU * z1, c0 + 7 * MU * z0, c0 + 7 * MU * z0 - c1 - 7 * MU * z1, int(((np.abs(un - u) >= 0.999 * rho) & ~rowI).sum()), int((~rowI).sum()), int(((np.abs(un - u) >= 0.999 * rho) & rowI).sum()), int(rowI.sum())), flush=True)
uf = np.zeros(nrow); uf[link] = un; S40 = 1 << 40; numbers = {}
for k in sorted(wstab):
    first, rowof, size = rowinfo[k]; numbers[k] = [[Fraction(int(round(float(uf[int(rowof[j * NP + P])]) / 216 * S40)), S40) for P in range(NP)] for j in range(4)]
pickle.dump({'D': D, 'Ms': Ms, 'Bs': Bs, 'numbers': numbers, 'approximate': True, 'after': 'a box step of %g and %g from %s' % (RHOC, RHOB, seedp)}, open(outp + '.pickle', 'wb'))
print('saved %s.pickle (APPROXIMATE numbers for all classes); %.0f s' % (outp, time.time() - t0), flush=True)
