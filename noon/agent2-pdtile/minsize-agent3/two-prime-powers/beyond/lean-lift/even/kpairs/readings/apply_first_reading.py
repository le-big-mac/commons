"""Round K, after the reader's first report (report-reader.md: 13 required findings, 8 offered) and after the SECOND
look of the combination's referee (which came while the reader read): the replacements in the section's draft.
The numbers in the comments are the reader's findings; (a), (b), (c) are the three places that I had named to the
reader myself.  Run once in round-K/; then apply_first_reading_pieces.py and build_K.py."""
p='section-29.draft.md'; t=open(p).read()
R=[
# 18 (offered) and 13 (b): the opening paragraph
("the part 0.014612 is a sum of section 21's weights over all patterns of divisors prime to 3 (by role E1's program): a union bound",
 "the part 0.014612 is a sum of the weights of section 21's first text over the listed patterns of divisors prime to 3 (by role E1's program; the rest is in a tail): a union bound"),
# 13 (b)
("K′ < 1.009809 (section 21: 1.014671).", "K′ < 1.009809 (section 21's first text: 1.014671)."),
("(Lemma E7; section 21: 1/1024)", "(Lemma E7; section 21's first text: 1/1024)"),
("For section 21's s = 0.014671 this gives", "For the s = 0.014671 of section 21's first text this gives"),
("is 1/2048 where section 21's weight is 1/256", "is 1/2048 where the weight of section 21's first text is 1/256"),
("Theorem 1 puts these into section 21's sum over patterns,", "Theorem 1 puts these into the sum over patterns of section 21's first text,"),
# 13 (a)
("u_3(D) < T3S = 0.003710354 for layers of at most eight elements and u_3(D) < T3A = 0.007235210 for all even layers.",
 "u_3(D) < T3S < 0.003710354 for layers of at most eight elements and u_3(D) < T3A < 0.007235210 for all even layers."),
# 7 (i)
("(role P2's Statement 3 (b), which is Theorem A of section 21's second text for these three primes).",
 "(role P2's Statement 3 (b), which is Theorem A of section 21's second text for these three primes; given that theorem, and role P2 did not read the proof of the Proposition P under it)."),
# 2
("What holds the bound now, by my reading of role P3's three conditions and by the two programs' tables, for the fixed s = 0.009271 (a smaller s would lower every row): the binding condition is",
 "What holds the bound now (role P3's text says it of its own three smaller values of s, under its statement 7: \"for the three smaller s the row (2, 2) through that floor, then (6, 10); and s itself in every row\"; the numbers here, for the fixed s = 0.009271, are from the two programs' tables and my arithmetic on role P3's three conditions; a smaller s would lower every row): the binding condition is"),
# 19 (offered): "Given"
("(for p = 5 seventy rows and one-variable facts, by its line).",
 "(for p = 5 seventy rows and one-variable facts, for p ≥ 7 a further one-variable fact, by its line)."),
("whose proofs role P1 did not read, with role E1's copy of the list of patterns and weights.",
 "whose proofs role P1 did not read, with the 0.014671 of that text's Theorem 2 (0) as a bound for the sum of its weights with the allowance, and with role E1's copy of the list of patterns and weights."),
("the bounds for one cell in the proof of its Lemma C and (5.1); for Lemma E7",
 "the bounds for one cell in the proof of its Lemma C, (5.1), and c*_n ≤ 1/4 (c*_n the largest probability that n signs have a given sum other than 0); for Lemma E7"),
("with what those take from the first text) and Proposition 5 (given the stripping lemma); and what Theorem W is given (section 28).",
 "with what those take from the first text; for the layers of six and two, role W2's Proposition 1) and Proposition 5 (given the stripping lemma); what Theorem W is given (section 28); and the numbers by its program `table_s.py`."),
# 1, and 19 (offered)
("it does not depend on s, and Theorem 2 (0) of section 21's first text is used inside it. The one quoted number",
 "it does not depend on s, and Theorem 2 (0) of section 21's first text is used inside it. Of role E2's Corollary 4 this round read the statement and its proof line and nothing under it (role P3: \"only the statement and the proof line of Corollary 4\"; its referee: \"E2's Corollary 4 with its proof line\"; the combination's referee did not check \"E2's Corollary 4 beyond its statement\"). What that number is given is in section 27, with its caution: the binding line of role E2's table uses the paragraph \"β(7) = 7/32\" and refined entries of the table of section 17's first text, of which role E2's referee says \"I did not referee them\"; with that table's own 15/64 for seven elements the line would be 1.181385. In section 28 this number was not what held the bound; here it is. (With 0.181385 in the place of 0.176773 the same three conditions would give K_even < 1.183328: the reader's arithmetic and mine, and no program of the round has it.) The one quoted number"),
("inside the constant U of every row and as role W1's bound y*.",
 "inside the constant U of every row and as role W1's bound y*. Without role P1's theorem the texts of roles P2 and P3 give 1.182713, and with it for the prime 5 alone 1.182185; and the first text is still under everything: its patterns and weights are in the constants T3S and T3A and in the sums of roles P1 and P2."),
# 13 (c), 21 (offered), 13 (d), 20 (offered): the bullet on role P1
("(a recursion through the first layer of p, with two inequalities for the two parities of the classes) and puts in the place of that text's quoted bound a new one for \"the tree of p\" (its Lemma X):",
 "(a recursion through the first layer of p, with two inequalities, one for the values of each parity, and a split of the cases by the parities of the classes) and puts in the place of that text's quoted bound one proved there for \"the tree of p\" (its Lemma X):"),
("with the powers of each prime ≥ 5 counted whole", "with the powers of each prime from 5 to 31 counted whole"),
("and to Theorem 2 and Corollary 5 above. Not covered, in its words:",
 "and to Theorem 2 and Corollary 5 above. By its own Status, Theorem 2 and Lemma Y \"were found and proved last\" and \"have had less rereading than Theorem 1\". Not covered, in its words:"),
# 18 (offered): the bullet on role P2
("and a conjecture, which it calls thin: that K′", "and a conjecture, whose evidence it calls thin: that K′"),
# 6 (iii): the bullet on role P3
("Theorem 6 is the induction on the exponent of 3 with the two quantities K_same − 1 and K_3. A lead of its referee,",
 "Theorem 6 is the induction on the exponent of 3 with the two quantities K_same − 1 and K_3. By its own Status, Proposition 5 and Theorem 6 \"were found in the second half of the sitting and are the least reread\"; its referee's main copy read both proofs, and copies judged the table. A lead of its referee,"),
# 7 (d), with (a): the bullet on the combination
("and runs two programs at the four values of s that role P3's text does not have (the theorems use two of them): role P3's program, which is my program of the night before, copied and changed by role P3, and a program of role P3's referee, by its report written from the texts' formulas, with the four constants taken from role P3's output. The two agree in every line of its table.",
 "and runs two programs: role P3's program, which is my program of the night before, copied and changed by role P3, at the four values of s of its table that role P3's text does not have (the theorems use two of them), and a program of role P3's referee, whose table is, by its report, \"Written from the texts' formulas\" (the part of it that checks the three conditions is named in neither of its reports), at all five, with the four constants taken from role P3's output. The two agree in every line of the table; for the line s = 0.014671 role P3's side is role P3's own run."),
# 9: "Whose it is"
("By the texts' own accounts (each \"as far as I looked\"):",
 "By the texts' own accounts, each with a limit of its own (\"as far as these texts go\", \"as far as I found in the texts I opened\", \"as far as I looked\"):"),
# 14 (offered)
("The text as returned had claimed more in several of these places (the recursion of Lemma X, Lemma Y, the first inequality of Corollary 5 with its plan, Corollary 3 (i)); its referee found them.",
 "The text as returned had credited less in several of these places (the recursion of Lemma X, Lemma Y, the first inequality of Corollary 5 with its plan, Corollary 3 (i)); its referee found them at its first look and corrected the standing of Lemma Y again at its second."),
# 10: role P2
("Of part (i), the first text has the half for the zero cell (for 3) and the parity line for the other blocks.",
 "Of part (i), the first text has the half for the zero cell (for 3) and the parity line for the other blocks. The additive form that it starts from is in the first and second texts; the need for a joint bound for these patterns was named by section 27's role E1, as role P2's text says."),
# 9 and 10: role P3
("its clauses \"not already a value of D̄\" are in my brief and, for a layer in one class, in role E1's Proposition C (iii).",
 "its clauses that a value be not already a value of D̄ (the text's \"∉ A\") are in my brief for the value at 3 and, for the inner values of a layer in one class, in role E1's Proposition C (iii). Proposition 4 divisor by divisor is role E1's Lemma 3 (i); role P3's is the number of values of a decoration on a modulus prime to 3 in the place of that lemma's sum of weights."),
# 3
("For a special first layer of two pairs, role E3's Proposition R of section 27 already has the mechanism of Proposition 5 (its case (i)) and the first case of Proposition 4 (its case (iii)), exactly; found by the referee, the text as returned having said that it had not read that proposition.",
 "For a special first layer of two pairs, role E3's Proposition R of section 27 already has the mechanism of Proposition 5 (its case (i), exact for its own layer) and the first bullet of Proposition 4 (i) (its case (iii)). The text as returned had said that for its layer that proposition \"does not count twice what Proposition 5 stops counting twice\", and \"I read neither its statement in full nor its proof and cannot say how much of Propositions 4 and 5 is there for its layer\"; which case matches which is the referee's reading, of the statement and its four cases, \"not their proofs\"."),
# 20 (offered)
("Remark 6a is the referee's.",
 "Remark 6a is the referee's lead; the author checked the number with a program of its own, and the referee at its second look with its own tables."),
# 21 (offered), 5, 20 (offered): role P1's referee
("(`report-referee-p1.md`, `-2.md`, and a short file of its corrections to its own first report)",
 "(`report-referee-p1.md`, `-2.md`, and a short file, noted by me, with two sentences of its first report as it corrected them at its second look)"),
("It read Lemma X, Theorem 1, Lemma Y and Theorem 2 line by line with programs of its own; tested Lemma X",
 "Its main copy read Lemma X, Theorem 1, Lemma Y and Theorem 2 line by line with programs of its own; the corollaries were its two copies' parts (Corollary 3 (ii) and Corollary 4 one copy's; Corollaries 2, 3 (i) and 5 and the credits the other's), and apart from four of their findings that it checked at their sources it carries those parts \"on their reports\"; it tested Lemma X"),
("\"The author's programs: none read or run by me\".",
 "\"The author's programs: none read or run by me\"; not read, among the texts under it: the proofs \"of `quarter/one` and `quarter/three`, of the first text's lemmas, of E1's Lemma 3, of E2, and of W1, W2, W3\"."),
# 18 (offered), 4, 20 (offered): role P2's referee
("(1,961 patterns without 3; no number differs)", "(1,961 patterns without 3 with N ≤ 33; no number differs)"),
("nothing exceeded a bound, and the nearest case stands at 1/8 of the bound (the author's tests: 1/16).",
 "nothing exceeded a bound; the nearest case stands at 1/8 of the bound where cells are not constant (the author's tests: 1/16) and at 1/32 where all are constant, and of one cell the author says: \"an error by a constant factor in W_α would not show.\""),
("\"The author's programs: none read or run\"; the conjecture \"Not assessed\".",
 "\"The author's programs: none read or run\"; \"Proofs in the quoted texts: only statements were used.\"; the conjecture \"Not assessed\"."),
# 9: role P3's referee
("so that a hypothesis under which the text had computed \"what would follow\" is false as a universal statement;",
 "so that the hypothesis that stood in a statement which the text marks \"computed, NOT claimed\" is, in the referee's words, \"false as a universal statement\";"),
("decorations at which the clauses \"not already a value of D̄\" do hold back a value;",
 "decorations at which the clauses \"∉ A\" (not already a value of D̄) do hold back a value;"),
# 6 (ii) and 6 (i)
("Theorem 6's statement and its number 1.188039 are as I passed them.\" Its limits, in its words: \"No decoration has a class of more than 10 elements or a prime above 13\";",
 "Theorem 6's statement and its number 1.188039 are as I passed them.\" Seven replacements of sentences. One restores a clause that the author had dropped from Theorem 6's \"Given\" beyond what was required (that the 0.014671 is also the one of role W1's Lemma B). One corrects a sentence of the referee's own first report that the author had copied (only the allowance stands twice in the constant of every row, not the rounded 0.014671), and one a sentence of the author's that leaned on a loose sentence of that report. The other four correct the author's sentences: Remark 6a; how the work was split among the copies (\"Theorem 2 (d) and the table half of Theorems 3 and 6 were judged by copies\"); one item of its list of doubts; a sentence that was out of date. Its limits, in its words: \"No decoration has a class of more than 10 elements or a prime above 13\";"),
("so for the binding rows the tests confirm steps, not constants.\"",
 "so for the binding rows the tests confirm steps, not constants.\"; of the author's programs, \"I did not read them. F2 opened `table_s.py` after its own numbers; F1 compared fractions with `parts.out`\"; of the texts under role P3's, \"None was refereed again.\""),
# 7 (e)
("the combination's referee read of each what the combination uses.",
 "the combination's referee did not referee them again: by its report it read of role P1's text \"the statements, the first lines of the proof of Theorem 1 and Corollary 2's proof\", of role P2's \"§1, §2.4 to §2.7 and `sums_joint.py`\", of role P3's \"§1 and the proofs of Lemma 1, Theorems 2, 3 and 6 and Propositions 4 and 5, once\"; of the reports of the referees of roles P1 and P2 \"the verdict tables and the items used, by search\", and of role P3's referee's two reports \"nothing myself; the copy quoted three lines\"."),
# 21 (offered), (b), 7 (f), (c): the combination's referee
("It went through the joints (role P1's theorem against", "It went through the joints (among them role P1's theorem against"),
("and recomputed the five lines of the combination's table in exact fractions, with a program written before it opened role P3's or role P3's referee's: \"Numbers that differ: none.\" Of that program the table's ingredients (the bounds of last night's three texts and the four constants) were taken from last night's programs and from role P3's output, not written anew; the cross-check on them is a comparison, row by row, with the table that role P3's referee typed for itself (7,381 rows at each of two values of s, no entry differing).",
 "and worked out four rows of the table by hand at the last value of s; a copy of it recomputed the five lines of the combination's table in exact fractions, with a program written before role P3's or role P3's referee's was opened (\"Numbers that differ: none.\"), which the referee carries on that copy's report. The sum behind role P2's bound before rounding it had by a rerun of role P2's own programs with more digits, \"not an independent computation\". Of the copy's program the table's ingredients (the bounds of last night's three texts and the four constants) were taken from last night's programs and from role P3's output, not written anew; the cross-check on the bounds of last night's texts is a comparison, row by row, with the table that role P3's referee typed for itself (7,381 rows at each of two values of s, \"no entry of t_1, ζ, g or Φ\" differing); on the four constants, that the sum of three of them \"equals E1's U_1* exactly\" and that one is the number which role P2's referee recomputed, and for the fourth, the one behind T3A, on which the bound without role P2's text turns, at the first look only that its sum lies below role W2's rounded number, and at the second look that the sum agrees with role W2's own printed sum to fifteen places (a printed floating-point number, not a fraction)."),
# 13 (g)
("`score-kpairs.md`, `score-referees-kpairs.md`).", "`score-kpairs.md`, `score-referees-kpairs.md`, `score-referee-combination.md`)."),
# 2 and 13 (b): "What is not done"
("The row (2, 2) would come down with a better bound outside shape (1b) (section 27's uses section 21's 1.014671 for the decorations without a live level of 3, by role P3's line, and has not been made again with the new bound), or with s/4 in place of the constant T3S, a sum of weights again, if crossed layers could be bounded (role P3's statement 7 (a)); either alone would bring the bound down to the row (6, 10) and no further (0.182013 in both cases: the first by my arithmetic from the three conditions, the second by my run of the referee's program).",
 "The row (2, 2) would come down in two ways, both named by role P3 (its statement 7 (a), and \"The floor 0.176773 under κ_3\" in its list of what is not done): with a better bound for K_3 outside shape (1b) (role P3: \"E2's bounds by type would have to be redone with the part prime to 3 taken out\"; section 27's bound uses the 1.014671 of section 21's first text for the decorations without a live level of 3, by role P3's line, and has not been made again with the new bound), or with s/4 in place of the constant T3S, a sum of weights again, if crossed layers could be bounded; either alone would bring the bound down to the row (6, 10) and no further (0.182013 in both cases: the first by my arithmetic from the three conditions at this s, the second by my run of the referee's program)."),
# 11
("Lemma J is not tested with four or more cells or primes above 11.",
 "Lemma J is not tested with four or more cells, with an exponent of 3 or more, or with primes above 11."),
]
for a,b in R:
    assert t.count(a)==1, (t.count(a), a[:80])
    t=t.replace(a,b)
open(p,'w').write(t); print(len(R),'replacements in the section; words', len(t.split()))
