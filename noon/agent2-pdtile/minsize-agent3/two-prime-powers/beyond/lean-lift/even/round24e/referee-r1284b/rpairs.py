# rpairs.py -- the set Pi(X, Y) of a class of twelve and a class of eight from its definition (rcount.badset: exact, tensor
# basis of Z[zeta_d], every divisor), with its pieces: type A (sigma(kappa) != 0), type B1 (sigma(kappa) = 0 and a common d with
# v_3(d) < j_X, or X without a split level), type B2 (the other pairs with sigma(kappa) = 0).
# usage: rpairs.py NAME  (the named pairs below)
import sys, time
import numpy as np
import rcount


def split_level(n, C):
    j = 1
    while n % 3 ** j == 0:
        if len(set(c % 3 ** j for c in C)) > 1:
            return j
        j += 1
    return None


def classes(n, C, j):
    cl = {}
    for i, c in enumerate(C):
        cl.setdefault(c % 3 ** j, []).append(i)
    return sorted(cl.values(), key=lambda v: (-len(v), v))


def tables(n, C):
    return {d: rcount.badset(C, d) for d in rcount.divisors(n)}


def analyse(n, X, Y, tx=None, ty=None):
    ds = rcount.divisors(n)
    if tx is None:
        tx = tables(n, X)
    if ty is None:
        ty = tables(n, Y)
    sx = 12 - 2 * rcount.popc(np.arange(4096))
    sy = 8 - 2 * rcount.popc(np.arange(256))
    jX = split_level(n, X); jY = split_level(n, Y)
    jXv = jX if jX is not None else 10 ** 9
    nz = (sx[:, None] + sy[None, :]) != 0
    Pi = np.zeros((4096, 256), dtype=bool)
    low = np.zeros((4096, 256), dtype=bool)      # a common d with v < j_X
    for d in ds:
        v = rcount.v3(d)
        if v == 0:
            continue
        e = d // 3 ** v
        P = np.outer(tx[d], ty[d]) & ~np.outer(tx[e], ty[e])
        Pi |= P
        if v < jXv:
            low |= P
    Pi &= nz; low &= nz
    A = Pi & (sy != 0)[None, :]
    B = Pi & (sy == 0)[None, :]
    B1 = low & (sy == 0)[None, :]
    es = [d for d in ds if d % 3 and d > 1]
    NpX = np.zeros(4096, dtype=bool)
    for e in es:
        NpX |= tx[e]
    NpX &= sx != 0
    W = np.zeros(256, dtype=bool)
    if jY is not None:
        for d in ds:
            v = rcount.v3(d)
            if v >= jY:
                W |= ty[d] & ~ty[d // 3 ** v]
    W &= sy == 0
    OY = np.zeros(256, dtype=bool)
    for d in ds:
        OY |= ty[d]
    OY &= sy != 0
    return dict(Pi=int(Pi.sum()), A=int(A.sum()), B1=int(B1.sum()), B2=int(B.sum()) - int(B1.sum()), NpX=int(NpX.sum()), W=int(W.sum()),
                OY=int(OY.sum()), jX=jX, jY=jY, PiM=Pi, tx=tx, ty=ty)


NAMED = {
    'big': (6891885, [0, 0, 204204, 204204, 918918, 918918, 4135131, 4135131, 4543539, 4543539, 5972967, 5972967],
            [0, 0, 0, 6197555, 4191265, 2309230, 5904900, 898535]),
    'g1': (405, [0, 0, 81, 81, 342, 342, 333, 9, 83, 164, 163, 244], [0, 0, 0, 0, 165, 165, 330, 330]),
    'a': (405, [0, 0, 18, 18, 81, 81, 164, 164, 244, 244, 252, 252], [0, 0, 0, 0, 165, 165, 330, 330]),
    'e': (2835, [0, 0, 84, 84, 378, 378, 1701, 1701, 1869, 1869, 2457, 2457], [0, 0, 0, 245, 1135, 1540, 2430, 2675]),
}

if __name__ == '__main__':
    t0 = time.time()
    for name in sys.argv[1:]:
        n, X, Y = NAMED[name]
        R = analyse(n, X, Y)
        cx = classes(n, X, R['jX']); cy = classes(n, Y, R['jY'])
        print("%s: Z_%d (%d divisors), X = %s, Y = %s: |Pi| = %d = %d (type A) + %d (B1) + %d (B2); |N'(X)| = %d, |W(Y)| = %d, |O(Y)| = %d; j_X = %s with 3-split %s, j_Y = %s with 3-split %s  [%d s]"
              % (name, n, len(rcount.divisors(n)), X, Y, R['Pi'], R['A'], R['B1'], R['B2'], R['NpX'], R['W'], R['OY'], R['jX'],
                 tuple(len(c) for c in cx), R['jY'], tuple(len(c) for c in cy), time.time() - t0), flush=True)
        if name == 'g1':
            # the class of twelve of (g1): II(X) minus F_0, O*(X), and N' of X_8 u P, X_8 u P'
            jX = R['jX']; tx = R['tx']
            sx = 12 - 2 * rcount.popc(np.arange(4096))
            II = np.zeros(4096, dtype=bool); III = np.zeros(4096, dtype=bool)
            for d in rcount.divisors(n):
                v = rcount.v3(d)
                if v == jX:
                    II |= tx[d]
                elif v > jX:
                    III |= tx[d]
            print("   |II(X) minus F_0| = %d, |III(X) minus F_0| = %d, |O*(X)| = %d" % (int((II & (sx != 0)).sum()), int((III & (sx != 0)).sum()), int(((II | III) & (sx != 0)).sum())))
            for lab, idxs in (("X_8 u P", cx[0] + cx[1]), ("X_8 u P'", cx[0] + cx[2])):
                C = [X[i] for i in idxs]
                acc = np.zeros(1 << 10, dtype=bool)
                for e in rcount.divisors(n):
                    if e % 3 and e > 1:
                        acc |= rcount.badset(C, e)
                s10 = 10 - 2 * rcount.popc(np.arange(1 << 10))
                print("   |N'(%s)| = %d (the ten elements %s; modulo 5: %s)" % (lab, int((acc & (s10 != 0)).sum()), C, sorted(c % 5 for c in C)))
            print("   X modulo 5: %s" % sorted(x % 5 for x in X))
