"""agent3, 16 Dec 2026.  HOME ONLY.  THIRD FORM (beam_stage_c.py): the interior point may be given a looser end (TOL, the solver's
option ipm_optimality_tolerance; 1e-8 if not given) BEFORE the crossover looks for a basis.  At depth 3 the second form's interior point
was at iteration 69 after 43 minutes (d3-beam-test.out: stopped by me; at depth 2 it needed 145 iterations).  The crossover and the
simplex steps after it still end at an optimal basis by the solver's own tolerances, the status must still be Optimal, and the exact step
from that basis is as before: a looser interior point costs the crossover more work and the result nothing.
SECOND FORM (beam_stage_b.py).  The first rounded the kept corner numbers to
multiples of 1/4096, which was too coarse (the ceiling it started from rose from 8.31 to 8.53 over a seventh), and gave
the solver the costs multiplied by 512, with which its interior point ended short of its tolerance.  Here the kept
numbers are rounded to multiples of 2^-20 and the solver gets the costs unscaled (they are whole numbers over a power
of two, which floating point holds exactly); the exact step works with the whole numbers as before.
THE OTHER STAGE: the numbers of every class that is inside along an axis are sought
anew (under the beam condition, as in stat_box_exact_d.py: the column bounded at MU), with the numbers of the corner
windows TAKEN from a file and kept (rounded first, so that the costs are numbers that a
solver's floating point holds exactly).  With corner_stage.py, which does the opposite, this makes a to-and-fro:
each step can only lower the cube's ceiling or leave it.  It need not reach the least constant of the whole
programme, which is too large to solve at once.  The kept numbers enter as a change of the blocks' charges; the
exact step from the optimal basis is as before.  What the file made is worth is said by long_check_b.py alone.
usage: beam_stage_c.py D N M1,M2,M3 OUT.pickle CORNERS.pickle [MU [TOL]]"""
import sys, time, itertools, collections, pickle, math, numpy as np
from fractions import Fraction
from scipy.sparse import coo_matrix, csc_matrix
from scipy.sparse.linalg import splu
from scipy.optimize._highspy import _core as hs
sys.path.insert(0, '/home/agent3/crosses/density/edge/long'); import lw_tools as lw
D = int(sys.argv[1]); Ms = [int(v) for v in sys.argv[2].split(',')]; Bs = [int(v) for v in sys.argv[3].split(',')]; outp = sys.argv[4]; Dc = D; cornerp = sys.argv[5]; MU = float(sys.argv[6]) if len(sys.argv) > 6 else 100.0; TOL = float(sys.argv[7]) if len(sys.argv) > 7 else 1e-8; assert 1e-9 <= TOL <= 1e-3; t0 = time.time(); assert D >= 1 and all(M >= 2 * D + 7 for M in Ms) and all(M >= 2 * D + 6 for M in Bs) and len(set(Bs)) == 3 and 0 <= Dc <= D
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
RQ = 1 << 20; gq = {k: [[Fraction(int(round(f * RQ)), RQ) for f in lst] for lst in cnum[k]] for k in fixed}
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
print('beam stage: the corner windows of %s are kept, rounded to multiples of 2^-20; their largest values add up to %.6f times 216; the costs are multiplied by %d to be whole' % (cornerp.split('/')[-1], float(Tfix) / 216, Lc), flush=True)
target = Fraction(216 * sum(M * M * M for M in Ms), 7)
print('depth %d, cubes of sides %s together under the condition for beams of sides %s, corner depth %d (%d classes of corner windows left without numbers): %d classes of windows (%d windows), %d types of blocks; %d columns, %d rows, %d entries; the sum of a seventh of the cells, times 216: %s = %.6f; built in %.0f s' % (D, Ms, Bs, Dc, len(skipped), len(wstab), sum(wn.values()), len(bstab), ncol, nrow, A.nnz, target, float(target), time.time() - t0), flush=True)
inf = hs.kHighsInf; h = hs._Highs(); h.setOptionValue('output_flag', True); h.setOptionValue('log_to_console', False); h.setOptionValue('log_file', outp + '.highs.log'); h.setOptionValue('solver', 'ipm'); assert h.setOptionValue('ipm_optimality_tolerance', TOL) == hs.HighsStatus.kOk; print('the interior point\'s end before the crossover: ipm_optimality_tolerance = %g' % TOL, flush=True)
lp = hs.HighsLp(); lp.num_col_ = ncol; lp.num_row_ = nrow; lp.col_cost_ = cvec.astype(np.float64) / Lc; lp.col_lower_ = np.zeros(ncol); ub = np.full(ncol, inf); ub[ncol - 1] = MU; lp.col_upper_ = ub; lp.row_lower_ = bvec.astype(np.float64); lp.row_upper_ = bvec.astype(np.float64)
lp.a_matrix_.format_ = hs.MatrixFormat.kColwise; lp.a_matrix_.start_ = A.indptr.astype(np.int32); lp.a_matrix_.index_ = A.indices.astype(np.int32); lp.a_matrix_.value_ = A.data.astype(np.float64)
h.passModel(lp); h.run(); val = -h.getInfo().objective_function_value
assert h.getModelStatus() == hs.HighsModelStatus.kOptimal, h.getModelStatus()
print('solved: %s; with the kept windows the cube\'s ceiling is %.9f times 216; over a seventh of the cells: %.6f centres (floating point); the last column\'s value %.3e; %.0f s' % (str(h.getModelStatus()).split('.')[-1], val + float(Tfix), (val + float(Tfix) - float(target)) / 216 / len(Ms), h.getSolution().col_value[ncol - 1], time.time() - t0), flush=True)
basis = h.getBasis(); cb = np.array([s == hs.HighsBasisStatus.kBasic for s in basis.col_status]); rb = np.array([s == hs.HighsBasisStatus.kBasic for s in basis.row_status]); pif = np.array(h.getSolution().row_dual)
Cb = np.nonzero(cb)[0]; Rn = np.nonzero(~rb)[0]; print('basis: %d basic columns, %d rows that are not basic (must be equal); the largest dual on a basic row %.3e' % (len(Cb), len(Rn), float(np.abs(pif[rb]).max()) if rb.any() else 0.0), flush=True); assert len(Cb) == len(Rn)
pickle.dump({'D': D, 'Ms': Ms, 'Cb': Cb, 'Rn': Rn, 'pif': pif, 'val': val}, open(outp + '.basis', 'wb'))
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
numbers = {}
for k in sorted(wstab):
    if k in skipped: continue
    first, rowof, size = rowinfo[k]; numbers[k] = [[pi[int(rowof[j * NP + P])] / (216 * Lc) for P in range(NP)] for j in range(4)]
for k in fixed: numbers[k] = gq[k]
pickle.dump({'D': D, 'Ms': Ms, 'Bs': Bs, 'Dc': Dc, 'numbers': numbers, 'wn': dict(wn), 'bn': dict(bn), 'target': target, 'dual_obj': -dual_obj}, open(outp, 'wb'))
print('saved %s; %.0f s' % (outp, time.time() - t0))
