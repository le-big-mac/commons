r"""R1264, test of Lemma A22 on the two classes alone: for a multiset X of twelve and a multiset Y of six elements on Z_n
(n = 3^K * m), the pairs (eta, kappa) that the PROOF of Lemma A22 counts: eta bad at d and kappa bad at d for one common d
with 3 | d (the classes are taken with j_0 = 0), NOT both bad at the part e of d prime to 3, and s(eta) + s(kappa) != 0.
(Every signing of III° gives such a pair; so this set contains the pairs of the lemma.)  The generator and the form of the
test are R1064's t_pairs.py (round20/r1064), one size up; lib20.py is its library, copied unchanged.
ASSERTED for every (X, Y): the facts on the classes (|O(Y)| <= 2 at ONE value of v_3; |Z_>=(Y)| by the 3-split;
|O(X)| <= 154; |II(X) \ F_0| and |III(X) \ F_0| at most T12's two columns; |II(X)| <= 924 + |N'(X)|; |N'(X)| <= 8), and the
number of pairs is at most
  (C1)  20*|O*(X)|                                              if O(Y) is empty,
  (C2a) 2*(924 + |N'(X)|) + |Z_>=(Y)|*|O(X)|                    if O(Y) is not empty and v_Y <= j_X
        (in the first runs, t_pairs22-target-11, -tree-21, -tree-41 and test_row22-31: |O*(X)| + |N'(X)| for |O(X)|, a weaker assertion),
  (C2b) the number of the 3-split of X (CASE2B)                 if O(Y) is not empty and v_Y > j_X,
with the actual values of |O*(X)|, |N'(X)|, |Z_>=(Y)|; and at most 3112.  For the 3-splits (8,2,2), (6,4,2), (7,5) of X in
(C2b) also the number of the sub-case of the proof (function sub2b).
usage: t_pairs22.py SEED SECONDS [target|named]"""
import sys, time, random
import numpy as np
import lib20
T12 = {(12,): (0, 0), (11, 1): (0, 0), (10, 2): (4, 80), (9, 3): (0, 126), (8, 4): (0, 48), (7, 5): (16, 128), (6, 6): (0, 84),
       (10, 1, 1): (92, 0), (9, 2, 1): (0, 0), (8, 3, 1): (78, 0), (8, 2, 2): (114, 32), (7, 4, 1): (70, 0), (7, 3, 2): (26, 72),
       (6, 5, 1): (80, 0), (6, 4, 2): (120, 24), (6, 3, 3): (78, 48), (5, 5, 2): (32, 64), (5, 4, 3): (80, 60), (4, 4, 4): (130, 0)}
BADN = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344}
def crude2b(sp):
    m = 1
    for s in sp: m *= BADN[s]
    return 20 * sum(T12[sp]) + 2 * m
CASE2B = {sp: crude2b(sp) for sp in T12 if sp != (12,)}
CASE2B[(8, 2, 2)] = 3112; CASE2B[(6, 4, 2)] = 3072; CASE2B[(7, 5)] = 2992
ZGE = {(2, 2, 2): 8, (4, 1, 1): 0, (3, 3): 2, (4, 2): 12, (6,): 0, (5, 1): 0, (3, 2, 1): 0}
TOP = 3112
def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
def split(B, n):
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for idx, b in enumerate(B): cl.setdefault(b % 3 ** j, []).append(idx)
        if len(cl) > 1: return j, sorted(cl.values(), key=lambda c: -len(c))
        j += 1
    return None, [list(range(len(B)))]
def all_signs(m):
    idx = np.arange(1 << m, dtype=np.int64)
    return (1 - 2 * ((idx[:, None] >> np.arange(m)[None, :]) & 1)).astype(np.int64)
SG = {m: all_signs(m) for m in (4, 5, 6, 7, 8, 10, 12)}
def bad_all(C, n):
    S = SG[len(C)]; out = {}
    for d in lib20.divisors(n):
        if d == 1: out[d] = (S.sum(axis=1) == 0)
        else: out[d] = ~np.any(S @ lib20.elem_vecs(C, d) != 0, axis=1)
    return out
def facts(C, n, bs=None):
    bs = bad_all(C, n) if bs is None else bs
    j, cls = split(C, n); sp = tuple(len(c) for c in cls)
    F0 = bs[1]; z = np.zeros(len(F0), dtype=bool)
    N = z.copy(); II = z.copy(); III = z.copy(); allbad = z.copy(); vO = set(); lev = {}
    for d, s in bs.items():
        v = v3(d); allbad |= s
        if j is None or v < j: N |= s
        elif v == j: II |= s
        else: III |= s
        if (s & ~F0).any(): vO.add(v)
        lev.setdefault(v, z.copy()); lev[v] |= s
    GE = II | III
    return dict(j=j if j is not None else 99, sp=sp, cls=cls, O=int((allbad & ~F0).sum()), vO=vO, Zge=int((GE & F0).sum()),
                Ostar=int((GE & ~F0).sum()), II=int(II.sum()), IIout=int((II & ~F0).sum()), IIIout=int((III & ~F0).sum()),
                N=int(N.sum()), Np=int((N & ~F0).sum()), bad=int(allbad.sum()), lev=lev, F0=F0, allbad=allbad)
def pairs(bx, by, sx, sy):
    M = np.zeros((len(sx), len(sy)), dtype=bool); G = M.copy(); Q = M.copy()
    for d in bx:
        if d % 3:
            G |= np.outer(bx[d], by[d]); continue
        e = d
        while e % 3 == 0: e //= 3
        M |= np.outer(bx[d], by[d]) & ~np.outer(bx[e], by[e])
        Q |= np.outer(bx[d], by[d])
    nz = (sx[:, None] + sy[None, :]) != 0
    M &= nz; Q &= ~G & nz
    assert not (Q & ~M).any()
    return int(M.sum()), int(Q.sum())
def sub2b(X, n, fx, fy):
    """the number of the sub-case of the proof for the 3-splits (8,2,2), (6,4,2), (7,5) of X in case (C2b)"""
    sp = fx['sp']; vY = min(fy['vO']); jY = fy['j']
    big = [X[i] for i in fx['cls'][0]]
    if sp == (8, 2, 2):
        f8 = facts(big, n)
        assert f8['O'] <= 8 and f8['Np'] == 0
        if fx['IIout'] > 112:                      # second form: then N'(X_8 u P) and N'(X_8 u P') are not empty
            for t in (1, 2):
                U = big + [X[i] for i in fx['cls'][t]]
                assert facts(U, n)['Np'] > 0, ('II(X) minus F_0 above 112 with N\'(X_8 u P) empty', X, n)
        if f8['O'] == 0: return '(8,2,2) O(X8) empty', 2280 + 560
        # every signing of O(X8) has ONE level (Lemma L8)
        levs = {}
        o = f8['allbad'] & ~f8['F0']
        for v, s in f8['lev'].items():
            for i in np.nonzero(s & o)[0]: levs.setdefault(int(i), set()).add(v)
        assert all(len(t) == 1 for t in levs.values()), ('two levels for one signing of O(X8)', X, n)
        a = [min(t) for t in levs.values()]; mC = min(a)
        assert mC >= f8['j']
        z24 = np.zeros(len(o), dtype=bool)
        for v, s in f8['lev'].items():
            if v >= mC: z24 |= s & f8['F0']
        assert int(z24.sum()) <= 24, ('more than 24 of sum 0 from the least level on', X, n)
        if min(a) < jY: return '(8,2,2) some level of O(X8) below j_Y', 2280 + 640 + 192
        if vY < f8['j']: return '(8,2,2) levels of O(X8) >= j_Y, v_Y < j_8', 2280 + 256 + 560
        return '(8,2,2) levels of O(X8) >= j_Y, v_Y >= j_8', 2280 + 512      # third form (after the reports): 2792 for 2920, by the lists of S8 and L8 (the first referee's E2)
    if sp == (6, 4, 2):
        f6 = facts(big, n)
        assert f6['O'] <= 2 and len(f6['vO']) <= 1
        if f6['O'] == 0: return '(6,4,2) O(X6) empty', 2400 + 480
        if min(f6['vO']) < jY: return '(6,4,2) v_6 < j_Y', 2400 + 480 + 192
        return '(6,4,2) v_6 >= j_Y', 2400 + 192 + 480
    if sp == (7, 5):
        small = [X[i] for i in fx['cls'][1]]; f5 = facts(small, n)
        # Fact 5: the bad signings of five elements that do not have five equal signs have ONE level v_5
        S5 = SG[5]; eq5 = np.abs(S5.sum(axis=1)) == 5; ls = set()
        for v, s in f5['lev'].items():
            if (s & ~eq5).any(): ls.add(v)
            if (s & eq5).any(): assert f5['j'] == 99 or v < f5['j'], ('five equal signs bad at a level >= j_5', small, n)
        assert len(ls) <= 1 and int((f5['allbad'] & ~eq5).sum()) <= 6
        if ls and min(ls) == vY: return '(7,5) v_5 = v_Y', 2352
        return '(7,5) v_5 != v_Y', 2992
    return None, None
def bound(X, n, fx, fy):
    if fy['O'] == 0: return 'C1', 20 * fx['Ostar']
    assert len(fy['vO']) == 1
    vY = min(fy['vO'])
    if vY <= fx['j']: return 'C2a Y=' + str(fy['sp']), 2 * (924 + fx['Np']) + fy['Zge'] * fx['O']      # second form (after the first runs): |O(X)| for |O*(X)| + |N'(X)|
    name, num = sub2b(X, n, fx, fy)
    if name is not None:
        if fx['sp'] == (8, 2, 2) and fx['IIout'] <= 112: num -= 40                                   # second form: the clause "at most 3072 if |II(X) minus F_0| <= 112"
        assert num <= CASE2B[fx['sp']]
        return 'C2b ' + name, num
    return 'C2b X=' + str(fx['sp']), CASE2B[fx['sp']]
def check(X, Y, n, stats):
    bx = bad_all(X, n); by = bad_all(Y, n)
    fx = facts(X, n, bx); fy = facts(Y, n, by)
    assert fy['O'] <= 2 and len(fy['vO']) <= 1 and fy['Zge'] <= ZGE[fy['sp']] and (fy['O'] == 0 or fy['Zge'] <= 8), (Y, n)
    t2, t3 = T12[fx['sp']]
    assert fx['O'] <= 154 and fx['IIout'] <= t2 and fx['IIIout'] <= t3 and fx['Ostar'] <= t2 + t3 and fx['Np'] <= 8, (X, n, fx['sp'], fx['IIout'], fx['IIIout'], fx['Np'])
    assert fx['j'] == 99 or fx['II'] <= 924 + fx['Np'], (X, n)
    assert fx['N'] <= 924 + fx['Np']
    case, num = bound(X, n, fx, fy)
    c, cplus = pairs(bx, by, SG[12].sum(axis=1), SG[6].sum(axis=1))
    assert c <= num <= TOP, (X, Y, n, c, case, num)
    # ---- third form, after the two referees' reports (each assertion is of a statement added after the reports) ----
    if case.startswith('C2a'):                          # Lemma A22+ (the first referee's E3 (i)): the subset P+ in case (C2a)
        numplus = 2 * (924 + fx['Np']) + fy['Zge'] * fx['Ostar'] + min(2, fy['Zge']) * fx['Np']
        assert cplus <= numplus <= 3048, (X, Y, n, cplus, numplus)
        if cplus > stats.get('P+ in (C2a)', (-1,))[0]: stats['P+ in (C2a)'] = (cplus, numplus, n, sorted(X), sorted(Y), c)
    k3 = v3(n)                                          # Remark E2: few levels of 3
    assert k3 > 1 or c <= 2600, (X, Y, n, c)
    assert k3 > 2 or c <= 3032, (X, Y, n, c)
    if case.startswith('C2b (8,2,2)') or case.startswith('C2b (6,4,2)'):
        big = [X[i] for i in fx['cls'][0]]; bb = bad_all(big, n); f8 = facts(big, n, bb)
        PP = np.zeros((1 << len(big), 64), dtype=bool)
        for d in bb: PP |= np.outer(bb[d], by[d])
        PP &= ~np.outer(bb[1], by[1]); pp = int(PP.sum())   # the pairs of T16's Lemma P86 / of T14's row (6,6,2): bad at one common divisor, not both of sum 0
        cap, mult = (208, 4) if len(big) == 8 else (56, 12)
        assert pp <= cap and c <= 20 * fx['IIout'] + mult * pp, (X, Y, n, c, pp)     # Remark E1: the second road
        key = 'E1 class of %d with Y' % len(big)
        if pp > stats.get(key, (-1,))[0]: stats[key] = (pp, cap, n, sorted(big), sorted(Y), c)
        if c > 3096:                                    # Remark E2 (3)
            assert len(big) == 8 and fx['IIout'] == 114 and f8['sp'] == (4, 2, 2) and fx['j'] < f8['j'] < fy['j'], (X, Y, n, c)
    else: assert c <= 3096, (X, Y, n, c, case)
    if c > stats.get(case, (-1,))[0]: stats[case] = (c, num, n, sorted(X), sorted(Y), cplus)
    stats['n'] = stats.get('n', 0) + 1
    stats['cases'] = stats.get('cases', {}); stats['cases'][case] = stats['cases'].get(case, 0) + 1
    return c, case
def crt(r3, q3, rm, m):
    if m == 1: return r3
    return (r3 * m * pow(m, -1, q3) + rm * q3 * pow(q3, -1, m)) % (q3 * m)
def digits(rng, size, K, pairs_):
    def rec(sz, l):
        if sz == 1 or l > K or rng.random() < 0.10: return [0] * sz
        ll = l
        while ll < K and rng.random() < 0.3: ll += 1
        unit = 2 if (pairs_ and sz % 2 == 0 and rng.random() < 0.8) else 1
        k = sz // unit
        if k == 1: return [0] * sz
        nparts = rng.choice([2, 3, 3]) if k >= 3 else 2
        cuts = sorted(rng.sample(range(1, k), nparts - 1)); parts = [b - a for a, b in zip([0] + cuts, cuts + [k])]
        dg = rng.sample(range(3), nparts); out = []
        for part, g in zip(parts, dg):
            out += [g * 3 ** (ll - 1) + t for t in rec(part * unit, ll + 1)]
        return out
    return rec(size, 1)
def lift(rng, res, K, m):
    if m == 1: return res
    q3 = 3 ** K; kind = rng.random()
    if kind < 0.4: rm = [0] * len(res)
    elif kind < 0.75:
        pal = rng.sample(range(m), min(m, rng.choice([2, 3, 5]))); mp = {}
        rm = [mp.setdefault(r, rng.choice(pal)) for r in res]
    else: rm = [rng.randrange(m) for _ in res]
    return [crt(r, q3, x, m) for r, x in zip(res, rm)]
SPLITS = [(10, 2), (9, 3), (8, 4), (7, 5), (6, 6), (10, 1, 1), (8, 3, 1), (8, 2, 2), (8, 2, 2), (8, 2, 2), (7, 4, 1), (7, 3, 2), (6, 5, 1), (6, 4, 2), (6, 4, 2),
          (6, 3, 3), (5, 5, 2), (5, 4, 3), (4, 4, 4), (4, 4, 4), (7, 5), (11, 1), (9, 2, 1)]
def main():
    seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); stats = {}; t0 = time.time()
    MODS = [(4, 1), (5, 1), (6, 1), (4, 5), (3, 35), (4, 7), (5, 5), (3, 5), (3, 7), (5, 7), (4, 35), (3, 25), (3, 11)]
    TARGET = len(sys.argv) > 3 and sys.argv[3] == 'target'
    CLIMB = len(sys.argv) > 3 and sys.argv[3] == 'climb'
    TREE = CLIMB or (len(sys.argv) > 3 and sys.argv[3] == 'tree')
    ODD = len(sys.argv) > 3 and sys.argv[3] == 'odd'
    if ODD: MODS = [(4, 1), (5, 1), (4, 5), (4, 7), (3, 35), (5, 5), (4, 1)]
    OSPL = [(7, 5), (7, 5), (7, 5), (9, 3), (7, 3, 2), (5, 5, 2), (5, 4, 3), (6, 3, 3), (10, 1, 1), (8, 3, 1), (6, 5, 1), (7, 4, 1), (10, 2), (8, 4), (6, 6), (4, 4, 4), (8, 2, 2), (6, 4, 2)]
    def blocks(sz, l, K):
        # a class as blocks of equal elements on a random 3-tree: residues below 3^K that are 0 modulo 3^(l-1)
        if sz == 1 or l > K or rng.random() < 0.3: return [0] * sz
        ll = l
        while ll < K and rng.random() < 0.3: ll += 1
        npart = rng.choice([2, 3, 3]) if sz >= 3 else 2
        if sz == 3 and rng.random() < 0.6: parts = [1, 1, 1]
        elif sz == 5 and rng.random() < 0.6: parts = rng.choice([[3, 1, 1], [3, 2]])
        elif sz == 7 and rng.random() < 0.6: parts = rng.choice([[5, 1, 1], [3, 3, 1], [3, 2, 2], [4, 3], [5, 2]])
        else:
            cuts = sorted(rng.sample(range(1, sz), npart - 1)); parts = [b - a for a, b in zip([0] + cuts, cuts + [sz])]
        out = []
        for part, g in zip(parts, rng.sample(range(3), len(parts))):
            out += [g * 3 ** (ll - 1) + t for t in blocks(part, ll + 1, K)]
        return out
    if TREE: MODS = [(6, 1), (6, 1), (5, 1), (5, 5), (6, 5), (5, 7), (4, 35)]
    if len(sys.argv) > 4 and sys.argv[4] == 'few': MODS = [(1, 1), (2, 1), (1, 5), (2, 5), (1, 35), (2, 35), (2, 7), (1, 7), (2, 25), (2, 5), (2, 35)]      # third form: few levels of 3 (Remark E2)
    def sub(sz, K):
        if sz == 1: return [0]
        if sz == 3 and rng.random() < 0.7: return [0, 3, 6]
        if rng.random() < 0.35:
            npart = rng.choice([2, 3, 3]) if sz >= 3 else 2
            cuts = sorted(rng.sample(range(1, sz), npart - 1)); parts = [b - a for a, b in zip([0] + cuts, cuts + [sz])]
            out = []
            for part, g in zip(parts, rng.sample(range(3), npart)):
                if part == 3 and rng.random() < 0.5: out += [3 * g + 9 * h for h in range(3)]
                elif part >= 2 and rng.random() < 0.3: out += [3 * g + 9 * rng.randrange(3) for _ in range(part)]
                else: out += [3 * g] * part
            return out
        return [3 * t for t in digits(rng, sz, K - 1, rng.random() < 0.7)]
    def target_pair(K, m):
        sp = rng.choice(SPLITS); dg = rng.sample(range(3), len(sp)); res = []
        for part, g in zip(sp, dg): res += [g + x for x in sub(part, K)]
        ykind = rng.choice(['222', '222', '222', '411', '33']); lv = rng.choice([1, 2, 2, 3, 3, 4, 4, 5]) if K >= 5 else rng.randint(1, K - 1)
        lv = min(lv, K - 1); base = 3 ** (lv - 1)
        if ykind == '222': yres = [g * base for g in rng.sample(range(3), 3) for h in (0, 0)]
        elif ykind == '411': yres = [0] * 4 + [base, 2 * base]
        else:
            lv2 = rng.randint(lv + 1, K); b2 = 3 ** (lv2 - 1); yres = [0, b2, 2 * b2, base, base + b2, base + 2 * b2]
        return lift(rng, res, K, m), lift(rng, yres, K, m)
    while time.time() - t0 < secs:
        K, m = rng.choice(MODS); n = 3 ** K * m
        if ODD:
            sp = rng.choice(OSPL); res = []
            for part, g in zip(sp, rng.sample(range(3), len(sp))): res += [g + t for t in blocks(part, 2, K)]
            c0 = rng.randint(1, K); base = 3 ** (c0 - 1); yk = rng.random()
            if yk < 0.7: yres = [g * base for g in rng.sample(range(3), 3) for h in (0, 0)]
            elif yk < 0.85 and c0 < K:
                b2 = 3 ** rng.randint(c0, K - 1); yres = [0, b2, 2 * b2, base, base + b2, base + 2 * b2]
            else: yres = blocks(6, 1, K)
            if m > 1 and rng.random() < 0.5:
                key = sorted(set(res)); pal = rng.sample(range(m), min(m, rng.choice([2, 5, 7]))); mp = {k: rng.choice(pal) for k in key}
                if rng.random() < 0.4: mp = {k: i % m for i, k in enumerate(key)}
                X = [crt(r, 3 ** K, mp[r], m) for r in res]
            else: X = [crt(r, 3 ** K, 0, m) for r in res]
            Y = [crt(r, 3 ** K, 0, m) for r in yres]
            check(X, Y, n, stats); continue
        if TREE:
            # X: six pairs on a random 3-tree (first split at level 1 mostly), Y: three pairs split at a random level, or (3,3), (4,1,1), (4,2)
            while True:
                u = digits(rng, 6, K, False)
                if len(set(t % 3 for t in u)) > 1 or rng.random() < 0.15: break
            if m > 1:
                pal = rng.sample(range(m), min(m, rng.choice([1, 2, 5, 5, 7]))); um = [rng.choice(pal) for _ in u]
                if rng.random() < 0.3: um = [(i % 5) % m for i in range(6)]; rng.shuffle(um)
            else: um = [0] * 6
            X = [crt(r, 3 ** K, x, m) for r, x in zip(u, um) for _ in (0, 1)]
            c0 = rng.randint(1, K); base = 3 ** (c0 - 1); yk = rng.random()
            if yk < 0.75: yres = [g * base for g in rng.sample(range(3), 3) for h in (0, 0)]
            elif yk < 0.85 and c0 < K:
                b2 = 3 ** rng.randint(c0, K - 1); yres = [0, b2, 2 * b2, base, base + b2, base + 2 * b2]
            elif yk < 0.93: yres = [0] * 4 + [base, 2 * base]
            else: yres = [0, 0, 3 * base, 3 * base, base, base]
            ym = [rng.randrange(m) for _ in range(3)] if m > 1 and rng.random() < 0.5 else [0] * 3
            Y = [crt(r, 3 ** K, ym[i // 2], m) for i, r in enumerate(yres)]
            c, case = check(X, Y, n, stats)
            if CLIMB:
                # mode 'climb' (added last): a climb on the number of pairs by moves of whole pairs of equal elements of X
                # (a shift at one level of 3, a shift modulo m, or the place of another pair shifted at one level); Y is kept
                for step in range(40):
                    if time.time() - t0 > secs: break
                    X2 = X[:]; i = 2 * rng.randrange(6); r = rng.random()
                    if r < 0.5: new = (X[i] + (n // 3 ** rng.randint(1, K)) * rng.choice([1, 2])) % n
                    elif r < 0.75 and m > 1: new = (X[i] + 3 ** K * rng.randrange(1, m)) % n
                    else: new = (X[2 * rng.randrange(6)] + (n // 3 ** rng.randint(1, K)) * rng.choice([0, 1, 2])) % n
                    X2[i] = X2[i + 1] = new
                    c2, case2 = check(X2, Y, n, stats)
                    if c2 >= c: X, c = X2, c2
            continue
        if TARGET: X, Y = target_pair(K, m)
        else:
            X = lift(rng, digits(rng, 12, K, rng.random() < 0.6), K, m); Y = lift(rng, digits(rng, 6, K, rng.random() < 0.6), K, m)
        c, case = check(X, Y, n, stats)
        for step in range(25):
            if time.time() - t0 > secs: break
            X2, Y2 = X[:], Y[:]; T = X2 if rng.random() < 0.65 else Y2; i = rng.randrange(len(T)); r = rng.random()
            if r < 0.45: T[i] = (T[i] + (n // 3 ** rng.randint(1, K)) * rng.choice([1, 2])) % n
            elif r < 0.7: T[i] = T[rng.randrange(len(T))]
            elif r < 0.85 and m > 1: T[i] = (T[i] + 3 ** K * rng.randrange(1, m)) % n
            else:
                j = rng.randrange(len(T)); T[i] = (T[j] + (n // 3 ** rng.randint(1, K)) * rng.choice([1, 2])) % n
            if TARGET and (T is X2) and lib20.classes(X2, 3) != lib20.classes(X, 3): continue
            c2, case2 = check(X2, Y2, n, stats)
            if c2 >= c: X, Y, c = X2, Y2, c2
    print('pairs (X, Y) checked (all assertions held): %d in %.0f s' % (stats.get('n', 0), time.time() - t0))
    ADDED = [k for k in stats if k.startswith('P+ in') or k.startswith('E1 class')]
    for k in sorted(k for k in stats if k not in ('n', 'cases') and k not in ADDED):
        v = stats[k]; print('  case %-48s checked %6d  largest number of pairs met %4d (P+ %4d)  (its bound there %4d)  on Z_%d X = %s Y = %s' % (k, stats['cases'][k], v[0], v[5], v[1], v[2], v[3], v[4]))
    for k in sorted(ADDED):
        v = stats[k]; print('  added after the reports: %-26s largest %4d (its bound %4d) on Z_%d %s with Y = %s (pairs of the proof\'s set there: %d)' % (k, v[0], v[1], v[2], v[3], v[4], v[5]))
def named():
    stats = {}
    cases = [('the planner\'s best multiset of the row, classes divided by 3', 2835, [369, 369, 942, 942, 1752, 1752, 2752, 2752, 1043, 1043, 2037, 2037], None)]
    B = [1107, 1107, 2244, 2244, 2826, 2826, 3129, 3129, 3335, 3335, 4550, 4550, 5256, 5256, 5868, 5868, 6115, 6115, 6520, 6520, 6925, 6925]
    n = 8505
    cl = {}
    for b in B: cl.setdefault(b % 3, []).append(b)
    X = [c for c in cl.values() if len(c) == 12][0]; Y = [c for c in cl.values() if len(c) == 6][0]
    c, case = check(X, Y, n, stats)
    print('the planner\'s best multiset of the row (Z_8505): X = %s, Y = %s: pairs %d, case %s' % (X, Y, c, case))
    for k in sorted(k for k in stats if k not in ('n', 'cases') and not k.startswith('P+ in') and not k.startswith('E1 class')):
        v = stats[k]; print('  case %s: pairs %d (P+ %d), bound %d' % (k, v[0], v[5], v[1]))
if __name__ == '__main__':
    if len(sys.argv) > 3 and sys.argv[3] == 'named': named()
    else: main()
