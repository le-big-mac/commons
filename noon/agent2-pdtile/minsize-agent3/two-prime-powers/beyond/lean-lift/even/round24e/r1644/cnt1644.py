"""Role R1644: an EXACT count of a multiset of twenty-four single elements with first split (16,4,4), with its pieces
and with the ASSERTIONS of the text's statements (the cover; Lemma III16; Lemma W; Lemmas H, K, F, S; the theorem).
Criterion: the integer forms of exactn.forms_at (the coordinator's reader's counter: a signing is bad at d exactly if
all forms vanish); the two halves of the elements are met in the middle and matched on the WHOLE vectors of the
values of the forms (numpy.unique over rows: no hash, no prime).
Signings are numbers; bit k set = sign minus on element k; the elements are ordered C (16), Y (4), Z (4).
import and call analyse(n, C, Y, Z, name), or run with a file of cases (see run1644.py)."""
import sys, time
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
import arith1644 as ar

def signs(m):
    idx = np.arange(1 << m)
    return (1 - 2 * ((idx[:, None] >> np.arange(m)) & 1)).astype(np.int32)

def bad_index(Bl, d):
    """sorted numbers of the signings of the list Bl that are bad at d"""
    m = len(Bl); h = m // 2
    F = np.array(exactn.forms_at(Bl, d), dtype=np.int32)
    assert F.size > 0
    F = np.unique(F, axis=0)
    L = signs(h) @ F[:, :h].T; R = -(signs(m - h) @ F[:, h:].T)
    _, inv = np.unique(np.concatenate([L, R]), axis=0, return_inverse=True)
    inv = inv.ravel(); idL = inv[:len(L)]; idR = inv[len(L):]
    order = np.argsort(idL, kind='stable'); sL = idL[order]
    lo = np.searchsorted(sL, idR, 'left'); hi = np.searchsorted(sL, idR, 'right'); cnt = hi - lo
    tot = int(cnt.sum())
    rr = np.repeat(np.arange(len(R), dtype=np.int64), cnt)
    offs = np.arange(tot, dtype=np.int64) - np.repeat(np.cumsum(cnt) - cnt, cnt)
    ll = order[np.repeat(lo, cnt) + offs]
    return np.sort((rr << h) | ll)

def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
def vp(d, p):
    k = 0
    while d % p == 0: d //= p; k += 1
    return k
def classes(Bl, q):
    cl = {}
    for i, b in enumerate(Bl): cl.setdefault(b % q, []).append(i)
    return cl

POP = np.array([bin(i).count('1') for i in range(1 << 16)], dtype=np.int8)

def sub_masks(Bl, n, i5):
    """for a multiset of m elements: masks over its signings: F0, N (bad at some e prime to 3), E (some e > 1 prime to 15),
    P5 (some power of 5 above 1), Pure (5^i5), and the dict e -> index array"""
    m = len(Bl); M = 1 << m
    out = {k: np.zeros(M, dtype=bool) for k in ('F0', 'N', 'E', 'P5', 'Pure')}
    for e in exactn.divisors(n):
        if e % 3 == 0: continue
        ix = bad_index(Bl, e)
        out['N'][ix] = True
        if e == 1: out['F0'][ix] = True
        if e > 1 and e % 5: out['E'][ix] = True
        if e > 1 and 5 ** vp(e, 5) == e:
            out['P5'][ix] = True
            if i5 and e == 5 ** i5: out['Pure'][ix] = True
    return out

def analyse(n, C, Y, Z, name='', verbose=True):
    t0 = time.time()
    assert len(C) == 16 and len(Y) == 4 and len(Z) == 4 and n % 2 == 1
    B = list(C) + list(Y) + list(Z)
    # the 3-split
    j0 = 1
    while len(classes(B, 3 ** j0)) == 1: j0 += 1
    cl = classes(B, 3 ** j0)
    assert sorted(map(sorted, cl.values())) == sorted([list(range(16)), list(range(16, 20)), list(range(20, 24))]), 'first split is not (16,4,4) with C, Y, Z as given'
    # the level of 5
    heavy = False; s = None; i5 = 0
    if n % 5 == 0:
        i5 = 1
        while len(classes(B, 5 ** i5)) == 1 and n % 5 ** (i5 + 1) == 0: i5 += 1
        c5 = classes(B, 5 ** i5)
        keys = sorted(c5, key=lambda r: (-len(c5[r]), r))
        sizes = tuple(len(c5[r]) for r in keys)
        if len(sizes) == 5 and all(x % 2 == 0 for x in sizes):
            heavy = True; s = sizes
            y = tuple(sum(1 for k in c5[r] if 16 <= k < 20) for r in keys); z = tuple(sum(1 for k in c5[r] if k >= 20) for r in keys)
    M = 1 << 24
    F0 = np.zeros(M, dtype=bool); N = np.zeros(M, dtype=bool); II = np.zeros(M, dtype=bool); III = np.zeros(M, dtype=bool); LOW = np.zeros(M, dtype=bool)
    P5B = np.zeros(M, dtype=bool); S5 = np.zeros(M, dtype=bool)
    AB = np.zeros(M, dtype=bool)
    firstII = {}
    seenII = np.zeros(M, dtype=bool)
    for d in exactn.divisors(n):
        ix = bad_index(B, d); v = v3(d)
        if d == 1: F0[ix] = True
        if v == 0: N[ix] = True
        if v == 0 and d > 1 and d % 5: AB[ix] = True
        elif v < j0: LOW[ix] = True
        elif v == j0:
            new = ix[~seenII[ix]]; firstII[d] = len(new); seenII[ix] = True
            II[ix] = True
            if heavy and d == 3 ** j0 * 5 ** i5: S5[ix] = True
        else: III[ix] = True
        if heavy and d == 5 ** i5: P5B[ix] = True
    del seenII
    assert not (LOW & ~N).any(), 'Lemma T, first clause'
    idx = np.arange(M, dtype=np.int32)
    sc = 16 - 2 * POP[idx & 0xFFFF]; sy = 4 - 2 * POP[(idx >> 16) & 0xF]; sz = 4 - 2 * POP[idx >> 20]
    eq = (sc == sy) & (sy == sz)
    E = eq & (sc != 0)
    assert not (E & ~II).any()
    Np = N & ~F0
    Sp = II & ~F0 & ~eq
    assert not (II & ~F0 & eq & ~E).any()
    S = Sp & ~Np
    IIIF = III & ~F0
    IIIo = IIIF & ~Np
    bad = (F0 | N | II | III)
    total = int(bad.sum()); out0 = int((bad & ~F0).sum())
    union = int((E | S | IIIo | Np).sum())
    assert union == out0, 'the cover'
    res = dict(name=name, n=n, total=total, outside=out0, E=int(E.sum()), Sp=int(Sp.sum()), S=int(S.sum()), IIIF=int(IIIF.sum()), IIIo=int(IIIo.sum()), Np=int(Np.sum()))
    assert res['E'] == 382096
    disjoint = (res['E'] + res['S'] + res['IIIo'] + res['Np'] == out0)
    # the class of sixteen alone: Z(C)
    Cl = list(C); MC = 1 << 16
    setsC = {d: bad_index(Cl, d) for d in exactn.divisors(n)}
    ZC = np.zeros(MC, dtype=bool)
    for d in setsC:
        if v3(d) == 0: continue
        e = d // 3 ** v3(d)
        m_ = np.zeros(MC, dtype=bool); m_[setsC[d]] = True
        for g in exactn.divisors(e): m_[setsC[g]] = False
        ZC |= m_
    res['ZC'] = int(ZC.sum())
    assert res['ZC'] <= 2226, 'R16a: |Z(C)| <= 2226'
    ix3 = np.flatnonzero(IIIo)
    assert ZC[ix3 & 0xFFFF].all() and (sy[ix3] == 0).all() and (sz[ix3] == 0).all(), 'Lemma III16'
    assert res['IIIo'] <= 36 * res['ZC']
    # A = C u Y, A' = C u Z
    mA = sub_masks(Cl + list(Y), n, i5 if heavy else 0); mA2 = sub_masks(Cl + list(Z), n, i5 if heavy else 0)
    ixS = np.flatnonzero(Sp)
    eta = (ixS & 0xFFFFF) ^ 0xF0000
    eta2 = (ixS & 0xFFFF) | ((((ixS >> 20) & 0xF) ^ 0xF) << 16)
    assert (sy[ixS] == sz[ixS]).all() and (sc[ixS] != sy[ixS]).all(), 'Lemma W (1): sums'
    assert (mA['N'][eta] & ~mA['F0'][eta]).all() and (mA2['N'][eta2] & ~mA2['F0'][eta2]).all(), 'Lemma W (1): eta in N\'(A)'
    NpA = mA['N'] & ~mA['F0']; NpA2 = mA2['N'] & ~mA2['F0']
    res['NpA'] = int(NpA.sum()); res['NpA2'] = int(NpA2.sum()); res['EA'] = int((mA['E'] & ~mA['F0']).sum()); res['EA2'] = int((mA2['E'] & ~mA2['F0']).sum())
    assert res['NpA'] <= 2178 and res['NpA2'] <= 2178 and res['EA'] <= 128 and res['EA2'] <= 128
    # weights
    ixs = np.flatnonzero(S)
    etaS = (ixs & 0xFFFFF) ^ 0xF0000; etaS2 = (ixs & 0xFFFF) | ((((ixs >> 20) & 0xF) ^ 0xF) << 16)
    inE = mA['E'][etaS]
    res['S_E'] = int(inE.sum())
    assert res['S_E'] <= 768
    res['firstII'] = {d: c for d, c in firstII.items() if c}
    res['AB'] = int((AB & ~F0).sum())
    assert res['AB'] <= 2056, 'N24 Lemma A24'
    # the first live level of 7 of B
    res['seven'] = None
    if n % 7 == 0:
        l7 = 1
        while n % 7 ** l7 == 0:
            groups = {}
            for b in B: groups.setdefault(b % 7 ** (l7 - 1), {}).setdefault(b % 7 ** l7, 0)
            for b in B: groups[b % 7 ** (l7 - 1)][b % 7 ** l7] += 1
            full = [sorted(g.values(), reverse=True) for g in groups.values() if len(g) == 7]
            if full:
                res['seven'] = (l7, full, sum(len_ for g in groups.values() if len(g) < 7 for len_ in g.values()))
                break
            l7 += 1
    res['heavy'] = heavy
    if heavy:
        a = tuple(st - zt for st, zt in zip(s, z)); a2 = tuple(st - yt for st, yt in zip(s, y)); c = tuple(st - yt - zt for st, yt, zt in zip(s, y, z))
        hA, hA2 = ar.heavy20(s, z), ar.heavy20(s, y)
        res.update(s=s, y=y, z=z, hA=hA, hA2=hA2)
        assert res['Np'] <= ar.N24[s], 'N24 (b)'
        for mm, aa, hh, tag in ((mA, a, hA, 'A'), (mA2, a2, hA2, 'A2')):
            npx = mm['N'] & ~mm['F0']
            if hh:
                rest = int((npx & ~mm['Pure'] & ~mm['E']).sum())
                res['rest' + tag] = rest
                assert rest <= ar.tnum(aa), ('T20 N20 (b)', aa, rest)
            else:
                p5 = int((mm['P5'] & ~mm['F0']).sum()); res['P5' + tag] = p5; res['K' + tag] = ar.K(aa)
                assert p5 <= ar.K(aa), ('Lemma K', aa, p5)
                assert int(npx.sum()) <= ar.nb(aa), ('Lemma K: nb', aa)
        b, kind = ar.sbound(s, y, z)
        res['sbound'] = b; res['kind'] = kind
        assert res['S'] <= b, ('Lemma S', s, y, z, res['S'], b)
        pp = mA['Pure'][etaS] & mA2['Pure'][etaS2] & ~mA['F0'][etaS]
        res['S_PP'] = int(pp.sum())
        res['S5'] = int((S5 & S).sum())
        if hA and hA2:
            f = ar.F(s, y, z); res['F'] = f
            sig = (sc[ixs] - sy[ixs]).astype(np.int32)
            for mm, et, aa, tag in ((mA, etaS, a, 'A'), (mA2, etaS2, a2, 'A2')):
                if ar.inH20(aa):
                    enp = mm['E'][et] & ~mm['Pure'][et]
                    res['S_EnotP' + tag] = int(enp.sum())
                    assert res['S_EnotP' + tag] <= 512, ('Lemma E7: 512', res['S_EnotP' + tag])
                    sel = enp & (np.abs(sig) == 14)
                    if sel.any():
                        _, cnts = np.unique(et[sel], return_counts=True)
                        res['maxw14' + tag] = int(cnts.max())
                        assert cnts.max() <= 4, ('Lemma E7: weight 4', int(cnts.max()))
                    assert int((enp & ~sel).sum()) <= 156, 'Lemma E7: kinds 11, 13'
            if ar.extra2(a, a2) == 0:
                assert int((~pp & ~inE).sum()) == 0, 'no signing outside pure-on-both-sides and E'
            main = (s == (8, 4, 4, 4, 4) and y == (4, 0, 0, 0, 0) and z == (4, 0, 0, 0, 0))
            res['main'] = main
            if main:
                rest = res['S'] - res['S_PP']
                res['trade'] = rest + res['AB']
                assert out0 <= 382096 + 79488 + 8194 + 28728 + res['trade'], 'main placement: the sum'
                four = res['seven'] is not None and res['seven'][2] == 0 and len(res['seven'][1]) == 1 and tuple(res['seven'][1][0]) in ((4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (6,6,4,2,2,2,2), (8,4,4,2,2,2,2))
                res['four'] = four
                if four: assert res['trade'] <= 2312, ('Remark T7', res['trade'])
            assert res['S_PP'] <= f, ('Lemma F', res['S_PP'], f)
            other = int((~pp & ~inE).sum()); res['S_other'] = other
            assert other <= 2 + 6 * ar.tnum(a) + 6 * ar.tnum(a2), ('Lemma S: other', other)
        zc = 2208 if ar.Hc(c) else 2226
        res['zc'] = zc
        assert res['ZC'] <= zc, ('Z20 Lemma B', res['ZC'])
        res['listbound'] = ar.E + 36 * zc + b + ar.N24[s]
        assert out0 <= res['listbound']
    else:
        assert res['Np'] <= ar.NOTHEAVY, 'H24 Statement 6'
        assert res['S'] <= 13068 and out0 <= 492740
    res['sec'] = time.time() - t0
    if verbose:
        print('%s: Z_%d: %d bad signings, %d outside sum 0 = E %d + S\' outside N\' %d + III outside N\' %d + N\' %d%s; |S\'| %d, |III minus F_0| %d; |Z(C)| %d (36*|Z(C)| = %d); |N\'(A)| %d, |N\'(A\')| %d, |E(A)| %d, |E(A\')| %d; S\' outside N\' with eta in E(A): %d; first bad at 3^j0*e: %s' % (
            name, n, total, out0, res['E'], res['S'], res['IIIo'], res['Np'], '' if disjoint else ' (the four sets overlap)', res['Sp'], res['IIIF'], res['ZC'], 36 * res['ZC'], res['NpA'], res['NpA2'], res['EA'], res['EA2'], res['S_E'], res['firstII']))
        print('   |A(B)| = %d; first live level of 7 of B: %s' % (res['AB'], res['seven']))
        if heavy and res.get('main'): print('   main placement: (S\' outside N\' and not pure on both sides) + |A(B)| = %d; B one of the four full groups at 7: %s' % (res['trade'], res['four']))
        if heavy:
            print('   heavy: list %s at level %d of 5, y = %s, z = %s; A heavy: %s, A\' heavy: %s; %s; bound for S\' outside N\': %d (%s); pure on both sides: %d%s; bad at 3^j0*5^i: %d; column III at most 36*%d; bound of the placement %d (%d above the count); [%.0f s]' % (
                str(s).replace(' ', ''), i5, y, z, hA, hA2,
                '; '.join(('N\'(%s) outside Pure and E: %d' % (t, res['rest' + t])) if h else ('P5(%s) outside F_0: %d (K = %d)' % (t, res['P5' + t], res['K' + t])) for t, h in (('A', hA), ('A2', hA2))),
                res['sbound'], res['kind'], res['S_PP'], (' (F = %d), other %d' % (res['F'], res['S_other'])) if 'F' in res else '', res['S5'], res['zc'], res['listbound'], res['listbound'] - out0, res['sec']))
        else:
            print('   not heavy; [%.0f s]' % res['sec'])
        sys.stdout.flush()
    return res
