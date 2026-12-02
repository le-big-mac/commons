"""Z20, the revision after the two referees' reports: makes result.md from result.as-returned.md (read-only, untouched)
and the pieces in rev/ (written by shell commands), and copies the outputs of the added tests into it.
Every replacement must match exactly once."""
def rd(p): return open(p, encoding='utf-8').read()
t = rd('result.as-returned.md')
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:70])
    t = t.replace(old, new)
def between(start, end, new):
    global t
    assert t.count(start) == 1, (t.count(start), start[:70])
    i = t.index(start); j = t.index(end, i + len(start))
    t = t[:i] + new + t[j:]
def before(marker, new):
    global t
    assert t.count(marker) == 1, (t.count(marker), marker[:70])
    t = t.replace(marker, new + marker)
R = lambda name: rd('rev/' + name)
# title and part 0
between("# Z20: the class of twenty outside N′.", "\n\n## (0) In short", "# Z20: the class of twenty outside N′. The clause for the main row is false by 2 as the role paragraph words it (31850 occurs); under the record's structure the planner's 31848 holds; a corrected clause, proved; the table; what is open (revised after two referees' reports)")
between("**This is a smaller statement than the role's", "## (1) What is claimed", R('s_part0.md') + "\n")
# the "Given" list
rep("Lemma W20 with Remark W20′ (ii) (a referee's remark there), and from its \"Given\" and its proof of Lemma W20 the number 336 of T16's column III for sixteen elements with 3-split (6,6,4).",
    "Lemma W20 with Remark W20′ (ii) (a referee's remark there); Lemma I20 (a) with its proof (the argument of Lemma D); Fact E20 (ii) (for Proposition N).\n- T16 (`seventeen/t16/result.final.md`): Statement 66⁺, for the 336 of Lemma B (changed after referee z20a's report: as returned the 336 was taken \"from its 'Given' and its proof of Lemma W20\", R16a's).")
rep("- R1064 (`round20/r1064/result.final.md`): Lemma A **with its proof** (written out for Z as Lemma C below).",
    "- R1064 (`round20/r1064/result.final.md`): Lemma A **with its proof** (written out for Z as Lemma C below) and its Remark E3; for Theorem 7: Lemma B (3).")
rep("- R1244 (`round20/r1244/result.final.md`): Statement O12⁺ (with O\\*(X) = (II(X) ∪ III(X)) \\ F_0(X), as it says).",
    "- R1244 (`round20/r1244/result.final.md`): Statement O12⁺ (with O\\*(X) = (II(X) ∪ III(X)) \\ F_0(X), as it says); for Theorem 7: Lemma W16 (1), (2).\n- Added after the reports: R884 (`round20/r884/result.final.md`): Lemma G884 (i), for Theorem 7. R18a (`round22/r18a/result.final.md`): Lemma W22 with its proof, written out as Lemma W. N24 (`round-n24/n24/result.final.md`): Fact P24, for Proposition 5⁺⁺ only.")
rep("N24's Fact P24 and Proposition T24 (a); the numbers of N′", "N24's Proposition T24 (a) (its Fact P24 is used for Proposition 5⁺⁺, added after the reports, and nowhere else); the numbers of N′")
# Lemma 2
rep("and c ∈ Z_III(C) with witness (j, e). Then c|D_1", "and c ∈ Z_III(C) with a witness (j, e), j > j_1. Then c|D_1")
rep("By W18's Lemma 1, j > j_1 and the three parts c|K, c|D_1, c|D_2 are bad at d = 3^j·e.",
    "Since j > j_1, by W18's Lemma 1 the three parts c|K, c|D_1, c|D_2 are bad at d = 3^j·e. (Wording changed after referee z20b's report, its change 6: as returned \"By W18's Lemma 1, j > j_1 and …\"; Lemma 1 does not give j > j_1, which is now in the hypothesis.)")
# Lemma A
rep("then (ii) cannot hold. Case (ii) occurs: part 3.)", "then (ii) cannot hold. Case (ii) occurs: part 3. Credits, changed after the reports: Step 2 of the proof stands in W18's proof of its Remark E2, Step 3 in R16a's proof of Lemma U18 (III) and in T20's proof of Fact E14, and \"every k > i\" in plan 3.4: part 5.)")
# Proposition 4+
rep("its \"second placement\" with 31808 is the case 4·4.)\n\n", "its \"second placement\" with 31808 is the case 4·4.)\n\n" + R('s_prop4plus.md'))
# Lemma B, Proposition 5, Lemma D and the added statements, Lemma C, Theorems 6, 7, Remarks 9, 10
between("**Lemma B (classes without eight", "**Proposition 5 (the kind E", R('s_lemmaB.md'))
rep("*Given: Proposition 3; the enumeration `iitab.py`.*", "*Given: Proposition 3; W18's Lemma 1 (σ(c) ≠ 0); (F2) (for the last sentence); the enumeration `iitab.py`.* (W18's Lemma 1 and (F2) added after referee z20a's report, its change 5.)")
between("**Lemma D (the first split", "**Lemma C (the first split", R('s_lemmaD.md') + R('s_new_after_D.md'))
between("**Lemma C (the first split", "**Theorem 6 (the clause", R('s_lemmaC.md'))
between("**Theorem 6 (the clause", "**Theorem 7 (the table", R('s_thm6.md'))
between("**Theorem 7 (the table", "**Fact 8 (four multisets", R('s_thm7.md'))
rep("(d) A signing of the new kind below the split level:", "(d) Signings below the split level that are bad at no power of 3 (as returned: \"A signing of the new kind below the split level\"; they are not new at twenty: Remark 9):")
between("**Remark 9 (below", "## (2) The proofs", R('s_rem9_10.md') + "\n")
# proofs
before("**Proof of Lemma B.**", R('p_prop4plus.md'))
rep("|III(C_16) \\ F_0(C_16)| ≤ 336 (T16's column, as R16a's proof of Lemma W20 has it: \"III(C) \\ F_0(C) has at most 336 signings (the third column)\"); and Y(C_16) = ∅",
    "|III(C_16) \\ F_0(C_16)| ≤ 336: a signing of III(C_16) \\ F_0(C_16) is bad at some d with 3^(j_1+1) | d; its three parts are bad at d (Lemma T); the part on the class of four has sum 0 (W18's Lemma 2 (a)): at most 6 signings; the two other parts are bad at d and not both of sum 0: at most 56 pairs (T16's Statement 66⁺: \"The pairs (η, η′) of bad signings of K and K′, bad at one common divisor, not both of sum 0, number at most 56\"); 6·56 = 336, the cell \"III \\ F_0\" of the row (6,6,4) of T16's table (these lines are referee z20a's, checked by me against T16's text; as returned: \"T16's column, as R16a's proof of Lemma W20 has it\"); and Y(C_16) = ∅")
before("**Proof of Lemma C.**", R('p_new_after_D.md'))
rep("**Proof of Lemma C.** Let c ∈ Z_III(C) with a witness (v, e)", "**Proof of Lemma C.** (1) is what R1064's proof of its Lemma A counts, as its Remark E3 says in the words quoted; the lines below say why, and they are the proof of (2). Let c ∈ Z_III(C) with a witness (v, e)")
rep("(14,4,2), (12,6,2), (8,8,4), (10,8,2): T20's column III, which bounds III(C) \\ F_0(C). The sums are the table (`iitab.py` prints it and asserts that the largest is 31850).",
    "(14,4,2): Lemma 2: |Z_III(C)| ≤ 2·6·|Z(C_14)| ≤ 12·580 (W18's Lemma 3; as returned T20's column 7368: referee z20b's change 7). (12,6,2), (8,8,4), (10,8,2): T20's column III, which bounds III(C) \\ F_0(C). The sums are the table (`iitab.py` prints the column \"+ 72 + II\", with 7368 for (14,4,2), and asserts that the largest is 31850); the column with Proposition 4⁺ has 48 for 72 in its four rows; 31216 for (8,8,4) is met (part 3).")
rep("For the class of twenty of the brief's record, as the brief and the plan describe it (modulo 7 the twenty-four are (4,4,4,4,4,2,2) and modulo 11 (4,2^10), with P ∪ P′ one class of four of each; the modulus has 7 and 11 to the first power and no larger prime): C misses a class modulo 7 and modulo 11, so no level of 7 or 11 is live for it.",
    "For the class of twenty of the brief's record on Z_467775 = Z_(3^5·5^2·7·11): it meets 6 of the 7 classes modulo 7 and 10 of the 11 classes modulo 11 (counted: `record.out` of referee z20a, `rec24.out` of referee z20b, `recount.out` here); the modulus has 7 and 11 to the first power and no larger prime; so no level of 7 or 11 is live for it. (As returned: \"as the brief and the plan describe it\".)")
rep("and 0 otherwise.\n(d) is (a) for this B. ∎",
    "and 0 otherwise. The last sentence of (c): |Z(C)| > 31848 excludes the row (16,2,2) (at most 31816) and needs |Y_5(C)| + |Y_E(C)| ≥ 73 in the row (8,6,6), where |Y_E(C)| ≤ 2 and |Y_5(C)| is at most 72, or at most 32; so |Y_5(C)| ≥ 71, and since Y_5(C) and Y_E(C) are closed under c ↦ −c, |Y_5(C)| = 72 and |Y_E(C)| = 2.\n(d) is (a) with Lemma W for this B. ∎")
rep("for (8,6,6) also at most 468 (R866's Theorem R866⁺).",
    "for (8,6,6) also at most 468 (R866's Theorem R866⁺). For (10,6,4), (12,4,4), (8,8,4): |S′(C)| ≤ 738 (R1064's Lemma B (3)), 708 (R1244's Lemma W16: |S′| ≤ W(A) by its (1), and W(A) ≤ 708 by its (2) as it stands), 976 (R884's Lemma G884 (i)); each is stated for every multiset of its row (added after referee z20b's report, its change 1).")
rep("`rows20.py` prints the 44 rows. 32256: part 3. ∎",
    "`rows20.py` prints the 44 rows with the numbers as returned (850, 816, 1120 for S in these three rows); the three new sums are 26640 + 738 + 4968 = 32346, 26334 + 708 + 5256 = 32298, 26656 + 976 + 4512 = 32144. 32256: part 3. ∎")
# part 3
rep("A control with (H) broken (a class of eight modulo 5 that is (4,1,1,1,1) modulo 25) shows that the assertion can fail.",
    "A planted control with (H) broken (sixteen elements that meet five classes modulo 5) shows that the assertion can fail. (As returned this sentence described the first control, which had been replaced: part 7.)")
before("**By clause, whether a program of mine asserts it.**", R('s_tests.md'))
rep("II is met for (8,6,6) and for (10,6,4), not for the other rows).", "II is met for (8,6,6), for (10,6,4) and, by referee z20a's multiset, for (12,6,2); as returned \"not for the other rows\": its change 6).")
rep("The 36 rows that are sums of T20's columns: not tested here.", "The 36 rows that are sums of T20's columns: not tested here. Added after the reports: Propositions 4⁺, 5⁺⁺ and N: asserted (`test_b3.py`); Proposition 5⁺: asserted in both directions (`test_e.py`); Lemma W: not asserted by a program of mine (referee z20b counted |W| and X_W for one multiset of twenty-four elements).")
# part 4
before("## (5) Whose is what", "- **After the reports, looked up in place:** T16's Statement 66⁺ and the row (6,6,4) of its table (statement; proof not read); R16a's proof of Lemma I20 (a) (read), Lemma I20 (b), Fact E20 (ii) and its word E(A) (statements); W18's proof of Remark E2 (the sentence on the sixth element); R1064's Lemma B (3), the head of Lemma B⁺, and Remark E3 (statements); R1244's Lemma W16 (1), (2) (statement); R884's Lemma G884 (statement and \"Given\"); R18a's Lemma W22 with its proof (read); R16b's Lemma I6 and Lemma H20 (statements); R1084's Lemma A108 (the head of its statement); N24's Fact P24 (statement); plan 3.1, 3.3, 3.4 (the main row's pieces and the sentence with i′ > i); the coordinator's `shapes/try_seven24.out`; the two reports whole, and in the referees' folders the output files that name the multisets recounted in part 3.\n\n")
# part 5
between("- **Lemma A.** Its proof is", "- **Proposition 4.** The pattern", R('s_part5.md'))
between("- **Lemma D.** The argument is W18's", "- **Not mine:**", R('s_part5b.md'))
# part 6
rep("## (6) What I am least sure of, in the order in which a referee should attack\n\n", "## (6) What I am least sure of, in the order in which a referee should attack\n\n" + R('s_part6.md'))
rep("1. **Lemma C.** It is a reading of another text's proof for a larger set, made in this sitting and read by nobody.",
    "1. **Lemma C.** It is a reading of another text's proof for a larger set (as returned: \"made in this sitting and read by nobody\"; referee z20b has since read R1064's proof for it and agrees: two readings of one proof).")
rep("2. **Lemma B and the 336.** I took T16's column III for sixteen elements with 3-split (6,6,4) from R16a's quotation and did not open T16; and I use W18's Lemma 1 for sixteen elements.",
    "2. **Lemma B and the 336.** (As returned: \"I took T16's column III for sixteen elements with 3-split (6,6,4) from R16a's quotation and did not open T16\".) The 336 now rests on T16's Statement 66⁺ by three lines of referee z20a's, which I checked; and I use W18's Lemma 1 for sixteen elements.")
rep("and its test is by drawn multisets only.", "and its test is by drawn multisets only. (After the reports: referee z20a read it line by line and asserted it with a generator of its own; its verdict: \"Holds.\")")
rep("6. **Theorem 6 (b), the sentence on the record's class**: I did not count the record's class of twenty at 7 and 11; the sentence rests on the brief's and the plan's description of it.",
    "6. **Theorem 6 (b), the sentence on the record's class**: settled after the reports by three counts (as returned: \"I did not count the record's class of twenty at 7 and 11; the sentence rests on the brief's and the plan's description of it\").")
# part 7
between("- **Not done: item 2 of the role**", "- **Not done: item 4 of the role**", R('s_part7.md'))
rep("- **Not done:** a list of the multisets with exactly 31850; the exact largest values of the six other rows of Theorem 6 (a);", "- **Not done:** a list of the multisets with exactly 31850 (their form at 7 is Proposition 5⁺ now, at 5 Proposition 4);")
rep("T16 itself not opened.", "T16 itself not opened (so as returned; after the reports I opened it for Statement 66⁺ and the row (6,6,4) of its table: the last line of this part).")
rep("No statement here uses this.)", "As returned: \"No statement here uses this\"; it is Proposition 5⁺⁺ now, added after the reports.)")
rep("not used (Fact P24 is named once, in a parenthesis of the proof of Proposition 5, on which nothing rests)", "as returned not used; after the reports Fact P24 carries Proposition 5⁺⁺ (referee z20a's offer) and nothing else")
# part 8
t = t.rstrip('\n') + '\n' + R('s_part8.md')
# outputs of the added tests
def block(v): return '```\n' + v.strip('\n') + '\n```'
outs = {'recount.out': rd('recount.out'), 'recount2.out': rd('recount2.out'), 'test_b3-5.out': '\n'.join(rd('test_b3-5.out').split('\n')[:2]), 'test_e-2.out': rd('test_e-2.out')}
for k, v in outs.items():
    key = '@@FILE:%s@@' % k; assert t.count(key) == 1, k; t = t.replace(key, block(v))
assert '@@' not in t
open('result.md', 'w', encoding='utf-8').write(t)
print('result.md written: %d words, %d characters' % (len(t.split()), len(t)))
