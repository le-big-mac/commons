# Referee's recount, second look, of the two multisets of twenty-four elements of Remark L (4) (the other
# referee's): all 2^24 signings, every divisor, by two halves on the integer forms of refpairs.
#   Z_1155: |N'(B)| = 30928, |N'(A')| = 2178, 3120748 bad signings (the text)
#   Z_105:  |S'| = 8352, W+(A) = 8864, |N'(A)| = 512 (the text)
import sys, time
from math import comb
import numpy as np
import refpairs as R


def bad_halves(elems, d, low):
    m = len(elems)
    F = R.forms(elems, d)
    out = np.zeros(1 << m, bool)
    if F.shape[1] == 0:
        out[:] = True
        return out
    lo = np.ascontiguousarray((R.signs(low) @ F[:low]).astype(np.int16))
    hi = np.ascontiguousarray((-(R.signs(m - low) @ F[low:])).astype(np.int16))
    tab = {}
    for h in range(1 << (m - low)):
        tab.setdefault(hi[h].tobytes(), []).append(h)
    tab = {k: np.array(hs, dtype=np.int64) << low for k, hs in tab.items()}
    for l in range(1 << low):
        hs = tab.get(lo[l].tobytes())
        if hs is not None:
            out[hs | l] = True
    return out


def bitsum(m, idxs):
    a = np.arange(1 << m)
    s = np.zeros(1 << m, np.int16)
    for i in idxs:
        s += (((a >> i) & 1) * 2 - 1).astype(np.int16)
    return s


def nprime(elems, n, low):
    K = R.v3(n)
    mm = n // 3 ** K
    m = len(elems)
    N = np.zeros(1 << m, bool)
    for e in R.divisors(mm):
        N |= bad_halves(elems, e, low)
    N &= bitsum(m, range(m)) != 0
    return N


def main():
    t0 = time.time()
    cases = [('Z_1155', [b for r in (0, 18, 155, 191, 192, 228, 385, 402, 751, 769, 981, 999) for b in (r, r)], 1155),
             ('Z_105', [b for r in (15, 33, 36, 51, 69, 87, 102) for b in (r, r)] + [70] * 6 + [35] * 4, 105),
             ('the best multiset known, Z_8505', [492, 492, 756, 756, 783, 783, 1950, 1950, 2189, 2189, 3888, 3888, 4394, 4394, 5106, 5106, 6319, 6319, 6319, 6319, 7050, 7050, 7544, 7544], 8505)]
    for name, B, n in cases:
        K = R.v3(n)
        mm = n // 3 ** K
        j0 = None
        for j in range(1, K + 1):
            if len(set(b % 3 ** j for b in B)) > 1:
                j0 = j
                break
        cl = {}
        for b in B:
            cl.setdefault(b % 3 ** j0, []).append(b)
        cls = sorted(cl.values(), key=lambda c: -len(c))
        assert [len(c) for c in cls] == [14, 6, 4], [len(c) for c in cls]
        X, Y, Z = cls
        elems = X + Y + Z
        ssum = bitsum(24, range(24))
        F0 = ssum == 0
        Np = np.zeros(1 << 24, bool)
        II = np.zeros(1 << 24, bool)
        III = np.zeros(1 << 24, bool)
        allbad = np.zeros(1 << 24, bool)
        for e in R.divisors(mm):
            for v in range(K + 1):
                bd = bad_halves(elems, 3 ** v * e, 14)
                allbad |= bd
                if v == 0:
                    Np |= bd
                elif v == j0:
                    II |= bd
                else:
                    III |= bd
        Np &= ~F0
        sx = bitsum(24, range(14))
        sy = bitsum(24, range(14, 20))
        sz = bitsum(24, range(20, 24))
        alleq = (sx == sy) & (sy == sz)
        Sp = II & ~F0 & ~alleq
        Eset = alleq & ~F0
        IIIo = III & ~F0 & ~Np
        # A' = X u Y (twenty elements), A = X u Z (eighteen)
        NA2 = nprime(X + Y, n, 14)
        A = X + Z
        NA = nprime(A, n, 14)
        tz = -bitsum(18, range(14, 18))
        idx = np.nonzero(NA)[0]
        wplus = sum(comb(6, (6 + int(t)) // 2) + 1 for t in tz[idx])
        wsum = sum(comb(6, (6 + int(t)) // 2) for t in tz[idx])
        NYZ = nprime(Y + Z, n, 6)
        print('%s %s: 3-split (14,6,4) at level %d; bad signings %d; outside F_0 %d; |E| = %d (in II: %s); |N\'(B)| = %d; |S\'| = %d; |III°| = %d; |N\'(A\')| = %d; |N\'(A)| = %d; W+(A) = %d; the sum of w over N\'(A) = %d; |N\'(Y u Z)| = %d; %.0f s'
              % (name, B, j0, int(allbad.sum()), int((allbad & ~F0).sum()), int(Eset.sum()), bool((Eset & ~II).sum() == 0), int(Np.sum()), int(Sp.sum()), int(IIIo.sum()), int(NA2.sum()), len(idx), wplus, wsum, int(NYZ.sum()), time.time() - t0), flush=True)
        assert int(Sp.sum()) <= wplus + int(NA2.sum())
        if int(NYZ.sum()) == 0:
            assert int(Sp.sum()) <= wsum, 'Remark S+ (ii)'
            print('   N\'(Y u Z) is empty and |S\'| <= the sum of w over N\'(A) (Remark S+ (ii)): %d <= %d' % (int(Sp.sum()), wsum))


main()
