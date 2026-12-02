# Copy A: the class of twenty of the record on Z_467775, all 1048576 signings, every divisor, exact.
# "Bad at d" from the definition: sum of eps_b * zeta^b = 0 in Z[zeta_d], written in the basis that is the tensor
# product over the prime powers q = p^a of d of the basis {zeta_q^k : 0 <= k < phi(q)} (zeta_q^(u + (p-1)p^(a-1)) =
# - sum_{s < p-1} zeta_q^(u + s p^(a-1))).  Two halves of ten elements are met by exact comparison of the integer
# coordinate vectors (np.unique on rows, no hash).
# For a pair P = {p1, p2} beside C (opposite signs on each pair, Lemma W+): eps over c is bad at d = 3^j e (j > j0)
# iff c is bad at d and both pairs are congruent modulo d; eps is in N'(B) if c is bad at some e > 1 prime to 3
# modulo which both pairs are congruent.  U(dP) := the signings c of sum other than 0 that are bad at some d with
# v_3(d) > j0, d | dP, and at no e > 1 prime to 3 with e | dP, where dP = gcd(n, p1 - p2, p1' - p2').
# X is a subset of U(dP), with equality when every e prime to 3 divides dP.
import sys, time
from math import gcd
import numpy as np
n = 467775
PR = [(3, 5), (5, 2), (7, 1), (11, 1)]
B = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
C = [b for b in B if b % 3 == [r for r in range(3) if sum(1 for x in B if x % 3 == r) == 20][0]]
assert len(C) == 20
def wvec(k, p, a):
    q1 = p ** (a - 1)
    u, s = k % q1, k // q1
    v = np.zeros((q1, p - 1), dtype=np.int16)
    if s < p - 1:
        v[u, s] = 1
    else:
        v[u, :] = -1
    return v.reshape(-1)
def matrix(M, exps):
    cols = []
    for b in M:
        v = np.ones(1, dtype=np.int16)
        for (p, _), a in zip(PR, exps):
            if a:
                v = np.kron(v, wvec(b % p ** a, p, a))
        cols.append(v)
    A = np.stack(cols, axis=1)           # phi(d) x len(M)
    A = np.unique(A, axis=0)
    A = A[np.any(A != 0, axis=1)]
    return A
h = 10
idx = np.arange(2 ** h)
SG = (1 - 2 * ((idx[:, None] >> np.arange(h)[None, :]) & 1)).astype(np.int32)
def badset(M, exps):
    A = matrix(M, exps).astype(np.int32)     # R x 20
    if A.shape[0] == 0:
        return np.ones((2 ** h, 2 ** h), dtype=bool)
    HA = SG @ A[:, :h].T                      # lo half: 1024 x R
    HB = SG @ A[:, h:].T                      # hi half
    both = np.concatenate([HA, -HB], axis=0)
    _, inv = np.unique(both, axis=0, return_inverse=True)
    inv = inv.reshape(-1)
    ia, ib = inv[:2 ** h], inv[2 ** h:]
    return ib[:, None] == ia[None, :]         # [hi, lo]
t0 = time.time()
divs = []
for a3 in range(6):
    for a5 in range(3):
        for a7 in range(2):
            for a11 in range(2):
                divs.append((a3, a5, a7, a11))
bad = {}
for e in divs:
    bad[e] = badset(C, e)
sig = SG.sum(axis=1)
sigma = sig[:, None] + sig[None, :]
assert (bad[(0, 0, 0, 0)] == (sigma == 0)).all()
nz = sigma != 0
def val(e):
    return 3 ** e[0] * 5 ** e[1] * 7 ** e[2] * 11 ** e[3]
j0 = 1
def U(dP):
    III = np.zeros_like(nz); NP = np.zeros_like(nz)
    for e in divs:
        if dP % val(e):
            continue
        if e[0] > j0:
            III |= bad[e]
        elif e[0] == 0 and val(e) > 1:
            NP |= bad[e]
    return int((nz & III & ~NP).sum())
# pieces of Z(C) for the record's class, from the definition (witness (j, e): bad at 3^j e, at no divisor of e)
Zc = np.zeros_like(nz); ZIII = np.zeros_like(nz); ZII = np.zeros_like(nz)
j1 = 2
for e in divs:
    if e[0] == 0:
        continue
    free = np.ones_like(nz)
    for f in divs:
        if f[0] == 0 and all(x <= y for x, y in zip(f[1:], e[1:])):
            free &= ~bad[f]
    w = bad[e] & free
    Zc |= w
    if e[0] > j1:
        ZIII |= w
    if e[0] == j1:
        ZII |= w
print('class of twenty of the record: |Z(C)| = %d, |Z_III(C)| = %d, |Z_II(C)| = %d, in both: %d' % (Zc.sum(), ZIII.sum(), ZII.sum(), (ZII & ZIII).sum()))
print('U(n) (pairs of equal elements, the record): %d' % U(n))
print('U(n/5) (a pair congruent modulo 5 and not modulo 25: V25): %d' % U(n // 5))
print('U(n/3) (a pair congruent modulo 81 and not modulo 243: V243): %d' % U(n // 3))
print('U(n/9) (a pair congruent modulo 27 and not modulo 81): %d' % U(n // 9))
print('U(n/7), U(n/11) (a pair not congruent modulo 7; modulo 11; inside the frame these multisets leave case alpha at 7 or 11): %d, %d' % (U(n // 7), U(n // 11)))
print('time %.1f s' % (time.time() - t0))
print('RESULT: done')
