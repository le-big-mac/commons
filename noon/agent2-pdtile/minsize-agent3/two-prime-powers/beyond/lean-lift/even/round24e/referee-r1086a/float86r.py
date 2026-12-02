# A second method for my multiset with III deg = 60576 (and for the text's with 60416): complex floating point,
# one primitive root for each divisor, two halves; NOT exact arithmetic; shares no code with rlib86.forms.
import sys, cmath
import numpy as np

CASES = {
    'mine': ([0, 0, 1, 81, 81, 162, 162, 245, 245, 730, 730, 730, 736, 738, 738, 1460, 1460, 1465, 2191, 2675, 2675, 2920, 2934, 2934], 3645),
    'text': ([0, 0, 81, 81, 162, 162, 245, 245, 730, 730, 730, 730, 738, 738, 1460, 1460, 1465, 1465, 2675, 2675, 2920, 2920, 2934, 2934], 3645),
}
for name, (B, n) in CASES.items():
    idx = np.arange(4096)
    S = np.stack([1 - 2 * ((idx >> i) & 1) for i in range(12)], axis=1).astype(np.float64)
    tot = (S.sum(axis=1)[None, :] + S.sum(axis=1)[:, None]).reshape(-1)
    F0 = tot == 0
    bad = np.zeros(1 << 24, dtype=bool)
    N = np.zeros(1 << 24, dtype=bool)
    III = np.zeros(1 << 24, dtype=bool)
    first = {}
    for d in [d for d in range(1, n + 1) if n % d == 0]:
        z = np.array([cmath.exp(2j * cmath.pi * (b % d) / d) for b in B])
        A = S @ z[:12]
        C = S @ z[12:]
        M = (np.abs(C[:, None] + A[None, :]) < 1e-8).reshape(-1)
        first[d] = int((M & ~bad).sum())
        bad |= M
        v = 0
        while d % 3 ** (v + 1) == 0:
            v += 1
        if v == 0:
            N |= M
        if v >= 2:                      # the split level of both multisets is 1
            III |= M
    print('%s: Z_%d: bad %d, sum 0 %d, N-prime %d, III outside sum 0 %d, III deg %d (floating point)' % (
        name, n, int(bad.sum()), int(F0.sum()), int((N & ~F0).sum()), int((III & ~F0).sum()), int((III & ~F0 & ~N).sum())))
    print('   first bad at the divisor: ' + ', '.join('%d: %d' % (d, c) for d, c in first.items() if c))
