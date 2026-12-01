"""Referee: a multiset of twenty-two elements counted from the definition (all 4194304 signings, every divisor, by halves):
bad signings, E, S', III° = III minus (F_0 u N'), N'; and the number of pairs of the proof's set for its classes X, Y."""
import sys, time, random
import numpy as np
import ref_lib as L
import ref_pairs as RP


def analyse(B, n, label=''):
    t0 = time.time()
    M0 = L.Mod(n)
    j0, sp, parts = L.split(B, M0)
    assert sp == (12, 6, 4), sp
    order = parts[0] + parts[1] + parts[2]
    Bs = [B[i] for i in order]                    # X first, then Y, then Z
    M, bad = L.count22(Bs, n)
    idx = np.arange(1 << 22, dtype=np.int64)
    def csum(lo, hi):
        s = np.zeros(1 << 22, dtype=np.int8)
        for i in range(lo, hi):
            s += (1 - 2 * ((idx >> i) & 1)).astype(np.int8)
        return s
    sX, sY, sZ = csum(0, 12), csum(12, 18), csum(18, 22)
    tot = sX + sY + sZ
    F0 = bad[1]
    assert int(F0.sum()) == 705432 and bool((F0 == (tot == 0)).all())
    N = np.zeros(1 << 22, dtype=bool)
    II = np.zeros(1 << 22, dtype=bool)
    III = np.zeros(1 << 22, dtype=bool)
    ALL = np.zeros(1 << 22, dtype=bool)
    for d, fl in bad.items():
        ALL |= fl
        v = L.v3(d)
        if v == 0:
            N |= fl
        if v == j0:
            II |= fl
        if v > j0:
            III |= fl
    Np = N & ~F0
    E = (sX == sY) & (sY == sZ) & (sX != 0)
    assert int(E.sum()) == 100980 and not bool((E & ~II).any())
    Sp = II & ~F0 & ~E
    IIIo = III & ~F0 & ~Np
    cover = E | Sp | IIIo | Np
    assert bool((cover == (ALL & ~F0)).all())
    X, Y = Bs[:12], Bs[12:18]
    cnt, case, info = RP.check(X, Y, n)
    res = dict(bad=int(ALL.sum()), out=int((ALL & ~F0).sum()), IIIo=int(IIIo.sum()), IIIout=int((III & ~F0).sum()), Sp=int(Sp.sum()),
               Np=int(Np.sum()), SpNp=int((Sp | Np).sum()), pairs=cnt, case=case)
    print('%s Z_%d %s\n   bad %d (outside F_0: %d); |III°| = %d (III minus F_0: %d); |S\'| = %d; |N\'(B)| = %d; |S\' u N\'| = %d; pairs of the proof\'s set %d (6 times: %d), case %s; %.0f s'
          % (label, n, sorted(B), res['bad'], res['out'], res['IIIo'], res['IIIout'], res['Sp'], res['Np'], res['SpNp'], cnt, 6 * cnt, case, time.time() - t0), flush=True)
    if res['IIIo'] > 6 * cnt or res['IIIo'] > 18672 or res['Np'] > 8206 or res['bad'] > 836930:
        print('FAILURE OR RECORD: see the line above', flush=True)
    if res['IIIo'] > 18432:
        # clause (b): only if (C2a with N'(X) not empty) or ((8,2,2), v_Y > j_X, N'(X_8 u P) not empty)
        if not ((case.startswith('C2a') and info['Np']) or (case.startswith('C2b X=(8, 2, 2)') and info['IIout'] > 112)):
            print('FAILURE of clause (b)', flush=True)
    return res


def main():
    crt = RP.crt
    mode = sys.argv[1]
    if mode == 'named':
        q = 243
        x3 = [0, 81, 9, 18, 3, 6]
        x5 = [0, 1, 2, 3, 4, 4]
        y3 = [1, 28, 55]
        for rY, rZ in [(0, 1), (0, 0)]:
            B = [crt(r, q, a, 5) for r, a in zip(x3, x5) for _ in (0, 1)] + [crt(r, q, rY, 5) for r in y3 for _ in (0, 1)] + [crt(2, q, rZ, 5)] * 4
            analyse(B, q * 5, 'the text\'s built multiset (Y in class %d, Z in class %d modulo 5):' % (rY, rZ))
        # mine: all congruent modulo 5 (no prime but 3 acts): should have 6 * 3072
        B = [crt(r, q, 0, 5) for r in x3 for _ in (0, 1)] + [crt(r, q, 0, 5) for r in y3 for _ in (0, 1)] + [crt(2, q, 0, 5)] * 4
        analyse(B, q * 5, 'mine: the same 3-tree, all elements congruent modulo 5:')
        # mine: case (C2a) at 3032 pairs: X in one class modulo 9, Y split at level 2, Z four equal
        q = 729
        x3 = [9 * r for r in [0, 27, 3, 6, 1, 2]]
        y3 = [1, 4, 7]
        B = [crt(r, q, a, 5) for r, a in zip(x3, x5) for _ in (0, 1)] + [crt(r, q, 0, 5) for r in y3 for _ in (0, 1)] + [crt(2, q, 0, 5)] * 4
        analyse(B, q * 5, 'mine: case (C2a), Y splits below the split level of X:')
        RP.report(False)
        return
    seed = int(sys.argv[2])
    secs = float(sys.argv[3])
    rng = random.Random(seed)
    t0 = time.time()
    k = 0
    best = {}
    while time.time() - t0 < secs:
        K, m = rng.choice([(3, 5), (4, 5), (5, 5), (4, 1), (3, 35), (4, 7), (3, 7)])
        q = 3 ** K
        # X and Y as in ref_pairs.gen on levels >= 1, put into two classes modulo 3, Z into the third
        X, Y = RP.gen(rng, K - 1, m)
        X = [crt(3 * (x % (q // 3)) + 0, q, x % m, m) for x in X]
        Y = [crt(3 * (y % (q // 3)) + 1, q, y % m, m) for y in Y]
        zr = rng.randrange(q // 3)
        if rng.random() < 0.7:
            Z = [crt(3 * zr + 2, q, rng.randrange(m), m)] * 4
        else:
            z2 = rng.randrange(q // 3)
            Z = [crt(3 * zr + 2, q, rng.randrange(m), m)] * 2 + [crt(3 * z2 + 2, q, rng.randrange(m), m)] * 2
        r = analyse(X + Y + Z, q * m, '#%d' % k)
        for key in ('bad', 'IIIo', 'Np', 'Sp', 'SpNp'):
            best[key] = max(best.get(key, 0), r[key])
        k += 1
    print('random multisets of the row: %d; largest values met: %s' % (k, best))
    RP.report(False)


if __name__ == '__main__':
    main()
