"""N24: tables by structure for twenty-four elements at divisors prime to 3 (Lemmas C24, A24, N24 of result.md).
The functions partitions, allparts, pureq, level, top, nonzero, short, line are copied from N22's tab22.py (round23/n22;
there: from T20's tables20.py and T18's tables18.py).  New here: the numbers up to nineteen elements, the general
`nosingle7` (full groups of 7 without a single element, sizes up to twelve, all sizes at least three), the list of
Lemma F24 (`F24B`), `levelone`, rule E for the level of 5 (`ruleE`), the two-level list, eighteen elements at divisors
prime to 15, and the sums.  Every number that result.md quotes is asserted at the end."""
from math import comb
from functools import lru_cache
M = 24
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
def prod(it):
    w = 1
    for x in it: w *= x
    return w
# ---------- the numbers (valid in the sense of Tool B; sources in result.md, part 2, "The numbers")
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544}              # |N'| of r elements at most (r even)
NU = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1202, 17: 4448, 19: 16668}     # |N| of r elements at most (r odd)
ANYB = {u: (NU[u] if u % 2 else Z(u) + NP[u]) for u in range(1, 20)}             # D = all positive integers prime to 3
P5B = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70, 12: 932, 13: 252, 14: 3466, 15: 924, 16: 13006, 17: 3432, 18: Z(18) + NP[18], 19: 12870}   # D = the powers of 5
half = lambda Bd, rmax: {r: Bd[r + 1] // 2 for r in range(2, rmax + 1)}
N5POW = half(P5B, 18); OM5POW = {u: P5B[u] for u in range(1, 18)}
assert all(N5POW[r] == v for r, v in {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127, 10: 35, 11: 466, 12: 126, 13: 1733, 14: 462, 15: 6503, 16: 1716}.items())   # N22's list
NANY = half(ANYB, 18); OMANY = {u: ANYB[u] for u in range(1, 18)}
assert all(NANY[r] == v for r, v in {2: 0, 3: 3, 4: 1, 5: 10, 6: 4, 7: 35, 8: 13, 9: 127, 10: 46, 11: 466, 12: 165}.items())                                           # N22's list
# D = the powers of 7 (1 included): odd numbers of elements below nineteen by Tool 1 for 7 (one level: Q3's Remark 6.1); even ones: Fact E, Fact E14, Remark R16
P7 = {u: max(pureq(7, u, False).values()) for u in (7, 9, 11, 13, 15, 17)}; assert P7 == {7: 2, 9: 6, 11: 20, 13: 70, 15: 252, 17: 924}, P7
P7B = {u: (P7.get(u, 0) if u % 2 else Z(u) + {14: 2, 16: 10}.get(u, 0)) for u in range(1, 18)}
N7POW = half(P7B, 16); OM7POW = {u: P7B[u] for u in range(1, 17)}
assert all(N7POW[r] == v for r, v in {2: 0, 3: 3, 4: 0, 5: 10, 6: 1, 7: 35, 8: 3, 9: 126, 10: 10, 11: 462, 12: 35}.items())                                            # N22's list
def levelone(q, m, n, om):
    """as `level`, for a level with exactly ONE full group (it has a single element): the R others in subclasses of groups that are not full"""
    _t, _w, Om = level(q, m, n, om); out = {}
    for tot in range(q, m + 1):
        for s in partitions(tot, q):
            if 1 in s: out[(s, m - tot)] = 2 * prod(n[r] for r in s if r >= 2) * Om(m - tot)
    return out
# D = {7^b 11^a}: eleven and thirteen elements can have a level of 11
K11_11 = max(level(11, 11, N7POW, OM7POW)[0].values()); K11_13 = max(level(11, 13, N7POW, OM7POW)[0].values()); assert (K11_11, K11_13) == (2, 6), (K11_11, K11_13)
B711 = dict(P7B); B711[11] += K11_11; B711[13] += K11_13; assert (B711[11], B711[13]) == (22, 76)
N711 = half(B711, 12); OM711 = {u: B711[u] for u in range(1, 12)}
# D = the powers of 11 (1 included), at most thirteen elements
P11_13 = max(pureq(11, 13, False).values()); assert P11_13 == 6
B11 = {u: (Z(u) if u % 2 == 0 else {11: 2, 13: P11_13}.get(u, 0)) for u in range(1, 14)}
N11POW = half(B11, 12); OM11POW = {u: B11[u] for u in range(1, 12)}
# ---------- sixteen and eighteen elements at divisors prime to 15 (N22's Remark R16 again; Remark R18)
def prime15(m):
    a = max(pureq(7, m, True).values()); b = max(level(11, m, N7POW, OM7POW)[0].values()); c = max(level(13, m, N711, OM711)[0].values())
    d = max(level(17, m, N7POW, OM7POW)[0].values()) if m >= 17 else 0
    return a, b, c, d
A16P = prime15(16); A18P = prime15(18); A16 = sum(A16P); A18 = sum(A18P)
# ---------- pure powers of 5
T5 = pureq(5, M, True)
HEAVY = {k: v for k, v in T5.items() if len(k[0]) == 1 and k[1] == 0}
NOTHEAVY = {k: v for k, v in T5.items() if k not in HEAVY}
AMAX = 2056
G16 = 8; G18 = 32                       # given: R14a's Fact E16, T18's Lemma N18 (a) (my Remarks R16, R18 have 10 and 40: A16, A18)
NPL = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 32, 16: 128}   # Proposition T24: patterns outside sum 0 on a class, bad at 5^k m with k a LIVE level
def ruleE(s, R):
    """one full group with even sizes s at the lowest level i of 5 with a signing, R <= 6 other elements:
    (five equal sums outside F_0, |T| at most, |T''| at most)"""
    pure = T5[((s,), R)]
    Tb = (prod(Z(c) + NPL[c] for c in s) - prod(Z(c) for c in s)) * Z(R)
    q = min(s); D = max(s); rest = list(s); rest.remove(q); rest.remove(D)
    assert all(c + q <= 12 for c in rest)
    if D + q <= 12: T2 = 0
    elif D + q == 14: T2 = 2 * prod(comb(c, c // 2 + 1) for c in rest) * Z(R)
    else: T2 = {16: G16, 18: G18}[D + q] * prod(Z(c) for c in rest) * Z(R)
    return pure, Tb, T2
HEAVYNUM = {k[0][0]: ruleE(k[0][0], 0) for k in HEAVY}
def heavy_number(s):
    """Lemma N24 (b): p + t + t'' + 2056; for a class of twelve p + t + 2056 (Proposition P24: t'' adds only where |A(B)| <= 2016)"""
    p, t, t2 = HEAVYNUM[s]
    if max(s) >= 12: return p + t + AMAX          # (ii) for twelve, (iii) for fourteen and sixteen (since the second looks)
    return p + t + t2 + AMAX
ISE = lambda k: len(k[0]) == 1 and all(r % 2 == 0 for r in k[0][0]) and k[1] in (2, 4, 6)
RULEE = {k: ruleE(k[0][0], k[1]) for k in NOTHEAVY if ISE(k) and T5[k] > 0}
def second_levels(k):
    """a structure of the lowest level with a signing that is not heavy and not under rule E: at most this many signings outside F_0 at higher powers of 5"""
    if len(k[0]) != 1 or k[0][0] not in ((2, 2, 2, 2, 2), (4, 2, 2, 2, 2), (6, 2, 2, 2, 2), (4, 4, 2, 2, 2)) or k[1] < 10: return 0
    s = k[0][0]; R = k[1]
    return max(NP[K0] * prod(Z(c) for c in s) * Z(R - K0) for K0 in (10, 12, 14) if K0 <= R)
OTHER5 = {k: v + second_levels(k) for k, v in NOTHEAVY.items() if not ISE(k)}
# ---------- the level of 7, cofactor a power of 5
T7, W7, OMEGA5 = level(7, M, N5POW, OM5POW)
def nosingle7(s, R):
    """s: seven sizes >= 2 (non-increasing), R = 24 - sum(s) other elements, in groups that are not full:
    signings OUTSIDE F_0 bad at some 7^l 5^k, at most (part 2, Lemma C24, q = 7)"""
    WR = OMEGA5(R)
    if WR == 0: return 0
    if min(s) >= 3:
        assert 3 in s and max(s) <= 6
        mx = {3: 3, 4: 6, 5: 10, 6: 20}; best = None
        for D in sorted(set(r for r in s if r % 2 == 0)):
            rest = list(s); rest.remove(3); rest.remove(D)
            w = P5B[D + 3] * prod(mx[r] for r in rest); best = w if best is None else min(best, w)
        assert best is not None, (s, R)
        return best * WR
    rest = list(s); rest.remove(2); tot = 0
    alleven = all(r % 2 == 0 for r in s)
    for sigma in (2, 0):                       # sigma(P) = +-2 (2 patterns of P in all) or 0 (2 patterns)
        norm = 1; allp = 1
        for r in rest:
            if r % 2 == 0:
                nn = comb(r, r // 2 + 1) if sigma else comb(r, r // 2); ee = NP[r + 2] // 2
            else:
                nn = 0; ee = (1 if sigma else 0) if r == 3 else P5B[r + 2] // 2
            norm *= nn; allp *= nn + ee
        if sigma == 0 and alleven and R in (0, 2, 4, 6, 8, 10):
            # all subclasses normal and the other elements of sum 0: the signing has sum 0 and is left out;
            # the R others do not have sum 0 in at most NZ patterns: none for R <= 8, 2 for R = 10 (one subclass of ten: Lemma N; two of five)
            NZ = 2 if R == 10 else 0
            tot += 2 * ((allp - norm) * WR + norm * NZ)
        else: tot += 2 * allp * WR
    return tot
NS7 = {}
for tot in range(14, M + 1):
    for s in partitions(tot, 7):
        if min(s) >= 2: NS7[(s, M - tot)] = nosingle7(s, M - tot)
# Lemma F24: the further live levels of 7 (every cofactor prime to 21)
B21 = dict(ANYB); B21[7] = 6            # seven elements at divisors prime to 21: the powers of 5 only
N21 = half(B21, 11)
@lru_cache(maxsize=None)
def plain(u):
    """a class of u elements modulo 7^l without a full group at level l': the largest product over its subclasses"""
    return 1 if u == 0 else max(prod(B21[x] for x in p) for p in allparts(u))
@lru_cache(maxsize=None)
def withfull(u):
    """a class of u <= 12 elements with a full group at level l' (it has a single element)"""
    best = 0
    for g in range(7, u + 1):
        for s in partitions(g, 7):
            if 1 in s: best = max(best, 2 * prod(N21[r] for r in s if r >= 2) * plain(u - g))
    return best
F24B = {}
for g in range(14, M + 1):
    for s in partitions(g, 7):
        if min(s) < 2: continue
        R = M - g; best = 0
        for out in ([()] if R == 0 else [p for p in allparts(R) if min(p) >= 2]):
            classes = list(s) + list(out); big = [c for c in classes if c >= 7]
            assert len(big) <= 2 and all(c <= 12 for c in big)
            if not big: continue
            rest = list(classes)
            for c in big: rest.remove(c)
            pr = prod(plain(c) for c in rest)
            if len(big) == 1: b = withfull(big[0]) * pr
            else: b = max(withfull(big[0]) * withfull(big[1]), withfull(big[0]) * plain(big[1]), withfull(big[1]) * plain(big[0])) * pr     # one level only has signings
            best = max(best, b)
        if best: F24B[(s, R)] = best
NS7F = {k: v + F24B.get(k, 0) for k, v in NS7.items()}
MIXED7 = 1536                                   # a full group with a single element beside one without: result.md, proof of Lemma C24 (7)
T7PURE = pureq(7, M, True)
# ---------- the levels of 11, 13, 17, 19, 23, every cofactor prime to 3
T11, W11, _o = level(11, M, NANY, OMANY); T13, W13, _o = level(13, M, NANY, OMANY)
T17, W17, _o = level(17, M, NANY, OMANY); T19, W19, _o = level(19, M, NANY, OMANY); T23, W23, _o = level(23, M, NANY, OMANY)
NOSINGLE11 = 8                                  # (4,2^10): 8; (3,3,2^9): 2; ((2^11); 2): 4  (result.md, Lemma S24 and the proof of Lemma C24 (11))
# ---------- the same levels at divisors prime to 15
T11_15, _w, _o = level(11, M, N7POW, OM7POW); T11_15one = levelone(11, M, N7POW, OM7POW)
T13_15, _w, _o = level(13, M, N711, OM711); T17_15, _w, _o = level(17, M, N7POW, OM7POW); T19_15, _w, _o = level(19, M, N7POW, OM7POW)
T13_11, _w, _o = level(13, M, N11POW, OM11POW)
singles = lambda k: k[0].count(1)
M5 = max(T5.values()); SECOND5 = max(NOTHEAVY.values()); M7S = max(T7.values()); M7N = max(NS7F.values()); M7 = max(M7S, M7N, MIXED7)
M11 = max(max(T11.values()), NOSINGLE11); M13 = max(T13.values()); M17 = max(T17.values()); M19 = max(T19.values()); M23 = max(T23.values())
OTHERS = M7 + M11 + M13 + M17 + M19 + M23
TOP7 = top(T7PURE, 12)
AM11 = max(max(T11_15.values()), NOSINGLE11); AM13 = max(T13_15.values()); AM17 = max(T17_15.values()); AM19 = max(T19_15.values())
OKEY = (((1, 1, 1, 1, 1), (15, 1, 1, 1, 1)), 0); RULEO = T5[OKEY] + 2 * G16 + AMAX          # Lemma O24, with Fact E16's 8
NHE = max(sum(v) for v in RULEE.values()) + AMAX
NHCRUDE = max(v for k, v in OTHER5.items() if k != OKEY) + OTHERS
NHBOUND = max(NHE, RULEO, NHCRUDE)
A7NEXT = TOP7[4][1]
if __name__ == '__main__':
    hv = sorted(HEAVYNUM.items(), key=lambda kv: -heavy_number(kv[0]))
    print('nineteen, seventeen: pure powers of 5, from the top:', line(top(pureq(5, 19, False), 3)), '|', line(top(pureq(5, 17, False), 2)))
    print('sixteen at divisors prime to 15 (pure 7, level of 11, of 13):', A16P, 'sum', A16, '; eighteen (pure 7, level of 11, of 13, of 17):', A18P, 'sum', A18)
    print('twenty-four, the thirteen heavy lists: five equal sums outside F_0 + |T| at most + |T″| at most + 2056:')
    for s, (a, b, c) in hv: print('   %s: %d + %d + %d + %d = %d' % (short(s), a, b, c, AMAX, a + b + c + AMAX) if max(s) < 12 else '   %s: %d + %d + %d = %d   (t″ = %d does not add: Proposition P24)' % (short(s), a, b, AMAX, heavy_number(s), c))
    print('twenty-four, pure powers of 5, sum not 0, every structure that is not heavy, from the top:', line(top(NOTHEAVY, 16)))
    re = sorted(RULEE.items(), key=lambda kv: -sum(kv[1]))
    print('rule E (one full group with even sizes and two, four or six other elements): pure + |T| + |T″| + 2056, from the top:')
    for k, (a, b, c) in re[:14]: print('   (%s; %d): %d + %d + %d + %d = %d' % (short(k[0][0]), k[1], a, b, c, AMAX, a + b + c + AMAX))
    print('   number of structures under rule E:', len(RULEE), ' the largest sum:', max(sum(v) for v in RULEE.values()) + AMAX)
    print('every other structure of the lowest level of 5 with a signing (with the higher levels), from the top:', line(top(OTHER5, 10)))
    print('twenty-four, level of 7, a full group with a single element, from the top:', line(top(T7, 12)))
    print('twenty-four, level of 7, the full group without a single element, from the top:', line(top(NS7, 14)), ' number of structures:', len(NS7))
    print('Lemma F24, by structure (at most), from the top:', line(top(F24B, 40)), ' structures with a number:', len(F24B))
    print('with the further levels (Lemma F24):', line(top(NS7F, 6)))
    print('twenty-four, level of 11, from the top:', line(top(T11, 10)))
    print('twenty-four, level of 13, from the top:', line(top(T13, 8)))
    print('twenty-four, level of 17:', line(top(T17, 6))); print('twenty-four, level of 19:', line(nonzero(T19))); print('twenty-four, level of 23:', line(nonzero(T23)) or 'none')
    print('M5, SECOND5, M7 (single; no single with F24; mixed), M11, M13, M17, M19, M23 =', M5, SECOND5, M7S, M7N, MIXED7, M11, M13, M17, M19, M23, ' sum of the last six (OTHERS):', OTHERS)
    print('twenty-four, pure powers of 7, sum not 0, from the top:', line(TOP7))
    nz = nonzero(T11_15one)
    print('twenty-four, level of 11 at divisors prime to 15 (cofactor a power of 7), from the top:', line(top(T11_15, 12)))
    print('   one full group only: structures with a number: %d; the least number of single elements among them: %d; with at most eight single elements, from the top: %s' % (len(nz), min(singles(k) for k, v in nz), line([kv for kv in nz if singles(kv[0]) <= 8][:6])))
    nz13 = nonzero(T13_15)
    print('twenty-four, level of 13 at divisors prime to 15 (cofactor 7^b 11^a), from the top:', line(nz13[:10]), ' the least number of single elements:', min(singles(k) for k, v in nz13))
    print('twenty-four, level of 13, cofactor a power of 11:', line(nonzero(T13_11)))
    print('twenty-four, level of 17 at divisors prime to 15:', line(nonzero(T17_15)), ' least number of single elements:', min(singles(k) for k, v in nonzero(T17_15)), '; level of 19:', line(nonzero(T19_15)) or 'none')
    print('at divisors prime to 15: AM11, AM13, AM17, AM19 =', AM11, AM13, AM17, AM19, 'sum', AM11 + AM13 + AM17 + AM19)
    print('not heavy: rule E at most', NHE, '; ((1^5) and (15,1^4); 0): at most', T5[OKEY], '+', 2 * G16, '+', AMAX, '=', RULEO, '; every other structure: at most', max(v for k, v in OTHER5.items() if k != OKEY), '+', OTHERS, '=', NHCRUDE, '; so at most', NHBOUND)
    print('at divisors prime to 15, B not one of the four full groups of 7 at the top: at most', A7NEXT, '+', AM11 + AM13 + AM17 + AM19, '=', A7NEXT + AM11 + AM13 + AM17 + AM19)
    # ---- the assertions: every number that result.md quotes
    assert len(HEAVY) == 13 and all(all(r % 2 == 0 for r in k[0][0]) for k in HEAVY)
    assert HEAVYNUM == {(6, 6, 4, 4, 4): (28872, 0, 0), (8, 4, 4, 4, 4): (28728, 0, 0), (10, 4, 4, 4, 2): (26880, 864, 0), (6, 6, 6, 4, 2): (27000, 0, 0), (8, 6, 4, 4, 2): (26880, 0, 0),
                        (12, 4, 4, 2, 2): (25344, 1152, 32), (10, 6, 4, 2, 2): (25200, 960, 0), (14, 4, 2, 2, 2): (24024, 1536, 192), (16, 2, 2, 2, 2): (22880, 2048, 256),
                        (8, 6, 6, 2, 2): (25200, 0, 0), (8, 8, 4, 2, 2): (25088, 0, 0), (12, 6, 2, 2, 2): (23760, 1280, 30), (10, 8, 2, 2, 2): (23520, 1120, 0)}, HEAVYNUM
    assert sorted(heavy_number(s) for s in HEAVYNUM) == sorted([30928, 30784, 29800, 29056, 28936, 28552, 28216, 27616, 26984, 27256, 27144, 27096, 26696])
    assert sorted(sum(v) + AMAX for v in HEAVYNUM.values()) == sorted([30928, 30784, 29800, 29056, 28936, 28584, 28216, 27808, 27240, 27256, 27144, 27126, 26696])     # without Proposition P24
    assert RULEE[(((14, 2, 2, 2, 2),), 2)] == (12012, 1024, 128) and RULEE[(((12, 4, 2, 2, 2),), 2)] == (12672, 768, 16)
    assert M5 == 28872 and SECOND5 == 15384 and NOTHEAVY[(((6, 4, 4, 4, 4),), 2)] == 15384 and NHE == 17440 and RULEO == 14942
    assert A16 == 10 and A18 == 40 and A16P == (8, 2, 0, 0) and A18P == (32, 6, 2, 0)
    assert M7S == 13006 and T7[((15, 4, 1, 1, 1, 1, 1), 0)] == 13006 and T7[((18, 1, 1, 1, 1, 1, 1), 0)] == 12870
    assert M7N == 5832 and NS7F[((4, 4, 4, 3, 3, 3, 3), 0)] == 5832 and max(F24B.values()) == 384 and len(F24B) == 10 and sorted(F24B.values()) == [256] * 5 + [384] * 5 and M7 == 13006, (M7N, top(NS7F, 3))
    N5X = dict(N5POW); N5X[17] = 10 ** 12; assert level(7, M, N5X, OM5POW)[0] == T7          # the number for eighteen elements (Lemma N18) enters nothing
    assert M11 == 1202 and T11[((14,) + (1,) * 10, 0)] == 1202 and M13 == 330 and M17 == 26 and M19 == 8 and M23 == 0 and OTHERS == 14572
    assert max(v for k, v in OTHER5.items() if k != OKEY) == 10296 and NHCRUDE == 24868 and NHBOUND == 24868 and OTHER5[OKEY] == 12870
    assert [v for k, v in TOP7[:8]] == [2048, 1920, 1800, 1792, 1680, 1680, 1584, 1024]
    assert [k for k, v in TOP7[:4]] == [(((4, 4, 4, 4, 4, 2, 2),), 0), (((6, 4, 4, 4, 2, 2, 2),), 0), (((6, 6, 4, 2, 2, 2, 2),), 0), (((8, 4, 4, 2, 2, 2, 2),), 0)]
    assert (AM11, AM13, AM17, AM19) == (252, 76, 6, 2) and A7NEXT + 336 == 2016
    assert min(singles(k) for k, v in nonzero(T11_15one)) == 6 and min(singles(k) for k, v in nonzero(T13_15)) == 9 and min(singles(k) for k, v in nonzero(T17_15)) == 15
    assert nonzero(T19_15) == [(((6,) + (1,) * 18, 0), 2)] and max(T13_11.values()) == 6 and len(nonzero(T13_11)) == 4
    assert [plain(u) for u in range(2, 8)] == [2, 0, 6, 2, 20, 6] and [withfull(u) for u in range(7, 13)] == [2, 0, 6, 2, 20, 6]
    assert max(v[0] + v[1] for v in RULEE.values()) == 15384 and RULEE[(((10, 4, 4, 2, 2),), 2)][:2] == (13440, 576)
    two = {k: v for k, v in OTHER5.items() if second_levels(k)}
    assert max(two.values()) == 8640 and two[(((4, 4, 2, 2, 2),), 10)] == 8640
    print('two levels of 5 with the class of ten or more outside the full group, from the top:', line(top(two, 5)))
    print('all assertions hold')
