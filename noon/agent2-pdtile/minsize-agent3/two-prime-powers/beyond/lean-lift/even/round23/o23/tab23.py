"""Role O23.  Crude tables by structure for twenty-three elements at divisors prime to 3, the cases of the first
split (21,1,1) outside the setting M, the numbers for the twenty-two elements D when B is heavy at 5, and the rows
of the first splits other than (21,1,1).  Numbers of signings.  The functions partitions, allparts, pure5, top,
nonzero are T19's (imported from the copy tab19.py; they do not depend on the number of elements).  level2 is
T19's function level, copied, with one change: it also returns its inner function W.  Written here: the numbers for
twenty-three; the rule for a full group of 7 without a single element for all shapes of at most twenty-three
elements (nosingle7_23); the rule for a full group of 11 without a single element (nosingle11); the crude bound for
a second live level of 7 (upper7); pureq (pure5 for any prime); row() with the numbers up to twenty-one; and, added
later (edit_tab1.py, edit_tab2.py), the crude numbers for every multiset of twenty-two elements (Lemma N22c: tb for
the levels of 5 above the lowest, nosingle7_out22 for a full group of 7 without a single element outside "sum 0")."""
from math import comb
from functools import lru_cache
from tab19 import partitions, allparts, pure5, top, nonzero
M = 23
# omega at powers of 5: the largest |P5| of u elements.  (8.2) to (8.8); A7, A9, A11 (6, 20, 70); Lemma N (252 + 2);
# N12 (924 + 8); T18's A13 (252); N14 (3432 + 34); A15 = T15's (B5) (924); N16 (12870 + 136); T17's (B5) (3432);
# T18's N18 (48620 + 544)
OM5 = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70, 12: 932, 13: 252, 14: 3466, 15: 924, 16: 13006, 17: 3432, 18: 49164}
N5 = {r: OM5[r + 1] // 2 for r in range(2, 18)}
# omega at any divisor prime to 3: the largest |N| of u elements.  (8.2) to (8.9), Lemma N, (8.11), N12, T13's Lemma B
# (330), N14 (3432 + 34)
OMANY = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26, 10: 254, 11: 92, 12: 932, 13: 330, 14: 3466}
NANY = {r: OMANY[r + 1] // 2 for r in range(2, 14)}
def level2(q, m, n, om, nosingle):
    """T19's function level (tab19.py), copied; it returns the table AND the function W"""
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
        if 1 not in s: return nosingle(s)
        w = 2
        for r in s:
            if r >= 2: w *= n[r]
        return w
    @lru_cache(maxsize=None)
    def W(R):
        best = Omega(R)
        for tot in range(q, R + 1):
            for s in partitions(tot, q): best = max(best, full(s) * W(R - tot))
        return best
    out = {}
    for tot in range(q, m + 1):
        for s in partitions(tot, q): out[(s, m - tot)] = full(s) * W(m - tot)
    return out, W
def nosingle7_23(s):
    """a full group at a level of 7 without a single element, cofactor a power of 5; all shapes with at most
    twenty-three elements.  c = the number of subclasses of two.  c >= 1: T19's rule (the subclasses of two have one
    sum 0, 2 or -2; a subclass T of r >= 3 elements has, given the signs of one subclass of two, at most
    floor(omega(r+2)/2) patterns; sum +-2: 2 * prod; sum 0: 2^c * prod, and none if some subclass has three elements).
    c = 0: the shapes are (3^7), (4,3^6), (5,3^6), (4,4,3^5).  The subclasses of three have one sum t (two of them give
    a signing of six elements in P5, which has sum 0): 2 * 3^k + 2 patterns on k of them.  A subclass of five has the
    same sum t (eight elements: sum 0).  A subclass of four has, given the signs of one subclass of three, at most
    floor(omega(7)/2) = 3 patterns."""
    assert len(s) == 7 and min(s) >= 2 and sum(s) <= 23
    c = sum(1 for r in s if r == 2)
    if c == 0:
        if s == (3,) * 7: return 2 * 3 ** 7 + 2
        if s == (4,) + (3,) * 6: return (2 * 3 ** 6 + 2) * (OM5[7] // 2)
        if s == (5,) + (3,) * 6: return 2 * comb(5, 3) * 3 ** 6 + 2 * comb(5, 4)
        if s == (4, 4) + (3,) * 5: return (2 * 3 ** 5 + 2) * (OM5[7] // 2) ** 2
        raise ValueError(s)
    w = 1
    for r in s:
        if r >= 3: w *= OM5[r + 2] // 2
    if 3 in s: return 2 * w
    return 2 * w + 2 ** c * w
def nosingle11(s):
    """a full group at a level of 11 without a single element, any cofactor prime to 3 and 11: (2^11), where the
    eleven subclasses have one sum (2 + 2^11 signings; with twenty-three elements one element is left over and there
    is no signing at all), or (3,2^10), where the class of three has three equal signs and the others the other sign
    (2 signings)."""
    if s == (2,) * 11: return 2 + 2 ** 11
    if s == (3,) + (2,) * 10: return 2
    raise ValueError(s)
def nosingle11_out(s):
    """twenty-two elements, the full group (2^11), outside "sum 0": the 2 signings with twenty-two equal signs"""
    assert s == (2,) * 11
    return 2
def pureq(q, m, need_nonzero_sum):
    """T19's pure5 for any prime q: dict structure -> the number of signings with q equal sums in every full group
    and all sums 0 in the other groups (with need_nonzero_sum: outside "sum 0"); structure = (full groups, R)"""
    gs = []
    for tot in range(q, m + 1):
        for s in partitions(tot, q):
            if len({r % 2 for r in s}) == 1: gs.append(s)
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
assert pureq(5, 19, False) == pure5(19, False) and pureq(5, 18, True) == pure5(18, True)
def pure7(s):
    """one full group of 7 with the sizes s: the number of signings with seven equal sums (O21's function)"""
    if len({r % 2 for r in s}) > 1: return 0
    tot = 0
    for t in range(-min(s), min(s) + 1, 2):
        w = 1
        for r in s: w *= comb(r, (r + t) // 2)
        tot += w
    return tot
# ---------- twenty-three elements, prime by prime
T5_23 = pure5(M, False)
T7_23_first, W7 = level2(7, M, N5, OM5, nosingle7_23)
@lru_cache(maxsize=None)
def P7(R):
    """the R elements outside the full group, in classes modulo 7^l: the largest product of W7 over the classes"""
    if R == 0: return 1
    best = 0
    for p in allparts(R):
        w = 1
        for u in p: w *= W7(u)
        best = max(best, w)
    return best
def upper7(s, R):
    """crude bound for the signings bad at 7^(l')*5^k, l' the second live level of 7, when the first live level has a
    full group with the sizes s and R further elements: every class modulo 7^l has W7(size) patterns at most (its
    groups at level l' are flat), and some class has at least seven elements"""
    if max(s) < 7 and R < 7: return 0
    w = P7(R)
    for r in s: w *= W7(r)
    return w
UPPER7 = {k: upper7(*k) for k in T7_23_first}
T7_23 = {k: T7_23_first[k] + UPPER7[k] for k in T7_23_first}
T11_23, W11 = level2(11, M, NANY, OMANY, nosingle11); T13_23, W13 = level2(13, M, NANY, OMANY, None)
T17_23, W17 = level2(17, M, NANY, OMANY, None); T19_23, W19 = level2(19, M, NANY, OMANY, None); T23_23, W23 = level2(23, M, NANY, OMANY, None)
HEAVY5 = (((19, 1, 1, 1, 1),), 0); HEAVY7 = ((17, 1, 1, 1, 1, 1, 1), 0); S153 = ((15, 3, 1, 1, 1, 1, 1), 0)
MAX5 = max(T5_23.values()); SEC5 = max(v for k, v in T5_23.items() if k != HEAVY5)
MAX7 = max(T7_23.values()); SEC7 = max(v for k, v in T7_23.items() if k != HEAVY7)
MAX11, MAX13, MAX17, MAX19, MAX23 = (max(t.values()) for t in (T11_23, T13_23, T17_23, T19_23, T23_23))
REST = MAX11 + MAX13 + MAX17 + MAX19 + MAX23
N23_CRUDE = MAX5 + MAX7 + REST
E7_HEAVY = 2 * comb(17, 9)          # heavy at 7 and (heavy at 5 or the modulus prime to 5): N_7(B) = E_7(B)
N23_H5H7 = MAX5 + E7_HEAVY + REST; N23_H5 = MAX5 + SEC7 + REST; N23_NOT5 = SEC5 + MAX7 + REST
N23 = max(N23_H5H7, N23_H5, N23_NOT5)
X23 = 2 * comb(21, 11)
# heavy at 5: N_7(B) exactly where the first live level of 7 is one full group with a single element that holds all of B
T7H = {k: (pure7(k[0]) if (k[1] == 0 and 1 in k[0]) else v) for k, v in T7_23.items()}
THIRD7H = max(v for k, v in T7H.items() if k not in (HEAVY7, S153))
PURE7_153 = pure7(S153[0])
NUP_10_12 = (2, 8)          # Lemma N (ten elements: |N'| <= 2), T12's Lemma N12 (twelve: |N'| <= 8)
# ---------- the twenty-two elements D = B less one element, B heavy at 5
T7P_22 = pureq(7, 22, True); PURE7_22 = max(T7P_22.values())     # one level of 7, pure, outside "sum 0"
LIVE7_22 = (22 - 1) // (7 - 1)                                   # (F3)
N7_19 = 3466                                                     # T19's Lemma B19 (B7): |N_7| of nineteen elements
T11_22, _ = level2(11, 22, NANY, OMANY, nosingle11_out); T13_22, _ = level2(13, 22, NANY, OMANY, None)
T17_22, _ = level2(17, 22, NANY, OMANY, None); T19_22, _ = level2(19, 22, NANY, OMANY, None)
D11, D13, D17, D19 = (max(t.values()) for t in (T11_22, T13_22, T17_22, T19_22))
DREST = D11 + D13 + D17 + D19
D22_E5 = LIVE7_22 * PURE7_22 + N7_19 + DREST                     # |N'(D)|, B heavy at 5 (Lemma E23)
D22_153 = pure7((11, 3, 1, 1, 1, 1, 1)) + DREST                  # |N'(D)|, B heavy at 5 with ((15,3,1^5); 0) at 7 (Lemma C23)
CASE_NOT5_0 = X23 + SEC5 + MAX7 + REST                           # (O2) without the twenty-two elements
CASE_O3_OTHER = X23 + MAX5 + THIRD7H + REST + D22_E5
CASE_O3_153 = X23 + MAX5 + PURE7_153 + REST + D22_153
TARGET = 947100
# ---------- every multiset of twenty-two elements, crude (Lemma N22c)
T5P_22 = pure5(22, True); PURE5_22 = max(T5P_22.values())        # one level of 5, pure, outside "sum 0" (Tool 1)
OM5OUT = {u: (OM5[u] if u % 2 else {10: 2, 12: 8, 14: 34}.get(u, 0)) for u in range(1, 15)}   # the largest |P5 outside "sum 0"| of u elements
def tb(sizes):
    """the classes modulo 5^i have the sizes given: a bound for the signings outside "sum 0" whose restriction to
    every class c lies in P5(c): some class has a restriction outside "sum 0" """
    tot = 0
    for j, c0 in enumerate(sizes):
        w = OM5OUT[c0]
        for k, c in enumerate(sizes):
            if k != j: w *= OM5[c]
        tot += w
    return tot
TB_22 = {p: tb(p) for k in range(5, 12) for p in partitions(22, k) if min(p) >= 2}
TMAX_22 = max(TB_22.values())
T7_22_all, W7_22 = level2(7, 22, N5, OM5, nosingle7_23)
def t_pat(r, s):
    """a subclass T of r >= 3 elements in a full group of 7 without a single element: the number of patterns on T,
    given the signs of one subclass of two with the sum s (0 or +-2)"""
    if r == 3: return 0 if s == 0 else 1
    b = OM5[r + 2] // 2
    if r in (4, 6): return min(b, comb(r, (r + s) // 2))        # six or eight elements: sum 0, so T has the sum s
    return b
NPR = {8: NUP_10_12[0] // 2, 10: NUP_10_12[1] // 2}              # T with the pair in N' of ten, twelve elements
def om_parts(R, need_odd):
    """the largest product of omega (powers of 5) over the partitions of R (with need_odd: with an odd part)"""
    if R == 0: return 0 if need_odd else 1
    best = 0
    for p in allparts(R):
        if need_odd and all(u % 2 == 0 for u in p): continue
        w = 1
        for u in p: w *= OM5[u]
        best = max(best, w)
    return best
def nosingle7_out22(s, R):
    """twenty-two elements, one level of 7, cofactor a power of 5: the signings OUTSIDE "sum 0" when the one full
    group without a single element has the sizes s and the R other elements lie in groups that are not full"""
    assert len(s) == 7 and min(s) >= 2 and sum(s) + R == 22
    c = sum(1 for r in s if r == 2)
    if c == 0:
        if s == (3,) * 7: return 0                               # one element is left over
        assert s == (4,) + (3,) * 6
        return (2 * 3 ** 6 + 2) * (OM5[7] // 2)
    big = [r for r in s if r >= 3]
    two = 2 * om_parts(R, False)
    for r in big: two *= t_pat(r, 2)
    w0 = 1
    for r in big: w0 *= t_pat(r, 0)
    if any(r % 2 for r in big): zero = 2 ** c * w0 * om_parts(R, False)
    else:
        zero = 2 ** c * w0 * om_parts(R, True)
        for j, r0 in enumerate(big):
            if r0 in NPR:
                w = NPR[r0]
                for k, r in enumerate(big):
                    if k != j: w *= t_pat(r, 0)
                zero += 2 ** c * w * om_parts(R, False)
    return two + zero
T7_22 = {k: (v if 1 in k[0] else nosingle7_out22(*k)) for k, v in T7_22_all.items()}
PL7_22 = max(T7_22.values())                                     # one level of 7 outside "sum 0", any structure
N5_22 = PURE5_22 + TMAX_22                                       # |N_5(D) outside "sum 0"|
N22C = N5_22 + LIVE7_22 * PL7_22 + DREST
# ---------- the rows by 3-split
BAD = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046, 15: 4654, 16: 15218, 17: 17394, 18: 57604, 19: 65526, 20: 219190, 21: 248462}
NUP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544, 20: 2178}        # N' of an even number of elements
NU = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1204, 17: 4448, 19: 16668, 21: 62838}
for r, v in NUP.items(): NU[r] = comb(r, r // 2) + v
def msum(a, b, c):
    return sum(comb(a, (a + t) // 2) * comb(b, (b + t) // 2) * comb(c, (c + t) // 2) for t in range(-c, c + 1, 2))
def row(split, N=None):
    """(N, II outside N, III) for a 3-split other than (21,1,1); bounds (T19's row with the numbers up to twenty-one;
    for (17,3,3) the rule of O21's Proposition E4: II <= M + 3 * nu'(20))"""
    if N is None: N = N23
    s = [c for c in split if c > 0]
    if len(s) == 1: return (N, 0, 0)
    if len(s) == 2:
        a, b = s
        if b == 1: return (N, 0, 0)
        return (N, 0, BAD[a] * BAD[b])
    a, b, c = s
    if c == 1: return (N, 2 * (NU[a + 1] // 2) * (NU[b + 1] // 2), 0)
    III = BAD[a] * BAD[b] * BAD[c]
    if a % 2 and b % 2 and c % 2:
        if (a, b, c) == (17, 3, 3): II = msum(a, b, c) + 3 * NUP[20]
        else: II = msum(a, b, c) + NUP[a + b] * 2 ** c + NUP[a + c] * 2 ** b + NUP[b + c] * 2 ** a
    else:
        odd = [x for x in s if x % 2][0]; ev = [x for x in s if x % 2 == 0]
        II = min(NU[ev[0] + odd] * 2 ** ev[1], NU[ev[1] + odd] * 2 ** ev[0])
    return (N, II, III)
SPLITS = [(M,)] + [(a, M - a) for a in range(M - 1, M // 2, -1)] + [(a, b, M - a - b) for a in range(M - 2, 0, -1) for b in range(a, 0, -1) if 0 < M - a - b <= b]
MAIN = (21, 1, 1)
ROWS = [s for s in SPLITS if s != MAIN]
TOP_ROW = max((sum(row(s)), s) for s in ROWS)
if __name__ == '__main__':
    print('twenty-three, pure powers of 5:', top(T5_23, 8))
    print('twenty-three, level of 7 (first live level, with the crude bound for the second live level added):', top(T7_23, 12))
    print('twenty-three, level of 7, the full groups without a single element: (structure, first level, second level added), the twelve largest sums:', sorted(((k, T7_23_first[k], UPPER7[k]) for k in T7_23 if 1 not in k[0] and T7_23[k]), key=lambda t: -(t[1] + t[2]))[:12])
    print('twenty-three, level of 7: the largest bound added for a second live level:', max(UPPER7.values()), [k for k, v in UPPER7.items() if v == max(UPPER7.values())], '; structures with a single element and a bound added:', [k for k, v in UPPER7.items() if v and 1 in k[0]])
    print('twenty-three, level of 7, the shapes without a subclass of two:', [(k, v) for k, v in T7_23_first.items() if 1 not in k[0] and 2 not in k[0]])
    print('twenty-three, level of 11:', top(T11_23, 8)); print('twenty-three, level of 11, the full groups without a single element:', [(k, v) for k, v in T11_23.items() if 1 not in k[0]])
    print('twenty-three, level of 13:', top(T13_23, 6))
    print('twenty-three, level of 17:', nonzero(T17_23)[:6]); print('twenty-three, level of 19:', nonzero(T19_23)); print('twenty-three, level of 23:', nonzero(T23_23))
    print('largest and second: at 5:', MAX5, SEC5, ' at 7:', MAX7, SEC7, '; structures with the largest at 5:', [k for k, v in T5_23.items() if v == MAX5], 'at 7:', [k for k, v in T7_23.items() if v == MAX7], '; with the second at 5:', [k for k, v in T5_23.items() if v == SEC5], 'at 7:', [k for k, v in T7_23.items() if v == SEC7])
    print('crude: %d + %d + %d + %d + %d + %d + %d = %d' % (MAX5, MAX7, MAX11, MAX13, MAX17, MAX19, MAX23, N23_CRUDE))
    print('rest (11, 13, 17, 19, 23) = %d + %d + %d + %d + %d = %d' % (MAX11, MAX13, MAX17, MAX19, MAX23, REST))
    print('|N(B)|: heavy at 5 and at 7: %d + %d + %d = %d; heavy at 5, not at 7: %d + %d + %d = %d; not heavy at 5: %d + %d + %d = %d; so at most %d' % (MAX5, E7_HEAVY, REST, N23_H5H7, MAX5, SEC7, REST, N23_H5, SEC5, MAX7, REST, N23_NOT5, N23))
    print('X = 2*C(21,11) =', X23)
    print('heavy at 5, the first live level of 7 one full group with a single element holding all of B: the five largest exact numbers:', sorted(((v, k) for k, v in T7H.items() if k[1] == 0 and 1 in k[0]), reverse=True)[:5])
    print('heavy at 5, the largest number at 7 outside ((17,1^6); 0) and ((15,3,1^5); 0):', THIRD7H, [k for k, v in T7H.items() if v == THIRD7H and k not in (HEAVY7, S153)], '; the largest that is not exact:', max(v for k, v in T7H.items() if not (k[1] == 0 and 1 in k[0])), [k for k, v in T7H.items() if not (k[1] == 0 and 1 in k[0]) and v == max(v2 for k2, v2 in T7H.items() if not (k2[1] == 0 and 1 in k2[0]))])
    print('twenty-two elements, one level of 7, pure, outside sum 0:', top(T7P_22, 5), '; live levels at most', LIVE7_22)
    print('twenty-two elements: level of 11:', top(T11_22, 4), ' level of 13:', top(T13_22, 3), ' level of 17:', top(T17_22, 3), ' level of 19:', nonzero(T19_22))
    print('twenty-two elements D, B heavy at 5: |N\'(D)| <= %d * %d + %d + (%d + %d + %d + %d = %d) = %d' % (LIVE7_22, PURE7_22, N7_19, D11, D13, D17, D19, DREST, D22_E5))
    print('3-split (21,1,1), not heavy at 5: %d + %d + %d + %d + X = %d + X; below %d exactly if X <= %d; at most %d exactly if X <= %d' % (X23, SEC5, MAX7, REST, CASE_NOT5_0, TARGET, TARGET - 2 - CASE_NOT5_0, CASE_O3_153, CASE_O3_153 - CASE_NOT5_0))
    print('3-split (21,1,1), heavy at 5, not at 7, the first live level of 7 not ((15,3,1^5); 0): %d + %d + %d + %d + %d = %d' % (X23, MAX5, THIRD7H, REST, D22_E5, CASE_O3_OTHER))
    print('3-split (21,1,1), heavy at 5, the first live level of 7 is ((15,3,1^5); 0): %d + %d + %d + %d + (%d + %d = %d) = %d' % (X23, MAX5, PURE7_153, REST, pure7((11, 3, 1, 1, 1, 1, 1)), DREST, D22_153, CASE_O3_153))
    print('with the crude numbers alone in (O3) (%d at 7, %d for D): %d' % (SEC7, D22_E5, X23 + MAX5 + SEC7 + REST + D22_E5))
    assert CASE_O3_OTHER < TARGET and CASE_O3_153 < TARGET
    print('| 3-split | N | II outside N | III | total |'); print('|---|---|---|---|---|')
    for s in SPLITS:
        if s == MAIN: print('| (21,1,1) | the cases (O2), (O3), and the setting M | | | |'); continue
        N, II, III = row(s); print('|', str(s).replace(' ', '').replace(',)', ')'), '|', N, '|', II, '|', III, '|', N + II + III, '|')
        assert N + II + III < TARGET
    print('number of 3-splits:', len(SPLITS), ' rows other than (21,1,1):', len(ROWS), ' largest row other than (21,1,1):', TOP_ROW, '; the five largest:', sorted(((sum(row(s)), s) for s in ROWS), reverse=True)[:5])
    g = msum(17, 3, 3) + NUP[20] * 2 ** 3 * 2
    print('the row (17,3,3) by the general rule: II <= %d, total %d; by the rule used: II <= %d + 3 * %d = %d' % (g, N23 + g + BAD[17] * BAD[3] * BAD[3], msum(17, 3, 3), NUP[20], row((17, 3, 3))[1]))
    top_out = max(TOP_ROW[0], CASE_O3_OTHER, CASE_O3_153)
    print('the largest of the numbers outside the setting M that need nothing for twenty-two elements:', top_out, ' below', TARGET, 'by', TARGET - top_out)
    print('moduli prime to 3: Bad(B) = N(B), at most', N23)
    assert NUP_10_12 == (NUP[10], NUP[12])
    print('twenty-two elements, crude: one level of 5, pure, outside sum 0:', top(T5P_22, 5))
    print('twenty-two elements, crude: one level of 7, cofactor a power of 5, outside sum 0 where no full group has a single element:', top(T7_22, 8), '; the largest without a single element:', top({k: v for k, v in T7_22.items() if 1 not in k[0]}, 8))
    print('twenty-two elements, crude: the levels of 5 above the lowest one with a signing outside sum 0, by the classes modulo 5^i (all of at least two elements, at least five classes):', top(TB_22, 6))
    print("twenty-two elements, crude (Lemma N22c): |N'(D)| <= (%d + %d) + %d * %d + %d = %d; (O2) with it: %d + %d = %d, below %d by %d" % (PURE5_22, TMAX_22, LIVE7_22, PL7_22, DREST, N22C, CASE_NOT5_0, N22C, CASE_NOT5_0 + N22C, TARGET, TARGET - CASE_NOT5_0 - N22C))
    assert CASE_NOT5_0 + N22C < TARGET
    print('outside the setting M, with Lemma N22c:', max(top_out, CASE_NOT5_0 + N22C))
