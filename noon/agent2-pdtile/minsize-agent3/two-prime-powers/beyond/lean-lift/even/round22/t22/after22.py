"""T22, AFTER THE REPORTS: the sharper case numbers that the referees drew and that I proved (part 1, statements 16 on),
and exact counts of the multisets that the referees name.  The numbers of the text as returned (tables22.py) are not
changed; this module holds what stands beside them.
usage: after22.py numbers | named     (numbers: prints and asserts the new numbers; named: the exact counts)"""
import sys
from math import comb
import tables22 as T
# --- the third referee's (c): Lemma M10 (b) sharper at (7,3), (5,5), (5,3,2)
TEN_M2 = dict(T.TEN_M); TEN_M2.update({(7, 3): 20, (5, 5): 20, (5, 3, 2): 12})
# --- the third referee's (d): Lemma P1010 with (40 - x) m(C) + 292 x, x = |N'(K)| <= 2
def P1010b():
    lt = {sp: 40 * T.mprod(sp) + 2 * (292 - T.mprod(sp)) + 252 * T.TEN_O[sp] for sp in T.TEN_O if len(sp) > 1}
    assert all(T.mprod(sp) <= 292 for sp in T.TEN_O)
    eq = {}
    for s1 in T.TEN_O:
        for s2 in T.TEN_O:
            if len(s1) == 1 or len(s2) == 1: continue
            o1, m1, o2, m2 = T.TEN_O[s1], TEN_M2[s1], T.TEN_O[s2], TEN_M2[s2]
            eq[(s1, s2)] = o1 * o2 + o1 * m2 + o2 * m1 + 2 * (252 - m2) + 2 * (252 - m1)
    inf = 2 * 292 + 2 * 252
    return max(max(lt.values()), max(eq.values()), inf), (lt, eq, inf)
# --- the third referee's (e): the top case of Lemma P146, C = (10,2,2), O_K not empty, j_K > j_C, by the split level j_X of the class of ten
P146_TOP_ABOVE = 2 * 4 * 156 + 20 * 614                         # j_K > j_X: type A at most |O_K| * 4 * m(X)
P146_TOP_BELOW = 2 * 1168 + 8 * 614 + 12 * (34 + (2 * comb(10, 6) + 8 * 2) + 2 * 4)      # j_K <= j_X
def P146b():
    c1, c2, c3 = T.P146()[1]; c3 = dict(c3); c3[(10, 2, 2)] = max(P146_TOP_ABOVE, P146_TOP_BELOW)
    return max(c1, c2, max(c3.values())), (c1, c2, c3)
# --- the second referee's E1: Lemma L157, the case j_K < j_C with at most 8 (10 for (3,2,2)) signings outside III(K) that have partners in N(C)
def L157b(IIC=4384):
    out = {}
    for sp, (lt, eq, gt) in T.L157(IIC)[1].items():
        ii, iii = T.SEVEN[sp]
        rest = {(5, 2): 8, (4, 3): 8, (3, 2, 2): 10}.get(sp, 28 - iii)
        out[sp] = (iii * 4654 + rest * 1202, eq, gt)
    return max(max(v) for v in out.values()), out
# --- the second referee's E4: without the pairs "N with N" (common divisors d with v_3(d) below both split levels)
def L175n():
    return {'K (3,1,1), j_K < j_C': 6 * 4448, 'K (3,1,1), j_K = j_C': 6 * 15344, 'K (3,1,1), j_K = j_C, C (15,1,1)': 3 * 12870 + 6 * 136,
            'K (3,1,1), j_K > j_C': 2 * 17394 + 6 * 9308, 'K (3,2), j_K >= j_C': 2 * 17394 + 4 * 9308, 'K (3,2), j_K < j_C': 4 * 17394, 'K another 3-split': 2 * 17394}
def L157n(IIC=4384):
    out = {}
    for sp, (ii, iii) in T.SEVEN.items():
        out[sp] = (iii * 4654 + ii * 1202, ii * max(IIC, 3466) + iii * 2520, 8 * 4654 + (ii + iii) * 2520)
    return max(max(v) for v in out.values()), out
# --- the second referee's E6: os(17), os(19) from statements
OS17, OS19 = max(4448 + 136, 15344), max(16668 + 544, 57346)
def numbers():
    p, (lt, eq, inf) = P1010b(); print('P1010 after the reports: %d; j_C < j_K by the 3-split of C: %s; equal levels, the largest: %s; both without a split: %d' % (p, sorted(lt.items(), key=lambda kv: -kv[1])[:5], sorted(eq.items(), key=lambda kv: -kv[1])[:2], inf)); assert p == 14008
    row = 88200 + 4064 + 2 * p + 8206; print('   the row (10,10,2) then: %d (%d to spare)' % (row, T.TARGET - row)); assert row == 128486
    q, (c1, c2, c3) = P146b(); print('P146 after the reports: %d; the top case (10,2,2): j_K > j_X %d, j_K <= j_X %d; then %s' % (q, P146_TOP_ABOVE, P146_TOP_BELOW, sorted(c3.items(), key=lambda kv: -kv[1])[:4])); assert (q, P146_TOP_ABOVE, P146_TOP_BELOW) == (14216, 13528, 12984)
    row = 90090 + 2720 + 2 * q + 8206; print('   the row (14,6,2) then: %d (%d to spare)' % (row, T.TARGET - row)); assert row == 129448
    a, ca = L157b(); b2, cb = L157b(2796); print('L157 after the reports (E1): first form %d, second form %d; j_K < j_C: (5,2) %d, (4,3) %d, (3,2,2) %d' % (a, b2, ca[(5, 2)][0], ca[(4, 3)][0], ca[(3, 2, 2)][0])); assert (a, b2, ca[(5, 2)][0], ca[(4, 3)][0], ca[(3, 2, 2)][0]) == (97296, 87632, 84080, 65464, 49252)
    n175 = max(L175n().values()); n157, c157 = L157n(); print('without the pairs "N with N" (E4): (17,5): %d, row %d; (15,7): %d, row %d; cases of (15,7) for (5,2), (5,1,1): %s %s' % (n175, n175 + 8206, n157, n157 + 8206, c157[(5, 2)], c157[(5, 1, 1)])); assert (n175, n157) == (92064, 87680) and (n175 + 8206, n157 + 8206) == (100270, 95886)
    pp = lambda a, c, osa: T.O[a] * T.O[c] - (T.O[a] - osa) * (T.O[c] - T.os_[c]) // 2
    print('os(17) <= %d, os(19) <= %d (E6): PP(17,3) = %d, the column III of (17,3,2) = %d (for 69576); PP(19,3) = %d; PP(17,5) = %d' % (OS17, OS19, pp(17, 3, OS17), 2 * pp(17, 3, OS17), pp(19, 3, OS19), pp(17, 5, OS17))); assert 2 * pp(17, 3, OS17) == 65476
    # the first referee's E6: how far each "Given" number can rise before a closed row opens (the lemma numbers of III held)
    import copy
    base = {r[0]: r for r in T.rows22()}
    def closed_all(mod):
        sav = (dict(T.O), dict(T.NP), dict(T.os_), dict(T.NUodd)); mod()
        try:
            ok = True; worst = None
            for sp in T.splits(22):
                E, S, III, n = T.row(sp, 22); III2 = min(III, base[sp][4]) if base[sp][8] else III
                tot = E + S + III2 + n
                if base[sp][7] <= T.TARGET and tot > T.TARGET: ok = False; worst = sp
            return ok, worst
        finally:
            T.O.clear(); T.O.update(sav[0]); T.NP.clear(); T.NP.update(sav[1]); T.os_.clear(); T.os_.update(sav[2]); T.NUodd.clear(); T.NUodd.update(sav[3])
    def room(dic, key, step=2, top=10 ** 6):
        v0 = dic[key]; v = v0; last = v0; first = None
        while v < top:
            v += step
            def mod(): dic[key] = v
            ok, worst = closed_all(mod)
            if not ok: first = worst; break
            last = v
        return last, first
    for name, dic, key in (('O(16)', T.O, 16), ('NP(18)', T.NP, 18), ('NP(22)', T.NP, 22), ('NP(16)', T.NP, 16), ('NP(12)', T.NP, 12), ('os(7)', T.os_, 7), ('O(18)', T.O, 18), ('O(20)', T.O, 20), ('NP(20)', T.NP, 20), ('NP(14)', T.NP, 14)):
        last, first = room(dic, key, top=dic[key] + 60000)
        print('   %s = %d may rise to %d (steps of two) before a closed row opens%s' % (name, dic[key], last, ': %s' % str(first).replace(' ', '') if first else ': no closed row opens within 60000'))
    def triv():
        for r in (5, 9, 11, 13, 15): T.os_[r] = T.O[r]
    print('   with os(r) = O(r) for r = 5, 9, 11, 13, 15 (os(7) = 8 kept) every closed row stays closed: %s' % closed_all(triv)[0])
    def triv7():
        triv(); T.os_[7] = T.O[7]
    print('   with os(7) trivial too: %s (the row that opens: %s)' % closed_all(triv7))
if __name__ == '__main__':
    if sys.argv[1] == 'numbers': numbers()
