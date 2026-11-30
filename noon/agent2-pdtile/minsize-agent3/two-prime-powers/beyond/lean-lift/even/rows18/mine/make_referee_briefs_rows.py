"""agent3, 30 November 2026.  The briefs for the referees of the texts of the round "rows18" (the open first splits of
eighteen elements): the common head `common_head.rows.txt` with the marks filled for each referee.
usage: make_referee_briefs_rows.py NAME [NAME ...]     (writes ../brief-referee-NAME.md for each name given)"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
head = open(os.path.join(HERE, 'common_head.rows.txt'), encoding='utf-8').read()
FORBID_ALL = ['`rows18/r14a/`', '`rows18/r14b/`', '`rows18/r10/`', '`rows18/r8/`']
R10_WHAT = ("It claims that one of the three first splits of eighteen elements that were open, (10,4,4), is closed: no multiset with that first split has more than 57582 bad signings, "
            "22 below the 57604 of the best multiset known. If it stands, two first splits remain between 57604 and the largest share of eighteen elements.")
R10_CLAIM = ("It claims Theorem R: at most 6960 + 1368 + 634 = 8962 bad signings outside \"sum 0\" for the first split (10,4,4), by Lemma III (the column III: 1368 where T18 has 1440), "
             "Lemma W (the signings of II with unequal class sums, counted by weights: at most 170, where T18's rule has 204) and Lemmas H and S (under the five structures of 5 that allow more than 256 signings "
             "at powers of 5, |S′| is at most 82, 122, 140, 130, 140 beside |N′(B)| ≤ 544, 512, 482, 480, 484).")
SPEC = {
 'r10a': dict(T='r10', MINUTES='an hour', WHAT=R10_WHAT, CLAIM=R10_CLAIM, KNOWN='',
   PART=("**Your part: the structure of 5**: Fact O, Fact E14, Lemma H ((H0), the two tools, the levels k > i, the level k = i; its (a), (b), (c)), Lemma S (the one-sided bounds, the step \"both sides\", "
         "the three structures done by hand) and Remark R′. Another referee has the rest (Statement O10⁺, Lemma III, Lemma W, the assembly of Theorem R with its uses of T18 and T14): take Lemma W's statement as given, "
         "and say if what you find needs it otherwise."),
   ATTACK="\n".join([
     "- **By the text itself \"closed\" hangs on two structures alone, (4,4,4,4,2) and (6,4,4,2,2)**: there |N′(B)| can be 544 and 512, and the row needs |S′| ≤ 112 and ≤ 144. Lemma S has 82 and 122, and the author's tests met only 32 and 66 (its part 6: \"the constants 82 and 122 are not probed\"). **Find the truth: what is the largest |S′| under each of the two structures?** Exhaust what can be exhausted (every way in which the classes C, Y, Z of the first split can lie among the five classes modulo 5, with the deeper levels and the second primes that the exceptional vectors need), and search hard for a multiset with |S′| above 112 under (4,4,4,4,2), above 144 under (6,4,4,2,2), or with |S′| + |N′(B)| above 656 under any structure.",
     "- (H0): does Fact E14 give \"5 | e′\" for every signing of N°(A)? Fact E14's cases q = 13 and q = 11 (the structures it lists and excludes: is the list complete?).",
     "- \"No level k > i\" for (6,4,4,2,2) and (8,4,2,2,2): the count of the nine (or seven) other elements. The tool (U2): T18's Fact E for pairs of classes (as it stands in the final T18) and Fact O for the \"short pairs\": is each used for the object it is stated for?",
     "- The exceptional vectors of (b) and (c) with their numbers 18, 18, 20, 22, 8, 8. A first hand list of the author \"missed one\" vector for (6,4,4,2,2) (its part 7): write the enumeration yourself; is the list of `hcases.py` complete?",
     "- Lemma S, \"Both sides\": \"η has fourteen equal signs\" exactly when η′ has; \"if N°(A) or N°(A′) is empty, |S′| ≤ 2; otherwise |S′| ≤ 2 + min(W°(A), W°(A′))\"; the direct count of 32 for disjoint supports under (4,4,4,4,2); the list of five vectors for (6,4,4,2,2).",
     "- Fact O for eleven elements (the 22), used for the vector (10,1,1,1,1)."]),
   TESTS=("multisets with the first split (10,4,4) under each of the five heavy structures at level 1 AND at deeper levels of 5, with residues at 7, 49, 11, 13 that the exceptional vectors need; fourteen-element sub-multisets alone (Lemma H); "
          "Fact O and Fact E14 exhaustively where that is possible (all multisets of Z_7, Z_11, Z_13, Z_49 by class sizes)."),
   REFUTE="Try to find a multiset with the first split (10,4,4) and more than 57582 bad signings, or more than 57604.",
   FORBID=['`rows18/r14a/`', '`rows18/r14b/`', '`rows18/r8/`', 'the other referees\' folders `rows18/referee-*/` and their reports `rows18/report-referee-*.md`']),
 'r10b': dict(T='r10', MINUTES='an hour', WHAT=R10_WHAT, CLAIM=R10_CLAIM, KNOWN='',
   PART=("**Your part: the 3-tree side and the assembly**: Statement O10⁺ (read the rows of N1's proof of Theorem 5 yourself), Lemma III, Lemma W (1) and (2) with its weights, Theorem R with its cover and its sums, "
         "and every use of T18 (Lemma C18 (5); Lemma N18 (b), (c), (d): against the FINAL T18) and of T14 (Fact Q; Lemma N14 as stated; the proof of its row (10,2,2)). Another referee has Fact O, Fact E14, Lemma H and Lemma S: take their statements as given."),
   ATTACK="\n".join([
     "- Lemma III: the step \"a signing of four elements that is bad at d … is bad at every divisor of d\" (Fact Q: read its statement in T14; is it applied to the object it is stated for?); \"if v < j_C … ε ∈ N′(B)\"; the class of ten without a split level; the count 38·6·6 (are the three parts independent, and are all signings of III outside F_0 and N′(B) counted?).",
     "- Statement O10⁺: the fourteen rows of N1's proof of Theorem 5: is \"II and III together\" what each row bounds, for the set O*(X) as the text defines it (the signings outside F_0 bad at some d with 3^j | d)? The 38 at (6,2,2).",
     "- Lemma W (1): \"(ε|Y, −ε|Z) ∈ N(Y ∪ Z), eight elements, so its sum is 0 (8.8)\"; \"ε is determined by η and ε|Z\"; the weights 6, 4, 1; is |S′| ≤ W(A) what the argument gives?",
     "- Lemma W (2): T14's Lemma N14 AS IT STANDS (N_7c, |N_7x| ≤ 26, |N_11| ≤ 2, \"If N_5 ≠ ∅ then N_7x = ∅ and N_11 = ∅\", \"at most 20\" for seven structures of N_5), each for the multiset A = C ∪ Y of fourteen elements; the two weight formulas; 170 = 2 + 6·28. The author did not read the proof of Lemma N14; the 170 was not met by its tests (largest W met: 140).",
     "- Theorem R: the cover Bad(B) \\ F_0 ⊂ E ∪ S′ ∪ (III \\ (F_0 ∪ N′(B))) ∪ N′(B); |E| = 6960; the split by |N_5(B) \\ F_0| ≤ 256 or more, against the FINAL T18's Lemma C18 (5) and Lemma N18 (b), (c), (d) (and its Remark N18′); the six sums 626, 634, 622, 610, 624, 626; \"at most 57582\".",
     "- Does the text say plainly what it rests on in T18, and does anything that it uses read otherwise in the final T18?"]),
   TESTS=("multisets with the first split (10,4,4) on moduli with 9, 27, 81 and with 5, 7, 11, 13, the class of ten with every 3-split of ten elements and at SEVERAL split levels (the author's multisets all have split level 1): the cover of Theorem R piece by piece, Lemma III, |S′| ≤ W(C ∪ Y), W(A) ≤ 170; "
          "Statement O10⁺ on ten elements, exhaustively on Z_27 and Z_81 if you can."),
   REFUTE="Try to find a multiset with the first split (10,4,4) and more than 57582 bad signings, or more than 57604.",
   FORBID=['`rows18/r14a/`', '`rows18/r14b/`', '`rows18/r8/`', 'the other referees\' folders `rows18/referee-*/` and their reports `rows18/report-referee-*.md`']),
}
R14_WHAT = ("It claims that one of the three first splits of eighteen elements that were open, (14,2,2), is closed, and more: that the largest number of bad signings with that first split is exactly 57594, "
            "ten below the 57604 of the best multiset known. By its own account its final form was found late in the sitting.")
R14_CLAIM = ("It claims Theorem R: at most 6006 + 2288 + 680 = 8974 bad signings outside \"sum 0\" for the first split (14,2,2), attained; by the cover T ∪ S ∪ W ∪ N′(B) (Proposition 1), "
             "Lemma I (|S| ≤ 136 by an injective map, which needs Lemma U16: for sixteen elements and a signing outside \"sum 0\" that is bad at divisors prime to 3, one of those divisors divides all the others), "
             "Lemma W (|W| ≤ 4·(572 + m_Q) ≤ 2320, where T18 has 2456 for the column III) and Lemma H1 (a trade under the structure (4,4,4,4,2) of 5: |S| + 4·m_Q ≤ 136).")
R14_FORBID = ['`rows18/r14b/` (another instance has the same row by another road)', '`rows18/r10/`', '`rows18/r8/`', 'the other referees\' folders `rows18/referee-*/` and their reports `rows18/report-referee-*.md`', 'the other texts\' reports `rows18/report-r*.md`']
SPEC.update({
 'r14a1': dict(T='r14a', MINUTES='an hour and a quarter', WHAT=R14_WHAT, CLAIM=R14_CLAIM, KNOWN='',
   PART=("**Your part: sixteen elements at divisors prime to 3**: the three small facts (Z), (D7), (CRT); Fact E16; Lemma U16 with its cases (I) and (II), its types (7), (11), (13) and every pair of types; Lemma V. "
         "Two other referees have the rest (the cover and the two injectivity arguments; the trade and the assembly): they take Lemma U16 as stated, so it is yours alone."),
   ATTACK="\n".join([
     "- **Lemma U16 is new, and Lemma I, hence the 136 in every case of the theorem, rests on it.** By the author's part 6 no multiset of its tests has a signing whose least divisor has three primes, and none has a least divisor 91 or 143: \"those branches of the proof are tested only in that no counterexample appeared\". Build multisets of sixteen elements that reach those branches (moduli such as 385, 455, 715, 1001, 5005, with 25, 49, 121 where a second level is needed), or show that they cannot occur, and test the conclusion there. Try to construct a signing of N′ that is bad at two divisors prime to 3 of which neither divides the other and at no common divisor of the two.",
     "- \"A minimal divisor with 7 in it has the FIRST live level of 7\": the text takes this from T16's Lemma R16 (ii) as it stands. Read that statement: does it say this, for a divisor with other primes beside 7?",
     "- (II.0); type (13) (the structure (4,1^12), the sum 8v, \"type (13) has one member at most\", and the conclusion on level i_1 of 5); the last sub-case (thirteen equal signs bad at 11^(a*)·7^j); \"type (11) against 7^(l_1)\" with its list of four structures of 11 (by the author's part 7 the first writing of this case was wrong).",
     "- (CRT): \"q_1·q_2 > 16 ≥ |σ(U) − σ(U′)|\"; the case of an empty U′; is it used each time for a multiset of at most sixteen elements and for prime POWERS as stated?",
     "- Fact E16: the cases q = 13, 7, 11 with their counts 8 and 2; is each list of structures complete? Lemma V."]),
   TESTS=("multisets of sixteen elements on moduli made of 5, 25, 125, 7, 49, 11, 121, 13, 169 and their products, three primes at once among them: for every signing outside \"sum 0\" the set of ALL divisors prime to 3 at which it is bad, and whether one divides all the others; "
          "Fact E16 exhaustively where that is possible (all multisets of sixteen elements of Z_7, Z_11, Z_13, Z_49, Z_77 by class sizes)."),
   REFUTE="A counterexample to Lemma U16 is worth more than anything else you can bring.",
   FORBID=R14_FORBID),
 'r14a2': dict(T='r14a', MINUTES='an hour and a quarter', WHAT=R14_WHAT, CLAIM=R14_CLAIM, KNOWN='',
   PART=("**Your part: the cover and the two injectivity arguments**: Proposition 1, Lemma I (take Lemma U16 as stated: another referee has it), Statement 10⁺, Lemma W with (★) and its cases (1), (2), (3), "
         "and every use of T14 in them (Fact Q; the last sentence of Statement N12⁺; the two columns of Theorem A14's table; the sentence of its proof that is Statement 10⁺) and of T12's Lemma N12 (|N′| ≤ 8). A third referee has Lemma H1 and the assembly of Theorem R."),
   ATTACK="\n".join([
     "- **Lemma W \"was found in the last part of the sitting\"** (the author's part 6): it brings T18's 2456 for the column III down to 2320 by leaving out the signings that are in N′(B). Read (★) and each case line by line: case (2), the injectivity inside the class of fourteen (is the last sentence of T14's Statement N12⁺ stated for EVERY multiset of twelve elements, and is C_10 ∪ Q such a one?); case (3) (a class of ten whose signing is bad below its own split level sends ε into N′(B)); the first paragraph (\"ε is determined by c and the signs of the two pairs\": |W| ≤ 4·X_W); the 3-splits of C other than (10,2,2): which column of T14's table bounds what, and is the largest 570?",
     "- T18's third referee gives a multiset on Z_8505 for which III outside \"sum 0\" is 2456 (its change 3 in `round19/report-referee-t18c.md`): count W for it and for its neighbours: is |W| ≤ 2320 there, and which signings of III are in N′(B)?",
     "- Lemma I: the step with Fact Q (read its statement in T14); \"p_1 ≢ p_2 modulo e_r\"; how Lemma U16 is used (it gives ONE divisor that divides all the others: is that what the step needs?); \"S is defined symmetrically in P and P′\".",
     "- Proposition 1: |T| ≤ 6006; \"η(ε) ∈ N′(A)\"; is the cover T ∪ S ∪ W ∪ N′(B) all of Bad(B) outside \"sum 0\"?",
     "- Statement 10⁺ rests on one sentence of T14 about N1's proof, which the author did not read: read the rows of N1's proof of Theorem 5 yourself."]),
   TESTS=("multisets with the first split (14,2,2), the class of fourteen with EVERY 3-split of fourteen elements and with split levels 1, 2 and 3 (moduli with 9, 27, 81, 243), with 5, 7, 11, 13: |S| ≤ |N′(A)| and the injectivity itself; |W| ≤ 4·(572 + m_Q) and each of its three cases one by one; X_W ≤ 570 for the other 3-splits; "
          "Statement 10⁺ on ten elements, exhaustively on Z_27 and Z_81 if you can."),
   REFUTE="Try to find a multiset with the first split (14,2,2) and more than 57594 bad signings.",
   FORBID=R14_FORBID),
 'r14a3': dict(T='r14a', MINUTES='an hour and a quarter', WHAT=R14_WHAT, CLAIM=R14_CLAIM, KNOWN='',
   PART=("**Your part: the trade and the assembly**: Lemma H1 (a), (b), (c) (take Lemmas I, V and W as stated: two other referees have them), Theorem R (i) and (ii), Corollary R′, and every use of T18 (Lemma C18 (5); Lemma N18 (b), (c), (d): against the FINAL T18), "
         "of T16 (Lemma N16 (b), (c), (d), (e)) and of T12 (the two sentences of Lemma N12 on live levels). And the claim of exactness: that 57594 is attained and that nothing in the row has more."),
   ATTACK="\n".join([
     "- **The theorem is exact: it has no room at all.** In case (ii) outside the structure (4,4,4,4,2) the bound is 136 + 32 + 512 = 680, a sum of three largest values: is |N′(B)| ≤ 512 there by the FINAL T18 for every multiset that is not one full group (4,4,4,4,2) at a level of 5 (its Lemma C18 (5), Lemma N18 (b), (c), (d), its Remark N18′)? The author did not decide whether 8974 occurs outside (4,4,4,4,2): decide it if you can.",
     "- Lemma H1 (a): \"if C misses one of the classes, then m_Q = 0\" rests on two sentences of T12's Lemma N12 (\"N_5 = ∅ if 5 has no live level\"; \"no signing outside F_0 is bad at 7^l alone\"). Read them at their place and what T12 says of when they were added and who read them (T18's final text says of these sentences what its second referee found); does T18's Fact E give the same without them?",
     "- Lemma H1 (b): the two cases (the two pairs in two different classes of four; a pair over two classes); the use of Lemma N16 (b), (c), (d) (|N_7c(A) ∪ N_11(A)| ≤ 8); \"so |S| ≤ 8 + 8\"; the sizes (3,3,4,4,2) and (3,4,4,4,1) for Lemma V. Is the case list complete (P and P′ both in the class of two? both in one class of four?)",
     "- Theorem R (i): the 3-splits of the class of fourteen other than (10,2,2): 8966.",
     "- Search hard, by structure, for a multiset with the first split (14,2,2) and more than 57594: the class of fourteen with 3-tree (10,2,2), (6,2,2), (2,2,2) and m_Q = 8 together with |S| = 136 and |N′(B)| = 512; the structures (6,4,4,2,2) and (8,4,2,2,2) of 5; moduli with 81, 243, 25, 49."]),
   TESTS=("multisets with the first split (14,2,2) under each of the five heavy structures of 5 and outside them, the two pairs of the first split in every kind of place, with the residues at 7 (and 11, 13) that give N′(B) its largest values: the pieces |T|, |S|, |W|, |N′(B)|, m_Q, and the assertions of Lemma H1 and of Theorem R (ii) case by case."),
   REFUTE="A multiset with the first split (14,2,2) and more than 57594 bad signings would refute the theorem; one with more than 57604 would change what is known about eighteen elements. Count any such twice, with two programs.",
   FORBID=R14_FORBID),
})
R8_WHAT = ("It claims that the last of the three first splits of eighteen elements that were open, (8,6,4), is closed: no multiset with that first split has more than 57586 bad signings, "
           "18 below the 57604 of the best multiset known. Two other texts claim the two other rows closed, and other referees are reading them; if all three stand, the largest share of bad signings of eighteen elements is known.")
R8_CLAIM = ("It claims Theorem R8: at most 7056 + 1248 + 662 = 8966 bad signings outside \"sum 0\" for the first split (8,6,4), by T16's Remark P86′ (at most 208 pairs for a class of eight beside a class of six: 1248 for the column III, where T18 has 1344) "
            "and Lemma E864, a trade on the model of T18's Lemma E666: with n_X, n_Y, n_Z the numbers |N′| of the ten, twelve and fourteen elements that are left when one class is taken out, |S′| ≤ (n_Y·n_Z + n_X·n_Z + n_X·n_Y)/2; "
            "|S′| ≤ 34 under the structure (4,4,4,4,2) of 5 and ≤ 142 under (6,4,4,2,2); so |S′| + |N′(B)| ≤ 662, where the row needs 680.")
R8_FORBID = ['`rows18/r14a/`', '`rows18/r14b/`', '`rows18/r10/`', 'the other referees\' folders `rows18/referee-*/` and their reports `rows18/report-referee-*.md`', 'the other texts\' reports `rows18/report-r1*.md`']
SPEC.update({
 'r8a': dict(T='r8', MINUTES='an hour and a half', WHAT=R8_WHAT, CLAIM=R8_CLAIM, KNOWN='',
   PART=("**Your part: the structure of 5**: Statement N14⁺⁺ (an extract from the PROOF of T14's Lemma N14), the two facts (L), (L′) and (M), and Lemma E864 (2) with (A), (B), (C) and (3) with (A′), (B′), (C′), with their bounds 34 (and the count 20) and 142. "
         "Another referee has (1), (4), Theorem R8 with T16's Remark P86′ and the uses of T18: take (1) as stated."),
   ATTACK="\n".join([
     "- **Statement N14⁺⁺ is taken from a proof, not from a statement.** In T14 the sentence on the class c_0 (\"at least one element of each subclass of three or five lies in c_0\") stands in the paragraph \"If N_5 ≠ ∅ then N_7x = ∅\"; the author says that its argument does not use N_5 ≠ ∅. Read T14's proof of Lemma N14 (its first paragraph, the cases q = 5, q = 11, q = 7 (C), and that paragraph) against (i), (ii), (iii) and against the count over t = 0, 1, 2, 3 that gives |c_0| ≥ 6. The author tested (iii) exhaustively on Z_35 only (one level of 5, one of 7): test it with two levels of 5 or of 7 and with the primes 11 and 13.",
     "- (2): (A), (B), (C); the three cases of the bound 34; the count 20 (16 + 4, and 16), done by hand: the author's tests met 16 and never 20.",
     "- (3): the fact (M); (A′) with its second vector (0,3,3,1,1) (the structure ((6,1,1,1,1); 0) of the ten elements); (B′), which rests on one sentence of T12's Lemma N12 (|N′| is 8 only for the structure ((4,2,2,2,2); 0)): read it at its place, with what T12 says of when it was added and who read it; (C′), its five exclusions and n_Z ≤ 2; the bound 142 for \"n_X ≠ 0 and n_Y ≤ 6\". By the author's part 6: if n_Y = 8 could occur outside (B′), that case would have 178, and 178 + 512 = 690 is more than the row allows.",
     "- Which of the two inequalities of the reduction (|S′| ≤ 136 under (4,4,4,4,2), ≤ 168 under (6,4,4,2,2)) needs which part of the lemma (the author's Remark R8′ (b)): is that right?"]),
   TESTS=("multisets with the first split (8,6,4) under (4,4,4,4,2) and under (6,4,4,2,2), at level 1 AND level 2 of 5, with EVERY way of dealing the five classes to X, Y, Z, and with residues at 7, 49, 11 that make n_X, n_Y, n_Z not 0: the vectors of (A), (B), (C), (A′), (B′), (C′) and |S′| against 34, 20, 142; "
          "multisets of fourteen elements on Z_175, Z_245, Z_385, Z_455 for Statement N14⁺⁺."),
   REFUTE="Try to find a multiset with the first split (8,6,4) and |S′| above 136 under (4,4,4,4,2), or above 168 under (6,4,4,2,2), or with more than 57586 bad signings.",
   FORBID=R8_FORBID),
 'r8b': dict(T='r8', MINUTES='an hour and a half', WHAT=R8_WHAT, CLAIM=R8_CLAIM, KNOWN='',
   PART=("**Your part: the frame and what it stands on**: Lemma E864 (1) and (4), Theorem R8 (the cover, |E| = 7056, the column III through T16's Remark P86′), Remark R8′, and every use of T16 (Remark P86′ with Lemmas S8 and P86; Statement N10⁺), "
         "of T18 (Lemma C18 (5); Lemma N18 (b), (c), (d): against the FINAL T18) and of N1 (Lemma T, (8.4), Lemma N). Another referee has Statement N14⁺⁺ and (2), (3): take their bounds 34 and 142 as stated."),
   ATTACK="\n".join([
     "- **T16's Remark P86′ (208 pairs) carries the row**: without it the row is open (the author's Remark R8′ (c)). It is a remark added after T16's reports; read its head in T16 for its standing (who argued it, who read it), then its proof and the proofs of Lemmas S8 and P86 line by line: the three cases j_6 = j_8, j_6 > j_8, j_6 < j_8 with 128, 208, 204, and \"at most 160 if one of the two sets is empty\". Count pairs yourself, exhaustively where you can (every class of eight with every class of six on Z_27, Z_81, Z_243 and with a second prime).",
     "- Theorem R8: \"ε|Z has sum 0 (8.4): at most 6 signings … the pair (ε|X, ε|Y) is a pair of bad signings of a class of eight and a class of six, bad at the common divisor d, not both of sum 0\": is Remark P86′ stated for exactly this, and is 6·208 right (are the three parts independent, are all signings of III outside \"sum 0\" counted)? The cover; |E| = 7056.",
     "- Lemma E864 (1): \"the pair (η, η′) determines ε\"; \"of η′, −η′ at most one agrees with η on X\"; S′ = T_X ∪ T_Y ∪ T_Z; the numbers 2, 8, 34 at their sources.",
     "- (4): the seven sums against the FINAL T18 (Lemma C18 (5), Lemma N18 (b), (c), (d), Remark N18′); 662; does anything that is used read otherwise in the final T18?",
     "- Remark R8′ (a): the reduction of T18's third referee (680; 136 and 168)."]),
   TESTS=("multisets with the first split (8,6,4) on moduli with 9, 27, 81, 243, with 3-trees inside the three classes and at split levels 1, 2 and 3 (the author's multisets have split level 1, a few 2): the cover piece by piece, |III outside \"sum 0\"| ≤ 1248, |S′| ≤ (n_Y·n_Z + n_X·n_Z + n_X·n_Y)/2 with the three terms one by one, |S′| + |N′(B)| ≤ 662; pairs of a class of eight and a class of six."),
   REFUTE="Try to find a multiset with the first split (8,6,4) and more than 57496 bad signings (the best known), more than 57586, or more than 57604.",
   FORBID=R8_FORBID),
})
for name in sys.argv[1:]:
    sp = SPEC[name]; t = head
    for k in ('MINUTES', 'WHAT', 'KNOWN', 'T', 'CLAIM', 'PART', 'ATTACK', 'TESTS', 'REFUTE'):
        t = t.replace('@@%s@@' % k, sp[k])
    t = t.replace('@@R@@', name).replace('@@FORBID@@', ', '.join(sp['FORBID']))
    t = re.sub(r'\n\n\n+', '\n\n', t)
    assert '@@' not in t, re.findall(r'@@[A-Z]+@@', t)
    out = os.path.join(HERE, '..', 'brief-referee-%s.md' % name)
    open(out, 'w', encoding='utf-8').write(t); print(name, len(t.split()), 'words ->', os.path.normpath(out))
