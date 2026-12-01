"""R1084: test of the row statements on multisets of twenty-two elements with first split (10,8,4), counted exactly over
all 4194304 signings and all divisors by the counter exactn.py (another instance's), with Pi(X, Y) by my own criterion.
B is built on Z_8505 (or Z_14175): X = 0, Y = 1, Z = 2 modulo 3 (split level 1), random 3-trees above, and residues
modulo 35 (or 175) from structured pools.  ASSERTED for every B:
  |E| = 100800; Bad minus F_0 = E u S' u III° u N' with the four disjoint from F_0;  |III°| <= 6 |Pi(X, Y)| <= 17952;
  |S_X| <= 2380, |S_Y| <= 1680, |S_Z u D| <= 136 (so |S'| <= 4196); |N'(B)| <= 8206; |Bad minus F_0| <= 131154.
usage: t_row.py family seed seconds     family: rec | pool | odd | m25"""
import sys, random, time
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
import r1084lib as L
import t_pairs

REC35 = [10, 18, 15, 12, 21, 13, 16, 12, 29, 9, 20]


def sigma_bits(m, idxs):
    s = np.zeros(1 << m, dtype=np.int8); ar = np.arange(1 << m, dtype=np.int64)
    for i in idxs: s += (1 - 2 * ((ar >> i) & 1)).astype(np.int8)
    return s


def crt(a, pa, b, pb):
    for x in range(a, pa * pb, pa):
        if x % pb == b: return x


def gen(family, rng):
    q = 175 if family == 'm25' else 35
    K = 4 if family == 'm25' else 5
    def tree(size):
        r = rng.random()
        if size == 10:
            top = (6, 2, 2) if r < 0.6 else rng.choice([(4, 4, 2), (6, 4), (8, 2), (4, 4, 2), (10,)])
        elif size == 8:
            top = (4, 2, 2) if r < 0.7 else rng.choice([(6, 2), (4, 4), (8,)])
        else:
            top = (4,) if r < 0.6 else (2, 2)
        t = t_pairs.gen_tree(size // 2, 2, K, rng, pstop=0.3, top=tuple(x // 2 for x in top) if len(top) > 1 else (size // 2,), toplev=rng.randint(2, K - 1))
        return t
    # trees of PAIRS: gen_tree on half the sizes gives the residues of the pairs
    TX = tree(10); TY = tree(8); TZ = tree(4)
    res3 = [x % 3 ** K for x in TX] + [(1 + y) % 3 ** K for y in TY] + [(2 + z) % 3 ** K for z in TZ]
    if family == 'rec':
        r35 = REC35[:]; rng.shuffle(r35)
    elif family == 'm25':
        base = REC35[:]; rng.shuffle(base)
        r35 = [crt(b % 5 + 5 * rng.choice([0, 0, 0, 1, 2, 3, 4]), 25, b % 7, 7) for b in base]
    else:
        five = rng.choice([[0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4], [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4], [0, 0, 0, 0, 0, 1, 1, 2, 2, 3, 4], [0, 0, 0, 1, 1, 1, 2, 2, 3, 3, 4]])
        seven = rng.choice([[0, 0, 1, 1, 2, 2, 3, 3, 4, 5, 6], [0, 0, 0, 1, 1, 2, 2, 3, 4, 5, 6], [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5], [0, 0, 0, 0, 1, 1, 2, 3, 4, 5, 6]])
        five = five[:]; seven = seven[:]; rng.shuffle(five); rng.shuffle(seven)
        r35 = [crt(a, 5, b, 7) for a, b in zip(five, seven)]
    P = [crt(a, 3 ** K, b, q) for a, b in zip(res3, r35)]
    B = [p for p in P for _ in (0, 1)]
    n = 3 ** K * q
    if family == 'odd':
        for _ in range(rng.choice([1, 1, 2])):
            i = rng.randrange(22); j = rng.randrange(22)
            B[i] = crt(B[i] % 3 ** K, 3 ** K, B[j] % q, q) if rng.random() < 0.5 else (B[i] + 3 * rng.randrange(n // 3)) % n
    return n, B


def analyse(n, B):
    m = 22; N = 1 << m
    tot, first, bad, sets = exactn.count(B, n, want_sets=True)
    iX = [i for i, b in enumerate(B) if b % 3 == 0]; iY = [i for i, b in enumerate(B) if b % 3 == 1]; iZ = [i for i, b in enumerate(B) if b % 3 == 2]
    assert (len(iX), len(iY), len(iZ)) == (10, 8, 4)
    F0 = np.zeros(N, dtype=bool); F0[sets[1]] = True
    Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool)
    for d, idx in sets.items():
        if d % 3: Np[idx] = True
        elif L.v3(d) == 1: II[idx] = True
        else: III[idx] = True
    Np &= ~F0
    a = sigma_bits(m, iX); b = sigma_bits(m, iY); c = sigma_bits(m, iZ)
    eq = (a == b) & (b == c)
    E = eq & ~F0
    assert int(E.sum()) == 100800 and not (E & ~II).any()
    Sp = II & ~F0 & ~eq
    SX = Sp & (b == c); SY = Sp & (a == c) & (b != c); SZD = Sp & (c != a) & (c != b)
    assert int(SX.sum()) + int(SY.sum()) + int(SZD.sum()) == int(Sp.sum())
    IIIo = III & ~F0 & ~Np
    assert ((bad & ~F0) == (E | Sp | IIIo | Np)).all()
    X = [B[i] for i in iX]; Y = [B[i] for i in iY]
    P = int(L.pairs(X, Y, n).sum())
    r = dict(total=tot, out=tot - int(F0.sum()), E=int(E.sum()), S=int(Sp.sum()), SX=int(SX.sum()), SY=int(SY.sum()), SZD=int(SZD.sum()), IIIo=int(IIIo.sum()), III=int((III & ~F0).sum()), Np=int(Np.sum()), Pi=P, SandN=int((Sp | Np).sum()))
    assert r['IIIo'] <= 6 * P <= 17952, ('III', n, B, r)
    assert r['SX'] <= 2380 and r['SY'] <= 1680 and r['SZD'] <= 136, ('S', n, B, r)
    assert r['Np'] <= 8206 and r['out'] <= 131154, ('row', n, B, r)
    return r


if __name__ == '__main__':
    family, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rng = random.Random(seed); t0 = time.time(); cnt = 0; mx = {}; eq6 = 0
    while time.time() - t0 < secs:
        n, B = gen(family, rng)
        r = analyse(n, B); cnt += 1; eq6 += (r['IIIo'] == 6 * r['Pi'])
        for k, v in r.items():
            if v > mx.get(k, (-1,))[0]: mx[k] = (v, n, sorted(B), dict(r))
    print('family %s, seed %d: %d multisets of twenty-two elements with first split (10,8,4) counted exactly, no assertion failed; |III°| = 6 |Pi(X, Y)| in %d of them' % (family, seed, cnt, eq6))
    for k in ('total', 'out', 'IIIo', 'Pi', 'S', 'SX', 'SY', 'SZD', 'Np', 'SandN'):
        v, n, B, r = mx[k]
        print('largest %s met: %d   (Z_%d, %s; its pieces: E %d, S\' %d = %d + %d + %d, III° %d, N\' %d, in all %d)' % (k, v, n, B, r['E'], r['S'], r['SX'], r['SY'], r['SZD'], r['IIIo'], r['Np'], r['total']))
    print('%d s' % (time.time() - t0))
