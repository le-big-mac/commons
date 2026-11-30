# t20cmp.py -- second look: do the stretches of T20 that Corollary R20-T is given stand in T20's revised text word for word?
a = open('/home/agent3/lean/lift-check/even/round20/t20/result.as-returned.md').read()
b = open('/home/agent3/lean/lift-check/even/round20/t20/result.as-at-second-look.md').read()
st = [
 "- (b) if |N_5(B) \\ F_0(B)| > 1024, so that B is one full group at a level i of 5 with one of the seven heavy lists of sizes, then N′(B) ⊂ (Pure_i(B) \\ F_0) ∪ (a) ∪ T(B, i) ∪ T″,",
 "So |N′(B)| is at most **2050 + 128 = 2178, 1920 + 128 = 2048, 1800 + 128 = 1928, 1792 + 128 = 1920, 1680 + 128 = 1808** for (4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), at most 1680 + 128 + 96 = 1904 for (10,4,2,2,2) and at most 1584 + 128 + 128 + 2 = 1842 for (12,2,2,2,2).",
 "- (c) otherwise |N′(B)| ≤ 1024 + 932 + 92 + 26 + 2 = **2076** (Lemma C20; crude).",
 "**More than 1024** only if the lowest level i that has a signing outside F_0(B) bad at 5^i is one full group that is all of B, with sizes (4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), (10,4,2,2,2) or (12,2,2,2,2)",
 "- (7) |N_7(B) \\ F_0(B)| ≤ 932;",
 "- (11) |N_11(B)| ≤ 92. (13) |N_13(B)| ≤ 26. (17) |N_17(B)| ≤ 2",
 "the kinds 11 and 13 do not occur together",
]
for s in st: print("as returned:", a.count(s), "; at second look:", b.count(s), "|", s[:90])
c = open('/home/agent3/lean/lift-check/even/round20/r16a/result.as-at-second-look.md').read()
h = "Every multiset B of twenty elements with first split (16,2,2) that is NOT one full group at a level of 5 with sizes in H20 has |N′(B)| ≤ 2106"
print("Hypothesis H's sentence: in R16a at second look:", c.count(h), "; in T20's Remark H (second look):", b.count(h))
