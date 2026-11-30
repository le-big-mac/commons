r"""R1064, the row (12,4,4) (a second row, begun after (10,6,4) closed): tests of Theorem R1244 and its pieces.
For a multiset of twenty elements with the first split (12,4,4), classes X (twelve), Y, Z (four each), A = X u Y (sixteen):
ASSERTED for every multiset: the cover; |E| = 26334; every signing of III° = III \ (F_0 u N') has its part on X in O*(X)
and parts of sum 0 on Y and Z; |O*(X)| <= 146 (X alone, brute force); |III°| <= 36*|O*(X)| <= 5256;
every signing of S' has s(Y) = s(Z) != s(X) and (eps|X, -eps|Y) in N'(A); |S'| <= W(A) (weights 6, 4, 1) <= 708;
|N'(A)| <= 136; |N'(B)| <= 2178, <= 2076 unless (4,4,4,4,4); under (4,4,4,4,4): |S'| <= 572;
the count outside F_0 <= 34374.
usage: t_1244.py SEED SECONDS KIND [MOD ...]   KIND: heavy (moduli 3*m) | tree | named"""
import sys, time, random
import numpy as np
from math import comb
import lib20, fast20, an, t_iii, t_s
def check(B, n, stats, name=''):
    p = an.pieces(B, n, want_sets=True); s = p['sets']; A20 = s['A']
    assert p['sizes'] == (12, 4, 4), p['sizes']
    assert p['E'] == 26334 and p['EinII'] and p['out'] == 2 * int((s['E'] | s['Sp'] | s['III0'] | s['Np']).sum())
    iX, iY, iZ = s['cls']; X = [B[i] for i in iX]; Y = [B[i] for i in iY]; Z = [B[i] for i in iZ]
    sX, sY, sZ = s['sums']
    fx = t_iii.class_facts(X, n)
    assert fx['Ostar'] <= 146, (X, n, fx)
    # III°
    rows = np.nonzero(s['III0'])[0]
    assert (sY[rows] == 0).all() and (sZ[rows] == 0).all()
    if len(rows):
        # the part on X lies in O*(X): bad at some d with 3^(j_X) | d, sum not 0
        bsX = fast20.bad_sets(X, n); AX = an.signmat(12); GE = np.zeros(len(AX), dtype=bool)
        for d, v in bsX.items():
            if fx['j'] != 99 and an.v3(d) >= fx['j']: GE |= v
        okeys = set(t_s.key(AX[GE & ~bsX[1]]).tolist())
        assert all(k in okeys for k in t_s.key(A20[rows][:, iX]).tolist()), (B, n, 'III° part on X not in O*(X)')
    assert p['III0'] <= 36 * fx['Ostar'] <= 5256, (B, n, p['III0'], fx['Ostar'])
    # S'
    AA, NA = t_s.nprime(X + Y, n); nA = 2 * int(NA.sum()); assert nA <= 136
    tau = -AA[NA][:, 12:].sum(axis=1, dtype=np.int64); W = 2 * int(sum(comb(4, (4 + int(t)) // 2) for t in tau))
    assert W <= 708, (B, n, W, nA)
    rows = np.nonzero(s['Sp'])[0]
    if len(rows):
        E = A20[rows]; assert (sY[rows] == sZ[rows]).all() and (sX[rows] != sY[rows]).all()
        kA = set(t_s.key(AA[NA]).tolist()); eta = np.concatenate([E[:, iX], -E[:, iY]], axis=1)
        assert all(k in kA for k in t_s.key(eta).tolist()), (B, n, 'S\' part not in N\'(A)')
    assert p['Sp'] <= W
    hv = t_s.heavy_level(B, n); h4 = hv is not None and hv[0] == (4, 4, 4, 4, 4)
    assert p['Np'] <= 2178 and (h4 or p['Np'] <= 2076)
    if h4: assert p['Sp'] <= 572, (B, n, p['Sp'])
    assert p['out'] <= 34374, (B, n, p['out'])
    hk = hv[0] if hv else 'not one full group of 5'
    for k, val in ((('S\'', hk), p['Sp']), (('W(A)', hk), W), (('S\'+N\'', hk), p['Sp'] + p['Np']), (('III°', 'X ' + str(fx['sp'])), p['III0']), (('O*(X)', 'X ' + str(fx['sp'])), fx['Ostar']), (('outside F_0', 'all'), p['out'])):
        if val > stats.get(k, (-1,))[0]: stats[k] = (val, n, sorted(B))
    stats['n'] = stats.get('n', 0) + 1
    if name: print('%s: Z_%d %s\n   total %d  outside F_0 %d = E %d + III° %d + S\' %d + N\' %d (sum %d) | O*(X) %d  W(A) %d  |N\'(A)| %d | X: %s tree %s | 5: %s' % (
        name, n, sorted(B), p['total'], p['out'], p['E'], p['III0'], p['Sp'], p['Np'], p['E'] + p['III0'] + p['Sp'] + p['Np'], fx['Ostar'], W, nA, fx['sp'], an.tree3(B, n), hk), flush=True)
    return p
def rand_heavy(rng, m):
    s = list(rng.choice(t_s.HEAVY)); rng.shuffle(s)
    slots = [t for t in range(5) for _ in range(s[t])]
    ps = [slots[i] for i in range(0, 20, 2)]; rng.shuffle(ps); cls3 = [0] * 6 + [1] * 2 + [2] * 2
    m5 = 5; rest = m // m5; kind = rng.random(); out = []
    for c, t in zip(cls3, ps):
        rr = 0 if (rest == 1 or kind < 0.35) else (rng.choice([0, 1, 2, 3]) % rest if kind < 0.7 else rng.randrange(rest))
        rm = (t * rest * pow(rest, -1, m5) + rr * m5 * pow(m5, -1, rest)) % m if rest > 1 else t
        b = t_s.crt2(c, rm, m); out += [b, b]
    return out
def rand_tree(rng, K, m):
    q3 = 3 ** K; order = rng.sample(range(3), 3); res = []
    for size, c in zip((12, 4, 4), order):
        if size == 4 and rng.random() < 0.8: digs = [[0] * (K - 1)] * 4
        else: digs = t_iii.gen_class(rng, size, K, 2, rng.random() < 0.8)
        for dg in digs: res.append(c + sum(x * 3 ** (i + 1) for i, x in enumerate(dg)))
    if m == 1: return res
    kind = rng.random()
    if kind < 0.4: rm = [0] * 20
    elif kind < 0.75:
        pal = rng.sample(range(m), min(m, rng.choice([2, 3, 5]))); mp = {}; rm = [mp.setdefault(r, rng.choice(pal)) for r in res]
    else: rm = [rng.randrange(m) for _ in range(20)]
    return [t_iii.crt(r, q3, x, m) for r, x in zip(res, rm)]
if __name__ == '__main__':
    seed, secs, kind = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]; MODS = [int(x) for x in sys.argv[4:]]
    rng = random.Random(seed); stats = {}; t0 = time.time()
    if kind == 'named':
        check([591, 591, 643, 643, 684, 684, 1176, 1176, 1227, 1227, 1275, 1275, 1467, 1467, 1973, 1973, 1973, 1973, 2533, 2533], 2835, stats, 'the brief\'s best for (12,4,4)')
        check([24, 24, 25, 25, 25, 25, 42, 42, 57, 57, 69, 69, 93, 93, 95, 95, 95, 95, 96, 96], 105, stats, 'T20\'s run F, Z_105')
    else:
        while time.time() - t0 < secs:
            if kind == 'heavy':
                n = rng.choice(MODS); B = rand_heavy(rng, n // 3)
            else:
                K, m = rng.choice([(4, 1), (5, 1), (4, 5), (3, 35), (4, 7), (5, 5)]); n = 3 ** K * m; B = rand_tree(rng, K, m)
            if lib20.classes(B, 3) != (12, 4, 4): continue
            check(B, n, stats)
    print('multisets checked (all assertions held): %d in %.0f s; kind %s' % (stats.get('n', 0), time.time() - t0, kind))
    byq = {}
    for k in (k for k in stats if isinstance(k, tuple)): byq.setdefault(k[0], []).append((stats[k][0], k[1], stats[k][1], stats[k][2]))
    for q in sorted(byq):
        for val, hk, n, B in sorted(byq[q], key=lambda t: -t[0])[:4]: print('  largest %-12s met, %-26s: %5d  on Z_%d %s' % (q, hk, val, n, B))
