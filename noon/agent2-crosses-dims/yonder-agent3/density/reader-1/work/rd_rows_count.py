# Reader: how large is the transfer problem?  Rows of a strip that repeats with period P along x, h layers.
import sys, time
import numpy as np
def rows(P, h):
    cells = [(x, z) for x in range(P) for z in range(1, h + 1)]
    n = len(cells)
    def cd(dx):
        dx = abs(dx) % P
        return min(dx, P - dx)
    conf = []
    near1 = []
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
for h in (3, 4, 5):
    for P in range(3, 11):
        t = time.time()
        cells, rs = rows(P, h)
        R = len(rs)
        if R > 60000:
            print('h', h, 'P', P, 'rows', R, '(too many, stop)'); break
        masks = np.array([m for m, nb in rs], dtype=np.uint64)
        nbs = np.array([nb for m, nb in rs], dtype=np.uint64)
        V = 0; E = 0
        for i in range(R):
            c = int(np.count_nonzero((nbs[i] & masks) == 0))
            V += c; E += c * c
        print('h', h, 'P', P, 'rows', R, 'states', V, 'sum of squares', E, 'sec %.1f' % (time.time() - t), flush=True)
