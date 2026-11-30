"""Role R8, LAST REPLACEMENTS: for the named multisets of a file, the numbers of pairs of signings of N' of the two
sub-multisets that contain a class and AGREE on it (up to the common sign), (a) whatever the divisors (Q_X, Q_Y, Q_Z)
and (b) bad at one common divisor prime to 3 (P_X, P_Y, P_Z, as pairsref.py); and how many signings of N'(Y u Z) have ten
equal signs, of N'(X u Y) six equal signs on Y, of N'(X u Z) four equal signs on Z.
usage: pairsref2.py FILE"""
import sys
import numpy as np
import lib18, r8lib
def vec_of(i, m): return [1] + [(-1 if (i >> (k - 1)) & 1 else 1) for k in range(1, m)]
for line in open(sys.argv[1]):
    com = line.split('#')[1].strip() if '#' in line else ''
    line = line.split('#')[0].strip()
    if not line: continue
    n, bs = line.split(':'); n = int(n); B = [int(x) for x in bs.split(',')]
    out = r8lib.pieces(B, n, masks=True); X, Y, Z = out['classes']
    BX = [B[k] for k in X]; BY = [B[k] for k in Y]; BZ = [B[k] for k in Z]
    subs = {'X': BY + BZ, 'Y': BX + BZ, 'Z': BX + BY}
    divs = [d for d in lib18.divisors(n) if d % 3 and d > 1]; raw = {}; Np = {}
    for c, M in subs.items():
        m = len(M); S = lib18.signs(m); nz = r8lib.sums_of(m) != 0
        raw[c] = {d: lib18.bad_at(M, d, S) & nz for d in divs}
        Np[c] = np.zeros(len(S), dtype=bool)
        for d in divs: Np[c] |= raw[c][d]
    def pairs(c1, c2, pos1, pos2, common):
        cnt = 0
        for a in np.nonzero(Np[c1])[0]:
            pa = [vec_of(int(a), len(subs[c1]))[k] for k in pos1]
            for b in np.nonzero(Np[c2])[0]:
                pb = [vec_of(int(b), len(subs[c2]))[k] for k in pos2]
                if (pa == pb or pa == [-x for x in pb]) and (not common or any(raw[c1][d][a] and raw[c2][d][b] for d in divs)): cnt += 2
        return cnt
    args = (('Z', 'Y', range(0, 8), range(0, 8)), ('Z', 'X', range(8, 14), range(0, 6)), ('Y', 'X', range(8, 12), range(6, 10)))
    Q = [pairs(*a, False) for a in args]; P = [pairs(*a, True) for a in args]
    def equal_on(c, pos):
        k = 0
        for a in np.nonzero(Np[c])[0]:
            v = [vec_of(int(a), len(subs[c]))[i] for i in pos]
            if len(set(v)) == 1: k += 2
        return k
    nn = [2 * int(Np[c].sum()) for c in 'XYZ']
    print("Z_%d %s: n_X, n_Y, n_Z = %s; pairs that agree on the common class whatever the divisors, Q_X, Q_Y, Q_Z = %s; pairs that agree and are bad at one common divisor, P_X, P_Y, P_Z = %s; signings of N'(Y u Z) with ten equal signs: %d of %d; of N'(X u Y) with six equal signs on Y: %d of %d; of N'(X u Z) with four equal signs on Z: %d of %d  [%s]"
          % (n, sorted(B), nn, Q, P, equal_on('X', range(0, 10)), nn[0], equal_on('Z', range(8, 14)), nn[2], equal_on('Y', range(8, 12)), nn[1], com), flush=True)
