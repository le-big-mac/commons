# test of my counter against the definition in floating point on small multisets, and against planted cases
import numpy as np, cmath, random, sys
import refcnt as rc
random.seed(5)
npairs = 0; nbad = 0
for trial in range(60):
    n = random.choice([15, 45, 75, 105, 225, 315, 135, 175, 525, 35, 63, 27, 25, 49, 1155, 3465])
    m = random.choice([6, 8, 9, 10])
    el = [random.randrange(n) for _ in range(m)]
    if trial % 3 == 0:  # pairs
        el = [random.randrange(n) for _ in range(m // 2)] * 2
        m = len(el)
    S = rc.signs(m).astype(float)
    for d in rc.divisors(n):
        z = np.array([cmath.exp(2j * cmath.pi * (b % d) / d) for b in el])
        val = np.abs(S @ z) < 1e-9
        ex = rc.bad_direct(el, d)
        h1 = m // 2
        tb = rc.bad_table(el, d, h1)
        # code of the whole signing: low h1 bits = first half
        full = np.zeros(1 << m, dtype=bool)
        c = np.arange(1 << m)
        full = tb[c & ((1 << h1) - 1), c >> h1]
        assert (val == ex).all(), (n, el, d)
        assert (full == ex).all(), (n, el, d)
        npairs += 1 << m; nbad += int(ex.sum())
print('counter against the floating-point definition: (signing, divisor) pairs', npairs, 'bad', nbad, ': all agree (direct form and two-halves form)')
