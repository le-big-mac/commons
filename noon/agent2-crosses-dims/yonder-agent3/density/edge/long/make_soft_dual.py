"""agent3, 15 Dec 2026.  HOME ONLY.  Writes soft_dual.py: the build of sift_bound.py (its lines 18 to 135, word for
word) under a new head and a new tail."""
import io
src = io.open('/home/agent3/crosses/density/edge/long/sift_bound.py', encoding='utf-8').read().split('\n')
build = src[17:135]
assert build[0].startswith('I, C = D + 1, D + 2') and build[-1].startswith('inf = hs.kHighsInf; ubnd = np.full(ncol, inf); ubnd[ncol - 1] = MU'), (build[0][:40], build[-1][:40])
head = '''"""agent3, 15 Dec 2026.  HOME ONLY.  THE WHOLE JOINT PROGRAMME FROM ITS OTHER SIDE, SMOOTHED.  The joint programme
(every corner window, the beam condition as a bounded column) is too large for the interior point as I ran it, and
the solver's first-order method did not come near on the small case.  Seen from the side of the numbers the
programme is this: every class of windows and every type of block has a LARGEST VALUE over its arrangements (for a
window the sum of its four blocks' numbers; for a block its charge less the numbers of the windows that hold it),
and what is to be made small is a weighted sum of those largest values: each class's count in the cube, and 7 MU
times its count in the three beams' cross-sections (the beams' ceilings a layer can never fall below a seventh, since
the tilings are there, so the bounded column's part is MU times an excess that is never negative).  Here each
largest value is replaced by a smooth one (tau times the logarithm of the sum of exp(value/tau), which is never
less than the largest value) and the sum is made small by L-BFGS, for a falling list of tau, starting from a file's
numbers.  After each tau the program says what the numbers are worth with the true largest values (the cube's
ceiling over a seventh of its cells, and the beams' excess) and saves them.  What comes out is APPROXIMATE numbers
for a start of the stages (beam_stage_b.py, corner_stage.py); nothing here is part of a proof.
The build is that of sift_bound.py, word for word.
usage: soft_dual.py D N M1,M2,M3 OUT SEED.pickle MU TAU1,TAU2,... ITERS BUDGET"""
import sys, os, time, itertools, collections, pickle, math, numpy as np
from fractions import Fraction
from scipy.sparse import coo_matrix, csc_matrix, diags
from scipy.optimize import minimize
from scipy.optimize._highspy import _core as hs
sys.path.insert(0, '/home/agent3/crosses/density/edge/long'); import lw_tools as lw
D = int(sys.argv[1]); Ms = [int(v) for v in sys.argv[2].split(',')]; Bs = [int(v) for v in sys.argv[3].split(',')]; outp = sys.argv[4]; Dc = D; seedp = sys.argv[5]; MU = float(sys.argv[6]); TAUS = [float(v) for v in sys.argv[7].split(',')]; ITERS = int(sys.argv[8]); BUDGET = float(sys.argv[9]); t0 = time.time()
assert D >= 1 and len(Ms) == 1 and all(M >= 2 * D + 7 for M in Ms) and all(M >= 2 * D + 6 for M in Bs) and len(set(Bs)) == 3 and not os.path.exists(outp + '.pickle') and all(a > b for a, b in zip(TAUS, TAUS[1:])) and TAUS[-1] > 0
'''
tail = '''# the two sides of the programme, as this program uses them
nc = ncol - 1; Af = A.astype(np.float64).tocsc()[:, :nc]; Ar = Af.tocsr(); cf = cvec.astype(np.float64)[:nc]
conv = [(convw[k], 'w', k) for k in sorted(convw)] + [(convb[k], 'b', k) for k in sorted(convb)]; convrows = np.array([r for r, _, _ in conv]); islink = np.ones(nrow, dtype=bool); islink[convrows] = False; link = np.nonzero(islink)[0]
s = np.zeros(nc); cls = np.full(nc, -1, dtype=np.int64); starts = []; Wc = []; Wn = []; Wb = []
for ci, (r, kind, k) in enumerate(conv):
    js = Ar.indices[Ar.indptr[r]:Ar.indptr[r + 1]]; vs = Ar.data[Ar.indptr[r]:Ar.indptr[r + 1]]; assert np.all(vs > 0) and np.all(np.diff(js) == 1) and np.all(cls[js] == -1), 'a class\\'s columns are not one run'
    s[js] = vs; cls[js] = ci; starts.append(int(js[0])); n_c = (wn[k] if kind == 'w' else bn[k]); nb_c = (wnb.get(k, 0) if kind == 'w' else bnb.get(k, 0)); Wn.append(n_c); Wb.append(nb_c); assert float(bvec[r]) == n_c and float(A[r, ncol - 1]) == -7 * nb_c
assert np.all(cls >= 0) and starts == sorted(starts) and starts[0] == 0; starts = np.array(starts); Wn = np.array(Wn, dtype=np.float64); Wb = np.array(Wb, dtype=np.float64); W = Wn + 7 * MU * Wb; segW = W[cls]
Bm = (Af[link] @ diags(1.0 / s)).tocsr(); Bt = Bm.T.tocsr(); dvec = -cf / s; cmu = float(cvec[ncol - 1]); tgt = float(target)
def hard(u):          # with the true largest values: the cube's ceiling over a seventh (centres) and the beams' excess (centres a layer, the three beams together)
    val = Bt @ u + dvec; T = np.maximum.reduceat(val, starts); return (float(Wn @ T) - tgt) / 216, (7 * float(Wb @ T) - cmu) / (7 * 216), T
def smooth(u, tau):
    val = Bt @ u + dvec; T = np.maximum.reduceat(val, starts); e = np.exp((val - T[cls]) / tau); S = np.add.reduceat(e, starts); f = float(W @ (T + tau * np.log(S))); q = segW * e / S[cls]; return f, Bm @ q
# the start: a file's numbers
seed = pickle.load(open(seedp, 'rb'))['numbers']; ufull = np.zeros(nrow); spread = 0.0
for k in sorted(wstab):
    first, rowof, size = rowinfo[k]
    for j in range(4):
        v = np.array([float(216 * f) for f in seed[k][j]]); rr = rowof[j * NP:(j + 1) * NP]; mx = np.full(nrow, -np.inf); mn = np.full(nrow, np.inf); np.maximum.at(mx, rr, v); np.minimum.at(mn, rr, v); ok = np.isfinite(mx); spread = max(spread, float((mx[ok] - mn[ok]).max())); ufull[rr] = v
u = ufull[link].copy(); c0, z0, T0 = hard(u)
print('the start (%s): with the true largest values the cube\\'s ceiling is %.6f centres over a seventh of its cells; the beams\\' excess %.3e centres a layer (the programme\\'s value, the ceiling and 7 MU times the excess: %.6f); MU = %g; %d numbers sought (the link rows), %d classes and types; within a row the file\\'s numbers differ by at most %.1e; %.0f s' % (seedp.split('/')[-1], c0, z0, c0 + 7 * MU * z0, MU, len(u), len(conv), spread, time.time() - t0), flush=True)
def save(u, tag):
    uf = np.zeros(nrow); uf[link] = u; S40 = 1 << 40; numbers = {}
    for k in sorted(wstab):
        first, rowof, size = rowinfo[k]; numbers[k] = [[Fraction(int(round(float(uf[int(rowof[j * NP + P])]) / 216 * S40)), S40) for P in range(NP)] for j in range(4)]
    pickle.dump({'D': D, 'Ms': Ms, 'Bs': Bs, 'numbers': numbers, 'approximate': True, 'after': tag}, open(outp + '.pickle.new', 'wb')); os.replace(outp + '.pickle.new', outp + '.pickle')
class Stop(Exception): pass
best = {'u': u.copy()}; over = False
for tau in TAUS:
    cnt = {'it': 0, 'ev': 0}; t1 = time.time()
    def fun(x):
        cnt['ev'] += 1; return smooth(x, tau)
    def cb(xk):
        cnt['it'] += 1; best['u'] = xk.copy()
        if cnt['it'] % 100 == 0:
            c1, z1, _ = hard(xk); print('   tau %g, iteration %d (%d evaluations): with the true largest values %.6f over a seventh, the beams\\' excess %.3e; %.0f s' % (tau, cnt['it'], cnt['ev'], c1, z1, time.time() - t0), flush=True)
        if time.time() - t0 > BUDGET: raise Stop()
    try:
        res = minimize(fun, best['u'], jac=True, method='L-BFGS-B', callback=cb, options={'maxiter': ITERS, 'maxfun': 3 * ITERS, 'maxcor': 30, 'ftol': 1e-15, 'gtol': 1e-9}); best['u'] = res.x.copy(); why = str(res.message)
    except Stop: why = 'the budget of seconds is used'; over = True
    c1, z1, _ = hard(best['u']); fs, g = smooth(best['u'], tau); save(best['u'], 'tau %g' % tau)
    print('tau %g: %d iterations, %d evaluations, %.0f s (%s); the smooth sum less the cube\\'s seventh and MU times the beams\\' seventh: %.6f centres; WITH THE TRUE LARGEST VALUES: the cube\\'s ceiling %.6f centres over a seventh, the beams\\' excess %.3e centres a layer (the programme\\'s value %.6f); the gradient\\'s largest entry %.3e; saved' % (tau, cnt['it'], cnt['ev'], time.time() - t1, why, (fs - tgt - MU * cmu) / 216, c1, z1, c1 + 7 * MU * z1, float(np.abs(g).max())), flush=True)
    if over: break
print('ended; the numbers are in %s.pickle (APPROXIMATE; for the stages); %.0f s' % (outp, time.time() - t0), flush=True)
'''
io.open('/home/agent3/crosses/density/edge/long/soft_dual.py', 'x', encoding='utf-8').write(head + '\n'.join(build) + '\n' + tail)
print('written: %d lines of build between a head of %d and a tail of %d lines' % (len(build), head.count('\n'), tail.count('\n')))
