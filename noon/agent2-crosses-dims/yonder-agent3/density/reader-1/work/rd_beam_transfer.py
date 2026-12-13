# Reader, second look: the beam m x n x Z (two sides fixed, the third unbounded), exactly and without a solver.
# A layer is a set of cells of the m x n rectangle, pairwise three or more steps apart; layers next to each other:
# two or more steps apart in the rectangle; layers two apart: no common cell.  States: pairs of layers that may lie
# next to each other; a step lays one more layer and weighs  7 * (its centres) - m * n.
# Whole numbers phi(state) with phi(s,t) >= phi(r,s) + weight for every step (start: all 0, raise until nothing
# changes).  If it comes to rest: (a) no arrangement of the beam that repeats has more than mn/7 centres a layer;
# (b) every walk has weight at most the largest phi, so EVERY box m x n x h, whatever h, holds at most
# m*n*h/7 + (largest phi)/7 cells three steps apart: the surplus stays bounded as h grows.
# If a closed walk is positive it never comes to rest and the surplus of the boxes m x n x h grows with h.
# usage: rd_beam_transfer.py m n [maxpasses [A B]]     with A, B: the step weighs A * (its centres) - B, to try the bound B/A a layer
import sys, time
import numpy as np

def layers(m, n):
    cells = [(x, y) for x in range(m) for y in range(n)]
    N = len(cells)
    conf = []; near1 = []
    for i, (x, y) in enumerate(cells):
        c = 0; c1 = 0
        for j, (u, v) in enumerate(cells):
            d = abs(x - u) + abs(y - v)
            if j < i and d <= 2: c |= 1 << j
            if d <= 1: c1 |= 1 << j
        conf.append(c); near1.append(c1)
    out = []
    stack = [(0, 0, 0, 0)]
    while stack:
        i, mask, nb, cnt = stack.pop()
        if i == N:
            out.append((mask, nb, cnt)); continue
        stack.append((i + 1, mask, nb, cnt))
        if conf[i] & mask == 0:
            stack.append((i + 1, mask | (1 << i), nb | near1[i], cnt + 1))
    return cells, out

def main():
    m, n = int(sys.argv[1]), int(sys.argv[2])
    maxpasses = int(sys.argv[3]) if len(sys.argv) > 3 else 400
    t0 = time.time()
    cells, rs = layers(m, n)
    R = len(rs)
    masks = np.array([a for a, b, c in rs], dtype=np.uint64)
    nbs = np.array([b for a, b, c in rs], dtype=np.uint64)
    cnt = np.array([c for a, b, c in rs], dtype=np.int64)
    A, B = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (7, m * n)
    stepw = (A * cnt - B).astype(np.int32)
    N = [np.nonzero((nbs[j] & masks) == 0)[0].astype(np.int32) for j in range(R)]
    sizes = np.array([len(x) for x in N], dtype=np.int64)
    off = np.concatenate(([0], np.cumsum(sizes)))
    V = int(off[-1])
    I = np.concatenate(N)
    J = np.repeat(np.arange(R, dtype=np.int32), sizes)
    keys = J.astype(np.int64) * R + I
    assert np.all(np.diff(keys) > 0)
    q = I.astype(np.int64) * R + J
    tgt = np.searchsorted(keys, q).astype(np.int32)
    assert np.all(keys[tgt] == q)
    del keys, q, I, J
    phi = np.zeros(V, dtype=np.int32)
    print('beam', m, 'x', n, ': bound tried %d/%d a layer;' % (B, A), 'layers', R, 'states', V, '; most centres in a layer', int(cnt.max()), 'sec %.0f' % (time.time() - t0), flush=True)
    passes = 0
    while True:
        passes += 1
        changed = 0
        for j in range(R):
            a, b = int(off[j]), int(off[j + 1])
            nj = b - a
            ph = phi[a:b]
            Nj = N[j]
            mk = masks[Nj]
            ordr = np.argsort(-ph, kind='stable')
            mk_sorted = mk[ordr]; ph_sorted = ph[ordr]
            best = np.empty(nj, dtype=np.int32)
            rem = np.arange(nj)
            start = 0; blk = 32
            while len(rem):
                assert start < nj
                rr = slice(start, min(nj, start + blk))
                step = max(1, 4000000 // max(1, rr.stop - rr.start))
                newrem = []
                for c0 in range(0, len(rem), step):
                    cols = rem[c0:c0 + step]
                    Dm = (mk_sorted[rr][:, None] & mk[cols][None, :]) == 0
                    found = Dm.any(axis=0)
                    first = Dm.argmax(axis=0)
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
            print('RESULT beam %d x %d: AT REST after %d passes: no arrangement that repeats along the beam has more than %d/%d centres a layer; '
                  'and every box %d x %d x h holds at most %d*h/%d + %d/%d cells three steps apart, whatever h' % (m, n, passes, B, A, m, n, B, A, mx, A))
            break
        if passes >= maxpasses:
            print('RESULT beam %d x %d, bound %d/%d: NOT AT REST after %d passes (largest phi %d)' % (m, n, B, A, passes, mx))
            break

main()
