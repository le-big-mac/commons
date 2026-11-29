"""makes test15r.py from test15b.py: the assertions for the statements added after the three referees' reports
(Proposition B', Remark 3', Proposition 4, Corollary 5, Remark S') and four more families (h57, eq2, r1131, s2)."""
s = open('test15b.py').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:60]
    s = s.replace(old, new)
rep("from tables15 import T5_15, T5_14, T5_9, T7_15, T7_14, T11_15, T11_14, T13_15, T13_14, ROW\n",
    "from tables15 import T5_15, T5_14, T5_9, T7_15, T7_14, T11_15, T11_14, T13_15, T13_14, ROW\nfrom tables15r import ROWR\n")
rep("""    assert 2 * int(N.sum()) <= 1204
    j0, split, parts = split3(B, n)
    assert cnt <= ROW[split] and cnt <= 4654, ('row', split, B, n, cnt)
""", """    Ncnt = 2 * int(N.sum())
    assert Ncnt <= 1204
    top4 = heavy5 and heavy7 and has(11, H11) and has(13, H13)
    assert Ncnt <= 1202 and (Ncnt == 1202) == top4 and (top4 or Ncnt <= 1200) and (heavy5 or Ncnt <= 1036), ("Proposition B'", B, n, Ncnt)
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
""")
rep("""        assert (y7 == 20) == apart and (apart or y7 <= 18), ('(E7) fine', B, n, y7)
""", """        assert (y7 == 20) == apart and (apart or y7 <= 18), ('(E7) fine', B, n, y7)
        assert apart or y7 == 0, ('Proposition 4 (a)', B, n, y7)
        assert cnt == 4608 + n11 + n13 + y11 + 20 * apart, ('Proposition 4 (c)', B, n, cnt, n11, n13, y11, apart)
        bump('formula_checked'); st.setdefault('counts_i_ii_iii', {}); st['counts_i_ii_iii'][str(cnt)] = st['counts_i_ii_iii'].get(str(cnt), 0) + 1
""")
rep("""    cond = cond and apart
""", """    cond = cond and apart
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
""")
rep("MODS = {'nbr':", '''def others(cols, f, S5, S7, pheavy=0.9):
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
        'nbr':''')
rep("    elif mode == 'nbr': analyse15(gen_nbr(n), n)\n",
    "    elif mode == 'nbr': analyse15(gen_nbr(n), n)\n    elif mode == 'h57': analyse15(gen_h57(n), n)\n    elif mode == 'eq2': analyse15(gen_eq2(n), n)\n    elif mode == 'r1131': analyse15(gen_r1131(n), n)\n    elif mode == 's2': analyse15(gen_s2(n), n)\n")
open('test15r.py', 'w').write(s)
print('test15r.py written')
