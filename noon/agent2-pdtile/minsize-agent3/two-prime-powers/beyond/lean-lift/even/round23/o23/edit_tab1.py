"""Role O23.  One-off edit: the crude numbers for twenty-two elements (Lemma N22c) are put into tab23.py."""
s = open('tab23.py').read()
mark = "TARGET = 947100\n"
assert s.count(mark) == 1
add = '''TARGET = 947100
# ---------- every multiset of twenty-two elements, crude (Lemma N22c)
T5P_22 = pure5(22, True); PURE5_22 = max(T5P_22.values())        # one level of 5, pure, outside "sum 0" (Tool 1)
LEV5_22 = 3                                                      # at most three levels of 5 have signings (the proof)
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
N22C = LEV5_22 * PURE5_22 + LIVE7_22 * PL7_22 + DREST
'''
s = s.replace(mark, add)
# NUP is defined further down; the two numbers needed here are named before use
mark2 = "# ---------- the twenty-two elements D = B less one element, B heavy at 5\n"
assert s.count(mark2) == 1
s = s.replace(mark2, "NUP_10_12 = (2, 8)          # Lemma N (ten elements: |N'| <= 2), T12's Lemma N12 (twelve: |N'| <= 8)\n" + mark2)
mark3 = "    print('moduli prime to 3: Bad(B) = N(B), at most', N23)\n"
assert s.count(mark3) == 1
s += '''    assert NUP_10_12 == (NUP[10], NUP[12])
    print('twenty-two elements, crude: one level of 5, pure, outside sum 0:', top(T5P_22, 5))
    print('twenty-two elements, crude: one level of 7, cofactor a power of 5, outside sum 0 where no full group has a single element:', top(T7_22, 8), '; the largest without a single element:', top({k: v for k, v in T7_22.items() if 1 not in k[0]}, 8))
    print("twenty-two elements, crude (Lemma N22c): |N'(D)| <= %d * %d + %d * %d + %d = %d; (O2) with it: %d + %d = %d, below %d by %d" % (LEV5_22, PURE5_22, LIVE7_22, PL7_22, DREST, N22C, CASE_NOT5_0, N22C, CASE_NOT5_0 + N22C, TARGET, TARGET - CASE_NOT5_0 - N22C))
    assert CASE_NOT5_0 + N22C < TARGET
    print('outside the setting M, with Lemma N22c:', max(top_out, CASE_NOT5_0 + N22C))
'''
open('tab23.py', 'w').write(s)
