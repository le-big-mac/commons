# Reader: size of the transfer problem for a beam m x n (layers as rows of the transfer).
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
    stack = [(0, 0, 0)]
    while stack:
        i, mask, nb = stack.pop()
        if i == N:
            out.append((mask, nb)); continue
        stack.append((i + 1, mask, nb))
        if conf[i] & mask == 0:
            stack.append((i + 1, mask | (1 << i), nb | near1[i]))
    return cells, out
for (m, n) in [(3, 3), (4, 4), (5, 5), (5, 6), (6, 6)]:
    t = time.time()
    cells, rs = layers(m, n)
    R = len(rs)
    masks = np.array([a for a, b in rs], dtype=np.uint64); nbs = np.array([b for a, b in rs], dtype=np.uint64)
    V = 0
    if R <= 200000:
        for i in range(R):
            V += int(np.count_nonzero((nbs[i] & masks) == 0))
    print('beam', m, 'x', n, ': layers', R, 'states', V if R <= 200000 else 'not counted', 'sec %.1f' % (time.time() - t), flush=True)
