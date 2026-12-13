# Reader: when rd_transfer.py does not come to rest, find the closed walk that pushes phi up, write it out as an
# arrangement on a block of P by L columns, and recount it from the definition.
# usage: rd_cycle.py h P w1,..,wh A B PASSES
#   claim under test: (sum of w_z over the centres of a block) <= (B/A) * (number of columns), for every arrangement that repeats
import os, sys, time
from fractions import Fraction
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rd_transfer import rows

def td(p, q, P, Q):
    dx = abs(p[0] - q[0]); dx = min(dx, P - dx)
    dy = abs(p[1] - q[1]); dy = min(dy, Q - dy)
    return dx + dy + abs(p[2] - q[2])

def main():
    h = int(sys.argv[1]); P = int(sys.argv[2]); w = [int(t) for t in sys.argv[3].split(',')]
    A, B, passes_max = int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    assert len(w) == h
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
    I = np.concatenate(N); J = np.repeat(np.arange(R, dtype=np.int64), sizes)
    keys = J * R + I
    tgt = np.searchsorted(keys, I * R + J)
    assert np.all(keys[tgt] == I * R + J)
    phi = np.zeros(V, dtype=np.int64)
    pred = -np.ones(V, dtype=np.int64)
    print('h', h, 'P', P, 'weights', w, 'claim: at most %d/%d a column' % (B, A), 'rows', R, 'states', V, flush=True)
    passes = 0
    while passes < passes_max:
        passes += 1
        changed = 0
        for j in range(R):
            a, b = int(off[j]), int(off[j + 1])
            ph = phi[a:b]
            mk = masks[N[j]]
            # plain form: every pair (r, t) at once (small cases only)
            D = (mk[:, None] & mk[None, :]) == 0            # D[r, t]
            M = np.where(D, ph[:, None], np.int64(-10 ** 15))
            arg = M.argmax(axis=0)
            best = M[arg, np.arange(b - a)]
            cand = best + stepw[N[j]]
            idx = tgt[a:b]
            up = cand > phi[idx]
            if up.any():
                changed += int(up.sum())
                phi[idx[up]] = cand[up]
                pred[idx[up]] = a + arg[up]
        if changed == 0:
            print('at rest after', passes, 'passes: no closed walk above the claim'); return
    print('not at rest after', passes, 'passes; largest phi', int(phi.max()))
    # walk the pointers back from the state with the largest phi until a state comes twice
    s = int(phi.argmax())
    seen = {}
    walk = []
    while s not in seen:
        if s < 0:
            print('the pointers end; no closed walk found this way'); return
        seen[s] = len(walk); walk.append(s)
        s = int(pred[s])
    cyc = walk[seen[s]:][::-1]                # in forward order
    L = len(cyc)
    # the state at flat place s is the pair (I[s], J[s]); its second row J[s] is the row laid by the step into it
    seq = [int(J[t]) for t in cyc]
    # recount from the definition: rows y = 0..L-1, wrapping
    C = []
    for y, r in enumerate(seq):
        m = int(masks[r])
        for i, (x, z) in enumerate(cells):
            if m >> i & 1:
                C.append((x, y, z))
    if L < 3:
        print('closed walk of', L, 'steps: too short to be read as a block'); return
    close = sum(1 for i in range(len(C)) for j in range(i) if td(C[i], C[j], P, L) < 3)
    val = sum(w[c[2] - 1] for c in C)
    bl = [sum(1 for c in C if c[2] == z) for z in range(1, h + 1)]
    lim = Fraction(B * P * L, A)
    print('closed walk of', L, 'steps = an arrangement on', P, 'by', L, 'columns:', len(C), 'centres, by layer', bl,
          '; pairs fewer than 3 steps apart (with wrapping):', close)
    print('sum of w_z over its centres:', val, '; the claim allows', lim, '=', float(lim), ':', 'ABOVE THE CLAIM' if val > lim else 'not above')
    print('a column:', Fraction(val, P * L), '=', float(Fraction(val, P * L)), 'against', Fraction(B, A), '=', B / A)
    print('rows from the top (y = %d first), a column as the layer of its centre:' % (L - 1))
    for y in range(L - 1, -1, -1):
        print('    ' + ' '.join((''.join(str(z) for z in range(1, h + 1) if (x, y, z) in C) or '.') for x in range(P)))
    print('centres (x, y, z):', C)

main()
