# Referee's clause checker for twenty-two elements: every clause below is ASSERTED from exact sets (rcount.analyse).
import numpy as np
import rcount as rc

HEAVY = {(6,4,4,4,4): 7692, (6,6,4,4,2): 7200, (8,4,4,4,2): 7168, (6,6,6,2,2): 6750, (8,6,4,2,2): 6720,
         (10,4,4,2,2): 6720, (12,4,2,2,2): 6336, (10,6,2,2,2): 6300, (8,8,2,2,2): 6272, (14,2,2,2,2): 6006}
TB = {(10,4,4,2,2): 288, (12,4,2,2,2): 384, (10,6,2,2,2): 320, (14,2,2,2,2): 544}
TPP = {(12,4,2,2,2): 8, (14,2,2,2,2): 80}
FIVE7 = {(4,4,4,4,2,2,2): 512, (6,4,4,2,2,2,2): 480, (6,6,2,2,2,2,2): 450, (8,4,2,2,2,2,2): 448, (10,2,2,2,2,2,2): 420}
SUM7 = {(4,4,4,4,2,2,2): 514, (6,4,4,2,2,2,2): 482, (6,6,2,2,2,2,2): 452, (8,4,2,2,2,2,2): 510, (10,2,2,2,2,2,2): 512}

def first_live(live, p):
    return live[p][0] if p in live and live[p] else None

def full_groups(B, p, i):
    return [G for G in rc.groups(B, p, i) if len(G) == p]

def heavy_list(B, live):
    i = first_live(live, 5)
    if i is None:
        return None, None
    s = rc.one_full_group(B, 5, i)
    if s in HEAVY:
        return s, i
    return None, None

def alpha(B, live):
    a = first_live(live, 11)
    if a is None:
        return False
    fg = full_groups(B, 11, a)
    if len(fg) == 1 and all(len(c) == 2 for c in fg[0]):
        return True
    if len(fg) == 2:
        return True
    return False

def beta(B, live):
    c = first_live(live, 13); a = first_live(live, 11)
    if c is None or a is None:
        return False
    s13 = rc.one_full_group(B, 13, c)
    if s13 != (10,) + (1,) * 12:
        return False
    singles = sorted(t for cl in rc.groups(B, 13, c)[0] if len(cl) == 1 for t in cl)
    for lev in live[11]:
        s11 = rc.one_full_group(B, 11, lev)
        if s11 == (12,) + (1,) * 10:
            big = sorted([cl for cl in rc.groups(B, 11, lev)[0] if len(cl) == 12][0])
            if big == singles:
                return True
    return False

def check(B, n, seed=7):
    assert len(B) == 22
    r = rc.analyse(B, n, seed=seed)
    mk = r['_masks']; live = r['live']; bad = mk['bad']
    info = (n, sorted(B))
    assert r['F2ok'], ('F2', info)
    Np = r['Nprime']; A = r['A']
    Nq = r['Nq']; Aq = r['Aq']
    assert Np <= 8206, ('N22', Np, info)
    assert A <= 514, ('A22', A, info)
    for q in Nq:
        assert q <= 19 or Nq[q] == 0, ('S22 i', q, info)
    # ---- Lemma S22 (ii): nothing bad at d with 11^a || d for a live level a above the first (every d, 3 included)
    a11 = first_live(live, 11)
    if a11 is not None:
        for d in bad:
            e = rc.factorize(d).get(11, 0)
            if e > a11 and e in live[11]:
                assert len(bad[d]) == 0, ('S22 ii', d, info)
        fg = full_groups(B, 11, a11)
        assert (len(fg) == 1 and (min(len(c) for c in fg[0]) == 1 or all(len(c) == 2 for c in fg[0]))) or len(fg) == 2, ('S22 iii', info)
    # ---- Lemma F22
    l = first_live(live, 7)
    s7 = rc.one_full_group(B, 7, l) if l is not None else None
    r['Lprime'] = 0
    if l is not None and len(live[7]) > 1:
        Lp = np.zeros_like(mk['F0'])
        for d in bad:
            if d % 3 == 0:
                continue
            e = rc.factorize(d).get(7, 0)
            if e > l and e in live[7] and len(bad[d]):
                assert d % 5 == 0, ('F22 prime to 5', d, info)
                Lp |= mk['um'](bad[d])
        cnt = 2 * int(Lp.sum())
        r['Lprime'] = cnt
        if cnt:
            assert cnt <= 128, ('F22 128', cnt, info)
            assert not (Lp & mk['F0']).any(), ('F22 sum 0', info)
            assert s7 in ((10,2,2,2,2,2,2), (7,5,2,2,2,2,2)), ('F22 structure', s7, info)
    # ---- Lemma A22
    A7 = Aq.get(7, 0); A11 = Aq.get(11, 0); A13 = Aq.get(13, 0); A17 = Aq.get(17, 0); A19 = Aq.get(19, 0)
    if l is not None:
        p7 = mk['um'](bad[7 ** l]) & ~mk['F0']
        assert 7 in mk['Aq'] and (p7 == mk['Aq'][7]).all(), ('A7 is the pure level', info)
    else:
        assert A7 == 0
    assert A7 <= 512
    if A7 > 256:
        assert s7 in FIVE7, ('A7 > 256', A7, s7, info)
    if s7 in FIVE7:
        assert A7 == FIVE7[s7], ('A7 exact', A7, s7, info)
    assert A11 <= 70 and A13 <= 22 and A17 <= 2 and A19 == 0, ('A11..', A11, A13, A17, A19, info)
    if a11 is not None:
        fg = full_groups(B, 11, a11)
        special = (len(fg) == 2) or (len(fg) == 1 and all(len(c) == 2 for c in fg[0]))
        if special:
            assert A11 == 2 and mk['pos0'] is not None and mk['Aq'][11][mk['pos0']], ('A11 special', A11, info)
        elif A11 > 0:
            singles = [c[0] for c in fg[0] if len(c) == 1]
            assert len(singles) >= 7, ('A11 singles', len(singles), info)
            assert l is not None and len(set(B[t] % 7 ** l for t in singles)) == 1, ('A11 congruent', info)
            if len(singles) <= 8:
                assert A11 <= 60, ('A11 60', A11, info)
    if A13 > 0:
        c13 = first_live(live, 13)
        fg = full_groups(B, 13, c13)
        singles = [c[0] for c in fg[0] if len(c) == 1]
        assert len(singles) >= 10, ('A13 singles', info)
    if A17 > 0:
        assert l is not None and max(np.unique([b % 7 ** l for b in B], return_counts=True)[1]) >= 16, ('A17', info)
    if s7 in SUM7:
        assert A <= SUM7[s7], ('A22 sum', A, s7, info)
    else:
        assert A <= 350, ('A22 350', A, s7, info)
    al = alpha(B, live); be = beta(B, live)
    assert not (al and be)
    assert (A == 514) == (s7 == (4,4,4,4,2,2,2) and (al or be)), ('A22 exactly if', A, s7, al, be, info)
    assert A == 514 or A <= 512
    # ---- Lemma C22
    N5 = Nq.get(5, 0); N7 = Nq.get(7, 0)
    assert N5 == r['pure5']
    hv, i5 = heavy_list(B, live)
    assert N5 <= 7692 and (N5 <= 4100 or hv is not None), ('C22 5', N5, hv, info)
    assert N7 <= 3466 and Nq.get(11, 0) <= 330 and Nq.get(13, 0) <= 92 and Nq.get(17, 0) <= 8 and Nq.get(19, 0) <= 2, ('C22 q', Nq, info)
    if l is not None and all(min(len(c) for c in G) >= 2 for G in full_groups(B, 7, l)):
        assert N7 <= 1458, ('C22 7 no single', N7, info)
    r['heavy'] = hv
    if hv is not None:
        pi = mk['um'](bad[5 ** i5]) & ~mk['F0']
        assert 2 * int(pi.sum()) == HEAVY[hv], ('heavy exact', hv, info)
        higher = mk['P5'] & ~pi
        th = 2 * int(higher.sum())
        assert th <= TB.get(hv, 0), ('T bound', hv, th, info)
        rest = mk['Np'] & ~pi & ~mk['A'] & ~higher
        # what is left is T(B,i) at divisors not powers of 5, and T''
        tr = 2 * int(rest.sum())
        assert tr + th <= TB.get(hv, 0) + TPP.get(hv, 0), ('T and T2', hv, th, tr, info)
        if hv not in TB:
            assert tr == 0 and th == 0
            assert Np == HEAVY[hv] + A, ('heavy six: N prime is pure and A', hv, Np, A, info)
        r['Thigher'] = th; r['Trest'] = tr
        assert Np <= HEAVY[hv] + TB.get(hv, 0) + TPP.get(hv, 0) + 514
    else:
        assert Np <= 7998, ('not heavy', Np, info)
    if r['pure5'] == 0:
        assert Np <= 3898
    # ---- Lemma N22 (d), (e)
    top = (hv == (6,4,4,4,4) and s7 == (4,4,4,4,2,2,2) and (al or be))
    assert (Np == 8206) == top, ('N22 d', Np, hv, s7, al, be, info)
    assert Np == 8206 or Np <= 8204
    if n % 11:
        assert Np <= 8204
    if n % 7:
        assert A <= 2 and Np <= 7694, ('N22 e 7', A, Np, info)
    if n % 5:
        assert Np == A, ('prime to 5', Np, A, info)
    # ---- Remark D
    for i in range(1, rc.factorize(n).get(5, 0) + 1):
        G = rc.groups(B, 5, i)
        if len(G) == 1 and len(G[0]) >= 2 and min(len(c) for c in G[0]) == 1:
            assert r['pure5'] == 0 and Np <= 3898, ('Remark D', info)
            r['remarkD'] = True
    r['s7'] = s7; r['alpha'] = al; r['beta'] = be
    del r['_masks']
    return r

# ---------- building ----------
def crt(res, n):
    """res: {prime power q: list of residues}; returns the list of elements of Z_n"""
    m = len(next(iter(res.values())))
    out = [0] * m
    for q, rs in res.items():
        c = n // q
        u = c * pow(c, -1, q)
        for t in range(m):
            out[t] = (out[t] + rs[t] * u) % n
    return out

def by_sizes(sizes, order, p, rnd, labels=None):
    """residues mod p: the elements in the given order get classes with the given sizes (in the order given)"""
    if labels is None:
        labels = rnd.sample(range(p), len(sizes))
    res = [0] * len(order)
    pos = 0
    for s, lab in zip(sizes, labels):
        for t in order[pos:pos + s]:
            res[t] = lab
        pos += s
    assert pos == len(order)
    return res
