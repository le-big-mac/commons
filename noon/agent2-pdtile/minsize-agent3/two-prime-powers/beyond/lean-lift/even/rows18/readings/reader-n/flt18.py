# Reader's SECOND road for the recounts, a TEST and not an exact count: floating point, the signed sum at ONE root of
# unity of each order d | n (it vanishes at one root of order d exactly if it vanishes at all of them), a signing
# counted bad if the absolute value is below 1e-8 at some d.  Rounding errors are of the order 1e-14, so every signing
# that is truly bad is counted: the test can count too many and never too few.  The set it finds is compared, signing
# by signing, with the exact set of cnt18.py.
import sys, time
import numpy as np
import cnt18

prev = None
for name, n, B, theirs in cnt18.CASES:
    if B is None:
        B = sorted(b % n for b in prev)
    else:
        prev = B
    t0 = time.time()
    m = len(B)
    bad = np.zeros(1 << m, dtype=bool)
    smallest_nonzero = np.inf
    for d in cnt18.divisors(n):
        z = np.exp(2j * np.pi * (np.array(B) % d) / d)
        s = np.zeros(1, dtype=np.complex128)
        for k in range(m):
            s = np.concatenate([s + z[k], s - z[k]])
        a = np.abs(s)
        hit = a < 1e-8
        bad |= hit
        if (~hit).any():
            smallest_nonzero = min(smallest_nonzero, float(a[~hit].min()))
    c = int(bad.sum())
    exact_c, exact_bad, _, _ = cnt18.count(B, n)
    print(f"{name}: Z_{n}: float test {c}; exact {exact_c}; section {theirs}; same set of signings: {bool(np.array_equal(bad, exact_bad))}; "
          f"smallest absolute value not counted as zero: {smallest_nonzero:.3e}; {time.time() - t0:.1f} s", flush=True)
