# Referee's count on twenty-four elements, from the definition: all 2^24 signings, every divisor of the
# modulus, by meeting two halves (14 low elements against 10 high elements) on the integer forms of refpairs.
# It forms III° = III(B) minus (F_0 u N'(B)) and holds its signings against the set of pairs PP(X, Y).
import sys, time
import numpy as np
import refpairs as R


def bad24(elems, d):
    F = R.forms(elems, d)                    # 24 x f
    f = F.shape[1]
    out = np.zeros(1 << 24, bool)
    if f == 0:
        out[:] = True
        return out
    lo = (R.signs(14) @ F[:14]).astype(np.int16)
    hi = (-(R.signs(10) @ F[14:])).astype(np.int16)
    lo = np.ascontiguousarray(lo)
    hi = np.ascontiguousarray(hi)
    tab = {}
    for h in range(1 << 10):
        tab.setdefault(hi[h].tobytes(), []).append(h)
    tab = {k: np.array(hs, dtype=np.int64) << 14 for k, hs in tab.items()}
    for l in range(1 << 14):
        hs = tab.get(lo[l].tobytes())
        if hs is not None:
            out[hs | l] = True
    return out


def main():
    t0 = time.time()
    cases = [
        ('the multiset of Remark L (4) on Z_405', [0, 0, 1, 1, 84, 84, 87, 87, 136, 136, 249, 249, 261, 261, 271, 271, 327, 327, 333, 333, 326, 326, 326, 326], 405),
        ('the best multiset known of the row on Z_8505', [492, 492, 756, 756, 783, 783, 1950, 1950, 2189, 2189, 3888, 3888, 4394, 4394, 5106, 5106, 6319, 6319, 6319, 6319, 7050, 7050, 7544, 7544], 8505),
    ]
    for name, B, n in cases:
        K = R.v3(n)
        m = n // 3 ** K
        j0 = None
        for j in range(1, K + 1):
            if len(set(b % 3 ** j for b in B)) > 1:
                j0 = j
                break
        cl = {}
        for b in B:
            cl.setdefault(b % 3 ** j0, []).append(b)
        cls = sorted(cl.values(), key=lambda c: -len(c))
        assert [len(c) for c in cls] == [14, 6, 4]
        X, Y, Z = cls
        order = X + Y[:0]            # the low half is X (fourteen elements), the high half Y then Z
        elems = X + Y + Z
        idx = np.arange(1 << 24)
        ssum = np.zeros(1 << 24, np.int16)
        for i in range(24):
            ssum += (((idx >> i) & 1) * 2 - 1).astype(np.int16)
        F0 = ssum == 0
        Np = np.zeros(1 << 24, bool)
        III = np.zeros(1 << 24, bool)
        II = np.zeros(1 << 24, bool)
        allbad = np.zeros(1 << 24, bool)
        for e in R.divisors(m):
            for v in range(K + 1):
                bd = bad24(elems, 3 ** v * e)
                allbad |= bd
                if v == 0:
                    Np |= bd
                elif v == j0:
                    II |= bd
                elif v > j0:
                    III |= bd
        Np &= ~F0
        IIIo = III & ~F0 & ~Np
        nbad = int(allbad.sum())
        s = np.nonzero(IIIo)[0]
        eta = s & 16383
        kap = (s >> 14) & 63
        zet = s >> 20
        pairs = set(zip(eta.tolist(), kap.tolist()))
        # the set PP(X, Y) on the two classes alone, from the definition
        IX = R.Info(X, n)
        IY = R.Info(Y, n)
        P = np.zeros((1 << 14, 64), bool)
        for e in IX.es:
            h = np.zeros_like(P)
            for e2 in IX.es:
                if e % e2 == 0:
                    h |= np.outer(IX.T[(0, e2)], IY.T[(0, e2)])
            for v in range(1, K + 1):
                P |= np.outer(IX.T[(v, e)], IY.T[(v, e)]) & ~h
        P &= (IX.sum[:, None] + IY.sum[None, :]) != 0
        inP = all(P[a, b] for a, b in pairs)
        zs = R.sums(4)[zet]
        print('%s: bad signings %d; outside F_0 %d; |N\'(B)| = %d; |III minus F_0| = %d; |III°| = %d; pairs (eta, kappa) that occur in III°: %d; |PP(X, Y)| = %d; every pair of III° lies in PP: %s; the part on Z has sum 0 throughout: %s; 6 |PP| = %d; %.0f s'
              % (name, nbad, int((allbad & ~F0).sum()), int(Np.sum()), int((III & ~F0).sum()), len(s), len(pairs), int(P.sum()), inP, bool((zs == 0).all()), 6 * int(P.sum()), time.time() - t0), flush=True)
        assert inP and (zs == 0).all() and len(s) <= 6 * int(P.sum())


main()
