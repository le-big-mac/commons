# Validation of xbad.py at twenty-one elements on moduli with prime powers: for multisets of the setting M built by
# chkm.build, the exact set of the signings bad at d (xbad.bad_at) against a floating evaluation of the definition
# (|sum of eps_b z^b| < 1e-7 at one root z of order d), at EVERY divisor d of the modulus.
# usage: val21.py SEED SECONDS
import sys, time, random, cmath
import numpy as np
import xbad, chkm

M = 21


def brute21(B, d):
    z = np.array([cmath.exp(2j * cmath.pi * (b % d) / d) for b in B])
    lo, hi = z[:11], z[11:]
    sl = np.arange(1 << 11)
    sh = np.arange(1 << 10)
    L = (((sl[:, None] >> np.arange(11)[None, :]) & 1) * 2 - 1) @ lo
    H = (((sh[:, None] >> np.arange(10)[None, :]) & 1) * 2 - 1) @ hi
    tot = H[:, None] + L[None, :]
    hh, ll = np.nonzero(np.abs(tot) < 1e-7)
    return np.sort((hh << 11) | ll).astype(np.int32)


if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    rng = random.Random(seed)
    chkm.V2 = True
    t0 = time.time()
    n_ms = n_div = n_non = tot = powers = 0
    while time.time() - t0 < secs:
        B, n, plan = chkm.build(rng, rng.choice(['mix', 'eleven', 'outside', 'top']), 160)
        bad, ds, fac = xbad.all_bad(B, n)
        powers += any(e > 1 for e in fac.values())
        for d, fd in ds:
            ex = bad.get(d, np.zeros(0, dtype=np.int32))
            br = brute21(B, d)
            assert np.array_equal(ex, br), (B, n, d, len(ex), len(br))
            n_div += 1
            n_non += len(ex) > 0
            tot += len(ex)
        n_ms += 1
    print("seed %d, %.0f s: multisets of twenty-one elements (setting M): %d (%d on a modulus with a prime power); divisors compared: %d (with bad signings: %d; signings summed over the divisors: %d): the exact set equals the floating set at every divisor (asserted)" % (
        seed, time.time() - t0, n_ms, powers, n_div, n_non, tot))
