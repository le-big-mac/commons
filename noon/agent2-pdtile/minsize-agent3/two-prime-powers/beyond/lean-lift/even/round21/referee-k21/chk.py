# check_one(sg, B, n): every assertion of run_m.py for ONE multiset (the same statements, the same order), returning
# what was read and counted.  Used by named.py and srch.py.
import numpy as np
import cnt, desc


def check_one(sg, B, n):
    st = desc.Setting(B, n)
    assert st.ok, ("not in the setting M", B, n)
    W, Z, rest, per, later11 = desc.exact_sets(sg, B, n)
    bad = W | rest
    for q in Z:
        bad |= Z[q]
    count = 2 * int(bad.sum())
    pw = desc.predicted_W(sg, st)
    predW = pw[3] | pw[5] | pw[7] | pw[357]
    assert np.array_equal(W, predW), ("M1", B, n)
    assert [2 * int(pw[p].sum()) for p in (3, 5, 7)] == [184756, 48620, 12870], ("M1 sizes", B, n)
    assert 2 * int(predW.sum()) == 246246 + (924 if st.disjoint else 0), ("M1 disjoint", B, n)
    zsize = {}
    fsize = {}
    predall = predW.copy()
    for q in (11, 13, 17, 19):
        pz = desc.predicted_Z(sg, st, q)
        u = np.zeros(sg.N, dtype=bool)
        tot = 0
        for P, m in pz.items():
            sz = int(m.sum())
            if len(P) in (1, 3):
                assert sz == 0, ("M2 (b): one or three primes", B, n, q, P)
            if sz:
                fsize[(q, P)] = 2 * sz
            tot += sz
            u |= m
        assert np.array_equal(Z[q], u), ("M2 (b)", B, n, q)
        assert tot == int(u.sum()), ("M3 (a)", B, n, q)
        zsize[q] = 2 * int(u.sum())
        predall |= u
        d = st.q[q]
        if d is not None and 1 in d["usizes"]:
            assert zsize[q] == 0, ("U-piece of one element", B, n, q)
    assert np.array_equal(bad, predall), ("M2 (a)", B, n)
    d11 = st.q[11]
    if d11 is not None and len(d11["levels"]) == 2:
        assert later11 == 0, ("A3", B, n)
    s11, s13, s17, s19 = (st.struct(q) for q in (11, 13, 17, 19))
    in11 = d11 is not None and s11 == ((11,) + (1,) * 10, ())
    T11 = set(d11["T"][0]) if in11 else None
    d13 = st.q[13]
    in13 = d13 is not None and s13 == ((9,) + (1,) * 12, ())
    T13 = set(d13["T"][0]) if in13 else None
    S3, S5, S7 = (set(st.S[p]) for p in (3, 5, 7))
    v = in11 and S3 <= T11 and S5 <= T11
    vi = in13 and S3 <= T13 and S5 <= T13
    assert zsize[17] <= 20 and (zsize[17] == 20) == (s17 == ((5,) + (1,) * 16, ())), ("Z17", B, n)
    assert (zsize[17] == 18) == (s17 == ((3, 3) + (1,) * 15, ())), ("Z17 18", B, n)
    assert zsize[17] in (20, 18) or zsize[17] <= 12, ("Z17 12", B, n)
    assert (zsize[19] == 6) == (s19 == ((3,) + (1,) * 18, ())), ("Z19", B, n)
    assert (zsize[19] == 4) == (s19 == ((1,) * 19, (2,))), ("Z19 4", B, n)
    assert zsize[19] in (6, 4, 0), ("Z19 0", B, n)
    assert zsize[11] <= 1020 and zsize[13] <= 278, ("Z0", B, n)
    if st.disjoint:
        assert zsize[11] <= 994 and (zsize[11] == 994) == bool(v) and (v or zsize[11] <= 944), ("Z11", B, n)
        assert zsize[13] <= 272 and (zsize[13] == 272) == bool(vi) and (vi or zsize[13] <= 258), ("Z13", B, n)
    assert count <= 248462, ("REFUTATION: more than 248462", B, n, count)
    Pi = [q for q in (11, 13, 17, 19) if n % q == 0]
    tq = {11: 994, 13: 272, 17: 20, 19: 6}
    assert count <= 247170 + sum(tq[q] for q in Pi), ("Proposition 4", B, n, count)
    if not st.disjoint:
        assert count <= 247556, ("Proposition 5: more than 247556", B, n, count)
    vii = s17 == ((5,) + (1,) * 16, ())
    viii = s19 == ((3,) + (1,) * 18, ())
    d17 = 0 if vii else (1 if s17 == ((3, 3) + (1,) * 15, ()) else None)
    d19 = 0 if viii else (1 if s19 == ((1,) * 19, (2,)) else None)
    applies = st.disjoint and v and vi and d17 is not None and d19 is not None
    tup = None
    if applies:
        c = len(T11 & T13) - 6
        Y19 = set(st.q[19]["T"][0]) if d19 == 0 else set(st.q[19]["U"][0])
        cp = len((Y19 & T11) - S3 - S5)
        want = 248462 - 2 * d17 - 2 * d19 - c * (c + 1) - 2 * cp
        assert count == want, ("T3 (1) / Theorem 2 formula", B, n, count, want, (d17, d19, c, cp))
        tup = (d17, d19, c, cp)
        ten = tup == (0, 0, 0, 0)
    else:
        assert count <= 248456, ("T3 (2): more than 248456", B, n, count)
        ten = False
    assert (count == 248462) == ten, ("Theorem 2", B, n, count)
    return dict(count=count, zsize=zsize, fsize=fsize, tup=tup, disjoint=st.disjoint, st=st,
                structs={q: st.struct(q) for q in (11, 13, 17, 19)}, per={d: 2 * len(s) for d, s in per.items()})
