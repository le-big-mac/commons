"""R1464, the last replacements after the two referees' second looks (the parts as at the second look are in
parts-at-second-look/).  Every replacement must find its old words exactly once; nothing is written unless all do.
usage: edit_last.py"""
q744 = "the third sub-case with v_Y ≥ j_6: 600 + 64 + 2·4·(8 + 2) = 744"
assert q744 in open('quote744.txt').read()          # the line as the program took it from R1064 with the line breaks out
R = {}
R['part0.md'] = [
 ("**What I changed and added after the reports (part 8; the statements 3⁺ and 5⁺, the added clause of statement 1, three rows of the theorem's table, part 3 (7)) has been read by nobody.** No number of a numbered statement as returned has changed.",
  "**Second looks.** What I changed and added after those reports (part 8, first list; the statements 3⁺ and 5⁺, the added clause of statement 1, three rows of the theorem's table, part 3 (7)) has been read by the two referees at second looks, each of the text as it stood then (`result.as-at-second-look.md`), each also reading the other's arguments as I had written them out; their reports are `../report-referee-r1464a-2.md` and `../report-referee-r1464b-2.md`. Referee r1464a: \"Nothing mathematical fails: every added clause holds as written, every sum recomputes, and no assertion of mine failed.\" (Remark S⁺, statement 5 (2) as rewritten, the new rows of the theorem's table and Remark L (4) are the other referee's matters: its reading of those is an independent one; its reading of its own Lemma P⁺ (O1) to (O5) and of the last sentence of statement 1, as I wrote them out, is not.) Referee r1464b: \"Nothing in the revised text breaks.\" \"Lemma P⁺ holds as I read it against its sources and against 12609 pairs formed from the definition with my own counter.\" (Lemma P⁺ and the clause of statement 1 are the other referee's arguments: its reading of them is an independent one, with R1064's proofs of Lemma A and of Lemma A⁺ read at their source; it also read parts 0 and 5 and part 3 (7); its reading of its own Remark S⁺ and of the two rows, as I wrote them out, is not.) (After the first reports this passage said that what was added \"has been read by nobody\".) **The last replacements after those looks (part 8, second list) are made, and what I changed now has been read by nobody.** No number of a numbered statement as returned has changed."),
 ("each the referee's whose it is, written out, checked line by line and asserted by programs of mine; read by nobody else).",
  "each the referee's whose it is, written out, checked line by line and asserted by programs of mine; read since at the second looks, each as new by the referee who had not drawn it: the paragraph above)."),
 ("and a closing clause: **at most 11856 pairs,", "and a closing clause, **given R1064's Lemma A⁺ (through (O1))**: **at most 11856 pairs,"),
]
R['part1.md'] = [
 ("Asserted by the fifth form of my program on every X (part 3 (7)); read by nobody else. Nothing in this text uses more than 3432.",
  "Asserted by the fifth form of my program on every X (part 3 (7)). Read since, at the second looks: as new by referee r1464b (\"Statement 1, last sentence, holds.\"), and by referee r1464a, whose it is (\"Each is what I offered and each proof holds as written.\"), which is not an independent reading. Nothing in this text uses more than 3432."),
 ("Mine is the number 744 and W18's 428 in the first term.** (Credit after the same report, its R1, in its words; part 5 has the quotations.)",
  "Mine in this case are W18's 420 + 8 = 428 in the first term and the sum 11872; the number 744 (v_Y = v_6) stands in R1064 as well, in the proof of its Remark E1.** (Credit after referee r1464a's first report, its R1, and its second, its change 1, in its words. The words of the first report that the text had taken here, \"Mine is the number 744\", were that referee's error, found at the second looks by itself and by referee r1464b, each alone; part 5 has the quotations.)"),
 ("written out, checked line by line and asserted by programs of mine (part 3 (7)); read by nobody else.** *Given: Lemma F and Lemma P with their proofs; (P1), (P2), (P3); and for each clause what it names.*",
  "written out, checked line by line and asserted by programs of mine (part 3 (7)). Read since, at the second looks: as new by referee r1464b (\"Lemma P⁺ holds as I read it against its sources and against 12609 pairs formed from the definition with my own counter.\"; it read R1064's proofs of Lemma A and of Lemma A⁺ at their source), and by referee r1464a, whose it is (\"Each is what I offered and each proof holds as written.\"), which is not an independent reading. The bracket of (O3) and two \"Given\" items, changed after those looks, are read by nobody as they stand.** *Given: Lemma F and Lemma P with their proofs; Lemma III (for the last clause of (O5); added after referee r1464a's second report, its change 4); (P1), (P2), (P3); and for each clause what it names.*"),
 ("T_8 ≤ 208 (204 if all levels of O(X_8) are at least j_Y and v_Y < j_8, 160 if v_Y ≥ j_8: the split of sub-case (iii) that the model, R1264, makes for (8,2,2) and that this text as returned dropped)",
  "T_8 ≤ 208 (in sub-case (iii), where all levels of O(X_8) are at least j_Y: 204 if v_Y < j_8, 160 if v_Y ≥ j_8; in sub-case (ii) v_Y ≥ j_8 holds too, and there the number is 208. This is the split of sub-case (iii) that the model, R1264, makes for (8,2,2) and that this text as returned dropped; the bracket reworded after the second looks: r1464a's change 3, r1464b's change 7)"),
 ("*Given also: T16's Lemma S8 (M ≤ 40 whenever O ≠ ∅); or, as a second road,",
  "*Given also: T16's Lemma S8 (M ≤ 40 whenever O ≠ ∅; a lemma of T16 as returned, read by T16's third referee: \"I found no gap in my part.\"; the model's Lemma A22 is given it too: standing added after referee r1464a's second report, its change 4); or, as a second road,"),
 ("written out, checked and asserted by programs of mine (part 3 (7)); read by nobody else.**",
  "written out, checked and asserted by programs of mine (part 3 (7)). Read since, at the second looks: as new by referee r1464a (\"Remark S⁺ (i) and (ii), Statement 5 (2) and Remark L (4) hold.\"), and by referee r1464b, whose it is (\"Remark S⁺ and the two rows: hold.\"), which is not an independent reading.**"),
 ("and for one of them T22's Lemma P146 with its Remark P146′ (14216).*",
  "and for one of them T22's Lemma P146 with its Remark P146′ (14216); for the three rows added after the reports: Lemma P⁺ with what its (O1) is given (R1064's Lemma A⁺ with its proof, and (U10)), and Remark S⁺ with what it is given (this clause added after the second looks: r1464a's change 2, r1464b's change 3).*"),
 ("| ADDED AFTER THE REPORTS (referee r1464a's, Lemma P⁺ (O5)): unless X has 3-split (6,4,4) and N′(X_6 ∪ D), N′(X_6 ∪ D′) are both not empty | 71136 | 11754 | 30928 | 498202 | 3752 |",
  "| ADDED AFTER THE REPORTS (referee r1464a's, Lemma P⁺ (O5)), **given what Lemma P⁺ (O1) is given (R1064's Lemma A⁺ with its proof, and (U10))**: unless X has 3-split (6,4,4) and N′(X_6 ∪ D), N′(X_6 ∪ D′) are both not empty | 71136 | 11754 | 30928 | 498202 | 3752 |"),
 ("The row stays closed with the Rules' S′ as long as the pairs of Lemma P number at most 12173, and with Lemma S (2) at most 12481.",
  "The row stays closed with the Rules' S′ as long as the pairs of Lemma P number at most 12173, and with Lemma S (2) at most 12481. (The conditions of the added rows combine. As the two referees' arithmetic at their second looks, each alone, and not as rows of this table: 497650 given T18's Remark N18′ under the condition of (O5), and 495568 if N′(Y ∪ Z) = ∅ under the condition of (O5), each given also what (O1) is given; and, referee r1464a's, 495248 with Remark S⁺ (i) and (ii) together, where |S′| ≤ max(20·428, 20·288, 8512) = 8560.)"),
]
R['remarkL.txt'] = [
 ("a multiset that it did not print and that I did not recount.)",
  "a multiset that it did not print and that I did not recount.) (5) *The best multisets and the closing clause* (referee r1464b's count, at its second look; recounted by my program, `recount_o5.out`): the row's best multisets, on Z_8505 and on Z_467775, lie outside the condition of Lemma P⁺ (O5): N′(X_6 ∪ D) and N′(X_6 ∪ D′) are empty for them (the multiset of (4) has 2 and 2 signings there). So for them, given what (O1) is given, the column III is at its bound 71136, and the whole gap from below, 498202 − 493112 = 5090, lies in the rest of II and in N′(B)."),
]
R['part2.md'] = [
 ("and 720, 400, 760, 824, 824 in its proof; only 744 is not there.",
  "and 720, 400, 760, 824, 824 in its proof; 744 stands in the proof of its Remark E1 (corrected after the second looks; as revised this read \"only 744 is not there\", from referee r1464a's first report)."),
]
R['p3_a.md'] = [
 ("four forms of my program, kept as `t_pairs24.first-form.py`, `t_pairs24.second-form.py`, `t_pairs24.third-form.py`, `t_pairs24.py`).",
  "five forms of my program: four as returned, kept as `t_pairs24.first-form.py`, `t_pairs24.second-form.py`, `t_pairs24.third-form.py`, `t_pairs24.fourth-form.py`, and the fifth, made after the reports ((7)), which the file `t_pairs24.py` is now)."),
 ("the named pairs of (2), and the pair tests inside every run of `test_row24.py`) has the frame",
  "the named pairs of (2), and the pair tests inside the runs of `test_row24.py` as returned) has the frame"),
 ("in the pair tests inside the runs of `test_row24.py`.**",
  "in the pair tests inside the runs of `test_row24.py` as returned (the runs of its third form, (7), have the fifth form of the pair test inside).**"),
 ("its changes 2 and 7, with its wording", "its changes 2 and 8, with its wording"),
 ("The kinds (b1) and (b2) occur only in the random runs of (4) and in the referee's multisets of (7).",
  "The kinds (b1) and (b2) occur only in the random runs (`random-41` of (4), `random-43` of (7)). (Corrected after referee r1464b's second report, its change 1, in its words: as revised this sentence named also the referee's multisets of (7), which have no signing of these kinds.) Referee r1464a's program asserts, where mine does not, Fact K (iii) as such, the three types of Lemma F pair by pair, and W18's Lemma 2 (b) for the same e (its reports)."),
 ("`deep` (mine, for the case that carries the lemma: X of 3-split (10,2,2),", "`deep` (mine, for the case that the third map names: X of 3-split (10,2,2),"),
 ("then a climb; every assertion of the fourth form on each pair).",
  "then a climb; every assertion of `t_pairs24.py` as it stood at the run on each pair: the fourth form in `deep644-34`, the fifth in `deep644-36`)."),
 ("(`t_pairs24.py 0 0 named`, fourth form; output `t_pairs24-named-4.out`;", "(`t_pairs24.py 0 0 named`, run under the fourth form of that file, which is the fifth now; output `t_pairs24-named-4.out`;"),
 ("(`named2.py`, fourth form; output `named2.out`;", "(`named2.py`, run under the fourth form; output `named2.out`;"),
 ("near that pair; one run of the fourth form, in the table above) has @@DEEP644MAX@@ as its largest |𝒫|.",
  "near that pair; two runs, `deep644-34` of the fourth form and `deep644-36` of the fifth, in the table above) has @@DEEP644MAX@@ as its largest |𝒫| in each."),
]
R['p3_b.md'] = [
 ("and all assertions of (1) for (X, Y), fourth form;", "and all assertions of (1) for (X, Y) (the fourth form in the runs as returned, the fifth in the runs of (7));"),
 ("Probed from below only: 11872, 11844, 11840, 11784 (Lemma P), 9576 and 11754 (Lemma S), 498442 (the theorem);",
  "Probed from below only: 11844 and 11784 (Lemma P) and 498442 (the theorem); 11872 and 11840 cannot be met (Lemma P⁺ (O1), (O3)), nor 9576 and 11754 given T18's Remark N18′ (Remark S⁺ (i)) (brought up to date after the second looks);"),
]
R['p3_c.md'] = [
 ("one process at a time, the longest run 200 seconds;",
  "one process at a time, the longest run 200 seconds; two outputs, `t_pairs24-named-5.out` and `named2-5.out`, were made by single runs outside the chains, before `chain5.sh` was written (both are complete and younger than `t_pairs24.py`: said after referee r1464b's second report, its change 6);"),
 ("**ASSERTED for every pair (X, Y):** |𝒫| − ρ ≤ ω·|Z_II(X)|, and ρ at most the frame's part of III;",
  "**ASSERTED, the two inequalities for ρ and (O1) to (O4) for every pair of case (C2b), which is the statement's own scope, and (O5) and (O6) for every pair (X, Y)** (worded after referee r1464b's second report, its change 4; as revised: \"ASSERTED for every pair (X, Y)\"): |𝒫| − ρ ≤ ω·|Z_II(X)|, and ρ at most the frame's part of III;"),
 ("the same pieces as before, no failure.",
  "the same pieces as before, no failure. (The pair test inside every run of the third form is the fifth form of `t_pairs24.py`: so the assertions of Lemma P⁺ were held on the classes X, Y of these multisets too.)"),
 ("where N′(Y ∪ Z) = ∅: 8160 = 8704 − 544)", "where N′(Y ∪ Z) = ∅: 8160 = 8704 − 544; and, as referee r1464a notes, on referee r1464b's multiset on Z_105 too: 8352 = 8864 − 512)"),
]
R['part4.md'] = [
 ("- **Lemma P: the list for fourteen elements and 11896** (rewritten after referee r1464a's report, its R1; as returned",
  "- **Lemma P: the list for fourteen elements and 11896** (rewritten after referee r1464a's first report, its R1, and corrected for the number 744 after the second looks; as returned"),
 ("**Mine in this case are the number 744 (v_Y = v_6), W18's 428 in the first term, and the sum 11872**; the exact 11856",
  "**Mine in this case are W18's 420 + 8 = 428 in the first term and the sum 11872; the number 744 (v_Y = v_6) stands in R1064 as well, in the proof of its Remark E1** (its statement 12, its first referee's, read as new by its second referee: \"Holds.\"; that proof has \"" + q744 + "\", quoted by program with the line breaks taken out. The words \"Mine is the number 744\", which this bullet had at the second looks, came from referee r1464a's first report and were that referee's error, found by itself and by referee r1464b, each alone); the exact 11856"),
 ("11872, 11840, 11784, 11656, and 744, 220, 2656, 2342, 9576, 9024, 11754, 498442, 500290, 484954: this text's. 828, 824 and the list of T_10: R1064's Lemma A.",
  "11872, 11840, 11784, 11656, and 220, 2656, 2342, 9576, 9024, 11754, 498442, 500290, 484954: this text's (the 428 in the first term of (10,2,2) is W18's 420 + 8, formed here). 828, 824 and the list of T_10: R1064's Lemma A; 744: the proof of R1064's Remark E1 (corrected after the second looks)."),
 ("71136 under the condition of (O5) and 498202: referee r1464a's.", "71136 under the condition of (O5), given what (O1) is given, and 498202: referee r1464a's."),
]
R['part6.md'] = [
 ("the largest count met in this case is far below.",
  "the largest count known in this case is referee r1464a's 11576, 268 below (its count, not recounted by me; by its second report the frame with the actual numbers reaches 11844 on that pair); the largest that my runs met is in the tables of part 3."),
 ("11844, 11840, 11784 and 9576, 11754 are not met by any count; 11872 cannot be met (Lemma P⁺ (O1)).",
  "11844 and 11784 are not met by any count; 11872 and 11840 cannot be met (Lemma P⁺ (O1), (O3)), nor 9576 and 11754 given T18's Remark N18′ (Remark S⁺ (i))."),
 ("asserted by my programs, and read by nobody else.",
  "and asserted by my programs but for what part 3 (7) lists under \"Not asserted\". Read since, at the second looks, each as new by the referee who had not drawn it (Lemma P⁺ and the last sentence of statement 1 by referee r1464b, with R1064's proofs of Lemma A and of Lemma A⁺ read at their source; Remark S⁺, statement 5 (2), the rows and Remark L (4) by referee r1464a); neither found a failure; the reading of each by its own drawer is not an independent one. What I changed after those looks (part 8, second list) is read by nobody."),
]
R['part7.md'] = [
 ("- **Without the witness** (R1264's set of pairs, \"not both bad at e\", and every signing of O(X_10) with 20 partners) the case (10,2,2) reads 20·436 + 4·864 = 12176, three above what the row bears with the Rules' S′.",
  "- **My first counts of the case (10,2,2).** My first count, with every signing of O(X_10) at 20 partners, read 12176 (20·436 + 4·864, three above what the row bears with the Rules' S′); R1064's Lemma A, which I had not looked up, has 828 for that set, so that the model's set of pairs, with no witness, gives 20·436 + 4·828 = 12032. (Reworded after referee r1464a's second report, its change 5, with its words; as revised this bullet began \"Without the witness … the case (10,2,2) reads 20·436 + 4·864 = 12176\", which part 5 contradicts.)"),
]
R['part8.md'] = [
 ("## 8. Changes after the two referees' reports (read by nobody as made)",
  "## 8. Changes after the two referees' reports, and the last replacements after their second looks"),
 ("**No number of a numbered statement as returned has changed.** The statements and clauses added are the referees',",
  "(Second looks: what this first list tells has been read by the two referees, each of the text as it stood then, `result.as-at-second-look.md`: part 0; the heading above said \"read by nobody as made\" then.) **No number of a numbered statement as returned has changed.** The statements and clauses added are the referees',"),
 ("71136 for |III°| and 498202 for the row under the condition of Lemma P⁺ (O5);", "71136 for |III°| and 498202 for the row under the condition of Lemma P⁺ (O5), given what its (O1) is given;"),
 ("The runs after the reports were launched as two chains of runs one after another (`chain5.sh`, `chain6.sh`), one process at a time.",
  "The runs after the reports were launched as two chains of runs one after another (`chain5.sh`, `chain6.sh`), one process at a time; two outputs, `t_pairs24-named-5.out` and `named2-5.out`, were made by single runs before the first chain was written."),
 ("No second reader has seen anything of what is added here.",
  "(At the first revision this paragraph ended \"No second reader has seen anything of what is added here\"; both referees have read it since: part 0.)"),
]
OUT = {}; BADS = []
for name in sorted(R):
    s = open(name).read()
    for old, new in R[name]:
        if s.count(old) != 1: BADS.append((name, s.count(old), old[:90]))
        s = s.replace(old, new)
    OUT[name] = s
    print(name, len(R[name]), 'replacements')
assert not BADS, BADS
for name, s in OUT.items(): open(name, 'w').write(s)
open('part7.md', 'a').write("- **Not taken as a clause** (named here after the second looks). Referee r1464a's other form of the closing clause, which needs nothing beyond Lemma P: \"… unless X has 3-split (6,4,4) and both unions have a signing in N′, or X has 3-split (10,2,2) with v_Y ≤ j_10 and N′(X_10) ≠ ∅\" (the second exception from R1064's 808 + 10·|N′(X)| in sub-case (a)). By its second report this form is its own and unread; it is not a statement of this text.\n")
open('part8.md', 'a').write('\n' + open('part8b.md').read().strip('\n') + '\n')
print('written')
