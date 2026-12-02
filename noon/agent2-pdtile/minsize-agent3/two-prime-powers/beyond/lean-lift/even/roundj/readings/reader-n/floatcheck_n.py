"""Reader of the numbers: a second road for the three counts, in floating point (a cross-check, not the count).
For m = 18 and m = 20 the sum is evaluated at EVERY n-th root of unity (all n of them, the definition as it stands);
for m = 22 at one primitive d-th root for each divisor d of n.  A signing is taken as bad if |sum| < 1e-9; the
smallest |sum| above that is printed (it must be far from 1e-9), and the set is held against the exact one."""
import sys, numpy as np
from badcount_n import cut_boxes, divisors, sign_table

boxes = cut_boxes()
for m in (18, 20, 22):
    B, n, _ = boxes[m]; h = m // 2; g = m - h
    Slo = sign_table(h).astype(np.float64); Shi = sign_table(g).astype(np.float64)
    ks = range(n) if m < 22 else [n // d for d in divisors(n)]
    bad = np.zeros((1 << g, 1 << h), dtype=bool); least = np.inf
    b = np.array(B, dtype=np.int64)
    for k in ks:
        z = np.exp(2j * np.pi * ((k * b) % n) / n)
        lo = z[:h] @ Slo; hi = z[h:] @ Shi
        a = np.abs(hi[:, None] + lo[None, :])
        zero = a < 1e-9
        bad |= zero
        rest = a[~zero]
        if rest.size: least = min(least, float(rest.min()))
    bad = bad.reshape(-1)
    exact = np.unpackbits(np.load('bad%d.npy' % m))[:1 << m].astype(bool)
    print('m = %d on Z_%d: %d roots of unity tried; bad in floating point: %d; the same set as the exact count: %s; least |sum| that is not counted as 0: %.3e'
          % (m, n, len(ks), int(bad.sum()), bool(np.array_equal(bad, exact)), least))
    sys.stdout.flush()
