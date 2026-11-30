"""Makes test17r.py from test17.py: the assertions added after the three referees' reports, and more families."""
s = open('test17.py').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
rep('''    if not h5: assert cN <= 3796, (tag, 'N, not heavy at 5', cN, B, n)
''', '''    if not h5: assert cN <= 3796, (tag, 'N, not heavy at 5', cN, B, n)
    # ---- added after the reports: 3788 with its case of equality; the step; 932 exactly when
    s113 = any(R == 0 and s_ == (11, 3, 1, 1, 1) for i_, fulls in a.live.get(5, {}).items() for s_, R, _ in fulls)
    if not h5:
        assert cN <= 3788, (tag, 'N, not heavy at 5: 3788', cN, B, n)
        assert (cN == 3788) == bool(s113 and h7 and h11 and h13 and h17), (tag, 'N = 3788', cN, B, n)
        note('N, not heavy at 5', cN)
    if h7:
        l_, T7_, S7_ = h7
        i0 = next((i for i in range(1, vp(n, 5) + 1) if len({b % 5 ** i for b in B}) > 1), None)
        if i0 is not None and any(len(c) == 1 for c in classes(B, range(m), 5 ** i0).values()):
            assert val[7] == 924, (tag, 'the step', val[7], B, n); CNT['the step applied'] = CNT.get('the step applied', 0) + 1
        A_ = T7_ + [S7_[0]]; lA = live([B[i] for i in A_], n, 5); c932 = False
        if lA:
            i1 = min(lA); c932 = any(R == 0 and s_ == (4, 2, 2, 2, 2) for s_, R, _ in lA[i1]) and one_class(B, S7_, 5 ** i1)
        assert (val[7] == 932) == c932, (tag, '932 exactly when', val[7], c932, B, n)
        if c932: CNT['N_7 = 932'] = CNT.get('N_7 = 932', 0) + 1
    note('signings shared by N_7 and N_17', cnt(a.Nq[7] & a.Nq[17]))
''')
rep('''    assert total <= T.ROW[split] and total <= 17394, (tag, 'row', split, total, B, n)
''', '''    assert total <= T.ROW[split] and total <= 17394, (tag, 'row', split, total, B, n)
    assert total <= ROW2.get(split, T.ROW[split]), (tag, 'sharper row', split, total, B, n)
    for p_, bound_ in ((17, 17392), (13, 17374), (11, 17318), (7, 16400)):
        if n % p_:
            assert total <= bound_, (tag, 'modulus prime to', p_, total, B, n); note(('largest count on a modulus prime to', p_), total)
''')
rep('''        assert cnt(II & ~a.N) <= IIc and cnt(III) <= IIIc, (tag, 'columns', split, cnt(II & ~a.N), cnt(III), B, n)
''', '''        assert cnt(II & ~a.N) <= IIc and cnt(III) <= IIIc, (tag, 'columns', split, cnt(II & ~a.N), cnt(III), B, n)
        if len(split) == 3:
            assert cnt(II) <= IIc, (tag, 'column II, all of II', split, cnt(II), B, n); note(('all of II', split), cnt(II))
''')
rep("assert total <= 16874, (tag, 'not heavy at 5', total, B, n)", "assert total <= 16866, (tag, 'not heavy at 5', total, B, n)")
rep("assert total <= 17234, (tag, 'heavy at 5, not at 7', total, B, n)", "assert total <= 17232, (tag, 'heavy at 5, not at 7', total, B, n)")
rep("assert (y[11] == 6) == c11 and y[11] <= 6, (tag, 'E11 equality', y[11], c11, B, n)",
    "assert (y[11] == 6) == c11 and y[11] <= 6 and (c11 or y[11] <= 4), (tag, 'E11 equality', y[11], c11, B, n); note('Y_11 with heavy at 7, (7,1^10) at 11, u in T_11, without the conditions for 6', 0 if c11 else y[11])")
rep('''    res.update(y=y, conds=conds, h=(bool(h5), bool(h7), bool(h11), bool(h13), bool(h17)))
''', '''    # ---- added after the reports
    if h11 and y[11] > 6:
        assert val[7] == 0 and any(R == 0 and s_ == (10, 2, 1, 1, 1, 1, 1) for i_, fulls in a.live.get(7, {}).items() for s_, R, _ in fulls), (tag, 'Y_11 above 6', B, n)
        CNT['Y_11 = 8 beside N_11 = 70'] = CNT.get('Y_11 = 8 beside N_11 = 70', 0) + 1
    U = {u1, u2}; c_vii = c_viii = None
    if h5 and h7:
        S5 = set(h5[2]); S7 = set(h7[2]); c_vii = not (U & S5 or U & S7 or S5 & S7)
        assert y[7] == 70 * c_vii, (tag, 'Proposition 4 (a) with (i), (ii), (iii)', y[7], c_vii, B, n)
        CNT['Proposition 4 (a) asserted'] = CNT.get('Proposition 4 (a) asserted', 0) + 1
        if h11:
            S11 = set(h11[2]); c_viii = not (U & S5 or U & S11 or S5 & S11)
            assert y[11] == 6 * c_viii, (tag, 'Proposition 4 (b) with (i) to (iv)', y[11], c_viii, B, n)
            CNT['Proposition 4 (b) asserted'] = CNT.get('Proposition 4 (b) asserted', 0) + 1
    exact = None
    if h5 and h7 and h11:
        t13 = [parts for i_, fulls in a.live.get(13, {}).items() for s_, R, parts in fulls if R == 0 and s_ == (3, 3) + (1,) * 11]
        if c_vii and c_viii:
            if h13: exact = 17394 - 2 * (U <= set(h13[1])) - 2 * (not h17)
            elif t13:
                A3, B3 = set(t13[0][0]), set(t13[0][1]); each = (u1 in A3 and u2 in B3) or (u1 in B3 and u2 in A3)
                exact = 17392 - 2 * each - 2 * (not h17)
        elif c_vii and h13 and h17: exact = 17388
    if exact is not None:
        assert total == exact, (tag, 'the lists for 17394 to 17388', total, exact, B, n); CNT[('count', exact)] = CNT.get(('count', exact), 0) + 1
    else:
        assert total <= 17386, (tag, 'at most 17386 outside the lists', total, B, n); CNT['outside the lists, at most 17386'] = CNT.get('outside the lists, at most 17386', 0) + 1
    res.update(y=y, conds=conds, h=(bool(h5), bool(h7), bool(h11), bool(h13), bool(h17)))
''')
rep('''STAT = {}
''', '''STAT = {}
CNT = {}
ROW2 = {(13, 3, 1): 14834, (11, 3, 3): 15280, (9, 5, 3): 14880, (7, 7, 3): 15000}
''')
rep('''    for key in sorted(STAT, key=str): print('  largest met:', key, STAT[key])
# ---------------- sixteen elements (Lemma C16)''', '''    for key in sorted(STAT, key=str): print('  largest met:', key, STAT[key])
    for key in sorted(CNT, key=str): print('  how often:', key, CNT[key])
# ---------------- sixteen elements (Lemma C16)''')
i = s.index("if __name__ == '__main__':")
s = s[:i] + open('add17r.py').read()
open('test17r.py', 'w').write(s)
