"""Referee, second look: the multiset of the row on Z_467775 = 3^5 5^2 7 11 said to have 834302 bad signings, counted
from the definition: all 4194304 signings by halves, every divisor, integer vectors of the elements in the tensor basis
(formed for the elements only), exact comparison of whole vectors (a key on the first columns, then the full rows)."""
import sys, time
import numpy as np
import ref_lib as L
import ref_c2a as C2

BASE = [61779, 156425, 173229, 211045, 235503, 310730, 338215, 417852, 428076, 464526, 465385]


def rows_int8(S, V, chunk=16384):
    out = np.empty((S.shape[0], V.shape[1]), dtype=np.int8)
    Sf = S.astype(np.float32)
    for c0 in range(0, V.shape[1], chunk):
        out[:, c0:c0 + chunk] = np.rint(Sf @ V[:, c0:c0 + chunk].astype(np.float32)).astype(np.int8)
    return out


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 467775
    t0 = time.time()
    vals = sorted(x % n for x in BASE)
    B = [x for x in vals for _ in (0, 1)]
    cls = {}
    for i, b in enumerate(B):
        cls.setdefault(b % 3, []).append(i)
    parts = sorted(cls.values(), key=lambda t: -len(t))
    assert [len(t) for t in parts] == [12, 6, 4], [len(t) for t in parts]
    Bs = [B[i] for i in parts[0] + parts[1] + parts[2]]
    j0 = 1
    S = L.signs(11)
    size = 1 << 22
    F0 = np.zeros(size, dtype=bool)
    N = np.zeros(size, dtype=bool)
    II = np.zeros(size, dtype=bool)
    III = np.zeros(size, dtype=bool)
    ALL = np.zeros(size, dtype=bool)
    first = {}
    KEY = 4096
    for d in L.divisors(n):
        V1 = np.stack([C2.vec_of(a, d) for a in Bs[:11]])
        V2 = np.stack([C2.vec_of(a, d) for a in Bs[11:]])
        U = rows_int8(S, V1)
        W = rows_int8(-S, V2)
        k = min(KEY, U.shape[1])
        tab = {}
        for a in range(U.shape[0]):
            tab.setdefault(U[a, :k].tobytes(), []).append(a)
        tab = {key: np.array(v, dtype=np.int64) for key, v in tab.items()}
        flag = np.zeros(size, dtype=bool)
        for b in range(W.shape[0]):
            hit = tab.get(W[b, :k].tobytes())
            if hit is None:
                continue
            if k < U.shape[1]:
                ok = (U[hit, k:] == W[b, k:]).all(axis=1)
                hit = hit[ok]
            flag[hit + (b << 11)] = True
        new = flag & ~ALL
        first[d] = int(new.sum())
        ALL |= flag
        v = L.v3(d)
        if d == 1:
            F0 |= flag
        if v == 0:
            N |= flag
        if v == j0:
            II |= flag
        if v > j0:
            III |= flag
        del U, W, tab
    idx = np.arange(size, dtype=np.int64)
    def csum(lo, hi):
        s = np.zeros(size, dtype=np.int8)
        for i in range(lo, hi):
            s += (1 - 2 * ((idx >> i) & 1)).astype(np.int8)
        return s
    sX, sY, sZ = csum(0, 12), csum(12, 18), csum(18, 22)
    assert bool((F0 == ((sX + sY + sZ) == 0)).all()) and int(F0.sum()) == 705432
    E = (sX == sY) & (sY == sZ) & (sX != 0)
    Np = N & ~F0
    Sp = II & ~F0 & ~E
    IIIo = III & ~F0 & ~Np
    assert bool(((E | Sp | IIIo | Np) == (ALL & ~F0)).all()) and not bool((E & ~II).any())
    print('Z_%d %s' % (n, vals))
    print('   bad signings %d (outside F_0: %d); |E| = %d; |III°| = %d; |S\'| = %d (of it in N\': %d); |N\'(B)| = %d; the four sets disjoint: %s'
          % (int(ALL.sum()), int((ALL & ~F0).sum()), int(E.sum()), int(IIIo.sum()), int(Sp.sum()), int((Sp & Np).sum()), int(Np.sum()),
             int(E.sum()) + int(IIIo.sum()) + int(Sp.sum()) + int(Np.sum()) == int((ALL & ~F0).sum())))
    print('   by the least divisor:', ', '.join('%d: %d' % (d, c) for d, c in sorted(first.items()) if c))
    print('   %.0f seconds' % (time.time() - t0))


if __name__ == '__main__':
    main()
