"""R18a, after the reports: chk22.py with the numbers as they stand after the reports (2178; 1154, 256, 256 with 128;
1538 and 130988 outside the case alpha; 8512; 131326; 131304 with 7450; eta one-to-one when A is one full group (4,4,4,4,4)).
The assertions of the text for one multiset B of twenty-two elements with first split (18,2,2).
check(B, n) counts (lib22.pieces, exact) and ASSERTS every clause that the text states for B; returns (r, tags)."""
import lib22

ZMAX = {(6, 6, 6): 8512, (14, 2, 2): 8462, (10, 4, 4): 8498, (8, 6, 4): 8482}
HEAVY22 = [(6, 4, 4, 4, 4), (6, 6, 4, 4, 2), (8, 4, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (10, 4, 4, 2, 2), (12, 4, 2, 2, 2),
           (10, 6, 2, 2, 2), (8, 8, 2, 2, 2), (14, 2, 2, 2, 2)]
NP22 = dict(zip(HEAVY22, [8206, 7714, 7682, 7264, 7234, 7522, 7242, 7134, 6786, 7144]))
H20 = [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2)]


def group5(B, n):
    """(i, {residue mod 5^i: [indices]}) for the first level i of 5 at which B has at least two classes; None if none"""
    i = 1
    while n % 5 ** i == 0:
        cls = {}
        for t, b in enumerate(B):
            cls.setdefault(b % 5 ** i, []).append(t)
        if len(cls) > 1:
            return i, cls
        i += 1
    return None


def sizes5(B, n):
    g = group5(B, n)
    if g is None:
        return None
    return tuple(sorted((len(v) for v in g[1].values()), reverse=True))


def full5(B, n):
    """the size list if B is one full group at a level of 5 (five classes), else None"""
    s = sizes5(B, n)
    return s if s is not None and len(s) == 5 else None


def check(B, n, mx=None):
    r = lib22.pieces(B, n)
    B = r['B']
    C, P, Q = B[:18], B[18:20], B[20:22]
    A, A2 = C + P, C + Q
    tags = []
    # the cover, T, W, S (Proposition 1, Lemma I22 (a), Lemma W22)
    assert r['cover_ok'] and r['T'] == 87516, r
    assert r['XW_in_Z'] and r['XW'] <= r['Z'] and r['W'] <= 4 * r['XW'], r
    assert r['eta_in_NpA'] and r['eta_max_mult'] <= 2 and r['dbl_in_Exc'], r
    assert r['S'] <= r['NpA'] + r['ExcA'] and r['S'] <= r['NpA2'] + r['ExcA2'], r
    # Lemma U20
    assert r['ExcA'] <= 120 and r['ExcA2'] <= 120, r
    for X, key in ((A, 'ExcA'), (A2, 'ExcA2')):
        f = full5(X, n)
        if f in H20[1:]:
            assert r[key] == 0, (f, r)
        if f == H20[0]:
            assert r[key] <= 2, (f, r)
    assert r['S'] <= 2178, r
    if full5(A, n) == H20[0]:
        assert r['eta_max_mult'] <= 1, r        # Remark I22': eta is one-to-one on S
    # Lemma Z18: Z(C) by the 3-split of C
    j1, parts = lib22.split3(C) if len(set(C)) > 1 else (None, [list(range(18))])
    sp = tuple(len(p) for p in parts)
    r['splitC'] = sp
    assert r['Z'] <= ZMAX.get(sp, 8412), (sp, r)
    exc = max(0, r['XW'] - 8432)
    f = full5(B, n)
    r['full5'] = f
    if f == (6, 4, 4, 4, 4):
        i, cls = group5(B, n)
        cid = {}
        for res, idx in cls.items():
            for t in idx:
                cid[t] = res
        six = [res for res, idx in cls.items() if len(idx) == 6][0]
        cp, cq = sorted({cid[18], cid[19]}), sorted({cid[20], cid[21]})
        if len(cp) == 2 or len(cq) == 2:
            case = 'delta'
            for X, pr, key in ((A, cq, 'NpA'), (A2, cp, 'NpA2')):
                if len(pr) == 2:
                    assert r[key] <= 128, (case, r)       # Remark V20'
            assert r['S'] <= 256, (case, r)
        elif cp == cq and cp[0] != six:
            case = 'alpha'
            assert r['Z'] <= 8432 and r['S'] <= 2048, (case, r)      # Lemma H22 (a)
        elif cp == cq:
            case = 'beta'
            assert r['S'] <= 1154, (case, r)
        elif six in (cp[0], cq[0]):
            case = 'beta1'
            assert r['S'] <= 256, (case, r)
        else:
            case = 'gamma'
            assert r['S'] <= 256, (case, r)
        tags.append(case)
        if case != 'alpha':
            assert 4 * (r['XW'] - 8432) + r['S'] <= 1538 and r['out0'] <= 130988, (case, r)
        if case in ('beta', 'beta1') and sp == (6, 6, 6):
            assert r['Z'] <= 8440 and r['out0'] <= 130636, (case, r)        # Remark H22' (3)
        assert 4 * (r['XW'] - 8432) + r['S'] <= 2048, (case, r)
        assert r['Np'] <= 8206 and r['out0'] <= 131498, (case, r)
    elif f in HEAVY22:
        tags.append('heavy' + ''.join(map(str, f)))
        assert r['Np'] <= NP22[f], r
        assert r['S'] <= 2048, r
        assert r['out0'] <= 131006 + 4 * exc and r['out0'] <= 131326, r
    else:
        tags.append('notheavy')
        assert r['Np'] <= 7450 and r['S'] <= 2178, r
        assert r['out0'] <= 87516 + 4 * r['XW'] + 2178 + 7450 and r['out0'] <= 131192, r
        if r['Z'] <= 8451:
            assert r['out0'] <= 131498, r
    if mx is not None:
        t = tags[0]
        for k in ('out0', 'S', 'XW', 'Z', 'Np', 'NpA', 'ExcA', 'ExcA2'):
            mx[(t, k)] = max(mx.get((t, k), 0), r[k])
        mx[('Z', sp)] = max(mx.get(('Z', sp), 0), r['Z'])
        mx[(t, 'n')] = mx.get((t, 'n'), 0) + 1
        if f == (6, 4, 4, 4, 4):
            mx[(t, 'trade')] = max(mx.get((t, 'trade'), -10 ** 9), 4 * (r['XW'] - 8432) + r['S'])
    return r, tags
