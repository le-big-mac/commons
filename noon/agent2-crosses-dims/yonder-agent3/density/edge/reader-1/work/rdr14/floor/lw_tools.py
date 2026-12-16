"""agent3, 15 Dec 2026.  HOME ONLY.  Shared pieces for the work on long windows (4 x 4 x 3 cells) laid on top of the
stationary numbers for windows of 3 x 3 x 3 cells (the sixth addendum's files).
 - the 930 arrangements of a block of 3 x 3 x 3 cells, as whole numbers with the bit 9x + 3y + z for the cell
   (x, y, z), sorted (the order of the long-window files of the sixth addendum);
 - the 90,372 arrangements of a long window lying in each of the three ways, likewise (bit = the cell's rank among
   the window's cells sorted as triples);
 - pair_values(FILE): from a stationary file, for every class w the value v_w(f) of each of the 930 arrangements,
   in whole numbers, by the words of Lemma 2 (the same reckoning as stationary_check_c.py);
 - mirror_map(axes): where each of the 930 arrangements goes when the block is mirrored along the given axes."""
import json, itertools, numpy as np
cube = sorted(itertools.product(range(3), repeat=3)); idxC = {c: k for k, c in enumerate(cube)}; assert all(idxC[c] == 9 * c[0] + 3 * c[1] + c[2] for c in cube)
def arrangements(cells):
    n = len(cells); confmask = [sum(1 << j for j in range(i) if sum(abs(a - b) for a, b in zip(cells[i], cells[j])) <= 2) for i in range(n)]
    out = []; stack = [(0, 0)]
    while stack:
        i, mask = stack.pop()
        if i == n: out.append(mask); continue
        stack.append((i + 1, mask))
        if not (mask & confmask[i]): stack.append((i + 1, mask | (1 << i)))
    return np.array(sorted(out), dtype=np.uint64)
masksC = arrangements(cube); NP = len(masksC); assert NP == 930
ARRC = [tuple(cube[k] for k in range(27) if (int(m) >> k) & 1) for m in masksC]          # each arrangement as its cells
ext = lambda a: tuple(3 if i == a else 4 for i in range(3))
cellsA = {a: sorted(itertools.product(*[range(e) for e in ext(a)])) for a in range(3)}; idxA = {a: {c: k for k, c in enumerate(cellsA[a])} for a in range(3)}
_masksA = {}
def masksA(a):
    if a not in _masksA: _masksA[a] = arrangements(cellsA[a]); assert len(_masksA[a]) == 90372
    return _masksA[a]
NF = 90372
def permute(masks, perm, sorted_target):          # the places, in sorted_target, of the arrangements with their cells moved by perm (cell i goes to cell perm[i])
    out = np.zeros(len(masks), dtype=np.uint64)
    for i, j in enumerate(perm): out |= ((masks >> np.uint64(i)) & np.uint64(1)) << np.uint64(j)
    pos = np.searchsorted(sorted_target, out); assert np.all(sorted_target[pos] == out); return pos.astype(np.int64)
def mirror_map(axes):
    return permute(masksC, [idxC[tuple((2 - c[i]) if i in axes else c[i] for i in range(3))] for c in cube], masksC)
def sub_block(a, off):          # for a long window lying the way a: the place among the 930 of the part of each of its arrangements in the block with corner off
    m = masksA(a); sub = np.zeros(len(m), dtype=np.uint64)
    for k, d in enumerate(cellsA[a]):
        q = tuple(d[i] - off[i] for i in range(3))
        if all(0 <= v <= 2 for v in q): sub |= ((m >> np.uint64(k)) & np.uint64(1)) << np.uint64(idxC[q])
    P = np.searchsorted(masksC, sub); assert np.all(masksC[P] == sub); return P.astype(np.int64)
def block_offsets(a):          # the corners of the four blocks of a long window lying the way a
    wide = [i for i in range(3) if i != a]; out = []
    for db in (0, 1):
        for dc in (0, 1):
            off = [0, 0, 0]; off[wide[0]] = db; off[wide[1]] = dc; out.append(tuple(off))
    return out
def pair_values(path):
    d = json.load(open(path)); D, K = d['D'], d['K']; I = D + 1; assert isinstance(K, int) and K > 0 and K % 216 == 0 and isinstance(D, int) and D >= 1
    num = lambda c: 9 * c[0] + 3 * c[1] + c[2]
    first = lambda f, a: tuple(sorted(num(c) for c in f if c[a] >= 1)); second = lambda f, a: tuple(sorted(num(tuple(c[i] + (i == a) for i in range(3))) for c in f if c[a] <= 1))
    order = {}
    for a in range(3):
        pats = sorted(set(first(f, a) for f in ARRC)); assert len(pats) == 133 and set(second(f, a) for f in ARRC) == set(pats); order[a] = {p: q for q, p in enumerate(pats)}
    Z = {}
    for w, a, zs in d['Z']:
        w = tuple(w); assert len(zs) == 133 and all(isinstance(v, int) for v in zs) and (w, a) not in Z; Z[(w, a)] = zs
    V = {}
    for w in itertools.product(range(D + 2), repeat=3):
        vals = []
        for f in ARRC:
            v = 0
            for c in f:
                part = 1
                for a in range(3): part *= 6 // (3 if w[a] == I else min(w[a] + c[a], 2) + 1)
                v += (K // 216) * part
            for a in range(3):
                wout = w if w[a] < D else tuple(I if i == a else w[i] for i in range(3)); v -= Z[(wout, a)][order[a][first(f, a)]]
                if w[a] >= 1:
                    win = w if w[a] == I else tuple(w[i] - (i == a) for i in range(3)); v += Z[(win, a)][order[a][second(f, a)]]
            vals.append(v)
        V[w] = vals
    return D, K, V
