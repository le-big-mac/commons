"""agent3, 15 Dec 2026.  HOME ONLY.  The beam programme with long windows whose numbers repeat (classes by labels
under the cube's 48 symmetries, as stat_beam_lp_c.py), solved for the SUM over several sides M at once and then
made EXACT: the solver's optimal basis is taken, the basis system for the duals is solved in whole numbers
(a floating-point factorisation and refinement with exact remainders, then fractions, then an exact test of the
system), and the duals of the link rows are written out as the numbers of the classes in the beam's frame.
Nothing here is the check: the file that a later program makes from these numbers is checked by a program that
knows nothing of this one.
The link rows of a class of windows are SUMMED over the class's own symmetries (one row for every class of (place
of a block in the window, arrangement of the block)): that is what "the class's numbers are the same under its
symmetries" is on the side of the shares.  It matters where a class's symmetry is no symmetry of the beam (the swap
of an axis across the beam along which the window is inside with the beam's own axis): there the rows are not the
same row, and stat_beam_lp_c.py, which kept them apart and made the shares symmetric, solved another programme.
Whole-number coefficients (a class's link rows are multiplied by the number of its windows, the charges by 216).
usage: stat_beam_exact.py D M1,M2,M3 OUT.pickle"""
import sys, time, itertools, collections, pickle, math, numpy as np
from fractions import Fraction
from scipy.sparse import coo_matrix, csc_matrix
from scipy.sparse.linalg import splu
from scipy.optimize._highspy import _core as hs
sys.path.insert(0, '/home/agent3/crosses/density/edge/long'); import lw_tools as lw
D = int(sys.argv[1]); Ms = [int(v) for v in sys.argv[2].split(',')]; outp = sys.argv[3]; t0 = time.time(); assert D >= 1 and all(M >= 2 * D + 6 for M in Ms) and len(set(Ms)) == len(Ms)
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
def glab(gi, lab, inner):
    p, s = G[gi]; out = tuple(lab[p[i]] for i in range(3))
    if out[2] != inner or any(s[i] == -1 and out[i] != inner for i in range(3)): return None
    return out
def canon_w(a, lab):
    best = None
    for gi in range(NG):
        l2 = glab(gi, lab, I)
        if l2 is not None:
            k = (img_axis[(gi, a)], l2)
            if best is None or k < best[0]: best = (k, gi)
    return best
def canon_b(lab):
    best = None
    for gi in range(NG):
        l2 = glab(gi, lab, C)
        if l2 is not None and (best is None or l2 < best[0]): best = (l2, gi)
    return best
wstab = {}; bstab = {}; wn = collections.Counter(); bn = collections.Counter(); inc = collections.defaultdict(collections.Counter)
for M in Ms:
    def near_w(a, w):
        s = [1, 1, 1]; lab = [None, None, I]
        for i in range(2):
            e = ext(a)[i]
            if w[i] <= D: lab[i] = w[i]
            elif M - e - w[i] <= D: lab[i] = M - e - w[i]; s[i] = -1
            else: lab[i] = I
        return gidx[((0, 1, 2), tuple(s))], tuple(lab)
    def near_b(c):
        s = [1, 1, 1]; lab = [None, None, C]
        for i in range(2):
            if c[i] <= D + 1: lab[i] = c[i]
            elif M - 3 - c[i] <= D + 1: lab[i] = M - 3 - c[i]; s[i] = -1
            else: lab[i] = C
        return gidx[((0, 1, 2), tuple(s))], tuple(lab)
    bof = {}
    for c in itertools.product(range(M - 2), repeat=2):
        m, lab = near_b(c); k, g = canon_b(lab); bof[c] = (k, m, g); bn[k] += 1
        if k not in bstab: bstab[k] = [gi for gi in range(NG) if glab(gi, k, C) == k]
    for a in range(3):
        for w in itertools.product(*[range(M - e + 1) for e in ext(a)[:2]]):
            m, lab = near_w(a, w); k, g = canon_w(a, lab); wn[k] += 1; ac = k[0]
            if k not in wstab: wstab[k] = [gi for gi in range(NG) if glab(gi, k[1], I) == k[1] and img_axis[(gi, ac)] == ac]
            Pwinv = np.argsort(PmapC[g][PmapC[m]])
            for off in offs[a]:
                c = (w[0] + off[0], w[1] + off[1]); tk, mc, gc = bof[c]; j2 = offs[ac].index(goff(g, a, goff(m, a, off)))
                inc[(k, j2)][(tk, (PmapC[gc][PmapC[mc]])[Pwinv].tobytes())] += 1
# the blocks' columns (classes of arrangements under the type's symmetries) and their whole-number charges times 216
hb = lambda q, d: 3 if q == C else min(q + d, 2) + 1
ycol = {}; ny = 0; ycost = []
for k in sorted(bstab):
    mp = np.min(np.stack([PmapC[gi] for gi in bstab[k]]), axis=0); u = np.unique(mp); col = np.full(NP, -1, dtype=np.int64); col[u] = ny + np.arange(len(u)); ycol[k] = col[mp]
    beta = np.array([sum(216 // (hb(k[0], d[0]) * hb(k[1], d[1]) * hb(k[2], d[2])) for d in f) for f in lw.ARRC], dtype=np.int64); cost = np.zeros(len(u), dtype=np.int64); np.add.at(cost, ycol[k] - ny, bn[k] * beta); ycost.append(cost); ny += len(u)
# rows and the windows' columns
rows, cols, vals, rhs = [], [], [], []; nrow = 0; nx = 0; rowinfo = {}          # class -> (first link row, the row of each (j, P), the size of that row's class)
for k in sorted(wstab):
    stab, n, ac = wstab[k], wn[k], k[0]
    mf = np.min(np.stack([FmapA[(gi, ac)] for gi in stab]), axis=0); u = np.unique(mf); col = np.full(NF, -1, dtype=np.int64); col[u] = nx + np.arange(len(u)); xcol = col[mf]; nx += len(u)
    rows.append(np.full(NF, nrow, dtype=np.int64)); cols.append(xcol); vals.append(np.ones(NF, dtype=np.int64)); rhs.append(1); nrow += 1
    img = []                                   # how each of the class's symmetries moves (j, P), written as 930 j + P
    for gi in stab:
        t = np.empty(4 * NP, dtype=np.int64)
        for j in range(4):
            j2 = offs[ac].index(goff(gi, ac, offs[ac][j])); t[j * NP:(j + 1) * NP] = j2 * NP + PmapC[gi]
        img.append(t)
    rep = np.min(np.stack(img), axis=0); ur, inv, cnts = np.unique(rep, return_inverse=True, return_counts=True); rowof = nrow + inv; rowinfo[k] = (nrow, rowof.copy(), cnts[inv].copy())
    for j in range(4):
        rows.append(rowof[j * NP + sub[(ac, j)]]); cols.append(xcol); vals.append(np.full(NF, n, dtype=np.int64))          # every arrangement F, in the row of the class of (j, its part in the block j)
        for (tk, mpb), cnt in inc[(k, j)].items():
            mp = np.frombuffer(mpb, dtype=np.int64)
            rows.append(rowof[j * NP:(j + 1) * NP]); cols.append(-1 - ycol[tk][mp]); vals.append(np.full(NP, -cnt, dtype=np.int64))
    rhs.extend([0] * len(ur)); nrow += len(ur)
cols = [np.where(c_ >= 0, c_, nx + (-1 - c_)) for c_ in cols]; ncol = nx + ny
A = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(nrow, ncol)).tocsc(); A.sum_duplicates(); A.sort_indices()
cvec = np.concatenate([np.zeros(nx, dtype=np.int64), -np.concatenate(ycost)]); bvec = np.array(rhs, dtype=np.int64)
target = Fraction(216 * sum(M * M for M in Ms), 7)
print('depth %d, sides %s together: %d classes of windows (%d windows), %d types of blocks; %d columns, %d rows, %d entries; the sum of a seventh of the cells, times 216: %s = %.6f; built in %.0f s' % (D, Ms, len(wstab), sum(wn.values()), len(bstab), ncol, nrow, A.nnz, target, float(target), time.time() - t0), flush=True)
inf = hs.kHighsInf; h = hs._Highs(); h.setOptionValue('output_flag', False); h.setOptionValue('solver', 'ipm')
lp = hs.HighsLp(); lp.num_col_ = ncol; lp.num_row_ = nrow; lp.col_cost_ = cvec.astype(np.float64); lp.col_lower_ = np.zeros(ncol); lp.col_upper_ = np.full(ncol, inf); lp.row_lower_ = bvec.astype(np.float64); lp.row_upper_ = bvec.astype(np.float64)
lp.a_matrix_.format_ = hs.MatrixFormat.kColwise; lp.a_matrix_.start_ = A.indptr.astype(np.int32); lp.a_matrix_.index_ = A.indices.astype(np.int32); lp.a_matrix_.value_ = A.data.astype(np.float64)
h.passModel(lp); h.run(); val = -h.getInfo().objective_function_value
print('solved: %s; value %.9f; over the target: %.3e; %.0f s' % (str(h.getModelStatus()).split('.')[-1], val, val - float(target), time.time() - t0), flush=True)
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
dual_obj = sum(pi[i] * int(bvec[i]) for i in range(nrow) if bvec[i]); print('the exact duals\' objective: %s = %.9f; minus the target: %s' % (-dual_obj, float(-dual_obj), -dual_obj - target), flush=True)
# the numbers of each class in the beam's frame: g(j, P) = the dual of the row of the class of (j, P), divided by 216
numbers = {}
for k in sorted(wstab):
    first, rowof, size = rowinfo[k]; numbers[k] = [[pi[int(rowof[j * NP + P])] / 216 for P in range(NP)] for j in range(4)]
pickle.dump({'D': D, 'Ms': Ms, 'numbers': numbers, 'wn': dict(wn), 'bn': dict(bn), 'target': target, 'dual_obj': -dual_obj}, open(outp, 'wb'))
print('saved %s; %.0f s' % (outp, time.time() - t0))
