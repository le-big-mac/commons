"""Second look: referee's checks of the clauses added to R20b after the reports, case (alpha), on one multiset:
Statement 7+ (a), (b); Statement 8+; the last row of Statement 9 (1360, 501266); Statement 9++ (501258; 501442, 501314,
501194; 501570, 501410; 501534); the rows of Statement 9 / 9+ (c).  All from the definitions, with my counter."""
import numpy as np
import refcount as rc, refframe as rf

M20 = (1 << 20) - 1
CZ = [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]
FOUR = {(4, 4, 4, 4, 4, 2, 2): 2048, (6, 4, 4, 4, 2, 2, 2): 1920, (6, 6, 4, 2, 2, 2, 2): 1800, (8, 4, 4, 2, 2, 2, 2): 1792}


def zc(C, n):
    """Z(C): the signings of C bad at some 3^j e (j >= 1, 3 not | e) and at no divisor of e"""
    N = 1 << len(C)
    bad = {d: rc.bad_bool(C, d) for d in rc.divisors(n)}
    es = [e for e in bad if e % 3]
    Z = np.zeros(N, bool)
    for e in es:
        low = np.zeros(N, bool)
        for g in es:
            if e % g == 0:
                low |= bad[g]
        j = 1
        while (3 ** j * e) in bad:
            Z |= bad[3 ** j * e] & ~low
            j += 1
    return Z


def live_levels(X, p, n):
    out = []
    l = 1
    while n % p ** l == 0:
        g = {}
        for x in X:
            g.setdefault(x % p ** (l - 1), set()).add(x % p ** l)
        if any(len(v) == p for v in g.values()):
            out.append(l)
        l += 1
    return out


def sizes(X, q):
    return sorted((len(v) for v in rf.classes5(X, q).values()), reverse=True)


def check(C, P, Pp, n, r):
    X = r['_']
    W = X['W']
    Xv = np.unique(W & M20)
    Z = zc(C, n)
    nZ = int(Z.sum())
    assert Z[Xv].all(), 'X not in Z(C)'
    assert len(Xv) == r['XW']
    out, S, XW = r['out'], r['S'], r['XW']
    info = dict(nZ=nZ, row='', bound=None, ng=[])
    # Statement 7+ (a): at most 2 signings of A (of A') outside F_0 are bad at some e > 1 prime to 105
    for name in ('A', 'Ap'):
        s = X['sets'][name]
        g = np.zeros(1 << 22, bool)
        for e in s['bad']:
            if e > 1 and e % 5 and e % 7:
                g |= s['bad'][e]
        ng = int((g & ~s['F0']).sum())
        assert ng <= 2, ('7+ (a) fails', ng)
        info['ng'].append(ng)
    if r.get('placement') != 'alpha':
        return info
    assert nZ <= 31850 and XW <= nZ and S <= 7714 and r['Np'] <= 28872 + r['AB'] <= 30928 and out <= 501954
    A = list(C) + list(P)
    lA = live_levels(A, 7, n)
    hyp7 = (not lA) or sorted(p % 7 ** lA[0] for p in P) != sorted(p % 7 ** lA[0] for p in Pp)
    info['hyp7'] = hyp7
    if hyp7:
        assert S <= 7202, ('7+ (b) fails', S)
    if XW > 31848:
        assert XW == 31850 == nZ, '8+ fails'            # X in Z(C) and equal numbers: X = Z(C)
    if nZ > 31848:
        assert nZ == 31850
        B = list(C) + list(P) + list(Pp)
        lB = live_levels(B, 7, n)
        assert lB
        l = lB[0]
        q = 7 ** l
        one = len(set(b % (q // 7) for b in B)) == 1
        lst = tuple(sizes(B, q)) if one else None
        four = one and lst in FOUR
        inside = (P[0] % q == P[1] % q) and (Pp[0] % q == Pp[1] % q)
        w4 = 4 * (31850 if XW > 31848 else 31848)
        if not four:
            assert r['AB'] <= 1360, ('1360 fails', r['AB'])
            bound = 335920 + w4 + 7714 + 28872 + 1360
            row = 'none of the four'
            if XW > 31848:
                assert inside                     # Statement 8
        elif inside:
            assert sizes(C, q) == [4, 4, 4, 2, 2, 2, 2]
            Nb = 28872 + FOUR[lst] + 8
            assert r['Np'] <= Nb
            if P[0] % q != Pp[0] % q:
                assert S <= 7202
                bound = 335920 + w4 + 7202 + Nb
                row = 'one of the four %s, the pairs on two classes' % (lst,)
            else:
                k = sum(1 for c in C if c % q == P[0] % q)
                assert k in (2, 4)
                smax = 7458 if k == 2 else 7426
                assert S <= smax
                bound = 335920 + w4 + smax + Nb
                row = 'one of the four %s, both pairs on one class of %d of C' % (lst, k)
        else:
            assert XW <= 31848, 'Statement 8 fails'
            assert S <= 7294
            for name, lost in (('A', Pp), ('Ap', P)):
                if lost[0] % q != lost[1] % q:
                    s = X['sets'][name]
                    assert not (s['bad'][q] & ~s['F0']).any(), 'a signing of A bad at 7^l'
            bound = 501534
            row = 'one of the four %s, a pair over two classes' % (lst,)
        assert out <= bound and out <= 501578, ('row bound fails', out, bound)
        if XW <= 31848:
            assert out <= 501570
        info['row'] = row + ('; X_W > 31848' if XW > 31848 else '; X_W <= 31848')
        info['bound'] = bound
    return info


def fact8(p7, p243=(1, 1, 2, 2), with11=True, p25=None, r7C=None, p11=(0, 0, 0, 0)):
    """the class of Z20's Fact 8 (a) (data: its residues modulo 81, 25, 7) with two pairs; n = 243*25*7(*11)"""
    miss = [v for v in range(5) if all(x % 5 != v for x in CZ)][0]
    order = sorted(range(20), key=lambda i: CZ[i])
    r11 = [None] * 20
    for k, i in enumerate(order):
        r11[i] = 1 + k // 2
    mods = [243, 25, 7] + ([11] if with11 else [])
    if p25 is None:
        p25 = (miss, miss, miss + 5, miss + 5)
    B = []
    for i, x in enumerate(CZ):
        res = [3 * (x % 81), x % 25, (x % 7 if r7C is None else r7C[i])] + ([r11[i]] if with11 else [])
        B.append(rc.crt(res, mods))
    for k in range(4):
        res = [p243[k], p25[k], p7[k]] + ([p11[k]] if with11 else [])
        B.append(rc.crt(res, mods))
    n = 1
    for m in mods:
        n *= m
    return B[:20], B[20:22], B[22:], n
