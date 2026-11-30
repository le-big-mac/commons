# A second, independent way for small cases only (a TEST, not exact): evaluate the signed sum at exp(2 pi i / d) in
# complex floating point for every divisor d and call it zero below 1e-7.  Used to validate gramcount.py.
# usage: floatcheck.py LABEL n b1,b2,...
import sys, time
import numpy as np
from gramcount import divisors, signings

label = sys.argv[1]
n = int(sys.argv[2])
B = [int(x) for x in sys.argv[3].split(',')]
m = len(B)
t0 = time.time()
tot = 0
gap = 1e9
for lo in range(0, 1 << m, 1 << 16):
    hi = min(1 << m, lo + (1 << 16))
    S = signings(m, lo, hi).astype(np.float64)
    bad = np.zeros(hi - lo, dtype=bool)
    for d in divisors(n):
        w = np.exp(2j * np.pi * (np.array(B) % d) / d)
        a = np.abs(S @ w)
        bad |= a < 1e-7
        nz = a[a >= 1e-7]
        if len(nz):
            gap = min(gap, float(nz.min()))
    tot += int(bad.sum())
print(f"{label}: FLOAT TEST m={m} n={n} BAD={tot} of {1 << m}; smallest nonzero modulus met {gap:.3e}; seconds={time.time() - t0:.1f}")
