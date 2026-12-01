"""R1066: is 17104 met by the set T of Lemma III1066?  A built triple with N'(X) not empty in the order
v_Y < j_X < v_6 < v_Z (this file is ext66.py with other residues modulo 81): X = (6,2,2) at level 2 with its class of six (2,2,2) at level 3, five pairs of equal elements, the
pairs in the five classes modulo 5 (ten equal signs are bad at 5) and X = 0 modulo every other prime; Y = (2,2,2) at
level 1, Z = (2,2,2) at level 4, both 0 modulo 5.  For each of the four sign patterns of a signing of Z_>=(Y) a prime
q (7, 11, 13, 17) modulo which the pairs {a_t, a'_t} of Y are laid out so that this signing is bad at 3 * 5q and not
at 5q; the same for Z with NZ of the primes 19, 23, 29, 31.  Counts T exactly (the counter exactn.py), with its three
parts, and holds them against the bounds of Lemma F.   usage: ext66.py NY NZ   (the numbers of primes used: 0..4)"""
import sys, time
import numpy as np
from lib66 import *
NY, NZ = int(sys.argv[1]), int(sys.argv[2]); t0 = time.time()
PY_, PZ_ = [7, 11, 13, 17][:NY], [19, 23, 29, 31][:NZ]
PAT = [(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)]
def crt(res):
    n = 1; b = 0
    for q, r in res.items():
        while b % q != r % q: b += n
        n *= q
    return b
n = 81 * 5
for q in PY_ + PZ_: n *= q
def six(r81, primes):
    """three pairs {a_t, a'_t} with residues r81[t] modulo 81, 0 modulo 5, and modulo the k-th prime: a_t = 0, a'_t = 1 if the pattern has +1 at t, the other way round if -1"""
    K = []
    for t in range(3):
        for second in (0, 1):
            res = {81: r81[t], 5: 0}
            for k, q in enumerate(primes): res[q] = second if PAT[k][t] == 1 else 1 - second
            for q in PY_ + PZ_:
                if q not in primes: res[q] = 0
            K.append(crt(res))
    return K
X = []
for r, t in zip([0, 9, 18, 3, 6], range(5)):
    res = {81: r, 5: t}
    for q in PY_ + PZ_: res[q] = 0
    X += [crt(res)] * 2
Y = six([0, 1, 2], PY_); Z = six([0, 27, 54], PZ_)
def cdata(K):
    m = len(K); S = exactn.Signings(m); bs = {}
    for d in divisors(n):
        a = np.zeros(1 << m, bool); a[S.bad_at(K, d)] = True; bs[d] = a
    return bs, sums(m, range(m))
bx, sx = cdata(X); by, sy = cdata(Y); bz, sz = cdata(Z)
T = np.zeros((1024, 64, 64), bool); used = 0
for d in divisors(n):
    v = v3(d)
    if v == 0: continue
    e = d // 3 ** v
    if not (bx[d].any() and by[d].any() and bz[d].any()): continue
    A = bx[d][:, None, None] & by[d][None, :, None] & bz[d][None, None, :]
    Be = (bx[d] & bx[e])[:, None, None] & (by[d] & by[e])[None, :, None] & (bz[d] & bz[e])[None, None, :]
    T |= A & ~Be; used += 1
k0 = sy == 0; l0 = sz == 0
T &= ~((sx == 0)[:, None, None] & k0[None, :, None] & l0[None, None, :])
tA = int(T[:, ~k0, :].sum()); tB = int(T[:, k0, :][:, :, ~l0].sum()); tC = int(T[:, k0, :][:, :, l0].sum())
npr = np.zeros(1024, bool)
for d, a in bx.items():
    if d % 3: npr |= a
npr &= sx != 0
t = tA + tB + tC
assert t <= 17072 and tA <= 2 * 254 * 20 and tB <= 2 * 32 * 8 and tC <= 30 * 160 + 8 * 160 + 2 * 8 * 20
print('Z_%d (%d divisors; %d of them of level >= 1 with bad signings in all three classes), %d primes for Y, %d for Z:' % (n, len(divisors(n)), used, NY, NZ))
print('   X %s\n   Y %s\n   Z %s' % (X, Y, Z))
print('   |N\'(X)| = %d; |T| = %d = %d (T_A; bound 10160) + %d (T_B; bound 512) + %d (T_C; bound 6400); the bound of this order is 17072   (%.0f s)' % (int(npr.sum()), t, tA, tB, tC, time.time() - t0))
