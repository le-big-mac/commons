# The referee's own count, by listing ALL signings in chunks, of P(v_g new at g) and P(v_g new at g, v_g != r + n mod 2)
# for record decorations found by the mask method (exact arithmetic modulo the cyclotomic polynomials).
import sys
from fractions import Fraction as Fr
import numpy as np
src = open('/home/agent3/lean/lift-check/even/kodd3/referee-t/c6_test.py').read().split("def gen():")[0]
def run(elems, g):
    sys.argv = ['x', str(3 * g if g % 3 else g), '0', '0', '0']
    env = {}; exec(src, env)
    primes = sorted(env['factor'](g)); n = len(primes); r = len(elems)
    ds = [g] + [g // p for p in primes]
    P = {d: env['powtab'](d)[[b % d for b in elems]].astype(np.int32) for d in ds}
    new = 0; wrong = 0; CH = 1 << min(r, 17)
    for start in range(0, 1 << r, CH):
        idx = np.arange(start, start + CH, dtype=np.int64)
        signs = (1 - 2 * ((idx[:, None] >> np.arange(r)[None, :]) & 1)).astype(np.int32)
        M = signs @ P[g]
        ex = ~np.any(M[:, 1:] != 0, axis=1); val = -M[:, 0]
        isnew = ex.copy()
        for d in ds[1:]:
            M2 = signs @ P[d]
            ex2 = ~np.any(M2[:, 1:] != 0, axis=1) if M2.shape[1] > 1 else np.ones(CH, bool)
            isnew &= ~(ex2 & (-M2[:, 0] == val))
        new += int(isnew.sum()); wrong += int((isnew & ((val - r - n) % 2 != 0)).sum())
    prodf = Fr(1)
    for p in primes: prodf *= Fr(1, 2**(p - 2))
    print(f"Z_{g}, {r} elements {elems}: P(new at g) = {Fr(new, 1 << r)} = {Fr(new, 1 << r) / prodf} prod f; P(new, v != r + n) = {Fr(wrong, 1 << r)} = {Fr(wrong, 1 << r) / prodf} prod f", flush=True)
run([10, 5, 1, 11, 12, 3, 9], 15)
run([70, 35, 91, 56, 42, 63, 84, 15, 30, 45, 60, 75, 90], 105)
run([21, 7, 28, 14, 1, 22, 8, 29, 30, 10, 25, 5, 20], 35)
run([11, 22, 33, 44, 1, 12, 23, 34, 35, 25, 15, 5, 50, 40, 30, 20, 10], 55)
run([231, 77, 308, 154, 176, 22, 253, 99, 275, 220, 165, 110, 55, 210, 35, 245, 70, 280, 105, 315, 140, 350, 175], 385)
