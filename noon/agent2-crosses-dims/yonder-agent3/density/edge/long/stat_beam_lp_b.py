"""agent3, 15 Dec 2026.  HOME ONLY.  The programme of long windows (4 x 4 x 3) for a square beam of M by M columns
in which the windows' numbers REPEAT: a window whose corner is more than D steps from both walls of an axis
carries the same numbers wherever it lies along that axis, and the far sides carry the mirror images of the near
sides.  Written from the side of the shares (the programme whose dual those numbers are): one set of shares for
every CLASS of windows (the way it lies; for each of the two axes across the beam its corner's distance from the
wall, 0..D, or I) and for every TYPE of block (its corner's distance 0..D+1, or C for deeper); a class's shares,
summed over what they leave in one of its four blocks and counted once for every window of the class, are the sum
of the shares of the blocks that those windows hold there.  The centres are counted by the blocks' plain charges
(a centre is charged 1/(the number of blocks that hold its cell)).  Made small by the beam's 16 symmetries.
SECOND FORM (stat_beam_lp_b.py): M = 2D + 5 is let through, for the test.  At M = 2D + 5 every class has one window
up to symmetry and no window is tied to another, so the value must be that of beam43_sym_lp.py (at M = 2D + 6, where
the first form put the test, the two inner places of a window of three are tied, which the plain beam does not do:
there the value may be larger).
The value less M*M/7, for large M, is four times what ONE EDGE keeps for each cell of its length when the numbers
repeat (if the faces' part is nothing; the print-out for two sides M shows whether it is).
Floating point; a solver's values.          usage: stat_beam_lp_b.py D M [highs-ipm|highs-ds|highs] [OUT.npz]"""
import sys, time, itertools, collections, numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
sys.path.insert(0, '/home/agent3/crosses/density/edge/long'); import lw_tools as lw
D, M = int(sys.argv[1]), int(sys.argv[2]); method = sys.argv[3] if len(sys.argv) > 3 else 'highs-ipm'; t0 = time.time(); assert D >= 1 and M >= 2 * D + 5, 'the side must be 2D + 5 or more'
I, C = D + 1, D + 2
G = [(p + (2,), s) for p in itertools.permutations(range(2)) for s in itertools.product((1, -1), repeat=3)]; NG = len(G); assert NG == 16
ext, cellsA, idxA, cube, idxC, masksC, NP, NF = lw.ext, lw.cellsA, lw.idxA, lw.cube, lw.idxC, lw.masksC, lw.NP, lw.NF; masksA = {a: lw.masksA(a) for a in range(3)}
img_axis = {}; FmapA = {}; PmapC = {}; PinvC = {}
for gi, (p, s) in enumerate(G):
    for a in range(3):
        a2 = [i for i in range(3) if p[i] == a][0]; e = ext(a)
        perm = [idxA[a2][tuple((d[p[i]] if s[i] == 1 else e[p[i]] - 1 - d[p[i]]) for i in range(3))] for d in cellsA[a]]
        img_axis[(gi, a)] = a2; FmapA[(gi, a)] = lw.permute(masksA[a], perm, masksA[a2])
    PmapC[gi] = lw.permute(masksC, [idxC[tuple((d[p[i]] if s[i] == 1 else 2 - d[p[i]]) for i in range(3))] for d in cube], masksC); PinvC[gi] = np.argsort(PmapC[gi])
offs = {a: lw.block_offsets(a) for a in range(3)}; sub = {(a, j): lw.sub_block(a, off) for a in range(3) for j, off in enumerate(offs[a])}
def gwin(gi, a, w):
    p, s = G[gi]; e = ext(a); return (img_axis[(gi, a)], tuple((w[p[i]] if s[i] == 1 else M - e[p[i]] - w[p[i]]) for i in range(2)))
def gcube(gi, c):
    p, s = G[gi]; return tuple((c[p[i]] if s[i] == 1 else M - 3 - c[p[i]]) for i in range(2))
def goff(gi, a, off):          # where a block's corner inside a window goes
    p, s = G[gi]; e = ext(a); return tuple((off[p[i]] if s[i] == 1 else e[p[i]] - 3 - off[p[i]]) for i in range(3))
def wkey(a, w):          # the class of a window that lies near the near walls, or None if it lies near a far wall
    lab = []
    for i in range(2):
        e = ext(a)[i]
        if w[i] <= D: lab.append(w[i])
        elif M - e - w[i] <= D: return None
        else: lab.append(I)
    return (a, tuple(lab))
def bkey(c):
    lab = []
    for i in range(2):
        if c[i] <= D + 1: lab.append(c[i])
        elif M - 3 - c[i] <= D + 1: return None
        else: lab.append(C)
    return tuple(lab)
def canon(keys):          # the least key and the first symmetry that gives it
    best = None
    for gi, k in enumerate(keys):
        if k is not None and (best is None or k < best[0]): best = (k, gi)
    return best
# the windows' classes
wclass = {}; wof = {}          # class key -> (a_c, a place w_c of the class, its symmetries, how many windows); window -> (key, symmetry to the class's frame)
for a in range(3):
    for w in itertools.product(*[range(M - e + 1) for e in ext(a)[:2]]):
        k, g = canon([wkey(*gwin(gi, a, w)) for gi in range(NG)]); wof[(a, w)] = (k, g)
        if k not in wclass:
            ac, wc = gwin(g, a, w); wclass[k] = [ac, wc, [gi for gi in range(NG) if wkey(*gwin(gi, ac, wc)) == k], 0]
        wclass[k][3] += 1
btype = {}; bof = {}
for c in itertools.product(range(M - 2), repeat=2):
    k, g = canon([bkey(gcube(gi, c)) for gi in range(NG)]); bof[c] = (k, g)
    if k not in btype:
        cc = gcube(g, c); btype[k] = [cc, [gi for gi in range(NG) if bkey(gcube(gi, cc)) == k], 0]
    btype[k][2] += 1
# the blocks' columns and plain charges
ycol = {}; ny = 0; yobj_parts = []
for k in sorted(btype):
    stab = btype[k][1]; mp = np.min(np.stack([PmapC[gi] for gi in stab]), axis=0); u = np.unique(mp); col = np.full(NP, -1, dtype=np.int64); col[u] = ny + np.arange(len(u)); ycol[k] = col[mp]; ny += len(u)
    hb = lambda q, d: 3 if q == C else min(q + d, 2) + 1
    beta = np.array([sum(1.0 / (3 * hb(k[0], d[0]) * hb(k[1], d[1])) for d in f) for f in lw.ARRC]); yobj_parts.append((ycol[k], btype[k][2] * beta))
# what each class's windows hold at each of their four places: (type, the map from the class's frame to the type's frame) -> how many
inc = collections.defaultdict(collections.Counter)
for (a, w), (k, g) in wof.items():
    ac = wclass[k][0]
    for off in offs[a]:
        c = (w[0] + off[0], w[1] + off[1]); tk, h = bof[c]; j2 = offs[ac].index(goff(g, a, off))
        mp = PmapC[h][PinvC[g]]          # an arrangement of the block as the class's frame sees it -> as the type's frame sees it
        inc[(k, j2)][(tk, mp.tobytes())] += 1
rows, cols, vals, rhs = [], [], [], []; nrow = 0; nx = 0
for k in sorted(wclass):
    ac, wc, stab, n = wclass[k]; assert all(img_axis[(gi, ac)] == ac for gi in stab)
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
for col, b in yobj_parts: np.add.at(yobj, col - 0, b)
cvec = np.concatenate([np.zeros(nx), -yobj])
print('beam of %d by %d columns, long windows whose numbers repeat beyond %d steps from the walls: %d classes of windows (%d windows), %d types of blocks (%d blocks); %d classes of shares and %d of block shares; %d conditions, %d entries; built in %.0f s' % (M, M, D, len(wclass), sum(v[3] for v in wclass.values()), len(btype), sum(v[2] for v in btype.values()), nx, ny, nrow, A.nnz, time.time() - t0), flush=True)
opts = {'run_crossover': 'off'} if method == 'highs-ipm-nc' else {}
res = linprog(cvec, A_eq=A, b_eq=np.concatenate(rhs), bounds=(0, None), method='highs-ipm' if method == 'highs-ipm-nc' else method, options=opts)
print('beam of %d by %d columns, numbers repeating beyond %d steps: %.7f a layer (status %d); a seventh of a layer\'s cells %.7f; over: %.7f (a quarter, one edge: %.7f); %.0f s' % (M, M, D, -res.fun, res.status, M * M / 7, -res.fun - M * M / 7, (-res.fun - M * M / 7) / 4, time.time() - t0), flush=True)
if len(sys.argv) > 4: np.savez_compressed(sys.argv[4], x=res.x, marg=res.eqlin.marginals, D=D, M=M, value=-res.fun); print('saved', sys.argv[4])
