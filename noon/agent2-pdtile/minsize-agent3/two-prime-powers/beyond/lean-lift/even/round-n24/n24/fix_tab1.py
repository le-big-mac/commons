"""one-off: patch tab24.body.py (the count for R = 10 in nosingle7; rule O, the sums, the assertions)"""
s = open('tab24.body.py').read()
old = """        allzero = sigma == 0 and alleven and R in (0, 2, 4, 6, 8)
        tot += 2 * (allp - (norm if allzero else 0)) * WR
    return tot"""
new = """        if sigma == 0 and alleven and R in (0, 2, 4, 6, 8, 10):
            # all subclasses normal and the other elements of sum 0: the signing has sum 0 and is left out;
            # the R others do not have sum 0 in at most NZ patterns: none for R <= 8, 2 for R = 10 (one subclass of ten: Lemma N; two of five)
            NZ = 2 if R == 10 else 0
            tot += 2 * ((allp - norm) * WR + norm * NZ)
        else: tot += 2 * allp * WR
    return tot"""
assert s.count(old) == 1; s = s.replace(old, new)
old2 = "if __name__ == '__main__':\n"
new2 = """OKEY = (((1, 1, 1, 1, 1), (15, 1, 1, 1, 1)), 0); RULEO = T5[OKEY] + 2 * A16 + AMAX          # Lemma O24
NHE = max(sum(v) for v in RULEE.values()) + AMAX
NHCRUDE = max(v for k, v in OTHER5.items() if k != OKEY) + OTHERS
NHBOUND = max(NHE, RULEO, NHCRUDE)
A7NEXT = TOP7[4][1]
if __name__ == '__main__':
"""
assert s.count(old2) == 1; s = s.replace(old2, new2)
s += """    print('not heavy: rule E at most', NHE, '; ((1^5) and (15,1^4); 0): at most', T5[OKEY], '+', 2 * A16, '+', AMAX, '=', RULEO, '; every other structure: at most', max(v for k, v in OTHER5.items() if k != OKEY), '+', OTHERS, '=', NHCRUDE, '; so at most', NHBOUND)
    print('at divisors prime to 15, B not one of the four full groups of 7 at the top: at most', A7NEXT, '+', AM11 + AM13 + AM17 + AM19, '=', A7NEXT + AM11 + AM13 + AM17 + AM19)
    # ---- the assertions: every number that result.md quotes
    assert len(HEAVY) == 13 and all(all(r % 2 == 0 for r in k[0][0]) for k in HEAVY)
    assert HEAVYNUM == {(6, 6, 4, 4, 4): (28872, 0, 0), (8, 4, 4, 4, 4): (28728, 0, 0), (10, 4, 4, 4, 2): (26880, 864, 0), (6, 6, 6, 4, 2): (27000, 0, 0), (8, 6, 4, 4, 2): (26880, 0, 0),
                        (12, 4, 4, 2, 2): (25344, 1152, 32), (10, 6, 4, 2, 2): (25200, 960, 0), (14, 4, 2, 2, 2): (24024, 1632, 240), (16, 2, 2, 2, 2): (22880, 2176, 320),
                        (8, 6, 6, 2, 2): (25200, 0, 0), (8, 8, 4, 2, 2): (25088, 0, 0), (12, 6, 2, 2, 2): (23760, 1280, 30), (10, 8, 2, 2, 2): (23520, 1120, 0)}, HEAVYNUM
    assert sorted(sum(v) + AMAX for v in HEAVYNUM.values()) == sorted([30928, 30784, 29800, 29056, 28936, 28584, 28216, 27952, 27432, 27256, 27144, 27126, 26696])
    assert M5 == 28872 and SECOND5 == 15384 and NOTHEAVY[(((6, 4, 4, 4, 4),), 2)] == 15384 and NHE == 17440 and RULEO == 14946
    assert A16 == 10 and A18 == 40 and A16P == (8, 2, 0, 0) and A18P == (32, 6, 2, 0)
    assert M7S == 13006 and T7[((15, 4, 1, 1, 1, 1, 1), 0)] == 13006 and T7[((18, 1, 1, 1, 1, 1, 1), 0)] == 12870
    assert M7N == 5832 and NS7F[((4, 4, 4, 3, 3, 3, 3), 0)] == 5832 and max(F24B.values()) == 768 and len(F24B) == 10 and M7 == 13006, (M7N, top(NS7F, 3))
    N5X = dict(N5POW); N5X[17] = 10 ** 12; assert level(7, M, N5X, OM5POW)[0] == T7          # the number for eighteen elements (Lemma N18) enters nothing
    assert M11 == 1202 and T11[((14,) + (1,) * 10, 0)] == 1202 and M13 == 330 and M17 == 26 and M19 == 8 and M23 == 0 and OTHERS == 14572
    assert max(v for k, v in OTHER5.items() if k != OKEY) == 10296 and NHCRUDE == 24868 and NHBOUND == 24868 and OTHER5[OKEY] == 12870
    assert [v for k, v in TOP7[:8]] == [2048, 1920, 1800, 1792, 1680, 1680, 1584, 1024]
    assert [k for k, v in TOP7[:4]] == [(((4, 4, 4, 4, 4, 2, 2),), 0), (((6, 4, 4, 4, 2, 2, 2),), 0), (((6, 6, 4, 2, 2, 2, 2),), 0), (((8, 4, 4, 2, 2, 2, 2),), 0)]
    assert (AM11, AM13, AM17, AM19) == (252, 76, 6, 2) and A7NEXT + 336 == 2016
    assert min(singles(k) for k, v in nonzero(T11_15one)) == 6 and min(singles(k) for k, v in nonzero(T13_15)) == 9 and min(singles(k) for k, v in nonzero(T17_15)) == 15
    assert nonzero(T19_15) == [(((6,) + (1,) * 18, 0), 2)] and max(T13_11.values()) == 6 and len(nonzero(T13_11)) == 4
    print('all assertions hold')
"""
open('tab24.body.py', 'w').write(s)
