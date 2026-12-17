"""agent3, 16 Dec 2026.  HOME ONLY.  Makes box_stage_g.py from beam_stage_c.py: the build (its lines 19-24 and 26-164) is taken
word for word, the head, the line of the arguments and the tail (the box, the choice of columns, the solve, the exact step's
set-up, the checks) are new.  Refuses if box_stage_g.py stands."""
import io, os, sys
src = io.open('/home/agent3/crosses/density/edge/long/beam_stage_c.py', encoding='utf-8').read().split('\n')
out = '/home/agent3/crosses/density/edge/long/box_stage_g.py'; assert not os.path.exists(out), 'box_stage_g.py stands'
assert src[18].startswith('import sys, time, itertools') and src[24].startswith('D = int(sys.argv[1])') and src[25].startswith('I, C = D + 1, D + 2') and src[163].startswith("print('depth %d, cubes of sides") and src[164].startswith('inf = hs.kHighsInf')
assert src[173].startswith("# the exact step: B' pi = c_B") and src[174].startswith('Bt = A[Rn][:, Cb].T.tocsc()') and src[203].startswith('assert pi_exact is not None') and src[204].startswith('pi = [Fraction(0)] * nrow') and src[208].startswith('numbers = {}') and src[213].startswith('pickle.dump(') and src[214].startswith("print('saved")
head = '''"""agent3, 16 Dec 2026.  HOME ONLY.  THE EXACT STAGE IN A BOX (box_stage_g.py; made by make_box_stage_g.py from beam_stage_c.py,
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
usage: box_stage_g.py D N M1,M2,M3 OUT.pickle SEED.pickle RHO [MU [TOL]]"""'''
args = "D = int(sys.argv[1]); Ms = [int(v) for v in sys.argv[2].split(',')]; Bs = [int(v) for v in sys.argv[3].split(',')]; outp = sys.argv[4]; Dc = D; cornerp = sys.argv[5]; RHO = float(sys.argv[6]); MU = float(sys.argv[7]) if len(sys.argv) > 7 else 100.0; TOL = float(sys.argv[8]) if len(sys.argv) > 8 else 1e-8; assert 1e-9 <= TOL <= 1e-3 and 0 < RHO <= 0.5; t0 = time.time(); assert D >= 1 and all(M >= 2 * D + 7 for M in Ms) and all(M >= 2 * D + 6 for M in Bs) and len(set(Bs)) == 3 and 0 <= Dc <= D; assert not os.path.exists(outp), 'the output stands: ' + outp"
tail1 = r'''# ---- the box: the centre is the same file's numbers of the classes with a label I, as whole numbers (times 216 Lc) ----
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
lp = hs.HighsLp(); lp.num_col_ = ncol; lp.num_row_ = nrow; lp.col_cost_ = cvec.astype(np.float64) / Lc; lp.col_lower_ = np.zeros(ncol); ub = np.full(ncol, inf); ub[ilast] = MU; lp.col_upper_ = ub; lp.row_lower_ = bvec.astype(np.float64); lp.row_upper_ = bvec.astype(np.float64)
lp.a_matrix_.format_ = hs.MatrixFormat.kColwise; lp.a_matrix_.start_ = A.indptr.astype(np.int32); lp.a_matrix_.index_ = A.indices.astype(np.int32); lp.a_matrix_.value_ = A.data.astype(np.float64)
h.passModel(lp); t1 = time.time(); h.run(); val = -h.getInfo().objective_function_value; st = h.getModelStatus(); info = h.getInfo()
print('the solver ended after %.0f s: status %s; interior point iterations %d, crossover iterations %d, simplex iterations %d' % (time.time() - t1, str(st).split('.')[-1], info.ipm_iteration_count, info.crossover_iteration_count, info.simplex_iteration_count), flush=True)
assert st == hs.HighsModelStatus.kOptimal, st
sol = h.getSolution(); xl = float(sol.col_value[ilast]); basis = h.getBasis(); cstat = list(basis.col_status)
print('solved: with the kept corner windows the programme\'s value in the box is %.6f centres over a seventh (floating point; 7 MU times the beams\' excess is in it); THE BEAM COLUMN: value %.6e of at most %g, status %s; %.0f s' % ((val + float(Tfix) - float(target)) / 216 / len(Ms), xl, MU, str(cstat[ilast]).split('.')[-1], time.time() - t0), flush=True)
cb = np.array([s_ == hs.HighsBasisStatus.kBasic for s_ in cstat]); rb = np.array([s_ == hs.HighsBasisStatus.kBasic for s_ in basis.row_status]); pif = np.array(sol.row_dual)
Cb = np.nonzero(cb)[0]; Rn = np.nonzero(~rb)[0]; print('basis: %d basic columns (%d of them the box\'s), %d rows that are not basic (must be equal); the largest dual on a basic row %.3e' % (len(Cb), int((Cb > ilast).sum()), len(Rn), float(np.abs(pif[rb]).max()) if rb.any() else 0.0), flush=True); assert len(Cb) == len(Rn)
pickle.dump({'D': D, 'Ms': Ms, 'Cb': Cb, 'Rn': Rn, 'pif': pif, 'val': val, 'keepc': keepc, 'RHO': RHO, 'R': R, 'last_status': str(cstat[ilast]), 'last_value': xl}, open(outp + '.basis', 'wb'))
at_upper = (cstat[ilast] == hs.HighsBasisStatus.kUpper)
if at_upper: print('THE BEAM COLUMN IS AT MU: the beam condition does not hold inside this box; the numbers below are NO file', flush=True)'''
tail2 = r'''# ---- checks in whole numbers: the exact numbers lie in the box, and no kept column lies above its class's value ----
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
print('THE KEPT COLUMNS (whole numbers): %d of %d lie above their class\'s value (must be 0; the worst by %.3e); the beam column\'s reduced cost %.3e (0 if it is basic; not above 0 means the beam condition holds)' % (neg, ncol - 1, float(Fraction(-worst, Lall * SC)), float(Fraction(rc_last, Lall * SC))), flush=True)
ulink_f = np.array([float(pi[int(r)]) for r in link]); valf = (Alink_T.astype(np.float64) @ ulink_f - cvec_all[:nc]) / s; T1 = np.maximum.reduceat(valf, starts)
print('THE NEW NUMBERS WITH ALL COLUMNS (floating point): the cube\'s ceiling %.6f centres over a seventh, the beams\' excess %.3e centres a layer (at the box\'s centre: %.6f and %.3e)' % ((float(Wn @ T1) / Lc + float(Tfix) - float(target)) / 216 / len(Ms), (7 * float(Wb @ T1) - cmu) / Lc / (7 * 216), c0, z0), flush=True)
ok_file = (hi == 0 and lo == 0 and neg == 0 and rc_last >= 0 and not at_upper); print('A FILE BY THIS PROGRAM\'S OWN CHECKS: %s' % ('yes' if ok_file else 'NO'), flush=True)'''
lines = [head] + src[18:24] + ['import os', args] + src[25:164] + tail1.split('\n') + src[173:208] + tail2.split('\n') + src[208:215]
io.open(out, 'w', encoding='utf-8').write('\n'.join(lines) + '\n'); print('wrote %s: %d lines' % (out, len(lines)))
