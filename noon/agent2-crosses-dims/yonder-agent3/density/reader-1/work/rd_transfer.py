# Reader's exact search for a counterexample, without a solver and for EVERY period along y at once.
#
# An arrangement of the slab of h layers that repeats with period P along x (P >= 3) is a two-way infinite
# sequence of rows; a row is a set of cells (x, z), x in Z_P, 1 <= z <= h.  The rule "three or more steps apart" says:
#   in one row:            cyc(dx) + |dz| >= 3
#   rows next to each other: cyc(dx) + |dz| >= 2
#   rows two apart:          no common cell
#   rows three or more apart: nothing.
# States: pairs (r, s) of rows that may stand next to each other.  Step (r, s) -> (s, t) if s, t may stand next to each
# other and r, t have no common cell; the step's weight is  A * (weight of row t) - B * P.
# An arrangement with periods P and Q is a closed walk of Q steps; its weight is A * W - B * P * Q, W the weight
# over a block.  So "W <= (B/A) * P * Q for every Q" holds if and only if no closed walk has weight > 0.
# The program looks for whole numbers phi(state) with phi(s,t) >= phi(r,s) + weight for every step (start: all 0,
# raise until nothing changes).  If it comes to rest, such numbers exist and no closed walk is positive: the bound
# holds for this P and every Q (and the last pass is the check of the certificate).  If a positive closed walk
# exists it never comes to rest (phi grows for ever).
#
# usage: rd_transfer.py h P WHICH [A B] [maxpasses]
#   WHICH = T1: weight 1 a centre; bound h/7 a column              (A, B) = (7, h)
#           T2: weight = number of cells of the centre's cross in the slab;      bound h - 2/7   (7, 7h - 2)
#           T3: weight = number of cells of the cross in layers 1 to 3;          bound 3 - 1/7   (7, 20)
#           L3: weight 3, 2, 1 in layers 1, 2, 3 (three layers; the "lopsided" bound of section 6): bound 6/7  (7, 6)
import sys, time
import numpy as np

def cross_in_slab(z, h):
    """the layers of the cells of the cross of a centre in layer z of the slab of h layers, as a list (with repeats)"""
    out = [z, z, z, z, z]            # the centre and its four neighbours in the layer
    if z - 1 >= 1: out.append(z - 1)
    if z + 1 <= h: out.append(z + 1)
    return out

def layer_weights(which, h):
    if which == 'T1':
        return [1] * h, 7, h
    if which == 'T2':
        return [len(cross_in_slab(z, h)) for z in range(1, h + 1)], 7, 7 * h - 2
    if which == 'T3':
        assert h >= 4
        return [sum(1 for t in cross_in_slab(z, h) if t <= 3) for z in range(1, h + 1)], 7, 20
    if which == 'L3':
        assert h == 3
        return [3, 2, 1], 7, 6
    if which == 'T4':      # second look: Theorem 4: (covered cells of layers 1 to 3) + (centres of layer 1) <= 3 a column
        assert h >= 4
        return [sum(1 for t in cross_in_slab(z, h) if t <= 3) + (1 if z == 1 else 0) for z in range(1, h + 1)], 1, 3
    if which == 'D5':      # second look: what table D5 says: (covered cells of layers 1 to 4) + (centres of layer 1) <= 4 a column
        assert h >= 5
        return [sum(1 for t in cross_in_slab(z, h) if t <= 4) + (1 if z == 1 else 0) for z in range(1, h + 1)], 1, 4
    if which == 'T1F':     # second look: Theorem 1 in the form of section 5a: uncovered cells >= centres of layer 1 + centres of layer h
        assert h >= 2      # i.e. (covered cells) + a_1 + a_h <= h a column
        return [len(cross_in_slab(z, h)) + (1 if z == 1 else 0) + (1 if z == h else 0) for z in range(1, h + 1)], 1, h
    raise SystemExit('which?')

def rows(P, h):
    cells = [(x, z) for x in range(P) for z in range(1, h + 1)]
    n = len(cells)
    def cd(dx):
        dx = abs(dx) % P
        return min(dx, P - dx)
    conf = []; near1 = []
    for i, (x, z) in enumerate(cells):
        m = 0; m1 = 0
        for j, (u, t) in enumerate(cells):
            d = cd(x - u) + abs(z - t)
            if j < i and d <= 2: m |= 1 << j
            if d <= 1: m1 |= 1 << j
        conf.append(m); near1.append(m1)
    out = []
    stack = [(0, 0, 0)]
    while stack:
        i, mask, nb = stack.pop()
        if i == n:
            out.append((mask, nb)); continue
        stack.append((i + 1, mask, nb))
        if conf[i] & mask == 0:
            stack.append((i + 1, mask | (1 << i), nb | near1[i]))
    return cells, out

def main():
    h = int(sys.argv[1]); P = int(sys.argv[2]); which = sys.argv[3]
    assert P >= 3
    w, A, B = layer_weights(which, h)
    rest = sys.argv[4:]
    if len(rest) >= 2:
        A, B = int(rest[0]), int(rest[1])
    maxpasses = int(rest[2]) if len(rest) >= 3 else 3000
    t0 = time.time()
    cells, rs = rows(P, h)
    R = len(rs)
    masks = np.array([m for m, nb in rs], dtype=np.uint64)
    nbs = np.array([nb for m, nb in rs], dtype=np.uint64)
    roww = np.array([sum(w[cells[i][1] - 1] for i in range(len(cells)) if m >> i & 1) for m, nb in rs], dtype=np.int64)
    stepw = A * roww - B * P
    N = [np.nonzero((nbs[j] & masks) == 0)[0].astype(np.int64) for j in range(R)]
    sizes = np.array([len(x) for x in N], dtype=np.int64)
    off = np.concatenate(([0], np.cumsum(sizes)))
    V = int(off[-1])
    I = np.concatenate(N)                       # first row of the pair
    J = np.repeat(np.arange(R, dtype=np.int64), sizes)   # second row of the pair
    keys = J * R + I                            # rising along the flat order
    assert np.all(np.diff(keys) > 0)
    tgt = np.searchsorted(keys, I * R + J)      # the flat place of the pair turned round
    assert np.all(keys[tgt] == I * R + J)       # being next to each other is two-sided
    del keys, I, J
    phi = np.zeros(V, dtype=np.int64)
    print('h', h, 'P', P, which, 'layer weights', w, 'bound %d/%d a column' % (B, A), 'rows', R, 'states', V, flush=True)
    order_j = np.argsort(-sizes)                # any order will do
    passes = 0
    while True:
        passes += 1
        changed = 0
        for j in order_j:
            a, b = int(off[j]), int(off[j + 1])
            nj = b - a
            ph = phi[a:b]
            Nj = N[j]
            mk = masks[Nj]
            ordr = np.argsort(-ph, kind='stable')
            mk_sorted = mk[ordr]; ph_sorted = ph[ordr]
            best = np.empty(nj, dtype=np.int64)
            rem = np.arange(nj)
            start = 0; blk = 32
            while len(rem):
                assert start < nj               # the empty row is among them, so every t finds an r
                rr = slice(start, min(nj, start + blk))
                # keep the matrix small
                step = max(1, 4000000 // max(1, rr.stop - rr.start))
                newrem = []
                for c0 in range(0, len(rem), step):
                    cols = rem[c0:c0 + step]
                    D = (mk_sorted[rr][:, None] & mk[cols][None, :]) == 0
                    found = D.any(axis=0)
                    first = D.argmax(axis=0)
                    best[cols[found]] = ph_sorted[rr][first[found]]
                    newrem.append(cols[~found])
                rem = np.concatenate(newrem) if newrem else np.empty(0, dtype=np.int64)
                start = rr.stop; blk *= 4
            cand = best + stepw[Nj]
            idx = tgt[a:b]
            cur = phi[idx]
            up = cand > cur
            if up.any():
                changed += int(up.sum())
                phi[idx[up]] = cand[up]
        mx = int(phi.max())
        print('  pass', passes, 'raised', changed, 'largest phi', mx, 'sec %.0f' % (time.time() - t0), flush=True)
        if changed == 0:
            print('RESULT h', h, 'P', P, which, 'bound %d/%d' % (B, A), ': AT REST after', passes,
                  'passes: no arrangement with period', P, 'along x and any period along y is above the bound')
            break
        if passes >= maxpasses:
            print('RESULT h', h, 'P', P, which, 'bound %d/%d' % (B, A), ': NOT AT REST after', passes, 'passes (largest phi', mx, ')')
            break

if __name__ == '__main__':
    main()
