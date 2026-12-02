# Referee: my criterion (cnt_ref.bad_codes) against the definition in floating point, on random multisets of twelve elements:
# for every divisor d of the modulus and every signing, |sum eps_b zeta_d^b| < 1e-9 exactly for the signings that bad_codes returns.
import random, cmath
import numpy as np
from cnt_ref import bad_codes, divisors, signs
rng = random.Random(5)
pairs = 0; badpairs = 0; ms = 0
for n in (315, 1155, 735, 4725, 243*5):
    for rep in range(6):
        B = [rng.randrange(n) for _ in range(12)] if rep % 2 else [rng.choice([0, n//3, n//5, n//7 if n % 7 == 0 else 1, 1, 2]) * rng.randrange(1, 4) % n for _ in range(12)]
        S = signs(12)
        for d in divisors(n):
            z = np.array([cmath.exp(2j * cmath.pi * (b % d) / d) for b in B])
            val = np.abs(S @ z)
            fl = set(np.nonzero(val < 1e-9)[0].tolist())
            ex = set(bad_codes(B, d).tolist())
            assert fl == ex, (n, B, d, len(fl), len(ex))
            assert not ((val >= 1e-9) & (val < 1e-6)).any()
            pairs += 4096; badpairs += len(ex)
        ms += 1
print('multisets of twelve elements: %d; (signing, divisor) pairs: %d; bad: %d; my criterion agrees with the definition in floating point on all' % (ms, pairs, badpairs))
