"""R18a: a second counter, sharing no code with exactn.py / lib22.py: floating point from the definition.
For every divisor d of n the sums  sum_b eps_b zeta^b  (zeta = exp(2 pi i / d)) over all signings, by doubling;
bad at d iff |sum| < 1e-7.  Then the pieces T, S, W, N' of a multiset with first split (m-4,2,2) by their definitions.
usage: float22.py n:b1,...,bm [n:...]     prints the pieces; with 'record' as the first argument: the record, asserted."""
import sys, cmath, math
import numpy as np


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def bad_at(B, d):
    s = np.zeros(1, dtype=np.complex128)
    for b in B:                      # element i <-> bit i (bit set = sign -1): build from the LAST element down
        pass
    for b in reversed(B):
        z = cmath.exp(2j * math.pi * (b % d) / d)
        s = np.concatenate([s + z, s - z])
    # index bits: the first processed element (last of B) is the HIGHEST bit after all concatenations?  each
    # concatenation appends a new top bit for the element just processed, so the last processed (B[0]) is the top bit.
    return np.abs(s) < 1e-7


def pieces(B, n):
    m = len(B)
    j0 = 1
    while len(set(b % 3 ** j0 for b in B)) == 1: j0 += 1
    cls = {}
    for b in B: cls.setdefault(b % 3 ** j0, []).append(b)
    parts = sorted(cls.values(), key=lambda v: -len(v))
    assert [len(p) for p in parts][1:] == [2, 2]
    # order: P', P, C  so that (after the doubling above) B[0] is the top bit; sums by bit position
    order = parts[2] + parts[1] + parts[0]
    N = 1 << m
    ar = np.arange(N, dtype=np.int64)
    def sig(bits):
        s = np.zeros(N, dtype=np.int8)
        for i in bits: s += (1 - 2 * ((ar >> i) & 1)).astype(np.int8)
        return s
    # element order[k] sits at bit m-1-k
    sQ = sig([m - 1, m - 2]); sP = sig([m - 3, m - 4]); sC = sig(range(m - 4))
    F0 = (sQ + sP + sC) == 0
    Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool); Bad = np.zeros(N, dtype=bool)
    for d in divisors(n):
        a = bad_at(order, d)
        if d == 1: assert (a == F0).all()
        Bad |= a
        k = 0; e = d
        while e % 3 == 0: e //= 3; k += 1
        if k == 0: Np |= a
        elif k == j0: II |= a
        elif k > j0: III |= a
    Np &= ~F0
    eq = (sC == sP) & (sP == sQ)
    T = II & ~F0 & eq; S = II & ~F0 & ~eq & ~Np; W = III & ~F0 & ~Np
    xw = len(np.unique(np.flatnonzero(W) & ((1 << (m - 4)) - 1)))
    return dict(total=int(Bad.sum()), out0=int((Bad & ~F0).sum()), T=int(T.sum()), S=int(S.sum()), W=int(W.sum()), Np=int(Np.sum()), XW=xw)


if __name__ == '__main__':
    args = sys.argv[1:]
    if args and args[0] == 'record':
        pairs = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
        r = pieces(sorted(pairs + pairs), 93555)
        print('record on Z_93555:', r)
        assert r == dict(total=836930, out0=131498, T=87516, S=2048, W=33728, Np=8206, XW=8432)
        print('asserted: 836930 = 705432 + 87516 + 2048 + 33728 + 8206, X_W = 8432')
        args = args[1:]
    for a in args:
        n, bs = a.split(':'); n = int(n); B = [int(x) for x in bs.lstrip('=').split(',')]
        print(n, B, pieces(B, n), flush=True)
