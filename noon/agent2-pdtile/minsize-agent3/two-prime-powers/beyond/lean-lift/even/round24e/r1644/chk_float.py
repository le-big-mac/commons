"""Role R1644: a check of the counter's criterion FROM THE DEFINITION, in floating point, on the multisets M4 (Z_8505) and
M1 (Z_8505): for every divisor d and for a sample of signings (the first 2^18 numbers, 2^18 random numbers, and every
signing that the counter finds bad at d when d > 1, up to 400000 of them) the sum over b of eps_b zeta^b at a primitive
d-th root zeta is computed in complex128 and "its modulus is below 1e-9" is ASSERTED to agree with the counter's
"bad at d".
usage: chk_float.py"""
import numpy as np, sys
import cnt1644
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
X = [978, 3165, 3189, 3402, 3648, 5112, 5850, 8319]
M4 = [x for x in X for _ in (0, 1)] + [3646] * 4 + [8021] * 4
M1 = [3165, 3165, 3402, 3402, 3648, 3648, 4149, 4149, 4380, 4380, 6813, 6813, 8292, 8292, 8319, 8319] + [3646] * 4 + [6320, 6320, 8021, 8021]
rng = np.random.default_rng(7)
for name, B in (('M4', M4), ('M1', M1)):
    n = 8505; nchk = 0; nbad = 0
    Bv = np.array(B, dtype=np.int64)
    for d in exactn.divisors(n):
        ix = cnt1644.bad_index(B, d)
        sample = np.unique(np.concatenate([np.arange(1 << 18), rng.integers(0, 1 << 24, size=1 << 18), ix[:400000] if d > 1 else ix[:100000]]))
        zeta = np.exp(2j * np.pi * (Bv % d) / d)
        signs = 1 - 2 * ((sample[:, None] >> np.arange(24)) & 1)
        val = np.abs(signs @ zeta)
        isbad = np.zeros(1 << 24, dtype=bool); isbad[ix] = True
        fl = val < 1e-9
        assert (fl == isbad[sample]).all(), (name, d)
        assert not ((val >= 1e-9) & (val < 1e-6)).any(), 'a value too near 0 to decide'
        nchk += len(sample); nbad += int(fl.sum())
    print('%s: %d (signing, divisor) pairs checked from the definition, %d of them bad; all agree with the counter' % (name, nchk, nbad))
print('chk_float.py: every assertion passed')
