# Second look.  The best multisets known with their structure, against Remark R20'' / R20''' (1) and Remark W20''':
# the brief's record on Z_2835, and the table text's record on Z_19845 = Z_(81*5*49) (two single elements;
# file round20/t20/s-C-9-2-big.out).  Counted by the referee's own counter (rf.analyse20, every divisor).
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r16a2')
import numpy as np
import rf

rng = np.random.default_rng(5)

def classes(X, q):
    c = {}
    for i, b in enumerate(X): c.setdefault(b % q, []).append(i)
    return c

def level_structure(X, p, n):
    # the first level of p at which X meets more than one class: (level, sizes) ; None if there is none
    l = 1
    while n % p ** l == 0:
        c = classes(X, p ** l)
        if len(c) > 1: return l, tuple(sorted((len(v) for v in c.values()), reverse=True))
        l += 1
    return None

for name, n, B0 in (
    ("the brief's record", 2835, [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]),
    ("the table text's record with two single elements", 19845, [1662, 1662, 2925, 2925, 9060, 9639, 9639, 10253, 10253, 11895, 14676, 14676, 15328, 15328, 18621, 18621, 19587, 19587, 19749, 19749])):
    t0 = time.time()
    j0, cl = rf.split3(B0, n)
    assert [len(c) for c in cl] == [16, 2, 2]
    B = [B0[i] for c in cl for i in c]
    C, P, Q = B[:16], B[16:18], B[18:]
    r = rf.analyse20(B, n, rng)
    print('%s on Z_%d: C = %s, P = %s, P\' = %s' % (name, n, C, P, Q))
    print('   Bad outside F_0 %d; T %d, S %d, W %d, N\'(B) %d; X_W %d, s_C %d; N\'(A) %d, N\'(A\') %d; 3-split of C %s' % (
        r['BAD'], r['T'], r['S'], r['W'], r['NP'], r['XW'], r['sC'], r['nA'], r['nA2'], r['splitC']))
    A, A2 = C + P, C + Q
    s5 = level_structure(B, 5, n); s7 = level_structure(B, 7, n)
    print('   B: first level of 5 at which it splits and the sizes there: %s; of 7: %s; A: of 5 %s, of 7 %s; A\': of 5 %s, of 7 %s; C: of 7 %s' % (
        s5, s7, level_structure(A, 5, n), level_structure(A, 7, n), level_structure(A2, 5, n), level_structure(A2, 7, n), level_structure(C, 7, n)))
    l5, l7 = s5[0], s7[0]
    c5 = classes(B, 5 ** l5); c7 = classes(B, 7 ** l7)
    pp = {16, 17, 18, 19}
    in5 = [k for k, v in c5.items() if pp & set(v)]; in7 = [k for k, v in c7.items() if pp & set(v)]
    print('   P u P\' modulo 5^%d: classes %s, sizes %s; modulo 7^%d: classes %s, sizes %s' % (l5, in5, [len(c5[k]) for k in in5], l7, in7, [len(c7[k]) for k in in7]))
    if r['BAD'] == 34434:
        assert s5[1] == (4, 4, 4, 4, 4) and len(in5) == 1 and set(c5[in5[0]]) == pp, 'P u P\' is not a class of 5'
        assert s7[1] == (4, 4, 4, 2, 2, 2, 2) and len(in7) == 1 and set(c7[in7[0]]) == pp, 'P u P\' is not a class of four of 7 (Remark R20\'\'\' (1))'
        assert level_structure(A, 7, n) == (l7, (4, 4, 2, 2, 2, 2, 2)) and level_structure(A2, 7, n) == (l7, (4, 4, 2, 2, 2, 2, 2)) and level_structure(C, 7, n)[0] == l7, 'the levels of 7 of A, A\', B, C'
        assert r['splitC'] == (6, 6, 4) and r['XW'] == 2208 and r['sC'] == 0 and r['S'] == 544 and r['NP'] == 2178
        # Remark W20''': the two classes of six of C split at different levels of 3
        j1, clC = rf.split3(C, n)
        six = [[C[i] for i in c] for c in clC if len(c) == 6]
        lv = [rf.split3(K, n) for K in six]
        print('   the two classes of six of C: split levels %s with 3-splits %s' % ([x[0] for x in lv], [tuple(len(c) for c in x[1]) for x in lv]))
        assert lv[0][0] != lv[1][0]
        low = min(lv, key=lambda x: x[0]); assert tuple(len(c) for c in low[1]) == (2, 2, 2)
        print('   all the conditions of Remarks R20\'\', R20\'\'\' (1) and W20\'\'\' asserted: hold')
    print('   seconds', round(time.time() - t0, 1), flush=True)
