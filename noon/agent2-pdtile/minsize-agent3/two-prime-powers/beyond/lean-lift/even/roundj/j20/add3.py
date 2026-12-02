# one-off: additions to the programs for the last replacements (run once)
p = 'sums20.py'
s = open(p, encoding='utf-8').read()
s += '''

# ------------------------------------------------------------------ added for the last replacements
print()
print("added for the last replacements: the sums of the two second reports, formed again")
rd = " ".join(q["R1064-roads"]["lines"]) + " " + " ".join(q["R1064-UN"]["lines"])
assert "| U + N | both | 4944 | 672 | 34332 |" in rd and "(26640 + 4944 + 672 + 2178 = 34434)" in rd
print("(k1) both referees: road U + N of (10,6,4): 26640 + 4944 + 672 + 2076 = %d (the road's number, WITH Lemma C and the 2076: "
      "under (4,4,4,4,4) Lemma C has 518 + 2178 = %d, less than 672 + 2076 = %d); without Lemma C and the 2076: "
      "26640 + 4944 + 672 + 2178 = %d, room %d" % (26640 + 4944 + 672 + 2076, 518 + 2178, 672 + 2076, 26640 + 4944 + 672 + 2178, TOP - (26640 + 4944 + 672 + 2178)))
assert 26640 + 4944 + 672 + 2076 == un and 26640 + 4944 + 672 + 2178 == TOP and 518 + 2178 < 672 + 2076
t_b_noR = max(in_row_other, iii, u, a39, r1244, r884)
print("(k2) j20a: line (b) of Remark J2 without T20's Remarks R1, R2 (in-row %d): at most %d (%d in all)" % (in_row_other, t_b_noR, t_b_noR + SUM0))
t_c_ii = max(in_row_R, ii866, un, a39, r1244, r884)
print("(k3) j20a: line (c) of Remark J2 with item (ii) (%d) in the place of item (iii): at most %d (%d in all)" % (ii866, t_c_ii, t_c_ii + SUM0))
assert t_b_noR + SUM0 == 219160 and t_c_ii + SUM0 == 219158
# j20b's O1: Remark R1 alone: 'every other multiset' reads 34234, the line (12,2,2,2,2) stays as it is
in_row_R1 = max(other[:6] + [rother])
print("(k4) j20b: with T20's Remark R1 alone (every other multiset: %d; (12,2,2,2,2) stays %d): outside (4,4,4,4,4) at most %d; "
      "with Remark R2 too: %d" % (rother, other[5], in_row_R1, in_row_R))
assert in_row_R1 == in_row_R
'''
open(p, 'w', encoding='utf-8').write(s)

p = 'rows44.py'
s = open(p, encoding='utf-8').read()
s += '''

# ------------------------------------------------------------------ added for the last replacements
# (referee j20b, second report) R1064's numbers for beta(2), ..., beta(9) against Z(r) + O(r) of T20's "Given"
r1064 = " ".join(open(EV + "round20/r1064/result.final.md", encoding="utf-8").read().split())
mm = re.search(r"β\\(2\\), …, β\\(9\\) as numbers of bad signings \\(([\\d, ]+)\\)", r1064)
their = [int(x) for x in mm.group(1).split(", ")]
mine = [Zc(r) + BASE[("O", r)] for r in range(2, 10)]
print()
print("added for the last replacements: R1064's numbers of bad signings for two to nine elements %s; Z(r) + O(r) of T20's "
      "'Given' for r = 2, ..., 9: %s; equal: %s" % (their, mine, their == mine))
assert their == mine
'''
open(p, 'w', encoding='utf-8').write(s)

p = 'stmts20.py'
s = open(p, encoding='utf-8').read()
old = ''' ("T20-N20-so", "- So |N′(B)| > 2076 only if B is one full group (4,4,4,4,4) at a level of 5;", None),
]'''
new = ''' ("T20-N20-so", "- So |N′(B)| > 2076 only if B is one full group (4,4,4,4,4) at a level of 5;", None),
 # the forms named since the first reports
 ("R1244-Rplus", "and so at most 26334 + 5256 + 2676 = **34266** bad signings outside F_0 (at most 219022 bad signings)", None),
 ("R1244-N16pp", "a multiset of the row has at most 26334 + 5256 + 636 + 2178 = **34404** bad signings outside F_0", None),
 ("R866-plus", "- (ii) given also Lemma N20 (b)'s 1842 for (12,2,2,2,2): |S′| + |N′(B)| ≤ 448 + 2178 = 2626: at most 34402;", None),
 ("R866-S1", "(i) reads 27232 + 4544 + 452 + 2178 = 34406", None),
 ("R1064-UN", "On the road U + N the row is closed by", "without the 2076 of Lemma N20 (c)."),
 ("R16a-W20ppp", "If C has 3-split (6,6,4), X_W = 2208 and s_C = 0, then", "and both have bad signings outside \\"sum 0\\"."),
]'''
assert s.count(old) == 1
s = s.replace(old, new)
s = s.replace('ROLE = {"T20": "t20", "R16a": "r16a", "R866": "r866", "R884": "r884", "R1244": "r1244", "R1064": "r1064"}',
              'ROLE = {"T20": "t20", "R16a": "r16a", "R866": "r866", "R884": "r884", "R1244": "r1244", "R1064": "r1064"}\nFIRST = 19   # the sentences of the list as it stood before the last replacements')
old2 = '''print("in the copy as at the second looks: %d of %d; in the copy as returned: %d of %d" % (n2, len(S), nr, len(S)))'''
new2 = '''print("in the copy as at the second looks: %d of %d; in the copy as returned: %d of %d" % (n2, len(S), nr, len(S)))
print("of these, the first %d are the sentences of the statements taken and of the forms named in the text as returned; "
      "the last %d are of the forms named since" % (FIRST, len(S) - FIRST))'''
assert s.count(old2) == 1
s = s.replace(old2, new2)
open(p, 'w', encoding='utf-8').write(s)

p = 'given20.py'
s = open(p, encoding='utf-8').read()
s += '''
# ------------------------------------------------------------------ added for the last replacements
# who had, before the reports on this text, that the two texts as returned close the row (16,2,2)
print()
print("added for the last replacements: the sentences on the closing of (16,2,2) from the two texts, each at its source")
T = [("round20/brief-rows20-COMMON.md", "So, given the two texts, the row (16,2,2) is closed with its exact number; that last line is mine and no referee has read it."),
     ("round20/r16a/result.final.md", "Given the two texts the row is closed at 34434, and 34434 occurs only under (4,4,4,4,4)."),
     ("round20/r16a/result.as-returned.md", "It follows from any Lemma N20 that has |N′(B)| > 2106 only for such full groups"),
     ("round20/r16a/result.as-returned.md", "the row is closed for B as soon as |N′(B)| ≤ 2106"),
     ("round20/r16a/result.final.md", "with T20's (c): 32328 + 2076 = 34404"),
     ("round19/t18/result.as-returned.md", "(6): O = ∅")]
for pth, sent in T:
    k = raw(EV + pth).count(sent)
    print("   %d place(s) in %s: %s" % (k, pth, sent))
    assert k == 1
for pth in ["round20/r16a/result.final.md", "round20/r16b/result.final.md"]:
    for stem in ["> 2076 only", "2076 unless"]:
        print("   the stem %r in %s: %d" % (stem, pth, raw(EV + pth).count(stem)))
'''
open(p, 'w', encoding='utf-8').write(s)
print("ok")
