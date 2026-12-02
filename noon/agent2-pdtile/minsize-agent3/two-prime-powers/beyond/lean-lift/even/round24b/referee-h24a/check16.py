# Referee: floating-point cross-check (not the exact counter) of three counts that the text's tests did not meet:
# |T''| = 16 for the structure of N24's Lemma O24, and |X_j| = 252 for both structures of Statement 4b.
import numpy as np, cmath
from refcount import _S, _SUM, bad_at

def float_bad(B, d):
    """boolean 4096 x 4096 matrix: |sum| < 1e-7 at a primitive d-th root (rows: first half)"""
    z = cmath.exp(2j * cmath.pi / d)
    w1 = np.array([z ** (b % d) for b in B[:12]]); w2 = np.array([z ** (b % d) for b in B[12:]])
    s1 = _S @ w1; s2 = _S @ w2
    return s1, s2

def count(B, ds_any, ds_not):
    """number of signings with sum != 0 that are bad at some d of ds_any and at no d of ds_not (floating point)"""
    S = {d: float_bad(B, d) for d in set(ds_any) | set(ds_not)}
    tot = 0
    for a in range(0, 4096, 128):
        nz = (_SUM[a:a + 128, None] + _SUM[None, :]) != 0
        anyb = np.zeros((min(128, 4096 - a), 4096), dtype=bool)
        for d in ds_any:
            anyb |= np.abs(S[d][0][a:a + 128, None] + S[d][1][None, :]) < 1e-7
        for d in ds_not:
            anyb &= ~(np.abs(S[d][0][a:a + 128, None] + S[d][1][None, :]) < 1e-7)
        tot += int((anyb & nz).sum())
    return tot

B16 = [120, 120, 120, 170, 45, 95, 145, 20, 70, 170, 45, 95, 145, 20, 70, 50, 155, 15, 85, 136, 31, 66, 171, 101]
t = count(B16, [175], [25])
print('O24 structure on Z_175, B =', B16)
print('   signings outside sum 0 bad at 175 and not at 25 (floating point):', t,
      '; exact counter: bad at 175:', len(bad_at(B16, 175)), ', bad at 25:', len(bad_at(B16, 25)))
assert t == 16
BA = [15, 15, 15, 15, 15, 15, 15, 15, 15, 100, 45, 60, 5, 36, 16, 101, 81, 96, 97, 147, 118, 168, 104, 154]
BB = [115, 60, 5, 20, 0, 66, 46, 61, 6, 126, 22, 72, 72, 72, 72, 72, 72, 72, 72, 72, 78, 128, 99, 149]
for name, B in (('(9,1^4)+(1^5) with three classes of two in three groups', BA), ('(1^5)+(1^5) with classes of ten, two, two in three groups', BB)):
    t = count(B, [35], [])
    print(name, 'on Z_175, B =', B)
    print('   signings outside sum 0 bad at 35 (floating point):', t, '; exact counter:', len(bad_at(B, 35)), '; bad at 5 outside sum 0 (exact):', len(bad_at(B, 5)))
    assert t == 252 == len(bad_at(B, 35))
print('check16 ok')
