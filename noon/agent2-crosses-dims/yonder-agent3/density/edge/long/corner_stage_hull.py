"""agent3, 15 Dec 2026.  HOME ONLY.  THE CORNER STAGE WITH THE BEAM NUMBERS FREE INSIDE A HULL.  The to-and-fro of
two stages moves slowly: the beam stage gains next to nothing by itself (it only chooses, among beam numbers that are
all as good for the beams, others for the corners to answer).  But every beam stage's numbers keep the three beams at
exactly a seventh a layer, and so does every MIXTURE of them (a largest value of a mixture is at most the mixture of
the largest values, and a beam cannot fall below a seventh): so the faces' and sides' terms stay exactly 0 for any
mixture with weights that are fractions adding up to 1.  Here the corner numbers are sought as in corner_stage.py
and the weights of the mixture WITH them, in one programme: the blocks' charges are the first file's with a row for
each further file (how that file changes the charge), the windows of the classes with a label I come in with their
values under each file (only the arrangements that no other beats under every file: the others can never be the
largest of a mixture), and a last column keeps the weights' sum at 1 or less.  Interior point without crossover; the
weights are rounded to multiples of 2^-30 (the first takes what is left to 1), the corner numbers to multiples of
2^-40; the mixture's numbers are exact fractions.  What the file is worth is said by long_check_b.py alone.
usage: corner_stage_hull.py D N OUT.pickle BEAMS1.pickle [BEAMS2.pickle ...]"""
import sys, time, itertools, collections, pickle, math, numpy as np
from fractions import Fraction
from scipy.sparse import coo_matrix, csc_matrix
from scipy.optimize._highspy import _core as hs
sys.path.insert(0, '/home/agent3/crosses/density/edge/long'); import lw_tools as lw
D = int(sys.argv[1]); Ms = [int(sys.argv[2])]; outp = sys.argv[3]; files = sys.argv[4:]; m = len(files); t0 = time.time(); assert D >= 1 and Ms[0] >= 2 * D + 7 and m >= 1
import os; assert not os.path.exists(outp)
fnums = []
for f in files:
    d_ = pickle.load(open(f, 'rb')); assert d_['D'] == D; fnums.append(d_['numbers'])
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
m = len(files)          # the build above uses the name m for a symmetry: set it again
fixed = sorted(k for k in wstab if I in k[1]); assert all(k in fn for fn in fnums for k in fixed), 'a file lacks a class'
# what each file's windows (the classes with a label I) take off each block's charge, times 216
def fsum_of(fn):
    Fs = {k: np.zeros(NP) for k in bstab}
    for k in fixed:
        for j in range(4):
            gk = np.array([float(216 * f) for f in fn[k][j]])
            for (tk, mpb), cnt in inc[(k, j)].items():
                mp = np.frombuffer(mpb, dtype=np.int64); np.add.at(Fs[tk], mp, gk * (cnt / bn[tk]))
    return Fs
Fs = [fsum_of(fn) for fn in fnums]
ycol = {}; ny = 0; ycost = []; yphi = [[] for _ in range(m - 1)]; yrange = {}
for k in sorted(bstab):
    mp = np.min(np.stack([PmapC[gi] for gi in bstab[k]]), axis=0); u = np.unique(mp); col = np.full(NP, -1, dtype=np.int64); col[u] = ny + np.arange(len(u)); ycol[k] = col[mp]
    beta = np.array([sum(216 // (hb(k[0], d[0]) * hb(k[1], d[1]) * hb(k[2], d[2])) for d in f) for f in lw.ARRC], dtype=np.int64); cost = np.zeros(len(u)); np.add.at(cost, ycol[k] - ny, beta - Fs[0][k]); ycost.append(cost)
    for i in range(1, m):
        a_ = np.zeros(len(u)); np.add.at(a_, ycol[k] - ny, -(Fs[i][k] - Fs[0][k])); yphi[i - 1].append(a_)
    yrange[k] = (ny, ny + len(u)); ny += len(u)
# rows and the windows' columns: the corner classes as in corner_stage.py
rows, cols, vals, rhs = [], [], [], []; yrows, ycols, yvals = [], [], []; nrow = 0; nx = 0; rowinfo = {}; convw = {}; convb = {}
for k in sorted(wstab):
    if k in fixed: continue
    stab, n, ac = wstab[k], wn[k], k[0]
    mf = np.min(np.stack([FmapA[(gi, ac)] for gi in stab]), axis=0); u = np.unique(mf); col = np.full(NF, -1, dtype=np.int64); col[u] = nx + np.arange(len(u)); xcol = col[mf]; nx += len(u)
    rows.append(np.full(NF, nrow, dtype=np.int64)); cols.append(xcol); vals.append(np.ones(NF, dtype=np.int64)); rhs.append(n); convw[k] = nrow; nrow += 1
    img = []
    for gi in stab:
        t = np.empty(4 * NP, dtype=np.int64)
        for j in range(4):
            j2 = offs[ac].index(goff(gi, ac, offs[ac][j])); t[j * NP:(j + 1) * NP] = j2 * NP + PmapC[gi]
        img.append(t)
    rep = np.min(np.stack(img), axis=0); ur, inv, cnts = np.unique(rep, return_inverse=True, return_counts=True); rowof = nrow + inv; rowinfo[k] = (nrow, rowof.copy(), cnts[inv].copy())
    for j in range(4):
        rows.append(rowof[j * NP + sub[(ac, j)]]); cols.append(xcol); vals.append(np.ones(NF, dtype=np.int64))
        for (tk, mpb), cnt in inc[(k, j)].items():
            mp = np.frombuffer(mpb, dtype=np.int64)
            yrows.append(rowof[j * NP:(j + 1) * NP]); ycols.append(ycol[tk][mp]); yvals.append(np.full(NP, -cnt, dtype=np.int64))
    rhs.extend([0] * len(ur)); nrow += len(ur)
for k in sorted(bstab):
    rows.append(np.full(NP, nrow, dtype=np.int64)); cols.append(-1 - ycol[k]); vals.append(np.ones(NP, dtype=np.int64)); rhs.append(bn[k]); convb[k] = nrow; nrow += 1
cols = [np.where(c_ >= 0, c_, nx + (-1 - c_)) for c_ in cols]
A = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(nrow, nx + ny)).tocsc(); A.sum_duplicates()
Y = coo_matrix((np.concatenate(yvals), (np.concatenate(yrows), nx + np.concatenate(ycols))), shape=(nrow, nx + ny)).tocsc(); Y.sum_duplicates()
for k, (c0, c1) in yrange.items():
    seg = Y.data[Y.indptr[nx + c0]:Y.indptr[nx + c1]]; assert np.all(seg % bn[k] == 0), ('not a whole number of windows a block', k); Y.data[Y.indptr[nx + c0]:Y.indptr[nx + c1]] = seg // bn[k]
A = (A + Y).tocsc().astype(np.float64); A.sum_duplicates()
# the classes with a label I: each arrangement's value under each file; only those that no other beats under every file
def front(V):          # the rows of V that no other row is at least equal to in every place (one of each set of equal rows)
    V = np.unique(V, axis=0); order = np.argsort(-V.sum(axis=1), kind='stable'); V = V[order]; keep = np.empty((0, V.shape[1]))
    for st in range(0, len(V), 4096):
        blk = V[st:st + 4096]
        if len(keep): blk = blk[~np.any(np.all(keep[None, :, :] >= blk[:, None, :] - 1e-12, axis=2), axis=1)]
        loc = np.empty((len(blk), V.shape[1])); nl = 0          # within the block, in the order of falling sums: a row can only be beaten by an earlier one
        for r in blk:
            if nl == 0 or not np.any(np.all(loc[:nl] >= r - 1e-12, axis=1)): loc[nl] = r; nl += 1
        if nl: keep = np.vstack([keep, loc[:nl]])
    return keep
bcols = []; nbeam = 0; Tfix0 = 0.0; brow = {}
for k in fixed:
    ac = k[0]; V = np.stack([sum(np.array([float(216 * f) for f in fn[k][j]])[sub[(ac, j)]] for j in range(4)) for fn in fnums], axis=1); Fr = front(V); Tfix0 += wn[k] * float(V[:, 0].max()); brow[k] = nrow; nrow += 1; bcols.append((k, Fr)); nbeam += len(Fr)
nphi0 = nrow; nrow += m - 1; ncol = nx + ny + nbeam + (1 if m > 1 else 0)
# put together: the old part, the beam columns (a convexity entry, their cost, their entries in the files' rows), the files' rows of the blocks, the last column
R, Cc, Vv = [A.tocoo().row], [A.tocoo().col], [A.tocoo().data]; cvec = np.concatenate([np.zeros(nx), -np.concatenate(ycost), np.zeros(nbeam + (1 if m > 1 else 0))]); rhs_all = list(rhs); c0 = nx + ny
for k, Fr in bcols:
    n_ = len(Fr); idx = c0 + np.arange(n_); R.append(np.full(n_, brow[k])); Cc.append(idx); Vv.append(np.ones(n_)); cvec[idx] = -Fr[:, 0]
    for i in range(1, m): R.append(np.full(n_, nphi0 + i - 1)); Cc.append(idx); Vv.append(Fr[:, i] - Fr[:, 0])
    c0 += n_
rhs_all = rhs_all + [wn[k] for k, _ in bcols] + [0] * (m - 1)
for i in range(1, m):
    a_ = np.concatenate(yphi[i - 1]); R.append(np.full(ny, nphi0 + i - 1)); Cc.append(nx + np.arange(ny)); Vv.append(a_)
if m > 1: R.append(nphi0 + np.arange(m - 1)); Cc.append(np.full(m - 1, ncol - 1)); Vv.append(np.ones(m - 1)); cvec[ncol - 1] = 1.0
Afull = coo_matrix((np.concatenate(Vv), (np.concatenate(R), np.concatenate(Cc))), shape=(nrow, ncol)).tocsc(); Afull.sum_duplicates(); Afull.sort_indices(); bvec = np.array(rhs_all, dtype=np.float64)
target = Fraction(216 * sum(M * M * M for M in Ms), 7)
print('corner stage with a hull, depth %d, cube of side %d: %d files of beam numbers (%s); %d classes of corner windows sought; of the %d classes with a label I, %d arrangements stay that no other beats under every file; %d columns, %d rows (%d of them the files\'), %d entries; with the first file alone the kept windows\' largest values add up to %.6f; built in %.0f s' % (D, Ms[0], m, ', '.join(f.split('/')[-1] for f in files), len(wstab) - len(fixed), len(fixed), nbeam, ncol, nrow, m - 1, Afull.nnz, Tfix0, time.time() - t0), flush=True)
inf = hs.kHighsInf; h = hs._Highs(); h.setOptionValue('output_flag', True); h.setOptionValue('log_to_console', False); h.setOptionValue('log_file', outp + '.highs.log'); h.setOptionValue('solver', 'ipm'); h.setOptionValue('run_crossover', 'off')
lp = hs.HighsLp(); lp.num_col_ = ncol; lp.num_row_ = nrow; lp.col_cost_ = cvec; lp.col_lower_ = np.zeros(ncol); lp.col_upper_ = np.full(ncol, inf); rl = bvec.copy(); ru = bvec.copy(); ru[nphi0:] = inf; lp.row_lower_ = rl; lp.row_upper_ = ru
lp.a_matrix_.format_ = hs.MatrixFormat.kColwise; lp.a_matrix_.start_ = Afull.indptr.astype(np.int32); lp.a_matrix_.index_ = Afull.indices.astype(np.int32); lp.a_matrix_.value_ = Afull.data.astype(np.float64)
h.passModel(lp); h.run(); st = h.getModelStatus(); assert st == hs.HighsModelStatus.kOptimal, ('the solver did not end with an optimal status', st)
val = -h.getInfo().objective_function_value; pif = np.array(h.getSolution().row_dual); phi = pif[nphi0:]
print('solved: %s; the programme\'s value less a seventh of the cells: %.6f, that is %.6f centres (the constant, in floating point); the files\' rows\' duals (the weights of the files after the first): %s; %.0f s' % (str(st).split('.')[-1], val - float(target), (val - float(target)) / 216, ' '.join('%.6f' % v for v in phi), time.time() - t0), flush=True)
assert np.all(phi > -1e-7) and phi.sum() < 1 + 1e-7, 'the weights are not weights'
S30 = 1 << 30; th = [Fraction(max(0, int(round(float(v) * S30))), S30) for v in phi]; th = [Fraction(1) - sum(th)] + th
if th[0] < 0: j_ = max(range(1, m), key=lambda i: th[i]); th[j_] += th[0]; th[0] = Fraction(0)
assert all(t >= 0 for t in th) and sum(th) == 1
print('the weights, rounded: %s' % ' '.join('%.9f' % float(t) for t in th), flush=True)
numbers = {}
for k in fixed: numbers[k] = [[sum(th[i] * fnums[i][k][j][P] for i in range(m) if th[i]) for P in range(NP)] for j in range(4)]
S = 1 << 40
for k in sorted(wstab):
    if k in fixed: continue
    first, rowof, size = rowinfo[k]; numbers[k] = [[Fraction(int(round(float(pif[int(rowof[j * NP + P])]) / 216 * S)), S) for P in range(NP)] for j in range(4)]
pickle.dump({'D': D, 'Ms': Ms, 'numbers': numbers, 'weights': th, 'files': files}, open(outp, 'wb'))
print('saved %s; %.0f s' % (outp, time.time() - t0))
