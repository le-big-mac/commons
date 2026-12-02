# proofset.py -- referee z20b.  Lemma C at the level of the two classes X (ten) and Y (six):
# P_A = the set that R1064's proof of its Lemma A counts (its Remark E3's words: "one common d above the first split at
#       which both parts are bad, not both bad at its part e prime to 3"), here with and without "sums do not add up to 0";
# Z(U) for U = X + Y (sixteen elements, two classes at the split level j_0), from W18's definition, counted on U directly.
# ASSERTED and printed: Z(U) lies in P_A; printed: |P_A|, |Z(U)|, |III(U) \ (F_0 u N'(U))|, |Z(U) n N'(U)|, against 828.
# usage: proofset.py MODULUS x1,...,x10 y1,...,y6
import sys
import numpy as np
sys.path.insert(0, 'counts')
from zc20 import bad_at, divisors, popcount

def run(n, X, Y, label=''):
    U = list(X) + list(Y)
    a3 = 0; n1 = n
    while n1 % 3 == 0: n1 //= 3; a3 += 1
    es = divisors(n1)
    # split level of U; X and Y must be its two classes
    j0 = None
    for j in range(1, a3 + 1):
        if len(set(b % 3**j for b in U)) > 1:
            j0 = j; break
    assert j0 is not None
    assert len(set(b % 3**j0 for b in X)) == 1 and len(set(b % 3**j0 for b in Y)) == 1 and X[0] % 3**j0 != Y[0] % 3**j0
    bX = {d: bad_at(list(X), d, 5) for d in divisors(n)}     # over 2^10, as signings of X alone
    bY = {d: bad_at(list(Y), d, 3) for d in divisors(n)}     # over 2^6
    bU = {d: bad_at(U, d, 8) for d in divisors(n)}           # over 2^16, index = bits of X (low ten), then of Y
    idx = np.arange(1 << 16, dtype=np.int64)
    ix = idx & 1023; iy = idx >> 10
    sig = 2 * popcount(idx) - 16
    F0 = sig == 0
    # the proof's set
    PA = np.zeros(1 << 16, dtype=bool)
    for v in range(j0 + 1, a3 + 1):
        for e in es:
            d = 3**v * e
            both_d = bX[d][ix] & bY[d][iy]
            both_e = bX[e][ix] & bY[e][iy]
            PA |= both_d & ~both_e
    PA0 = PA & ~F0
    # Lemma T for two classes, checked: above the split level U is bad at d exactly if both parts are
    for v in range(j0 + 1, a3 + 1):
        for e in es:
            d = 3**v * e
            assert np.array_equal(bU[d], bX[d][ix] & bY[d][iy]), ('Lemma T', d)
    # Z(U), N'(U), III
    Np = np.zeros(1 << 16, dtype=bool)
    for e in es:
        if e > 1: Np |= bU[e]
    Np &= ~F0
    Z = np.zeros(1 << 16, dtype=bool); III = Z.copy()
    for e in es:
        clean = np.ones(1 << 16, dtype=bool)
        for g in divisors(e): clean &= ~bU[g]
        for j in range(1, a3 + 1):
            Z |= bU[3**j * e] & clean
            if j > j0: III |= bU[3**j * e]
    IIIo = III & ~F0 & ~Np
    incl = not bool((Z & ~PA0).any())
    print(f"{label} n = {n}: j_0 = {j0}; |P_A| = {int(PA0.sum())} (without the clause on the sums: {int(PA.sum())}); "
          f"|Z(U)| = {int(Z.sum())}; |III \\ (F_0 u N')| = {int(IIIo.sum())}; |III \\ F_0| = {int((III & ~F0).sum())}; "
          f"|N'(U)| = {int(Np.sum())}; |Z n N'| = {int((Z & Np).sum())}; III° in Z: {not bool((IIIo & ~Z).any())}; "
          f"Z in P_A: {incl}; P_A <= 828: {int(PA0.sum()) <= 828}; Z <= 828: {int(Z.sum()) <= 828}")
    assert incl, 'Z(U) is not inside the proof set'
    return int(PA0.sum()), int(Z.sum())

if __name__ == '__main__':
    n = int(sys.argv[1])
    X = [int(t) for t in sys.argv[2].split(',')]; Y = [int(t) for t in sys.argv[3].split(',')]
    assert len(X) == 10 and len(Y) == 6
    run(n, X, Y)
