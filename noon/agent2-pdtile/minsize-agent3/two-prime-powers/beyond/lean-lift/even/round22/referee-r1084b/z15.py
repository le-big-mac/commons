# Referee's exhaustive count on Z_15: ALL multisets of twenty-two elements on Z_15 with 3-split (10,8,4)
# (X in one class modulo 3, Y in a second, Z in the third), by the structure of 5 alone.
# On Z_15 a signing is bad at 15 iff the slices of X, Y, Z at a root of order 5 are equal (Lemma T / (F1)), that is
# iff for the class sums s_C(c) (C = X, Y, Z; c a class modulo 5) the differences s_X(c) - s_Z(c) = k1 and
# s_Y(c) - s_Z(c) = k2 do not depend on c.  5 k1 = sigma(X) - sigma(Z), 5 k2 = sigma(Y) - sigma(Z), so k1, k2 in {0, +-2}
# and |k1 - k2| <= 2; (k1, k2) != (0, 0) gives a signing with unequal sums whose total 3 sigma(Z) + 5 (k1 + k2) is not 0.
# So |S'| = sum over (k1, k2) in {(+-2, 0) [S_X], (0, +-2) [S_Y], (2, 2), (-2, -2) [S_ZD]} of prod_c g_c(k1, k2),
#   g_c(k1, k2) = sum_s C(z_c, (z_c + s)/2) C(x_c, (x_c + s + k1)/2) C(y_c, (y_c + s + k2)/2),
# and |N'| = sum over k != 0 of prod_c C(n_c, (n_c + k)/2), n_c = x_c + y_c + z_c.
# The formulas are checked against the count from the definition (rf_lib) on random multisets (mode 'check').
import sys, itertools, random
import numpy as np
from math import comb

def C(n, twice):
    # number of signings of n elements with sum t, given twice = n + t
    if twice < 0 or twice > 2 * n or twice % 2:
        return 0
    return comb(n, twice // 2)

KS = [(2, 0), (-2, 0), (0, 2), (0, -2), (2, 2), (-2, -2)]
g = np.zeros((11, 9, 5, 6), dtype=np.int64)
for x in range(11):
    for y in range(9):
        for z in range(5):
            for t, (k1, k2) in enumerate(KS):
                tot = 0
                for s in range(-4, 5):
                    tot += C(z, z + s) * C(x, x + s + k1) * C(y, y + s + k2)
                g[x, y, z, t] = tot
cn = np.zeros((23, 4), dtype=np.int64)
for n_ in range(23):
    for t, k in enumerate((2, -2, 4, -4)):
        cn[n_, t] = C(n_, n_ + k)

def formula(xc, yc, zc):
    S = [1] * 6
    for c in range(5):
        for t in range(6):
            S[t] *= int(g[xc[c], yc[c], zc[c], t])
    N = 0
    for t in range(4):
        p = 1
        for c in range(5):
            p *= int(cn[xc[c] + yc[c] + zc[c], t])
        N += p
    return S[0] + S[1], S[2] + S[3], S[4] + S[5], N

def comps(s, k):
    if k == 1:
        yield (s,)
        return
    for a in range(s + 1):
        for rest in comps(s - a, k - 1):
            yield (a,) + rest

mode = sys.argv[1]
if mode == 'check':
    import rf_lib as L
    rng = random.Random(5)
    done = 0
    for rep in range(12):
        xr = [rng.randrange(5) for _ in range(10)]
        yr = [rng.randrange(5) for _ in range(8)]
        zr = [rng.randrange(5) for _ in range(4)]
        if rep % 3 == 0:
            xr = [rng.choice([0, 1]) for _ in range(10)]
        if rep % 4 == 1:
            yr = [rng.choice([2, 3]) for _ in range(8)]
            zr = [rng.choice([2, 3]) for _ in range(4)]
        B = [(6 * r) % 15 for r in xr] + [(6 * r + 10) % 15 for r in yr] + [(6 * r + 5) % 15 for r in zr]
        # residues: 6r = 0 mod 3 and = r mod 5;  +10 = 1 mod 3, 0 mod 5;  +5 = 2 mod 3, 0 mod 5
        P = L.pieces22(B, 15)
        assert P['sizes'] == (10, 8, 4)
        xc = [sum(1 for i in P['X'] if B[i] % 5 == c) for c in range(5)]
        yc = [sum(1 for i in P['Y'] if B[i] % 5 == c) for c in range(5)]
        zc = [sum(1 for i in P['Z'] if B[i] % 5 == c) for c in range(5)]
        f = formula(xc, yc, zc)
        cnt = (int(P['SX'].sum()), int(P['SY'].sum()), int(P['SZD'].sum()), int(P['Np'].sum()))
        assert f == cnt, (B, f, cnt)
        done += 1
    print('the formulas for S_X, S_Y, S_ZD, N\' on Z_15 agree with the count from the definition on', done, 'random multisets')
else:
    # all structures: x-composition up to the order of the five classes (sorted), y and z all compositions
    xparts = sorted(set(tuple(sorted(c, reverse=True)) for c in comps(10, 5)))
    Y = np.array(list(comps(8, 5)), dtype=np.int64)       # 495
    Zc = np.array(list(comps(4, 5)), dtype=np.int64)      # 70
    best = {}
    def keep(name, val, rec):
        if name not in best or val > best[name][0]:
            best[name] = (val, rec)
    total = 0
    for xc in xparts:
        S = np.ones((6, len(Y), len(Zc)), dtype=np.int64)
        N = np.ones((4, len(Y), len(Zc)), dtype=np.int64)
        for c in range(5):
            gc = g[xc[c]]                                  # 9 x 5 x 6
            blk = gc[Y[:, c]][:, Zc[:, c]]                 # 495 x 70 x 6
            S *= np.moveaxis(blk, 2, 0)
            nc = xc[c] + Y[:, c][:, None] + Zc[:, c][None, :]
            for t in range(4):
                N[t] *= cn[nc, t]
        SX, SY, SZD = S[0] + S[1], S[2] + S[3], S[4] + S[5]
        Sp = SX + SY + SZD
        Np = N.sum(axis=0)
        total += Sp.size
        for name, arr in (('S_X', SX), ('S_Y', SY), ('S_ZD', SZD), ("S'", Sp), ("N'", Np), ("S' + N'", Sp + Np)):
            j = np.unravel_index(int(arr.argmax()), arr.shape)
            keep(name, int(arr[j]), (xc, tuple(int(v) for v in Y[j[0]]), tuple(int(v) for v in Zc[j[1]]),
                                     int(SX[j]), int(SY[j]), int(SZD[j]), int(Np[j])))
        # the trade: for N' at its largest (7692), the largest S'; and S' + N' with N' >= 7000
        m1 = np.where(Np == 7692, Sp, -1)
        j = np.unravel_index(int(m1.argmax()), m1.shape)
        if m1[j] >= 0:
            keep("S' beside N' = 7692", int(m1[j]), (xc, tuple(int(v) for v in Y[j[0]]), tuple(int(v) for v in Zc[j[1]]),
                                                      int(SX[j]), int(SY[j]), int(SZD[j]), int(Np[j])))
        assert SX.max() <= 1848 and SY.max() <= 1680 and SZD.max() <= 136 and Sp.max() <= 4196 and Np.max() <= 8206
    print('structures of 5 counted (x up to the order of the classes, y and z all placings):', total)
    print('largest values on Z_15, with (x by class; y by class; z by class; S_X, S_Y, S_ZD, N\'):')
    for name in ('S_X', 'S_Y', 'S_ZD', "S'", "N'", "S' + N'", "S' beside N' = 7692"):
        print('  ', name, ':', best[name])
