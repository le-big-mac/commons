# Do the things that the row texts take from T20 stand in T20's FINAL text as quoted (bold marks aside)?
E = "/home/agent3/lean/lift-check/even/round20/"
t20 = open(E + "t20/result.final.md", encoding="utf-8").read().replace("**", "")
quotes = [
    ("N20, first sentence (R866, R1244, R1064)", "For every multiset B of twenty elements |N′(B)| ≤ 2178 = 2050 + 128"),
    ("N20 (b), head (R16a)", "(b) if |N_5(B) \\ F_0(B)| > 1024, so that B is one full group at a level i of 5 with one of the seven heavy lists of sizes, then"),
    ("N20 (b), numbers (R16a)", "|N′(B)| is at most 2050 + 128 = 2178, 1920 + 128 = 2048, 1800 + 128 = 1928, 1792 + 128 = 1920, 1680 + 128 = 1808 for (4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), at most 1680 + 128 + 96 = 1904 for (10,4,2,2,2) and at most 1584 + 128 + 128 + 2 = 1842 for (12,2,2,2,2)."),
    ("N20 (c) (R16a)", "(c) otherwise |N′(B)| ≤ 1024 + 932 + 92 + 26 + 2 = 2076 (Lemma C20; crude)"),
    ("the sentence after (c) (R1244 (ii), R1064)", "|N′(B)| > 2076 only if B is one full group (4,4,4,4,4) at a level of 5"),
    ("C20 (5) clause (R16a)", "More than 1024 only if the lowest level i that has a signing outside F_0(B) bad at 5^i is one full group that is all of B, with sizes"),
    ("(R0)", "(R0) Bad(B) \\ F_0 ⊂ N′(B) ∪ (II \\ F_0) ∪ (III \\ F_0)."),
    ("(R4), head", "(R4) Three classes X, Y, Z of even sizes x, y, z: II \\ F_0 lies in E ∪ S′, where E = \"the three class sums are equal and not 0\""),
    ("Theorem A20, the sentence that covers every multiset", "For every multiset B of twenty elements on an odd modulus the number of bad signings outside F_0(B) is at most the number of the column \"row\", by the 3-split (44 rows"),
    ("as it now stands", "40 of the 44 rows are closed and 4 are open: (16,2,2): 35538, (8,6,6): 35380, (10,6,4): 35236, (12,4,4): 34872"),
    ("Theorem R884", "Every multiset of twenty elements with first split (8,8,4) has at most 34402 bad signings outside F_0, that is at most 219158 in all"),
    ("the false clause as returned, gone as a claim", "the kinds 11 and 13 can occur in one multiset"),
]
for name, q in quotes:
    print("%-58s occurrences in T20 final: %d" % (name, t20.count(q)))
# where each of the five texts names what it takes of Lemma N20, and whether it names (a)
import re
for r in ("r16a", "r866", "r1064", "r1244"):
    t = open(E + r + "/result.final.md", encoding="utf-8").read()
    print(r, "| mentions of 'Lemma N20 (a)':", len(re.findall(r"Lemma N20 \(a\)", t)), "| 'do not occur together':", t.count("do not occur together"), "| 'β(20)':", t.count("β(20)"), "| 'β(18)':", t.count("β(18)"), "| 'Theorem A20':", t.count("Theorem A20"))
