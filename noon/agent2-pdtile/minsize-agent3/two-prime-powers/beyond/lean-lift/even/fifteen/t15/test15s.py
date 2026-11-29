"""Exact tests for the fifteen-element text (role T15).  usage: test15.py MODE SEED SECONDS
Every multiset is taken through all signings with first sign +; "bad at d" from the definition (lib15.badvecs).
Counts printed are of half the signings unless the name says "full"; assertions compare doubled numbers."""
import sys, time, random, json
import numpy as np
from lib15 import *
from tables15 import T5_15, T5_14, T5_9, T7_15, T7_14, T11_15, T11_14, T13_15, T13_14, ROW
from tables15r import ROWR
mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed)
st = {}
def bump(k, v=1): st[k] = st.get(k, 0) + v
def mx(k, v): st[k] = max(st.get(k, 0), v)
def OR(vs, H):
    out = np.zeros(H, bool)
    for v in vs: out |= v
    return out
def b5(T, fulls, m):
    """the table's number for one level of 5 (0 if a full group has sizes of both parities)"""
    gs = tuple(sorted(s for s, R, _ in fulls))
    if any(len({r % 2 for r in g}) > 1 for g in gs): return 0
    return T[(gs, m - sum(sum(g) for g in gs))]
def firstlive(lv):
    return min(lv) if lv else None
def common(B, n, divs):
    m = len(B); H = 1 << (m - 1)
    bv = badvecs(B, n, divs); fac = {e: factor(e) for e in divs}
    lv = {q: live(B, n, q) for q in factor(n) if q >= 5}
    Nq = {q: np.zeros(H, bool) for q in (5, 7, 11, 13)}
    for e in divs:
        if e % 3 and e > 1 and all(a in lv[p] for p, a in fac[e].items()): Nq[max(fac[e])] |= bv[e]
    N = OR((bv[e] for e in divs if e % 3), H)
    assert (N == (bv[1] | OR(Nq.values(), H))).all(), ('step-down', B, n)
    def has(q, S): return q in lv and any((s, R) == S for i in lv[q] for s, R, _ in lv[q][i])
    return m, H, bv, fac, lv, Nq, N, has
def levelbound(lv, q, T):
    """the table's number for the first live level of q (least over its full groups)"""
    i = firstlive(lv.get(q, {}))
    if i is None: return 0
    return min(T[(s, R)] for s, R, _ in lv[q][i])
ONES = lambda k: (1,) * k
H5 = ((11, 1, 1, 1, 1), 0); H7 = ((9,) + ONES(6), 0); H11 = ((5,) + ONES(10), 0); H13 = ((3,) + ONES(12), 0)
def analyse15(B, n, d2=False):
    divs = divisors(n)
    m, H, bv, fac, lv, Nq, N, has = common(B, n, divs)
    assert not bv[1].any()
    bad = OR(bv.values(), H); cnt = 2 * int(bad.sum())
    n5, n7, n11, n13 = (2 * int(Nq[q].sum()) for q in (5, 7, 11, 13))
    heavy5, heavy7 = has(5, H5), has(7, H7)
    # (B5): one level only, the table, 924 iff heavy, else at most 756
    lev5 = [i for i in lv.get(5, {}) if bv[5 ** i].any()]
    assert len(lev5) <= 1, ('two pure levels of 5', B, n)
    for i in lv.get(5, {}): assert 2 * int(bv[5 ** i].sum()) <= b5(T5_15, lv[5][i], m), ('pure 5 table', B, n, i)
    assert n5 <= 924 and (n5 == 924) == heavy5 and (heavy5 or n5 <= 756), ('(B5)', B, n, n5)
    # (B7)
    assert n7 <= levelbound(lv, 7, T7_15), ('(B7) table', B, n, n7)
    assert n7 <= 254 and (heavy7 or n7 <= 210) and (not heavy5 or n7 <= 252), ('(B7)', B, n, n7)
    if heavy7: assert n7 in (252, 254), ('(B7) heavy', B, n, n7)
    for q in (7, 11, 13):   # a later live level adds nothing
        ls = sorted(lv.get(q, {}))
        for i in ls[1:]:
            bump('second_live_levels_of_%d' % q)
            for e in divs:
                if e % 3 and max(fac[e], default=1) == q and fac[e][q] == i and all(a in lv[p] for p, a in fac[e].items()): assert not bv[e].any(), ('later level', q, B, n)
    # (B11), (B13)
    assert n11 <= levelbound(lv, 11, T11_15) and n11 <= 20 and (n11 == 20) == has(11, H11) and (n11 == 20 or n11 <= 18), ('(B11)', B, n, n11)
    assert n13 <= levelbound(lv, 13, T13_15) and n13 <= 6 and (n13 == 6) == has(13, H13) and (n13 == 6 or n13 <= 4), ('(B13)', B, n, n13)
    Ncnt = 2 * int(N.sum())
    assert Ncnt <= 1204
    top4 = heavy5 and heavy7 and has(11, H11) and has(13, H13)
    assert Ncnt <= 1202 and (Ncnt == 1202) == top4 and (top4 or Ncnt <= 1200) and (heavy5 or Ncnt <= 1034), ("Proposition B' with 1034", B, n, Ncnt)
    if not heavy5: bump('not_heavy5'); mx('max_N_not_heavy5', Ncnt); bump('N_1034_not_heavy5', Ncnt == 1034)
    bump('N_1202', Ncnt == 1202); bump('heavy_at_all_four', top4)
    SUM = signs(m).sum(1)
    for q in (5, 7, 11, 13):   # sums: on N_11, N_13 always; on N_5 when heavy at 5; on N_7 when heavy at 5 and at 7
        if q in (11, 13) or (q == 5 and heavy5) or (q == 7 and heavy5 and heavy7):
            assert (np.abs(SUM[Nq[q]]) == q).all(), ('sums', q, B, n)
    def out_congruent(q, k):
        for i in lv.get(q, {}):
            for sz, R, pp in lv[q][i]:
                if sz == ONES(q) and R == k:
                    inside = {x for p in pp for x in p}; out = [x for x in range(m) if x not in inside]
                    if len({B[x] % q ** i for x in out}) == 1: return True
        return False
    n13four = out_congruent(13, 2)
    assert n13 == (6 if has(13, H13) else 4 if n13four else 0), ('N_13 exact', B, n, n13)
    h1133 = has(11, ((3, 3) + ONES(9), 0))
    assert (n11 == 18) == h1133, ('N_11 = 18', B, n, n11)
    c254 = False
    if heavy7:
        for i in lv[7]:
            for sz, R, pp in lv[7][i]:
                if (sz, R) == H7: T7 = pp[0]; S7x = [p[0] for p in pp[1:]]
        A = T7 + [S7x[0]]
        for k in range(1, vp(n, 5) + 1):
            if len({B[x] % 5 ** k for x in S7x}) != 1: continue
            gr = classes(B, A, 5 ** (k - 1)); szs = sorted(sorted(len(c) for c in classes(B, g, 5 ** k).values()) for g in gr.values())
            if szs == [[2, 2, 2, 2, 2]] or szs == [[1, 1, 1, 1, 1], [1, 1, 1, 1, 1]]:
                c254 = True; kind254 = 'first' if len(szs) == 1 else 'second'
    assert (n7 == 254) == c254, ("Remark 3' iff", B, n, n7)
    bump('heavy5_and_heavy7', heavy5 and heavy7)
    if heavy5 and heavy7: mx('max_N7_heavy5_heavy7', n7)
    if n7 == 254:
        assert n5 <= 96 and Ncnt <= 376 and (kind254 == 'first' or n5 == 0), ("Remark 3' bounds", B, n, n5, Ncnt)
        mx('max_N_with_N7_254', Ncnt); bump('N7_254_kind_' + kind254); bump('N5_96_with_N7_254', n5 == 96)
    j0, split, parts = split3(B, n)
    assert cnt <= ROW[split] and cnt <= 4654, ('row', split, B, n, cnt)
    assert cnt <= ROWR[split], ("Remark S' row", split, B, n, cnt)
    rr = st.setdefault('rows_r', {}); kk = str(split).replace(' ', '').replace(',)', ')'); e2 = rr.setdefault(kk, [0, 0, ROWR[split], 0]); e2[0] += 1; e2[1] = max(e2[1], cnt); e2[3] += (cnt == ROWR[split])
    if j0 is not None and len(split) == 2:
        IIv = OR((bv[d] for d in divs if vp(d, 3) == j0), H)
        assert not (IIv & ~N).any(), ('II inside N', B, n); bump('two_class'); bump('two_class_II_nonempty', bool(IIv.any()))
    if split == (11, 3, 1):
        IIc = 2 * int(OR((bv[d] for d in divs if vp(d, 3) == j0), H).sum())
        assert cnt <= 3992 and (heavy5 or cnt <= 3832) and (not heavy5 or IIc <= 2790), ('row (11,3,1)', B, n, cnt, IIc)
        bump('split_11_3_1'); bump('with_3992', cnt == 3992)
        if heavy5: mx('max_II_11_3_1_heavy5', IIc)
        else: mx('max_count_11_3_1_not_heavy5', cnt)
    if split != (13, 1, 1): assert cnt <= 4158, ('other split', B, n, cnt)
    mx('max_count', cnt); mx('max_N5', n5); mx('max_N7', n7); mx('max_N11', n11); mx('max_N13', n13); mx('max_N', 2 * int(N.sum()))
    bump('heavy5', heavy5); bump('heavy7', heavy7); bump('N7_254', n7 == 254); bump('N11_20', n11 == 20); bump('N13_6', n13 == 6)
    bs = st.setdefault('by_split', {}); k = str(split).replace(' ', ''); e_ = bs.setdefault(k, [0, 0]); e_[0] += 1; e_[1] = max(e_[1], cnt)
    if n7 == 254: mx('max_count_with_N7_254', cnt); mx('max_N5_with_N7_254', n5)
    if split != (13, 1, 1): mx('max_count_other_split', cnt); return cnt
    bump('split_13_1_1')
    C, u1, u2 = parts[0], parts[1][0], parts[2][0]
    X = bv[3 ** j0]; assert 2 * int(X.sum()) == 3432, ('X', B, n)
    for d in divs:
        j = vp(d, 3)
        if j > j0: assert not bv[d].any(), ('(D1) above', B, n, d)
        elif 0 < j < j0: assert not (bv[d] & ~bv[d // 3 ** j]).any(), ('(D1) below', B, n, d)
    Y = OR((bv[d] for d in divs if vp(d, 3) == j0 and d > 3 ** j0), H) & ~X
    assert (bad == (X | N | Y)).all(), ('(D3)', B, n)
    Didx = [i for i in range(m) if i != u2]; D = [B[i] for i in Didx]
    lvD = {q: live(D, n, q) for q in factor(n) if q >= 5}
    Yq = {q: np.zeros(H, bool) for q in (5, 7, 11, 13)}
    diff = (B[u1] - B[u2]) % n
    for e in divs:
        if e % 3 and e > 1 and diff % e == 0 and all(a in lvD[p] for p, a in fac[e].items()): Yq[max(fac[e])] |= bv[3 ** j0 * e] & ~X
    assert (Y == OR(Yq.values(), H)).all(), ('Y = union of Y_q', B, n)
    y5, y7, y11, y13 = (2 * int(Yq[q].sum()) for q in (5, 7, 11, 13))
    assert y5 <= 32 and y7 <= 20 and y11 <= 2 and y13 == 0, ('Y_q', B, n, y5, y7, y11, y13)
    NY = 2 * int((N | Y).sum())
    assert NY <= 1222, ('N + Y', B, n, NY)
    if heavy5:
        assert y5 == 0 and n11 + y11 <= 20 and n7 + y7 <= 272, ('(E) heavy at 5', B, n, y5, n11, y11, n7, y7)
        assert y11 == 0 or n11 == 0, ('(E11) strict', B, n, n11, y11)
        bump('heavy5_with_Y11', y11 > 0)
    else:
        assert n5 + y5 + n7 + y7 + n11 + y11 + n13 <= 1090 and cnt <= 4522, ('(E) not heavy at 5', B, n)
    # Theorem 2
    def singles(q, S):
        for i in lv[q]:
            for s, R, pp in lv[q][i]:
                if (s, R) == S: return {p[0] for p in pp if len(p) == 1}
    if heavy7:
        S7h = singles(7, H7)
        assert y7 == 0 or not ({u1, u2} & S7h), ('(E7) unless', B, n)
        bump('heavy7_u_in_S7', bool({u1, u2} & S7h))
    cond = heavy5 and heavy7 and has(11, H11) and has(13, H13)
    apart = False
    if heavy5 and heavy7:
        S5, S7 = singles(5, H5), singles(7, H7); apart = not (S5 & S7) and not ({u1, u2} & (S5 | S7))
        # (E7) finer: Y_7 has 20 iff apart, under (13,1,1), heavy at 5 and at 7
        assert (y7 == 20) == apart and (apart or y7 <= 18), ('(E7) fine', B, n, y7)
        assert apart or y7 == 0, ('Proposition 4 (a)', B, n, y7)
        assert cnt == 4608 + n11 + n13 + y11 + 20 * apart, ('Proposition 4 (c)', B, n, cnt, n11, n13, y11, apart)
        bump('formula_checked'); st.setdefault('counts_i_ii_iii', {}); st['counts_i_ii_iii'][str(cnt)] = st['counts_i_ii_iii'].get(str(cnt), 0) + 1
        bump('heavy5_heavy7'); bump('heavy5_heavy7_apart', apart)
    cond = cond and apart
    big = heavy5 and heavy7 and apart
    assert cnt <= 4634 or big, ('Proposition 4 (b)', B, n, cnt)
    if heavy5 and not heavy7:
        assert cnt <= 4612, ('4612', B, n, cnt); mx('max_count_heavy5_not_heavy7', cnt)
    if heavy5 and heavy7 and not apart: mx('max_count_heavy_both_not_vi', cnt)
    c4652 = big and ((has(13, H13) and h1133) or (has(11, H11) and n13four))
    assert (cnt == 4652) == c4652, ('Corollary 5', B, n, cnt)
    bump('with_4652', cnt == 4652); bump('with_4652_first_kind', cnt == 4652 and h1133); bump('with_4652_second_kind', cnt == 4652 and not h1133)
    bump('with_4650', cnt == 4650); bump('big_with_Y11', big and y11 == 2)
    if heavy5: assert (np.abs(SUM[Yq[11]]) == 3).all(), ('sums of Y_11', B, n)
    if n7 == 254: assert cnt <= 3862, ("Remark 3' count", B, n, cnt)
    if not heavy5: assert cnt <= 4520, ('4520', B, n, cnt)
    assert (cnt == 4654) == cond and (cond or cnt <= 4652), ('Theorem 2', B, n, cnt)
    bump('with_i_to_vi', cond); bump('with_4654', cnt == 4654)
    bump('Y7_20_heavy7' if heavy7 else 'Y7_20_not_heavy7', y7 == 20); bump('Y11_2', y11 == 2); bump('Y5_32', y5 == 32); bump('Y5_30', y5 == 30)
    bump('Y_nonempty', bool(Y.any())); mx('max_Y5', y5); mx('max_Y7', y7); mx('max_Y11', y11); mx('max_NY', NY)
    if not cond: mx('max_count_13_1_1_without_i_to_vi', cnt)
    if not heavy5: mx('max_count_13_1_1_not_heavy5', cnt)
    if d2:
        A = signs(m)
        for e in divs:
            if e % 3 == 0 or e == 1: continue
            v = bv[3 ** j0 * e]; ix = np.nonzero(v)[0]
            M = Mmat(D, e).astype(float); AD = signs(m - 1)
            nD = 2 * int((~np.any(AD @ M, axis=1)).sum()) if M.shape[1] else 2 * len(AD)
            if diff % e: assert len(ix) == 0, ('(D2) e does not divide', B, n, e); continue
            E = A[ix]
            assert (E[:, u1] == E[:, u2]).all(), ('(D2) signs', B, n, e)
            Eta = E[:, Didx].copy(); Eta[:, Didx.index(u1)] *= -1
            if M.shape[1]: assert not np.any(Eta @ M), ('(D2) forward', B, n, e)
            assert 2 * len(ix) == nD, ('(D2) count', B, n, e, 2 * len(ix), nD)
            bump('D2_pairs_checked'); bump('D2_pairs_nonempty', len(ix) > 0)
    return cnt
def analyse14(B, n):
    divs = [e for e in divisors(n) if e % 3]
    m, H, bv, fac, lv, Nq, N, has = common(B, n, divs)
    F0 = bv[1]
    p5, p7, p11, p13 = (2 * int((Nq[q] & ~F0).sum()) for q in (5, 7, 11, 13))
    lev5 = [i for i in lv.get(5, {}) if (bv[5 ** i] & ~F0).any()]
    assert len(lev5) <= 1, ('fourteen: two pure levels of 5', B, n)
    for i in lv.get(5, {}): assert 2 * int((bv[5 ** i] & ~F0).sum()) <= b5(T5_14, lv[5][i], m), ('fourteen: pure 5 table', B, n, i)
    assert p5 <= 32 and p7 <= 20 and p7 <= levelbound(lv, 7, T7_14) and p11 <= 2 and p11 <= levelbound(lv, 11, T11_14) and p13 == 0, ('Lemma C14', B, n, p5, p7, p11, p13)
    for q in (7,):
        ls = sorted(lv.get(q, {}))
        for i in ls[1:]:
            bump('second_live_levels_of_7')
            for e in divs:
                if max(fac[e], default=1) == q and fac[e][q] == i and all(a in lv[p] for p, a in fac[e].items()): assert not (bv[e] & ~F0).any(), ('fourteen later level', B, n)
    mx('max_N5p', p5); mx('max_N7p', p7); mx('max_N11p', p11); mx('max_Nprime', 2 * int((N & ~F0).sum()))
    bump('N5p_32', p5 == 32); bump('N5p_30', p5 == 30); bump('N7p_20', p7 == 20); bump('N11p_2', p11 == 2)
    if p7 == 20: bump('N7p_20_with_' + ('8_1' if has(7, ((8,) + ONES(6), 0)) else '5_4' if has(7, ((5, 4) + ONES(5), 0)) else 'other'))
def analyse_small(B, n):
    m = len(B); divs = [e for e in divisors(n) if set(factor(e)) <= {5}]
    bv = badvecs(B, n, divs); lv = live(B, n, 5); H = 1 << (m - 1)
    P5 = OR((bv[e] for e in divs if e > 1), H); h = 2 * int(P5.sum())
    lev = [i for i in lv if bv[5 ** i].any()]; assert len(lev) <= 1
    for i in lv: assert 2 * int(bv[5 ** i].sum()) <= b5(T5_9, lv[i], m), ('nine: table', B, n)
    top = any((s, R) == ((5, 1, 1, 1, 1), 0) for i in lv for s, R, _ in lv[i])
    assert h <= 20 and (h == 20) == top and (top or h <= 18), ('Lemma A9', B, n, h)
    mx('max_nine', h); bump('nine_20', h == 20); bump('nine_nonempty', h > 0)
# ------------------------------------------------------------------ generators
def place(p, a, groups, order):
    """groups: list of lists of class sizes (as given, in this order along `order`); the rest goes to another group"""
    chunks = []; pos = 0
    for g in groups:
        cl = []
        for r in g: cl.append(order[pos:pos + r]); pos += r
        chunks.append(cl)
    rest = order[pos:]; res = {}
    if len(groups) == 1 and not rest:
        lev = rng.randint(0, a - 1); digs = rng.sample(range(p), len(chunks[0]))
        for part, dg in zip(chunks[0], digs):
            o = tree_digits(rng, part, p, a, lev + 1, 0.6) if (lev + 1 < a and len(part) > 1 and rng.random() < 0.4) else {i: 0 for i in part}
            for i in part: res[i] = dg * p ** lev + o[i]
        return res
    if a < 2: return tree_digits(rng, order, p, a, 0, 0.6)
    gd = rng.sample(range(p), len(groups) + 1)
    for gi, cl in enumerate(chunks):
        digs = rng.sample(range(p), len(cl))
        for part, dg in zip(cl, digs):
            for i in part: res[i] = gd[gi] + p * dg
    o = tree_digits(rng, rest, p, a, 1, 0.7) if rng.random() < 0.6 else {i: 0 for i in rest}
    for i in rest: res[i] = gd[-1] + o[i]
    return res
def assemble(cols, n, m):
    ps = list(cols); f = factor(n); mods = [p ** f[p] for p in ps]
    sh = rng.randrange(n)
    return [(crt([cols[p][i] for p in ps], mods) + sh) % n for i in range(m)]
L5 = [[[11, 1, 1, 1, 1]]] * 8 + [[[9, 3, 1, 1, 1]], [[7, 5, 1, 1, 1]], [[9, 1, 1, 1, 1]], [[5, 4, 2, 2, 2]], [[3, 4, 4, 2, 2]], [[7, 2, 2, 2, 2]], [[2, 10, 1, 1, 1]], [[3, 3, 3, 3, 3]], [[1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1]], [[1, 1, 1, 1, 1], [2, 2, 2, 2, 2]], [[6, 1, 1, 1, 1], [1, 1, 1, 1, 1]], [[1, 1, 1, 1, 1]]]
L7 = [[[9] + [1] * 6]] * 8 + [[[7, 3] + [1] * 5], [[5, 5] + [1] * 5], [[6, 4] + [1] * 5], [[7] + [1] * 6], [[1] * 7], [[3] + [2] * 6], [[5, 3, 3] + [1] * 4], [[2] + [1] * 6, [1] * 7]]
L11 = [[[5] + [1] * 10]] * 5 + [[[3, 3] + [1] * 9], [[1] * 11], [[3] + [1] * 10], [[2, 4] + [1] * 9]]
L13 = [[[3] + [1] * 12]] * 4 + [[[1] * 13], [[2, 2] + [1] * 11]]
def gen_main(n, eq=False):
    m = 15; f = factor(n); pi = rng.sample(range(m), m); u = pi[0:2]; cols = {}
    apart = rng.random() < (0.75 if eq else 0.5)
    def order(tail):
        head = [i for i in range(m) if i not in tail and i not in u]; rng.shuffle(head)
        if rng.random() < (0.97 if eq else 0.8): return u + head + tail
        o = u + head; rng.shuffle(o); return o + tail
    for p in f:
        a = f[p]
        if p == 3: cols[p] = place(3, a, [[13, 1, 1]], [i for i in range(m) if i not in u] + u); continue
        lay = {5: L5, 7: L7, 11: L11, 13: L13}[p]
        g = lay[0] if (eq and rng.random() < 0.93) else rng.choice(lay)
        if rng.random() < (0.0 if eq else 0.12): cols[p] = tree_digits(rng, range(m), p, a, rng.randint(0, a - 1), 0.6); continue
        if apart and p == 5: tail = pi[2:6]
        elif apart and p == 7: tail = pi[6:12]
        else: tail = rng.sample([i for i in range(m) if i not in u], rng.choice([0, 4, 6])) if rng.random() < 0.7 else []
        if apart and eq and len(tail) > 0 and rng.random() < 0.15:  # move one single element onto another prime's
            tail = tail[:]; tail[0] = rng.choice(pi[0:12])
            if len(set(tail)) < len(tail): tail = pi[2:6] if p == 5 else pi[6:12] if p == 7 else []
        cols[p] = place(p, a, g, order(list(tail)))
    return assemble(cols, n, m)
def gen_h7(n):
    """heavy at 7 with the ten elements T_7 + b_0 laid at 5 as (2,2,2,2,2) or as two groups (1,1,1,1,1)"""
    m = 15; f = factor(n); pi = rng.sample(range(m), m); S7 = pi[0:6]; T7 = pi[6:15]; cols = {}
    cols[7] = place(7, f[7], [[9] + [1] * 6], T7 + S7)
    if f[5] >= 2 and rng.random() < 0.5: cols[5] = place(5, f[5], [[6, 1, 1, 1, 1], [1, 1, 1, 1, 1]], S7 + T7)
    else: cols[5] = place(5, f[5], [[7, 2, 2, 2, 2]], S7 + T7)
    if rng.random() < 0.3:
        i = rng.randrange(m); cols[5][i] = rng.randrange(5 ** f[5])
    for p in f:
        if p not in (5, 7):
            if p == 3 and rng.random() < 0.6:
                u = rng.sample(range(m), 2); cols[3] = place(3, f[3], [[13, 1, 1]], [i for i in range(m) if i not in u] + u)
            else: cols[p] = tree_digits(rng, range(m), p, f[p], rng.randint(0, f[p] - 1), 0.6)
    return assemble(cols, n, m)
def gen_y(n):
    """split (13,1,1) with u_1 = u_2 modulo the other primes; built for Y_5, Y_7 (both kinds) and Y_11"""
    m = 15; f = factor(n); pi = rng.sample(range(m), m); u = pi[0:2]; rest = pi[2:]; cols = {}
    cols[3] = place(3, f[3], [[13, 1, 1]], rest + u)
    kind = rng.choice(['y5', 'y5', 'y7b', 'y11a', 'y11b', 'y7a'])
    if kind == 'y5':
        g = rng.choice([[[5, 4, 2, 2, 2]], [[3, 4, 4, 2, 2]], [[7, 2, 2, 2, 2]], [[4, 2, 2, 2, 2]], [[6, 1, 1, 1, 1], [1, 1, 1, 1, 1]], [[2, 2, 2, 2, 2], [1, 1, 1, 1, 1]], [[4, 1, 1, 1, 1], [3, 1, 1, 1, 1]]])
        cols[5] = place(5, f[5], g, u + rest)
    elif kind == 'y7b' and 7 in f:   # D has (5,4,1^5) at 7; modulo 5 the class of four and one single element are a full group
        cols[7] = place(7, f[7], [[6, 4] + [1] * 5], u + rest); four = rest[4:8]
        cols[5] = place(5, f[5], [[11, 1, 1, 1, 1]], [i for i in pi if i not in four] + four)
    elif kind == 'y7a' and 7 in f:
        S7 = rest[7:13]; S5 = rest[0:4] if rng.random() < 0.7 else rng.sample(rest, 4)
        cols[7] = place(7, f[7], [[9] + [1] * 6], [i for i in pi if i not in S7] + S7)
        g = rng.choice([[[11, 1, 1, 1, 1]], [[11, 1, 1, 1, 1]], [[9, 3, 1, 1, 1]], [[9, 1, 1, 1, 1]]])
        cols[5] = place(5, f[5], g, [i for i in pi if i not in S5] + S5)
    elif kind in ('y11a', 'y11b') and 11 in f:
        if kind == 'y11a':   # u_1, u_2 in the class of five of 11; the other three and one single are a full group of 5
            cols[11] = place(11, f[11], [[5] + [1] * 10], u + rest); four = rest[0:3] + [u[0]]
            cols[5] = place(5, f[5], [[10, 2, 1, 1, 1]], [i for i in pi if i not in four and i != u[1]] + u + rest[0:3])
        else:                # u_1 a single element of 11 for D
            cols[11] = place(11, f[11], [[4, 2] + [1] * 9], rest[0:4] + u + rest[4:]); four = rest[0:4]
            cols[5] = place(5, f[5], [[11, 1, 1, 1, 1]], [i for i in pi if i not in four] + four)
    for p in f:
        if p not in cols:
            lay = {5: L5, 7: L7, 11: L11, 13: L13}[p]
            cols[p] = place(p, f[p], rng.choice(lay), u + rng.sample(rest, len(rest))) if rng.random() < 0.7 else tree_digits(rng, range(m), p, f[p], rng.randint(0, f[p] - 1), 0.6)
    return assemble(cols, n, m)
def gen_other(n):
    """another 3-split built in, classes with trees below; the other primes by layout or tree"""
    m = 15; f = factor(n); cols = {}
    sp = rng.choice([s for s in ROW if s != (13, 1, 1) and len(s) > 1]); o = rng.sample(range(m), m)
    lev = rng.randint(0, f[3] - 1); res = {}; pos = 0; digs = rng.sample(range(3), len(sp))
    for r, dg in zip(sp, digs):
        part = o[pos:pos + r]; pos += r
        t = tree_digits(rng, part, 3, f[3], lev + 1, 0.6) if lev + 1 < f[3] else {i: 0 for i in part}
        for i in part: res[i] = dg * 3 ** lev + t[i]
    cols[3] = res
    for p in f:
        if p == 3: continue
        lay = {5: L5, 7: L7, 11: L11, 13: L13}[p]
        cols[p] = place(p, f[p], rng.choice(lay), rng.sample(range(m), m)) if rng.random() < 0.6 else tree_digits(rng, range(m), p, f[p], rng.randint(0, f[p] - 1), 0.6)
    return assemble(cols, n, m)
C5 = [[[4, 4, 2, 2, 2]], [[6, 2, 2, 2, 2]], [[4, 2, 2, 2, 2]], [[2, 2, 2, 2, 2]], [[5, 1, 1, 1, 1], [1, 1, 1, 1, 1]], [[3, 3, 1, 1, 1], [1, 1, 1, 1, 1]], [[3, 1, 1, 1, 1], [3, 1, 1, 1, 1]], [[1, 1, 1, 1, 1], [1, 1, 1, 1, 1]], [[10, 1, 1, 1, 1]], [[3, 1, 1, 1, 1], [1, 1, 1, 1, 1]]]
C7 = [[[8] + [1] * 6], [[5, 4] + [1] * 5], [[6, 3] + [1] * 5], [[4, 3, 3] + [1] * 4], [[2] * 7], [[1] * 7, [1] * 7], [[6] + [1] * 6], [[4] + [1] * 6], [[3] + [1] * 6], [[1] * 7]]
C11 = [[[4] + [1] * 10], [[3] + [1] * 10], [[1] * 11], [[2, 3] + [1] * 9]]
def gen14(n):
    m = 14; f = factor(n); cols = {}; pi = rng.sample(range(m), m)
    coord = rng.random() < 0.6
    if 7 in f and 5 in f and rng.random() < 0.15:   # (5,4,1^5) at 7; modulo 5 the class of four and one single element a full group
        cols[7] = place(7, f[7], [[5, 4] + [1] * 5], pi); four = pi[5:9]
        cols[5] = place(5, f[5], [[10, 1, 1, 1, 1]], [i for i in pi if i not in four] + four)
        for p in f:
            if p not in cols: cols[p] = tree_digits(rng, range(m), p, f[p], rng.randint(0, f[p] - 1), 0.6)
        return assemble(cols, n, m)
    for p in sorted(f, reverse=True):
        a = f[p]
        if p == 3 or (p == 13) or rng.random() < 0.15: cols[p] = tree_digits(rng, range(m), p, a, rng.randint(0, a - 1), 0.6); continue
        if p == 11: cols[p] = place(p, a, rng.choice(C11), pi); continue
        if p == 7: g7 = rng.choice(C7); cols[p] = place(p, a, g7, pi); big7 = g7; continue
        if p == 5 and coord and (7 in f or 11 in f):
            # the single elements of the larger prime congruent modulo 5, the rest spread
            if 7 in f and (11 not in f or rng.random() < 0.6):
                sizes = big7[0] if 'big7' in dir() else [8] + [1] * 6; k1 = sum(1 for r in sizes if r > 1); nbig = sum(r for r in sizes if r > 1)
            else: nbig = 4
            sing = pi[nbig:]; big = pi[:nbig]
            g = rng.choice([[len(sing) + 1, 1, 1, 1, 1], [len(sing) + 1, 1, 1, 1, 1], [len(sing), 1, 1, 1, 1], [len(sing) + 2, 1, 1, 1], [len(sing) + 1, 2, 1, 1, 1]])
            oo = sing + big; oo = oo[:sum(g)] + oo[sum(g):]
            cols[p] = place(p, a, [g], oo) if sum(g) <= m else place(p, a, rng.choice(C5), rng.sample(range(m), m)); continue
        cols[p] = place(p, a, rng.choice(C5), rng.sample(range(m), m))
    return assemble(cols, n, m)
def gen_small(n, m):
    f = factor(n)
    if rng.random() < 0.5 and m == 9:
        g = rng.choice([[[5, 1, 1, 1, 1]], [[3, 3, 1, 1, 1]], [[3, 1, 1, 1, 1]], [[1, 1, 1, 1, 1]], [[7, 1, 1]], [[4, 2, 1, 1, 1]]])
        cols = {5: place(5, f[5], g, rng.sample(range(m), m))}
        for p in f:
            if p != 5: cols[p] = tree_digits(rng, range(m), p, f[p], 0, 0.5)
        return assemble(cols, n, m)
    return random_tree_multiset(rng, m, n) if rng.random() < 0.7 else [rng.randrange(n) for _ in range(m)]
def gen_nbr(n):
    """a multiset of the family eq with one to three residues changed modulo one prime power each"""
    B = gen_main(n, True); f = factor(n)
    for _ in range(rng.choice([1, 1, 2, 3])):
        i = rng.randrange(15); p = rng.choice(list(f)); pa = p ** f[p]; co = n // pa; r = rng.randrange(pa)
        B[i] = (B[i] + co * (((r - B[i]) * pow(co, -1, pa)) % pa)) % n
    return B
def others(cols, f, S5, S7, pheavy=0.9):
    m = 15
    for p in f:
        if p in cols: continue
        lay = {5: L5, 7: L7, 11: L11, 13: L13}[p]
        g = lay[0] if rng.random() < pheavy else rng.choice(lay)
        if p == 5 and g == lay[0]: order = [i for i in range(m) if i not in S5] + list(S5)
        elif p == 7 and g == lay[0]: order = [i for i in range(m) if i not in S7] + list(S7)
        else: order = rng.sample(range(m), m)
        cols[p] = place(p, f[p], g, order)
def gen_h57(n):
    """heavy at 5 and at 7 together; the single elements of 5 inside T_7 in half of the cases, at random otherwise; one residue changed in three of ten"""
    m = 15; f = factor(n); pi = rng.sample(range(m), m); S7 = pi[0:6]; T7 = pi[6:15]; cols = {}
    S5 = rng.sample(T7, 4) if rng.random() < 0.5 else rng.sample(range(m), 4)
    cols[7] = place(7, f[7], [[9] + [1] * 6], T7 + S7)
    cols[5] = place(5, f[5], [[11, 1, 1, 1, 1]], [i for i in range(m) if i not in S5] + S5)
    if rng.random() < 0.3:
        p = rng.choice([5, 7]); i = rng.randrange(m); cols[p][i] = rng.randrange(p ** f[p])
    for p in f:
        if p in (5, 7): continue
        if p == 3 and rng.random() < 0.6:
            u = rng.sample(range(m), 2); cols[3] = place(3, f[3], [[13, 1, 1]], [i for i in range(m) if i not in u] + u)
        elif p in (11, 13) and rng.random() < 0.6: cols[p] = place(p, f[p], rng.choice({11: L11, 13: L13}[p]), rng.sample(range(m), m))
        else: cols[p] = tree_digits(rng, range(m), p, f[p], rng.randint(0, f[p] - 1), 0.6)
    return assemble(cols, n, m)
L11B = [[[5] + [1] * 10]] * 3 + [[[3, 3] + [1] * 9]] * 3 + [[[3] + [1] * 10], [[1] * 11], 'y11', 'y11', [[2, 4] + [1] * 9]]
L13B = [[[3] + [1] * 12]] * 3 + [[[1] * 13]] * 3 + [[[2, 2] + [1] * 11]]
def gen_eq2(n):
    """(i), (ii), (iii) built in, the single elements apart in three quarters of the cases; at 11 and 13 layouts from lists made for Proposition 4 and Corollary 5"""
    m = 15; f = factor(n); pi = rng.sample(range(m), m); u = pi[0:2]; cols = {}
    if rng.random() < 0.75: S5, S7 = pi[2:6], pi[6:12]
    else: S5 = rng.sample(range(m), 4); S7 = rng.sample(range(m), 6)
    cols[3] = place(3, f[3], [[13, 1, 1]], [i for i in range(m) if i not in u] + u)
    cols[5] = place(5, f[5], [[11, 1, 1, 1, 1]], [i for i in range(m) if i not in S5] + list(S5))
    cols[7] = place(7, f[7], [[9] + [1] * 6], [i for i in range(m) if i not in S7] + list(S7))
    for p in f:
        if p == 11:
            g = rng.choice(L11B)
            if g == 'y11' and (set(S5) & set(u)): g = [[5] + [1] * 10]
            if g == 'y11':   # the class of four is S_5, the class of two is u_1, u_2
                rest = [i for i in range(m) if i not in S5 and i not in u]; rng.shuffle(rest)
                cols[11] = place(11, f[11], [[4, 2] + [1] * 9], list(S5) + u + rest)
            else: cols[11] = place(11, f[11], g, rng.sample(range(m), m))
        elif p == 13: cols[13] = place(13, f[13], rng.choice(L13B), rng.sample(range(m), m))
    return assemble(cols, n, m)
def gen_r1131(n):
    """3-split (11,3,1) built in, the other primes as in the family eq (the heavy layouts in nine cases of ten each, the single elements of 5 and 7 apart in four of five)"""
    m = 15; f = factor(n); pi = rng.sample(range(m), m); cols = {}
    S5, S7 = (pi[2:6], pi[6:12]) if rng.random() < 0.8 else (rng.sample(range(m), 4), rng.sample(range(m), 6))
    if rng.random() < 0.5:   # the class of three inside T_7 and outside S_5 (then the twelve elements C_11 + u can have six signings of N')
        five = [i for i in range(m) if i not in S5 and i not in S7]; c3 = rng.sample(five, 3) if len(five) >= 3 else rng.sample(range(m), 3)
        u = rng.choice([i for i in range(m) if i not in c3]); c11 = [i for i in range(m) if i not in c3 and i != u]
        cols[3] = place(3, f[3], [[11, 3, 1]], c11 + c3 + [u])
    else: cols[3] = place(3, f[3], [[11, 3, 1]], rng.sample(range(m), m))
    others(cols, f, S5, S7)
    return assemble(cols, n, m)
def gen_s2(n):
    """the splits (15), (14,1), (12,2,1), (7,7,1) and the six with two classes, the other primes as in the family eq"""
    m = 15; f = factor(n); pi = rng.sample(range(m), m); cols = {}
    S5, S7 = (pi[2:6], pi[6:12]) if rng.random() < 0.8 else (rng.sample(range(m), 4), rng.sample(range(m), 6))
    if 3 in f:
        sp = rng.choice([(15,), (14, 1), (12, 2, 1), (7, 7, 1), (13, 2), (12, 3), (11, 4), (10, 5), (9, 6), (8, 7)])
        cols[3] = {i: 0 for i in range(m)} if sp == (15,) else place(3, f[3], [list(sp)], rng.sample(range(m), m))
    others(cols, f, S5, S7)
    return assemble(cols, n, m)
MODS = {'h57': [35, 105, 175, 245, 525, 315, 1155, 5005, 15015], 'eq2': [15015] * 3 + [195195] * 3 + [165165] * 2,
        'r1131': [15015] * 5 + [45045, 3465, 1155, 105], 's2': [15015] * 3 + [45045] * 3 + [135135, 5005, 3465, 315],
        'nbr': [15015] * 5 + [45045, 75075, 105105], 'eq': [15015] * 6 + [45045, 75075, 105105], 'main': [15015] * 4 + [105, 315, 525, 735, 1155, 1365, 5005 * 3, 3465, 45045],
        'h7': [105, 105, 525, 315, 1575, 1155], 'y': [1155] * 3 + [105, 525, 165, 825, 15015, 3465, 5775],
        'other': [45, 135, 105, 315, 945, 1155, 3465, 495, 1485, 15015, 4095, 225, 675],
        'tree': [15, 45, 75, 105, 135, 165, 195, 225, 315, 375, 525, 735, 1155, 1365, 15015, 5005, 3465], 'unif': [15, 45, 75, 105, 135, 225],
        'c14': [35, 175, 245, 385, 55, 275, 1925, 5005, 105, 525, 1155, 25, 125, 875, 715], 'c14tree': [35, 175, 245, 385, 55, 5005, 105, 25, 125, 5, 7, 77, 1155],
        'nine': [5, 25, 125, 625, 35, 175, 15, 75]}[mode]
t0 = time.time(); bymod = {}; count = 0; d2 = (len(sys.argv) > 4 and sys.argv[4] == 'd2')
while time.time() - t0 < secs:
    n = rng.choice(MODS)
    if mode == 'eq': analyse15(gen_main(n, True), n, d2)
    elif mode == 'main': analyse15(gen_main(n), n, d2)
    elif mode == 'nbr': analyse15(gen_nbr(n), n)
    elif mode == 'h57': analyse15(gen_h57(n), n)
    elif mode == 'eq2': analyse15(gen_eq2(n), n)
    elif mode == 'r1131': analyse15(gen_r1131(n), n)
    elif mode == 's2': analyse15(gen_s2(n), n)
    elif mode == 'h7': analyse15(gen_h7(n), n)
    elif mode == 'y': analyse15(gen_y(n), n, d2)
    elif mode == 'other': analyse15(gen_other(n), n)
    elif mode == 'tree': analyse15(random_tree_multiset(rng, 15, n), n)
    elif mode == 'unif': analyse15([rng.randrange(n) for _ in range(15)], n)
    elif mode == 'c14': analyse14(gen14(n), n)
    elif mode == 'c14tree': analyse14(random_tree_multiset(rng, 14, n) if rng.random() < 0.7 else [rng.randrange(n) for _ in range(14)], n)
    elif mode == 'nine': analyse_small(gen_small(n, 9), n)
    count += 1; bymod[n] = bymod.get(n, 0) + 1
st.update(mode=mode, seed=seed, seconds=round(time.time() - t0, 1), multisets=count, failures=0, by_modulus=bymod, d2=d2)
print(json.dumps(st, sort_keys=True))
