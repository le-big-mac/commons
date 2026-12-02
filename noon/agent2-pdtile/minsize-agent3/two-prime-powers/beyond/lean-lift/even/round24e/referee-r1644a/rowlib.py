# Referee's analysis of one multiset of twenty-four elements with first split (16,4,4): every set from the definition,
# every clause of Statements 1 to 6 of the text asserted signing by signing.  Elements are ordered C (16), Y (4), Z (4);
# first half = C[0:12], second half = C[12:16], Y, Z (bits 0-3, 4-7, 8-11 of the second code).
import numpy as np
import refcnt as rc
import rformulas as rf

W4 = {0: 6, 2: 4, -2: 4, 4: 1, -4: 1}

def zc_table(C, n, h1):
    """Z(C) from R16a's definition: bad at some 3^j e (j >= 1, 3 not| e) and at no divisor of this e (1 included)"""
    divs = rc.divisors(n)
    T = {d: rc.bad_table(C, d, h1) for d in divs}
    Zt = np.zeros_like(T[1])
    for e in divs:
        if e % 3 == 0: continue
        NE = np.zeros_like(T[1])
        for g in rc.divisors(e): NE |= T[g]
        for d in divs:
            if d % e == 0 and rc.v_p(d, 3) >= 1 and rc.v_p(d // e, 3) == rc.v_p(d, 3) and (d // e) == 3 ** rc.v_p(d, 3):
                Zt |= (T[d] & ~NE)
    return Zt, T

def clause_b(C, n):
    """the clause of Lemma III16 (b) for the class C; returns (holds, i, sizes)"""
    i, cl = rc.level5(C, n)
    if i is None: return False, None, None
    sizes = sorted((len(v) for v in cl.values()), reverse=True)
    ok = len(sizes) <= 4 and sum(1 for x in sizes if x > 4) <= 2 and max(sizes) <= 6
    return ok, i, tuple(sizes)

def three_split_sizes(X, n):
    j, cl = rc.split3(X, n)
    if j is None: return None, (len(X),)
    return j, tuple(sorted((len(v) for v in cl.values()), reverse=True))

def analyze(n, C, Y, Z, name, out):
    C = [c % n for c in C]; Y = [c % n for c in Y]; Z = [c % n for c in Z]
    assert len(C) == 16 and len(Y) == 4 and len(Z) == 4
    el = C + Y + Z; h1 = 12
    res = {'name': name, 'n': n}
    j0, cl3 = rc.split3(el, n)
    assert j0 is not None and sorted(map(tuple, cl3.values())) == sorted([tuple(range(16)), tuple(range(16, 20)), tuple(range(20, 24))]), 'first split is not (16,4,4) with these classes'
    divs = rc.divisors(n)
    c2 = np.arange(4096)
    etaidx = (c2 & 15) | ((((c2 >> 4) & 15) ^ 15) << 4)
    etapidx = (c2 & 15) | ((((c2 >> 8) & 15) ^ 15) << 4)
    yzidx = ((c2 >> 4) & 15) | ((((c2 >> 8) & 15) ^ 15) << 4)
    s12 = rc.signs(12)
    sC1 = s12.sum(axis=1).astype(np.int16)
    sC2 = s12[:, 0:4].sum(axis=1).astype(np.int16)
    sY2 = s12[:, 4:8].sum(axis=1).astype(np.int16)
    sZ2 = s12[:, 8:12].sum(axis=1).astype(np.int16)
    SC = sC1[:, None] + sC2[None, :]
    eqYZ = (sY2 == sZ2)
    alleq = (SC == sY2[None, :]) & eqYZ[None, :]
    # the unions A = C + Y, A' = C + Z, and Y + Z
    A = C + Y; Ap = C + Z
    e_list = [e for e in divs if e % 3]
    TA = {e: rc.bad_table(A, e, 12) for e in e_list}
    TAp = {e: rc.bad_table(Ap, e, 12) for e in e_list}
    TYZ = {e: rc.bad_direct(Y + Z, e) for e in e_list}
    def nprime(T):
        N = np.zeros_like(T[1])
        for e in e_list: N |= T[e]
        return N & ~T[1]
    NA = nprime(TA); NAp = nprime(TAp)
    assert NA.sum() <= 2178 and NAp.sum() <= 2178
    # the whole multiset
    F0 = None
    N = np.zeros((4096, 4096), dtype=bool); II = N.copy(); III = N.copy(); LOW = N.copy(); BAD = N.copy()
    FIRST = np.zeros((4096, 4096), dtype=np.int32)
    keep = {}
    hv = heavy_info(el, n)
    want = {3 ** j0}
    if hv is not None:
        want |= {3 ** j0 * 5 ** hv['i'], 5 ** hv['i']}
    IIparts = []
    for d in divs:
        T = rc.bad_table(el, d, 12)
        v = rc.v_p(d, 3)
        if d == 1: F0 = T.copy()
        if v == 0: N |= T
        elif v < j0: LOW |= T
        elif v == j0:
            II |= T
            e = d // 3 ** j0
            # Lemma W, signing by signing, for this e: for eps in II outside F0 with unequal sums
            IIparts.append((e, T))
        else: III |= T
        FIRST[(FIRST == 0) & T] = d
        BAD |= T
        if d in want: keep[d] = T
    sigma0 = (SC + sY2[None, :] + sZ2[None, :]) == 0
    assert (F0 == sigma0).all(), 'bad at 1 is not sum 0'
    Np = N & ~F0
    assert not (LOW & ~N).any(), 'Lemma T, first clause'
    E = alleq & (SC != 0)
    assert int(E.sum()) == 382096
    assert not (E & ~keep[3 ** j0]).any(), 'a signing of E is not bad at 3^j0'
    Sp = II & ~F0 & ~alleq
    IIIo = III & ~F0 & ~Np
    SpN = Sp & ~Np
    cover = E | SpN | IIIo | Np
    assert (cover == (BAD & ~F0)).all(), 'the cover is not Bad minus F0'
    cnt = {k: int(v.sum()) for k, v in (('bad', BAD), ('F0', F0), ('E', E), ('S', Sp), ('SN', SpN), ('IIIo', IIIo), ('Np', Np))}
    cnt['out'] = cnt['bad'] - cnt['F0']
    cnt['disjoint'] = (cnt['E'] + cnt['SN'] + cnt['IIIo'] + cnt['Np'] == cnt['out'])
    res.update(cnt)
    # Lemma W
    assert not (Sp & ~eqYZ[None, :]).any(), 'sigma(Y) != sigma(Z) in S\''
    assert not (Sp & (SC == sY2[None, :])).any(), 'sigma(C) = sigma(Y) in S\''
    NAfull = NA[:, etaidx]; NApfull = NAp[:, etapidx]
    assert not (Sp & ~NAfull).any(), 'eta not in N\'(A)'
    assert not (Sp & ~NApfull).any(), 'eta\' not in N\'(A\')'
    for e, T in IIparts:
        X = T & Sp
        assert not (X & ~TA[e][:, etaidx]).any(), ('eta not bad at e', e)
        assert not (X & ~TAp[e][:, etapidx]).any(), ('eta\' not bad at e', e)
        assert not (X & ~TYZ[e][yzidx][None, :]).any(), ('(Y,-Z) not bad at e', e)
    del IIparts
    # weights: the signings of S' over one eta are at most w(tau(eta)), tau = sigma(Y)
    per_eta = Sp.reshape(4096, 16, 256).sum(axis=1)          # [c1, (C4,Y) code] : number of Z parts
    wtab = np.array([W4[int(x)] for x in sY2[:256]])        # sigma(Y) depends on bits 4-7 only
    assert (per_eta <= wtab[None, :]).all(), 'more signings over one eta than its weight'
    per_etap = Sp.reshape(4096, 16, 16, 16).sum(axis=2)      # sum over Y: [c1, Z, C4]
    sZ16 = rc.signs(4).sum(axis=1)
    wz = np.array([W4[int(x)] for x in sZ16])
    assert (per_etap <= wz[None, :, None]).all()
    assert cnt['S'] <= 6 * int(NA.sum()) and cnt['S'] <= 6 * int(NAp.sum()) and cnt['S'] <= 13068
    wsum = int((NA.astype(np.int64) * np.array([W4[int(x)] for x in (-rc.signs(8)[:, 4:8].sum(axis=1))])[None, :]).sum())
    assert cnt['S'] <= wsum
    res['NA'] = int(NA.sum()); res['NAp'] = int(NAp.sum())
    # Lemma III16
    Zt, TC = zc_table(C, n, 12)
    zc = int(Zt.sum()); res['ZC'] = zc
    j1, c3 = three_split_sizes(C, n); res['C3'] = c3
    okb, ib, szb = clause_b(C, n); res['clause_b'] = okb; res['C5'] = szb
    assert zc <= 2226
    if c3 != (6, 6, 4): assert zc <= 2208
    if okb: assert zc <= 2208, 'Lemma III16 (b) fails'
    Zfull = Zt[:, c2 & 15]
    assert not (IIIo & ~Zfull).any(), 'eps|C not in Z(C)'
    assert not (IIIo & (sY2 != 0)[None, :]).any() and not (IIIo & (sZ2 != 0)[None, :]).any(), 'sigma(Y), sigma(Z) not 0 in III°'
    assert cnt['IIIo'] <= 36 * zc
    res['III=36Z'] = (cnt['IIIo'] == 36 * zc)
    # first bad divisor on S' outside N'(B)
    vals, cts = np.unique(FIRST[SpN], return_counts=True)
    res['first'] = dict(zip(map(int, vals), map(int, cts)))
    res['heavy'] = hv is not None
    if hv is None:
        assert cnt['Np'] <= 17440 and cnt['out'] <= 492740
    else:
        i = hv['i']; cls = hv['classes']
        s = tuple(len(c) for c in cls)
        y = tuple(sum(1 for p in c if 16 <= p < 20) for c in cls)
        z = tuple(sum(1 for p in c if p >= 20) for c in cls)
        res.update({'i': i, 's': s, 'y': y, 'z': z})
        assert cnt['Np'] <= rf.N24[tuple(sorted(s, reverse=True))]
        for (nm, U, TU, NU, zz, marked) in (('A', A, TA, NA, z, y), ('Ap', Ap, TAp, NAp, y, z)):
            a = tuple(s[t] - zz[t] for t in range(5))
            F0U = TU[1]
            # is U one full group with a heavy list at a level of 5, from the definition
            iu, clu = rc.level5(U, n)
            full_heavy = (iu is not None and len(clu) == 5 and all(len(v) % 2 == 0 for v in clu.values()))
            assert full_heavy == rf.even_proper(s, zz), 'Lemma H (1)'
            if full_heavy:
                assert iu == i and sorted(len(v) for v in clu.values()) == sorted(a)
                EU = np.zeros_like(F0U)
                for e in e_list:
                    if e > 1 and e % 5: EU |= TU[e]
                EU &= ~F0U
                assert int(EU.sum()) <= 128
                pure = TU[5 ** i] & ~F0U
                rest = NU & ~pure & ~EU
                assert int(rest.sum()) <= rf.t_of(a), ('Lemma H (2)', int(rest.sum()), a)
                res[nm] = ('heavy', a, int(NU.sum()), int(pure.sum()), int(EU.sum()), int(rest.sum()))
            else:
                # Lemma K
                P5 = np.zeros_like(F0U)
                for k in range(1, rc.v_p(n, 5) + 1):
                    Tk = TU[5 ** k] & ~F0U
                    if k <= i: assert not Tk.any(), ('Lemma K (1)', k)
                    P5 |= Tk
                p5 = int(P5.sum())
                assert p5 <= rf.K(a), ('Lemma K (2)', p5, a)
                # class sums of the signings of P5 divisible by 5
                if p5:
                    s8 = rc.signs(8)
                    for t, c in enumerate(cls):
                        pos = [p for p in c if p < 16] + [p for p in c if (16 <= p < 20 if nm == 'A' else p >= 20)]
                        # positions in U: C as is, the class of four at 16..19
                        posU = [p if p < 16 else (p if nm == 'A' else p - 4) for p in pos]
                        v1 = s12[:, [p for p in posU if p < 12]].sum(axis=1) if any(p < 12 for p in posU) else np.zeros(4096, dtype=np.int64)
                        v2 = s8[:, [p - 12 for p in posU if p >= 12]].sum(axis=1) if any(p >= 12 for p in posU) else np.zeros(256, dtype=np.int64)
                        SS = v1[:, None] + v2[None, :]
                        assert not (P5 & (SS % 5 != 0)).any(), 'Lemma K (2): a class sum not divisible by 5'
                assert int(NU.sum()) <= rf.nb(a), ('Lemma K (3)', int(NU.sum()), a)
                assert cnt['S'] <= 6 * rf.nb(a)
                res[nm] = ('not heavy', a, int(NU.sum()), p5, rf.K(a), rf.nb(a))
        # Lemma F
        TAi = TA.get(5 ** i); TApi = TAp.get(5 ** i)
        PF = (TAi & ~TA[1])[:, etaidx] & TApi[:, etapidx] & eqYZ[None, :]
        # the form by classes
        D0 = None; cond = np.ones((4096, 4096), dtype=bool); allY0 = np.ones(4096, dtype=bool)
        for t, c in enumerate(cls):
            pc = [p for p in c if p < 16]; py = [p for p in c if 16 <= p < 20]; pz = [p for p in c if p >= 20]
            a1 = s12[:, [p for p in pc if p < 12]].sum(axis=1) if any(p < 12 for p in pc) else np.zeros(4096, dtype=np.int64)
            a2 = s12[:, [p - 12 for p in pc if p >= 12]].sum(axis=1) if any(p >= 12 for p in pc) else np.zeros(4096, dtype=np.int64)
            yv = s12[:, [p - 12 for p in py]].sum(axis=1) if py else np.zeros(4096, dtype=np.int64)
            zv = s12[:, [p - 12 for p in pz]].sum(axis=1) if pz else np.zeros(4096, dtype=np.int64)
            D = (a1[:, None] + (a2 - yv)[None, :]).astype(np.int16)
            if D0 is None: D0 = D; cond &= (D0 != 0)
            else: cond &= (D == D0)
            cond &= (yv == zv)[None, :]
            allY0 &= (yv == 0) & (zv == 0)
        assert (cond == PF).all(), 'Lemma F: the two sets differ'
        tot, tot0 = rf.Fparts(s, y, z)
        assert int(PF.sum()) == tot, ('Lemma F: number', int(PF.sum()), tot)
        assert not (PF & ~Sp).any(), 'Lemma F: not in S\''
        assert not (PF & ~keep[3 ** j0 * 5 ** i]).any(), 'Lemma F: not bad at 3^j0 5^i'
        P0 = PF & allY0[None, :]
        assert int(P0.sum()) == tot0
        assert not (P0 & ~Np).any() and not (P0 & ~keep[5 ** i]).any(), 'Lemma F: sigma(Y_t)=0 not in N\'(B) at 5^i'
        pfn = int((PF & ~Np).sum())
        assert pfn <= tot - tot0
        res['F'] = tot - tot0; res['pureboth_outside_N'] = pfn; res['PF'] = tot
        # S' outside N'(B): pure on both sides / not
        res['SN_notpure'] = int((SpN & ~PF).sum())
    out.write(repr(res) + '\n'); out.flush()
    return res

def heavy_info(el, n):
    i, cl = rc.level5(el, n)
    if i is None or len(cl) != 5 or any(len(v) % 2 for v in cl.values()): return None
    classes = sorted(cl.values(), key=lambda v: (-len(v), v))
    return {'i': i, 'classes': classes}
