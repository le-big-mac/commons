"""one-off edit of tab21.py: the refined numbers of the case 'heavy at 5, not at 7' (Lemma C21)"""
s = open('tab21.py').read()
a = "CASE_5NOT7 = X21 + MAX5 + SEC7 + MAX11 + MAX13 + MAX17 + MAX19 + D20_E5\n"
b = a + """S133 = ((13, 3, 1, 1, 1, 1, 1), 0)
THIRD7 = max(v for k, v in T7_21.items() if k not in (HEAVY7, S133))
PURE7_133 = 2 * 3 * comb(13, 7)      # seven equal sums at ((13,3,1^5); 0): exactly N_7(B) when B is heavy at 5 (Lemma C21)
D20_133 = 2 * 126 * 3 + 92 + 26 + 2  # |N'(D)| under ((13,3,1^5); 0), B heavy at 5 (Lemma C21): Tool 2' at ((12,3,1^5); 0), and Lemma C20
CASE_5NOT7_OTHER = X21 + MAX5 + THIRD7 + MAX11 + MAX13 + MAX17 + MAX19 + D20_E5
CASE_5_133 = X21 + MAX5 + PURE7_133 + MAX11 + MAX13 + MAX17 + MAX19 + D20_133
"""
assert s.count(a) == 1; s = s.replace(a, b)
a = "    assert CASE_NOT5 < TARGET and CASE_5NOT7 < TARGET\n"
b = a + """    print('the three largest at 7:', MAX7, SEC7, THIRD7, '; structures with the third:', [k for k, v in T7_21.items() if v == THIRD7])
    print('3-split (19,1,1), heavy at 5, not at 7, the first live level of 7 not ((13,3,1^5); 0): %d + %d + %d + %d + %d = %d' % (X21, MAX5, THIRD7, rest, D20_E5, CASE_5NOT7_OTHER))
    print('3-split (19,1,1), heavy at 5, the first live level of 7 is ((13,3,1^5); 0): %d + %d + %d + %d + (%d + 92 + 26 + 2 = %d) = %d' % (X21, MAX5, PURE7_133, rest, 2 * 126 * 3, D20_133, CASE_5_133))
    assert CASE_5NOT7_OTHER == 244960 and CASE_5_133 == 245760 and CASE_5_133 <= CASE_5NOT7
"""
assert s.count(a) == 1; s = s.replace(a, b)
a = "    print('the largest of all numbers outside the setting M:', max(big[0], CASE_NOT5, CASE_5NOT7), ' below', TARGET, 'by', TARGET - max(big[0], CASE_NOT5, CASE_5NOT7))\n"
b = """    top_out = max(big[0], CASE_NOT5, CASE_5NOT7_OTHER, CASE_5_133)
    print('the largest of all numbers outside the setting M: crude (Lemma B21 alone in the last case):', max(big[0], CASE_NOT5, CASE_5NOT7), ' with Lemma C21:', top_out, ' below', TARGET, 'by', TARGET - top_out)
"""
assert s.count(a) == 1; s = s.replace(a, b)
open('tab21.py', 'w').write(s)
