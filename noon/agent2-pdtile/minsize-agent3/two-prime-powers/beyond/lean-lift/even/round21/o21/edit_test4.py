"""one-off: test_o21c.py = test_o21b.py with the family picred (the brief's multiset reduced to a modulus without 3,
without 5 or without 7, with at most two residues changed) and the assertions of Corollary P (by modulus)"""
s = open('test_o21b.py').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
rep("""Lemma S21, Lemma C21, Theorem O; this is test_o21.py with the family c133 and the assertions of Lemma C21 added)""", """Lemma S21, Lemma C21, Theorem O, Corollary P; this is test_o21.py with the families c133, lev11, d20b, picred and the assertions of Lemma C21 and of Corollary P added)""")
rep("""sizes modulo 5 and classes of even size modulo 7, u_2 mostly in the classes of u_1).\"\"\"""", """sizes modulo 5 and classes of even size modulo 7, u_2 mostly in the classes of u_1), picred (the brief's multiset
reduced to a modulus without 3, without 5 or without 7, with at most two residues changed).\"\"\"""")
rep("""['tree', 'pic', 'kind', 'lev7', 'ns7', 'd20', 'c133', 'lev11', 'd20b']""", """['tree', 'pic', 'kind', 'lev7', 'ns7', 'd20', 'c133', 'lev11', 'd20b', 'picred']""")
rep("""EXTRA = {'c133': gen_c133, 'lev11': gen_lev11, 'd20b': gen_d20b}""", """def gen_picred():
    p = rng.choice([3, 5, 7]); ps = [q for q in (3, 5, 7) if q != p] + [11, 13] + rng.choice([[], [17], [17, 19], [19]]); n = 1
    for q in ps: n *= q
    B = [b % n for b in PIC]
    for _ in range(rng.choice([0, 0, 1, 1, 2])):
        q = rng.choice(ps); t = rng.randrange(m); setres(B, n, t, q, B[rng.randrange(m)] % q if rng.random() < 0.8 else rng.randrange(q))
    return B, n
EXTRA = {'c133': gen_c133, 'lev11': gen_lev11, 'd20b': gen_d20b, 'picred': gen_picred}""")
rep("""stat = {'c133_allb': 0,""", """stat = {'no3': 0, 'no5': 0, 'no7': 0, 'c133_allb': 0,""")
rep("""mx = {'D7_allb': 0,""", """mx = {'cnt_no3': 0, 'cnt_no5': 0, 'cnt_no7': 0, 'D7_allb': 0,""")
rep("""    assert cnt <= 248462, (B, n, cnt)
""", """    assert cnt <= 248462, (B, n, cnt)
    for p, bd in ((3, 62838), (5, 199102), (7, 234708)):          # Corollary P
        if n % p:
            stat['no%d' % p] += 1; mx['cnt_no%d' % p] = max(mx['cnt_no%d' % p], cnt)
            assert cnt <= bd, ('Corollary P', p, B, n, cnt)
""")
rep("""    assert nprime <= 2178, ('Lemma N20', B, n)
""", """    assert nprime <= 2178, ('Lemma N20', B, n)
    if n % 5: assert nprime <= 128, ('Lemma N20 (a)', B, n, nprime)
    if n % 7 and h5: assert nprime <= 120, ('Corollary P, prime to 7', B, n, nprime)
""")
rep("""print('  the largest met:',""", """print('  Corollary P: moduli prime to 3: %d multisets, the largest count %d (asserted <= 62838); prime to 5: %d, the largest count %d (asserted <= 199102, and |N\\'(D)| <= 128 under the 3-split (19,1,1)); prime to 7: %d, the largest count %d (asserted <= 234708, and |N\\'(D)| <= 120 under the 3-split (19,1,1) if heavy at 5)' % (stat['no3'], mx['cnt_no3'], stat['no5'], mx['cnt_no5'], stat['no7'], mx['cnt_no7']))
print('  the largest met:',""")
rep("""        if not h7: assert n7 <= 10398, (B, n); mx['not7_N7'] = max(mx['not7_N7'], n7)
""", """        if not h7: assert n7 <= 10398, (B, n); mx['not7_N7'] = max(mx['not7_N7'], n7)
        if h5 and fulls == [((13, 3, 1, 1, 1, 1, 1), 0)]:          # Lemma C21 (a), whatever the 3-split
            assert n7 == 10296, ('Lemma C21 (a), any 3-split', B, n, n7); stat['c21a_any'] += 1
""")
rep("""stat = {'no3': 0,""", """stat = {'c21a_any': 0, 'no3': 0,""")
rep("""print('  Corollary P: moduli prime to 3:""", """print('  Lemma C21 (a) whatever the 3-split: heavy at 5 and ((13,3,1^5); 0) at the first live level of 7: %d multisets, asserted in each: |N_7(B)| = 10296' % stat['c21a_any'])
print('  Corollary P: moduli prime to 3:""")
open('test_o21c.py', 'w').write(s)
