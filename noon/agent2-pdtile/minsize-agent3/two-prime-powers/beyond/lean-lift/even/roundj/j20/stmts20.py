# Role J20: the sentence that carries the number in each row statement (cut from the block by its beginning and its
# end), held against the copy as at the second looks and the copy as returned of its text.
import json, re
EV = "/home/agent3/lean/lift-check/even/"
q = json.load(open("quotes20.json", encoding="utf-8"))
ROLE = {"T20": "t20", "R16a": "r16a", "R866": "r866", "R884": "r884", "R1244": "r1244", "R1064": "r1064"}
FIRST = 19   # the sentences of the list as it stood before the last replacements
def flat(p): return " ".join(open(p, encoding="utf-8").read().split())
sec = {k: flat(EV + "round20/%s/result.as-at-second-look.md" % r) for k, r in ROLE.items()}
ret = {k: flat(EV + "round20/%s/result.as-returned.md" % r) for k, r in ROLE.items()}
S = [
 ("T20-A20", "For every multiset B of twenty elements on an odd modulus the number of bad signings outside F_0(B) is at most the number of the column \"row\", by the 3-split", None),
 ("T20-A20-returned", "So **every multiset of twenty elements on every odd modulus has at most 184756 + 35558 = 220314 bad signings of 1048576.** 39 of the 44 rows are at most 34434", None),
 ("R16a-R20", "- (ii) **if B is one full group (4,4,4,4,4) at a level of 5: at most 34434 outside F_0(B), that is at most 219190 bad signings of 1048576, and this is attained**", None),
 ("R16a-R20T", "Then **Hypothesis H holds, with 30 to spare", "34404 for every other multiset of the row."),
 ("R16a-R20p", "If Hypothesis H holds, every multiset of twenty elements with first split (16,2,2) has at most 219190 bad signings, and the row is closed with the exact number.", None),
 ("T20-H", "(1) **Lemma N20 as returned gives that hypothesis, for every first split, with 2076 in place of 2106**", None),
 ("T20-H", "**So no multiset falls between the two wordings**", None),
 ("R866-R866", "For every multiset B of twenty elements on an odd modulus with 3-split (8,6,6):", "fewer than 219190.**"),
 ("R866-plus", "- (i) **given of Lemma N20 only its first sentence, |N′(B)| ≤ 2178:**", "without its crude clause (c)**;"),
 ("R1064-R1064", "**Every multiset B of twenty elements on an odd modulus whose 3-split is (10,6,4) has at most 26640 + 4968 + 2814 = 34422 bad signings outside F_0, that is at most 219178 bad signings of 1048576**", None),
 ("R1244-R", "- (i) (given Remark N16′) |S′| ≤ 600, so B has at most 26334 + 5256 + 600 + 2178 = **34368** bad signings outside F_0", None),
 ("R1244-R", "- (ii) (without Remark N16′) |S′| + |N′(B)| ≤ 2784:", "bad signings outside F_0."),
 ("R884-R884", "- (ii) otherwise |S′| + |N′(B)| ≤ 800 + 2076 = 2876, and **B has at most 26656 + 4512 + 2876 = 34044 bad signings outside F_0 (218800 in all)**.", None),
 ("R884-R884", "- So every multiset with first split (8,8,4) has at most 34044 ≤ 34434 bad signings outside F_0: **the row is closed, with 390 to spare**", None),
 ("R884-V", "(V1) *Without T16's Remark N16′* (Lemma G884 (i), 976, in place of (ii)): at most 26656 + 4512 + 976 + 2076 = 34220.", None),
 ("T20-R884", "**Every multiset of twenty elements with first split (8,8,4) has at most 34402 bad signings outside F_0, that is at most 219158 in all**", None),
 ("T20-R18", "With O(18) ≤ 9278 in place of 8984 the row (18,2) is 2·9278 + 2178 = 20734, still closed (any O(18) ≤ 16128 would do)", None),
 ("T20-N20-head", "For every multiset B of twenty elements **|N′(B)| ≤ 2178 = 2050 + 128**", None),
 ("T20-N20-so", "- So |N′(B)| > 2076 only if B is one full group (4,4,4,4,4) at a level of 5;", None),
 # the forms named since the first reports
 ("R1244-Rplus", "and so at most 26334 + 5256 + 2676 = **34266** bad signings outside F_0 (at most 219022 bad signings)", None),
 ("R1244-N16pp", "a multiset of the row has at most 26334 + 5256 + 636 + 2178 = **34404** bad signings outside F_0", None),
 ("R866-plus", "- (ii) given also Lemma N20 (b)'s 1842 for (12,2,2,2,2): |S′| + |N′(B)| ≤ 448 + 2178 = 2626: at most 34402;", None),
 ("R866-S1", "(i) reads 27232 + 4544 + 452 + 2178 = 34406", None),
 ("R1064-UN", "On the road U + N the row is closed by", "without the 2076 of Lemma N20 (c)."),
 ("R16a-W20ppp", "If C has 3-split (6,6,4), X_W = 2208 and s_C = 0, then", "and both have bad signings outside \"sum 0\"."),
]
print("the sentence that carries the statement or its number, in the copy as at the second looks / as returned of its text:")
n2 = nr = 0
for qid, beg, end in S:
    blk = "\n".join(q[qid]["lines"])
    assert blk.count(beg) == 1, (qid, beg[:40])
    a = blk.index(beg)
    b = a + len(beg) if end is None else blk.index(end, a) + len(end)
    s = " ".join(blk[a:b].split())
    name = q[qid]["text"]
    i2, ir = s in sec[name], s in ret[name]
    n2 += i2; nr += ir
    print("   %-16s %-6s %-3s / %-3s  %s" % (qid, name, "yes" if i2 else "NO", "yes" if ir else "NO", s[:120] + (" …" if len(s) > 120 else "")))
print("in the copy as at the second looks: %d of %d; in the copy as returned: %d of %d" % (n2, len(S), nr, len(S)))
print("of these, the first %d are the sentences of the statements taken and of the forms named in the text as returned; "
      "the last %d are of the forms named since" % (FIRST, len(S) - FIRST))
