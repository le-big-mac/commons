# self-check of the evaluator of c6_test.py (its part before the generator) against known values of the texts
import sys
from fractions import Fraction as Fr
import numpy as np
src = open('/home/agent3/lean/lift-check/even/kodd3/referee-t/c6_test.py').read().split("def gen():")[0]
def Kother(elems, L):
    sys.argv = ['x', str(L), '0', '0', '0']
    env = {}
    exec(src, env)
    r = len(elems); N = 1 << r
    signs = (1 - 2 * ((np.arange(N)[:, None] >> np.arange(r)[None, :]) & 1)).astype(np.int64)
    V = env['values_all'](elems, signs, L)
    ds = env['divisors'](L); BIG = 10**6
    A = np.stack([np.where(V[d][0] & ((V[d][1] - r) % 2 != 0), V[d][1], BIG) for d in ds], axis=1)
    A.sort(axis=1)
    cnt = (A[:, 0] != BIG).astype(np.int64) + np.sum((A[:, 1:] != A[:, :-1]) & (A[:, 1:] != BIG), axis=1)
    return Fr(int(cnt.sum()), N)
fam105 = [35, 70] + [21 * t for t in range(1, 5)] + [15 * t for t in range(1, 7)]
print("family on Z_105 (12 elements): K_other =", Kother(fam105, 105), "(the texts: 337/512)")
print("[0, 3, 3, 3, 25, 27, 50, 51, 54] on Z_75: K_other =", Kother([0, 3, 3, 3, 25, 27, 50, 51, 54], 75), "(Road A: 19/32)")
fam15 = [5, 10, 3, 6, 9, 12]
print("family on Z_15 (6 elements): K_other =", Kother(fam15, 15), "(the texts: 5/8)")
print("[43, 32, 66, 54, 30, 90, 0] on Z_105: K_other =", Kother([43, 32, 66, 54, 30, 90, 0], 105), "(text T, t_share_105.out: 21/32)")
