r"""R1064, test of Lemma A (the column III outside F_0 and N'(B)) on built 3-trees with the first split (10,6,4).
ASSERTED for every multiset: the cover; |E| = 26640; the facts on the classes that the proof uses (computed from the class
alone, by brute force over its signings): |O_Y| <= 2 and O_Y bad at ONE value of v_3(d) ("exact level" v_Y); |Z_>=(Y)| by
the 3-split; |O(X)| <= 40; |O*(X)| <= the number of Statement O10+ ; |II(X)| <= 254; |N(X)| <= 254; and
|III \ (F_0 u N')| <= 6 * (the number of the case of the proof), <= 4968.
usage: t_iii.py SEED SECONDS KIND   (KIND: tree | named)"""
import sys, time, random
import numpy as np
import lib20, fast20, an
O10 = {(10,): 0, (9, 1): 0, (8, 2): 16, (7, 3): 36, (6, 4): 12, (5, 5): 32, (8, 1, 1): 26, (7, 2, 1): 0, (6, 3, 1): 24, (5, 4, 1): 20,
       (6, 2, 2): 38, (5, 3, 2): 28, (4, 4, 2): 32, (4, 3, 3): 36}
CASE2B = {(6, 2, 2): 824, (7, 3): 720, (4, 4, 2): 784, (5, 5): 768, (4, 3, 3): 768, (8, 2): 632, (5, 3, 2): 624, (6, 4): 504,
          (8, 1, 1): 520, (6, 3, 1): 480, (5, 4, 1): 400, (9, 1): 0, (7, 2, 1): 0, (10,): 0}
ZGE = {(2, 2, 2): 8, (4, 1, 1): 0, (3, 3): 2, (4, 2): 12, (6,): 0, (5, 1): 0, (3, 2, 1): 0}
def class_facts(C, n):
    """for a class C (a multiset on Z_n): split level j, 3-split, and by brute force: O (bad outside F_0) with the set of
    v_3(d) at which its signings are bad, Z_>= (sum 0, bad at some d with 3^j | d), O* (outside F_0, bad at some d with
    3^j | d), II (bad at some d with v_3(d) = j), N (bad at some d prime to 3 or with v_3(d) < j)"""
    m = len(C); A = an.signmat(m); bs = fast20.bad_sets(C, n)
    j, cls = an.split(C, n); sp = tuple(len(c) for c in cls)
    F0 = bs[1]; z = np.zeros(len(A), dtype=bool)
    N = z.copy(); II = z.copy(); GE = z.copy(); allbad = z.copy(); vO = set()
    for d, s in bs.items():
        v = an.v3(d); allbad |= s
        if j is None or v < j: N |= s
        else:
            GE |= s
            if v == j: II |= s
        if (s & ~F0).any(): vO.add(v)
    return dict(j=j if j is not None else 99, sp=sp, O=2 * int((allbad & ~F0).sum()), vO=vO, Zge=2 * int((GE & F0).sum()),
                Ostar=2 * int((GE & ~F0).sum()), II=2 * int(II.sum()), N=2 * int(N.sum()), bad=2 * int(allbad.sum()),
                Np=2 * int((N & ~F0).sum()))
def case_bound(fx, fy):
    """the number of the proof of Lemma A for one signing of Z (pairs (eta, kappa))"""
    if fy['O'] == 0: return 'C1', 20 * O10[fx['sp']]
    assert len(fy['vO']) == 1, ('O_Y bad at two levels', fy)
    vY = min(fy['vO'])
    if vY <= fx['j']: return 'C2a' + str(fy['sp']), 508 + 40 * ZGE[fy['sp']]
    return 'C2b' + str(fx['sp']), CASE2B[fx['sp']]
def check(B, n, stats, name=''):
    p = an.pieces(B, n, want_sets=True); s = p['sets']
    assert p['sizes'] == (10, 6, 4), p['sizes']
    X = [B[i] for i in s['cls'][0]]; Y = [B[i] for i in s['cls'][1]]; Z = [B[i] for i in s['cls'][2]]
    fx = class_facts(X, n); fy = class_facts(Y, n)
    assert p['E'] == 26640 and p['EinII']
    assert p['out'] == 2 * int((s['E'] | s['Sp'] | s['III0'] | s['Np']).sum())      # the cover
    assert fy['O'] <= 2 and fy['Zge'] <= ZGE[fy['sp']] and (fy['O'] == 0 or fy['Zge'] <= 8), fy
    assert len(fy['vO']) <= 1, fy
    assert fx['O'] <= 40 and fx['Ostar'] <= O10[fx['sp']] and fx['II'] <= 254 and fx['N'] <= 254 and fx['bad'] <= 292, fx
    case, num = case_bound(fx, fy)
    assert p['III0'] <= 6 * num <= 4968, (B, n, p['III0'], case, num)
    numplus = num if not case.startswith('C2a') else 2 * (252 + fx['Np']) + fy['Zge'] * fx['Ostar'] + min(2, fy['Zge']) * fx['Np']   # Lemma A+
    assert p['III0'] <= 6 * numplus <= 4944, (B, n, p['III0'], case, numplus)
    assert p['out'] <= 34434, (B, n, p['out'])
    k = (case,)
    if p['III0'] > stats.get(k, (-1,))[0]: stats[k] = (p['III0'], 6 * num, n, sorted(B), an.tree3(B, n), fx['Ostar'], fx['Np'], fy['O'], fy['Zge'])
    stats['n'] = stats.get('n', 0) + 1
    stats['maxout'] = max(stats.get('maxout', (0,)), (p['out'], n, tuple(sorted(B))))
    stats['maxIII0'] = max(stats.get('maxIII0', (0,)), (p['III0'], n, tuple(sorted(B))))
    if name: print('%s: Z_%d %s\n   III0 %d  case %s bound %d | out %d S\' %d N\' %d | X: split %s j %d O %d O* %d II %d N\' %d | Y: split %s j %d O %d at v %s Z>= %d | tree %s' % (
        name, n, sorted(B), p['III0'], case, 6 * num, p['out'], p['Sp'], p['Np'], fx['sp'], fx['j'], fx['O'], fx['Ostar'], fx['II'], fx['Np'], fy['sp'], fy['j'], fy['O'], sorted(fy['vO']), fy['Zge'], an.tree3(B, n)), flush=True)
    return p
def crt(r3, q3, rm, m):
    if m == 1: return r3
    return (r3 * m * pow(m, -1, q3) + rm * q3 * pow(q3, -1, m)) % (q3 * m)
def gen_class(rng, size, K, lvl, pairs):
    """3-adic residues (as digit lists of length K, digits from level lvl on are chosen here) for `size` elements"""
    def rec(sz, l):
        if sz == 1 or l > K or rng.random() < 0.12: return [[0] * (K - l + 1) for _ in range(sz)] if l <= K else [[] for _ in range(sz)]
        # choose the level of the split
        ll = l
        while ll < K and rng.random() < 0.35: ll += 1
        unit = 2 if (pairs and sz % 2 == 0) else 1
        k = sz // unit
        if k == 1: return [[0] * (K - l + 1) for _ in range(sz)]
        nparts = rng.choice([2, 3, 3, 3]) if k >= 3 else 2
        cuts = sorted(rng.sample(range(1, k), nparts - 1)); parts = [b - a for a, b in zip([0] + cuts, cuts + [k])]
        digs = rng.sample(range(3), nparts); out = []
        for part, dg in zip(parts, digs):
            sub = rec(part * unit, ll + 1)
            for t in sub: out.append([0] * (ll - l) + [dg] + t)
        return out
    return rec(size, lvl)
def build(rng, n3K, m):
    K = n3K; q3 = 3 ** K
    order = rng.sample(range(3), 3); res = []
    pr = rng.random()
    for size, c in zip((10, 6, 4), order):
        pairs = pr < 0.75
        if size == 4 and rng.random() < 0.7: digs = [[0] * (K - 1)] * 4
        else: digs = gen_class(rng, size, K, 2, pairs)
        for dg in digs:
            r = c + sum(x * 3 ** (i + 1) for i, x in enumerate(dg)); res.append(r)
    if m == 1: return res
    kind = rng.random(); out = []
    if kind < 0.35: rm = [0] * 20
    elif kind < 0.7:
        # equal elements keep equal residues; a palette of few residues
        pal = rng.sample(range(m), min(m, rng.choice([2, 3, 5]))); mp = {}
        rm = [mp.setdefault(r, rng.choice(pal)) for r in res]
    else: rm = [rng.randrange(m) for _ in range(20)]
    return [crt(r, q3, x, m) for r, x in zip(res, rm)]
if __name__ == '__main__':
    seed, secs, kind = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    rng = random.Random(seed); stats = {}; t0 = time.time()
    if kind == 'named':
        best = [571, 571, 656, 656, 777, 777, 822, 822, 1061, 1061, 1111, 1111, 1651, 1651, 1833, 1833, 2109, 2109, 2430, 2430]
        check(best, 2835, stats, 'the brief\'s best')
        # j_0 < j_Y < j_X: Y = (2,2,2) at 9, X all 0 mod 9, (6,2,2) at 27, the six (2,2,2) at 81
        B1 = [0, 0, 81, 81, 162, 162, 27, 27, 54, 54, 1, 1, 4, 4, 7, 7, 2, 2, 2, 2]
        check(B1, 243, stats, 'Y splits first (j_Y < j_X), X = ((2,2,2),2,2)')
        # the same with X five pairs modulo 5 (N'(X) not empty)
        B2 = [crt(r, 243, x, 5) for r, x in zip(B1, [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])]
        check(B2, 1215, stats, 'the same, X five pairs modulo 5')
        B2b = [crt(r, 243, x, 5) for r, x in zip(B1, [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 0, 0, 1, 1, 2, 2, 0, 0, 0, 0])]
        check(B2b, 1215, stats, 'the same, X five pairs modulo 5, Y three pairs in three classes')
        # X = ((2,2,2),2,2) at 9 and 27, Y = (2,2,2) at 81 (the tree of the brief's best), all else equal
        B3 = [0, 0, 9, 9, 18, 18, 3, 3, 6, 6, 1, 1, 28, 28, 55, 55, 2, 2, 2, 2]
        check(B3, 243, stats, 'X = ((2,2,2),2,2) at 9, 27; Y = (2,2,2) at 81')
        # X = ((2,2,2),2,2) at 9 and 81, Y = (2,2,2) at 27
        B4 = [0, 0, 27, 27, 54, 54, 3, 3, 6, 6, 1, 1, 10, 10, 19, 19, 2, 2, 2, 2]
        check(B4, 243, stats, 'X = ((2,2,2),2,2) at 9, 81; Y = (2,2,2) at 27')
        # X = ((2,2,2),2,2) at 9 and 27, Y = (2,2,2) at 27
        B5 = [0, 0, 9, 9, 18, 18, 3, 3, 6, 6, 1, 1, 10, 10, 19, 19, 2, 2, 2, 2]
        check(B5, 243, stats, 'X = ((2,2,2),2,2) at 9, 27; Y = (2,2,2) at 27')
        # X = (7,3)
        B6 = [0, 0, 0, 0, 0, 0, 0, 3, 12, 21, 1, 1, 10, 10, 19, 19, 2, 2, 2, 2]
        check(B6, 243, stats, 'X = (7,(1,1,1)); Y = (2,2,2)')
        B7 = [0, 0, 0, 0, 9, 18, 27, 3, 12, 21, 1, 1, 10, 10, 19, 19, 2, 2, 2, 2]
        check(B7, 243, stats, 'X = ((4,1,1,1)..,(1,1,1)); Y = (2,2,2)')
        # Y = (3,3), (4,1,1)
        B8 = [0, 0, 9, 9, 18, 18, 3, 3, 6, 6, 1, 10, 19, 4, 13, 22, 2, 2, 2, 2]
        check(B8, 243, stats, 'X = ((2,2,2),2,2); Y = ((1,1,1),(1,1,1))')
        B9 = [0, 0, 81, 81, 162, 162, 27, 27, 54, 54, 1, 10, 19, 4, 13, 22, 2, 2, 2, 2]
        # (C2a) with N'(X) not empty and a partner of sum 0 for the ten equal signs: X five pairs modulo 5; the pairs of Y are
        # congruent modulo 243 and are 0 and 1 modulo 5; Z is one element four times
        B10 = [crt(r, 243, x, 5) for r, x in zip(B1, [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0])]
        check(B10, 1215, stats, 'Y splits first, X five pairs modulo 5, the pairs of Y are (0, 1) modulo 5')
        check(B9, 243, stats, 'X deeper; Y = ((1,1,1),(1,1,1))')
    else:
        MODS = [(5, 1), (5, 1), (6, 1), (4, 5), (5, 5), (4, 7), (4, 35), (3, 35), (4, 1)]
        while time.time() - t0 < secs:
            K, m = rng.choice(MODS); B = build(rng, K, m); n = 3 ** K * m
            if lib20.classes(B, 3) != (10, 6, 4): continue
            check(B, n, stats)
    print('multisets checked (all assertions held): %d in %.0f s' % (stats.get('n', 0), time.time() - t0))
    for k in sorted(k for k in stats if isinstance(k, tuple)):
        v = stats[k]; print('  case %-16s largest III0 met %5d  bound %5d  on Z_%d %s tree %s (O*(X) %d, N\'(X) %d, O_Y %d, Z>=(Y) %d)' % (k[0], v[0], v[1], v[2], v[3], v[4], v[5], v[6], v[7], v[8]))
    print('largest III0 met:', stats.get('maxIII0')); print('largest number outside F_0 met:', stats.get('maxout'))
