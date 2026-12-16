"""agent3, 14 Dec 2026 (written in the evening, NOT RUN on that day).  HOME ONLY.  The programme of cluster43_sym_lp.py
(windows of 4 x 4 x 3 cells lying in the three ways, tied through the blocks of 3 x 3 x 3 cells they hold) for a
square BEAM of M by M columns, endless along the third axis: a window's place is its corner in the cross-section;
the shares are the same at every height, and so are the blocks' shares, so that a window that is 4 cells long
along the beam holds a block twice, one step apart, with the same shares.  Made small by the beam's 16 symmetries.
The value is a ceiling, in this reckoning, for the centres a layer of arrangements that repeat along the beam.
Floating point; the VALUE only.          usage: beam43_sym_lp.py M [highs-ipm|highs-ds|highs]"""
import sys, time, itertools, numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
m = int(sys.argv[1]); method = sys.argv[2] if len(sys.argv) > 2 else 'highs-ipm'; t0 = time.time()
G = [(p + (2,), s) for p in itertools.permutations(range(2)) for s in itertools.product((1, -1), repeat=3)]; NG = len(G); assert NG == 16          # the square's eight, and the beam turned over
def arrangements(cells):
    n = len(cells); conf = [[j for j in range(i) if sum(abs(a - b) for a, b in zip(cells[i], cells[j])) <= 2] for i in range(n)]
    out = []; stack = [(0, 0)]
    confmask = [sum(1 << j for j in c) for c in conf]
    while stack:
        i, mask = stack.pop()
        if i == n: out.append(mask); continue
        stack.append((i + 1, mask))
        if not (mask & confmask[i]): stack.append((i + 1, mask | (1 << i)))
    return np.array(sorted(out), dtype=np.uint64)
ext = lambda a: tuple(3 if i == a else 4 for i in range(3))
cellsA = {a: sorted(itertools.product(*[range(e) for e in ext(a)])) for a in range(3)}; idxA = {a: {c: k for k, c in enumerate(cellsA[a])} for a in range(3)}
masksA = {a: arrangements(cellsA[a]) for a in range(3)}; NF = len(masksA[0]); assert NF == 90372 and all(len(masksA[a]) == NF for a in range(3))
cube = sorted(itertools.product(range(3), repeat=3)); idxC = {c: k for k, c in enumerate(cube)}; masksC = arrangements(cube); NP = len(masksC); assert NP == 930
def permute(masks, perm, sorted_target):
    out = np.zeros(len(masks), dtype=np.uint64)
    for i, j in enumerate(perm): out |= ((masks >> np.uint64(i)) & np.uint64(1)) << np.uint64(j)
    pos = np.searchsorted(sorted_target, out); assert np.all(sorted_target[pos] == out); return pos.astype(np.int64)
# how each symmetry moves windows, their cells and their arrangements
img_axis = {}; FmapA = {}; PmapC = {}
for gi, (p, s) in enumerate(G):
    for a in range(3):
        a2 = [i for i in range(3) if p[i] == a][0]; e = ext(a)
        perm = [idxA[a2][tuple((d[p[i]] if s[i] == 1 else e[p[i]] - 1 - d[p[i]]) for i in range(3))] for d in cellsA[a]]
        img_axis[(gi, a)] = a2; FmapA[(gi, a)] = permute(masksA[a], perm, masksA[a2])
    PmapC[gi] = permute(masksC, [idxC[tuple((d[p[i]] if s[i] == 1 else 2 - d[p[i]]) for i in range(3))] for d in cube], masksC)
wins = [(a, w) for a in range(3) for w in itertools.product(*[range(m - e + 1) for e in ext(a)[:2]])]; wid = {x: k for k, x in enumerate(wins)}          # places in the cross-section
def gwin(gi, a, w):
    p, s = G[gi]; e = ext(a); return (img_axis[(gi, a)], tuple((w[p[i]] if s[i] == 1 else m - e[p[i]] - w[p[i]]) for i in range(2)))
cubes = list(itertools.product(range(m - 2), repeat=2)); cid = {c: k for k, c in enumerate(cubes)}          # the blocks' places in the cross-section
def gcube(gi, c):
    p, s = G[gi]; return tuple((c[p[i]] if s[i] == 1 else m - 3 - c[p[i]]) for i in range(2))
# the blocks: classes and the columns of their shares
crep = {}; cg0 = {}; ycol = {}; ny = 0; minP = {}
for c in cubes:
    imgs = [cid[gcube(gi, c)] for gi in range(NG)]; r = min(imgs); crep[c] = cubes[r]; cg0[c] = imgs.index(r)
for c in cubes:
    if crep[c] != c: continue
    stab = [gi for gi in range(NG) if gcube(gi, c) == c]; mp = np.min(np.stack([PmapC[gi] for gi in stab]), axis=0); minP[c] = mp
    u = np.unique(mp); col = np.full(NP, -1, dtype=np.int64); col[u] = ny + np.arange(len(u)); ycol[c] = col[mp]; ny += len(u)
def ycols_of(c):          # for the block c: the column of each of its 930 arrangements
    r = crep[c]; return ycol[r][PmapC[cg0[c]]]
# the windows: one of each class
rows, cols, vals, rhs = [], [], [], []; nrow = 0; nx = 0; obj = []
hcount = {}          # the number of windows (of all three ways, at all heights) that hold a cell of the cross-section's column
for cell in itertools.product(range(m), repeat=2):
    h = 0
    for a in range(3):
        e = ext(a); k = e[2]
        for i in range(2): k *= min(cell[i], m - e[i]) - max(cell[i] - e[i] + 1, 0) + 1
        h += k
    hcount[cell] = h
nrep = 0
for (a, w) in wins:
    imgs = [wid[gwin(gi, a, w)] for gi in range(NG)]
    if min(imgs) != wid[(a, w)]: continue
    nrep += 1; stab = [gi for gi in range(NG) if imgs[gi] == wid[(a, w)]]
    st = np.stack([FmapA[(gi, a)] for gi in stab]); mf = np.min(st, axis=0); ssize = np.sum(st == np.arange(NF)[None, :], axis=0)
    u = np.unique(mf); col = np.full(NF, -1, dtype=np.int64); col[u] = nx + np.arange(len(u)); xcol = col[mf]; nx += len(u)
    wts = np.array([1.0 / hcount[tuple(w[i] + d[i] for i in range(2))] for d in cellsA[a]])
    bits = ((masksA[a][:, None] >> np.arange(48, dtype=np.uint64)[None, :]) & np.uint64(1)).astype(np.float64); charge = bits @ wts
    o = np.zeros(len(u)); o[xcol - (nx - len(u))] = (float(NG) / ssize) * charge; obj.append(o)
    rows.append(np.full(NF, nrow, dtype=np.int64)); cols.append(xcol); vals.append(np.ones(NF)); rhs.append(np.array([1.0])); nrow += 1
    wide = [i for i in range(3) if i != a]
    for db in (0, 1):
        for dc in (0, 1):
            off = [0, 0, 0]; off[wide[0]] = db; off[wide[1]] = dc; c = tuple(w[i] + off[i] for i in range(2))          # the block's place; a step along the beam leaves it where it is
            sub = np.zeros(NF, dtype=np.uint64)
            for k, d in enumerate(cellsA[a]):
                q = tuple(d[i] - off[i] for i in range(3))
                if all(0 <= v <= 2 for v in q): sub |= ((masksA[a] >> np.uint64(k)) & np.uint64(1)) << np.uint64(idxC[q])
            P = np.searchsorted(masksC, sub); assert np.all(masksC[P] == sub)
            rows.append(nrow + P); cols.append(xcol); vals.append(np.ones(NF))
            rows.append(nrow + np.arange(NP)); cols.append(-1 - ycols_of(c)); vals.append(-np.ones(NP)); rhs.append(np.zeros(NP)); nrow += NP
cols = [np.where(c_ >= 0, c_, nx + (-1 - c_)) for c_ in cols]
A = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(nrow, nx + ny)).tocsr(); A.sum_duplicates()
cvec = np.concatenate([-np.concatenate(obj), np.zeros(ny)])
print('beam of %d by %d columns, long windows: %d window places in %d classes; %d classes of shares and %d of block shares; %d conditions, %d entries; built in %.0f s' % (m, m, len(wins), nrep, nx, ny, nrow, A.nnz, time.time() - t0), flush=True)
res = linprog(cvec, A_eq=A, b_eq=np.concatenate(rhs), bounds=(0, None), method=method)
print('beam of %d by %d columns: the programme of windows of 4 x 4 x 3 gives %.7f a layer (status %d); a seventh of a layer\'s cells %.7f; over: %.7f (an edge: %.7f); %.0f s' % (m, m, -res.fun, res.status, m * m / 7, -res.fun - m * m / 7, (-res.fun - m * m / 7) / 4, time.time() - t0), flush=True)
