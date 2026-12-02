"""one-off edit of struct24.py: Statement 7' (S at 7 when both pairs lie on one class modulo 7^l) and the sharper rows of
Statement 9+ are asserted too; the bound printed in a line is then the one of Statement 9+ (the runs trade-k1-s11 and
trade-k2-s21 were made before this edit and print the bounds of Statement 9)."""
s = open('struct24.py').read()
a = "        out['s7'] = s7\n"
assert s.count(a) == 1
s = s.replace(a, a + """        # Statement 7': A one full group at a level l of 7 and both pairs inside one class modulo 7^l
        out['q7'] = None; sdA = res['sideA']; l7 = 1
        while n % 7 ** l7 == 0:
            q = 7 ** l7
            if len({x % (q // 7) for x in A}) == 1 and len({x % q for x in A}) == 7 and len({x % q for x in P + P2}) == 1:
                r = P[0] % q; ks = Counter(x % q for x in C)
                Q7 = 0
                for w in range(-24, 25):
                    if w == 0: continue
                    pr = 1
                    for cl in {x % q for x in A}:
                        if cl != r: pr *= tb.Cw(ks[cl], w)
                    Q7 += pr * (tb.Cw(ks.get(r, 0), w + 2) + tb.Cw(ks.get(r, 0), w - 2))
                bit = 1 << sdA['es'].index(q); es = sdA['es']; b5 = 1 << es.index(5)
                etaS = res['etaS']; m_ = sdA['mask'][etaS]
                n7 = int((((m_ & bit) != 0) & ((m_ & b5) == 0)).sum())
                A7 = int((((sdA['mask'] & bit) != 0) & ~sdA['F0']).sum())
                assert n7 <= Q7 and nS <= 7200 + Q7 + (inf['A']['nE'] - A7)
                out['q7'] = (l7, Q7, n7, A7)
            l7 += 1
""")
a = """            if one and lst in FOUR:
                assert tuple(sizes(C, 7 ** l)) == (4, 4, 4, 2, 2, 2, 2)
                aB = FOUR[lst] + 8; sB = 7714 if same else 7204
                out['note'] = 'X_W > 31848; B %s at 7, pairs %s' % (lst, 'on one class' if same else 'on two classes')
            else:
                aB = 2016; sB = 7714
                out['note'] = 'X_W > 31848; B none of the four (C %s modulo 7^%d%s)' % (sizes(C, 7 ** l), l, '' if one else ', B in more than one class modulo 7^%d' % (l - 1))
            assert res['AB'] <= aB and res['Np'] <= 28872 + aB and nS <= sB
            bound = 335920 + 4 * 31850 + sB + 28872 + aB
            assert bound <= 501922
"""
assert s.count(a) == 1
s = s.replace(a, """            if one and lst in FOUR:
                assert tuple(sizes(C, 7 ** l)) == (4, 4, 4, 2, 2, 2, 2)
                aB = FOUR[lst] + 8; sB = 7714 if same else 7204; aB2 = aB; sB2 = sB
                if same:
                    assert out['q7'] is not None and out['q7'][0] == l and out['q7'][1] in (256, 224)
                    sB2 = 7200 + out['q7'][1] + 2
                    assert sB2 == (7458 if lst == (6, 4, 4, 4, 2, 2, 2) else 7426)
                out['note'] = 'X_W > 31848; B %s at 7, pairs %s' % (lst, 'on one class' if same else 'on two classes')
            else:
                aB = 2016; sB = 7714; sB2 = sB
                oneC = len({x % 7 ** (l - 1) for x in C}) == 1
                if oneC and tuple(sizes(C, 7 ** l)) == (4, 4, 4, 2, 2, 2, 2):
                    assert not one
                    aB2 = 1024 + 336; kind = 'the first list with a pair outside the class of C modulo 7^%d' % (l - 1)
                else:
                    aB2 = 64 + 336; kind = 'a group at level %d with classes of odd and of even size' % l
                out['note'] = 'X_W > 31848; B none of the four: %s' % kind
            assert res['AB'] <= aB and res['Np'] <= 28872 + aB and nS <= sB
            assert res['AB'] <= aB2 and res['Np'] <= 28872 + aB2 and nS <= sB2
            bound9 = 335920 + 4 * 31850 + sB + 28872 + aB
            assert bound9 <= 501922
            bound = 335920 + 4 * 31850 + sB2 + 28872 + aB2
            assert bound <= 501578 and bound <= bound9
""")
open('struct24.py', 'w').write(s)
print('patched')
