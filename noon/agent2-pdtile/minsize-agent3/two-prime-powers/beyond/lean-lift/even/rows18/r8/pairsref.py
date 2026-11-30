"""Role R8, ADDED AFTER THE REPORTS: for the named multisets of a file: n_X, n_Y, n_Z, |T_X|, |T_Y|, |T_Z| and the pair counts
P_X, P_Y, P_Z of Remark E864'' (a) (pairs of signings of N' of the two sub-multisets that contain the class, agreeing on
it and bad at ONE common divisor prime to 3), and the divisors at which the signings of the three sets N' are bad.
usage: pairsref.py FILE"""
import sys
import numpy as np
import lib18, r8lib
def vec_of(i, m): return [1] + [(-1 if (i >> (k - 1)) & 1 else 1) for k in range(1, m)]
for line in open(sys.argv[1]):
    com = line.split('#')[1].strip() if '#' in line else ''
    line = line.split('#')[0].strip()
    if not line: continue
    n, bs = line.split(':'); n = int(n); B = [int(x) for x in bs.split(',')]
    out = r8lib.pieces(B, n, masks=True); X, Y, Z = out['classes']; A = out['masks']['A']; Sm = out['masks']['S']
    BX = [B[k] for k in X]; BY = [B[k] for k in Y]; BZ = [B[k] for k in Z]
    subs = {'X': BY + BZ, 'Y': BX + BZ, 'Z': BX + BY}
    divs = [d for d in lib18.divisors(n) if d % 3 and d > 1]; raw = {}; Np = {}; where = {}
    for c, M in subs.items():
        m = len(M); S = lib18.signs(m); nz = r8lib.sums_of(m) != 0
        raw[c] = {d: lib18.bad_at(M, d, S) & nz for d in divs}
        Np[c] = np.zeros(len(S), dtype=bool)
        for d in divs: Np[c] |= raw[c][d]
        where[c] = sorted(d for d in divs if raw[c][d].any())
    def pairs(c1, c2, pos1, pos2):
        cnt = 0
        for a in np.nonzero(Np[c1])[0]:
            pa = [vec_of(int(a), len(subs[c1]))[k] for k in pos1]
            for b in np.nonzero(Np[c2])[0]:
                pb = [vec_of(int(b), len(subs[c2]))[k] for k in pos2]
                if (pa == pb or pa == [-x for x in pb]) and any(raw[c1][d][a] and raw[c2][d][b] for d in divs): cnt += 2
        return cnt
    sX = A[:, X].sum(axis=1, dtype=np.int64); sY = A[:, Y].sum(axis=1, dtype=np.int64); sZ = A[:, Z].sum(axis=1, dtype=np.int64)
    t = [2 * int((Sm & (a != b) & (a != c)).sum()) for a, b, c in ((sX, sY, sZ), (sY, sX, sZ), (sZ, sX, sY))]
    nn = [2 * int(Np[c].sum()) for c in 'XYZ']
    P = [pairs('Z', 'Y', range(0, 8), range(0, 8)), pairs('Z', 'X', range(8, 14), range(0, 6)), pairs('Y', 'X', range(8, 12), range(6, 10))]
    print("Z_%d %s: n_X, n_Y, n_Z = %s; n_Y n_Z/2, n_X n_Z/2, n_X n_Y/2 = %s; P_X, P_Y, P_Z = %s; |T_X|, |T_Y|, |T_Z| = %s; |S'| = %d; divisors prime to 3 at which a signing of N'(Y u Z) is bad: %s; of N'(X u Z): %s; of N'(X u Y): %s  [%s]"
          % (n, sorted(B), nn, [nn[1] * nn[2] // 2, nn[0] * nn[2] // 2, nn[0] * nn[1] // 2], P, t, out['S'], where['X'], where['Y'], where['Z'], com), flush=True)
