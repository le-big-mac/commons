# rv5.py -- the row (12,8,4) on a modulus whose part prime to 3 is 5 (the like of R1084's Statement V5): S_X, S_Y, S_ZD, N'(B) and
# S' u N' for EVERY structure of 5 (x_c, y_c, z_c: the numbers of elements of X, Y, Z in the class c modulo 5), by products over the
# five classes.  A signing is bad at 3^(j_0)*5 exactly if s_X(c) - s_Z(c) = k1 and s_Y(c) - s_Z(c) = k2 for all five c (the three
# slices at a fifth root are equal); it is in S' exactly if (k1, k2) != (0, 0); 5 k1 = sigma(X) - sigma(Z), 5 k2 = sigma(Y) - sigma(Z),
# so k1, k2 are 0 or +-2.  N'(B): five equal class sums 2 or 4 (and their negatives).  The formulas are held against the whole count
# of rcount.pieces (all 16777216 signings) on Z_15 for a sample of structures before the run over all structures.
import sys, time, random, itertools
from math import comb
import numpy as np
import rcount

t0 = time.time()


def C(n, k2):
    """C(n, k) for k = k2 / 2 if that is an integer in 0..n, else 0"""
    if k2 % 2 or k2 < 0 or k2 > 2 * n:
        return 0
    return comb(n, k2 // 2)


def g(x, y, z, k1, k2):
    tot = 0
    for sz in range(-z, z + 1, 2):
        tot += C(z, z + sz) * C(x, x + sz + k1) * C(y, y + sz + k2)
    return tot


def q(x, y, z, k1, k2):          # the same with s_Z = 0
    return C(z, z) * C(x, x + k1) * C(y, y + k2)


def table(f):
    T = np.zeros(13 * 9 * 5, dtype=np.int64)
    for x in range(13):
        for y in range(9):
            for z in range(5):
                T[x * 45 + y * 5 + z] = f(x, y, z)
    return T


G20 = table(lambda x, y, z: g(x, y, z, 2, 0)); G02 = table(lambda x, y, z: g(x, y, z, 0, 2))
G22 = table(lambda x, y, z: g(x, y, z, 2, 2)); G2m = table(lambda x, y, z: g(x, y, z, 2, -2))
Q20 = table(lambda x, y, z: q(x, y, z, 2, 0)); Q02 = table(lambda x, y, z: q(x, y, z, 0, 2)); Q22 = table(lambda x, y, z: q(x, y, z, 2, 2))
P2 = table(lambda x, y, z: C(x + y + z, x + y + z + 2)); P4 = table(lambda x, y, z: C(x + y + z, x + y + z + 4))


def comps(n, k):
    if k == 1:
        yield (n,)
        return
    for a in range(n + 1):
        for r in comps(n - a, k - 1):
            yield (a,) + r


def values(idx):
    """idx: array (..., 5) of flat table indices; returns the dict of arrays"""
    pr = lambda T: T[idx].prod(axis=-1)
    SX = 2 * pr(G20); SY = 2 * pr(G02); SZ = 2 * pr(G22); D = 2 * pr(G2m)
    N = 2 * (pr(P2) + pr(P4))
    I = 2 * (pr(Q20) + pr(Q02) + pr(Q22))
    return dict(S_X=SX, S_Y=SY, S_ZD=SZ + D, D=D, Sp=SX + SY + SZ + D, Np=N, SpNp=I, SpuNp=SX + SY + SZ + D + N - I)


# ---- the formulas against the whole count on Z_15
rng = random.Random(5)
sample = [((4, 4, 2, 2, 0), (0, 0, 0, 0, 8), (0, 0, 0, 0, 4)), ((12, 0, 0, 0, 0), (0, 2, 2, 2, 2), (4, 0, 0, 0, 0)),
          ((4, 4, 2, 2, 0), (2, 2, 2, 2, 0), (0, 0, 0, 0, 4)), ((12, 0, 0, 0, 0), (0, 8, 0, 0, 0), (0, 0, 2, 2, 0))]
for _ in range(8):
    def rc(n):
        c = [0] * 5
        for _ in range(n // 2):
            c[rng.randrange(5)] += 2
        if rng.random() < 0.3:
            i, j = rng.sample(range(5), 2)
            if c[i] > 0:
                c[i] -= 1; c[j] += 1
        return tuple(c)
    sample.append((rc(12), rc(8), rc(4)))
nbad = 0
for xs, ys, zs in sample:
    B = []
    for cls, cnts in ((0, xs), (1, ys), (2, zs)):
        for c, k in enumerate(cnts):
            b = next(v for v in range(15) if v % 3 == cls and v % 5 == c)
            B += [b] * k
    R = rcount.pieces(15, B, want_pi=False)
    idx = np.array([xs[c] * 45 + ys[c] * 5 + zs[c] for c in range(5)])
    V = {k: int(v) for k, v in values(idx).items()}
    same = all(V[k] == R[k] for k in ('S_X', 'S_Y', 'S_ZD', 'Sp', 'Np', 'SpNp', 'SpuNp'))
    nbad += not same
    print("structure X %s, Y %s, Z %s: by the products S_X %d, S_Y %d, S_ZD %d, N' %d, S' in N' %d, |S' u N'| %d; the whole count on Z_15 %s"
          % (xs, ys, zs, V['S_X'], V['S_Y'], V['S_ZD'], V['Np'], V['SpNp'], V['SpuNp'], "AGREES" if same else "DIFFERS: %s" % {k: R[k] for k in V if k in R}), flush=True)
print("structures held against the whole count: %d, differing: %d  [%d s]" % (len(sample), nbad, time.time() - t0), flush=True)

# ---- every structure: X by the partitions of 12 into at most five parts (the classes may be permuted), Y and Z by all compositions
XC = sorted(set(tuple(sorted(c, reverse=True)) for c in comps(12, 5)), reverse=True)
YC = np.array(list(comps(8, 5))); ZC = np.array(list(comps(4, 5)))
base = (YC[:, None, :] * 5 + ZC[None, :, :]).reshape(-1, 5)
nstruct = 0
best = {}
keys = ['S_X', 'S_Y', 'S_ZD', 'D', 'Sp', 'Np', 'SpuNp', 'Sp+Np', 'min(S_X,S_Y)', 'S_X+S_Y', 'SpNp']
for xs in XC:
    idx = base + np.array(xs)[None, :] * 45
    V = values(idx)
    V['Sp+Np'] = V['Sp'] + V['Np']; V['min(S_X,S_Y)'] = np.minimum(V['S_X'], V['S_Y']); V['S_X+S_Y'] = V['S_X'] + V['S_Y']
    nstruct += len(idx)
    for k in keys:
        a = int(V[k].argmax()); v = int(V[k][a])
        if k not in best or v > best[k][0]:
            j, kk = divmod(a, len(ZC))
            best[k] = (v, xs, tuple(int(t) for t in YC[j]), tuple(int(t) for t in ZC[kk]), {m: int(V[m][a]) for m in ('S_X', 'S_Y', 'S_ZD', 'Np', 'SpNp', 'SpuNp')})
print("structures of 5 run through (X as a partition of 12 into at most five parts, Y and Z as compositions): %d" % nstruct)
for k in keys:
    v, xs, ys, zs, more = best[k]
    print("   largest %s: %d at X %s, Y %s, Z %s; there %s" % (k, v, xs, ys, zs, more))
print("%d s" % (time.time() - t0))
