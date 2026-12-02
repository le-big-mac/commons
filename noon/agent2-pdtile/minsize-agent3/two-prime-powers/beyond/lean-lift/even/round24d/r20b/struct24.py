r"""R20b: the clauses on the structure of 5 and of 7 for B one full group (6,6,4,4,4) at level 1 of 5, first split (20,2,2).
check(res) ASSERTS, on the exact sets of frame24.analyse, for the placement of the two pairs modulo 5:
 every placement: |E(A)|, |E(A')| <= 514; N'(B) = (Pure \ F_0) u A(B), |A(B)| <= 2056 (N24's, a check of the given);
     if P, P' are not congruent as multisets modulo 5: no signing of S is bad at 3^j0*e with 5 | e      [Lemma S24 (i)]
 (alpha): eta, eta' one-to-one on S; the signings of S with eta in Pure(A) have tau = +-2 and number at most 7200;
     N'(A) \ Pure(A) lies in E(A); every signing of S bad at 3^j0*e with 5 | e has eta in Pure(A); |S| <= |N'(A)| <= 7714;
     Lemma S7: if 7 has no live level for A, or P, P' are not congruent modulo 7^lA (lA the first live level of 7 of A): |S| <= 7204;
     Lemma P7: if X_W > 31848: C has 3-split (8,6,6), FORM(l) for exactly one l, p1 = p2 and q = q' modulo 3^j1*7^l;
     Lemma T7 (the table): the bound of the structure for |N'(B)|, for |S| and for the whole; and Bad \ F_0 <= 501954
 (beta): the signings of S with eta in Pure(A) have tau = +-2 and number at most 3852; eta one-to-one on S;
     the others have eta in E(A) \ Pure(A); |S| <= 4366                                                   (the same for A')
 (beta'), (gamma): eta(S) in E(A), eta'(S) in E(A'); |S| <= 514
 (delta1) (a pair split, P and P' not congruent modulo 5): eta(S) in E(A), eta'(S) in E(A'); |S| <= 1028
 (delta2) (both pairs split over the same two classes): |N'(A) \ E(A)| <= Li(u) + Lh(u); |S| <= 2*(514 + Li(u) + Lh(u))
usage: import struct24"""
import numpy as np
from collections import Counter
import cnt24b as c, frame24, tables24b as tb

def sizes(X, q): return sorted(Counter(x % q for x in X).values(), reverse=True)

def live_levels(X, p, n):
    out = []; l = 1
    while n % p ** l == 0:
        g = {}
        for x in X: g.setdefault(x % p ** (l - 1), set()).add(x % p ** l)
        if any(len(v) == p for v in g.values()): out.append(l)
        l += 1
    return out

def placement(B):
    cls = Counter(x % 5 for x in B); a = [x % 5 for x in B[20:22]]; b = [x % 5 for x in B[22:24]]
    if a[0] == a[1] and b[0] == b[1]:
        if a[0] == b[0]: return 'alpha' if cls[a[0]] == 4 else 'beta'
        return "beta'" if cls[a[0]] != cls[b[0]] else 'gamma'
    return 'delta2' if sorted(a) == sorted(b) else 'delta1'

def form(C, n, j1):
    """the levels l of 7 with FORM(l) for C of 3-split (8,6,6) at level j1 (Z20's Proposition 5+)"""
    cl = {}
    for x in C: cl.setdefault(x % 3 ** j1, []).append(x)
    parts = sorted(cl.values(), key=lambda v: -len(v))
    if [len(p) for p in parts] != [8, 6, 6]: return None
    out = []; l = 1
    while n % 7 ** l == 0:
        ok = True
        for U in (parts[0] + parts[1], parts[0] + parts[2]):
            g = {}
            for x in U: g.setdefault(x % 7 ** (l - 1), Counter())[x % 7 ** l] += 1
            for cnt in g.values():
                if len(cnt) != 7 or len(set(cnt.values())) != 1: ok = False
        if ok: out.append(l)
        l += 1
    return out

def split_level(C, n):
    j = 1
    while n % 3 ** j == 0:
        if len({x % 3 ** j for x in C}) > 1: return j, sizes(C, 3 ** j)
        j += 1
    return None, [len(C)]

FOUR = {(4, 4, 4, 4, 4, 2, 2): 2048, (6, 4, 4, 4, 2, 2, 2): 1920, (6, 6, 4, 2, 2, 2, 2): 1800, (8, 4, 4, 2, 2, 2, 2): 1792}

def check(res):
    B, n, j0 = res['B'], res['n'], res['j0']; C, P, P2 = B[:20], B[20:22], B[22:24]
    assert sizes(B, 5) == [6, 6, 4, 4, 4]
    pl = placement(B); S = res['S_idx']; tauS = res['tauS']; nS = len(S)
    assert res['NB_is_pure_or_A'] and res['AB'] <= 2056 and res['pure'][5] == 28872 and res['Np'] <= 28872 + res['AB']
    S5 = np.zeros(1 << 24, dtype=bool)
    for d, s in res['badII'].items():
        if (d // 3 ** j0) % 5 == 0: S5[s] = True
    S5 &= res['Sset']; nS5 = int(S5.sum())
    cong5 = sorted(x % 5 for x in P) == sorted(x % 5 for x in P2)
    if not cong5: assert nS5 == 0
    inf = {}
    for name, sd, eS, A_, tw in (('A', res['sideA'], res['etaS'], C + P, res['eta_twice_A']), ('A2', res['sideA2'], res['eta2S'], C + P2, res['eta_twice_A2'])):
        es = sd['es']; mask = sd['mask']; b5 = 1 << es.index(5); m15 = sum(1 << t for t, e in enumerate(es) if e % 5)
        Pure = (mask & b5) != 0; E = ((mask & m15) != 0) & ~sd['F0']; nE = int(E.sum()); nPure = int((Pure & ~sd['F0']).sum())
        assert nE <= 514
        inP = Pure[eS]; inE = E[eS]; u = tuple(sorted(Counter(x % 5 for x in A_).values(), reverse=True))
        d = dict(nE=nE, nPure=nPure, S1=int(inP.sum()), u=u, N=int(sd['Np'].sum()), NnotE=int((sd['Np'] & ~E).sum()))
        if pl in ('alpha', 'beta'):
            assert not (sd['Np'] & ~Pure & ~E).any()                         # (F.3)
            assert (tauS[inP] != 0).all()
            assert tw == 0
            assert inE[~inP].all()
            assert not S5[S[~inP]].any()
            assert d['S1'] <= (7200 if pl == 'alpha' else 3852)
            assert nPure == (7200 if pl == 'alpha' else 7692)
            assert nS <= d['S1'] + int((E & ~Pure).sum())
            assert nS <= (7714 if pl == 'alpha' else 4366)
            if pl == 'alpha': assert nS <= d['N'] <= 7714
        elif pl in ("beta'", 'gamma'):
            assert inE.all() and nS <= 514
        elif pl == 'delta1':
            assert inE.all() and nS <= 1028
        else:
            li, lh = tb.Li(u), tb.Lh(u); d['Li'] = li; d['Lh'] = lh
            assert d['NnotE'] <= li + lh and nS <= 2 * (514 + li + lh)
        inf[name] = d
    out = dict(pl=pl, nS5=nS5, inf=inf, bound=None, note='')
    tot = res['out_F0']
    if pl == 'alpha':
        A = C + P; lA = live_levels(A, 7, n)
        s7 = (not lA) or sorted(x % 7 ** lA[0] for x in P) != sorted(x % 7 ** lA[0] for x in P2)
        if s7: assert nS <= 7204
        out['s7'] = s7
        # Statement 7': A one full group at a level l of 7 and both pairs inside one class modulo 7^l
        out['q7'] = None; sdA = res['sideA']; l7 = 1
        while n % 7 ** l7 == 0:
            q = 7 ** l7
            if len({x % (q // 7) for x in A}) == 1 and len({x % q for x in A}) == 7 and len({x % q for x in P + P2}) == 1:
                r = P[0] % q; ks = Counter(x % q for x in C)
                Q7 = 0
                for w in range(-24, 25):
                    if w == 0: continue
                    pr = 1
                    for cl in {x % q for x in A}:
                        if cl != r: pr *= tb.Cw(ks[cl], w)
                    Q7 += pr * (tb.Cw(ks.get(r, 0), w + 2) + tb.Cw(ks.get(r, 0), w - 2))
                bit = 1 << sdA['es'].index(q); es = sdA['es']; b5 = 1 << es.index(5)
                etaS = res['etaS']; m_ = sdA['mask'][etaS]
                n7 = int((((m_ & bit) != 0) & ((m_ & b5) == 0)).sum())
                A7 = int((((sdA['mask'] & bit) != 0) & ~sdA['F0']).sum())
                assert n7 <= Q7 and nS <= 7200 + Q7 + (inf['A']['nE'] - A7)
                out['q7'] = (l7, Q7, n7, A7)
            l7 += 1
        j1, sp = split_level(C, n); out['splitC'] = sp
        bound = 501954
        if res['XW'] > 31848:
            assert sp == [8, 6, 6]
            fl = form(C, n, j1); assert fl is not None and len(fl) == 1; l = fl[0]; q = 3 ** j1 * 7 ** l
            assert P[0] % q == P[1] % q and P2[0] % q == P2[1] % q                       # Lemma P7
            assert live_levels(C, 7, n) == [l] and live_levels(B, 7, n)[0] == l and live_levels(A, 7, n) == [l]
            lst = tuple(sizes(B, 7 ** l)); one = len({x % 7 ** (l - 1) for x in B}) == 1
            same = P[0] % 7 ** l == P2[0] % 7 ** l
            if one and lst in FOUR:
                assert tuple(sizes(C, 7 ** l)) == (4, 4, 4, 2, 2, 2, 2)
                aB = FOUR[lst] + 8; sB = 7714 if same else 7204; aB2 = aB; sB2 = sB
                if same:
                    assert out['q7'] is not None and out['q7'][0] == l and out['q7'][1] in (256, 224)
                    sB2 = 7200 + out['q7'][1] + 2
                    assert sB2 == (7458 if lst == (6, 4, 4, 4, 2, 2, 2) else 7426)
                out['note'] = 'X_W > 31848; B %s at 7, pairs %s' % (lst, 'on one class' if same else 'on two classes')
            else:
                aB = 2016; sB = 7714; sB2 = sB
                oneC = len({x % 7 ** (l - 1) for x in C}) == 1
                if oneC and tuple(sizes(C, 7 ** l)) == (4, 4, 4, 2, 2, 2, 2):
                    assert not one
                    aB2 = 1024 + 336; kind = 'the first list with a pair outside the class of C modulo 7^%d' % (l - 1)
                else:
                    aB2 = 64 + 336; kind = 'a group at level %d with classes of odd and of even size' % l
                out['note'] = 'X_W > 31848; B none of the four: %s' % kind
            assert res['AB'] <= aB and res['Np'] <= 28872 + aB and nS <= sB
            assert res['AB'] <= aB2 and res['Np'] <= 28872 + aB2 and nS <= sB2
            bound9 = 335920 + 4 * 31850 + sB + 28872 + aB
            assert bound9 <= 501922
            bound = 335920 + 4 * 31850 + sB2 + 28872 + aB2
            assert bound <= 501578 and bound <= bound9
        assert tot <= bound
        out['bound'] = bound
    elif pl == 'beta':
        out['bound'] = 335920 + 4 * res['XW'] + 4366 + 30928; assert tot <= out['bound']
    return out

def line(res, out):
    B, n = res['B'], res['n']; C = B[:20]
    a = out['inf']['A']; a2 = out['inf']['A2']
    s = '%-7s Z_%d B5 %s B7 %s C7 %s P%%35 %s P\'%%35 %s | out %d = T %d + S %d + W %d + N\' %d (-overlap %d) | X_W %d Z(C) %d | S: eta in Pure(A) %d, bad at 15e: %d, twice %d/%d; N\'(A) %d E(A) %d Exc(A) %d; A\' %d %d %d | A(B) %d%s%s' % (
        out['pl'], n, sizes(B, 5), sizes(B, 7), sizes(C, 7), [x % 35 for x in B[20:22]], [x % 35 for x in B[22:24]], res['out_F0'], res['T'], res['S'], res['W'], res['Np'],
        res['T'] + res['S'] + res['W'] + res['Np'] - res['out_F0'], res['XW'], res.get('ZC', -1), a['S1'], out['nS5'], res['eta_twice_A'], res['eta_twice_A2'],
        a['N'], a['nE'], res['ExcA'], a2['N'], a2['nE'], res['ExcA2'], res['AB'], (' | bound %d' % out['bound']) if out['bound'] else '', (' | ' + out['note']) if out['note'] else '')
    return s
