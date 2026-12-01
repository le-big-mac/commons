"""N22: tables by structure for twenty-two elements at divisors prime to 3 (Lemmas C22, A22, N22 of result.md).
The functions `partitions`, `allparts`, `level` are copied from T20's tables20.py (round20/t20; there: from T18's
tables18.py), `level` with one change (the key list of sizes is kept; missing numbers raise).  `pureq` is T20's `pure5`
for any prime q (T18's Tool 1 holds for 7 and 11 with the same proof: (F1) with x = 1).  New here: `nosingle7`
(full groups of 7 without a single element, twenty-two elements), the lists for the kinds 11, 13, 17 at divisors
prime to 15 with the number of single elements, the two-level list for 5, and the sums.  Every number that
result.md quotes is asserted at the end."""
from math import comb
from functools import lru_cache
M = 22
def partitions(total, k, cap=None):
    """partitions of total into exactly k parts >= 1, as non-increasing tuples"""
    cap = total if cap is None else cap
    if k == 0:
        if total == 0: yield ()
        return
    for first in range(min(cap, total - (k - 1)), 0, -1):
        if first * k < total: break
        for rest in partitions(total - first, k - 1, first): yield (first,) + rest
def allparts(total):
    out = []
    for k in range(1, total + 1): out += list(partitions(total, k))
    return out
Z = lambda r: comb(r, r // 2) if r % 2 == 0 else 0
def pureq(q, m, need_nonzero_sum):
    """dict (tuple of full groups of q with sizes of one parity, R) -> the bound of Tool 1 for one level of q:
    sum over the common sums s_j (sum != 0 if asked) of prod C(r, (r + s_j)/2), times Z(R)"""
    gs = [s for tot in range(q, m + 1) for s in partitions(tot, q) if len({r % 2 for r in s}) == 1]
    out = {}
    def rec(start, chosen, left):
        if chosen:
            R = left
            if R % 2 == 0:
                def sums(k, tot):
                    if k == len(chosen): return 1 if (tot != 0 or not need_nonzero_sum) else 0
                    g = chosen[k]; acc = 0
                    for s in range(-min(g), min(g) + 1):
                        if (s - g[0]) % 2: continue
                        w = 1
                        for r in g: w *= comb(r, (r + s) // 2)
                        acc += w * sums(k + 1, tot + s)
                    return acc
                out[(tuple(chosen), R)] = sums(0, 0) * comb(R, R // 2)
            else: out[(tuple(chosen), R)] = 0
        for t in range(start, len(gs)):
            if sum(gs[t]) <= left: rec(t, chosen + [gs[t]], left - sum(gs[t]))
    rec(0, [], m)
    return out
def level(q, m, n, om):
    """Tool B: (sizes of a full group with a single element, R) -> 2 * prod n(r_t) * W(R); W: the R other elements in
    subclasses of groups that are not full (om) and in further full groups WITH a single element"""
    @lru_cache(maxsize=None)
    def Omega(R):
        if R == 0: return 1
        best = 0
        for p in allparts(R):
            w = 1
            for u in p: w *= om[u]
            best = max(best, w)
        return best
    def full(s):
        w = 2
        for r in s:
            if r >= 2: w *= n[r]
        return w
    @lru_cache(maxsize=None)
    def W(R):
        best = Omega(R)
        for tot in range(q, R + 1):
            for s in partitions(tot, q):
                if 1 in s: best = max(best, full(s) * W(R - tot))
        return best
    out = {}
    for tot in range(q, m + 1):
        for s in partitions(tot, q):
            if 1 in s: out[(s, m - tot)] = full(s) * W(m - tot)
    return out, W, Omega
def top(d, k=8): return sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))[:k]
def nonzero(d): return sorted([kv for kv in d.items() if kv[1]], key=lambda kv: (-kv[1], kv[0]))
def short(s):
    out = []; s = list(s)
    while s:
        r = s[0]; k = s.count(r); out.append('%d^%d' % (r, k) if k > 2 else ','.join([str(r)] * k)); s = [x for x in s if x != r]
    return '(' + ','.join(out) + ')'
def line(items): return '; '.join('(%s; %d): %d' % (short(k[0]) if isinstance(k[0][0], int) else ' and '.join(short(g) for g in k[0]), k[1], v) for k, v in items)
# ---------- the numbers (valid in the sense of Tool B; sources in result.md, part 2, "The numbers")
# D = the powers of 5 (1 included): for the level of 7
T5_17 = pureq(5, 17, False); A17 = max(T5_17.values()); assert A17 == 3432            # T17's Lemma B17 (B5): 3432
T5_15 = pureq(5, 15, False); assert max(T5_15.values()) == 924                        # T20's Lemma A15
T5_13 = pureq(5, 13, False); assert max(T5_13.values()) == 252                        # T18's Lemma A13
N5POW = {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127, 10: 35, 11: 466, 12: 126, 13: 1733, 14: 462, 15: 6503, 16: 1716}
OM5POW = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70, 12: 932, 13: 252, 14: 3466, 15: 924}
# D = all positive integers prime to 3: for the levels of 11, 13, 17, 19
NANY = {2: 0, 3: 3, 4: 1, 5: 10, 6: 4, 7: 35, 8: 13, 9: 127, 10: 46, 11: 466, 12: 165}
OMANY = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26, 10: 254, 11: 92}
# D = the powers of 7 (1 included): odd numbers of elements by Tool 1 for 7 (one level only: Q3's Remark 6.1), even ones by Fact E
P7 = {u: max(pureq(7, u, False).values()) for u in (7, 9, 11, 13)}; assert P7 == {7: 2, 9: 6, 11: 20, 13: 70}
N7POW = {2: 0, 3: 3, 4: 0, 5: 10, 6: P7[7] // 2, 7: 35, 8: P7[9] // 2, 9: 126, 10: P7[11] // 2, 11: 462, 12: P7[13] // 2}
OM7POW = {1: 0, 2: 2, 3: 0, 4: 6, 5: 0, 6: 20, 7: P7[7], 8: 70, 9: P7[9], 10: 252, 11: P7[11]}
assert N7POW == {2: 0, 3: 3, 4: 0, 5: 10, 6: 1, 7: 35, 8: 3, 9: 126, 10: 10, 11: 462, 12: 35}
# D = {7^b 11^a}: eleven elements can be (1^11) at a level of 11: 2 more signings
N711 = dict(N7POW); N711[10] = (P7[11] + 2) // 2; assert N711[10] == 11
# D = the powers of 11 (1 included), for at most eleven elements
N11POW = {2: 0, 3: 3, 4: 0, 5: 10, 6: 0, 7: 35, 8: 0, 9: 126, 10: 1}
OM11POW = {1: 0, 2: 2, 3: 0, 4: 6, 5: 0, 6: 20, 7: 0, 8: 70, 9: 0}
# ---------- pure powers of 5
T5 = pureq(5, M, True)
HEAVY = {k: v for k, v in T5.items() if len(k[0]) == 1 and k[1] == 0}
NOTHEAVY = {k: v for k, v in T5.items() if k not in HEAVY}
SECOND5 = max(NOTHEAVY.values())
NP = {10: 2, 12: 8, 14: 34}; NS = {2: 2, 4: 6, 6: 20, 8: 70}        # N' of ten, twelve, fourteen; N of 2, 4, 6, 8 (sum 0)
def tprod(big, others):
    w = NP[big]
    for c in others: w *= NS[c]
    return w
TWO = {  # level i of 5 when a higher level has a signing outside F_0: (structure, the other classes) -> (Tool 1 for level i, |T(B,i)| at most)
    '(14,2,2,2,2)': (T5[(((14, 2, 2, 2, 2),), 0)], tprod(14, (2, 2, 2, 2))),
    '(12,4,2,2,2)': (T5[(((12, 4, 2, 2, 2),), 0)], tprod(12, (4, 2, 2, 2))),
    '(10,6,2,2,2)': (T5[(((10, 6, 2, 2, 2),), 0)], tprod(10, (6, 2, 2, 2))),
    '(10,4,4,2,2)': (T5[(((10, 4, 4, 2, 2),), 0)], tprod(10, (4, 4, 2, 2))),
    '(12,2,2,2,2) and a class of two': (T5[(((12, 2, 2, 2, 2),), 2)], tprod(12, (2, 2, 2, 2, 2))),
    '(10,4,2,2,2) and a class of two': (T5[(((10, 4, 2, 2, 2),), 2)], tprod(10, (4, 2, 2, 2, 2))),
    '(10,2,2,2,2) and a class of four': (T5[(((10, 2, 2, 2, 2),), 4)], tprod(10, (2, 2, 2, 2, 4))),
    '(10,2,2,2,2) and two classes of two': (T5[(((10, 2, 2, 2, 2),), 4)], tprod(10, (2, 2, 2, 2, 2, 2))),
    '(2,2,2,2,2), a class of ten and a class of two': (T5[(((2, 2, 2, 2, 2),), 12)], tprod(10, (2, 2, 2, 2, 2, 2))),
    '(2,2,2,2,2) and a class of twelve': (T5[(((2, 2, 2, 2, 2),), 12)], tprod(12, (2, 2, 2, 2, 2))),
    '(4,2,2,2,2) and a class of ten': (T5[(((4, 2, 2, 2, 2),), 10)], tprod(10, (4, 2, 2, 2, 2)))}
TWO_NOTHEAVY = max(a + b for k, (a, b) in TWO.items() if ' ' in k)
# ---------- the level of 7, cofactor a power of 5
T7, W7, OMEGA5 = level(7, M, N5POW, OM5POW)
def nosingle7(s, R):
    """s: seven sizes >= 2 (non-increasing), R = 22 - sum(s): signings OUTSIDE F_0 bad at some 7^l 5^k, at most (part 2, Lemma C22, q = 7)"""
    WR = OMEGA5(R)
    if WR == 0: return 0
    if min(s) >= 3:
        assert s == (4, 3, 3, 3, 3, 3, 3) and R == 0
        return 6 * 3 ** 5
    rest = list(s); rest.remove(2); tot = 0
    alleven = all(r % 2 == 0 for r in s)
    for sigma in (2, 0):                       # sigma(P) = +-2 (2 patterns of P in all) or 0 (2 patterns)
        norm = 1; allp = 1
        for r in rest:
            if r % 2 == 0:
                nn = comb(r, r // 2 + 1) if sigma else comb(r, r // 2); ee = {8: 1, 10: 4}.get(r, 0)
            else:
                nn = 0; ee = {3: 1 if sigma else 0, 5: 3, 7: 10, 9: 35}[r]
            norm *= nn; allp *= nn + ee
        allzero = sigma == 0 and alleven and R not in (5, 7)
        tot += 2 * (allp - (norm if allzero else 0)) * WR
    return tot
NS7 = {}
for tot in range(14, M + 1):
    for s in partitions(tot, 7):
        if min(s) >= 2: NS7[(s, M - tot)] = nosingle7(s, M - tot)
F22 = {((10, 2, 2, 2, 2, 2, 2), 0): 128, ((7, 5, 2, 2, 2, 2, 2), 0): 128}          # Lemma F22: the further live levels of 7
NS7F = {k: v + F22.get(k, 0) for k, v in NS7.items()}
T7PURE = pureq(7, M, True)
# ---------- the levels of 11, 13, 17, 19, every cofactor prime to 3
T11, W11, _o = level(11, M, NANY, OMANY); T13, W13, _o = level(13, M, NANY, OMANY)
T17, W17, _o = level(17, M, NANY, OMANY); T19, W19, _o = level(19, M, NANY, OMANY)
# ---------- the same levels at divisors prime to 15
T11_15, _w, _o = level(11, M, N7POW, OM7POW); T13_15, _w, _o = level(13, M, N711, OM7POW)
T17_15, _w, _o = level(17, M, N7POW, OM7POW); T19_15, _w, _o = level(19, M, N7POW, OM7POW)
T13_11, _w, _o = level(13, M, N11POW, OM11POW)
singles = lambda k: k[0].count(1)
# ---------- sixteen elements at divisors prime to 15 (Remark R14)
T7PURE16 = pureq(7, 16, True); T11_16, _w, _o = level(11, 16, N7POW, OM7POW); T13_16, _w, _o = level(13, 16, N7POW, OM7POW)
A16 = max(T7PURE16.values()) + max(T11_16.values()) + max(T13_16.values())
M5 = max(T5.values()); M7S = max(T7.values()); M7N = max(NS7F.values()); M7 = max(M7S, M7N)
M11 = max(max(T11.values()), 2); M13 = max(T13.values()); M17 = max(T17.values()); M19 = max(T19.values())
CRUDE = SECOND5 + M7 + M11 + M13 + M17 + M19
if __name__ == '__main__':
    print('seventeen, pure powers of 5, from the top:', line(top(T5_17, 4)))
    print('twenty-two, pure powers of 5, sum not 0, one full group that is all of B (the heavy lists):', line(sorted(HEAVY.items(), key=lambda kv: -kv[1])))
    print('twenty-two, pure powers of 5, sum not 0, every other structure, from the top:', line(top(NOTHEAVY, 10)))
    print('two levels of 5 (Tool 1 for the lower level, |T| at most):', '; '.join('%s: %d + %d' % (k, a, b) for k, (a, b) in TWO.items()), ' largest sum outside the heavy lists:', TWO_NOTHEAVY)
    print('twenty-two, level of 7, a full group with a single element, from the top:', line(top(T7, 12)))
    print('twenty-two, level of 7, the full group without a single element, from the top:', line(top(NS7, 14)), ' number of structures:', len(NS7))
    print('with the further levels (Lemma F22):', line(top(NS7F, 4)))
    print('W7(R), R = 0..15:', [W7(r) for r in range(16)], ' Omega5(R), R = 0..8:', [OMEGA5(r) for r in range(9)])
    print('twenty-two, level of 11, from the top:', line(top(T11, 10)), ' structures with a number:', len(nonzero(T11)))
    print('twenty-two, level of 13, from the top:', line(top(T13, 8)))
    print('twenty-two, level of 17:', line(nonzero(T17))); print('twenty-two, level of 19:', line(nonzero(T19)))
    print('twenty-two, pure powers of 7, sum not 0, from the top:', line(top(T7PURE, 12)))
    print('twenty-two, level of 11 at divisors prime to 15 (cofactor a power of 7):', line(nonzero(T11_15)))
    print('   the least number of single elements among these:', min(singles(k) for k, v in nonzero(T11_15)), '; the largest number with at most eight single elements:', max(v for k, v in nonzero(T11_15) if singles(k) <= 8))
    print('twenty-two, level of 13 at divisors prime to 15 (cofactor 7^b 11^a):', line(nonzero(T13_15)))
    print('   the least number of single elements among these:', min(singles(k) for k, v in nonzero(T13_15)))
    print('twenty-two, level of 13, cofactor a power of 11:', line(nonzero(T13_11)))
    print('twenty-two, level of 17 at divisors prime to 15:', line(nonzero(T17_15)), '; level of 19:', line(nonzero(T19_15)) or 'none')
    print('sixteen at divisors prime to 15: pure powers of 7:', line(top(T7PURE16, 4)), '; level of 11:', line(nonzero(T11_16)), '; level of 13:', line(nonzero(T13_16)) or 'none', '; sum of the largest:', A16)
    print('M5, SECOND5, M7 (single; no single with F22), M11, M13, M17, M19 =', M5, SECOND5, M7S, M7N, M11, M13, M17, M19)
    print('not heavy: at most', SECOND5, '+', M7, '+', M11, '+', M13, '+', M17, '+', M19, '=', CRUDE)
    # ---- the assertions: every number that result.md quotes
    assert len(HEAVY) == 10 and all(all(r % 2 == 0 for r in k[0][0]) for k in HEAVY)
    H = {k[0][0]: v for k, v in HEAVY.items()}
    assert H == {(6, 4, 4, 4, 4): 7692, (6, 6, 4, 4, 2): 7200, (8, 4, 4, 4, 2): 7168, (6, 6, 6, 2, 2): 6750, (8, 6, 4, 2, 2): 6720, (10, 4, 4, 2, 2): 6720,
                 (12, 4, 2, 2, 2): 6336, (10, 6, 2, 2, 2): 6300, (8, 8, 2, 2, 2): 6272, (14, 2, 2, 2, 2): 6006}, H
    assert SECOND5 == 4100 and NOTHEAVY[(((4, 4, 4, 4, 4),), 2)] == 4100 and TWO_NOTHEAVY == 3552
    assert {k: v for k, v in TWO.items() if ' ' not in k} == {'(14,2,2,2,2)': (6006, 544), '(12,4,2,2,2)': (6336, 384), '(10,6,2,2,2)': (6300, 320), '(10,4,4,2,2)': (6720, 288)}
    assert M7S == 3466 and T7[((13, 4, 1, 1, 1, 1, 1), 0)] == 3466 and T7[((16, 1, 1, 1, 1, 1, 1), 0)] == 3432
    assert M7N == 1458 and NS7F[((4, 3, 3, 3, 3, 3, 3), 0)] == 1458 and NS7F[((7, 5, 2, 2, 2, 2, 2), 0)] == 1020 + 128 and NS7F[((10, 2, 2, 2, 2, 2, 2), 0)] == 684 + 128, (M7N, top(NS7F, 3), NS7[((10, 2, 2, 2, 2, 2, 2), 0)])
    assert M11 == 330 and T11[((12,) + (1,) * 10, 0)] == 330 and M13 == 92 and M17 == 8 and M19 == 2
    assert CRUDE == 7998
    tp = top(T7PURE, 6)
    assert [v for k, v in tp] == [512, 480, 450, 448, 420, 256] and [k for k, v in tp[:5]] == [(((4, 4, 4, 4, 2, 2, 2),), 0), (((6, 4, 4, 2, 2, 2, 2),), 0), (((6, 6, 2, 2, 2, 2, 2),), 0), (((8, 4, 2, 2, 2, 2, 2),), 0), (((10, 2, 2, 2, 2, 2, 2),), 0)], tp
    assert max(T11_15.values()) == 70 and min(singles(k) for k, v in nonzero(T11_15)) == 7 and max(v for k, v in nonzero(T11_15) if singles(k) <= 8) == 60
    assert max(T13_15.values()) == 22 and min(singles(k) for k, v in nonzero(T13_15)) == 10
    assert nonzero(T13_11) == [(((10,) + (1,) * 12, 0), 2)] and nonzero(T17_15) == [(((6,) + (1,) * 16, 0), 2)] and not nonzero(T19_15)
    assert A16 == 10
    print('all assertions hold')
