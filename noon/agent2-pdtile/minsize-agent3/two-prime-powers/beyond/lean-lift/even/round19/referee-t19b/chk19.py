# chk19.py -- referee: one multiset counted exactly from the definition and held against the statements of my part.
import numpy as np
import rt19 as R

ASSERTED = [
    'count <= 65526',
    'exact W = E_3 u E_5 u E_7 u E_357 as sets, |W| = 64922 + 252 [disjoint] (M1; not my part, cheap)',
    'exact Z_q = union of the admissible F_q(P; v, e) as sets, q = 11, 13, 17, 19; Bad = W u Z_11 u Z_13 u Z_17 u Z_19 (M2; not my part)',
    '(Z0): |Z_11| <= 278, |Z_13| <= 76, |Z_17| <= 6, |Z_19| <= 2',
    '(Z17): 6 iff ((3,1^16); 0), otherwise <= 4; (Z19): 2 iff a level of 19 is live, then the constant signings',
    'disjoint: (Z11) <= 272, = 272 iff top structure with S_3, S_5 in T_11, otherwise <= 258; (Z13) <= 76, = 76 iff top structure with S_3, S_5 in T_13, otherwise <= 70',
    'disjoint: (Zu) |Z_11 u Z_13 u Z_19| <= 346 and the union of the four <= 352',
    'Theorem 1: not disjoint: count <= 65284',
    'Theorem 2: count = 65526 iff (iv) to (viii); (iv) to (vii) without (viii): 65524; otherwise <= 65524',
    'Proposition 3: modulus prime to 17: <= 65520; prime to 13: <= 65452; prime to 11: <= 65258',
    'outside the setting M: count <= 65524',
]


def check(B, n, strict=True):
    ex = R.exact(B, n)
    cnt = 2 * int(ex['bad'].sum())
    rec = {'n': n, 'count': cnt, 'least': ex['least'], 'M': False}
    assert cnt <= 65526, ('MORE THAN 65526', cnt, n, B)
    f = ex['f']
    if 17 not in f:
        assert cnt <= 65520, ('prime to 17', cnt, n, B)
    if 13 not in f:
        assert cnt <= 65452, ('prime to 13', cnt, n, B)
    if 11 not in f:
        assert cnt <= 65258, ('prime to 11', cnt, n, B)
    st = R.read(B, n)
    if st is None:
        assert cnt <= 65524, ('outside M above 65524', cnt, n, B)
        return rec
    rec['M'] = True
    S, Q = st['S'], st['Q']
    c = R.conditions(st)
    rec['cond'] = c
    disj = c['iv']
    rec['disj'] = disj
    # the sets as stated
    E, dj = R.W_model(S)
    Wm = E[3] | E[5] | E[7] | E[357]
    assert np.array_equal(Wm, ex['W']), ('W differs', n, B)
    assert 2 * int(Wm.sum()) == 64922 + 252 * disj, ('|W|', n, B)
    Zm = {}
    zsz = {}
    for q in (11, 13, 17, 19):
        arr = np.zeros(R.NS, dtype=bool)
        for s in R.Zq_parts(Q[q], S).values():
            arr[list(s)] = True
        Zm[q] = arr
        assert np.array_equal(arr, ex['Z'][q]), ('Z_%d differs' % q, n, B, 2 * int(arr.sum()), 2 * int(ex['Z'][q].sum()))
        zsz[q] = 2 * int(ex['Z'][q].sum())
    assert not ex['other'].any()
    assert np.array_equal(ex['bad'], ex['W'] | ex['Z'][11] | ex['Z'][13] | ex['Z'][17] | ex['Z'][19]), ('Bad is not the union', n, B)
    rec['Z'] = zsz
    Z = ex['Z']
    u3 = 2 * int((Z[11] | Z[13] | Z[19]).sum())
    u4 = 2 * int((Z[11] | Z[13] | Z[17] | Z[19]).sum())
    rec['u3'], rec['u4'] = u3, u4
    assert zsz[11] <= 278 and zsz[13] <= 76 and zsz[17] <= 6 and zsz[19] <= 2, ('(Z0)', zsz, n, B)
    assert (zsz[17] == 6) == c['vii'], ('(Z17)', zsz, n, B)
    assert zsz[17] in (0, 4, 6)
    live19 = Q[19] is not None
    assert zsz[19] == 2 * live19
    if live19:
        assert Z[19][R.NS - 1] and int(Z[19].sum()) == 1
    if disj:
        assert zsz[11] <= 272 and ((zsz[11] == 272) == c['v']) and (c['v'] or zsz[11] <= 258), ('(Z11)', zsz, n, B)
        assert zsz[13] <= 76 and ((zsz[13] == 76) == c['vi']) and (c['vi'] or zsz[13] <= 70), ('(Z13)', zsz, n, B)
        assert u3 <= 346 and u4 <= 352, ('(Zu)', u3, u4, n, B)
    else:
        assert cnt <= 65284, ('not disjoint above 65284', cnt, n, B)
    all8 = c['iv'] and c['v'] and c['vi'] and c['vii'] and c['viii']
    assert (cnt == 65526) == all8, ('Theorem 2 iff', cnt, c, n, B)
    if c['iv'] and c['v'] and c['vi'] and c['vii'] and not c['viii']:
        assert cnt == 65524, ('without (viii)', cnt, n, B)
    if not all8:
        assert cnt <= 65524
    if c['iv'] and c['v'] and c['vi']:
        assert 2 * int((Z[11] | Z[13]).sum()) == 346 - 2 * (not c['viii'])
    # the referee's own additions (reported, and asserted only when strict)
    q17 = Q[17]
    s17b = q17 is not None and len(q17[1]) == 17 and len(q17[3]) == 1 and len(q17[3][0]) == 2
    fam_a = c['iv'] and c['v'] and c['vi'] and c['vii'] and not c['viii']
    fam_b = c['iv'] and c['v'] and c['vi'] and c['viii'] and s17b
    rec['fam'] = 'a' if fam_a else ('b' if fam_b else '')
    if strict:
        assert (cnt == 65524) == (fam_a or fam_b), ('referee: the list for 65524', cnt, c, n, B)
        if not disj:
            assert cnt <= 65278, ('referee: not disjoint above 65278', cnt, n, B)
    # the model count through model_count (used by the searches) must agree
    mc, mz, mu, _ = R.model_count(S, Q)
    assert mc == cnt and mz == zsz and mu == u4, ('model_count differs', mc, cnt, n, B)
    return rec
