# Referee's assertions of the statements of R16a's part "divisors prime to 3", on one multiset, from exact counts (rc.py).
import numpy as np
import rc

H18 = {(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2)}
H20 = {(4, 4, 4, 4, 4): (2050, 2178), (6, 4, 4, 4, 2): (1920, 2048), (6, 6, 4, 2, 2): (1800, 1928),
       (8, 4, 4, 2, 2): (1792, 1920), (8, 6, 2, 2, 2): (1680, 1808)}

def minimal(dl):
    return [d for d in dl if not any(e != d and d % e == 0 for e in dl)]

def ispow(d, p):
    while d % p == 0: d //= p
    return d == 1

def classes(B, n, ds=None):
    """distinct (mask, sum) with their numbers of signings (WHOLE count: half count doubled; the mirror signing has sum -s)"""
    ds, M, S = rc.masks(B, n, ds)
    key = M * 64 + (S + 32)
    u, c = np.unique(key, return_counts=True)
    out = []
    for k, cnt in zip(u.tolist(), c.tolist()):
        mask, s = k // 64, k % 64 - 32
        if mask: out.append(([d for j, d in enumerate(ds) if (mask >> j) & 1], s, 2 * cnt))
    return ds, out

def check18(B, n, st):
    """Fact E18+, Lemma U18 (I), (II), (III), |Exc| <= 34, Lemma V18; st collects what was met.  Any failure raises."""
    assert len(B) == 18
    ds, cl = classes(B, n)
    nprime = exc = e15 = 0
    for Dall, s, cnt in cl:
        D = [d for d in Dall if d > 1 and d % 3 != 0]
        if s == 0 or not D: continue
        nprime += cnt
        D15 = [d for d in D if d % 5 != 0]
        if D15:                                   # Fact E18+
            e15 += cnt
            assert abs(s) in (14, 4, 18, 6), ("E18+ (i)", B, n, s, D)
            g = min(D15)
            assert all(d % g == 0 for d in D15), ("E18+ (ii) least", B, n, s, D)
            f = rc.factor(g)
            if set(f) == {7}: assert abs(s) == 14, ("E18+ form 7", B, n, s, D)
            elif set(f) == {7, 11}: assert abs(s) in (4, 18), ("E18+ form 11", B, n, s, D)
            elif set(f) == {7, 13}:
                assert abs(s) == 6, ("E18+ form 13", B, n, s, D)
                assert rc.one_full_group(B, n, 13) == (f[13], (6,) + (1,) * 12), ("E18+ (6,1^12)", B, n, s, D)
            else: raise AssertionError(("E18+ form", B, n, s, D))
            st['E18+ sums'][abs(s)] = st['E18+ sums'].get(abs(s), 0) + cnt
        p5 = [d for d in D if ispow(d, 5)]
        if p5:                                    # U18 (I)
            assert abs(s) == 10 and all(d % min(p5) == 0 for d in D), ("U18 (I)", B, n, s, D)
            st['U18 (I) signings'] += cnt
        Mi = minimal(D)
        if not any(e % 11 == 0 or e % 13 == 0 for e in Mi):   # U18 (II)
            assert len(Mi) == 1, ("U18 (II)", B, n, s, D)
        if len(Mi) >= 2:
            exc += cnt
            assert any(max(rc.factor(e)) in (11, 13) and rc.top_live(B, n, e) for e in D), ("Exc in N_11 u N_13", B, n, s, D)
            k = (tuple(sorted(Mi)), abs(s)); st['Exc kinds'][k] = st['Exc kinds'].get(k, 0) + cnt
    assert exc <= 34, ("|Exc| <= 34", B, n, exc)
    assert nprime <= 544, ("T18: |N'| <= 544", B, n, nprime)
    assert e15 <= 32, ("T18 N18 (a): 32", B, n, e15)
    st['max Exc'] = max(st['max Exc'], exc)
    if exc: st['max N\' with Exc'] = max(st['max N\' with Exc'], nprime); st['multisets with Exc'] += 1
    og = rc.one_full_group(B, n, 5)
    if og and og[1] in H18:                       # U18 (III)
        assert exc == 0, ("U18 (III)", B, n, exc)
        st['U18 (III) multisets'] += 1
        st['U18 (III) max N\''] = max(st['U18 (III) max N\''], nprime)
    if og and og[1] == (4, 4, 4, 3, 3):           # V18
        assert nprime <= 34, ("V18", B, n, nprime)
        st['V18 multisets'] += 1; st['V18 values'][nprime] = st['V18 values'].get(nprime, 0) + 1
    st['multisets'] += 1
    return nprime, exc

def new18():
    return {'multisets': 0, 'E18+ sums': {}, 'U18 (I) signings': 0, 'Exc kinds': {}, 'max Exc': 0, "max N' with Exc": 0,
            'multisets with Exc': 0, 'U18 (III) multisets': 0, "U18 (III) max N'": 0, 'V18 multisets': 0, 'V18 values': {}}

def check20(B, n, st):
    """Fact E20 (i), (ii), Lemma N20h; st collects what was met.  Any failure raises."""
    assert len(B) == 20
    ds, cl = classes(B, n)
    l7 = rc.live_levels(B, n, 7)
    E = k7 = k11 = k13 = pw7 = nprime = pure = 0
    og = rc.one_full_group(B, n, 5)
    heavy = og and og[1] in H20
    for Dall, s, cnt in cl:
        D = [d for d in Dall if d > 1 and d % 3 != 0]
        for d in D:                                # E20 (i), for every signing (sum 0 too)
            if d % 7 == 0 and rc.vp(d, 7) in l7:
                assert rc.vp(d, 7) == l7[0], ("E20 (i)", B, n, s, D)
                st['E20 (i): signings bad at d with 7^l || d, l live'] += cnt
        if s == 0 or not D: continue
        nprime += cnt
        D15 = [d for d in D if d % 5 != 0]
        if heavy:
            i = og[0]; isp = (5**i in D)
            if isp: pure += cnt
            assert isp or D15, ("N20h cover", B, n, s, D)
        if not D15: continue
        E += cnt
        kinds = set(max(rc.factor(e)) for e in D15 if rc.top_live(B, n, e))
        assert kinds and kinds <= {7, 11, 13}, ("E20 kinds", B, n, s, D, kinds)
        if 7 in kinds:
            k7 += cnt
            assert 7**l7[0] in D15, ("E20 kind 7 at first live level", B, n, s, D)
        if 11 in kinds: k11 += cnt
        if 13 in kinds: k13 += cnt
        if any(ispow(d, 7) for d in D15): pw7 += cnt
        key = (tuple(sorted(kinds)), abs(s)); st['kinds and sums'][key] = st['kinds and sums'].get(key, 0) + cnt
    assert E <= 128, ("E20 (ii) 128", B, n, E)
    if E > 120: assert rc.one_full_group(B, n, 7) == (l7[0], (4, 4, 4, 2, 2, 2, 2)), ("E20 more than 120", B, n, E)
    assert k7 <= 128 and k11 <= 22 and k13 <= 6, ("E20 by kind", B, n, k7, k11, k13)
    if k11 or k13: assert pw7 == 0, ("E20 exclusion", B, n, k7, k11, k13, pw7)
    for nm, v in (('max E', E), ('max kind 7', k7), ('max kind 11', k11), ('max kind 13', k13), ('max kinds 11 and 13 together', (k11 + k13) if (k11 and k13) else 0)):
        if v > st[nm]: st[nm] = v; st[nm + ' at'] = (n, list(B))
    st['E values'][E] = st['E values'].get(E, 0) + 1
    if k11 and k13: st['multisets with both kinds 11 and 13'] += 1
    if len(l7) >= 2: st['multisets with two live levels of 7'] += 1
    if heavy:
        pu, bd = H20[og[1]]
        assert pure == pu and nprime <= bd, ("N20h numbers", B, n, og, pure, nprime)
        st['N20h max'][og[1]] = max(st['N20h max'].get(og[1], 0), nprime)
        st['N20h multisets'] += 1
    else:
        st["max N' outside H20"] = max(st["max N' outside H20"], nprime)
    st['multisets'] += 1
    return E, k7, k11, k13, nprime

def new20():
    return {'multisets': 0, 'E20 (i): signings bad at d with 7^l || d, l live': 0, 'kinds and sums': {}, 'max E': 0, 'max kind 7': 0,
            'max kind 11': 0, 'max kind 13': 0, 'max kinds 11 and 13 together': 0, 'E values': {}, 'multisets with both kinds 11 and 13': 0,
            'multisets with two live levels of 7': 0, 'N20h max': {}, 'N20h multisets': 0, "max N' outside H20": 0}
