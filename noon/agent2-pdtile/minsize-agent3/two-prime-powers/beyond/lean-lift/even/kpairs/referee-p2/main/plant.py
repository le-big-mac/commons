# Planted cells (additive templates) for validation and for the search.
import random
def T(n): return tuple(tuple(r) for r in n)
def planted_cell(rnd, p, q, zero, rich=0.1, big=2):
    """numbers n[i][x] = |f_i + g_x| (+2 now and then) for small integer f, g of few values."""
    kind = rnd.choice(['f1', 'f1', 'g1', 'fg', 'fg', 'fg', 'ff', 'zero'])
    f = [0] * p; g = [0] * q
    if kind in ('f1', 'fg', 'ff'):
        a = rnd.choice([1, 2, 2, 2]); I = rnd.sample(range(p), rnd.choice([1, 1, 1, 2, p - 1]))
        for i in I: f[i] = a
        if kind == 'ff':
            i = rnd.randrange(p); f[i] = rnd.choice([-2, 2, 4])
    if kind in ('g1', 'fg'):
        t = rnd.choice([1, 2, -1, -2]); X = rnd.sample(range(q), rnd.choice([1, 1, 1, 2, q - 1]))
        for x in X: g[x] = t
    if rnd.random() < 0.3:
        s = rnd.choice([1, -1, 2, -2]); f = [v + s for v in f]; g = [v - s for v in g]
    n = [[abs(f[i] + g[x]) for x in range(q)] for i in range(p)]
    for i in range(p):
        for x in range(q):
            if rnd.random() < rich: n[i][x] += 2
            n[i][x] = min(n[i][x], 4)
    if zero: n[0][0] = 0
    if kind == 'zero' and not zero: n[rnd.randrange(p)][rnd.randrange(q)] = 2
    return T(n)
