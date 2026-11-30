"""the replacements in the parts of the text after the three referees' reports (each Old must stand exactly once in its part)"""
import sys
def rep(fn, pairs):
    s = open(fn).read()
    for old, new in pairs:
        assert s.count(old) == 1, (fn, old[:70], s.count(old))
        s = s.replace(old, new)
    open(fn, 'w').write(s)
BY = "[10857, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 1716, 12441, 14157, 9867, 13299, 2926, 1573, 9581, 4928]"
rep('r1.md', [
 # the first report's change 1 and change 5: Fact E20
 ("*Given: (F1), (F2), (F3), Lemma G, (Z), (D7), (O⁺), (★1), (★2), Fact E, Fact O, Fact Q, (8.3).* Let B have twenty elements.",
  "*Given: (F1), (F2), (F3), Lemma G, (Z), (D7), (O⁺), (O⁺c), (★1), (★2), Fact E, Fact O (for nine elements), Fact Q, (8.3).* (\"(O⁺c)\" and \"for nine elements\": after the first referee's report, its change 1.) Let B have twenty elements."),
 ("at most 22 with largest prime 11 and at most 6 with 13; and if one of the last two kinds occurs, no signing outside F_0(B) is bad at a power of 7.",
  "at most **20** with largest prime 11 and at most 6 with 13; the kinds 11 and 13 can occur in one multiset (26 signings then: Remark E20′); and if one of the last two kinds occurs, no signing outside F_0(B) is bad at a power of 7. (**A number of this numbered statement was changed after the first referee's report, its change 1, which is also the third's change 5: as returned \"at most 22 with largest prime 11\"; 22 was a valid bound that is never reached, 20 is proved and met. The clause on the two kinds in one multiset is added after the first report's change 5: the table text of this round said the contrary.** Nothing downstream changes: the 128 is max(128, 20 + 6).)"),
 # the first report's change 2
 ("*Given: (F1), (F2), Lemma G, Tool 1, Fact E, (★1), (★2), (8.3), Fact E20.* Let B (twenty elements) be one full group",
  "*Given: (F1), (F2), (F3), Lemma G, Tool 1, Fact E, (★1), (★2), (8.3), Fact E20.* (\"(F3)\" added after the first referee's report, its change 2: the case k > i uses it.) Let B (twenty elements) be one full group"),
 # (O+c)
 ("- **(★1), (★2)** (T16's tools).",
  "- **(O⁺c)** (**added after the first referee's report, its change 1**: what Fact E20 takes from the PROOF of R10's Fact O, written out as a statement with its proof) A multiset of eleven elements has at most 20 signings that are bad at a power of 7 other than 1; at most 10 of them have a given sign at a given element.\n- **(★1), (★2)** (T16's tools)."),
 # the second report's change 2
 ("(There |N′(A)| = 30 and |N′(A′)| = 28; I have no multiset with |S| > min(|N′(A)|, |N′(A′)|), and I do not claim that there is none.)",
  "(There |N′(A)| = 30 and |N′(A′)| = 28. **Changed after the second referee's report, its change 2:** as returned this parenthesis went on \"I have no multiset with |S| > min(|N′(A)|, |N′(A′)|), and I do not claim that there is none\". There is one, the referee's: B_Y = " + BY + " on Z_15015 (the first sixteen are C; P = {2926, 1573}; P′ = {9581, 4928}) has |S| = 26, |N′(A)| = 24, |N′(A′)| = 26 and |Exc(A)| = 2. So |S| = |N′(A)| + |Exc(A)| there: (a) holds with equality and cannot be sharpened to |S| ≤ |N′(A)|. The referee's count, by two programs; counted again by a program of mine: part 3.)"),
 # the second report's change 5
 ("*Given: Lemma T, the fact on two elements, (8.2), (8.4), Lemma G (i), Fact Q, R14a's Proposition 1 (second sentence),",
  "*Given: Lemma T, the fact on two elements with the congruence of its parenthesis in Q3 §1 (the two elements are congruent modulo the divisor; so cited after the second referee's report, its change 5), (8.2), (8.4), Lemma G (i), Fact Q, R14a's Proposition 1 (second sentence),"),
 # the third report's change 2
 ("*Given: (F1), (F2), Lemma G, Fact E, Lemma T, Proposition 1, Lemma I20, Lemma U18 (III), Lemma V18, Lemma N18 (a).* Let B be one full group (4,4,4,4,4)",
  "*Given: (F1), (F2), Lemma G, Fact E, Lemma T, Proposition 1, Lemma I20, Lemma U18 (III), Lemma V18, Lemma N18 (a), Lemma W20 (s_C ≤ 18; that is T16's Lemma E664 (1)).* (The last added after the third referee's report, its change 2: (c) uses 4·18.) Let B be one full group (4,4,4,4,4)"),
 # the third report's change 4: Hypothesis H
 ("The largest |N′| that I know outside the five lists is a count, on the lines of `hcand.py` in part 3.)",
  "The largest |N′| that I know outside the five lists is a count, on the lines of `hcand.py` in part 3.) **Added after the third referee's report, its change 4, in its words: \"Hypothesis H follows from T20's Lemma N20 (b), (c) as returned (2076; 1904 and 1842 for (10,4,2,2,2), (12,2,2,2,2)); given that lemma the row is closed with 34434, attained only under (4,4,4,4,4).\"** That is Corollary R20-T below, with what it is given and with T20's standing; Hypothesis H itself stays unproved in this text."),
 ("for the whole row this text proves 32328 + |N′(B)| and no bound for |N′(B)| outside the five lists.",
  "for the whole row this text proves 32328 + |N′(B)| and no bound for |N′(B)| outside the five lists. (After the third referee's report, its change 4: given T20's Lemma N20 (b), (c) as returned the row is closed; Corollary R20-T.)"),
 # the third report's change 3: Remark R20''
 ("*Given: Theorem R20 with its proof; Lemma N18 with (b), (c), (d); T18's Remark N18′ (iii); Fact E20 (ii).* If B is one full group (4,4,4,4,4) at a level i of 5 and has 34434",
  "*Given: Theorem R20 with its proof, and by name what that proof brings in: Lemma I20 (b), Lemma H20 (b), Lemma W20, Lemma N20h; Lemma N18 with (b), (c), (d); T18's Remark N18′ (iii), whose standing in that text is: \"ADDED AFTER THE REPORTS: the first referee's … read since by the first referee, whose statements they are, at its second look …, which is not an independent reading\" (the clause on A, A′ at 7 rests on it); Fact E20 (ii).* (\"Given\" changed after the third referee's report, its change 3. Sharpened after the reports by Remark R20‴: the 3-split is (6,6,4), and P ∪ P′ is a class of four modulo 7^l.) If B is one full group (4,4,4,4,4) at a level i of 5 and has 34434"),
])
rep('r2.md', [
 ("for r = 2 this is a signing of three elements in N: impossible (8.3). ∎\n",
  "for r = 2 this is a signing of three elements in N: impossible (8.3). ∎ ((O⁺c), added after the reports, is proved at the head of the proofs added at the end of this part.)\n"),
 ("r = 10: (η|T, −v) is one of at most 22 signings of eleven elements, at most 11 with the last sign −v (Fact O).",
  "r = 10: (η|T, −v) is a signing of eleven elements bad at a power of 7, one of at most 20, at most 10 with the last sign −v ((O⁺c); **changed after the first referee's report, its change 1**: as returned \"one of at most 22 signings of eleven elements, at most 11 with the last sign −v (Fact O)\"; Fact O counts at all divisors prime to 15, and 2 of its 22 are the eleven equal signs, which have sum ±11 and are not bad at a power of 7 by (O⁺))."),
 ("(8,3,1^9): 18; (10,1^10): 22. So at most 22 signings of kind 11", "(8,3,1^9): 18; (10,1^10): 20 (as returned 22). So at most 20 signings of kind 11 (as returned 22)"),
 ("|E(B)| ≤ max(128, 22 + 6) = 128;", "|E(B)| ≤ max(128, 20 + 6) = 128 (as returned \"22 + 6\");"),
 ("the R ≤ 6 other elements have sum 0 in at most Z(R) = C(R, R/2) ways, none for odd R (T18, proof of Tool 1):",
  "the R ≤ 6 other elements lie in subclasses with sum 0, so they have at most Z(R) = C(R, R/2) patterns, none for odd R (a product of numbers C(2a, a) over sizes 2a adding up to R is at most C(R, R/2); as returned this cited the proof of T18's Tool 1, which is not in the \"Given\": the first referee's change 2):"),
 ("each pair has opposite signs and two elements congruent modulo d (the fact on two elements), hence modulo every divisor of d;",
  "each pair has opposite signs and two elements congruent modulo d (the fact on two elements with its parenthesis in Q3 §1, \"x^(b_1 − b_2) = 1\"; the second referee's change 5), hence modulo every divisor of d;"),
])
# part 3 as returned, frozen, with its rows brought up to date
rep('r3.md', [
 ("| Proposition 1 | `rows1622.py` (1) | yes | 22880 always |",
  "| Proposition 1 | `rows1622.py` (1) | **changed after the second referee's report, its change 1, in its words:** \"asserted |T| = 22880; the cover is not tested (the program leaves out the divisors 3^j·e, 0 < j < j_0, which is right by Lemma T)\". Since the reports the program counts at those divisors too and asserts Lemma T's first case there: the tests added below | 22880 always |".replace('|T|', '\\|T\\|')),
 ("| Lemma W20 | `rows1622.py` (3) | yes: X_W ≤ 2208 + s_C, s_C ≤ 18 | 2208 met; 18 only bounded |",
  "| Lemma W20 | `rows1622.py` (3) | **changed after the second referee's report, its change 3:** asserted are X_W ≤ 2208 + s_C and s_C ≤ 18 with the PROGRAM's s_C, which leaves out the signings of S′(C) that also lie in III(C) and so is at most the text's s_C (the asserted inequality is stronger, and true by the proof). The numbers 2202, 2168, 2092, 2028 of the other rows were asserted by no program as returned (`mk_r3.py` holds five maxima against them after the fact). Since the reports: Remark W20′ asserted row by row, below | 2208 met for (6,6,4) only; the largest X_W met in the other rows are on the lines (2192, 2104, 2088, 2136 as returned); 18 only bounded |"),
 ("| yes (the last two in the run with seed 24) | 128 met; 22 only bounded (largest met on the lines); 6 met |",
  "| yes (the last two in the run with seed 24) | 128 met; of the kind 11 the largest met is 20, which since the reports is the number of the statement (as returned 22, only bounded); 6 met |"),
 ("| Lemma V18 | `v18.py`; `rowtest.py` (9) | yes | 34 only bounded (largest met on the lines) |",
  "| Lemma V18 | `v18.py`; `rowtest.py` (9) | yes | 34 only bounded (largest met on the lines); since the reports 32, met: Remark V18′ |"),
 ("| Lemma H20 | `rowtest.py` (9) | yes | 64, 68 only bounded |",
  "| Lemma H20 | `rowtest.py` (9) | yes | 64, 68 only bounded; since the reports 32 and 64 (Remark H20′), 32 met |"),
 ("ASSERTED for every multiset: (1) |T| = 22880 and the cover;",
  "ASSERTED for every multiset: (1) |T| = 22880 (as returned this said \"and the cover\": no test, see the table; and at split level 2, on the multisets counted on the lines \"split level 2\", \"Bad \\ F_0\" and assertion (6) were counts given Lemma T's first case, not counts over all divisors: the second referee's change 1);"),
])
rep('r4.md', [
 ("- **The referees' reports**: none opened. Nothing that a referee offers of its own is used.",
  "- **The referees' reports on the earlier texts**: none opened. (As returned: \"The referees' reports: none opened. Nothing that a referee offers of its own is used.\")\n"
  "- **Added after the reports.** The three reports on this text (`round20/report-referee-r16a1.md`, `-r16a2.md`, `-r16a3.md`): read whole. Of the referees' folders I opened nothing (their file names were listed); where I cite their runs it is from the reports. What the referees offer of their own is taken only where it is marked \"ADDED AFTER THE REPORTS\", with the argument written out and checked by me; the first report's 5.4 (an exhaustive list on two-prime moduli) is NOT taken as a statement (part 8). **T20 as returned** (`round20/t20/result.as-returned.md`): the statements of its Lemma C20 and Lemma N20 and of its Rules, read once; no proof read; used only in Corollary R20-T, as \"Given\". **R16b as returned** (`round20/r16b/result.as-returned.md`): the statements of its Lemma E20, Lemma S20, Lemma H20, Theorem R20 and Remark R20′, read once; no proof read; used only in Remark B. **The four reports on those two texts** (`round20/report-referee-t20a.md`, `-t20b.md`, `-t20c.md`, `-r16b.md`): their opening verdicts only. **T19**: the statement of its Lemma L7 with its credit line (for part 5). **T16**: the statement of Statement 66⁺ again (Remark W20‴). **T18**: the head of its Remark N18′ again (its standing)."),
])
rep('r5.md', [
 ("Fact E18⁺ is T18's Lemma N18 (a) with the sums and the least divisor added, as R14a's Fact E16 is for sixteen. Fact E20 is the same statement for twenty elements; its part (i) is Q3's Remark 6.1 (which needs 19 elements for 7) carried to twenty by the argument of that remark and (★1), (★2).",
  "Fact E18⁺ is T18's Lemma N18 (a) with the sums and the least divisor added; R14a's Fact E16 has the kinds and the sums for sixteen elements, but no least-divisor clause (so worded after the first referee's report, its change 4; as returned: \"as R14a's Fact E16 is for sixteen\"). Fact E20 is the same statement for twenty elements; its part (i) is Q3's Remark 6.1 (which needs 19 elements for 7) carried to twenty by the argument of that remark and (★1), (★2); **the nearer earlier step is T19's Lemma L7** (\"two live levels of 7 for nineteen elements; the proof of Q3's Remark 6.1 written out\", there at divisors 7^l·5^k), which by T19's own credit line is T13's Lemma F (Fc) for q = 7 (added after the first referee's report, its change 4; I had not looked at T19). The table text of this round has the same statement for twenty elements as its Lemma L7′, and R16b has the 128 as its Lemma E20: three texts of one morning, written apart."),
 ("  - Lemma H20 is R14a's Lemma H1 (b) (itself T16's Lemma E664 and T18's Lemma E666: \"five equal sums\"), with Lemma V18 in the place of R14a's Lemma V; Lemma H20 (a) is the remark that S′(C) needs a live level of 5 (T16's proof of Lemma E664 uses Lemmas N and N12 there; here Fact E).",
  "  - (**Changed after the third referee's report, its change 1, in its words:**) \"Lemma H20 is R14a's Lemma H1 one size up: (a) its (a), second footing; (b) first case its (b); new are the numbers 64, 68, 544, Lemma V18 for a pair over two classes, and the use for T16's set S′(C).\" (As returned: \"Lemma H20 is R14a's Lemma H1 (b) (itself T16's Lemma E664 and T18's Lemma E666: \"five equal sums\"), with Lemma V18 in the place of R14a's Lemma V; Lemma H20 (a) is the remark that S′(C) needs a live level of 5\", and Lemma H20 stood in the list \"Mine\" below.)\n"
  "  - (Added after the second referee's report, its change 4.) |S| ≤ 2·|N′(A)| is in substance T18's Rule (R4) (there for all of S′). R16b has, independently and on the same morning, Lemma W20 with the same numbers (its |Y| is s_C) and \"at most two-to-one\" (in its Proposition 1 and Lemma D), and the 34434 under (4,4,4,4,4) by another count (Remark B)."),
 ("Lemma N20h; Lemma V18; Lemma W20 as a statement with s_C; Lemma H20; Theorem R20; Hypothesis H as the exact thing left;",
  "Lemma N20h; Lemma V18; Lemma W20 as a statement with s_C (found also, apart, by R16b); Theorem R20; Hypothesis H as the exact thing left;"),
])
print('replacements made')
