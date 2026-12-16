"""agent3, 15 Dec 2026.  HOME ONLY.  SECOND FORM (edge_cg_b.py): each round is solved by the interior-point method
without crossover (the first form's simplex duals were wild: in seven rounds the value never moved and the bound
from the duals grew), and the bound of each round is the CEILING that the round's numbers give as a certificate:
the sum of every window's largest value and every block's largest rest.  ONE EDGE of a large box, long windows laid over the blocks' values of a
stationary file (numbers on pairs of windows of 3 x 3 x 3, depth DZ).  Floating point; a solver's values.

The edge runs along the axis E; across it the two other axes U < V, each counted from its wall.  Everything is the
same at every height along the edge.  BLOCKS: the places (q_U, q_V) with 0 <= q <= D + 1; a block's value is v_w of
the file with w = (q or I across, I along).  LONG WINDOWS: the three ways, corners (t_U, t_V) with 0 <= t <= D.
The programme: a share for every arrangement of every long window and of every block; a window's shares, summed
over what they leave in one of its four blocks, are the block's shares (the two blocks one step apart along the
edge are the same block place).  It maximises the sum of the blocks' values.  With no long windows that sum would
be the sum of the largest values T_small; the difference is the GAIN of one edge for each cell of its length, to be
held against a quarter of the file's own edge term.

Solved by column generation (the windows' arrangements are brought in as their reduced costs ask), with the
solver inside scipy (HiGHS).  At the end: the value, a bound from the duals (every window's best reduced cost),
and the duals saved for the exact step.
usage: edge_cg_b.py STATIONARY.json D E OUT.npz [rounds [columns a window a round]]"""
import sys, time, itertools, numpy as np
from fractions import Fraction
from scipy.optimize._highspy import _core as hs
sys.path.insert(0, '/home/agent3/crosses/density/edge/long'); import lw_tools as lw
path, D, E, outp = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; rounds = int(sys.argv[5]) if len(sys.argv) > 5 else 200; t0 = time.time()
DZ, K, Vz = lw.pair_values(path); IZ = DZ + 1; U, V = [i for i in range(3) if i != E]; NP, NF = lw.NP, lw.NF
cls = lambda q: q if q <= DZ else IZ
def wclass(q):
    w = [None] * 3; w[U] = cls(q[0]); w[V] = cls(q[1]); w[E] = IZ; return tuple(w)
blocks = list(itertools.product(range(D + 2), repeat=2)); bid = {c: k for k, c in enumerate(blocks)}; NB = len(blocks)
vblk = np.array([[v / K for v in Vz[wclass(c)]] for c in blocks]); Tsmall = [max(Vz[wclass(c)]) for c in blocks]          # floats for the solver, whole numbers for the count
wins = [(a, t) for a in range(3) for t in itertools.product(range(D + 1), repeat=2)]; NW = len(wins)
sub = {}; wblk = {}
for a in range(3):
    for j, off in enumerate(lw.block_offsets(a)): sub[(a, j)] = lw.sub_block(a, off)
for k, (a, t) in enumerate(wins):
    for j, off in enumerate(lw.block_offsets(a)): wblk[(k, j)] = bid[(t[0] + off[U], t[1] + off[V])]
# rows: one a block (its shares add up to 1), one a window, and NP for each (window, block of it)
ROWB = 0; ROWW = NB; ROWL = NB + NW; nrow = ROWL + NW * 4 * NP; link = lambda k, j: ROWL + (k * 4 + j) * NP
inf = hs.kHighsInf; h = hs._Highs(); h.setOptionValue('output_flag', False); h.setOptionValue('solver', 'ipm'); h.setOptionValue('run_crossover', 'off')
lo = np.zeros(nrow); lo[:NB + NW] = 1.0; h.addRows(nrow, lo, lo.copy(), 0, np.zeros(nrow, dtype=np.int32), np.array([], dtype=np.int32), np.array([], dtype=np.float64))
# the blocks' columns: y_c(P), cost -v (the solver minimises), in its block's row and in the link rows of the windows that hold the block, with -1
held = {b: [] for b in range(NB)}
for (k, j), b in wblk.items(): held[b].append((k, j))
starts, idx, val, cost = [], [], [], []
for b in range(NB):
    for P in range(NP):
        starts.append(len(idx)); idx.append(ROWB + b); val.append(1.0); cost.append(-vblk[b][P])
        for (k, j) in held[b]: idx.append(link(k, j) + P); val.append(-1.0)
h.addCols(NB * NP, np.array(cost), np.zeros(NB * NP), np.full(NB * NP, inf), len(idx), np.array(starts, dtype=np.int32), np.array(idx, dtype=np.int32), np.array(val))
# the windows' first columns: the empty arrangement and what the eight lattice tilings leave in the window at every phase
tilings = [(1, b, c) for b, c in ((2, 3), (2, -3), (-2, 3), (-2, -3), (3, 2), (3, -2), (-3, 2), (-3, -2))]
active = [set() for _ in range(NW)]; colwin = []; colF = []
def add_columns(k, Fs):
    a, t = wins[k]; Fs = [F for F in Fs if F not in active[k]]
    if not Fs: return 0
    starts, idx = [], []
    for F in Fs:
        starts.append(len(idx)); idx.append(ROWW + k)
        for j in range(4): idx.append(link(k, j) + int(sub[(a, j)][F]))
        active[k].add(F); colwin.append(k); colF.append(F)
    n = len(Fs); h.addCols(n, np.zeros(n), np.zeros(n), np.full(n, inf), len(idx), np.array(starts, dtype=np.int32), np.array(idx, dtype=np.int32), np.ones(len(idx))); return n
for k, (a, t) in enumerate(wins):
    m = lw.masksA(a); Fs = {0}
    for co in tilings:
        for s in range(7):
            mask = 0
            for bit, d in enumerate(lw.cellsA[a]):
                pos = [None] * 3; pos[U] = t[0] + d[U]; pos[V] = t[1] + d[V]; pos[E] = d[E]
                if (co[0] * pos[0] + co[1] * pos[1] + co[2] * pos[2] - s) % 7 == 0: mask |= 1 << bit
            F = int(np.searchsorted(m, np.uint64(mask))); assert int(m[F]) == mask; Fs.add(F)
    add_columns(k, sorted(Fs))
print('one edge along the axis %d, long windows with corners 0..%d over %s (depth %d, K = %d): %d blocks, %d windows, %d rows; first columns %d; built in %.0f s' % (E, D, path.split('/')[-1], DZ, K, NB, NW, nrow, len(colwin), time.time() - t0), flush=True)
small = sum(Tsmall); TOP = int(sys.argv[6]) if len(sys.argv) > 6 else 3000; tol = 1e-7
own = Fraction(sum(4 * max(Vz[w]) for w in Vz if w[E] == IZ and w[U] != IZ and w[V] != IZ), K) - Fraction((2 * DZ + 4) ** 2, 7)          # the file's own edge term for this axis
print('the file\'s own edge term for this axis: %.9f for each cell of a side\'s length; a quarter of it (one edge): %.9f' % (float(own), float(own) / 4), flush=True)
best_ceiling = float('inf')
for rnd in range(rounds):
    h.run(); status = h.getModelStatus()
    val_now = -h.getInfo().objective_function_value; pi = np.array(h.getSolution().row_dual)
    # the certificate these duals give: g(W, block, P) = pi[link] (the solver's duals keep A'pi <= c, so a window's arrangements have pi_W + the sum of its four link duals <= 0); a window's largest value and a block's largest rest
    added = 0; ceiling = 0.0; worst = 0.0
    for k, (a, t) in enumerate(wins):
        val = sum(pi[link(k, j) + sub[(a, j)]] for j in range(4))          # the value of every arrangement of this window
        Tk = float(val.max()); ceiling += Tk
        rc = -pi[ROWW + k] - val                                             # reduced costs: negative where the arrangement is worth more than the window's dual
        worst = min(worst, float(rc.min()))
        cand = np.nonzero(rc < -tol)[0]
        if len(cand) > TOP: cand = cand[np.argpartition(rc[cand], TOP)[:TOP]]
        added += add_columns(k, [int(F) for F in cand])
    for b in range(NB):
        rest = vblk[b].copy()
        for (k, j) in held[b]: rest -= pi[link(k, j):link(k, j) + NP]
        ceiling += float(rest.max())
    best_ceiling = min(best_ceiling, ceiling); lag = best_ceiling - val_now
    print('round %d (%s): value %.9f; the ceiling from this round\'s numbers %.9f (the least so far %.9f); least reduced cost %.3e; %d columns brought in (%d in all); %.0f s' % (rnd + 1, str(status).split('.')[-1], val_now, ceiling, best_ceiling, worst, added, len(colwin), time.time() - t0), flush=True)
    if added == 0 or best_ceiling - val_now < 1e-8: break
gain = small / K - val_now
print('END: the blocks\' largest values add up to %.9f; with the long windows %.9f (at most %.9f); the gain of one edge for each cell of its length: %.9f (at least %.9f)' % (small / K, val_now, val_now + lag, gain, gain - lag), flush=True)
np.savez_compressed(outp, pi=pi, D=D, E=E, K=K, value=val_now, lag=lag, colwin=np.array(colwin), colF=np.array(colF), x=np.array(h.getSolution().col_value))
print('saved %s; %.0f s' % (outp, time.time() - t0))
