"""agent3, 15 Dec 2026.  HOME ONLY.  A TEST of a claim I mean to lean on: the programme of long windows (4 x 4 x 3)
for a square beam has the same value whether the centres are counted by charges (beam43_sym_lp.py) or by the
blocks' values v_c of a stationary file of numbers on pairs of windows of 3 x 3 x 3 (because every pair of
neighbouring blocks lies in one long window, so the long windows' shares agree on the cells the pair shares and
the pairs' numbers cancel).  The same programme as beam43_sym_lp.py, the same 16 symmetries; only the objective is
the sum over the blocks of v_c (far sides as mirror images, along the beam the class I).  Floating point.
usage: beam43_bform.py M STATIONARY.json [highs-ipm|highs-ds|highs]"""
import sys, time, itertools, numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
sys.path.insert(0, '/home/agent3/crosses/density/edge/long'); import lw_tools as lw
m = int(sys.argv[1]); method = sys.argv[3] if len(sys.argv) > 3 else 'highs-ipm'; t0 = time.time()
DZ, K, V = lw.pair_values(sys.argv[2]); IZ = DZ + 1; assert m >= 2 * DZ + 4, 'the beam is too narrow for this file'
G = [(p + (2,), s) for p in itertools.permutations(range(2)) for s in itertools.product((1, -1), repeat=3)]; NG = len(G); assert NG == 16
ext, cellsA, idxA, cube, idxC, masksC, NP, NF = lw.ext, lw.cellsA, lw.idxA, lw.cube, lw.idxC, lw.masksC, lw.NP, lw.NF; masksA = {a: lw.masksA(a) for a in range(3)}
img_axis = {}; FmapA = {}; PmapC = {}
for gi, (p, s) in enumerate(G):
    for a in range(3):
        a2 = [i for i in range(3) if p[i] == a][0]; e = ext(a)
        perm = [idxA[a2][tuple((d[p[i]] if s[i] == 1 else e[p[i]] - 1 - d[p[i]]) for i in range(3))] for d in cellsA[a]]
        img_axis[(gi, a)] = a2; FmapA[(gi, a)] = lw.permute(masksA[a], perm, masksA[a2])
    PmapC[gi] = lw.permute(masksC, [idxC[tuple((d[p[i]] if s[i] == 1 else 2 - d[p[i]]) for i in range(3))] for d in cube], masksC)
wins = [(a, w) for a in range(3) for w in itertools.product(*[range(m - e + 1) for e in ext(a)[:2]])]; wid = {x: k for k, x in enumerate(wins)}
def gwin(gi, a, w):
    p, s = G[gi]; e = ext(a); return (img_axis[(gi, a)], tuple((w[p[i]] if s[i] == 1 else m - e[p[i]] - w[p[i]]) for i in range(2)))
cubes = list(itertools.product(range(m - 2), repeat=2)); cid = {c: k for k, c in enumerate(cubes)}
def gcube(gi, c):
    p, s = G[gi]; return tuple((c[p[i]] if s[i] == 1 else m - 3 - c[p[i]]) for i in range(2))
crep = {}; cg0 = {}; ycol = {}; ny = 0
for c in cubes:
    imgs = [cid[gcube(gi, c)] for gi in range(NG)]; r = min(imgs); crep[c] = cubes[r]; cg0[c] = imgs.index(r)
for c in cubes:
    if crep[c] != c: continue
    stab = [gi for gi in range(NG) if gcube(gi, c) == c]; mp = np.min(np.stack([PmapC[gi] for gi in stab]), axis=0)
    u = np.unique(mp); col = np.full(NP, -1, dtype=np.int64); col[u] = ny + np.arange(len(u)); ycol[c] = col[mp]; ny += len(u)
def ycols_of(c):
    r = crep[c]; return ycol[r][PmapC[cg0[c]]]
# the blocks' values: the class of the block's place across the beam, the far sides mirrored; along the beam I
yobj = np.zeros(ny)
for c in cubes:
    w = [None, None, IZ]; flips = []
    for i in range(2):
        if c[i] <= DZ: w[i] = c[i]
        elif m - 3 - c[i] <= DZ: w[i] = m - 3 - c[i]; flips.append(i)
        else: w[i] = IZ
    vals = np.array(V[tuple(w)], dtype=np.float64)[lw.mirror_map(tuple(flips))] / K          # the value of the arrangement P at this block is v_w of its mirror image
    np.add.at(yobj, ycols_of(c), vals)
rows, cols, vals, rhs = [], [], [], []; nrow = 0; nx = 0; nrep = 0
for (a, w) in wins:
    imgs = [wid[gwin(gi, a, w)] for gi in range(NG)]
    if min(imgs) != wid[(a, w)]: continue
    nrep += 1; stab = [gi for gi in range(NG) if imgs[gi] == wid[(a, w)]]
    mf = np.min(np.stack([FmapA[(gi, a)] for gi in stab]), axis=0)
    u = np.unique(mf); col = np.full(NF, -1, dtype=np.int64); col[u] = nx + np.arange(len(u)); xcol = col[mf]; nx += len(u)
    rows.append(np.full(NF, nrow, dtype=np.int64)); cols.append(xcol); vals.append(np.ones(NF)); rhs.append(np.array([1.0])); nrow += 1
    for off in lw.block_offsets(a):
        c = tuple(w[i] + off[i] for i in range(2)); P = lw.sub_block(a, off)
        rows.append(nrow + P); cols.append(xcol); vals.append(np.ones(NF))
        rows.append(nrow + np.arange(NP)); cols.append(-1 - ycols_of(c)); vals.append(-np.ones(NP)); rhs.append(np.zeros(NP)); nrow += NP
cols = [np.where(c_ >= 0, c_, nx + (-1 - c_)) for c_ in cols]
A = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(nrow, nx + ny)).tocsr(); A.sum_duplicates()
cvec = np.concatenate([np.zeros(nx), -yobj])
print('beam of %d by %d columns, long windows over the blocks\' values of %s (depth %d): %d window places in %d classes; %d classes of shares and %d of block shares; %d conditions; built in %.0f s' % (m, m, sys.argv[2].split('/')[-1], DZ, len(wins), nrep, nx, ny, nrow, time.time() - t0), flush=True)
res = linprog(cvec, A_eq=A, b_eq=np.concatenate(rhs), bounds=(0, None), method=method)
print('beam of %d by %d columns: the blocks\' values under the long windows\' shares give %.7f a layer (status %d); a seventh of a layer\'s cells %.7f; over: %.7f; %.0f s' % (m, m, -res.fun, res.status, m * m / 7, -res.fun - m * m / 7, time.time() - t0), flush=True)
