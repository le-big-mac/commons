"""P24, ADDED AFTER THE REPORTS: the clauses that the two referees drew, as lists and as assertions on pairs.
 - referee p24b's (ii'): Lemma P1210, j_K < j_C: at most 924 o_10(s_K) + 146 m(K) + 8*292 pairs (52144 for (6,2,2));
 - referee p24a's (i): two sub-cases of case (2): P166 with K = (2,2,2) or (4,1,1) and j_K < j_C: 46428;
   P148 with K = (4,2,2) and j_K < j_C: 44028;
 - referee p24a's (ii): the top cases: P166 with C = (12,2,2): 51432 (j_K > j_X) and 49168 (j_K <= j_X);
   P148 with C = (10,2,2): 47972 and 46068.
Run as a program it forms the lists, prints them and ASSERTS every number that part 1 of result.md names for them, and
also the entries of Statements 1, 2, 4 that lists24p.py only prints (referee p24a's change 1).
extra_checks(...) is called by pairs24p.py and named24p.py for every pair: on a pair of one of these cases it asserts
the clause's number AND the step of its proof.  lists24p.py is not changed (it is as returned)."""
from math import comb
import numpy as np
import lists24p as L
import tlibp24 as tl
INF = 10 ** 9
Z, b, O, NP = L.Z, L.b, L.O, L.NP
# ---------------- (ii'), referee p24b's
def iip():
    return {sp: Z(12) * L.o10[sp] + (O[12] - NP[12]) * L.mprod(sp) + NP[12] * b[10] for sp in L.o10 if len(sp) > 1}
# ---------------- the sub-cases of case (2), referee p24a's (i)
SUB166 = 2 * (Z(16) + NP[16]) + 8 * O[16] + 12 * NP[16]
SUB148 = 8 * (Z(14) + NP[14]) + O[14] * 24 + NP[14] * (70 - 24)
# ---------------- the top cases, referee p24a's (ii)
MX12 = max(L.mprod(sp) for sp in L.o12); MX10 = max(L.mprod(sp) for sp in L.o10)
MANY166 = NP[16] + (2 * comb(12, 7) + 2 * NP[14]) + 4 * NP[12]
MANY148 = NP[14] + (2 * comb(10, 6) + 2 * NP[12]) + 4 * NP[10]
TOP166 = (2 * 4 * MX12 + 20 * L.o16[(12, 2, 2)], 2 * L.mprod((12, 2, 2)) + 8 * L.o16[(12, 2, 2)] + 12 * MANY166)
def top148_below():
    out = {}; m = L.mprod((10, 2, 2)); o = L.o14[(10, 2, 2)]
    for sp, v in L.S8.items():
        if v is None: out[sp] = max(oo * m + (8 - oo) * o + (70 - (8 - oo)) * MANY148 for oo in range(1, 9))
        else: out[sp] = v[0] * m + v[1] * o + (70 - v[1]) * MANY148
    return out
TOP148 = (8 * 4 * MX10 + 70 * L.o14[(10, 2, 2)], max(top148_below().values()))
def extra_checks(what, cls, n, tab, count):
    """on a pair of one of the added cases: asserts the clause's number and the step of its proof; returns the name of
    the clause, or None"""
    C, K = cls
    jC, sC, partsC = tl.split3(C, n); jK, sK, _ = tl.split3(K, n)
    jC = INF if jC is None else jC; jK = INF if jK is None else jK
    if not ((what == 'p1210' and jK < jC) or (what in ('p166', 'p148') and ((jK < jC) or (jK > jC and sC in ((12, 2, 2), (10, 2, 2)))))): return None
    (divs, T0, s0), (_, T1, s1) = tab(C, n), tab(K, n)
    v = np.array([tl.v3(d) for d in divs])
    def anyrows(T, sel): return T[sel].any(axis=0) if sel.any() else np.zeros(T.shape[1], dtype=bool)
    OC = T0.any(axis=0) & (s0 != 0); OK = T1.any(axis=0) & (s1 != 0); Z0C = s0 == 0; Z0K = s1 == 0
    NpC = anyrows(T0, v == 0) & (s0 != 0)
    M = (T0.astype(np.int32).T @ T1.astype(np.int32)) > 0            # eta, eta' bad at one common divisor > 1
    total = count(cls, n); oC = int(OC.sum()); oK = int(OK.sum()); y = int(NpC.sum())
    typeA = int(M[:, OK].sum()); typeB = int(M[OC][:, Z0K].sum()); assert typeA + typeB == total
    if what == 'p1210':
        IIIK = anyrows(T1, v > jK); mK = L.mprod(sK)
        assert not M[OC & ~NpC][:, ~IIIK].any(), ("(ii'): a partner outside III(K)", cls, n)
        part1 = int(M[OC].sum()); part2 = int(M[Z0C][:, OK].sum()); assert part1 + part2 == total
        assert part1 <= (oC - y) * mK + 292 * y <= 146 * mK + 2336 and part2 <= 924 * oK <= 924 * L.o10[sK], ("(ii')", cls, n, part1, part2)
        assert total <= iip()[sK], ("(ii')", cls, n, total)
        return "(ii'), K = %s" % (sK,)
    if not OK.any(): return None
    if jK < jC:
        if (what == 'p166' and sK in ((2, 2, 2), (4, 1, 1))) or (what == 'p148' and sK == (4, 2, 2)):
            assert not M[~(Z0C | NpC)][:, OK].any(), ('a partner of O_K outside N(C)', cls, n)
            r = 16 if what == 'p166' else 14
            assert typeA <= oK * (Z(r) + y) and total <= (SUB166 if what == 'p166' else SUB148), ('sub-case of (2)', cls, n, total)
            return 'case (2), K = %s first' % (sK,)
        return None
    if (what == 'p166' and sC != (12, 2, 2)) or (what == 'p148' and sC != (10, 2, 2)): return None
    X = [C[i] for i in partsC[0]]; jX, sX, _ = tl.split3(X, n); jX = INF if jX is None else jX
    TOP, MANY = (TOP166, MANY166) if what == 'p166' else (TOP148, MANY148)
    if jK > jX:
        assert typeA <= oK * 4 * L.mprod(sX) and total <= TOP[0], ('top case, j_K > j_X', cls, n, typeA, total)
        return 'top case, j_K > j_X'
    ZgeK = Z0K & anyrows(T1, v >= jK)
    many = int(M[OC][:, Z0K & ~ZgeK].any(axis=1).sum())
    assert many <= MANY and total <= TOP[1], ('top case, j_K <= j_X', cls, n, many, total)
    return 'top case, j_K <= j_X'
if __name__ == '__main__':
    def top(d, k=14): return ', '.join('%s: %d' % (sp, v) for sp, v in sorted(d.items(), key=lambda t: -t[1])[:k])
    ip = iip(); n1210, (lt, ge, eq) = L.P1210()
    print("(ii'), referee p24b's: j_K < j_C, by the 3-split of K: %s" % top(ip))
    assert ip[(6, 2, 2)] == 52144 and ip[(7, 3)] == 45624 and ip[(4, 4, 2)] == 44264 and ip[(5, 5)] == 43096 and ip[(8, 2)] == 41744 and ip[(4, 3, 3)] == 40952
    assert sorted(ip.values())[-7] == 34728 and MX10 == 156 and MX12 == 584
    both_none = ge[(10,)]; new1210 = max(max(lt.values()), max(ip.values()), max(eq.values()), both_none)
    print("   Lemma P1210 with (ii'): (i) %d; (ii') %d; equal finite levels %d; neither splits %d: the lemma reads %d, III at most %d, the row (12,10,2) %d (501954 less that: %d)" % (max(lt.values()), max(ip.values()), max(eq.values()), both_none, new1210, 2 * new1210, 332640 + 16096 + 2 * new1210 + 30928, 501954 - (332640 + 16096 + 2 * new1210 + 30928)))
    assert (max(lt.values()), max(ip.values()), max(eq.values()), both_none, new1210) == (52820, 52144, 33416, 4172, 52820) and 332640 + 16096 + 2 * new1210 + 30928 == 485304
    # case (i) without the step of T22's Remark P1010': 40 m(C) + 2*1078 + 252 o_12
    i_plain = {sp: O[10] * L.mprod(sp) + NP[10] * b[12] + Z(10) * L.o12[sp] for sp in L.o12}
    print("   case (i) without the step of T22's Remark P1010' (40 m(C) + 2*1078 + 252 o_12): %s" % top(i_plain, 3)); assert i_plain[(8, 2, 2)] == 53444 == max(i_plain.values())
    # (iii) against (ii): referee p24b's change 7
    n_iii = 0
    for sC in L.o12:
        if len(sC) == 1: continue
        for sK in L.o10:
            if len(sK) == 1: continue
            oC, oK = L.o12[sC], L.o10[sK]; y = min(NP[12], oC); x = min(NP[10], oK)
            f = oC * oK + (oC - y) * L.M10[sK] + y * Z(10) + (oK - x) * L.M12[sC] + x * Z(12)
            assert f <= ge[sK]; n_iii += 1
    print("   (iii): its formula is at most the number of (ii) for each of the %d pairs of 3-splits with a split level (asserted); the largest M_10 is %d" % (n_iii, max(L.M10.values()))); assert n_iii == 234 and max(L.M10.values()) == 140
    print("referee p24a's (i): case (2) of P166 with K = (2,2,2) or (4,1,1) and j_K < j_C: %d; case (2) of P148 with K = (4,2,2) and j_K < j_C: %d" % (SUB166, SUB148)); assert (SUB166, SUB148) == (46428, 44028)
    n166, (c1, c2, c3) = L.P166(); n148, (d1, d2, d3) = L.P148()
    r166 = max(c1, c2, max(v for sp, v in c3.items() if sp != (12, 2, 2)), max(TOP166)); r148 = max(d1, max(d2.values()), max(v for sp, v in d3.items() if sp != (10, 2, 2)), max(TOP148))
    print("referee p24a's (ii): P166, C = (12,2,2): j_K > j_X %d, j_K <= j_X %d (at most %d signings with more than 8 partners); P166 can then read %d, the row (16,6,2) %d" % (TOP166 + (MANY166, r166, 343200 + 10880 + 2 * r166 + 30928)))
    print("   P148, C = (10,2,2): j_K > j_X %d, j_K <= j_X %d by the 3-split of K: %s (at most %d signings with a partner outside Z_>=(K)); P148 can then read %d, the row (14,8,2) %d" % (TOP148[0], TOP148[1], top(top148_below()), MANY148, r148, 336336 + 16520 + 2 * r148 + 30928))
    assert TOP166 == (51432, 49168) and MANY166 == 1820 and r166 == 53888 and 343200 + 10880 + 2 * r166 + 30928 == 492784
    assert TOP148 == (47972, 46068) and MANY148 == 478 and r148 == 50024 and 336336 + 16520 + 2 * r148 + 30928 == 483832
    # referee p24a's change 1: the entries of Statements 1, 2, 4 that lists24p.py prints and does not assert
    want1 = {(10, 4, 2): 53888, (8, 6, 2): 52944, (6, 6, 4): 52768, (8, 4, 4): 51696, (11, 5): 50064, (9, 7): 48656, (13, 3): 45480, (14, 2): 43464, (10, 6): 43248}
    assert all(c3[sp] == v for sp, v in want1.items()) and sorted(c3.values())[-11] == 42864 and c3[(14, 1, 1)] == 26760
    assert d2 == {(4, 2, 2): 48668, (6, 2): 41764, (5, 3): 38228, (6, 1, 1): 34748, (3, 3, 2): 28976, (4, 3, 1): 26656}
    assert d3[(6, 6, 2)] == 50024 and d3[(8, 4, 2)] == 48788 and d3[(9, 5)] == 48424 and d3[(6, 4, 4)] == 48336 and sorted(d3.values())[-6] == 42552
    assert lt[(6, 4, 2)] == 50492 and lt[(7, 5)] == 48972 and lt[(10, 2)] == 47532 and lt[(4, 4, 4)] == 45140 and sorted(lt.values())[-6] == 43732
    assert ge[(4, 4, 2)] == 49180 and ge[(4, 3, 3)] == 48236 and ge[(7, 3)] == 47068 and ge[(5, 5)] == 43632 and ge[(8, 2)] == 41860 and sorted(ge.values())[-7] == 37860
    assert eq[((8, 2, 2), (6, 2, 2))] == 32420
    rows = {(16, 6, 2): (343200, 10880, n166), (14, 8, 2): (336336, 16520, n148), (12, 10, 2): (332640, 16096, n1210)}
    sums = [E + S + 2 * q + 30928 for E, S, q in rows.values()]; light = [E + S + 2 * q + 17440 for E, S, q in rows.values()]; w = L.without_tables()
    assert sums == [495776, 488432, 493296] and light == [482288, 474944, 479808] and [E + S + 2 * q + 30928 for (E, S, _), q in zip(rows.values(), w)] == [496176, 488432, 493296]
    print("referee p24a's change 1: the entries of Statements 1, 2 and 4 by 3-split, the row sums, 496176 and the three sums for B not heavy are asserted here (lists24p.py prints them)")
    # AFTER THE SECOND LOOKS (referee p24a's changes 1, 2, 8 there)
    ip_plain = {sp: Z(12) * L.o10[sp] + O[12] * L.mprod(sp) + NP[12] * b[10] for sp in L.o10 if len(sp) > 1}
    print("AFTER THE SECOND LOOKS: (ii') without the step of T22's Remark P1010' (924 o_10 + 154 m(K) + 8*292): %s; the lemma would then read %d" % (top(ip_plain, 3), max(max(lt.values()), max(ip_plain.values()), max(eq.values()), both_none)))
    assert ip_plain[(6, 2, 2)] == 52848 == max(ip_plain.values()) and max(max(lt.values()), max(ip_plain.values()), max(eq.values()), both_none) == 52848
    def iii_with(T):
        out = 0
        for sC in L.o12:
            if len(sC) == 1: continue
            for sK in L.o10:
                if len(sK) == 1: continue
                oC, oK = L.o12[sC], L.o10[sK]; y = min(NP[12], oC); x = min(NP[10], oK)
                out = max(out, oC * oK + (oC - y) * L.M10[sK] + y * Z(10) + (oK - x) * T + x * Z(12))
        return out
    thr = max(T for T in range(0, 925) if iii_with(T) <= 52820)
    print("   clause (iii) with one number T in the place of every number of Lemma M12 (b): at most 52820 exactly for T <= %d (the largest number of the lemma is %d); with T = 924 it has %d" % (thr, max(L.M12.values()), iii_with(924)))
    assert thr == 818 and max(L.M12.values()) == 504 and iii_with(924) == 56816 and iii_with(818) <= 52820 < iii_with(819)
    tb = top148_below(); assert tb == {(4, 2, 2): 46068, (5, 3): 43620, (6, 2): 43572, (6, 1, 1): 42804, (3, 3, 2): 41012, (4, 3, 1): 40468}
    print("   Remark 11 (b), j_K <= j_X, the six numbers by the 3-split of K are asserted now (before, 46068 only): %s" % top(tb))
    print('all assertions of added24p.py passed')
