"""Referee's checks of Statements 1, 3, 4, 5, 6 of R20b on one multiset of the row (20,2,2), from the definitions.
B is given as C (20 elements), P (2), P' (2), in this order of elements (bits 0..19, 20..21, 22..23)."""
import numpy as np
from itertools import product
from math import comb
import refcount as rc

M20 = (1 << 20) - 1


def Cnt(r, w):
    """number of signings of r elements with sum w"""
    if (r + w) % 2 or abs(w) > r:
        return 0
    return comb(r, (r + w) // 2)


def Li_Lh(u):
    """R18b's two counts for a list u of five sizes (Lemma F22 (F.4) (ii)), from its words:
    Li: signings with a sum other than 0 that satisfy the conditions of (F.2) for every two classes:
        |U_s|+|U_t| even and <= 12: equal sums; odd and <= 11: difference +-7 or +-11, +-7 if <= 9.
    Lh: signings with a sum other than 0 made of the three types of (F.1') with at least one hosting class:
        hosting (size 5 or 7, sum +-5; 1 signing for each sign if 5, at most 3 if 7); even (even size, sum 0);
        seven (size 7, seven equal signs)."""
    li = 0
    ranges = [range(-s, s + 1, 2) for s in u]
    for sums in product(*ranges):
        if sum(sums) == 0:
            continue
        ok = True
        for a in range(5):
            for b in range(a + 1, 5):
                r = u[a] + u[b]
                dd = abs(sums[a] - sums[b])
                if r % 2 == 0:
                    if r <= 12 and dd != 0:
                        ok = False
                else:
                    if r <= 9 and dd != 7:
                        ok = False
                    elif r == 11 and dd not in (7, 11):
                        ok = False
        if ok:
            w = 1
            for s, x in zip(u, sums):
                w *= Cnt(s, x)
            li += w
    # Lh: types for each class: list of (sum, number of signings, hosting?)
    opts = []
    for s in u:
        o = []
        if s % 2 == 0:
            o.append((0, Cnt(s, 0), False))
        if s == 5:
            o += [(5, 1, True), (-5, 1, True)]
        if s == 7:
            o += [(5, 3, True), (-5, 3, True), (7, 1, False), (-7, 1, False)]
        opts.append(o)
    lh = 0
    for ch in product(*opts):
        if not any(c[2] for c in ch):
            continue
        if sum(c[0] for c in ch) == 0:
            continue
        w = 1
        for c in ch:
            w *= c[1]
        lh += w
    return li, lh


def pure_count(u):
    return sum(np.prod([Cnt(s, w) for s in u]) for w in range(-max(u), max(u) + 1) if w != 0)


def split_level(B):
    j = 1
    while len(set(b % 3 ** j for b in B)) == 1:
        j += 1
    return j


def sub_sets(U, n):
    """for a list U: dict e -> boolean array of the signings bad at e, for all e | n prime to 3"""
    return {e: rc.bad_bool(U, e) for e in rc.divisors(n) if e % 3}


def exc_set(bad, NpU):
    """Exc: the eta in N' for which no member of D(eta) (divisors > 1 prime to 3 at which eta is bad) divides all
    the others.  Returns boolean array."""
    es = sorted(e for e in bad if e > 1)
    code = np.zeros(len(NpU), dtype=np.int64)
    for k, e in enumerate(es):
        code |= bad[e].astype(np.int64) << k
    exc = np.zeros(len(NpU), dtype=bool)
    idx = np.flatnonzero(NpU)
    for c in np.unique(code[idx]):
        mem = [es[k] for k in range(len(es)) if (int(c) >> k) & 1]
        assert mem
        if not any(all(x % g == 0 for x in mem) for g in mem):
            exc[idx[code[idx] == c]] = True
    return exc


def classes5(X, q):
    """sizes of the classes modulo q, as dict residue -> list of positions"""
    d = {}
    for k, x in enumerate(X):
        d.setdefault(x % q, []).append(k)
    return d


def analyse(C, P, Pp, n, lev5=None, verbose=False):
    """Statements 1, 3, 4 asserted; returns a dict with the sets.  lev5 = i (the level of 5 at which B is one full
    group) for the checks of Statements 5 and 6, or None."""
    B = list(C) + list(P) + list(Pp)
    assert len(C) == 20 and len(P) == 2 and len(Pp) == 2
    j0 = split_level(B)
    q3 = 3 ** j0
    assert n % q3 == 0
    assert len(set(c % q3 for c in C)) == 1 and len(set(p % q3 for p in P)) == 1 and len(set(p % q3 for p in Pp)) == 1
    assert len({C[0] % q3, P[0] % q3, Pp[0] % q3}) == 3, 'not a 3-split (20,2,2) with these classes'
    N = 1 << 24
    F0 = np.zeros(N, bool); Np = np.zeros(N, bool); II = np.zeros(N, bool); III = np.zeros(N, bool); LOW = np.zeros(N, bool)
    badII = {}
    A15 = np.zeros(N, bool)
    for d in rc.divisors(n):
        idx = rc.bad_set(B, d)
        v = rc.vp(d, 3)
        if d == 1:
            F0[idx] = True
        elif v == 0:
            Np[idx] = True
            if d % 5:
                A15[idx] = True
        elif v < j0:
            LOW[idx] = True
        elif v == j0:
            II[idx] = True
            badII[d // q3] = idx
        else:
            III[idx] = True
    Np &= ~F0
    # Lemma T
    assert not (LOW & ~(F0 | Np)).any(), 'Lemma T fails'
    bad = F0 | Np | II | III | LOW
    sumC = rc.half_table(np.ones(20, dtype=np.int64))
    sum2 = np.array([-2, 0, 0, 2])
    IIi = np.flatnonzero(II & ~F0)
    sc = sumC[IIi & M20]; sp = sum2[(IIi >> 20) & 3]; spp = sum2[(IIi >> 22) & 3]
    isT = (sc == sp) & (sp == spp)
    T = IIi[isT]
    assert len(T) == 335920, ('|T|', len(T))
    Sp = IIi[~isT]
    # Statement 1: tau, sums
    assert (sp[~isT] == spp[~isT]).all(), 'sigma(P) != sigma(P\') on S\''
    assert (sc[~isT] != sp[~isT]).all()
    tauSp = sp[~isT]
    inNp = Np[Sp]
    S = Sp[~inNp]
    tauS = tauSp[~inNp]
    Wm = III & ~F0 & ~Np
    W = np.flatnonzero(Wm)
    cover = Np.copy(); cover[T] = True; cover[S] = True; cover[W] = True
    assert ((bad & ~F0) == cover).all(), 'cover fails'
    out = int((bad & ~F0).sum())
    res = dict(B=B, n=n, j0=j0, total=int(bad.sum()), out=out, T=len(T), S=len(S), W=len(W), Np=int(Np.sum()),
               overlap=len(T) + len(S) + len(W) + int(Np.sum()) - out)
    XW = len(np.unique(W & M20))
    res['XW'] = XW
    assert len(W) <= 4 * XW
    # A and A'
    eta = lambda s: (s & M20) | (((~(s >> 20)) & 3) << 20)
    etap = lambda s: (s & M20) | (((~(s >> 22)) & 3) << 20)
    SpMask = np.zeros(N, bool); SpMask[Sp] = True
    SMask = np.zeros(N, bool); SMask[S] = True
    sets = {}
    for name, U, mp, pair in (('A', list(C) + list(P), eta, P), ('Ap', list(C) + list(Pp), etap, Pp)):
        badU = sub_sets(U, n)
        F0U = badU[1]
        NpU = np.zeros(1 << 22, bool)
        for e in badU:
            if e > 1:
                NpU |= badU[e]
        NpU &= ~F0U
        # Statement 1: eta(S') in N'(A), bad at e whenever eps is bad at 3^j0 e
        assert NpU[mp(Sp)].all(), 'eta(S\') not in N\'(%s)' % name
        for e, idx in badII.items():
            sub = idx[SpMask[idx]]
            assert badU[e][mp(sub)].all(), 'eta not bad at e'
        # two-to-one on S', one-to-one where tau != 0
        vals, cnts = np.unique(mp(Sp), return_counts=True)
        assert cnts.max(initial=0) <= 2
        v2 = mp(Sp[tauSp != 0])
        assert len(np.unique(v2)) == len(v2), 'eta not one-to-one on tau != 0'
        # Statement 3
        ExcU = exc_set(badU, NpU)
        es = mp(S)
        vals, inv, cnts = np.unique(es, return_inverse=True, return_counts=True)
        assert cnts.max(initial=0) <= 2
        twice = vals[cnts == 2]
        pre2 = cnts[inv] == 2
        assert (tauS[pre2] == 0).all(), 'eta twice with tau != 0'
        assert (((twice >> 20) & 1) != ((twice >> 21) & 1)).all(), 'eta twice with equal signs on the pair'
        assert ExcU[twice].all(), 'eta twice not in Exc'
        excP = ExcU & (((np.arange(1 << 22) >> 20) & 1) != ((np.arange(1 << 22) >> 21) & 1))
        assert len(S) <= int(NpU.sum()) + int(excP.sum())
        sets[name] = dict(bad=badU, F0=F0U, Np=NpU, Exc=ExcU, U=U, map=mp, twice=len(twice), nvals=len(vals))
        res['N' + name] = int(NpU.sum()); res['Exc' + name] = int(ExcU.sum()); res['ExcP' + name] = int(excP.sum())
        res['twice' + name] = len(twice)
    # Statement 4: for every e, every signing outside F0 u N' bad at 3^j0 e: P = P' as multisets modulo e
    Sdivs = []
    for e, idx in badII.items():
        sub = idx[~F0[idx] & ~Np[idx]]
        if len(sub):
            assert sorted(p % e for p in P) == sorted(p % e for p in Pp), ('Statement 4 fails at e =', e)
            if SMask[sub].any():
                Sdivs.append(e)
    res['Sdivs'] = sorted(Sdivs)
    res['AB'] = int((A15 & ~F0).sum())
    res['_'] = dict(F0=F0, Np=Np, S=S, tauS=tauS, badII=badII, sets=sets, SMask=SMask, bad=bad, W=W)
    if lev5 is not None:
        check56(C, P, Pp, n, lev5, res)
    return res


def check5(U, n, i, badU=None, tag=''):
    """Statement 5 for a sub-multiset U of twenty-two elements of B (B one full group (6,6,4,4,4) at level i)."""
    if badU is None:
        badU = sub_sets(U, n)
    q = 5 ** i
    assert len(set(x % (q // 5) for x in U)) == 1
    u = sorted((len(v) for v in classes5(U, q).values()), reverse=True)
    assert len(u) == 5
    F0U = badU[1]
    NpU = np.zeros(1 << 22, bool); AU = np.zeros(1 << 22, bool)
    for e in badU:
        if e > 1:
            NpU |= badU[e]
            if e % 5:
                AU |= badU[e]
    NpU &= ~F0U; AU &= ~F0U
    out = dict(u=tuple(u), Np=int(NpU.sum()), A=int(AU.sum()))
    # (a)
    for e in badU:
        if e > 1 and e % q:
            assert not (badU[e] & NpU & ~AU).any(), '5 (a) fails at e = %d' % e
    assert out['A'] <= 514
    if all(x % 2 == 0 for x in u):
        # (b)
        Pure = badU[q] & ~F0U
        assert tuple(u) in ((6, 6, 4, 4, 2), (6, 4, 4, 4, 4))
        assert int(Pure.sum()) == (7200 if tuple(u) == (6, 6, 4, 4, 2) else 7692), ('Pure', int(Pure.sum()))
        assert (NpU == (Pure | AU)).all(), '5 (b): N\' != Pure u A'
        for e in badU:
            if e % q == 0:
                assert not (badU[e] & NpU & ~Pure).any(), '5 (b) last sentence fails at e = %d' % e
        out['Pure'] = int(Pure.sum()); out['PureSet'] = Pure
    else:
        li, lh = Li_Lh(u)
        out['NminusA'] = int((NpU & ~AU).sum()); out['LiLh'] = li + lh
        assert out['NminusA'] <= li + lh, ('5 (c) fails', out['NminusA'], li, lh)
        assert out['Np'] <= 514 + li + lh
    out['NpSet'] = NpU; out['ASet'] = AU
    return out


def placement(C, P, Pp, q):
    B = list(C) + list(P) + list(Pp)
    cl = classes5(B, q)
    sizes = sorted((len(v) for v in cl.values()), reverse=True)
    assert sizes == [6, 6, 4, 4, 4], sizes
    size = {r: len(v) for r, v in cl.items()}
    rp = sorted(p % q for p in P); rq = sorted(p % q for p in Pp)
    if rp[0] != rp[1] or rq[0] != rq[1]:
        return 'delta2' if rp == rq else 'delta1'
    a, b = rp[0], rq[0]
    if a == b:
        return 'alpha' if size[a] == 4 else 'beta'
    if size[a] == size[b]:
        return 'gamma'
    return "beta'"


def check56(C, P, Pp, n, i, res):
    q = 5 ** i
    B = list(C) + list(P) + list(Pp)
    assert len(set(b % (q // 5) for b in B)) == 1
    pl = placement(C, P, Pp, q)
    res['placement'] = pl
    X = res['_']
    S, tauS, badII = X['S'], X['tauS'], X['badII']
    SMask = X['SMask']
    # S_5
    S5 = np.zeros(1 << 24, bool)
    for e, idx in badII.items():
        if e % q == 0:
            S5[idx[SMask[idx]]] = True
    res['S5'] = int(S5.sum())
    st = {}
    for name in ('A', 'Ap'):
        s = X['sets'][name]
        o = check5(s['U'], n, i, badU=s['bad'])
        st[name] = o
        mp = s['map']
        es = mp(S)
        res['u' + name] = o['u']
        if pl in ("beta'", 'gamma', 'delta1'):
            assert o['ASet'][es].all(), '6 (i): eta(S) not in A(A)'
        if pl in ('alpha', 'beta'):
            Pure = o['PureSet']
            S1 = Pure[es]
            assert not (S5[S] & ~S1).any(), 'S_5 not in S_1'
            res['S1' + name] = int(S1.sum())
            assert (tauS[S1] != 0).all(), 'S_1 with tau = 0'
            assert s['twice'] == 0, 'eta not one-to-one'
            assert len(S) <= o['Np']
            if pl == 'alpha':
                assert o['u'] == (6, 6, 4, 4, 2)
                assert res['S1' + name] <= 7200
                # pattern Q5: sign -u on all of P u P', sum 2u on each class inside C
                e1 = S[S1]
                pp = (e1 >> 20) & 15
                assert np.isin(pp, [0, 15]).all()
                clC = classes5(C, q)
                for r, pos in clC.items():
                    sg = sum(((e1 >> k) & 1) * 2 - 1 for k in pos)
                    assert (sg == np.where(pp == 0, 2, -2)).all(), 'pattern Q5 fails'
                assert len(S) <= 7714
            else:
                assert o['u'] == (6, 4, 4, 4, 4)
                assert res['S1' + name] <= 3852
                assert len(S) <= 3852 + o['A'] and len(S) <= 4366
        if pl == 'delta2':
            assert o['u'] in ((5, 5, 4, 4, 4), (6, 5, 4, 4, 3), (6, 6, 4, 3, 3)), o['u']
            assert len(S) <= 2 * o['Np'] <= 2 * (514 + o['LiLh'])
            res['NminusA' + name] = o['NminusA']
    if pl in ("beta'", 'gamma', 'delta1'):
        assert res['S5'] == 0, '6 (i): S_5 not empty'
        assert len(S) <= 1028
        if pl != 'delta1':
            assert len(S) <= 514, ('6 (i) 514 fails', len(S))
    res['AA'] = st['A']['A']; res['AAp'] = st['Ap']['A']
    return res


def line(res):
    keys = ['placement', 'total', 'out', 'T', 'S', 'W', 'Np', 'overlap', 'XW', 'NA', 'ExcA', 'ExcPA', 'twiceA', 'NAp', 'ExcAp',
            'twiceAp', 'S5', 'S1A', 'S1Ap', 'uA', 'AA', 'AAp', 'NminusAA', 'NminusAAp', 'Sdivs']
    return ' '.join('%s=%s' % (k, res[k]) for k in keys if k in res)
