"""R1464, after the two referees' reports: the changes in the parts of the text (the parts as returned are in
parts-as-returned/).  Every replacement must find its old words exactly once; nothing is written unless all do.
usage: edit_after.py"""
R = {}; L = {}
addP = open('add_P.md').read().strip('\n'); addS = open('add_S.md').read().strip('\n')
R['part1.md'] = [
 ("**Theorem A14 with its table**: for a multiset of fourteen elements, by the 3-split, |II \\ F_0|, |III \\ F_0| and the number of bad signings outside F_0 are at most:",
  "**Theorem A14 (the last column of its table) and the PROOF of that theorem, row by row (the second and third columns)**. Standing, after referee r1464a's report, its R2: the statement of Theorem A14 claims the last column of its table only; its second and third columns are, in its words, \"what the proof gives for II \\ F_0 and III \\ F_0\": a proof, not a statement. This is the wording of R1444's \"Given\" for its Statement Z14, changed there at its first referee's demand: \"the PROOF of T14's Theorem A14, row by row (a proof, not a statement): each of its 23 rows other than (10,2,2) bounds III \\ F_0 itself and, for three classes, II \\ F_0 itself, for every multiset of fourteen elements with that 3-split on every odd modulus\". I did not read that proof; referee r1464a read its rows (6,4,4), (8,4,2), (6,6,2), (9,5) and found that each bounds the set itself, and held my quotation of the 24 rows against the source by program. For a multiset of fourteen elements, by the 3-split, |II \\ F_0|, |III \\ F_0| and the number of bad signings outside F_0 are at most:"),
 ("For one row of the table of forms only: T22's Remark P146′ (14216 pairs; a referee's remark added there after its reports).",
  "For one row of the table of forms only: T22's Remark P146′ (14216 pairs; T22's third referee's remark, added there after its reports; read since, as new, by T22's first referee at its second look: \"Remark P146′ (23): holds as written.\"; standing added after referee r1464b's report, its change 5). **Heavy** (N24's word, added here after the same change): B is heavy if it is one full group at a level of 5 with one of the thirteen lists of five even sizes with sum 24.\n- **N_5(A)** (T18's word, used in Lemma S (2); the definition added after referee r1464b's report, its change 4): the signings of A that are bad at some e > 1 prime to 3, all of whose levels are live for A, with largest prime 5; outside F_0(A) these are the signings bad at a power of 5 other than 1.\n- **For the statements added after the reports** (the last sentence of statement 1, statements 3⁺ and 5⁺; each is named again at its place, with its standing): from R1064, Lemma A (its statement 4) and Lemma A⁺ (4⁺) with their proofs, Remark E4, Statement U10′; from T16 (`seventeen/t16/result.final.md`), Lemma S8, Statement 66⁺, Remark P86′; from T18, Lemma 666 and Remark N18′ (ii); from R1264, Remarks E1 and B4."),
 ("*Given: Lemma T, (G), (8.2) to (8.9), T14's table (c_II ≤ 494).*",
  "*Given: Lemma T, (G), (8.2) to (8.9); the proof of T14's Theorem A14, row by row (c_II ≤ 494; its standing is in the \"Given\" above).*"),
 ("(R1264's Fact II12 and R1064's Fact II10, one and two sizes up; the proof is shorter because T14's column is used for the signings outside F_0.)",
  "(R1264's Fact II12 and R1064's Fact II10, one and two sizes up; the proof is shorter because T14's column is used for the signings outside F_0.) **ADDED AFTER THE REPORTS: referee r1464a's (its O6): row by row the same argument gives |II(X)| ≤ 2178 for three classes** (1848 + 330, the row (12,1,1); at most 1948 in every other row), where the statement as returned has 2342. Asserted by the fifth form of my program on every X (part 3 (7)); read by nobody else. Nothing in this text uses more than 3432."),
 ("*Given: Lemma T; (P2), (P3); Lemma K6; Fact K (i), (iii); the consequence of Fact Q6; W18's Lemma 1.*",
  "*Given: Lemma T in the form (P1); Lemma K6; Fact K (i), (iii); the consequence of Fact Q6; W18's Lemma 1.* (After referee r1464a's report, its R4: as returned the line had \"(P2), (P3)\", which the proof does not use, in the place of (P1), which it uses.)"),
 ("*Given: Lemma F; Fact II14; T14's Theorem A14 with its table and Lemma N14 (34);",
  "*Given: Lemma F; Fact II14; the proof of T14's Theorem A14, row by row (the two columns c_II, c_III; standing in the \"Given\" above), its last column (614) and Lemma N14 (34);"),
 ("N1's Lemma N; Fact 5; (P1), (P3); b(2), …, b(12).*",
  "N1's Lemma N; Fact 5; (P1), (P3); (8.6) and (8.8) (used through (K1) and in \"N(X_8) ⊂ F_0\"; added after referee r1464a's report, its R4); b(2), …, b(12).*"),
 ("For (10,2,2) with the classes X_10, P, P′ the part of the pairs through III(X) is at most 4·T_10, where",
  "For (10,2,2) with the classes X_10, P, P′ the pairs that have a divisor of the definition of a level above j_X number at most 4·T_10 (worded after referee r1464a's report, its R4; as returned: \"the part of the pairs through III(X)\"). **T_10 is the number of R1064's Lemma A for the pair (X_10, Y): its case (C2a) (828 = 808 + 10·|N′(X_10)|) is sub-case (a), its case (C2b) with its list is sub-case (b). I prove it again from R1066's Lemmas L10 and L622. Mine is the number 744 and W18's 428 in the first term.** (Credit after the same report, its R1, in its words; part 5 has the quotations.) Here"),
 ("\"(6,6,2), no bad signing outside F_0 in either class of six\" (10600) are attained too.",
  "\"(6,6,2), no bad signing outside F_0 in either class of six\" (10600) are attained too. **The number 11600 of case (C1) is attained as well** (T14's multiset with 4046 bad signings as X, with Y six equal elements: |Z(X)| = 580; referee r1464a's pair and count, its R5, confirmed by my program: part 3 (7))."),
 ("**4. Lemma III (the column III outside F_0 and N′).**", addP + "\n\n**4. Lemma III (the column III outside F_0 and N′).**"),
 ("(R1264's Lemma B22 (2) and R1244's Lemma W16 (2), two elements up.)",
  "(R1264's Lemma B22 (2) and R1244's Lemma W16 (2), two elements up, with T18's three ranges of |N_5(A) \\ F_0(A)| in the place of the model's case \"N_5(A) = ∅\", which is what the brief's caution for this size asks.)"),
 ("**6. Theorem R1464 (the row (14,6,4) is closed).**", addS + "\n\n**6. Theorem R1464 (the row (14,6,4) is closed).**"),
 ("| B not heavy (H24's Statement 6), on statements that exist: T22's Remark P146′ (6·14216 for III \\ F_0) and Lemma S (1) | 85296 | 13602 | 17440 | 500722 | 1232 |",
  "| B not heavy, on T22's Remark P146′ (6·14216 for III \\ F_0) and H24's Statement 6, with this text's cover and Lemma S (1) (worded after referee r1464b's report, its change 5; as returned: \"on statements that exist\"; the form is the planner's: role paragraph, Asked (4)) | 85296 | 13602 | 17440 | 500722 | 1232 |"),
 ("| B not heavy, with Lemmas III and S (2) | 71376 | 11754 | 17440 | 484954 | 17000 |",
  "| B not heavy, with Lemmas III and S (2) | 71376 | 11754 | 17440 | 484954 | 17000 |\n| ADDED AFTER THE REPORTS (referee r1464b's arithmetic, Remark S⁺ (i)): given also T18's Remark N18′ (ii) | 71376 | 11202 | 30928 | 497890 | 4064 |\n| ADDED AFTER THE REPORTS (referee r1464b's arithmetic, Remark S⁺ (ii)): if N′(Y ∪ Z) = ∅ | 71376 | 9120 | 30928 | 495808 | 6146 |\n| ADDED AFTER THE REPORTS (referee r1464a's, Lemma P⁺ (O5)): unless X has 3-split (6,4,4) and N′(X_6 ∪ D), N′(X_6 ∪ D′) are both not empty | 71136 | 11754 | 30928 | 498202 | 3752 |"),
]
R['remarkL.txt'] = [
 ("carrying it here and the counts are mine.",
  "carrying it here and the counts are mine (the common brief asks for exactly this count: \"a count of your row's best structure with single elements and a second level of 5 and of 7 belongs to your text\"; said after referee r1464b's report, its change 8). The second level of 5 adds its 864 through N′(B); III° stays at 71136 (the third map's part 5 expected a second level of 5 to add to III)."),
 ("Each of E, III° and N′(A) reaches its number inside the row; 9576, 11754 and, inside this row, 30928 are not reached by any multiset that I counted.",
  "Each of E, III°, N′(A), N′(A′) and N′(B) reaches its number inside the row, each alone; 9576 and 11754 are not reached. (Rewritten after referee r1464b's report, its change 6, in its words; as returned: \"Each of E, III° and N′(A) reaches its number inside the row; 9576, 11754 and, inside this row, 30928 are not reached by any multiset that I counted\". N′(B) depends only on the residues modulo the part of n prime to 3, so a multiset with |N′| = 30928 can be given the 3-split (14,6,4): the referee's, two elements at each of 0, 18, 155, 191, 192, 228, 385, 402, 751, 769, 981, 999 on Z_1155, has |N′(B)| = 30928 and |N′(A′)| = 2178 (3120748 bad signings), by its count and by mine (part 3 (7)). Larger values of |S′| and W⁺(A) than I had met occur: its multiset on Z_105, two elements at each of 15, 33, 36, 51, 69, 87, 102, six at 70 and four at 35, has |S′| = 8352 and W⁺(A) = 8864 with |N′(A)| = 512, by its count and by mine; its test on eighteen elements met W⁺ = 8874 under (6,4,4,2,2), a multiset that it did not print and that I did not recount.)"),
]
R['notproved.txt'] = [
 ("whose number 20·428 + 4·824 = 11856 is so exact.",
  "whose number 20·428 + 4·824 = 11856 is so exact, and in the sub-case \"v_Y < j_6\" too (referee r1464a's pair, its R5: part 3 (7)); by Lemma P⁺ (O1), added after the reports, 11856 is the exact number of the whole case (10,2,2)."),
]
R['part2.md'] = [
 ("So |𝒫| ≤ 20·460 + 12·220 = 11840.",
  "So |𝒫| ≤ 20·460 + 12·220 = 11840. (After referee r1464a's report, its R3: the model, R1264, splits its sub-case (iii) by v_Y against j_8, with T16's Lemma S8; I dropped that split without a word. With it T_8 ≤ 208 and the case has at most 11696: Lemma P⁺ (O3).)"),
 ("So |𝒫| ≤ 20·450 + 2656 = 11656.",
  "So |𝒫| ≤ 20·450 + 2656 = 11656. (After referee r1464a's report: T18's Lemma 666 does this case in one line and gives 11496, which is attained: Lemma P⁺ (O2).)"),
 ("  So T_10 ≤ 828 and |𝒫| ≤ 20·428 + 4·828 = **11872**.",
  "  So T_10 ≤ 828 and |𝒫| ≤ 20·428 + 4·828 = **11872**. (After referee r1464a's report, its R1: T_10 as bounded in (a) and (b) is the number of R1064's Lemma A for the pair (X_10, Y), its cases (C2a) and (C2b), proved again here; the numbers 828, 824, 784, 768, 720, 632, 624, 520, 504, 480, 400 stand in its statement, and 720, 400, 760, 824, 824 in its proof; only 744 is not there. Given its Lemma A⁺, sub-case (a) has 816 and the case is exactly 11856: Lemma P⁺ (O1).)"),
 ("*Attained:* part 3 (the pairs with 11896, 11856, 11496 and 10600). ∎", "*Attained:* part 3 (the pairs with 11896, 11856, 11600, 11496 and 10600). ∎"),
]
R['part2b.md'] = [
 ("by Lemma N18 (b) every signing of N′(A) is bad at 5^i, or is one of at most 32 others, or, for (10,2,2,2,2) only, one of at most 32 further ones (the sets T and T′ of that clause, of which only one holds signings of N′(A) that are not among the first 32): at most 32,",
  "by Lemma C18 (5) only level i has signings outside F_0 bad at its power, except under (10,2,2,2,2), where the others lie in T; so by Lemma N18 (b) every signing of N′(A) is bad at 5^i, or is one of the at most 32 of N18 (a), or, under (10,2,2,2,2) only, lies in T or T′, of which only one holds signings of N′(A) not of (a) (worded after referee r1464b's report, its change 4, in its words; as returned the step from N_5(A) to \"bad at 5^i\" stood without the citation of Lemma C18 (5)): at most 32,"),
 ("(`hc24.py` asserts 384384, the list of Lemma P with 11896 and 11872, the weights and 9576, and the sums of the four forms.)",
  "(`hc24.py` asserts 384384, the list of Lemma P with 11896 and 11872, the numbers 512, 480, 450, 448, 420 of the signings with five equal sums, 9024 and 9576, and that each of the four sums is at most 501954; it only PRINTS the five largest weights 8192, 8352, 7830, 7840, 7332, the numbers 8864, 8502, 8512, 8676, and 12173 and 12481. Reworded after referee r1464b's report, its change 8; as returned: \"asserts … the weights and 9576, and the sums of the four forms\". The referee recomputed the weights by formula and by an exact count on Z_5.)"),
]
R['p3_a.md'] = [
 ("the present form adds the sets of the signings with a witness of each level). Its output:",
  "the present form adds the sets of the signings with a witness of each level; the output below was made by the first form, so those sets have no second arithmetic: said after referee r1464b's report, its change 8). Its output:"),
 ("the consequence of Fact Q6 (every signing of sum 0 that is bad at an e prime to 3 is bad at every divisor of e);",
  "the consequence of Fact Q6 (every signing of sum 0 that is bad at an e prime to 3 is bad at every divisor of e; asserted for the class Y of every pair checked, which is all that Lemma F needs, and not for the classes of six inside X: said after referee r1464b's report, its change 3);"),
 ("Every assertion of a later form is at least as strong as the like assertion of an earlier one, but for (9,5) with v_5 = v_Y.",
  "Every assertion of a later form is at least as strong as the like assertion of an earlier one for |𝒫| ≤ frame and |𝒫| ≤ the top number; the sub-case numbers of (10,2,2) and its frame are those of the fourth form only (both sides fell between the forms: 852 and 864, then 828 and 840, then 828 and 824), and (9,5) with v_5 = v_Y has its own number from the second form on. So the @@TOTAL123@@ pairs of the first three forms were held against other frames and other case numbers; **Lemma F and the case numbers as they stand in statements 2 and 3 were held on the @@TOTAL4@@ pairs of the runs of the fourth form, on the named pairs of (2) and in the pair tests inside the runs of `test_row24.py`.** (Reworded after referee r1464b's report, its changes 2 and 7, with its wording; as returned: \"Every assertion of a later form is at least as strong as the like assertion of an earlier one, but for (9,5) with v_5 = v_Y\", which is too wide.)"),
 ("its outputs say \"fourth form\" in their first line.",
  "its outputs say \"fourth form\" in the line of the count (the first line of a run; the seventh in `t_pairs24-named-4.out` and `named2.out`)."),
 ("(Lemma S (2) is asserted only through W⁺(A) ≤ 9576 on the multisets of (4)).",
  "(Lemma S (2) is asserted only through W⁺(A) ≤ 9576 on the multisets of (4)). Also not asserted (added after referee r1464b's report, its change 8): the types A, B1, B2 of Lemma F pair by pair; \"ζ is bad at every divisor of d\"; W18's Lemma 2 (b) for the same e (it is asserted for the same level only); the 400 of X_10 = (7,3) with v_Y = j_3; in Lemma S (1), that ε is given by η′ or by θ (the membership of the kinds and the total are asserted). The kinds (b1) and (b2) occur only in the random runs of (4) and in the referee's multisets of (7)."),
 ("with the third and @@TOTAL4@@ with the fourth.",
  "with the third and @@TOTAL4@@ with the fourth. (The six last rows of the table are runs of the fifth form, made after the reports, (7): @@TOTAL5@@ pairs more.)"),
 ("and asserts 9024 and 9576; and asserts that each of the forms of the theorem is at most 501954.",
  "and asserts the numbers 512, 480, 450, 448, 420 of these signings, 9024 and 9576 (the largest sums themselves and 8864, 8502, 8512, 8676 are printed, not asserted, and so are 12173 and 12481: said after referee r1464b's report, its change 8); and asserts that each of the forms of the theorem is at most 501954."),
]
R['p3_b.md'] = [
 ("a signing bad at a level below j_0 is bad at the part of d prime to 3;",
  "a signing bad at a level below j_0 is bad at SOME divisor prime to 3 (as returned this line said \"is bad at the part of d prime to 3\"; the first two forms of the program assert only the weaker form, and every multiset that they met has split level 1, so that the clause met no case; the third form asserts the clause itself, on two multisets of split level 2: (7); referee r1464b's change 1);"),
 ("the walks are short and start from one structure.",
  "the walks are short and start from one structure. (After the reports, (7): met also the number 11600 of case (C1), 11856 in a second sub-case of (10,2,2), and |N′(B)| = 30928 and |N′(A′)| = 2178 inside the row; 11872 is not only not met: by Lemma P⁺ (O1) the case (10,2,2) has exactly 11856.)"),
]
R['part4.md'] = [
 ("| Theorem A14 with its table (three columns, 24 rows; 614); Lemma N14 (34); Fact Q | T14 (`fifteen/t14/result.final.md`) | the statement and the table with its caption; not the proof |",
  "| Theorem A14 (the last column of its table; 614) and the PROOF of it, row by row (the second and third columns: a proof, not a statement; R1444's wording, in the \"Given\" of its Statement Z14: changed after referee r1464a's report, its R2); Lemma N14 (34); Fact Q | T14 (`fifteen/t14/result.final.md`); R1444 for the wording | the statement and the table with its caption; NOT the proof (referee r1464a read four of its rows, and held the 24 rows of my quotation against the source by program) |"),
 ("not the proof of Fact Q6 (its consequence is ASSERTED for every class of six that my programs meet) |",
  "not the proof of Fact Q6 (its consequence is ASSERTED for the class Y of every pair checked, which is all that Lemma F needs: reworded after referee r1464b's report, its change 3) |"),
 ("| (F1) | Q3 | as R1264's proofs use it |",
  "| (F1) | Q3 | as R1264's proofs use it |\n| ADDED AFTER THE REPORTS. Lemma A (statement 4: 828, 824 and the list by the 3-split of a class of ten), Lemma A⁺ (4⁺), Remark E4 (14), Statement U10′ (11) | R1064 (`round20/r1064/result.final.md`) | the four statements; the proofs of Lemma A⁺ and of Remark E4 whole; of the proof of Lemma A the lines of (7,3) and (6,2,2) for their numbers; not R14a's Lemma U16 nor N1's sentences behind (U10) |\n| ADDED AFTER THE REPORTS. Lemma S8, Statement 66⁺, Remark P86′ | T16 (`seventeen/t16/result.final.md`) | the three statements with their heads (standing); not the proofs |\n| ADDED AFTER THE REPORTS. Lemma 666; Remark N18′ | T18 | the statements, the head of the remark, and T18's part 0 for who read Lemma 666; not the proofs |\n| ADDED AFTER THE REPORTS. Remark E1 (statement 7), Remark B4 (statement 12) with its proof | R1264 | read |\n| ADDED AFTER THE REPORTS. The definition of \"heavy\"; Statement Z14 with its \"Given\"; the definition of N_5 | N24; R1444; T18 | read in place |"),
 ("The witness and the set M are what bring the case (10,2,2) from 12016 (every signing of O(X_10) that is bad between j_X and j_Y with 20 partners) to 11872 (20 only for those of Z(X_10), and nothing for a signing that enters no pair); the row closes with either number.",
  "(After referee r1464a's report, its R1: as returned this bullet ended \"The witness and the set M are what bring the case (10,2,2) from 12016 … to 11872 …\"; that described my own two cruder counts. R1064's proof of its Lemma A reaches 828 and 824 for the model's larger set, with no witness; so in the case (10,2,2) the witness brings only W18's 428 for T14's 436 in the first term, 11872 for 12032.)"),
 ("the device of a second level of 5 under a class of ten modulo 5 is N22's and R1064's and was carried to the row (12,6,4) by R1264's second referee; carrying it to this row and the counts are mine.",
  "the device of a second level of 5 under a class of ten modulo 5 is N22's and R1064's and was carried to the row (12,6,4) by R1264's second referee; carrying it to this row and the counts are mine (the common brief asks for exactly this count). The pair with 11600 pairs for case (C1) and the pair with 11856 in the sub-case \"v_Y < j_6\" are referee r1464a's; the multisets on Z_1155 (|N′(B)| = 30928 inside the row) and on Z_105 (|S′| = 8352, W⁺(A) = 8864) are referee r1464b's; each recounted by me.\n- **The statements added after the reports** (the last sentence of statement 1, Lemma P⁺, Remark S⁺, three rows of the theorem's table, the last sentences of Remark L (4)) are the referees', each named where it stands; the writing out, the checks against the sources and the assertions are mine."),
]
L['part4.md'] = [
 ("- **Lemma P: the list for fourteen elements and 11896.**", open('credit_P.txt').read().strip('\n')),
 ("- **The numbers** ", "- **The numbers** (rewritten after the two reports). 11896 as a sum (its summands 494 and 56 are T14's and T16's), 11872, 11840, 11784, 11656, and 744, 220, 2656, 2342, 9576, 9024, 11754, 498442, 500290, 484954: this text's. 828, 824 and the list of T_10: R1064's Lemma A. 56 and 40: T16's Statement 66⁺. 500722: the form \"B not heavy with T22's Remark P146′\" is the planner's (role paragraph, Asked (4)); only the sum is this text's. 2178 (Fact II14), 11856 and 11496 as exact numbers of their cases, 11696, 71136 under the condition of (O5) and 498202: referee r1464a's. 11202, 9120, 497890, 495808: referee r1464b's. 384384 (E), 11856 and 71136 as the tree's numbers, 12173, 3196396 with its pieces: the third map's and the first plan's (the multiset is the coordinator's)."),
]
R['part6.md'] = [
 ("(the third map's first item; here it is the second largest case, 11872, 24 below the 11896 of (6,4,4))",
  "(the third map's first item; here it is the second largest case, 11872, 24 below the 11896 of (6,4,4); after the reports: by Lemma P⁺ (O1) it is exactly 11856, and the credit for T_10 is R1064's)"),
 ("my programs assert that consequence on every class of six they meet, and I did not read its proof.",
  "my programs assert that consequence for the class Y of every pair checked (which is all that Lemma F needs; not for the classes of six inside X: reworded after referee r1464b's report, its change 3), and I did not read its proof (referee r1464a read it and found it right)."),
 ("(6,6,2) is the only one without a model line by line (two classes of six, each with its own level): the count of the signings with q = 20 in the sub-case \"exactly one class\".",
  "for (6,6,2) my count by the levels of the two classes of six has no model line by line, and its weak place is the number of the signings with q = 20 in the sub-case \"exactly one class\"; but T18's Lemma 666 does the case (the sentence as returned, \"(6,6,2) is the only one without a model line by line\", overlooked it: referee r1464a's R3; Lemma P⁺ (O2)). For (8,4,2) the model's split of sub-case (iii), which I had dropped, is restored in Lemma P⁺ (O3)."),
 ("The lemma is not needed for the row to close (the form with 13602 has 1664 to spare).",
  "The lemma is not needed for the row to close (the form with 13602 has 1664 to spare). Its largest case is the crude one (456 signings for |N_5(A) \\ F_0(A)| ≤ 168), which T18's Remark N18′ sharpens: Remark S⁺ (i), referee r1464b's."),
 ("11872, 11844, 11840, 11784 and 9576, 11754 are not met by any count.",
  "11844, 11840, 11784 and 9576, 11754 are not met by any count; 11872 cannot be met (Lemma P⁺ (O1)). After the reports also 11600 of (C1) and |N′(B)| = 30928 inside the row are met (part 3 (7))."),
]
R['part7.md'] = [
 ("(1) Whether X of 3-split (10,2,2) can pass 11856 (the lemma allows 11872 there, in sub-case (a) only; its trees have 11696 and the eight signings of S′(X) ∩ Z_II(X) add 160): not needed, since 11896 is attained in the case (6,4,4); and the exact numbers of the other cases.",
  "(1) (Settled after the reports: X of 3-split (10,2,2) cannot pass 11856, given R1064's Lemma A⁺: Lemma P⁺ (O1), referee r1464a's. As returned this item asked whether it can.) The exact numbers of the cases (C2a) (at most 11844), (9,5) (11784) and (8,4,2) (at most 11696 by Lemma P⁺ (O3)) are not known."),
 ("and its largest case is the crude one (|N_5(A) \\ F_0(A)| ≤ 168, where T18 has 456).",
  "and its largest case is the crude one (|N_5(A) \\ F_0(A)| ≤ 168, where T18 has 456). (After the reports: T18's Remark N18′ has 428 there, and the like of R1264's Remark B4 holds: Remark S⁺, referee r1464b's; neither is a trade.)"),
]
L['part7.md'] = [
 ("- **Not used:** T14's Remark 66", "- **Overlooked as returned** (referee r1464a's R3). T18's Lemma 666 gives the case (6,6,2) at 11496 in one line (Lemma P⁺ (O2)); as returned this bullet named only T14's Remark 66 (112 signings for the table's 120, which gives the same 11496) as \"not used\". The model's statement 7 (R1264's Remark E1, \"a second road to 3112 and 3072\") was not named; one size up it is the road of Lemma P⁺ (O1) to (O4). The model's split of its sub-case (iii) of (8,2,2) was dropped without a word, which is why the case (8,4,2) read 11840 and not 11696."),
]
R["p3_a.md"].append(("and it is the largest |𝒫| that the runs of the five generators of `t_pairs24.py` met", "and it is the largest |𝒫| that the runs of the five generators of `t_pairs24.py` met as returned (after the reports the run `climb-75` of the fifth form met 11880, in the case (6,4,4): (7))"))
OUT = {}; BADS = []
for name in sorted(set(R) | set(L)):
    s = open(name).read()
    for old, new in R.get(name, []):
        if s.count(old) != 1: BADS.append((name, s.count(old), old[:90]))
        s = s.replace(old, new)
    lines = s.split('\n')
    for prefix, newline in L.get(name, []):
        hit = [i for i, l in enumerate(lines) if l.startswith(prefix)]
        if len(hit) != 1: BADS.append((name, len(hit), 'LINE ' + prefix))
        else: lines[hit[0]] = newline
    OUT[name] = '\n'.join(lines)
    print(name, len(R.get(name, [])), 'replacements,', len(L.get(name, [])), 'lines replaced')
assert not BADS, BADS
for name, s in OUT.items(): open(name, 'w').write(s)
import shutil
shutil.copyfile('part0.new.md', 'part0.md')
open('part6.md', 'a').write("\n7. **The statements added after the reports** (the last sentence of statement 1; Lemma P⁺ (O1) to (O5); Remark S⁺ (i), (ii)): each is a referee's argument, written out and checked by me against the sources, asserted by my programs, and read by nobody else. In the order in which I would attack them: (O1): that the proof of R1064's Lemma A⁺ carries word for word from a signing of III° to a pair of 𝒫(X_10, Y) (its two pairs must share η_10, not η; its end \"against ε ∈ III°\" becomes \"against the definition of 𝒫\"), and its standing through (U10), which I take from R1064 without having read R14a's Lemma U16 or N1's sentences; (O5): the list of cases behind \"unless\"; Remark S⁺ (ii): that |N′(A′)| drops out when N′(Y ∪ Z) = ∅; (O2) and (O3): one line each from statements that I read and proofs that I did not; Remark S⁺ (i): it rests on a remark of T18 that only its drawer has read.\n")
print('written')
