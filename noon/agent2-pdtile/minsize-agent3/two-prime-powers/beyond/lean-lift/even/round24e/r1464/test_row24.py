r"""R1464, tests on twenty-four elements: for a multiset B of the row (3-split (14,6,4)) on Z_n all 2^24 signings are
held in bit arrays, the sets of the signings bad at each divisor are exactn's (Signings.bad_at: exact), and the pieces
are formed from the definitions.  ASSERTED for every multiset:
  the cover as an EQUALITY of sets: Bad(B) minus F_0 = E u S' u III° u N'(B), with E inside II and |E| = 384384;
  a signing bad at a divisor d with 0 < v_3(d) < j_0 is bad at the part of d prime to 3 (Lemma T, first case);
  Lemma P on the row: every signing of III° gives a pair (its parts on X and Y) of the set PP of the two classes, its
     part on Z has sum 0, |III°| <= 6 (number of pairs that occur) <= 6 |PP| <= 6 * 11896, and |PP| at most the frame and
     the number of its case (t_pairs24.check on (X, Y));
  Lemma S (1): every signing of S' is of kind (a), (b1) or (b2), with eta' in N'(A) or theta in N'(A') as the lemma says,
     and |S'| <= W+(A) + |N'(A')|;  Lemma S (2): W+(A) <= 9576; |N'(A)| <= 544; |N'(A')| <= 2178;
  |N'(B)| <= 30928; and the theorem: at most 498442 outside F_0.
SECOND FORM (the first is test_row24.first-form.py, which made no run that the text reports): a second kind of random
multiset, aligned with the classes at 3, so that S' is not empty.
THIRD FORM (after the two referees' reports; the second form is test_row24.second-form.py): (1) the clause on the levels
below j_0 is asserted as the text states it: a signing bad at d with 0 < v_3(d) < j_0 is bad at the part of d prime to 3
(referee r1464b's change 1; the mode 'after' has two multisets of split level 2, the first two forms met no case);
(2) |N'(Y u Z)| <= 2, and if N'(Y u Z) is empty: no signing of kind (b1) or (b2), |S'| <= W+(A) - |N'(A)| <= 9120
(r1464b's change 7 (ii)); W+(A) <= 9024 (its change 7 (i), given T18's Remark N18'); (3) the mode 'after': the multisets
of r1464b's change 6 and the two of split level 2.
usage: test_row24.py after | named | random SEED SECONDS | file NAME      (file: lines 'label | n | b1,b2,...')"""
import sys, time, random
from math import comb
import numpy as np
import rl24
from rl24 import v3, part3, SG, bad_all, facts
import exactn
import t_pairs24
N24 = 1 << 24
PC = np.array([bin(i).count('1') for i in range(1 << 14)], dtype=np.int8)
AR = np.arange(N24, dtype=np.int32)
SX = (14 - 2 * PC[AR & 16383]).astype(np.int8); SY = (6 - 2 * PC[(AR >> 14) & 63]).astype(np.int8); SZ = (4 - 2 * PC[AR >> 20]).astype(np.int8)
EQ = (SX == SY) & (SY == SZ)
def classes(B, q):
    c = {}
    for x in B: c[x % q] = c.get(x % q, 0) + 1
    return sorted(c.values(), reverse=True)
def pairs_matrix(bx, by):
    divs = sorted(bx); z = np.zeros((1 << 14, 64), dtype=bool); M = z.copy(); G = {}
    for e in divs:
        if e % 3:
            g = z.copy()
            for e2 in divs:
                if e2 % 3 and e % e2 == 0: g |= np.outer(bx[e2], by[e2])
            G[e] = g
    for d in divs:
        if d % 3 == 0: M |= np.outer(bx[d], by[d]) & ~G[part3(d)]
    sx = SG(14).sum(axis=1); sy = SG(6).sum(axis=1)
    M &= (sx[:, None] + sy[None, :]) != 0
    return M
def nprime(A, n):
    """bit array over the signings of A: bad at some e prime to 3 and not of sum 0"""
    S = exactn.Signings(len(A)); out = np.zeros(S.N, dtype=bool)
    for e in exactn.divisors(n):
        if e % 3 and e > 1: out[S.bad_at(A, e)] = True
    out[S.bad_at(A, 1)] = False
    return out
def analyse(B, n, label='', verbose=True):
    t0 = time.time()
    j0, cls = rl24.split(B, n); sp = tuple(len(c) for c in cls)
    assert sp == (14, 6, 4), ('not of the row', sp, B, n)
    X = [B[i] for i in cls[0]]; Y = [B[i] for i in cls[1]]; Z = [B[i] for i in cls[2]]; BB = X + Y + Z
    S = exactn.Signings(24)
    F0 = np.zeros(N24, dtype=bool); N = F0.copy(); II = F0.copy(); III = F0.copy(); LOW = F0.copy(); bad = F0.copy(); byd = {}; EB = {}; nlow = 0
    for d in exactn.divisors(n):
        idx = S.bad_at(BB, d); v = v3(d); bad[idx] = True; byd[d] = len(idx)
        if d == 1: F0[idx] = True
        if d % 3:
            N[idx] = True
            if j0 > 1: EB[d] = idx
        elif v == j0: II[idx] = True
        elif v > j0: III[idx] = True
        else:
            LOW[idx] = True; nlow += 1
            assert np.isin(idx, EB[part3(d)], assume_unique=True).all(), ('a signing bad at d below the split level and not at the part of d prime to 3', d)      # third form
    assert int(F0.sum()) == comb(24, 12)
    assert not (LOW & ~N).any(), 'Lemma T, first case'
    E = EQ & (SX != 0)
    assert int(E.sum()) == 384384 and not (E & ~II).any()
    Sp = II & ~F0 & ~EQ; IIIo = III & ~F0 & ~N; Np = N & ~F0
    assert ((bad & ~F0) == (E | Sp | IIIo | Np)).all(), 'the cover'
    res = dict(total=int(bad.sum()), out=int((bad & ~F0).sum()), E=384384, Sp=int(Sp.sum()), S=int((Sp & ~Np).sum()), IIIo=int(IIIo.sum()), IIIF=int((III & ~F0).sum()), Np=int(Np.sum()),
               SpIIIo=int((Sp & IIIo).sum()), ENp=int((E & Np).sum()))
    # Lemma P on the row
    bx = bad_all(X, n); by = bad_all(Y, n); M = pairs_matrix(bx, by); cP = int(M.sum())
    i3 = np.flatnonzero(IIIo)
    assert M[i3 & 16383, (i3 >> 14) & 63].all(), 'a signing of III° whose parts are not a pair of PP'
    assert (SZ[i3] == 0).all()
    used = len(np.unique(i3 & ((1 << 20) - 1)))
    stats = {}; c, case = t_pairs24.check(X, Y, n, stats)
    assert c == cP and res['IIIo'] <= 6 * used <= 6 * cP <= 6 * 11896
    res.update(pairs=cP, used=used, case=case)
    # Lemma S
    A = X + Z; A2 = X + Y
    NA = nprime(A, n); NA2 = nprime(A2, n)
    ia = np.flatnonzero(NA); tau = -(4 - 2 * PC[ia >> 14].astype(np.int64))
    wp = int(sum(comb(6, (6 + int(t)) // 2) + 1 for t in tau))
    res.update(NA=len(ia), NA2=int(NA2.sum()), Wp=wp)
    assert res['NA'] <= 544 and res['NA2'] <= 2178 and wp <= 9576, (res['NA'], res['NA2'], wp)
    isp = np.flatnonzero(Sp); xb = isp & 16383; yb = (isp >> 14) & 63; zb = isp >> 20
    inA = NA[xb | ((~zb & 15) << 14)]; inA2 = NA2[xb | ((~yb & 63) << 14)]
    eqyz = SY[isp] == SZ[isp]
    assert inA[eqyz].all(), 'kind (a): eta\' not in N\'(A)'
    assert (inA | inA2)[~eqyz].all(), 'kinds (b1), (b2)'
    b2 = ~eqyz & ~inA
    assert (SX[isp][b2] == SZ[isp][b2]).all(), 'kind (b2): the sums on X and Z differ'
    res.update(ka=int(eqyz.sum()), kb1=int((~eqyz & inA).sum()), kb2=int(b2.sum()))
    assert res['Sp'] <= wp + res['NA2']
    nyz = int(nprime(Y + Z, n).sum())                    # third form: referee r1464b's change 7
    assert nyz <= 2 and wp <= 9024, (nyz, wp)
    if nyz == 0: assert res['kb1'] == 0 and res['kb2'] == 0 and res['Sp'] <= wp - res['NA'] <= 9120, (res['Sp'], wp, res['NA'])
    res.update(NYZ=nyz, low=int(LOW.sum()), nlow=nlow)
    assert res['Np'] <= 30928
    assert res['out'] <= 498442
    res.update(EnotN=int((E & ~Np).sum()), IIIonotS=int((IIIo & ~Sp).sum()))
    assert res['out'] == res['EnotN'] + res['S'] + res['IIIonotS'] + res['Np']
    if verbose:
        print('%s Z_%d %s' % (label, n, sorted(B)))
        print('   classes modulo 5: %s%s; modulo 7: %s%s%s; split level %d; X by its 3-split: case %s' % (classes(B, 5), (', 25: %s' % classes(B, 25)) if n % 25 == 0 else '', classes(B, 7), (', 49: %s' % classes(B, 49)) if n % 49 == 0 else '',
              (', 11: %s' % classes(B, 11)) if n % 11 == 0 else '', j0, case))
        print('   bad signings %d; outside F_0 %d = 384384 (E) + %d (S\' outside N\'(B); all of S\': %d, kinds (a) %d, (b1) %d, (b2) %d) + %d (III°; III minus F_0: %d) + %d (N\'(B))%s'
              % (res['total'], res['out'], res['S'], res['Sp'], res['ka'], res['kb1'], res['kb2'], res['IIIo'], res['IIIF'], res['Np'], '' if res['out'] == 384384 + res['S'] + res['IIIo'] + res['Np'] else ' minus the overlaps (E with N\'(B): %d; III° with S\': %d)' % (384384 - res['EnotN'], res['IIIo'] - res['IIIonotS'])))
        print('   |PP| = %d, pairs that occur in III°: %d (6 * %d = %d); W+(A) = %d, |N\'(A)| = %d, |N\'(A\')| = %d, W+(A) + |N\'(A\')| = %d; |N\'(Y u Z)| = %d; divisors of a level below j_0: %d, signings bad at one of them: %d; below 3206110: %d; %.0f s'
              % (cP, used, used, 6 * used, wp, res['NA'], res['NA2'], wp + res['NA2'], res['NYZ'], res['nlow'], res['low'], 3206110 - res['total'], time.time() - t0), flush=True)
    return res
def crt(r3, q3, rm, m):
    if m == 1: return r3
    return (r3 * m * pow(m, -1, q3) + rm * q3 * pow(q3, -1, m)) % (q3 * m)
BEST = [492, 756, 783, 1950, 2189, 3888, 4394, 5106, 6319, 6319, 7050, 7544]
def named():
    B = [x for x in BEST for _ in (0, 1)]
    analyse(B, 8505, 'the best multiset known of the row (the coordinator\'s, twelve pairs):')
    P2 = [731, 2484, 3402, 4861, 5130, 6564, 6806, 7050, 7053, 7782, 7786, 8281]
    analyse([x for x in P2 for _ in (0, 1)], 8505, 'the second multiset of the row in recount-ends-1.out:')
    # a second level of 5 under the class of ten modulo 5 (the five pairs of Y u Z), the others in one class modulo 25 each
    r25 = {}; k = 0; out = []
    for i, x in enumerate(BEST):
        if x % 5 == 4: r = 4 + 5 * k; k += 1
        else: r = x % 5
        out.append(crt(x % 1701, 1701, r, 25))
    assert k == 5
    analyse([x for x in out for _ in (0, 1)], 42525, 'the best multiset with its class of ten modulo 5 in the five classes modulo 25 above it (pairs):')
    return out
def after():
    # referee r1464b's change 6: N'(B) = 30928 inside the row; larger S' and W+(A) than the text as returned met
    P = [0, 18, 155, 191, 192, 228, 385, 402, 751, 769, 981, 999]
    analyse([x for x in P for _ in (0, 1)], 1155, 'referee r1464b\'s multiset on Z_1155 (twelve pairs):')
    B = [x for x in [15, 33, 36, 51, 69, 87, 102] for _ in (0, 1)] + [70] * 6 + [35] * 4
    analyse(B, 105, 'referee r1464b\'s multiset on Z_105:')
    # split level 2: every element b of a multiset of the row replaced by 3b + 1 on the modulus times 3
    analyse([3 * x + 1 for x in BEST for _ in (0, 1)], 3 * 8505, 'the best multiset known with 3b + 1 for b, on Z_25515 (split level 2):')
    B = [0, 0, 1, 1, 84, 84, 87, 87, 136, 136, 249, 249, 261, 261, 271, 271, 326, 326, 326, 326, 327, 327, 333, 333]
    analyse([3 * x + 1 for x in B], 3 * 405, 'the multiset of Remark L (4) with 3b + 1 for b, on Z_1215 (split level 2):')
def random_row(rng):
    K = rng.choice([3, 4, 4, 5]); m = rng.choice([1, 5, 5, 7, 35, 35, 25]); n = 3 ** K * m; q = 3 ** (K - 1)
    def tree(sz, l, pairs_):
        if sz == 1 or l > K - 1 or rng.random() < 0.12: return [0] * sz
        unit = 2 if (pairs_ and sz % 2 == 0) else 1; k = sz // unit
        if k == 1: return [0] * sz
        ll = l
        while ll < K - 1 and rng.random() < 0.3: ll += 1
        nparts = rng.choice([2, 3, 3]) if k >= 3 else 2
        cuts = sorted(rng.sample(range(1, k), nparts - 1)); parts = [b - a for a, b in zip([0] + cuts, cuts + [k])]
        out = []
        for part, g in zip(parts, rng.sample(range(3), nparts)): out += [g * 3 ** (ll - 1) + t for t in tree(part * unit, ll + 1, pairs_)]
        return out
    pr = rng.random() < 0.8
    rx = tree(14, 1, pr); ry = tree(6, 1, pr); rz = tree(4, 1, pr)
    res3 = [3 * r for r in rx] + [1 + 3 * r for r in ry] + [2 + 3 * r for r in rz]
    if m == 1: return res3, n
    if m % 5 == 0 and rng.random() < 0.65:
        # second form: aligned with the classes at 3.  A = X u Z one full group at 5 with a list of T18's Lemma C18 (5), Z a class of four, or inside
        # the largest class, or at random; Y in the class of Z, or Y u Z one full group (2,2,2,2,2), or at random
        sizes = list(rng.choice([(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2), (4, 4, 4, 4, 2), (4, 4, 4, 4, 2)])); rng.shuffle(sizes)
        slots = [c for c, sz in enumerate(sizes) for _ in range(sz)]; zk = rng.random(); zc = None
        if zk < 0.4 and 4 in sizes: zc = [sizes.index(4)] * 4
        elif zk < 0.7 and max(sizes) > 4: zc = [max(range(5), key=lambda t: sizes[t])] * 4
        if zc is not None:
            xc = slots[:]
            for c in zc: xc.remove(c)
            if rng.random() < 0.3: rng.shuffle(xc)
        else:
            rng.shuffle(slots); xc = slots[:14]; zc = slots[14:]
            if rng.random() < 0.7: xc.sort()
        yk = rng.random()
        if yk < 0.5: yc = [zc[0]] * 6
        elif yk < 0.75:
            yc = []
            for c in range(5): yc += [c] * max(0, 2 - zc.count(c))
            if len(yc) != 6: yc = [rng.randrange(5) for _ in range(6)]
        else: yc = [rng.randrange(5) for _ in range(6)]
        r5 = xc + yc + zc; other = m // 5
        if other == 1: rm = r5
        elif other == 7:
            pal = rng.sample(range(7), rng.choice([1, 2, 3])); r7 = [rng.choice(pal) for _ in range(12)]
            rm = [(21 * a + 15 * r7[i // 2]) % 35 for i, a in enumerate(r5)]
        else: rm = [a + 5 * rng.choice([0, 0, 0, 1, 2]) for a in r5]
        return [crt(r, 3 ** K, x, m) for r, x in zip(res3, rm)], n
    kind = rng.random(); keys = sorted(set(res3))
    if kind < 0.45:            # equal elements keep one residue; a palette of classes modulo m
        pal = rng.sample(range(m), min(m, rng.choice([3, 5, 5, 7]))); mp = {k: rng.choice(pal) for k in keys}; rm = [mp[r] for r in res3]
    elif kind < 0.8:           # the classes modulo 5 filled in turn (lists near the heavy ones), random modulo the rest
        order = list(range(24)); rng.shuffle(order); sizes = rng.choice([(6, 6, 4, 4, 4), (10, 4, 4, 4, 2), (8, 4, 4, 4, 4), (6, 6, 6, 4, 2), (8, 6, 4, 4, 2), (12, 4, 4, 2, 2)])
        rm = [0] * 24; pos = 0; other = m // 5 if m % 5 == 0 else m
        for c, s in enumerate(sizes):
            for i in order[pos:pos + s]: rm[i] = (c % 5 if m % 5 == 0 else rng.randrange(m)) + (5 * rng.randrange(other) if m % 5 == 0 and other > 1 and rng.random() < 0.5 else 0)
            pos += s
        rm = [r % m for r in rm]
    else: rm = [rng.randrange(m) for _ in res3]
    return [crt(r, 3 ** K, x, m) for r, x in zip(res3, rm)], n
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'named': named()
    elif mode == 'after': after()
    elif mode == 'file':
        for line in open(sys.argv[2]):
            if '|' not in line: continue
            label, n, bs = [t.strip() for t in line.split('|')]
            analyse([int(x) for x in bs.split(',')], int(n), label)
    else:
        seed, secs = int(sys.argv[2]), float(sys.argv[3]); rng = random.Random(seed); t0 = time.time(); cnt = 0; best = {}; skipped = 0; nyz0 = 0
        while time.time() - t0 < secs:
            B, n = random_row(rng)
            j0, cls = rl24.split(B, n)
            if tuple(len(c) for c in cls) != (14, 6, 4): skipped += 1; continue
            r = analyse(B, n, verbose=False); cnt += 1
            nyz0 += int(r['NYZ'] == 0)
            for key in ('out', 'Sp', 'S', 'IIIo', 'Np', 'pairs', 'Wp', 'NA', 'NA2', 'kb1', 'kb2'):
                if r[key] > best.get(key, (-1,))[0]: best[key] = (r[key], n, sorted(B))
        print('multisets of the row checked (all assertions held): %d in %.0f s (third form); of them with N\'(Y u Z) empty: %d' % (cnt, time.time() - t0, nyz0))
        for key in sorted(best): print('   largest %-6s met: %7d on Z_%d %s' % (key, best[key][0], best[key][1], best[key][2]))
