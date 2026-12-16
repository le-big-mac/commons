"""agent3, 15 Dec 2026.  HOME ONLY.  THIRD FORM of the beam programme with long windows whose numbers repeat
(stat_beam_lp_b.py): the classes are told by LABELS for all three axes (across the beam 0..D or I for a window,
0..D+1 or C for a block; along the beam always I, or C), and two windows are of one class when one of the cube's 48
symmetries takes the one's way and labels to the other's without mirroring an axis whose label is a number.  So a
window that is inside along an axis across the beam is treated as it would be if the beam ran along that axis:
the numbers of the faces and of the bulk are the same whichever way one looks, which is what a box needs (there
each axis in turn is "along the beam").  This asks more of the numbers than the second form, so the value can only
be the same or larger.  Centres counted by the blocks' plain charges.  Floating point; a solver's values.
usage: stat_beam_lp_c.py D M [highs-ipm|highs-ds|highs|highs-ipm-nc] [OUT.npz]"""
import sys, time, itertools, collections, numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
sys.path.insert(0, '/home/agent3/crosses/density/edge/long'); import lw_tools as lw
D, M = int(sys.argv[1]), int(sys.argv[2]); method = sys.argv[3] if len(sys.argv) > 3 else 'highs-ipm'; t0 = time.time(); assert D >= 1 and M >= 2 * D + 6, 'the side must be 2D + 6 or more'
I, C = D + 1, D + 2
G = [(p, s) for p in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3)]; NG = len(G); assert NG == 48; gidx = {g: k for k, g in enumerate(G)}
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
def glab(gi, lab, inner):          # the labels after the symmetry, or None if it mirrors a numbered axis or does not leave "inner" along the beam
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
def near_w(a, w):          # the mirror that brings a window to the near walls, and its labels there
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
wclass = {}; wof = {}
for a in range(3):
    for w in itertools.product(*[range(M - e + 1) for e in ext(a)[:2]]):
        m, lab = near_w(a, w); k, g = canon_w(a, lab); wof[(a, w)] = (k, m, g)
        if k not in wclass: wclass[k] = [[gi for gi in range(NG) if glab(gi, k[1], I) == k[1] and img_axis[(gi, k[0])] == k[0]], 0]
        wclass[k][1] += 1
btype = {}; bof = {}
for c in itertools.product(range(M - 2), repeat=2):
    m, lab = near_b(c); k, g = canon_b(lab); bof[c] = (k, m, g)
    if k not in btype: btype[k] = [[gi for gi in range(NG) if glab(gi, k, C) == k], 0]
    btype[k][1] += 1
ycol = {}; ny = 0; yobj_parts = []
hb = lambda q, d: 3 if q == C else min(q + d, 2) + 1
for k in sorted(btype):
    stab = btype[k][0]; mp = np.min(np.stack([PmapC[gi] for gi in stab]), axis=0); u = np.unique(mp); col = np.full(NP, -1, dtype=np.int64); col[u] = ny + np.arange(len(u)); ycol[k] = col[mp]; ny += len(u)
    beta = np.array([sum(1.0 / (hb(k[0], d[0]) * hb(k[1], d[1]) * hb(k[2], d[2])) for d in f) for f in lw.ARRC]); yobj_parts.append((ycol[k], btype[k][1] * beta))
inc = collections.defaultdict(collections.Counter)
for (a, w), (k, m, g) in wof.items():
    ac = k[0]; Pw = PmapC[g][PmapC[m]]; Pwinv = np.argsort(Pw)
    for off in offs[a]:
        c = (w[0] + off[0], w[1] + off[1]); tk, mc, gc = bof[c]; j2 = offs[ac].index(goff(g, a, goff(m, a, off)))
        inc[(k, j2)][(tk, (PmapC[gc][PmapC[mc]])[Pwinv].tobytes())] += 1
rows, cols, vals, rhs = [], [], [], []; nrow = 0; nx = 0
for k in sorted(wclass):
    stab, n = wclass[k]; ac = k[0]
    mf = np.min(np.stack([FmapA[(gi, ac)] for gi in stab]), axis=0); u = np.unique(mf); col = np.full(NF, -1, dtype=np.int64); col[u] = nx + np.arange(len(u)); xcol = col[mf]; nx += len(u)
    rows.append(np.full(NF, nrow, dtype=np.int64)); cols.append(xcol); vals.append(np.ones(NF)); rhs.append(np.array([1.0])); nrow += 1
    for j in range(4):
        assert sum(inc[(k, j)].values()) == n, (k, j, n, sum(inc[(k, j)].values()))
        rows.append(nrow + sub[(ac, j)]); cols.append(xcol); vals.append(np.ones(NF))
        for (tk, mpb), cnt in inc[(k, j)].items():
            mp = np.frombuffer(mpb, dtype=np.int64); rows.append(nrow + np.arange(NP)); cols.append(-1 - ycol[tk][mp]); vals.append(np.full(NP, -cnt / n))
        rhs.append(np.zeros(NP)); nrow += NP
cols = [np.where(c_ >= 0, c_, nx + (-1 - c_)) for c_ in cols]
A = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(nrow, nx + ny)).tocsr(); A.sum_duplicates()
yobj = np.zeros(ny)
for col, b in yobj_parts: np.add.at(yobj, col, b)
cvec = np.concatenate([np.zeros(nx), -yobj])
print('beam of %d by %d columns, long windows whose numbers repeat beyond %d steps, classes by labels under the cube\'s 48 symmetries: %d classes of windows (%d windows), %d types of blocks (%d blocks); %d classes of shares and %d of block shares; %d conditions, %d entries; built in %.0f s' % (M, M, D, len(wclass), sum(v[1] for v in wclass.values()), len(btype), sum(v[1] for v in btype.values()), nx, ny, nrow, A.nnz, time.time() - t0), flush=True)
opts = {'run_crossover': 'off'} if method == 'highs-ipm-nc' else {}
res = linprog(cvec, A_eq=A, b_eq=np.concatenate(rhs), bounds=(0, None), method='highs-ipm' if method == 'highs-ipm-nc' else method, options=opts)
print('beam of %d by %d columns, numbers repeating beyond %d steps, classes by labels: %.7f a layer (status %d); a seventh of a layer\'s cells %.7f; over: %.7f (a quarter, one edge: %.7f); %.0f s' % (M, M, D, -res.fun, res.status, M * M / 7, -res.fun - M * M / 7, (-res.fun - M * M / 7) / 4, time.time() - t0), flush=True)
if len(sys.argv) > 4: np.savez_compressed(sys.argv[4], x=res.x, marg=res.eqlin.marginals, D=D, M=M, value=-res.fun); print('saved', sys.argv[4])
