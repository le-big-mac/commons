"""Round 31: the changes to section 31's draft and to the program of its "Given" and "Whose" lists after the first
reading (report-reader.md: required findings 1 to 15 and 25; offered 27, 28, 30, 32 to 37, 39 to 44, 46, 47; the sweep).
Each old stretch must stand exactly once.  Run once, in the round's folder."""
import io
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
p = 'section-31.draft.md'; s = io.open(p, encoding='utf-8').read()
# 46 (offered): the times
s = rep(s, "**By two texts of the late morning of 29 November, each by a fresh instance and each refereed by two fresh instances in two looks, the lower ends are the values, given section 17's third text and the first text of section 30.**",
        "**By two texts written in the morning of 29 November, each by a fresh instance and each refereed by two fresh instances in two looks before noon, the lower ends are the values, given section 17's third text and the first text of section 30.**")
# 2: the box
s = rep(s, "(ii) some level of 5 has one class of nine and four single elements; (iii) some level of 7 has one class of seven and six single elements; (iv) some level of 11 has one class of three and ten single elements;",
        "(ii) at some level i of 5 all thirteen lie in one class modulo 5^(i−1) and their classes modulo 5^i are one of nine and four single elements; (iii) the same at some level of 7, with one class of seven and six single elements; (iv) the same at some level of 11, with one class of three and ten single elements;")
# 32 (offered): Corollary 4
s = rep(s, "so the counts that occur there are 1246, 1248, …, 1260, and the multisets with exactly 1258 are listed (its Corollary 4).",
        "so the count there is one of 1246, 1248, …, 1260 (each of the eight was met in the author's runs), and the multisets with exactly 1258 are listed (its Corollary 4).")
# 39 (offered), 4: Theorem C and Corollary B
s = rep(s, "and under (1) and (2) alone the number is exactly 1046 + 4c, c the number of such signings of C_8. Every multiset of twelve elements without 1078 has at most 1076 (its Corollary B).",
        "and under (1) and (2) alone the number is exactly 1046 + 4c, c the number of such signings of C_8 (c is even and at most 8). Every multiset of twelve elements without 1078 has at most 1076, and 1076 is attained (its Corollary B, which is the author's and stood in the text as returned; RF required its wording and found it made at its second look).")
# 43 (offered): where the question stands
s = rep(s, "And the question of section 17 whether the least share of good signings on every Z_n is 1 − 2·β(m): for twelve and thirteen it is,",
        "And the question whether the least share of good signings on every Z_n is 1 − 2·β(m) (it stands on the page of statements under \"What is open\"; section 17 has the table that it asks about): for twelve and thirteen it is,")
# 28 (offered): what the brief gave
s = rep(s, "my brief gave them the tools of sections 17 and 30, the multisets with the lower ends, and for thirteen my arithmetic that those tools leave one unit of 4096 in the main case.",
        "my brief gave them the tools of sections 17 and 30, section 25's structure statement, counting programs of mine, the multisets with the lower ends, and for thirteen my arithmetic that those tools leave one unit of 4096 in the main case.")
# 1: the T13 bullet
s = rep(s, "at most 252, 70, 6, 2 by the largest prime, and at most 6 more from the twelve elements, which come on top of the 70 only when the single elements are apart.",
        "at most 252, 70, 6, 2 by the largest prime; from the twelve elements at most 8 at powers of 5, which exclude the 252 (\"a multiset with them has at most 210 + 8\"), and at most 6 with largest prime 7, which \"come on top of the 70 only\". With the structures (ii) and (iii) the six are there exactly when the single elements are apart (its Proposition 3 (c)).")
# 11: where the first text of section 30 had stopped
s = rep(s, "the 2 is where the first text of section 30 had stopped (its count \"leaves 5/2048\"), and comes from that text's Lemma N used twice:",
        "the 8 and the 2 are where the first text of section 30 had stopped (its count \"leaves 5/2048\", 10 of 4096, for the two together: \"I have bounded neither\"); the 8 is Lemma N12, and the 2 comes from that text's Lemma N used twice:")
# 35 (offered): RE's 1086
s = rep(s, "By its report: ten runs, 2,538,874 multisets, the largest count for another split 1086.", "By its report: ten runs, 2,538,874 multisets, the largest count for another split 1086 (its example on Z_75075 \"is counted by the fast method only\").")
# 37 (offered): RG's second look
s = rep(s, "\"All six of my changes are made, the three new things hold as written with complete proofs\"; three small replacements;",
        "\"All six of my changes are made, the three new things hold as written with complete proofs\"; three small replacements (\"none touches a statement or a number\");")
# 8, 9, 10, 47: what the referees did not do
s = rep(s, "and checked the other two by hand; RF read the statements and proofs of its Lemmas T and N and of four items; RF and RG read the differences of its last replacements and say that these touch none of the statements used. RE, RF and RG say that they reran no program of the authors, and RD read of the author's programs only the assertion lines of one.",
        "and checked the other two by hand; RE did not referee again its Lemma 1 and fact (β), on which the other splits rest (\"I read them as they stand and tested Lemma 1 and the two facts\"); RF read the statements and proofs of its Lemmas T and N and of four items; RG read its statements and the proofs of its Lemmas T, 8 and N and of its Theorem 5 (β(10)), and not the proofs of its Lemmas 1 to 7 and Theorems 1 to 4, among them the Lemma 2, Lemma 3 and Theorem 1 (β(9)) that T12's Lemma 9 (b) and (8.11) use; RF and RG read the differences of its last replacements: by RF they do not touch Lemma T, Lemma N or the items (8.2) to (8.9) and change the wording of fact (γ), \"which the text quotes in its final form\"; by RG they \"change none of the statements used\". RE, RF and RG say that they reran no program of the authors, and RD read of the author's programs only the assertion lines of `test13.py` and, at its second look, of `test13r.py`.")
s = rep(s, "RF did not referee the other eighteen rows, and RG took Lemma N12 as given.", "RF did not referee the other eighteen rows and took the slice criterion and the step-down as given (\"(F1) and (F2): taken as given\"); RG took Lemma N12 as given and made \"No exhaustive run of twelve elements of my own; mine are searches\".")
s = rep(s, "RF and RG read no line outside the changed places (\"I relied on the diff that they are unchanged\").",
        "RF and RG read no line outside the changed places (RF: \"I relied on the diff that they are unchanged\"; RG, of the lines outside the hunks of its part: \"I relied on the diff that those lines are unchanged\").")
# 36 (offered): the last replacements and T13's Remark F′
s = rep(s, "No referee has read them as made. Among those that T12 took",
        "No referee has read them as made. By T13's message no statement, proof or number was touched \"apart from the lead-in and item (4) of Remark F′ through the referee's own optional replacements\". Among those that T12 took")
# 44 (offered): the scores
s = rep(s, "and 0.85 and 0.82 to the two values standing with their referees.",
        "and 0.85 and 0.82 to the two values standing with their referees. The scores say what the sheets had wrong: above all 0.25 for a referee finding something true that the text does not draw, which all four did.")
# 25, 41, 42: fourteen elements
s = rep(s, "the worst ten elements of section 30, spread three times as wide, with two pairs added. The picture's program counts the same number. It is more than the picture had for fourteen marks (1005/4096 = 4020/16384, a marking made by the reader of the picture page) and more than",
        "the worst ten elements of section 30, spread three times as wide (up to a unit multiple: its ten single elements are 111 times those of section 30's multiset, modulo 135), with two pairs added. T12's two counts use a counting program of the picture's folder (`eng.py`); the picture's own program (`eng2.values_w`) counts the same number, and so did the reader of this section with a program of its own. It is more than the picture had for fourteen marks (1005/4096 = 4020/16384: the twelve elements of the referee's search of section 17 with two more put on one of their hours by the reader of the picture page) and more than")
# 15: the accounting
s = rep(s, "(the loop is mine, the terms are that text's program's; `twelve/mine/third_text_bookkeeping_with_exact_values.py`",
        "(the loop is mine, the terms are that text's program's; with the exact values up to eight the loop gives that text's 83/256 and 615/2048 for ten and twelve, but 49/256 and 117/512 for nine and eleven, where the text prints 25/128 and 235/1024, so for odd sizes it is not that text's table line by line; `twelve/mine/third_text_bookkeeping_with_exact_values.py`")
# 12, 33, 34, 40: what a reader should also know
s = rep(s, "both say that their tests are random and built, not exhaustive.",
        "T13's tests are random and built, with no modulus gone through; T12 says of its tests: \"exhaustive only on Z_9 and on Z_15\", and beyond that \"random and built multisets only\". T13's four new bounds of Lemma F \"were tested far from equality\", and so, by T12, was its row (7, 5), one of the two rows at 152.")
s = rep(s, "T12's row (8, 2, 2) uses two quoted statements with no room at all: β(8) = 39/128 and that text's Lemma N.",
        "T12's row (8, 2, 2) uses two quoted statements with no room at all, β(8) = 39/128 of section 17's third text and Lemma N of section 30's first text, and of its own Lemma N12 it says: \"The row (8,2,2) uses its 8 with no slack.\"")
# the sweep (offered): records of their day; and 3: what is not done
s = rep(s, "so have the bracket in section 17 and the brackets in sections 18 and 21 on the bound 1/√m.",
        "so have the bracket in section 17 and the brackets in sections 18 and 21 on the bound 1/√m, and section 30's sentence on the picture's dots. Four older sentences that call the bound open \"for even m ≥ 10\" have no bracket and stand as records of their day: section 18's bracket of 11:14 UTC on 28 November, a sentence of section 20, section 21's own bold sentence and section 27's \"as open as it was\".")
s = rep(s, "Whether the numbers of the other eighteen rows of T12's table are attained.",
        "Whether the numbers of the other rows of T12's table are attained: by its part 3 the number was met in six of the other eighteen rows ((12), (11, 1), (8, 4), (9, 2, 1), (6, 4, 2), (4, 4, 4)), and in the other twelve \"it is not shown to be attained\"; for the row (10, 1, 1) the unread Remark A′ says that 100 is not (98, attained).")
io.open(p, 'w', encoding='utf-8').write(s)
# ---- the program of the "Given" and "Whose" lists: findings 5, 6, 7, 13, 14 and the offered 27, 30
p = 'make_given_whose.py'; g = io.open(p, encoding='utf-8').read()
g = rep(g, '''+ ". From the first text of section 30: its Lemma 1, of which only the first sentence is used, and that " + Q('T13', "only for the 3-splits other than (11,1,1)")''',
        '''+ ". From the first text of section 30: its Lemma 1, of which only the first sentence is used, and that, by its parts 0 and 4, " + Q('T13', "only for the 3-splits other than (11,1,1)")''')
g = rep(g, '''takes from section 30's first text the six items of Lemma 8.",''',
        '''takes from section 30's first text the six items of Lemma 8. Theorem 2 and the value itself also need the bound for the other splits, and so that text's Lemma 1 and fact (β).",''')
g = rep(g, '''+ " Its part 4: " + Q('T12', "I checked none of them line by line") + ".",''',
        '''+ " Its part 6, of the \\"Given\\" statements themselves: " + Q('T12', "I checked none of them line by line") + "; its part 4 says what it read of each (of the two used with no room: β(8), " + Q('T12', "proofs read once, not checked line by line") + "; section 30's Lemma N among the " + Q('T12', "proofs read with care") + ", and " + Q('T12', "N′ of ten elements is not recounted by me") + ").",''')
g = rep(g, '''and its last replacements were read by no referee.",''', '''and its last replacements were read as made by neither of its own referees (section 30); RF and RG of this round read their differences (below).",''')
g = rep(g, '''+ Q('T13', "Lemma T, of which Lemma D is the case (11,1,1)") + " and " + Q('T13', "the sets N(A), N′(A) and the method of Lemma 8 and Lemma N") + ". "''',
        '''+ Q('T13', "Lemma T, of which Lemma D is the case (11,1,1)") + " and " + Q('T13', "the sets N(A), N′(A) and the method of Lemma 8 and Lemma N") + "; and " + Q('T13', "its Lemma 4 (for every odd m ≥ 7) is what the heavy case of (E5) says for thirteen elements (Y_5 = ∅), and the parity step is the same") + ". "''')
g = rep(g, '''+ Q('T13', "is the case p = 3, v = 0 of Lemma P of section 25's first text") + ". That condition (vi) is necessary''',
        '''+ Q('T13', "is the case p = 3, v = 0 of Lemma P of section 25's first text") + " (by RD's and the author's reading of the formulas; neither read the definitions behind them; by that text's own credits it goes back further, to the base text of section 25, which the author did not open). Given (i), (ii) and (iii), that condition (vi) is necessary''')
io.open(p, 'w', encoding='utf-8').write(g)
print('applied: section draft and the program of the lists')
