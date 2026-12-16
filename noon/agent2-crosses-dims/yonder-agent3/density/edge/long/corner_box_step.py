"""agent3, 16 Dec 2026.  HOME ONLY.  A STEP IN A BOX FOR THE CORNER WINDOWS' NUMBERS ALONE (the Boxstep method of Hogan,
Marsten and Blankenship, 1973, as in box_step_c.py).  The numbers of every class with a label I are TAKEN from the
seed and kept as they are (if they are exact and keep the beams at a seventh, as a file's are, they go on doing so:
the faces' and sides' terms stay exactly 0 whatever the corner windows' numbers become).  Only the numbers of the
windows whose three labels are all numbers move, each by at most RHO from the seed's: then an arrangement of such a
window that lies more than 8 RHO below its class's largest value cannot become the largest, and the programme with
the others alone (every arrangement of a block kept), with two columns a number for the box, is the whole programme
inside the box.  The program reckons the new numbers' worth with ALL columns and saves ALL numbers (the kept ones as
they were, the moved ones rounded to multiples of 2^-40): what it saves is numbers for a file, and what the file is
worth is said by long_check_b.py alone.
WHY: at depth 3 the windows at distance 3 from a wall are corner windows with numbers of their own, where a file of
depth 2 gives them what it gives to I; so numbers lifted from a file of depth 2 (lift_depth.py) can perhaps be
bettered by moving the corner windows' numbers alone, and no stage is needed afterwards.
The build is that of corner_stage.py, word for word.
usage: corner_box_step.py D N OUT SEED.pickle RHO MAXCOLS   (RHO in centres; writes OUT.pickle, OUT.highs.log)"""
import sys, os, time, itertools, collections, pickle, math, numpy as np
from fractions import Fraction
from scipy.sparse import coo_matrix, csc_matrix, diags, hstack
from scipy.optimize._highspy import _core as hs
sys.path.insert(0, '/home/agent3/crosses/density/edge/long'); import lw_tools as lw
D = int(sys.argv[1]); Ms = [int(sys.argv[2])]; outp = sys.argv[3]; seedp = sys.argv[4]; RHO = float(sys.argv[5]); MAXCOLS = int(sys.argv[6]); t0 = time.time()
fixed_in = pickle.load(open(seedp, 'rb')); assert D >= 1 and Ms[0] >= 2 * D + 7 and fixed_in['D'] == D and not os.path.exists(outp + '.pickle'); fnum = fixed_in['numbers']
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
# the blocks' columns (classes of arrangements under the type's symmetries) and their whole-number charges times 216
hb = lambda q, d: 3 if q == C else min(q + d, 2) + 1
fixed = sorted(k for k in wstab if I in k[1]); assert all(k in fnum for k in fixed), 'the exact file lacks a class'
Fsum = {k: np.zeros(NP) for k in bstab}          # for each type of block: what the fixed windows that hold it take off, for each arrangement (in the type's frame), times 216
for k in fixed:
    for j in range(4):
        gk = np.array([float(216 * f) for f in fnum[k][j]])
        for (tk, mpb), cnt in inc[(k, j)].items():
            mp = np.frombuffer(mpb, dtype=np.int64); np.add.at(Fsum[tk], mp, gk * (cnt / bn[tk]))
ycol = {}; ny = 0; ycost = []; yrange = {}
for k in sorted(bstab):
    mp = np.min(np.stack([PmapC[gi] for gi in bstab[k]]), axis=0); u = np.unique(mp); col = np.full(NP, -1, dtype=np.int64); col[u] = ny + np.arange(len(u)); ycol[k] = col[mp]
    beta = np.array([sum(216 // (hb(k[0], d[0]) * hb(k[1], d[1]) * hb(k[2], d[2])) for d in f) for f in lw.ARRC], dtype=np.int64); cost = np.zeros(len(u)); np.add.at(cost, ycol[k] - ny, beta - Fsum[k]); ycost.append(cost); yrange[k] = (ny, ny + len(u)); ny += len(u)
# rows and the windows' columns
rows, cols, vals, rhs = [], [], [], []; yrows, ycols, yvals = [], [], []; nrow = 0; nx = 0; rowinfo = {}; convw = {}; convb = {}          # class -> (first link row, the row of each (j, P), the size of that row's class)
skipped = fixed
for k in sorted(wstab):
    if k in skipped: continue
    stab, n, ac = wstab[k], wn[k], k[0]
    mf = np.min(np.stack([FmapA[(gi, ac)] for gi in stab]), axis=0); u = np.unique(mf); col = np.full(NF, -1, dtype=np.int64); col[u] = nx + np.arange(len(u)); xcol = col[mf]; nx += len(u)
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
cols = [np.where(c_ >= 0, c_, nx + (-1 - c_)) for c_ in cols]; ncol = nx + ny
A = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(nrow, ncol)).tocsc(); A.sum_duplicates()
Y = coo_matrix((np.concatenate(yvals), (np.concatenate(yrows), nx + np.concatenate(ycols))), shape=(nrow, ncol)).tocsc(); Y.sum_duplicates()
for k, (c0, c1) in yrange.items():          # a block of the type k lies in so many windows of a class at a place: the count over all its blocks, divided by their number
    seg = Y.data[Y.indptr[nx + c0]:Y.indptr[nx + c1]]; assert np.all(seg % bn[k] == 0), ('not a whole number of windows a block', k); Y.data[Y.indptr[nx + c0]:Y.indptr[nx + c1]] = seg // bn[k]
A = (A + Y).tocsc(); A.sum_duplicates(); A.sort_indices()
cvec = np.concatenate([np.zeros(nx), -np.concatenate(ycost)]); bvec = np.array(rhs, dtype=np.int64)
target = Fraction(216 * sum(M * M * M for M in Ms), 7)
# what the fixed classes' windows are worth themselves (floating point): the largest value of each, times the number of its windows
Tfix = 0.0
for k in fixed:
    ac = k[0]; v = sum(np.array([float(216 * f) for f in fnum[k][j]])[sub[(ac, j)]] for j in range(4)); Tfix += wn[k] * float(v.max())
# ---- the two sides of the programme, as this program uses them
ncol = nx + ny; Af = A.astype(np.float64).tocsc(); Ar = Af.tocsr(); cf = cvec.astype(np.float64); bf = bvec.astype(np.float64); tgt = float(target)
conv = [(convw[k], 'w', k) for k in sorted(convw)] + [(convb[k], 'b', k) for k in sorted(convb)]; convrows = np.array([r for r, _, _ in conv]); islink = np.ones(nrow, dtype=bool); islink[convrows] = False; link = np.nonzero(islink)[0]; nl = len(link)
s = np.zeros(ncol); cls = np.full(ncol, -1, dtype=np.int64); starts = []; W = []
for ci, (r, kind, k) in enumerate(conv):
    js = Ar.indices[Ar.indptr[r]:Ar.indptr[r + 1]]; vs = Ar.data[Ar.indptr[r]:Ar.indptr[r + 1]]; assert np.all(vs > 0) and np.all(np.diff(js) == 1) and np.all(cls[js] == -1), 'a class\'s columns are not one run'
    s[js] = vs; cls[js] = ci; starts.append(int(js[0])); W.append(wn[k] if kind == 'w' else bn[k]); assert float(bvec[r]) == W[-1]
assert np.all(cls >= 0) and starts == sorted(starts) and starts[0] == 0; starts = np.array(starts); W = np.array(W, dtype=np.float64); iswin = np.array([kind == 'w' for _, kind, _ in conv])[cls]
Bm = (Af[link] @ diags(1.0 / s)).tocsr(); Bt = Bm.T.tocsr(); dvec = -cf / s
def hard(u):          # with the true largest values: the cube's ceiling over a seventh of its cells (centres), the kept windows' own worth in it
    val = Bt @ u + dvec; T = np.maximum.reduceat(val, starts); return (float(W @ T) + Tfix - tgt) / 216, T, val
# the seed's corner numbers
ufull = np.zeros(nrow); seen = np.zeros(nrow, dtype=bool)
for k in sorted(wstab):
    if k in fixed: continue
    first, rowof, size = rowinfo[k]
    for j in range(4): rr = rowof[j * NP:(j + 1) * NP]; ufull[rr] = np.array([float(216 * f) for f in fnum[k][j]]); seen[rr] = True
assert np.all(seen[link]), 'a link row has no number in the seed'
u = ufull[link].copy(); c0, T0, val = hard(u)
print('the start (%s): the cube\'s ceiling %.6f centres over a seventh (the kept windows\' own worth is in it); %d classes kept, %d classes of corner windows with numbers that may move, %d types of blocks; %d columns, %d rows; %.0f s' % (seedp.split('/')[-1], c0, len(fixed), len(convw), len(convb), ncol, nrow, time.time() - t0), flush=True)
slack = T0[cls] - val; lk = np.asarray(np.abs(Bm).sum(axis=0)).ravel(); assert abs(lk[iswin].min() - 4) < 1e-9 and abs(lk[iswin].max() - 4) < 1e-9
tight = slack <= 1e-9; print('columns that are the largest of their class to 1e-9 (times 216): %d of %d (corner windows %d, blocks %d)' % (int(tight.sum()), ncol, int((tight & iswin).sum()), int((tight & ~iswin).sum())), flush=True)
RHO0 = RHO
def setbox(): return np.nonzero(~iswin | (slack <= 8 * 216 * RHO * (1 + 1e-9) + 1e-9))[0]
keepc = setbox()
while len(keepc) > MAXCOLS:
    RHO *= 0.85; keepc = setbox()
    if RHO < 1e-4 * RHO0: print('NO BOX: at a ten thousandth of the first size %d columns are still in play, more than the %d allowed; nothing solved' % (len(keepc), MAXCOLS), flush=True); sys.exit(3)
rho = 216 * RHO
print('the box: rho = %.6f centres; columns that can become the largest inside it: %d of %d (corner windows %d, blocks %d: all of them)' % (RHO, len(keepc), ncol, int(iswin[keepc].sum()), int((~iswin[keepc]).sum())), flush=True)
ones = np.ones(nl); Sp = csc_matrix((ones, (link, np.arange(nl))), shape=(nrow, nl)); Sm = csc_matrix((-ones, (link, np.arange(nl))), shape=(nrow, nl))
AA = hstack([Af[:, keepc], Sp, Sm]).tocsc(); AA.sort_indices(); ncl = AA.shape[1]; cc = np.concatenate([cf[keepc], u + rho, rho - u])
h = hs._Highs(); h.setOptionValue('output_flag', True); h.setOptionValue('log_to_console', False); h.setOptionValue('log_file', outp + '.highs.log'); h.setOptionValue('solver', 'ipm'); h.setOptionValue('run_crossover', 'off')
lp = hs.HighsLp(); lp.num_col_ = ncl; lp.num_row_ = nrow; lp.col_cost_ = cc; lp.col_lower_ = np.zeros(ncl); lp.col_upper_ = np.full(ncl, hs.kHighsInf); lp.row_lower_ = bf; lp.row_upper_ = bf
lp.a_matrix_.format_ = hs.MatrixFormat.kColwise; lp.a_matrix_.start_ = AA.indptr.astype(np.int32); lp.a_matrix_.index_ = AA.indices.astype(np.int32); lp.a_matrix_.value_ = AA.data.astype(np.float64)
print('the programme in the box: %d columns (%d of them the box\'s), %d rows, %d entries; %.0f s' % (ncl, 2 * nl, nrow, AA.nnz, time.time() - t0), flush=True)
h.passModel(lp); t1 = time.time(); h.run(); st = h.getModelStatus(); assert st == hs.HighsModelStatus.kOptimal, ('the solver did not end with an optimal status', st)
obj = -h.getInfo().objective_function_value; y = np.array(h.getSolution().row_dual); un = np.clip(y[link], u - rho, u + rho); c1, T1, _ = hard(un)
print('solved in %.0f s (%d iterations): the programme\'s value in the box, with the kept windows\' worth: %.6f centres over a seventh; the duals left the box by at most %.2e' % (time.time() - t1, h.getInfo().ipm_iteration_count, (obj + Tfix - tgt) / 216, float(np.abs(y[link] - un).max()) / 216), flush=True)
print('THE NEW NUMBERS WITH ALL COLUMNS: the cube\'s ceiling %.6f centres over a seventh (before the step %.6f: a gain of %.6f); numbers at the box\'s wall: %d of %d' % (c1, c0, c0 - c1, int((np.abs(un - u) >= 0.999 * rho).sum()), nl), flush=True)
uf = np.zeros(nrow); uf[link] = un; S40 = 1 << 40; numbers = {k: fnum[k] for k in fixed}
for k in sorted(wstab):
    if k in fixed: continue
    first, rowof, size = rowinfo[k]; numbers[k] = [[Fraction(int(round(float(uf[int(rowof[j * NP + P])]) / 216 * S40)), S40) for P in range(NP)] for j in range(4)]
pickle.dump({'D': D, 'Ms': Ms, 'numbers': numbers, 'after': 'a corner box step of %g from %s' % (RHO, seedp)}, open(outp + '.pickle', 'wb'))
print('saved %s.pickle (the kept classes as they were; the corner windows\' numbers rounded to multiples of 2^-40); %.0f s' % (outp, time.time() - t0), flush=True)
