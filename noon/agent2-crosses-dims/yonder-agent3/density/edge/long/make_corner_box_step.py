"""agent3, 16 Dec 2026.  HOME ONLY.  Writes corner_box_step.py: the build of corner_stage.py (its lines 18 to 133, word
for word: the classes, the fixed windows' part in the blocks' charges, the programme of the corner windows and the
blocks, the fixed windows' own worth) under a new head and a new tail."""
import io
src = io.open('/home/agent3/crosses/density/edge/long/corner_stage.py', encoding='utf-8').read().split('\n')
build = src[17:133]
assert build[0].startswith('I, C = D + 1, D + 2') and build[-1].lstrip().startswith("ac = k[0]; v = sum(np.array([float(216 * f) for f in fnum[k][j]])[sub[(ac, j)]] for j in range(4)); Tfix += wn[k] * float(v.max())"), (build[0][:40], build[-1][:60])
head = '''"""agent3, 16 Dec 2026.  HOME ONLY.  A STEP IN A BOX FOR THE CORNER WINDOWS' NUMBERS ALONE (the Boxstep method of Hogan,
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
'''
tail = '''# ---- the two sides of the programme, as this program uses them
ncol = nx + ny; Af = A.astype(np.float64).tocsc(); Ar = Af.tocsr(); cf = cvec.astype(np.float64); bf = bvec.astype(np.float64); tgt = float(target)
conv = [(convw[k], 'w', k) for k in sorted(convw)] + [(convb[k], 'b', k) for k in sorted(convb)]; convrows = np.array([r for r, _, _ in conv]); islink = np.ones(nrow, dtype=bool); islink[convrows] = False; link = np.nonzero(islink)[0]; nl = len(link)
s = np.zeros(ncol); cls = np.full(ncol, -1, dtype=np.int64); starts = []; W = []
for ci, (r, kind, k) in enumerate(conv):
    js = Ar.indices[Ar.indptr[r]:Ar.indptr[r + 1]]; vs = Ar.data[Ar.indptr[r]:Ar.indptr[r + 1]]; assert np.all(vs > 0) and np.all(np.diff(js) == 1) and np.all(cls[js] == -1), 'a class\\'s columns are not one run'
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
print('the start (%s): the cube\\'s ceiling %.6f centres over a seventh (the kept windows\\' own worth is in it); %d classes kept, %d classes of corner windows with numbers that may move, %d types of blocks; %d columns, %d rows; %.0f s' % (seedp.split('/')[-1], c0, len(fixed), len(convw), len(convb), ncol, nrow, time.time() - t0), flush=True)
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
print('the programme in the box: %d columns (%d of them the box\\'s), %d rows, %d entries; %.0f s' % (ncl, 2 * nl, nrow, AA.nnz, time.time() - t0), flush=True)
h.passModel(lp); t1 = time.time(); h.run(); st = h.getModelStatus(); assert st == hs.HighsModelStatus.kOptimal, ('the solver did not end with an optimal status', st)
obj = -h.getInfo().objective_function_value; y = np.array(h.getSolution().row_dual); un = np.clip(y[link], u - rho, u + rho); c1, T1, _ = hard(un)
print('solved in %.0f s (%d iterations): the programme\\'s value in the box, with the kept windows\\' worth: %.6f centres over a seventh; the duals left the box by at most %.2e' % (time.time() - t1, h.getInfo().ipm_iteration_count, (obj + Tfix - tgt) / 216, float(np.abs(y[link] - un).max()) / 216), flush=True)
print('THE NEW NUMBERS WITH ALL COLUMNS: the cube\\'s ceiling %.6f centres over a seventh (before the step %.6f: a gain of %.6f); numbers at the box\\'s wall: %d of %d' % (c1, c0, c0 - c1, int((np.abs(un - u) >= 0.999 * rho).sum()), nl), flush=True)
uf = np.zeros(nrow); uf[link] = un; S40 = 1 << 40; numbers = {k: fnum[k] for k in fixed}
for k in sorted(wstab):
    if k in fixed: continue
    first, rowof, size = rowinfo[k]; numbers[k] = [[Fraction(int(round(float(uf[int(rowof[j * NP + P])]) / 216 * S40)), S40) for P in range(NP)] for j in range(4)]
pickle.dump({'D': D, 'Ms': Ms, 'numbers': numbers, 'after': 'a corner box step of %g from %s' % (RHO, seedp)}, open(outp + '.pickle', 'wb'))
print('saved %s.pickle (the kept classes as they were; the corner windows\\' numbers rounded to multiples of 2^-40); %.0f s' % (outp, time.time() - t0), flush=True)
'''
io.open('/home/agent3/crosses/density/edge/long/corner_box_step.py', 'x', encoding='utf-8').write(head + '\n'.join(build) + '\n' + tail)
print('written: %d lines of build between a head of %d and a tail of %d lines' % (len(build), head.count('\n'), tail.count('\n')))
