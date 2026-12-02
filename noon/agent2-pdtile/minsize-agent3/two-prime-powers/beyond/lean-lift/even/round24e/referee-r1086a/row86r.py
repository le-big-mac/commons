# Referee's exact count for a multiset of twenty-four elements of the row (10,8,6): all 16777216 signings,
# every divisor of the modulus, integer arithmetic, two halves of twelve elements met through equal keys.
# Asserts Statement C86 (the cover, E in II, |E| = 393840, the clause on N' of the unions of two classes,
# the clause on III) and prints the pieces.
# usage: row86r.py NAME   (multisets by name below)  |  row86r.py random N SEED NREP
import sys, time, random
import numpy as np
from rlib86 import divisors, v3, forms, signs, sums, split_level, bad_set, crt


def pieces(B, n, tag, verbose=True):
    t0 = time.time()
    k = v3(n)
    j0 = split_level(B, n)
    cl = {}
    for b in B:
        cl.setdefault(b % 3 ** j0, []).append(b)
    cls = sorted(cl.values(), key=len, reverse=True)
    assert [len(c) for c in cls] == [10, 8, 6], [len(c) for c in cls]
    X, Y, Z = cls
    order = X + Y + Z                       # bits 0..9 X, 10..17 Y, 18..23 Z
    S = signs(12)
    g = np.arange(1 << 24, dtype=np.int32)
    xi, yi, zi = (g & 1023).astype(np.int16), ((g >> 10) & 255).astype(np.int16), (g >> 18).astype(np.int16)
    del g
    sX, sY, sZ = sums(10).astype(np.int8)[xi], sums(8).astype(np.int8)[yi], sums(6).astype(np.int8)[zi]
    tot = sX + sY + sZ
    F0 = tot == 0
    bad = np.zeros(1 << 24, dtype=bool)
    N = np.zeros(1 << 24, dtype=bool)
    II = np.zeros(1 << 24, dtype=bool)
    III = np.zeros(1 << 24, dtype=bool)
    below = np.zeros(1 << 24, dtype=bool)
    first = {}
    bad_at = {}
    for d in divisors(n):
        F = forms(order, d)
        V1 = S @ F[:12]
        V2 = -(S @ F[12:])
        both = np.concatenate([V1, V2])
        _, inv = np.unique(both, axis=0, return_inverse=True)
        inv = inv.reshape(-1)
        k1, k2 = inv[:4096], inv[4096:]
        M = (k2[:, None] == k1[None, :]).reshape(-1)     # index = a + 4096 b, a the first twelve elements
        if d == 1:
            assert (M == F0).all()
        first[d] = int((M & ~bad).sum())
        bad |= M
        v = v3(d)
        if v == 0:
            N |= M
        if v < j0:
            below |= M
        elif v == j0:
            II |= M
        else:
            III |= M
            bad_at[d] = M
    Np = N & ~F0
    alleq = (sX == sY) & (sY == sZ)
    E = alleq & (sX != 0)
    Sp = II & ~F0 & ~alleq
    IIIo = III & ~F0 & ~Np
    out = {'bad': int(bad.sum()), 'F0': int(F0.sum()), 'Np': int(Np.sum()), 'E': int(E.sum()), 'Sp': int(Sp.sum()),
           'III': int((III & ~F0).sum()), 'IIIo': int(IIIo.sum()), 'union': int((bad & ~F0).sum())}
    # Statement C86
    assert not (below & ~N).any(), 'a signing bad below the split level is not in N'
    assert not (bad & ~F0 & ~(E | Sp | IIIo | Np)).any(), 'the cover fails'
    assert not (E & ~II).any(), 'E is not in II'
    assert out['E'] == 393840
    # the clause on the unions: for eps in S', two classes with different sums
    Sidx = np.nonzero(Sp)[0]
    if len(Sidx):
        parts = {'X': (X, xi, sX, 10), 'Y': (Y, yi, sY, 8), 'Z': (Z, zi, sZ, 6)}
        for a, b in (('X', 'Y'), ('X', 'Z'), ('Y', 'Z')):
            Ka, ia, sa, ma = parts[a]
            Kb, ib, sb, mb = parts[b]
            U = Ka + Kb
            NU = np.zeros(1 << (ma + mb), dtype=bool)
            for d in divisors(n):
                if d % 3:
                    NU |= bad_set(U, d)
            NUp = NU & (sums(ma + mb) != 0)
            sel = Sidx[sa[Sidx] != sb[Sidx]]
            uidx = ia[sel].astype(np.int64) + (((1 << mb) - 1 - ib[sel].astype(np.int64)) << ma)
            assert NUp[uidx].all(), 'the clause on N-prime of %s u %s fails' % (a, b)
            out['n_' + a + b] = int(NUp.sum())
    # the clause on III: every part bad at d
    for d, M in bad_at.items():
        idx = np.nonzero(M)[0]
        if len(idx) == 0:
            continue
        assert bad_set(X, d)[xi[idx]].all() and bad_set(Y, d)[yi[idx]].all() and bad_set(Z, d)[zi[idx]].all(), 'a part is not bad at %d' % d
    if verbose:
        print('%s: Z_%d %s' % (tag, n, sorted(B)))
        print('   split level %d; X %s Y %s Z %s' % (j0, X, Y, Z))
        print('   ' + ', '.join('%s %d' % kv for kv in out.items()))
        print('   first bad at the divisor: ' + ', '.join('%d: %d' % (d, c) for d, c in first.items() if c) + '; %d s; Statement C86 asserted' % (time.time() - t0))
    return out


def lift(X, Y, Z, n):
    """the multiset of twenty-four elements on Z_(3n) with the classes 3X, 3Y + 1, 3Z + 2 modulo the power of 3
    and the residues of X, Y, Z modulo the part prime to 3"""
    K = v3(n)
    M = n // 3 ** K
    q = 3 ** (K + 1)
    B = []
    for W, c in ((X, 0), (Y, 1), (Z, 2)):
        B += [crt([((3 * w + c) % q, q), (w % M, M)]) for w in W]
    return B, 3 * n


NAMED = {
    'over': ([0, 0, 81, 81, 162, 162, 245, 245, 730, 730, 730, 730, 738, 738, 1460, 1460, 1465, 1465, 2675, 2675, 2920, 2920, 2934, 2934], 3645),
    'base': ([20, 20, 1460, 1460, 1701, 1701, 1704, 1704, 2997, 2997, 3430, 3430, 3890, 3890, 4293, 4293, 4915, 4915, 6815, 6815, 7296, 7296, 8020, 8020], 8505),
}


def main():
    name = sys.argv[1]
    if name in NAMED:
        B, n = NAMED[name]
        pieces(B, n, name)
    elif name == 'lift':
        # X, Y, Z as python lists on Z_n, given as: lift N "X" "Y" "Z"
        n = int(sys.argv[2])
        X, Y, Z = eval(sys.argv[3]), eval(sys.argv[4]), eval(sys.argv[5])
        B, n3 = lift(X, Y, Z, n)
        pieces(B, n3, 'lift')
    elif name == 'random':
        n, seed, nrep = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        rng = random.Random(seed)
        K = v3(n)
        M = n // 3 ** K
        st = {'multisets': 0, 'maxunion': 0, 'maxIIIo': 0, 'maxSp': 0, 'maxNp': 0, 'j0>1': 0, 'Sp>0': 0}
        t0 = time.time()
        while st['multisets'] < nrep and time.time() - t0 < 600:
            j0 = rng.randint(1, max(1, K - 1))
            pool = [rng.randrange(M) for _ in range(rng.choice([1, 2, 2, 3, 5]))]
            base = rng.randrange(3 ** (j0 - 1)) if j0 > 1 else 0
            B = []
            for size, c in ((10, 0), (8, 1), (6, 2)):
                pairs = rng.random() < 0.7
                nat = size // 2 if pairs else size
                p0 = rng.choice([0.2, 0.5, 0.8])
                for _ in range(nat):
                    hi = 0
                    for t in range(j0, K):
                        if rng.random() > p0:
                            hi += rng.randint(0, 2) * 3 ** t
                    r3 = (base + c * 3 ** (j0 - 1) + hi) % 3 ** K
                    B += [crt([(r3, 3 ** K), (rng.choice(pool), M)])] * (2 if pairs else 1)
            o = pieces(B, n, 'random', verbose=False)
            st['multisets'] += 1
            st['maxunion'] = max(st['maxunion'], o['union'])
            st['maxIIIo'] = max(st['maxIIIo'], o['IIIo'])
            st['maxSp'] = max(st['maxSp'], o['Sp'])
            st['maxNp'] = max(st['maxNp'], o['Np'])
            st['j0>1'] += j0 > 1
            st['Sp>0'] += o['Sp'] > 0
            assert o['IIIo'] <= 61472 and o['union'] <= 500952
        print('Z_%d seed %d: %s; %d s; Statement C86 asserted on each' % (n, seed, st, time.time() - t0))


if __name__ == '__main__':
    main()
