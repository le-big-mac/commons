# Remark O: its two multisets on Z_105 counted from the definition (all signings, every divisor), with the weights
# Wt(X u Z) of Lemma S1084+ and W_Y of Statement Y formed from N'(X u Z), N'(Y u Z) counted from the definition.
import math
import numpy as np
from rf_lib import *
from s2_tests import nsign

def study(label, n, B):
    m = len(B); rng = np.random.default_rng(5)
    pos = {r: [i for i, b in enumerate(B) if b % 3 == r] for r in range(3)}
    sizes = tuple(len(pos[r]) for r in range(3))
    idx = np.arange(1 << m, dtype=np.int64)
    def csum(part):
        s = np.zeros(1 << m, dtype=np.int8)
        for i in part: s += (((idx >> i) & 1) * 2 - 1).astype(np.int8)
        return s
    sx, sy, sz = csum(pos[0]), csum(pos[1]), csum(pos[2])
    F0 = (sx.astype(np.int16) + sy + sz) == 0
    II = np.zeros(1 << m, bool); N = II.copy(); bad = II.copy()
    for d in divisors(n):
        mk = bad_mask_big(B, d, rng); bad |= mk
        if v3(d) == 0: N |= mk
        else: II |= mk
    E = (sx == sy) & (sy == sz) & (sx != 0)
    Sp = II & ~F0 & ~((sx == sy) & (sy == sz)); Np = N & ~F0
    SX = Sp & (sy == sz); SY = Sp & (sx == sz); SZD = Sp & (sz != sx) & (sz != sy)
    X = [B[i] for i in pos[0]]; Y = [B[i] for i in pos[1]]; Z = [B[i] for i in pos[2]]
    def weight(C, Zc, big):
        A = C + Zc; S = signs(len(A)); s = S.sum(axis=1)
        Nn = np.zeros(1 << len(A), bool)
        for e in divisors(n):
            if e % 3: Nn |= bad_mask(A, e)
        Nn &= (s != 0)
        tau = -S[:, len(C):].sum(axis=1)
        return int(Nn.sum()), sum(nsign(big, int(t)) for t in tau[Nn])
    nxz, wt = weight(X, Z, 8); nyz, wy = weight(Y, Z, 10)
    print("%s: Z_%d, first split %s: %d bad signings; |E| %d, |S_X| %d, |S_Y| %d, |S_ZD| %d, |N'| %d, |S' u N'| %d, |E n N'| %d, |S' n N'| %d, |(S' u N') minus E| %d" % (
        label, n, sizes, int(bad.sum()), int(E.sum()), int(SX.sum()), int(SY.sum()), int(SZD.sum()), int(Np.sum()), int((Sp | Np).sum()), int((E & Np).sum()), int((Sp & Np).sum()), int(((Sp | Np) & ~E).sum())))
    print("   |N'(X u Z)| = %d, Wt(X u Z) = %d; |N'(Y u Z)| = %d, W_Y = %d; 705432 + 100800 + |(S' u N') minus E| = %d" % (nxz, wt, nyz, wy, 705432 + 100800 + int(((Sp | Np) & ~E).sum())), flush=True)

study("Remark O (1)", 105, [0, 0, 3, 3, 5, 5, 20, 20, 22, 22, 36, 36, 39, 39, 58, 58, 72, 72, 91, 91, 94, 94])
study("Remark O (2)", 105, [0, 21, 21, 21, 40, 42, 42, 42, 49, 49, 49, 50, 55, 63, 63, 63, 65, 70, 70, 70, 80, 95])
