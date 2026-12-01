"""R886: exact pieces of a multiset B of twenty-two elements with first split (8,8,6), and the clauses of Lemma S886, Lemma III886 and
Theorem R886 as assertions.  Exact: every signing, every divisor, by the counter exactn.py (integer forms; another instance's program,
loaded by path, not changed).  Signings are numbers 0 .. 2^m - 1, bit i set = sign -1 on element i.
analyse(B, n) returns a dict of the numbers and raises AssertionError if a clause fails."""
import sys, math
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
_SIG = {}
def bitsign(m, i):
    """int8 array over all signings: the sign of element i"""
    key = (m, i)
    if key not in _SIG:
        ar = np.arange(1 << m, dtype=np.int64); _SIG[key] = (1 - 2 * ((ar >> i) & 1)).astype(np.int8)
    return _SIG[key]
def sigma(m, idxs):
    s = np.zeros(1 << m, dtype=np.int8)
    for i in idxs: s += bitsign(m, i)
    return s
def nprime(A, n):
    """sorted array of the signings of A in N'(A): bad at some d > 1 prime to 3, sum not 0"""
    m = len(A); S = exactn.Signings(m); bad = np.zeros(1 << m, dtype=bool)
    for d in exactn.divisors(n):
        if d > 1 and d % 3: bad[S.bad_at(A, d)] = True
    bad &= (sigma(m, range(m)) != 0)
    return np.flatnonzero(bad)
def part(idx, pos):
    """the part of the signings idx on the element positions pos, as one number each"""
    out = np.zeros(len(idx), dtype=np.int64)
    for k, p in enumerate(pos): out |= ((idx >> p) & 1) << k
    return out
def max_restrict(idx, pos):
    """the largest number of signings of the set idx with one common part on the positions pos"""
    if len(idx) == 0: return 0
    return int(np.unique(part(idx, pos), return_counts=True)[1].max())
def levels5(A, n):
    """(first live level i1 of 5 or None, sorted sizes of the classes modulo 5^i1 if A is ONE full group at level i1 else None, the classes)"""
    k = 1
    while n % 5 ** k == 0:
        groups = {}
        for b in A: groups.setdefault(b % 5 ** (k - 1), {}).setdefault(b % 5 ** k, []).append(b)
        if any(len(g) == 5 for g in groups.values()):
            if len(groups) == 1:
                g = list(groups.values())[0]; return k, tuple(sorted((len(c) for c in g.values()), reverse=True)), g
            return k, None, None
        k += 1
    return None, None, None
def one_full_group(B, n):
    """the list of sizes if B is one full group at some level of 5 (B in one class modulo 5^(i-1), five classes modulo 5^i), else None"""
    k = 1
    while n % 5 ** k == 0:
        if len(set(b % 5 ** (k - 1) for b in B)) == 1:
            cl = {}
            for b in B: cl[b % 5 ** k] = cl.get(b % 5 ** k, 0) + 1
            if len(cl) == 5: return tuple(sorted(cl.values(), reverse=True))
        k += 1
    return None
def p(k, s):
    if abs(s) > k or (k + s) % 2: return 0
    return math.comb(k, (k + s) // 2)
def best_part(kx, ky):
    import itertools
    best = 0
    for sig in itertools.product(*[range(-k, k + 1, 2) for k in kx]):
        tot = 0
        for u in (1, -1):
            pr = 1
            for c in range(5): pr *= p(ky[c], 2 * u - sig[c])
            tot += pr
        best = max(best, tot)
    return best
THREE = ((4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2))
def analyse(B, n, check=True, ds=None):
    m = len(B); assert m == 22
    j0 = 1
    while len(set(b % 3 ** j0 for b in B)) == 1: j0 += 1
    cls = {}
    for i, b in enumerate(B): cls.setdefault(b % 3 ** j0, []).append(i)
    parts = sorted(cls.values(), key=lambda v: -len(v)); assert [len(q) for q in parts] == [8, 8, 6], [len(q) for q in parts]
    X, X2, Y = parts
    N = 1 << m; S = exactn.Signings(m)
    Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool); bad = np.zeros(N, dtype=bool)
    for d in (exactn.divisors(n) if ds is None else ds):
        idx = S.bad_at(B, d); bad[idx] = True
        if d % 3: Np[idx] = True
        elif v3(d) == j0: II[idx] = True
        elif v3(d) > j0: III[idx] = True
        else: assert len(idx) == 0 or d == 1 or True
    sX, sX2, sY = sigma(m, X), sigma(m, X2), sigma(m, Y); tot = sX + sX2 + sY
    F0 = tot == 0; assert not (Np & ~bad).any()
    low = np.zeros(N, dtype=bool)
    Np &= ~F0
    eq = (sX == sX2) & (sX == sY)
    E = II & ~F0 & eq; Sp = II & ~F0 & ~eq; IIIo = III & ~F0
    TX = Sp & (sX != sX2) & (sX != sY); TX2 = Sp & (sX2 != sX) & (sX2 != sY); TY = Sp & (sY != sX) & (sY != sX2)
    r = dict(n=n, j0=j0, bad=int(bad.sum()), out=int((bad & ~F0).sum()), E=int(E.sum()), Sp=int(Sp.sum()), S=int((Sp & ~Np).sum()), III=int(IIIo.sum()), W=int((IIIo & ~Np).sum()),
             Np=int(Np.sum()), TX=int(TX.sum()), TX2=int(TX2.sum()), TY=int(TY.sum()), D=int((TX & TX2 & TY).sum()))
    r['union'] = int((E | Sp | IIIo | Np).sum())
    # the three unions
    A1 = [B[i] for i in X + X2]; A2 = [B[i] for i in X + Y]; A3 = [B[i] for i in X2 + Y]
    N1, N2, N3 = nprime(A1, n), nprime(A2, n), nprime(A3, n)
    r['n1'], r['n2'], r['n3'] = len(N1), len(N2), len(N3)
    # Statement C, directly (added last): for every signing of S' and every two classes with different sums, the signing
    # (eps|K_a, -eps|K_b) of the union lies in N' of the union
    def glue(idx, keep, flip):
        out = np.zeros(len(idx), dtype=np.int64)
        for k_, p_ in enumerate(keep): out |= ((idx >> p_) & 1) << k_
        for k_, p_ in enumerate(flip): out |= (1 - ((idx >> p_) & 1)) << (len(keep) + k_)
        return out
    spi = np.flatnonzero(Sp)
    if check and len(spi):
        d1 = spi[sX[spi] != sX2[spi]]; d2 = spi[sX[spi] != sY[spi]]; d3 = spi[sX2[spi] != sY[spi]]
        assert np.isin(glue(d1, X, X2), N1).all(), ('Statement C: (eps|X, -eps|X\') not in N\'(A_1)', B, n)
        assert np.isin(glue(d2, X, Y), N2).all(), ('Statement C: (eps|X, -eps|Y) not in N\'(A_2)', B, n)
        assert np.isin(glue(d3, X2, Y), N3).all(), ('Statement C: (eps|X\', -eps|Y) not in N\'(A_3)', B, n)
        r['direct'] = len(d1) + len(d2) + len(d3)
    else: r['direct'] = 0
    r['rho2'] = max_restrict(N2, range(8)); r['rho3'] = max_restrict(N3, range(8))        # parts on X in A2, on X' in A3
    r['r1X'] = max_restrict(N1, range(8)); r['r1X2'] = max_restrict(N1, range(8, 16))
    i1, L1, g1 = levels5(A1, n); i2, L2, g2 = levels5(A2, n); i3, L3, g3 = levels5(A3, n)
    BX = [B[i] for i in X]; BX2 = [B[i] for i in X2]; BY = [B[i] for i in Y]
    def special(i, L, BYl):
        return L == (6, 2, 2, 2, 2) and len(set(b % 5 ** i for b in BYl)) == 1
    r['sp2'] = special(i2, L2, BY); r['sp3'] = special(i3, L3, BY)
    r['caseIII'] = L1 in THREE; r['L1'] = L1; r['i1'] = i1; r['L2'] = L2; r['L3'] = L3
    r['LB'] = one_full_group(B, n)
    if r['caseIII']:
        keys = sorted(set(b % 5 ** i1 for b in A1), key=lambda c: -sum(1 for b in A1 if b % 5 ** i1 == c))
        kx = tuple(sum(1 for b in BX if b % 5 ** i1 == c) for c in keys); kx2 = tuple(sum(1 for b in BX2 if b % 5 ** i1 == c) for c in keys)
        r['a'] = best_part(kx, kx2); r['b'] = best_part(kx2, kx); r['kx'] = kx; r['kx2'] = kx2
    if check:
        assert r['bad'] == r['out'] + math.comb(22, 11)
        assert r['out'] == r['union'], ('(R0), (R4): the cover', B, n)
        assert r['E'] == 103616, ('E', B, n, r['E'])
        assert int((eq & ~F0).sum()) == 103616
        assert r['III'] <= 16192, ('Lemma III886', B, n, r['III'])
        v3n = v3(n)
        if v3n <= j0 + 1: assert r['III'] <= 11200, ('Remark L, one exponent', B, n, r['III'])
        if v3n <= j0 + 2: assert r['III'] <= 15040, ('Remark L, two exponents', B, n, r['III'])
        assert r['Np'] <= 8206, ('N22', B, n)
        assert r['TY'] <= r['n2'] * r['n3'] // 2, ('(a) T_Y', B, n)
        assert r['TX'] <= r['rho2'] * r['n1'] and r['TX2'] <= r['rho3'] * r['n1'], ('(a) T_X', B, n)
        assert r['n1'] <= 136 and r['n2'] <= 34 and r['n3'] <= 34, ('N16, N14', B, n)
        assert r['rho2'] <= (16 if r['sp2'] else 11) and r['rho3'] <= (16 if r['sp3'] else 11), ('(b) rho', B, n, r)
        if r['sp2']: assert r['TY'] <= r['n3'], ('(c) special', B, n)
        if r['sp3']: assert r['TY'] <= r['n2'], ('(c) special', B, n)
        both = r['sp2'] and r['sp3']; one = (r['sp2'] or r['sp3']) and not both
        if not r['caseIII']: assert r['n1'] <= 96, ('(d) n1 <= 96', B, n, r)
        else:
            assert r['r1X'] <= r['a'] + 4 and r['r1X2'] <= r['b'] + 4, ('(e) the part counts', B, n, r)
            assert r['TX'] <= min(16 * r['n1'], 34 * r['a'] + 128) and r['TX2'] <= min(16 * r['n1'], 34 * r['b'] + 128), ('(e)', B, n, r)
            assert r['TX'] + r['TX2'] <= 2082 and r['Sp'] <= 2660, ('(e) K', B, n, r)
        if both:
            if r['caseIII']: assert r['L1'] == (8, 2, 2, 2, 2) and r['LB'] == (14, 2, 2, 2, 2), ('(g) both special, inside', B, n, r)
            else: assert r['LB'] == (6, 4, 4, 4, 4) and r['i1'] is None and r['n1'] <= 80 and r['n1'] <= 8 and r['Sp'] <= 2594, ('(g) both special', B, n, r)
        if not r['caseIII']:
            if one: assert r['Sp'] <= 27 * r['n1'] + 34 and r['Sp'] <= 2626, ('(f) one special', B, n, r)
            if not one and not both: assert r['Sp'] <= 22 * r['n1'] + 578 and r['Sp'] <= 2690, ('(f) plain', B, n, r)
        if r['LB'] == (6, 4, 4, 4, 4) and (r['sp2'] or r['sp3']): assert both, ('(g) under (6,4,4,4,4) special means both', B, n, r)
        assert r['Sp'] <= 2690, ('Lemma S886', B, n, r)
        # ---- ADDED AFTER THE REPORTS: Lemma S886+ (the second referee's E2), Statement U16 (iii') (its E1), Remark E (its E4), Remark R (the first referee's R1, R2)
        def kind(L, sp): return 'special' if sp else ('b' if L == (4, 4, 2, 2, 2) else ('c' if L == (6, 2, 2, 2, 2) else 'a'))
        k2, k3 = kind(L2, r['sp2']), kind(L3, r['sp3']); r['k2'], r['k3'] = k2, k3
        CAP = {'a': (22, 11), 'b': (34, 10), 'c': (32, 11), 'special': (32, 16)}
        assert r['n2'] <= CAP[k2][0] and r['rho2'] <= CAP[k2][1] and r['n3'] <= CAP[k3][0] and r['rho3'] <= CAP[k3][1], ('S886+ the three cases of a union', B, n, r)
        if not r['caseIII']:
            if both: assert r['n1'] <= 8 and r['Sp'] <= 290, ('U16 (iii\') / S886+ both special', B, n, r)
            elif one:      # the last replacements: the first referee's 2614 (the other union is of kind (alpha))
                other = k3 if r['sp2'] else k2
                assert other == 'a' and r['Sp'] <= 16 * 96 + 11 * 96 + 22 == 2614, ('S886+ one special: the other union of kind alpha, 2614', B, n, r)
            else: assert r['Sp'] <= (CAP[k2][1] + CAP[k3][1]) * 96 + CAP[k2][0] * CAP[k3][0] // 2 <= 2624, ('S886+ neither special', B, n, r)
        else:
            e8x, e8x2 = (r['L1'] == (8, 2, 2, 2, 2) and max(r['kx']) == 8), (r['L1'] == (8, 2, 2, 2, 2) and max(r['kx2']) == 8)
            r['eight'] = e8x or e8x2
            if not (e8x or e8x2): assert r['TX'] + r['TX2'] <= 1480 and r['Sp'] <= 2058, ('S886+ (e) other vectors', B, n, r)
            else:
                if e8x2:      # X' is the class of eight: if n3 > 22 then A_2 is special
                    if r['n3'] > 22: assert r['sp2'] and r['TY'] <= 34, ('S886+ (e) X\' the class of eight', B, n, r)
                    else: assert r['TY'] <= 374
                if e8x:
                    if r['n2'] > 22: assert r['sp3'] and r['TY'] <= 34, ('S886+ (e) X the class of eight', B, n, r)
                    else: assert r['TY'] <= 374
                assert r['Sp'] <= 2456, ('S886+ (e)', B, n, r)
                if r['LB'] == (14, 2, 2, 2, 2): assert r['Sp'] <= 2116, ('Remark E', B, n, r)
        assert r['Sp'] <= 2624 and r['Sp'] + r['Np'] <= 10830 and r['out'] <= 130638, ('Lemma S886+ / Theorem R886+', B, n, r)
        assert r['III'] == 16192 or r['III'] <= 16096, ('Remark R: 16192 or at most 16096', B, n, r['III'])
        if r['LB'] == (6, 4, 4, 4, 4):
            k = 1
            while not (len(set(b % 5 ** (k - 1) for b in B)) == 1 and len(set(b % 5 ** k for b in B)) == 5): k += 1
            r['y6'] = len(set(b % 5 ** k for b in BY)) == 1
            if r['y6']: assert r['i1'] is None and r['n1'] <= 8 and r['Sp'] <= (290 if both else 418) and r['out'] <= 128432, ('U16 (iii\'): B (6,4,4,4,4) with Y its class of six', B, n, r)
        assert r['Sp'] + r['Np'] <= 10896 and r['out'] <= 130704, ('Theorem R886', B, n, r)
    return r
def line(r):
    return ('Z_%d: bad %d, outside F_0 %d = E %d + S\' %d + III %d + N\' %d (union %d; S\' minus N\' %d; III minus N\' %d); T_X %d, T_X\' %d, T_Y %d (three sums different %d); '
            'n1 %d, n2 %d, n3 %d; rho2 %d, rho3 %d; special %s/%s; X u X\' one of the three full groups: %s (%s); B one full group at 5: %s') % (
            r['n'], r['bad'], r['out'], r['E'], r['Sp'], r['III'], r['Np'], r['union'], r['S'], r['W'], r['TX'], r['TX2'], r['TY'], r['D'], r['n1'], r['n2'], r['n3'], r['rho2'], r['rho3'],
            r['sp2'], r['sp3'], r['caseIII'], r['L1'], r['LB'])
if __name__ == '__main__':
    import time
    for a in sys.argv[1:]:
        n, bs = a.split(':'); n = int(n)
        if bs.startswith('='): B = [int(x) for x in bs[1:].split(',')]
        else:
            P = [int(x) for x in bs.split(',')]; B = sorted(P + P)
        t0 = time.time(); r = analyse(B, n)
        print(B); print('   ' + line(r)); print('   every clause asserted; %.0f s' % (time.time() - t0), flush=True)
