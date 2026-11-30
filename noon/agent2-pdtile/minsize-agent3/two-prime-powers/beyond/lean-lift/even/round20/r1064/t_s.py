r"""R1064, tests of Lemma B (S' in general), Lemma C (S' under (4,4,4,4,4)) and of the row's number, on multisets of twenty
elements with classes (10,6,4) modulo 3 on moduli 3*m, m prime to 3 (III is empty there; the count outside F_0 is
26640 + |S' u N'|).
ASSERTED for every multiset: the cover and |E| = 26640; with A = X u Z (fourteen), A' = X u Y (sixteen), T = Y u Z (ten),
N'(A), N'(A'), N'(T) found by brute force on the sub-multisets:
 (a) every signing of S' with s(Y) = s(Z) has (eps|X, -eps|Z) in N'(A); their number is at most W(A) = sum of w(tau);
 (b) every signing of S' with s(Y) != s(Z) has (eps|Y, -eps|Z) in N'(T), and (b1) (eps|X, -eps|Z) in N'(A) or (b2)
     s(X) = s(Z) and (eps|X, -eps|Y) in N'(A'); |(b1)| <= |N'(A)|, |(b2)| <= |N'(A')|;
 the Given numbers |N'(A)| <= 34, |N'(A')| <= 136, |N'(T)| <= 2, W(A) + |N'(A)| <= 602 (Lemma B's inner number);
 |S'| <= 738; under (4,4,4,4,4): |S'| <= 518, |(b)| <= 26, N°(A) empty unless the vector of A is (4,4,2,2,2);
 (added after the first run 'heavy': under (4,4,4,4,4) also Lemma C': |S'| <= 102, kind (a) <= 76, (b1) <= 10, (b2) <= 16;)
 |N'(B)| <= 2178, and <= 2076 unless (4,4,4,4,4); |S'| + |N'(B)| <= 2818; the count outside F_0 <= 29466 = 34434 - 4968.
usage: t_s.py SEED SECONDS KIND [MOD ...]   KIND: heavy | pal | climb | named"""
import sys, time, random
import numpy as np
from math import comb
import lib20, fast20, an
def nprime(C, n):
    """signings (first sign +, boolean) of the multiset C that are bad at some divisor of n prime to 3, outside F_0; with the sign matrix"""
    A = an.signmat(len(C)); bs = fast20.bad_sets(C, n, [d for d in lib20.divisors(n) if d % 3 != 0])
    N = np.zeros(len(A), dtype=bool)
    for d, s in bs.items(): N |= s
    return A, N & ~bs[1]
def key(M):
    """rows of +-1 -> integers, a signing and its negative get the same key (first sign made +)"""
    M = M.astype(np.int64) * M[:, :1].astype(np.int64)
    return ((M < 0).astype(np.int64) * (1 << np.arange(M.shape[1], dtype=np.int64))[None, :]).sum(axis=1)
def heavy_level(B, n):
    """(sizes, level, classes as index lists) if B is one full group at a level of 5, else None"""
    i = 1
    while n % 5 ** i == 0:
        cl = {}
        for idx, b in enumerate(B): cl.setdefault(b % 5 ** i, []).append(idx)
        if len(cl) > 1:
            if len(cl) == 5: return tuple(sorted((len(c) for c in cl.values()), reverse=True)), i, list(cl.values())
            return None
        i += 1
    return None
def check(B, n, stats, name=''):
    p = an.pieces(B, n, want_sets=True); s = p['sets']; A20 = s['A']
    assert p['sizes'] == (10, 6, 4) and p['IIIo'] == 0
    assert p['E'] == 26640 and p['EinII'] and p['out'] == 2 * int((s['E'] | s['Sp'] | s['Np']).sum())
    iX, iY, iZ = s['cls']; X = [B[i] for i in iX]; Y = [B[i] for i in iY]; Z = [B[i] for i in iZ]
    sX, sY, sZ = s['sums']; Sp = s['Sp']
    AA, NA = nprime(X + Z, n); AP, NAp = nprime(X + Y, n); AT, NT = nprime(Y + Z, n)
    nA, nAp, nT = 2 * int(NA.sum()), 2 * int(NAp.sum()), 2 * int(NT.sum())
    assert nA <= 34 and nAp <= 136 and nT <= 2, (B, n, nA, nAp, nT)
    kA = set(key(AA[NA]).tolist()); kAp = set(key(AP[NAp]).tolist()); kT = set(key(AT[NT]).tolist())
    # weights of N'(A): tau = -(sum on Z of eta'), w = C(6, (6+tau)/2)
    tau = -AA[NA][:, 10:].sum(axis=1, dtype=np.int64); W = 2 * int(sum(comb(6, (6 + int(t)) // 2) for t in tau))
    equal14 = 2 * int((np.abs(AA[NA].sum(axis=1, dtype=np.int64)) == 14).sum())
    assert W + nA <= 602, (B, n, W, nA)
    assert W + nA <= 588, (B, n, W, nA)      # after the reports: Lemma B+ (N_7c and N_7x exclude each other)
    rows = np.nonzero(Sp)[0]; E = A20[rows]
    etaA = np.concatenate([E[:, iX], -E[:, iZ]], axis=1); etaAp = np.concatenate([E[:, iX], -E[:, iY]], axis=1); etaT = np.concatenate([E[:, iY], -E[:, iZ]], axis=1)
    inA = np.array([k in kA for k in key(etaA).tolist()], dtype=bool); inAp = np.array([k in kAp for k in key(etaAp).tolist()], dtype=bool)
    inT = np.array([k in kT for k in key(etaT).tolist()], dtype=bool)
    a = (sY[rows] == sZ[rows]); b = ~a
    assert inA[a].all(), (B, n, 'a signing of S\' with equal sums on Y, Z whose part on X u Z is not in N\'(A)')
    assert inT[b].all(), (B, n, 'case (b) without N\'(Y u Z)')
    b1 = b & inA; b2 = b & ~inA
    assert (sX[rows][b2] == sZ[rows][b2]).all() and inAp[b2].all(), (B, n, 'case (b2)')
    na, nb1, nb2 = 2 * int(a.sum()), 2 * int(b1.sum()), 2 * int(b2.sum())
    n14 = 2 * int((a & (np.abs(etaA.sum(axis=1, dtype=np.int64)) == 14)).sum())      # kind (a) with fourteen equal signs on X u Z
    assert na <= W and nb1 <= nA and nb2 <= nAp, (B, n, na, W, nb1, nA, nb2, nAp)
    assert p['Sp'] <= 738, (B, n, p['Sp'])
    hv = heavy_level(B, n); h44444 = hv is not None and hv[0] == (4, 4, 4, 4, 4)
    assert p['Np'] <= 2178 and (h44444 or p['Np'] <= 2076), (B, n, p['Np'])
    assert h44444 or p['Np'] <= 2048, (B, n, p['Np'])      # after the reports: Remark R1 (i) of the final table text
    if h44444:
        vecA = tuple(sorted((sum(1 for i in c if i in iX or i in iZ) for c in hv[2]), reverse=True))
        assert nA - equal14 == 0 or vecA == (4, 4, 2, 2, 2), (B, n, vecA, nA, equal14)
        assert p['Sp'] <= 518 and nb1 + nb2 <= 26, (B, n, p['Sp'], nb1, nb2)
        assert p['Sp'] <= 102 and na <= 76 and nb1 <= 10 and nb2 <= 16, (B, n, p['Sp'], na, nb1, nb2)      # Lemma C'
        assert n14 <= 8 and na <= 72 and p['Sp'] <= 98, (B, n, n14, na, p['Sp'])      # after the reports: Remark C8
        if n14 > stats.get(('(a) with 14 equal signs under 44444', hv[0]), (-1,))[0]: stats[('(a) with 14 equal signs under 44444', hv[0])] = (n14, n, sorted(B))
        for k, val in ((('(a) under 44444', hv[0]), na), (('(b1) under 44444', hv[0]), nb1)):
            if val > stats.get(k, (-1,))[0]: stats[k] = (val, n, sorted(B))
    assert p['Sp'] + p['Np'] <= 2818 and p['out'] <= 29466, (B, n, p['Sp'], p['Np'], p['out'])
    hk = hv[0] if hv else 'not one full group of 5'
    for k, val in ((('S\'', hk), p['Sp']), (('S\'+N\'', hk), p['Sp'] + p['Np']), (('S\' u N\'', hk), p['SpNp']), (('N\'', hk), p['Np']), (('W(A)+|N\'(A)|', hk), W + nA), (('(b)', hk), nb1 + nb2), (('(b2)', hk), nb2)):
        if val > stats.get(k, (-1,))[0]: stats[k] = (val, n, sorted(B))
    stats['n'] = stats.get('n', 0) + 1
    if name: print('%s: Z_%d %s\n   out %d  S\' %d (a %d, b1 %d, b2 %d)  N\' %d  S\' u N\' %d | W(A) %d |N\'(A)| %d (14 equal: %d) |N\'(A\')| %d |N\'(YuZ)| %d | 5: %s  7: %s' % (
        name, n, sorted(B), p['out'], p['Sp'], na, nb1, nb2, p['Np'], p['SpNp'], W, nA, equal14, nAp, nT, hk, lib20.classes(B, 7) if n % 7 == 0 else '-'), flush=True)
    return p
def crt2(c3, rm, m): return (c3 * m * pow(m, -1, 3) + rm * 3 * pow(3, -1, m)) % (3 * m)
HEAVY = [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2), (10, 4, 2, 2, 2), (12, 2, 2, 2, 2)]
def rand_heavy(rng, m, slist=None):
    """classes (10,6,4) modulo 3; one full group of 5 with a heavy list of sizes at level 1 (or at level 2 if 25 | m);
    the rest of m: structured or random; elements mostly in equal pairs"""
    s = list(rng.choice(slist or HEAVY)); rng.shuffle(s)
    slots = [t for t in range(5) for _ in range(s[t])]          # the class modulo 5 of each of the twenty places
    pairs = rng.random() < 0.8
    if pairs:
        ps = [slots[i] for i in range(0, 20, 2)]; rng.shuffle(ps); cls3 = [0] * 5 + [1] * 3 + [2] * 2
        items = [(c, t) for c, t in zip(cls3, ps)]
    else:
        ps = slots[:]; rng.shuffle(ps); cls3 = [0] * 10 + [1] * 6 + [2] * 4; items = [(c, t) for c, t in zip(cls3, ps)]
    m5 = 5
    while m % (m5 * 5) == 0: m5 *= 5
    rest = m // m5; kind = rng.random(); out = []
    for c, t in items:
        r5 = t if m5 == 5 else (rng.choice([0, 0, 1]) * 0 + 5 * t + 2) % 25      # level 2: all = 2 modulo 5
        if rest == 1: rr = 0
        elif kind < 0.3: rr = 0
        elif kind < 0.65: rr = rng.choice([0, 1, 2, 3]) % rest
        else: rr = rng.randrange(rest)
        rm = (r5 * rest * pow(rest, -1, m5) + rr * m5 * pow(m5, -1, rest)) % m if rest > 1 else r5
        b = crt2(c, rm, m); out += [b, b] if pairs else [b]
    return out
def rand_n7(rng, m):
    assert m % 35 == 0
    rest = m // 35
    def el(c3, r7, r5, rr=0):
        rm = (r7 * 5 * rest * pow(5 * rest, -1, 7) + r5 * 7 * rest * pow(7 * rest, -1, 5) + (rr * 35 * pow(35, -1, rest) if rest > 1 else 0)) % m
        return crt2(c3, rm, m)
    shape = rng.choice([(8,), (5, 4), (6, 3), (4, 4, 2), (4, 3, 3), (8,), (5, 4)])
    pats = {8: [[1, 1, 1, 1, 1, 2, 3, 4], [0, 0, 0, 0, 1, 2, 3, 4], [1, 1, 1, 2, 2, 2, 3, 4], [0, 0, 1, 1, 1, 2, 3, 4]], 5: [[0, 0, 1, 1, 1], [1, 2, 3, 4, 0], [0, 0, 0, 0, 0], [1, 1, 1, 0, 0]],
            4: [[1, 2, 3, 4], [0, 0, 0, 0], [1, 1, 2, 2]], 6: [[0, 0, 0, 0, 0, 0], [1, 1, 2, 2, 3, 4], [0, 0, 1, 2, 3, 4]], 3: [[0, 0, 0], [1, 1, 1], [0, 1, 1]], 2: [[0, 0], [1, 1]]}
    cls7 = rng.sample(range(7), 7); A = []
    for k, sz in enumerate(shape): A += [(cls7[k], r5) for r5 in rng.choice(pats[sz])]
    for k in range(len(shape), 7): A.append((cls7[k], 0))
    A = A[:14]
    while len(A) < 14: A.append((cls7[0], 0))
    zi = set(rng.sample(range(14), 4)); out = []
    for i, (r7, r5) in enumerate(A): out.append(el(2 if i in zi else 0, r7, r5))
    if rng.random() < 0.7:
        for i in rng.sample(range(14), 6): out.append(el(1, A[i][0], A[i][1]))
    else:
        for _ in range(6): out.append(el(1, rng.randrange(7), rng.randrange(5)))
    return out
def rand_pal(rng, m):
    pairs = rng.random() < 0.8; k = rng.choice([3, 4, 5, 6, 8]); pal = [rng.randrange(m) for _ in range(k)]
    if rng.random() < 0.5:
        ps = lib20.ppfac(m); p, q = rng.choice(ps); pal = [(pal[0] + (m // q) * rng.randrange(q)) % m for _ in range(k)]
    if pairs: return [b for c in [0] * 5 + [1] * 3 + [2] * 2 for b in [crt2(c, rng.choice(pal), m)] * 2]
    return [crt2(c, rng.choice(pal), m) for c in [0] * 10 + [1] * 6 + [2] * 4]
if __name__ == '__main__':
    seed, secs, kind = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]; MODS = [int(x) for x in sys.argv[4:]]
    rng = random.Random(seed); stats = {}; t0 = time.time()
    if kind == 'named':
        HV4 = [0, 0, 309, 309, 462, 462, 463, 463, 539, 539, 541, 541, 542, 542, 693, 693, 696, 696, 925, 925]
        check([b % 105 for b in [571, 571, 656, 656, 777, 777, 822, 822, 1061, 1061, 1111, 1111, 1651, 1651, 1833, 1833, 2109, 2109, 2430, 2430]], 105, stats, 'the brief\'s best, modulo 105')
        for nm, n, B in [('search s1', 525, [10, 10, 20, 20, 55, 55, 249, 249, 252, 252, 365, 365, 366, 366, 400, 400, 423, 423, 474, 474]),
                         ('search s1', 525, [100, 100, 160, 160, 174, 174, 205, 205, 215, 215, 312, 312, 348, 348, 351, 351, 395, 395, 399, 399]),
                         ('run heavy-31: the largest kind (b2)', 735, [49, 49, 98, 98, 147, 147, 196, 196, 392, 392, 490, 490, 588, 588, 588, 588, 588, 588, 588, 588]),
                         ('run heavy-31: the largest S\' under (4,4,4,4,4)', 1155, HV4)]:
            check(B, n, stats, nm)
    else:
        while time.time() - t0 < secs:
            n = rng.choice(MODS); m = n // 3
            if kind == 'heavy': B = rand_heavy(rng, m)
            elif kind == 'h4': B = rand_heavy(rng, m, [(4, 4, 4, 4, 4)])
            elif kind == 'n7': B = rand_n7(rng, m)
            else: B = rand_pal(rng, m)
            if lib20.classes(B, 3) != (10, 6, 4): continue
            p = check(B, n, stats)
            if kind in ('climb', 'n7') or rng.random() < 0.3:
                cur = p['Sp'] if rng.random() < 0.5 else p['SpNp']; which = 'Sp'
                for step in range(12):
                    if time.time() - t0 > secs: break
                    C = B[:]; i = rng.randrange(20); pf = lib20.ppfac(m); pp, q = rng.choice(pf)
                    new = (C[i] + 3 * (m // q) * pow(3 * (m // q), -1, q) * rng.randrange(1, q)) % n if rng.random() < 0.7 else C[rng.randrange(20)] - C[rng.randrange(20)] % 3 + C[i] % 3
                    new %= n
                    if new % 3 != C[i] % 3: continue
                    old = C[i]; C = [new if b == old else b for b in C] if rng.random() < 0.8 else C[:i] + [new] + C[i + 1:]
                    if lib20.classes(C, 3) != (10, 6, 4): continue
                    q2 = check(C, n, stats)
                    if q2['Sp'] >= cur: B, cur = C, q2['Sp']
    print('multisets checked (all assertions held): %d in %.0f s; kind %s, moduli %s' % (stats.get('n', 0), time.time() - t0, kind, MODS))
    for k in sorted((k for k in stats if isinstance(k, tuple)), key=str):
        v = stats[k]; print('  largest %-14s met, %-26s: %5d  on Z_%d %s' % (k[0], k[1], v[0], v[1], v[2]))
