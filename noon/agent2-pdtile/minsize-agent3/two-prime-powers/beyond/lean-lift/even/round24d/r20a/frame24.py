"""R20a: the pieces of the frame for a multiset of twenty-four elements with first split (20,2,2), with the clauses of
the text ASSERTED (each assertion names its statement).  Exact: every bad set is computed by rlib (integer forms).
usage: frame24.py FILE [seconds]     FILE has lines  'label | n | b1 b2 ... b24'
"""
import sys, time
import numpy as np
import rlib
from rlib import v, divisors, classes

M20 = (1 << 20) - 1


def boolset(N, idx):
    a = np.zeros(N, dtype=bool)
    a[idx] = True
    return a


def level5(B, n):
    """(i, sizes sorted, class of each element): i is the first level at which B meets more than one class modulo 5^i
    (B lies in one class modulo 5^(i-1)); None if 5 does not divide n or B never parts"""
    i = 1
    while n % 5 ** i == 0:
        cl = sorted(set(x % 5 ** i for x in B))
        if len(cl) > 1:
            lab = [cl.index(x % 5 ** i) for x in B]
            return i, sorted((lab.count(t) for t in range(len(cl))), reverse=True), lab
        i += 1
    return None


def first_live7(B, n):
    """(l, sizes) for the first level l of 7 that has a full group; sizes of the classes modulo 7^l if B is one group"""
    l = 1
    while n % 7 ** l == 0:
        groups = {}
        for x in B:
            groups.setdefault(x % 7 ** (l - 1), set()).add(x % 7 ** l)
        if any(len(s) == 7 for s in groups.values()):
            return l, (classes(B, 7 ** l) if len(groups) == 1 else None)
        l += 1
    return None, None


def form_level(K8, K6, K6b, n):
    out = []
    l = 1
    while n % 7 ** l == 0:
        ok = True
        for U in (K8 + K6, K8 + K6b):
            groups = {}
            for x in U:
                groups.setdefault(x % 7 ** (l - 1), {}).setdefault(x % 7 ** l, 0)
                groups[x % 7 ** (l - 1)][x % 7 ** l] += 1
            for g in groups.values():
                if len(g) != 7 or len(set(g.values())) != 1:
                    ok = False
        if ok:
            out.append(l)
        l += 1
    return out


def analyse(label, B, n, log):
    t0 = time.time()
    B, j0 = rlib.order_row(B, n)
    C, P, Pb = B[:20], B[20:22], B[22:]
    A, Ab = C + P, C + Pb
    ds = divisors(n)
    N = 1 << 24
    sets = rlib.bad_sets(B, n)
    F0 = boolset(N, sets[1])
    assert len(sets[1]) == 2704156
    bad = F0.copy(); Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool)
    for d in ds:
        idx = sets[d]
        if len(idx) == 0:
            continue
        bad[idx] = True
        j = v(3, d)
        if j == 0:
            if d > 1:
                Np[idx] = True
        elif j == j0:
            II[idx] = True
        elif j > j0:
            III[idx] = True
        else:
            # Lemma T, first case: bad at 3^j e with j < j0 gives bad at e
            e = d // 3 ** j
            assert np.isin(idx, sets[e], assume_unique=True).all(), 'Lemma T (j < j0)'
    Np &= ~F0
    out_idx = np.flatnonzero(bad & ~F0)
    total_out = len(out_idx)
    sC = rlib.sigma_bits(out_idx, range(20)); sP = rlib.sigma_bits(out_idx, (20, 21)); sQ = rlib.sigma_bits(out_idx, (22, 23))
    eq = (sC == sP) & (sP == sQ)
    inII = II[out_idx]; inIII = III[out_idx]; inNp = Np[out_idx]
    Tm = inII & eq; Spm = inII & ~eq; Sm = Spm & ~inNp; Wm = inIII & ~inNp
    # Proposition 1: the cover, |T|, the sums on S'
    assert (Tm | Sm | Wm | inNp).all(), 'Proposition 1: cover'
    assert int(Tm.sum()) == 335920, 'Proposition 1: |T|'
    assert (np.abs(sC[Tm]) == 2).all()
    assert (sP[Spm] == sQ[Spm]).all() and (sP[Spm] != sC[Spm]).all(), 'Proposition 1: sums on S\''
    nT, nSp, nS, nW, nNp = int(Tm.sum()), int(Spm.sum()), int(Sm.sum()), int(Wm.sum()), int(inNp.sum())
    disjoint = (nT + nS + nW + nNp == total_out)
    # the signings of A and A' at the divisors prime to 3
    es = [d for d in ds if d % 3]
    NA = 1 << 22
    setsA = rlib.bad_sets(A, n, es); setsAb = rlib.bad_sets(Ab, n, es)
    bA = {e: boolset(NA, setsA[e]) for e in es}; bAb = {e: boolset(NA, setsAb[e]) for e in es}
    Sp_idx = out_idx[Spm]; S_idx = out_idx[Sm]
    eta = lambda s: (s & M20) | (((~(s >> 20)) & 3) << 20)
    etab = lambda s: (s & M20) | (((~(s >> 22)) & 3) << 20)
    # for each e: which signings of S' (of S) are bad at 3^j0 e
    SpE = {}; SE = {}
    for e in es:
        d = 3 ** j0 * e
        if d in sets and len(sets[d]):
            bd = boolset(N, sets[d])
            SpE[e] = bd[Sp_idx]; SE[e] = bd[S_idx]
            sub = Sp_idx[SpE[e]]
            assert bA[e][eta(sub)].all() and bAb[e][etab(sub)].all(), 'Proposition 1: eta, eta\' bad at e'
            del bd
        else:
            SpE[e] = np.zeros(len(Sp_idx), dtype=bool); SE[e] = np.zeros(len(S_idx), dtype=bool)
    assert np.logical_or.reduce([SE[e] for e in es]).all() if len(S_idx) else True
    # N'(A), D(eta), M(eta), Exc(A)
    def nprime(sA, bb):
        u = np.zeros(NA, dtype=bool)
        for e in es:
            if e > 1:
                u |= bb[e]
        u &= ~bb[1]
        idx = np.flatnonzero(u)
        Dm = np.zeros((len(idx), len(es)), dtype=bool)
        for k, e in enumerate(es):
            if e > 1:
                Dm[:, k] = bb[e][idx]
        minimal = Dm.copy()
        for k, e in enumerate(es):
            for k2, e2 in enumerate(es):
                if e2 > 1 and e2 != e and e % e2 == 0:
                    minimal[:, k] &= ~Dm[:, k2]
        nmin = minimal.sum(axis=1)
        return idx, Dm, minimal, nmin
    idxA, DA, MA, nminA = nprime(setsA, bA)
    idxAb, DAb, MAb, nminAb = nprime(setsAb, bAb)
    assert (nminA >= 1).all() and (nminAb >= 1).all()
    excA = idxA[nminA >= 2]; excAb = idxAb[nminAb >= 2]
    opp = lambda x: ((x >> 20) & 1) != ((x >> 21) & 1)
    excPA = excA[opp(excA)]; excPAb = excAb[opp(excAb)]
    NpA_bool = boolset(NA, idxA); NpAb_bool = boolset(NA, idxAb)
    assert NpA_bool[eta(Sp_idx)].all() and NpAb_bool[etab(Sp_idx)].all(), 'Proposition 1: eta in N\'(A)'
    # Lemma I24 (a)
    def i24(S_idx, etaf, idxX, Dm, exc):
        h = etaf(S_idx)
        u, inv, cnt = np.unique(h, return_inverse=True, return_counts=True)
        assert cnt.max(initial=0) <= 2, 'Lemma I24 (a): at most two-to-one'
        two = np.flatnonzero(cnt == 2)
        tau = rlib.sigma_bits(S_idx, (20, 21))
        for t in two:
            members = np.flatnonzero(inv == t)
            assert (tau[members] == 0).all(), 'Lemma I24 (a): tau = 0'
            assert np.isin(u[t], exc), 'Lemma I24 (a): eta in Exc'
            # the strong form: eta is bad at no common divisor of e_1, e_2
            pos = int(np.searchsorted(idxX, u[t])); assert idxX[pos] == u[t]
            E1 = [e for e in es if SE[e][members[0]]]; E2 = [e for e in es if SE[e][members[1]]]
            for e1 in E1:
                for e2 in E2:
                    for k, g in enumerate(es):
                        if g > 1 and e1 % g == 0 and e2 % g == 0:
                            assert not Dm[pos, k], 'Lemma I24 (a): common divisor'
        return len(u), len(two)
    nvalA, ntwoA = i24(S_idx, eta, idxA, DA, excA)
    nvalAb, ntwoAb = i24(S_idx, etab, idxAb, DAb, excAb)
    assert nS <= len(idxA) + len(excPA) and nS <= len(idxAb) + len(excPAb), 'Lemma I24 (a): |S| <= |N\'(A)| + |Exc^P(A)|'
    # Lemma Q (S7): same residues modulo e
    tauS = rlib.sigma_bits(S_idx, (20, 21))
    for e in es:
        m_ = SE[e]
        if not m_.any():
            continue
        assert sorted(x % e for x in P) == sorted(x % e for x in Pb), 'Lemma Q: same residues modulo e'
        z = m_ & (tauS == 0)
        if z.any():
            assert P[0] % e != P[1] % e, 'Lemma Q: tau = 0, p1, p2 not congruent'
            sub = S_idx[z]
            same = ((sub >> 20) & 1) == ((sub >> 22) & 1)      # p1 and q carry one sign
            if same.any():
                assert P[0] % e == Pb[0] % e and P[1] % e == Pb[1] % e, 'Lemma Q: tau = 0, equal signs congruent'
            if (~same).any():
                assert P[0] % e == Pb[1] % e and P[1] % e == Pb[0] % e, 'Lemma Q: tau = 0, equal signs congruent'
    # Lemma W: the pairs, X_W, Z(C)
    W_idx = out_idx[Wm]
    assert (sP[Wm] == 0).all() and (sQ[Wm] == 0).all(), 'Lemma W: opposite signs'
    X = np.unique(W_idx & M20)
    assert nW <= 4 * len(X), 'Lemma W: |W| <= 4 X_W'
    setsC = rlib.bad_sets(C, n)
    NC = 1 << 20
    Z = np.zeros(NC, dtype=bool)
    UC = {}
    for e in es:
        U = np.zeros(NC, dtype=bool)
        for g in es:
            if e % g == 0:
                U[setsC[g]] = True
        UC[e] = U
        j = 1
        while 3 ** j * e in setsC:
            Z |= boolset(NC, setsC[3 ** j * e]) & ~U
            j += 1
    assert Z[X].all(), 'Lemma W: X in Z(C)'
    # Lemma W+, 'More exactly': for every eps in W and every d = 3^j e (j > j0) at which it is bad
    nWd = 0
    for d in ds:
        j = v(3, d)
        if j > j0 and len(sets[d]):
            sub = W_idx[np.isin(W_idx, sets[d], assume_unique=True)]
            if len(sub):
                nWd += 1
                assert (P[0] - P[1]) % d == 0 and (Pb[0] - Pb[1]) % d == 0, 'Lemma W+: the pairs congruent modulo d'
                cs = np.unique(sub & M20)
                assert np.isin(cs, setsC[d], assume_unique=True).all(), 'Lemma W+: c bad at d'
                assert not UC[d // 3 ** j][cs].any(), 'Lemma W+: c bad at no divisor of e'
    nZ = int(Z.sum()); XW = len(X)
    j1, clC = rlib.split3(C, n)
    splitC = [len(c) for c in clC] if clC else [20]
    assert nZ <= 32872, 'Z20 Theorem 7'
    if splitC == [16, 2, 2]:
        assert nZ <= 32328, 'Lemma Y20: 32328'
    # the structure at 5
    res = dict(label=label, n=n, j0=j0, total_out=total_out, T=nT, Sp=nSp, S=nS, W=nW, Np=nNp, XW=XW, Z=nZ, splitC=splitC,
               NpA=len(idxA), NpAb=len(idxAb), excA=len(excA), excAb=len(excAb), excPA=len(excPA), excPAb=len(excPAb),
               twoA=ntwoA, twoAb=ntwoAb, disjoint=disjoint, j1=j1, nWd=nWd, final=2)
    # a pair of equal elements: no signing of S has tau = 0 (Lemma Q)
    if P[0] == P[1] or Pb[0] == Pb[1]:
        assert (tauS != 0).all(), 'Lemma Q: equal elements, tau not 0'
    res['tau0'] = int((tauS == 0).sum())
    L5 = level5(B, n)
    case = None
    aA = np.zeros(NA, dtype=bool); aAb = np.zeros(NA, dtype=bool)
    for e in es:
        if e > 1 and e % 5:
            aA |= bA[e]; aAb |= bAb[e]
    aA &= ~bA[1]; aAb &= ~bAb[1]
    res['AA'] = int(aA.sum()); res['AAb'] = int(aAb.sum())
    res['LA'] = int((~aA[idxA]).sum()); res['LAb'] = int((~aAb[idxAb]).sum())     # the signings of N' outside A(.)
    assert res['AA'] <= 514 and res['AAb'] <= 514, 'N22 (a)'
    if L5 is None:
        # no level of 5 at which B parts: S_5 is empty, and Lemma SP (0) speaks of all of S
        hr = eta(S_idx); hrb = etab(S_idx)
        assert len(np.unique(hr)) == len(hr) and len(np.unique(hrb)) == len(hrb), 'Lemma SP (0): eta one-to-one (no 5)'
        assert aA[hr].all() and aAb[hrb].all(), 'Lemma SP (0): eta(S) in A(A) (no 5)'
    if L5 is not None:
        i, sizes, lab = L5
        res['list5'] = sizes; res['i'] = i
        q5 = 5 ** i
        inS5 = np.zeros(len(S_idx), dtype=bool)
        for e in es:
            if e % q5 == 0:
                inS5 |= SE[e]
        res['S5'] = int(inS5.sum())
        rest = S_idx[~inS5]
        # Lemma SP (0): S outside S_5
        hr = eta(rest); hrb = etab(rest)
        assert len(np.unique(hr)) == len(hr) and len(np.unique(hrb)) == len(hrb), 'Lemma SP (0): eta one-to-one outside S_5'
        assert aA[hr].all() and aAb[hrb].all(), 'Lemma SP (0): eta(S minus S_5) in A(A)'
        same5 = sorted(x % q5 for x in P) == sorted(x % q5 for x in Pb)
        if not same5:
            assert res['S5'] == 0, 'Lemma SP (i): S_5 empty'
            assert nS <= min(res['AA'], res['AAb']), 'Lemma SP (i): |S| <= |A(A)|'
        lp = lab[20:22]; lq = lab[22:]
        # Lemma V22: A or A' in one group of 5 with two classes of odd size
        V22 = {(5, 5, 4, 4, 4): 610, (6, 5, 4, 4, 3): 60, (6, 6, 4, 3, 3): 72}
        for nm, labs, LX, NX in (('A', lab[:22], res['LA'], len(idxA)), ('Ab', lab[:20] + lab[22:], res['LAb'], len(idxAb))):
            szX = tuple(sorted((labs.count(t) for t in range(max(lab) + 1)), reverse=True))
            if szX in V22:
                assert LX <= V22[szX] and NX <= 1124, ('Lemma V22', szX, LX, NX)
                EX = len(excA) if nm == 'A' else len(excAb)
                assert EX <= V22[szX] and NX + EX <= 514 + 2 * V22[szX], ('Lemma V22 (e): Exc', szX, EX, NX)
                assert nS <= NX + EX, 'Lemma SP (ii) (delta): |S| <= |N\'| + |Exc|'
                res['V22' + nm] = (szX, LX, EX)
        SIX = [(6, 4, 4, 4, 4), (6, 6, 4, 4, 2), (8, 4, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (8, 8, 2, 2, 2)]
        etasum = sC[Sm] - sP[Sm]
        for nm, labs, AX, idxX, Dm, excX in (('A', lab[:22], A, idxA, DA, excA), ('Ab', lab[:20] + lab[22:], Ab, idxAb, DAb, excAb)):
            szX = tuple(sorted((labs.count(t) for t in range(max(lab) + 1)), reverse=True))
            if szX in SIX:
                sg = rlib.sigma_bits(idxX, range(22))
                f14 = np.abs(sg) == 14
                if f14.any():
                    lA, sz7 = first_live7(AX, n)
                    assert lA is not None, 'Lemma S14: a live level of 7'
                    for k, e in enumerate(es):
                        if e > 1 and e % 7 ** lA:
                            assert not Dm[f14, k].any(), 'Lemma S14: sum 14 only at multiples of 7^l'
                    res['S14' + nm] = (szX, int(f14.sum()))
                    if sorted(x % 7 ** lA for x in P) != sorted(x % 7 ** lA for x in Pb):
                        assert not (np.abs(etasum) == 14).any(), 'Lemma S14: no value of eta of sum 14'
                        res['S14row' + nm] = True
                        if sz7 == [4, 4, 4, 4, 2, 2, 2]:
                            assert nS <= len(idxX) + len(excX) - 512, 'Lemma S14: the 512'
                            res['S14-512' + nm] = True
        cnt = [lab.count(t) for t in range(max(lab) + 1)]
        res['same5'] = same5
        if sizes == [6, 6, 4, 4, 4]:
            assert nNp <= 30928, 'N24 (b)'
            if lp[0] != lp[1] or lq[0] != lq[1]:
                case = 'delta=' if same5 else 'delta'
            elif lp[0] == lq[0]:
                case = 'alpha' if cnt[lp[0]] == 4 else 'beta'
            elif cnt[lp[0]] != cnt[lq[0]]:
                case = "beta'"
            else:
                case = 'gamma'
            res['case'] = case
            # referee r20aa's offer (a): eta and eta' one-to-one on S in every case but (delta=)
            if case != 'delta=':
                assert ntwoA == 0 and ntwoAb == 0, 'Lemma SP (iii): one-to-one outside (delta=)'
            # referee r20ab's offer (b): by the modulus
            if n % 11: assert total_out <= 501944, 'by the modulus: 11'
            if n % 243: assert total_out <= 501826, 'by the modulus: 3^5'
            if n % 25: assert total_out <= 501674, 'by the modulus: 25'
            if n % 7: assert total_out <= 499906, 'by the modulus: 7'
            if case == 'alpha':
                assert nS <= 7714 and nZ <= 31850, 'case alpha: U22 4 (1), Z20 Theorem 6'
                assert ntwoA == 0 and ntwoAb == 0, 'U22 6 (c)'
                assert total_out <= 501954, 'Theorem R24 (alpha)'
                l7, sizes7 = first_live7(B, n)
                res['l7'] = l7; res['sizes7'] = sizes7
                if l7 is not None:
                    # the signings of A with sum +-14: every divisor of D(eta) is a multiple of 7^(l_A)
                    for (AX, idxX, Dm) in ((A, idxA, DA), (Ab, idxAb, DAb)):
                        lA, _ = first_live7(AX, n)
                        sg = rlib.sigma_bits(idxX, range(22))
                        f14 = np.abs(sg) == 14
                        if f14.any():
                            assert lA is not None
                            for k, e in enumerate(es):
                                if e > 1 and e % 7 ** lA:
                                    assert not Dm[f14, k].any(), 'Lemma S14: sum 14 only at multiples of 7^l'
                        res.setdefault('n14', []).append(int(f14.sum()))
                if XW > 31848:
                    assert splitC == [8, 6, 6], 'Z20 Theorem 6 (c)'
                    K8, K6, K6b = [[C[t] for t in c] for c in clC]
                    fl = form_level(K8, K6, K6b, n)
                    assert len(fl) == 1, 'Z20 Proposition 5+: FORM(l) for one l'
                    l = fl[0]
                    assert (P[0] - P[1]) % 7 ** l == 0 and (Pb[0] - Pb[1]) % 7 ** l == 0, 'Lemma P7'
                    assert (P[0] - P[1]) % (3 ** j1 * 7 ** l) == 0 and (Pb[0] - Pb[1]) % (3 ** j1 * 7 ** l) == 0, 'Lemma P7 (c): modulo 3^(j_1) 7^l'
                    g7 = {}
                    for x in C: g7.setdefault(x % 7 ** (l - 1), set()).add(x % 7 ** l)
                    assert any(len(t) == 7 for t in g7.values()), 'Lemma P7 (c): level l live for C'
                    res['unequal'] = (P[0] != P[1], Pb[0] != Pb[1])
                    if sizes7 in ([6, 4, 4, 4, 2, 2, 2], [6, 6, 4, 2, 2, 2, 2], [8, 4, 4, 2, 2, 2, 2]):
                        assert total_out <= 501834, 'Lemma X7 (b)'
                    if sizes7 == [6, 4, 4, 4, 2, 2, 2] and P[0] == P[1] and Pb[0] == Pb[1] and P[0] % 7 ** l == Pb[0] % 7 ** l and sum(1 for x in B if x % 7 ** l == P[0] % 7 ** l) == 6:
                        assert nS <= 7458, 'Lemma X7 (b+): 7458'
                        res['b+'] = nS
                    assert total_out <= 501922, 'Lemma X7: the trade'
                    res['trade'] = True
                    if sizes7 == [4, 4, 4, 4, 4, 2, 2]:
                        assert l == l7 and P[0] % 7 ** l != Pb[0] % 7 ** l, 'Lemma X7: l = l_B, two classes'
                        assert classes(C, 7 ** l) == [4, 4, 4, 2, 2, 2, 2], 'Lemma X7: C is (4,4,4,2,2,2,2)'
                        for e in es:
                            if e % 7 ** l == 0:
                                assert not SE[e].any(), 'Lemma X7: no signing of S at a multiple of 7^l'
                        assert nS <= 7202 and total_out <= 501450, 'Lemma X7: 7202, 501450'
                if total_out == 501954:
                    assert nS == 7714 and XW == 31848 and nNp == 30928 and nW == 4 * XW and disjoint, 'Remark R24\'\': the pieces'
                    assert sizes7 == [4, 4, 4, 4, 4, 2, 2] and any(classes(B, 11 ** a) == [4] + [2] * 10 for a in range(1, v(11, n) + 1)), 'N24 (d)'
                    l = l7
                    r = set(x % 7 ** l for x in P + Pb)
                    assert len(r) == 1 and sum(1 for x in B if x % 7 ** l in r) == 4, 'Remark R24\'\': P u P\' a class of four modulo 7^l'
                    assert n % 467775 == 0, 'Remark R24\'\' (5): the modulus'
                    a11 = [a_ for a_ in range(1, v(11, n) + 1) if classes(B, 11 ** a_) == [4] + [2] * 10][0]
                    r11 = set(x % 11 ** a11 for x in P + Pb)
                    assert len(r11) == 1 and sum(1 for x in B if x % 11 ** a11 in r11) == 4, 'Remark R24\'\' (3): the class of four modulo 11^a'
                    assert (P[0] - P[1]) % 243 == 0 and (Pb[0] - Pb[1]) % 243 == 0, 'Remark R24\'\' (6): the pairs modulo 3^5'
                    assert splitC == [8, 6, 6] and nZ == 31848, 'Remark R24\'\' (4)'
                    six = [t for t in range(max(lab) + 1) if cnt[t] == 6]
                    kk = None
                    for k_ in range(i + 1, v(5, n) + 1):
                        if all(len(set(B[u] % 5 ** k_ for u in range(24) if lab[u] == t)) == 5 for t in six):
                            kk = k_; break
                    assert kk is not None, 'Remark R24\'\' (4): the level k of Proposition 4'
                    assert (P[0] - P[1]) % 5 ** kk == 0 and (Pb[0] - Pb[1]) % 5 ** kk == 0, 'Remark R24\'\' (7): the pairs modulo 5^k'
                    res['equality'] = True
            elif case == 'beta':
                assert res['S5'] <= 3852 and nS <= 4366, 'Lemma SP (beta)'
                s5 = S_idx[inS5]
                assert (rlib.sigma_bits(s5, (20, 21)) != 0).all(), 'Lemma SP (beta): tau not 0 on S_5'
                assert bA[q5][eta(s5)].all() and bAb[q5][etab(s5)].all(), 'Lemma SP (beta): eta(S_5) in Pure_i'
                assert total_out <= 500526, 'Theorem R24 (beta)'
                assert total_out <= 335920 + 4 * nZ + 4366 + 30928
            elif case in ("beta'", 'gamma', 'delta'):
                assert res['S5'] == 0 and nS <= 514 and total_out <= 498850, 'Theorem R24 (beta\', gamma, delta)'
            else:
                assert nS <= 1734 and total_out <= 500070, 'Theorem R24 (delta=): 1734, 500070'
            assert total_out <= 501954, 'Theorem R24'
    res['time'] = round(time.time() - t0, 1)
    log.write(repr(res) + '\n'); log.flush()
    return res


if __name__ == '__main__':
    fn = sys.argv[1]; limit = float(sys.argv[2]) if len(sys.argv) > 2 else 780.0
    t0 = time.time(); k = 0
    with open(fn) as f, open(fn + '.out', 'a') as log:
        done = 0
        try:
            with open(fn + '.done') as g:
                done = int(g.read().strip() or 0)
        except FileNotFoundError:
            pass
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            k += 1
            if k <= done:
                continue
            if time.time() - t0 > limit:
                print('time limit reached before multiset %d' % k); break
            label, n, bs = [x.strip() for x in line.split('|')]
            res = analyse(label, [int(x) for x in bs.split()], int(n), log)
            with open(fn + '.done', 'w') as g:
                g.write(str(k))
            print(res, flush=True)
    print('RESULT: %d lines of %s read to the end or to the limit; every assertion held on those analysed' % (k, fn))
