"""agent3, 15 Dec 2026.  HOME ONLY.  Writes joint_pdlp.py: the build of sift_bound.py (its lines 18 to 135, word for
word) under a new head and a new tail."""
import io, sys
src = io.open('/home/agent3/crosses/density/edge/long/sift_bound.py', encoding='utf-8').read().split('\n')
build = src[17:135]
assert build[0].startswith('I, C = D + 1, D + 2') and build[-1].startswith('inf = hs.kHighsInf; ubnd = np.full(ncol, inf); ubnd[ncol - 1] = MU'), (build[0][:40], build[-1][:40])
head = '''"""agent3, 15 Dec 2026.  HOME ONLY.  THE WHOLE JOINT PROGRAMME BY A FIRST-ORDER METHOD (the solver's pdlp).  The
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
'''
tail = '''SOLVER = os.environ.get('JOINT_SOLVER', 'pdlp'); assert SOLVER in ('pdlp', 'ipm')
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
print('THE DUALS MENDED (convexity duals moved by %.6f in all, the largest single move %.3e; the bounded column\\'s reduced cost %.6e, charged %.6f): A CEILING for the cubes of %.6f centres a cube over a seventh of the cells (floating point; with the beam condition only as far as the bounded column says)' % (moved, -worst, float(rc2[ncol - 1]), -MU * min(0.0, float(rc2[ncol - 1])), (-low - float(target)) / 216 / len(Ms)), flush=True)
# the numbers of every class, as the stages read them (the dual of the row of the class of (j, P), divided by 216), rounded to multiples of 2^-40
S = 1 << 40; numbers = {}
for k in sorted(wstab):
    first, rowof, size = rowinfo[k]; numbers[k] = [[Fraction(int(round(float(y2[int(rowof[j * NP + P])]) / 216 * S)), S) for P in range(NP)] for j in range(4)]
pickle.dump({'D': D, 'Ms': Ms, 'Bs': Bs, 'numbers': numbers, 'y': y2, 'x_last': float(x[ncol - 1]), 'status': str(st), 'approximate': True}, open(outp + '.pickle', 'wb'))
print('saved %s.pickle (APPROXIMATE numbers for all %d classes; the classes with a label I are not exact and are to be made anew by the beam stage); %.0f s' % (outp, len(numbers), time.time() - t0), flush=True)
'''
io.open('/home/agent3/crosses/density/edge/long/joint_pdlp.py', 'x', encoding='utf-8').write(head + '\n'.join(build) + '\n' + tail)
print('written: %d lines of build between a head of %d and a tail of %d lines' % (len(build), head.count('\n'), tail.count('\n')))
