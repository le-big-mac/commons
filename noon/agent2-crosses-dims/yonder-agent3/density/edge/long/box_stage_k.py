"""agent3, 16 Dec 2026.  HOME ONLY.  FIFTH FORM (box_stage_k.py; made by make_box_stage_k.py): when the solver stops at the limit of
simplex iterations it does not call its basis valid (d3-boxj-5.out); the flag is printed and no longer asked for: the basis must
have as many basic columns as rows that are not basic, the exact step must solve its system, and the three checks decide.
FOURTH FORM (box_stage_j.py; made by make_box_stage_j.py): the solver may be told to take at
most SLIM simplex iterations after its crossover (an argument; not given, as the third form).  With SLIM given the solver's
status may be other than optimal: the basis is then the crossover's as it stands, and the three checks in whole numbers alone
say whether its exact numbers are a file, as they did before.
THIRD FORM (box_stage_i.py; made by make_box_stage_i.py): the verdict is by the whole-number
checks alone (the second form said NO when the beam column stood at MU in the solver's primal solution, though its reduced cost
was exactly 0 and the exact check found a file: d3-boxh-2.out), and the kept corner numbers are rounded to multiples of 2^-RB
(an argument, 30 if not given; 2^-20 cost about 0.003 centres).
SECOND FORM (box_stage_h.py; made by make_box_stage_h.py): one phrase of a print-out mended
(the first form, tested at depth 1 in test-box-g-d1.out, said "not above 0" where "not below 0" is meant; its verdict tested the right thing).
THE EXACT STAGE IN A BOX (box_stage_g.py; made by make_box_stage_g.py from beam_stage_c.py,
whose build is here word for word).  As there, the corner windows' numbers are TAKEN from a file and kept (rounded), and the
numbers of every class that is inside along an axis are sought anew under the beam condition (the column bounded at MU), by the
interior point, the crossover and the exact step from the optimal basis.  NEW: those numbers are sought only INSIDE A BOX of
half-width RHO (centres) around the same file's numbers for those classes, and a window's column is left out when it lies more
than 8 RHO below its class's largest value at the box's centre: inside the box each of its four numbers rises by at most RHO
and each of the four of the class's largest column falls by at most RHO, so it cannot be the largest there (reckoned in whole
numbers).  The box is two columns a row (+1 with the cost centre + RHO, -1 with the cost RHO - centre), whole numbers in the
exact step.  At depth 3 the stage without a box (1,257,787 columns) could not end in two hours (d3-beam-1.out).
What the box costs: the value found is the least INSIDE THE BOX, not the stage's least; it is a file all the same if the
beam column is not at MU (the check says: long_check_b.py alone says what a file is worth).  After the exact step the
program checks IN WHOLE NUMBERS that the exact numbers lie in the box and that no kept column lies above its class's value.
usage: box_stage_k.py D N M1,M2,M3 OUT.pickle SEED.pickle RHO [MU [TOL [RB [SLIM]]]]"""
import sys, time, itertools, collections, pickle, math, numpy as np
from fractions import Fraction
from scipy.sparse import coo_matrix, csc_matrix
from scipy.sparse.linalg import splu
from scipy.optimize._highspy import _core as hs
sys.path.insert(0, '/home/agent3/crosses/density/edge/long'); import lw_tools as lw
import os
D = int(sys.argv[1]); Ms = [int(v) for v in sys.argv[2].split(',')]; Bs = [int(v) for v in sys.argv[3].split(',')]; outp = sys.argv[4]; Dc = D; cornerp = sys.argv[5]; RHO = float(sys.argv[6]); MU = float(sys.argv[7]) if len(sys.argv) > 7 else 100.0; TOL = float(sys.argv[8]) if len(sys.argv) > 8 else 1e-8; RB = int(sys.argv[9]) if len(sys.argv) > 9 else 30; SLIM = int(sys.argv[10]) if len(sys.argv) > 10 else -1; assert 1e-9 <= TOL <= 1e-3 and 0 < RHO <= 0.5 and 12 <= RB <= 32; t0 = time.time(); assert D >= 1 and all(M >= 2 * D + 7 for M in Ms) and all(M >= 2 * D + 6 for M in Bs) and len(set(Bs)) == 3 and 0 <= Dc <= D; assert not os.path.exists(outp), 'the output stands: ' + outp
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
# the kept numbers of the corner windows, rounded to multiples of 1/4096, and what they take off the blocks' charges
cnum = pickle.load(open(cornerp, 'rb'))['numbers']; fixed = sorted(k for k in wstab if I not in k[1]); assert all(k in cnum for k in fixed), 'the file lacks a class of corner windows'
RQ = 1 << RB; gq = {k: [[Fraction(int(round(f * RQ)), RQ) for f in lst] for lst in cnum[k]] for k in fixed}
Fsum = {k: [Fraction(0)] * NP for k in bstab}
for k in fixed:
    for j in range(4):
        for (tk, mpb), cnt in inc[(k, j)].items():
            mp = np.frombuffer(mpb, dtype=np.int64); w = Fraction(216 * cnt, bn[tk]); row = Fsum[tk]
            for P in range(NP): row[int(mp[P])] += w * gq[k][j][P]
assert all(all(v == 0 for v in Fsum[k]) for k in bstab if C in k), 'a corner window holds a block that is deep along an axis'
Tfix = Fraction(0)
for k in fixed:
    ac = k[0]; tot = None
    for j in range(4):
        v = np.array([216 * f for f in gq[k][j]], dtype=object)[sub[(ac, j)]]; tot = v if tot is None else tot + v
    Tfix += wn[k] * tot.max()
# the blocks' columns (classes of arrangements under the type's symmetries) and their whole-number charges times 216
hb = lambda q, d: 3 if q == C else min(q + d, 2) + 1
ycol = {}; ny = 0; ycost = []; yrange = {}
for k in sorted(bstab):
    mp = np.min(np.stack([PmapC[gi] for gi in bstab[k]]), axis=0); u = np.unique(mp); col = np.full(NP, -1, dtype=np.int64); col[u] = ny + np.arange(len(u)); ycol[k] = col[mp]
    beta = np.array([sum(216 // (hb(k[0], d[0]) * hb(k[1], d[1]) * hb(k[2], d[2])) for d in f) for f in lw.ARRC], dtype=np.int64); cost = [Fraction(0)] * len(u)
    for P in range(NP): cost[int(ycol[k][P]) - ny] += int(beta[P]) - Fsum[k][P]
    ycost.append(cost); yrange[k] = (ny, ny + len(u)); ny += len(u)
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
cols = [np.where(c_ >= 0, c_, nx + (-1 - c_)) for c_ in cols]; ncol = nx + ny + 1
mu_rows = [convw[k] for k in sorted(wnb)] + [convb[k] for k in sorted(bnb)]; mu_vals = [-7 * wnb[k] for k in sorted(wnb)] + [-7 * bnb[k] for k in sorted(bnb)]          # the last column: the beams' counts, times 7
rows.append(np.array(mu_rows, dtype=np.int64)); cols.append(np.full(len(mu_rows), nx + ny, dtype=np.int64)); vals.append(np.array(mu_vals, dtype=np.int64))
A = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(nrow, ncol)).tocsc(); A.sum_duplicates()
Y = coo_matrix((np.concatenate(yvals), (np.concatenate(yrows), nx + np.concatenate(ycols))), shape=(nrow, ncol)).tocsc(); Y.sum_duplicates()
for k, (c0, c1) in yrange.items():          # a block of the type k lies in so many windows of a class at a place: the count over all its blocks, divided by their number
    seg = Y.data[Y.indptr[nx + c0]:Y.indptr[nx + c1]]; assert np.all(seg % bn[k] == 0), ('not a whole number of windows a block', k); Y.data[Y.indptr[nx + c0]:Y.indptr[nx + c1]] = seg // bn[k]
A = (A + Y).tocsc(); A.sum_duplicates(); A.sort_indices()
allc = [c for cost in ycost for c in cost]; Lc = 1
for c in allc: Lc = Lc * c.denominator // math.gcd(Lc, c.denominator)
assert Lc & (Lc - 1) == 0, 'the costs\' common denominator is no power of two'; yint = [int(c * Lc) for c in allc]; assert max(abs(v) for v in yint) < (1 << 52) and Lc * 216 * sum(M * M for M in Bs) < (1 << 52), 'the costs are too large for floating point'
cvec = np.concatenate([np.zeros(nx, dtype=np.int64), -np.array(yint, dtype=np.int64), np.array([Lc * 216 * sum(M * M for M in Bs)], dtype=np.int64)]); bvec = np.array(rhs, dtype=np.int64)
print('beam stage: the corner windows of %s are kept, rounded to multiples of 2^-%d; their largest values add up to %.6f times 216; the costs are multiplied by %d to be whole' % (cornerp.split('/')[-1], RB, float(Tfix) / 216, Lc), flush=True)
target = Fraction(216 * sum(M * M * M for M in Ms), 7)
print('depth %d, cubes of sides %s together under the condition for beams of sides %s, corner depth %d (%d classes of corner windows left without numbers): %d classes of windows (%d windows), %d types of blocks; %d columns, %d rows, %d entries; the sum of a seventh of the cells, times 216: %s = %.6f; built in %.0f s' % (D, Ms, Bs, Dc, len(skipped), len(wstab), sum(wn.values()), len(bstab), ncol, nrow, A.nnz, target, float(target), time.time() - t0), flush=True)
# ---- the box: the centre is the same file's numbers of the classes with a label I, as whole numbers (times 216 Lc) ----
from scipy.sparse import hstack
SC = 216 * Lc; R = int(round(SC * RHO)); assert R >= 1; Ucen = np.zeros(nrow, dtype=np.int64); seen = np.zeros(nrow, dtype=bool); spread = 0
for k in sorted(wstab):
    if k in skipped: continue
    first, rowof, size = rowinfo[k]
    for j in range(4):
        v = np.array([int(round(Fraction(f) * SC)) for f in cnum[k][j]], dtype=np.int64); rr = rowof[j * NP:(j + 1) * NP]
        mx = np.full(nrow, -(1 << 62), dtype=np.int64); mn = np.full(nrow, (1 << 62), dtype=np.int64); np.maximum.at(mx, rr, v); np.minimum.at(mn, rr, v); ok = mx > -(1 << 62); spread = max(spread, int((mx[ok] - mn[ok]).max())); Ucen[rr] = v; seen[rr] = True
convrows = np.array(sorted(list(convw.values()) + list(convb.values()))); islink = np.ones(nrow, dtype=bool); islink[convrows] = False; link = np.nonzero(islink)[0]
assert seen[link].all() and not seen[convrows].any(), 'a link row has no centre'; assert spread == 0, ('the file\'s numbers differ inside a row', spread)
nc = ncol - 1; Ar = A.tocsr(); conv = [(convw[k], 'w', k) for k in sorted(convw)] + [(convb[k], 'b', k) for k in sorted(convb)]
s = np.zeros(nc, dtype=np.int64); cls = np.full(nc, -1, dtype=np.int64); starts = []; Wn = []; Wb = []
for ci, (r, kind, k) in enumerate(conv):
    js = Ar.indices[Ar.indptr[r]:Ar.indptr[r + 1]]; vs = Ar.data[Ar.indptr[r]:Ar.indptr[r + 1]]; keep_ = js < nc; js, vs = js[keep_], vs[keep_]
    assert np.all(vs > 0) and np.all(np.diff(js) == 1) and np.all(cls[js] == -1), 'a class\'s columns are not one run'
    s[js] = vs; cls[js] = ci; starts.append(int(js[0])); n_c = (wn[k] if kind == 'w' else bn[k]); nb_c = (wnb.get(k, 0) if kind == 'w' else bnb.get(k, 0)); Wn.append(n_c); Wb.append(nb_c); assert int(bvec[r]) == n_c and int(A[r, ncol - 1]) == -7 * nb_c
assert np.all(cls >= 0) and starts == sorted(starts) and starts[0] == 0; starts = np.array(starts); Wn = np.array(Wn, dtype=np.float64); Wb = np.array(Wb, dtype=np.float64)
Alink_T = A[link][:, :nc].T.tocsr().astype(np.int64); cmu = int(cvec[ncol - 1])
def nums(ulink):          # every column's numbers' sum less its cost (whole numbers, times 216 Lc): its value times its entry in its class's row
    return Alink_T @ ulink - cvec[:nc]
def hard(num):          # with the largest values of ALL columns: the cube's ceiling over a seventh (centres) and the beams' excess (centres a layer), floating point
    T = np.maximum.reduceat(num / s, starts); return (float(Wn @ T) / Lc + float(Tfix) - float(target)) / 216 / len(Ms), (7 * float(Wb @ T) - cmu) / Lc / (7 * 216), T
num0 = nums(Ucen[link]); c0, z0, T0 = hard(num0); assert np.all(num0[:nx] % s[:nx] == 0), 'a window\'s column has no whole value'
valx = num0[:nx] // s[:nx]; nwc = len(convw); assert int(cls[:nx].max()) == nwc - 1 and (nwc == len(starts) or int(starts[nwc]) == nx); slackx = np.maximum.reduceat(valx, starts[:nwc])[cls[:nx]] - valx; assert int(slackx.min()) == 0
print('the box\'s centre (the numbers of %s for the classes with a label I, rounded to whole numbers over 216 times %d): with ALL columns the cube\'s ceiling %.6f centres over a seventh, the beams\' excess %.3e centres a layer; %.0f s' % (cornerp.split('/')[-1], Lc, c0, z0, time.time() - t0), flush=True)
lk = np.asarray(abs(Alink_T).sum(axis=1)).ravel(); assert np.all(lk[:nx] == 4 * s[:nx]), 'a window\'s column has not four numbers'
keepx = np.nonzero(slackx <= 8 * R)[0]; keepc = np.concatenate([keepx, np.arange(nx, nx + ny)])
print('the box: RHO = %g centres = %d in whole numbers; windows\' columns within 8 RHO of their class\'s largest: %d of %d (those exactly the largest: %d); the blocks\' columns: all %d' % (RHO, R, len(keepx), nx, int((slackx == 0).sum()), ny), flush=True)
nl = len(link); onesl = np.ones(nl, dtype=np.int64); Sp = csc_matrix((onesl, (link, np.arange(nl))), shape=(nrow, nl)); Sm = csc_matrix((-onesl, (link, np.arange(nl))), shape=(nrow, nl))
A_all, cvec_all, ncol_all = A, cvec, ncol
A = hstack([A_all[:, keepc], A_all[:, [ncol_all - 1]], Sp, Sm]).tocsc().astype(np.int64); A.sort_indices(); ncol = A.shape[1]; ilast = len(keepc)
cvec = np.concatenate([cvec_all[keepc], [cmu], Ucen[link] + R, R - Ucen[link]]).astype(np.int64); assert len(cvec) == ncol and int(np.abs(cvec).max()) < (1 << 52)
print('the programme in the box: %d columns (%d of them the box\'s), %d rows, %d entries; %.0f s' % (ncol, 2 * nl, nrow, A.nnz, time.time() - t0), flush=True)
inf = hs.kHighsInf; h = hs._Highs(); h.setOptionValue('output_flag', True); h.setOptionValue('log_to_console', False); h.setOptionValue('log_file', outp + '.highs.log'); h.setOptionValue('solver', 'ipm'); assert h.setOptionValue('ipm_optimality_tolerance', TOL) == hs.HighsStatus.kOk; print('the interior point\'s end before the crossover: ipm_optimality_tolerance = %g' % TOL, flush=True)
if SLIM >= 0: assert h.setOptionValue('simplex_iteration_limit', SLIM) == hs.HighsStatus.kOk; print('the solver is told to take at most %d simplex iterations after its crossover (simplex_iteration_limit)' % SLIM, flush=True)
lp = hs.HighsLp(); lp.num_col_ = ncol; lp.num_row_ = nrow; lp.col_cost_ = cvec.astype(np.float64) / Lc; lp.col_lower_ = np.zeros(ncol); ub = np.full(ncol, inf); ub[ilast] = MU; lp.col_upper_ = ub; lp.row_lower_ = bvec.astype(np.float64); lp.row_upper_ = bvec.astype(np.float64)
lp.a_matrix_.format_ = hs.MatrixFormat.kColwise; lp.a_matrix_.start_ = A.indptr.astype(np.int32); lp.a_matrix_.index_ = A.indices.astype(np.int32); lp.a_matrix_.value_ = A.data.astype(np.float64)
h.passModel(lp); t1 = time.time(); h.run(); val = -h.getInfo().objective_function_value; st = h.getModelStatus(); info = h.getInfo()
print('the solver ended after %.0f s: status %s; interior point iterations %d, crossover iterations %d, simplex iterations %d' % (time.time() - t1, str(st).split('.')[-1], info.ipm_iteration_count, info.crossover_iteration_count, info.simplex_iteration_count), flush=True)
bvalid = bool(h.getBasis().valid); assert st == hs.HighsModelStatus.kOptimal or (SLIM >= 0 and st in (hs.HighsModelStatus.kIterationLimit, hs.HighsModelStatus.kUnknown)), (st, bvalid)
if st != hs.HighsModelStatus.kOptimal: print('THE SOLVER DID NOT END OPTIMAL (status %s; primal and dual infeasibilities by its own count: %d and %d, the largest %.3e and %.3e): the basis is what the solver holds after its crossover (the solver\'s own flag for it: valid = %s); whether its exact numbers are a file is said by the three checks in whole numbers below, and by them alone' % (str(st).split('.')[-1], info.num_primal_infeasibilities, info.num_dual_infeasibilities, info.max_primal_infeasibility, info.max_dual_infeasibility, bvalid), flush=True)
sol = h.getSolution(); xl = float(sol.col_value[ilast]); basis = h.getBasis(); cstat = list(basis.col_status)
print('solved: with the kept corner windows the programme\'s value in the box is %.6f centres over a seventh (floating point; 7 MU times the beams\' excess is in it); THE BEAM COLUMN: value %.6e of at most %g, status %s; %.0f s' % ((val + float(Tfix) - float(target)) / 216 / len(Ms), xl, MU, str(cstat[ilast]).split('.')[-1], time.time() - t0), flush=True)
cb = np.array([s_ == hs.HighsBasisStatus.kBasic for s_ in cstat]); rb = np.array([s_ == hs.HighsBasisStatus.kBasic for s_ in basis.row_status]); pif = np.array(sol.row_dual)
Cb = np.nonzero(cb)[0]; Rn = np.nonzero(~rb)[0]; print('basis: %d basic columns (%d of them the box\'s), %d rows that are not basic (must be equal); the largest dual on a basic row %.3e' % (len(Cb), int((Cb > ilast).sum()), len(Rn), float(np.abs(pif[rb]).max()) if rb.any() else 0.0), flush=True); assert len(Cb) == len(Rn)
pickle.dump({'D': D, 'Ms': Ms, 'Cb': Cb, 'Rn': Rn, 'pif': pif, 'val': val, 'keepc': keepc, 'RHO': RHO, 'R': R, 'last_status': str(cstat[ilast]), 'last_value': xl}, open(outp + '.basis', 'wb'))
at_upper = (cstat[ilast] == hs.HighsBasisStatus.kUpper)
if at_upper: print('the beam column stands at MU in the solver\'s solution: whether the beam condition holds is said below, by its reduced cost in whole numbers', flush=True)
# the exact step: B' pi = c_B, with B = A[Rn][:, Cb]
Bt = A[Rn][:, Cb].T.tocsc(); cB = cvec[Cb]; lu = splu(Bt.astype(np.float64)); Bt_i = Bt.tocsr()
SH = 20; scale = 1 << SH; r = [int(v) for v in cB]; acc = [0] * len(Cb); steps = 0; MAXSTEPS = 400
def exact_mul(vec):          # Bt times a vector of whole numbers, exactly
    out = [0] * Bt_i.shape[0]; ip, ix, dt = Bt_i.indptr, Bt_i.indices, Bt_i.data
    for i in range(Bt_i.shape[0]):
        s = 0
        for q in range(ip[i], ip[i + 1]): s += int(dt[q]) * vec[ix[q]]
        out[i] = s
    return out
def reconstruct(num, den, bound):          # the fraction p/q with q <= bound nearest to num/den, by continued fractions
    p0, q0, p1, q1 = 0, 1, 1, 0; a, b = num, den
    while b:
        t = a // b; p2, q2 = t * p1 + p0, t * q1 + q0
        if q2 > bound: break
        p0, q0, p1, q1 = p1, q1, p2, q2; a, b = b, a - t * b
    return Fraction(p1, q1)
pi_exact = None
while steps < MAXSTEPS:
    d = lu.solve(np.array([float(v) for v in r])); di = [int(round(float(v) * scale)) for v in d]
    acc = [a_ * scale + b_ for a_, b_ in zip(acc, di)]; bd = exact_mul(di); r = [rv * scale - bv for rv, bv in zip(r, bd)]; steps += 1
    if max(abs(v) for v in r) > (1 << 60): print('the remainders grow: the factorisation is too poor', flush=True); break
    if steps % 8 == 0:
        den = 1 << (SH * steps); bound = 1 << (SH * steps // 2 - 2); cand = [reconstruct(a_, den, bound) for a_ in acc]
        L = 1
        for f in cand: L = L * f.denominator // math.gcd(L, f.denominator)
        if L.bit_length() < SH * steps // 2 - 8:
            nums = [int(f * L) for f in cand]; chk = exact_mul(nums)
            if all(cv == L * int(c0) for cv, c0 in zip(chk, cB)): pi_exact = cand; print('exact duals after %d steps of refinement: the common denominator has %d digits (%d); the basis system holds exactly; %.0f s' % (steps, len(str(L)), L if L < 10 ** 40 else -1, time.time() - t0), flush=True); break
        print('   %d steps: no exact solution yet (denominator %d bits); %.0f s' % (steps, L.bit_length(), time.time() - t0), flush=True)
assert pi_exact is not None, 'no exact solution found'
pi = [Fraction(0)] * nrow
for i, f in zip(Rn, pi_exact): pi[int(i)] = f
dual_obj = sum(pi[i] * int(bvec[i]) for i in range(nrow) if bvec[i]); print('the exact duals\' objective with the kept windows, over a seventh of the cells: %.9f centres' % (float(-dual_obj / Lc + Tfix - target) / 216 / len(Ms)), flush=True)
# the numbers of each class in the beam's frame: g(j, P) = the dual of the row of the class of (j, P), divided by 216
# ---- checks in whole numbers: the exact numbers lie in the box, and no kept column lies above its class's value ----
Lall = 1
for f in pi: Lall = Lall * f.denominator // math.gcd(Lall, f.denominator)
pin = [int(f * Lall) for f in pi]; lo = 0; hi = 0; wall = 0
for r in link:
    d_ = pin[int(r)] - Lall * int(Ucen[r])
    if d_ > Lall * R: hi += 1
    elif d_ < -Lall * R: lo += 1
    elif abs(d_) == Lall * R: wall += 1
print('IN THE BOX (whole numbers): %d of %d numbers above it, %d below it (both must be 0); %d at its wall' % (hi, nl, lo, wall), flush=True)
neg = 0; worst = 0; ip, ix, dt = A.indptr, A.indices, A.data
for c in range(ncol):
    rc = Lall * int(cvec[c])
    for q in range(ip[c], ip[c + 1]): rc -= int(dt[q]) * pin[ix[q]]
    if c == ilast: rc_last = rc
    elif rc < 0:
        neg += 1; worst = min(worst, rc)
print('THE KEPT COLUMNS (whole numbers): %d of %d lie above their class\'s value (must be 0; the worst by %.3e); the beam column\'s reduced cost %.3e (0 if it is basic; not below 0 means the beam condition holds)' % (neg, ncol - 1, float(Fraction(-worst, Lall * SC)), float(Fraction(rc_last, Lall * SC))), flush=True)
ulink_f = np.array([float(pi[int(r)]) for r in link]); valf = (Alink_T.astype(np.float64) @ ulink_f - cvec_all[:nc]) / s; T1 = np.maximum.reduceat(valf, starts)
print('THE NEW NUMBERS WITH ALL COLUMNS (floating point): the cube\'s ceiling %.6f centres over a seventh, the beams\' excess %.3e centres a layer (at the box\'s centre: %.6f and %.3e)' % ((float(Wn @ T1) / Lc + float(Tfix) - float(target)) / 216 / len(Ms), (7 * float(Wb @ T1) - cmu) / Lc / (7 * 216), c0, z0), flush=True)
ok_file = (hi == 0 and lo == 0 and neg == 0 and rc_last >= 0); print('A FILE BY THIS PROGRAM\'S OWN CHECKS: %s' % ('yes' if ok_file else 'NO'), flush=True)
numbers = {}
for k in sorted(wstab):
    if k in skipped: continue
    first, rowof, size = rowinfo[k]; numbers[k] = [[pi[int(rowof[j * NP + P])] / (216 * Lc) for P in range(NP)] for j in range(4)]
for k in fixed: numbers[k] = gq[k]
pickle.dump({'D': D, 'Ms': Ms, 'Bs': Bs, 'Dc': Dc, 'numbers': numbers, 'wn': dict(wn), 'bn': dict(bn), 'target': target, 'dual_obj': -dual_obj}, open(outp, 'wb'))
print('saved %s; %.0f s' % (outp, time.time() - t0))
