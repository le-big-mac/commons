# The last replacements, after the two second looks: made on the template as at the second looks
# (result.tmpl.as-at-second-look.md); writes result.tmpl.md.  Every old string must stand exactly once in its line.
src = open("result.tmpl.as-at-second-look.md", encoding="utf-8").read().split("\n")


def line(marker):
    idx = [i for i, l in enumerate(src) if l.startswith(marker)]
    assert len(idx) == 1, (marker, len(idx))
    return idx[0]


def sub(marker, old, new, n=1):
    i = line(marker)
    assert src[i].count(old) == n, (marker, old[:70], src[i].count(old))
    src[i] = src[i].replace(old, new)


def setline(marker, new):
    src[line(marker)] = new


def addafter(marker, new):
    i = line(marker)
    src[i] = src[i] + "\n\n" + new


SENT = '''its "Given" and its sentence on Theorem A20 and Corollary B20 as they stand'''

# ---------------- title
sub("# Theorem J22:", "(role J22; revised after two referees' reports; what is changed has been read by nobody)",
    "(role J22; final: revised after two referees' reports and, by last replacements, after their second looks; the two remarks looked up for the table text's own lemmas and for T18, T19, T20, T21 and N22; what is changed after the second looks has been read by nobody)")

# ---------------- first sentence
F = "**This is the role's full statement"
sub(F, '''with one meaning of the first split, of "bad" and of "outside F_0"''',
    '''with one meaning of the first split, of "bad" (the briefs' definition; none of the seven texts words it) and of "outside F_0"''')
sub(F, "and did not break the joining either.", "and did not break the joining either, at their first looks or at their second, short ones.")
sub(F, '''so Theorem J22 is given neither joined value only GIVEN these two remarks (as returned I wrote''',
    '''so Theorem J22 is given neither joined value only GIVEN these two remarks, as far as that was looked up: for the table text's own lemmas and for the texts for eighteen and more elements of which the table takes a number (T18, T19, T20, T21, N22; part 3 says by whom, and that T21 has the joined β(18) in one row, which the lemma that the table takes of it does not name) (as returned I wrote''')
sub(F, "What I changed after the two reports (part 7) has been read by nobody.**",
    "What I changed after the two reports was read at the two second looks as far as part 0 says; what I change now, after those looks (part 7, its second list), has been read by nobody.**")

# ---------------- part 0
R = "**Readings.**"
sub(R, "**What I changed and added after the two reports has been read by nobody**; the differences from the text as returned are in `result.changes-after-referees.diff`.",
    '''What I changed and added then was read at the second looks (next); the differences from the text as returned are in `result.changes-after-referees.diff`. *Second looks*, at the text as revised (`result.as-at-second-look.md`), each referee also reading as new what I had made of the other's findings. Referee j22a: @@P:j22a2_five@@ It says that two clauses of its own first report were wrong at the source and that I was right to refuse them (which reader the head of T20's Remark 18 names; the last sentence of its sum that is now Remark F1), and of my own addition, that this remark's "Given" and its sentence on the corollary are newer than T20's second looks: @@P:j22a2_so@@ (by a comparison of its own). It required five changes and named three sentences that still told the old state. Referee j22b: @@P:j22b2_holds@@ It formed the rows of the three table texts again by a program of its own, held T20's Remark 18 against the two replacements of T20's first referee's second report, says that I corrected it twice, rightly, and required six changes, with three lesser places that still told the old state. Each second look was short: by the coordinator's files the reports came back 16 and 19 minutes after the referees were asked; and each report says at its end what that look did not read. The second reports are `../report-referee-j22a-2.md` and `../report-referee-j22b-2.md`; the second list of part 7 has each change with what I did; the differences from the text as at the second looks are in `result.changes-after-second-looks.diff`. **What I change now, after the second looks, has been read by nobody.**''')

G = "**What it is given.**"
sub(G, "the 35558 as returned does as well); and T20's Remark 18",
    "the 35558 as returned does as well, and takes T18's Lemma P106, added to T18 after its reports: Remark F1); and T20's Remark 18")
sub(G, '''its "Given" and its last sentence as they stand''', SENT)
sub(G, "Taken as printed, Theorem A22 is given both joined values.",
    '''Taken as printed, Theorem A22 is given both joined values. That nothing else behind (1) takes a joined value was looked up for T22's own lemmas and for T18, T19, T20, T21 and N22 (part 3, with who looked): T21 has the joined β(18) too, in one row and in the "Given" of one lemma, and the one lemma that T22 takes of it does not name it.''')
sub(G, "by its title R18b reaches the record's number for the record's structure on a road of its own, which I did not read.",
    '''R18b states the record's number for the record's structure (its title and its Theorem R22 (ii)); by that theorem's "Given" it takes, like R18a, T18's Lemmas L153 (a), P106, P88 and N22's Lemma N22 (b), so it is no second footing for these; what else it is given, and whether its proof is independent of R18a's, nobody here has looked up.''')

sub("**Equality** (part 3).", "and the factors 5, 7 and 11 of the modulus follow without Remark R22″.",
    "and the factors 5, 7 and 11 of the modulus follow without Remark R22″, given Theorem R22 (v) with Lemma H22 (a) and N22's Lemma N22 (e).")

setline("**Times** (by command):", r'''**Times** (by command): the oldest file of this folder is from @@TIME_OLDEST@@; the text as returned was put together at @@TIME_RETURNED@@ (its own line; @@WORDS_RETURNED@@ words); the text as at the second looks at @@TIME_SECOND@@ (its own line; @@WORDS_SECOND@@ words); the coordinator's message after the second looks is from @@TIME_MSG2@@ (its file's time); this text, the final one, was put together at @@TIME_NOW@@; it has @@WORDS@@ words.''')

# ---------------- the head
H = "**Theorem J22.**"
sub(H, "two remarks: T22's Remark B (its statement 14), by which",
    "two remarks: T22's Remark B (its statement 14; it stands in T22 as returned, in the part that T22's first referee read, and its bold sentence was changed after that report), by which")
sub(H, "the 35558 as returned does as well); and T20's Remark 18",
    "the 35558 as returned does as well, and takes T18's Lemma P106, added to T18 after its reports: Remark F1); and T20's Remark 18")
sub(H, '''its "Given" and its last sentence as they stand''', SENT)
sub(H, "So Theorem J22 is given neither joined value only GIVEN T22's Remark B and T20's Remark 18; taken as printed,",
    "So Theorem J22 is given neither joined value only GIVEN T22's Remark B and T20's Remark 18, as far as that was looked up: for T22's own lemmas and for T18, T19, T20, T21 and N22 (part 3; T21 has the joined β(18) in one row, and its Lemma B21, the one statement of it that the table takes, does not name it); taken as printed,")

# ---------------- part 1
W = "**Which form of each statement is taken"
sub(W, "Each quoted item below stands word for word in the copy as at the second looks of its text (check (g)).",
    '''Each of the seven statement blocks, Remark B, Corollary B20 and the "Given" stretches of the two tables stands word for word in the copy as at the second looks of its text (check (g)); T20's Remark 18, the heads of T18's three lemmas and the texts' sentences on who has read what do not (part 4; `assemble.py` asserts that these are all the quotations of part 1 that are not whole there).''')
setline("**(1) The 46 closed rows: T22, Theorem A22", '''**(1) The 46 closed rows: T22, Theorem A22 (its statement 12), with its Remark B (its statement 14); and, behind the two numbers of that remark, T20's Corollary B20, the "Given" of T20's and of T18's tables, T20's Remark 18 and the heads of three lemmas of T18.**''')
addafter("@@Q:t20_rem18@@", '''(The remark is quoted to its end now. Its last sentence is the one on T18's rows (8,8,2) and (10,6,2): that is what its "Given" means by "for the last sentence", and it stood at T20's second looks already, by T20's second-look copy. The sentence on Theorem A20 and Corollary B20 is the one before it; it and the "Given" are what was replaced after those looks.)''')

# ---------------- part 2 (f)
P = "**(f) A count of my own**"
sub(P, "the program found no bracketed list near the number, and they are not counted again.",
    "my program found no bracketed list near the number and did not count them again; referee j22a counted the 834302 of (12,6,4) with a counter of its own (the table of its first report).")
sub(P, "and referee j22b of this text (@@P:j22b_count@@).",
    "and the two referees of this text (j22b: @@P:j22b_count@@; j22a, in the table of its first report, 836930 with a counter of its own).")

# ---------------- part 3
J = "**Where the two joined values enter, and what needs them**"
sub(J, '''and its last sentence and its "Given" as they stand are these two replacements''',
    '''and its sentence on Theorem A20 and Corollary B20 and its "Given" as they stand are these two replacements''')
sub(J, "by my program 16 of the 26 clauses of the quoted remark are not in T20's copy as at the second looks, the sentence on Corollary B20 among them;",
    "by my program @@R18_NEW@@ of the @@R18_ALL@@ clauses of the remark, quoted to its end, are not in T20's copy as at the second looks, the sentence on Corollary B20 among them, and its last sentence, on T18's rows, is there;")

addafter("Whose this is: by T22's part 5", r'''**For which texts "only GIVEN these two remarks" was looked up, and by whom** (referee j22b's change 2 at its second look; its look-up of T21 is marked: *read by nobody*; I looked the four places up again, `look11.py`). The sentence says that nothing else behind statement (1) takes a joined value. It was looked up for: T22's own lemmas (my search of the "Given" lines of its statements 2 to 11, above); T18 (the "Given" of its Theorem A18, block (1); T18 is one of the four texts that the value for eighteen joins); T19 (referee j22a at its first look: six stems, no hit; referee j22b at its second: twelve stems, no value for eighteen; I did not open T19); T20 (its own sentence, quoted above, and referee j22a's search with eleven stems); N22 (my search, asserted); and T21, where nobody had looked before referee j22b's second look. **T21 has the joined β(18) too.** In its list of what it is given:

@@Q:t21_given@@

and in the "Given" of its Lemma S21:

@@Q:t21_s21given@@

T22 takes of T21 one statement (T22's "Given": @@P:t22_t21@@), and the "Given" of that lemma names neither the value nor Lemma S21:

@@Q:t21_b21given@@

Lemma S21 takes Lemma B21, not the other way round; and T21 says of its own row that nothing there rests on the value (62838 + 2·89204 = 241246 with the bound of section 17's first text in its place; formed again). So the sentence stands for these texts: the lemma that the table takes of T21 does not lean on the row with the joined value, by the "Given" lines. It was not looked up below the "Given" lines of the texts named, nor for the texts for fewer than eighteen elements that T22's "Given" names (N1, T12 to T17), which are older than the two values.''')

D = "**Do the row texts take a value or a bound for fewer elements?**"
sub(D, "Three row texts take values of single texts for two to eleven elements, as other texts quote them",
    "Three row texts take values for two to eleven elements, as other texts quote them (the briefs name single texts for these values; as said above, I looked up titles for five to eleven elements only)")
sub(D, "(referee j22a's change 4; as returned I had two texts of twenty, which is the main row only).",
    "(referee j22a's change 4; as returned I had two texts of twenty, which is the main row only; R1444 names a fifth, R1244, for its words and as its road, and takes no statement of it: both referees' look-ups at their second looks, and R1444's own \"Words as in T20, T18 and R1244\").")

sub("- *Remark F3 (referee j22a's).*", "Given also the count of R1444's multiset on Z_8505", "Given the seven statements and the count of R1444's multiset on Z_8505")
sub("- *Remark F3 (referee j22a's).*", "so the record leads every other first split by at least 48 and at most 1014.",
    "so the record leads the best of the other first splits by at least 48 and at most 1014.")
sub("- *Remark F5 (referee j22b's).*", "The factors 5, 7 and 11 of the modulus need no Remark R22″. Case (α) is a full group at a level of 5;",
    "The factors 5, 7 and 11 of the modulus need no Remark R22″, given the seven statements (Theorem R22 (v): only case (α) has 131498), Theorem R22 (i), Lemma H22 (a) and N22's Lemma N22 (e). Case (α) is a full group at a level of 5;")
i = line("- *Remark F6 (referee j22b's).*")
src[i] = src[i] + ''' *The argument (referee j22a's, at its second look; read by nobody; its numbers formed again by `sums22.py`).* On a modulus prime to 5 no multiset has a level of 5, so none is in case (α): in the row (18,2,2) there are then at most 131390 bad signings outside "sum 0". On a modulus divisible by 5 and prime to 7, case (α) has at most 130986 (Remark F5) and the other cases at most 131390. Every other first split has at most 131450 by the seven statements. So the most is 131450, that is 836882. Given: the seven statements, Theorem R22 (i) to (iv), Lemma H22 (a) and N22's Lemma N22 (e). It does not reach a modulus that 35 divides.'''

# ---------------- part 4
sub("| (18,2,2) | R16a's Remark E20′", "by R16a's part 0 read as new by its third referee",
    "read at R16a's second looks by the referee who drew it and, as new, by its third referee (R16a's part 0 and the head of its added statements, quoted under the table)")
sub("| 46 closed rows | T20's Remark 18", '''its "Given" and its last sentence as they stand''', SENT)
sub("| 46 closed rows | the single numbers with little room", "os(7) up to 24 for (8,7,7) |",
    "os(7) up to 24 for (8,7,7); and, by the sentence before it in the same remark, NP(14) up to 56 for (8,7,7) and NP(10) up to 10 for (12,5,5) |")
sub("| (12,6,4) | for S′:", "for S′: T16's Lemma N16 (e) and T18's Lemma N18 in every form;", "for S′: T16's Lemma N16 (e), T18's Lemma N18 and N1's Lemma N in every form;")
sub("**The statements whose failure would open a row**", "for S′ T16's Lemma N16 (e) and T18's Lemma N18 in every form, and then",
    "for S′ T16's Lemma N16 (e), T18's Lemma N18 and N1's Lemma N in every form, and then")
addafter("@@Q:r16a_head@@", "@@Q:r16a_readsince@@")

M = "*A marked sum (referee j22b's reading"
sub(M, "Without Lemma U20 (c), Lemma I22 (a) with Lemma U20 (b) would give", "Without Lemma U20 (c), where A is one full group (6,4,4,4,2), Lemma I22 (a) with Lemma U20 (b) would give")
addafter(M, '''*A marked line (referee j22b's, at its second look; read by nobody; formed again by `sums22.py`).* For the list (8,4,4,4,2) the same sum, with N22's 7682 in the place of 7714, is 87516 + 4·8528 + 2168 + 7682 = 131478, which is at most 131498: by the same reading that list would stay closed without Lemma U20 (c). It is given what the marked sum is given (the referee's reading of Lemma I22 (a) with Lemma U20 (b), and N22's number for the list), and it says nothing of the other lists nor of the cases in which A is not one full group (6,4,4,4,2).''')

setline("*A second proof of the record's case.*", '''*A second text that states the record's case (reworded after the second looks: both referees' change; the "Given" below is referee j22b's look-up, looked up again by me; read by nobody).* R18b's title has "closed, with the exact number 836930, for the full group (6,4,4,4,4)", and its Theorem R22 has in its item (ii):

@@Q:r18b_ii@@

With 0 to spare in the record's case a reader should know that a second text states the same number for the same structure. It is no second footing for what the record's case takes of T18 and of N22: the "Given" of that theorem has @@P:r18b_given_ii@@ and @@P:r18b_given_n22@@. What else its own lemmas are given, and whether its proof is independent of R18a's, nobody here has looked up: referee j22a read its title and the first sentence of its part 0, referee j22b its title, its first paragraph and the "Given" and the items (i) to (iv) of the theorem, and I its title, the first sentence of its part 0 and the "Given" with the items (i) and (ii).''')

sub("**Newer than the second looks**", "**T20's Remark 18 does not**: 16 of its 26 clauses are newer than T20's second looks (part 3).",
    "**T20's Remark 18 does not**: @@R18_NEW@@ of its @@R18_ALL@@ clauses are newer than T20's second looks (part 3).")
sub("Of the eleven that the text as returned had", "the clause of R18a's statement 23 that names R16a's Remark E20′ in the record's case;",
    "the clause of R18a's statement 23 that names R16a's Remark E20′ in the row of the record's case (the table has the remark in the other cases of (ii) and in (iii) too);")
sub("Of the quotations added after the reports the list has eleven more", "T20's Remark 18 with its last sentence (the first referee's replacements: part 3);",
    "T20's Remark 18 with its sentence on Theorem A20 and Corollary B20 (the first referee's replacements: part 3; the remark's own last sentence, on T18's rows, stood at T20's second looks);")
addafter("Of the quotations added after the reports the list has eleven more", "Of the quotations added at the last replacements one more is in the list: the head of the section of R16a's added statements, which tells of second looks.")

# ---------------- part 5
sub("4. @@P:box4@@", "R16a's Remark E20′ in the record's case).", "R16a's Remark E20′ in the record's case and, by R18a's statement 23, in the other cases of (ii) and in (iii)).")
sub("8. @@P:box8@@", "and R1444 (i) takes two proofs and a lemma of its own",
    "and R1444 (i) takes three proofs (R14a's of its Lemma W, T14's of its Theorem A14, T18's of its Lemma C18) and a lemma of its own")
N = "**What I did not read.**"
sub(N, "Of R18b, W18 and U20: the titles, the counts of stems by program and, of R18b, two passages met by a search.",
    '''Of R18b, W18 and U20: the titles and the counts of stems by program; of R18b also two passages met by a search and, since the second looks, the first sentence of its part 0 and the "Given" with the items (i) and (ii) of its Theorem R22. Of T21, since the second looks: its sentence on β(18) in its list of what it is given and the "Given" lines of its Lemmas S21 and B21; T19 I did not open.''')
sub(N, "The two reports on this text I read whole,", "The four reports on this text I read whole,")

# ---------------- part 6
i6 = line("The joining is mine in a narrow sense")
assert src[i6].count("69168 and 246402 for b(18) and b(20); 88230; and the sentence") == 1
src[i6] = src[i6].replace("69168 and 246402 for b(18) and b(20); 88230; and the sentence",
                          "69168 and 246402 for b(18) and b(20); 88230 (not in referee j22b's first search; searched by it at its second look, no hit in 24 files); and the sentence")
src[i6] = src[i6] + '''

*At the second looks.* The referees' own, each read by nobody but me: referee j22b's look-up of T21 (part 3), its reading of the "Given" of R18b's theorem and its marked line with 131478 (part 4); referee j22a's argument for Remark F6 and its finding that Remark F5 needs Theorem R22 (v). Both referees found, each alone, that my text named the wrong sentence of T20's Remark 18 as its last and that my sentence on a second proof said more than was looked up. That the "Given" of T20's Remark 18 and its sentence on Theorem A20 and Corollary B20 are newer than T20's second looks was my addition at the revision; both referees found it so by comparisons of their own.'''

# ---------------- part 7
setline("## 7. Changes after the two referees' reports (read by nobody)",
        "## 7. Changes after the two referees' reports (the first list, read at the second looks as far as part 0 says), and the last replacements after those looks (the second list, read by nobody)")
sub("1. *T20's Corollary B20 is not free of the joined β(18).*", '''Added to what was asked: the remark's last sentence and "Given" as they stand''',
    '''Added to what was asked: the remark's sentence on Theorem A20 and Corollary B20 and its "Given" as they stand''')
sub("**Its missing items.** Fact Z14 two levels down", "the second proof of the record's case (R18b) is told under the table and in part 0.",
    "the second text on the record's case (R18b) is told under the table and in part 0.")
setline("**Numbers.** No number of Theorem J22", "@@NUMBERS_FIRST@@")

src.append('''
### The last replacements, after the two second looks (read by nobody)

Again each offered wording was looked up at its source first. Where the two reports ask for the same thing it is made once.

**Referee j22a's five changes.**
1. *"Its last sentence", said of T20's Remark 18, and the quotation.* Made as asked: "its sentence on Theorem A20 and Corollary B20" stands at every place where the remark was meant (the phrase searched in the template: the head, part 0, part 3, the table and the list of part 4, part 7), the remark is quoted to its end, and a note under it says which sentence its "Given" means; looked up: the last sentence stood at T20's second looks.
2. *The sentence of part 1 on the copies as at the second looks.* Made in the referee's wording, which the program now asserts.
3. *Remark F5, its first sentence.* Made word for word.
4. *"A second proof of the record's case".* Made otherwise: the paragraph says what the "Given" of R18b's theorem shows (referee j22b's look-up, looked up again) and what nobody has read.
5. *"two proofs".* Made as asked: three, named.

**Its sentences of the old state.** The first two are its changes 2 and 5; the third, in part 2 (f), is made. **Its offered points**, each looked up and taken: the clause on T20's 35558 in the head and part 0; its own two counts in part 2 (f); "Given the seven statements and the count" in Remark F3; the wording on the values for two to eleven elements; NP(14) and NP(10) in the row of the table; N1's Lemma N in the row of (12,6,4) and in the list; R1244 beside the four texts of twenty.

**Referee j22b's six changes.**
1. *T20's Remark 18.* The same as referee j22a's 1; made once.
2. *"Only GIVEN these two remarks".* Made: the four places of T21 are looked up and quoted in part 3; the sentence stands for the texts named; the title's bracket, the first sentence, part 0 and the head say for which texts it was looked up.
3. *R18b "on a road of its own".* Made, with the two clauses of the theorem's "Given" quoted; the referee's offered sentence is taken as far as the "Given" shows it.
4. *Remark F3.* Made word for word.
5. *Part 0, "Equality".* Made word for word; Remark F5 names (v).
6. *Part 6, 88230.* Made as asked.

**Its three lesser places.** The heading of block (1), clause 4 of part 5 and the paragraph under the list of part 4: made. **Its offered points**, each looked up and taken: O1 (R16a's head of its added statements, quoted); O2 (the standing of T22's Remark B in the head); O3 (the "Given" of T18's table is quoted on to T15's Proposition B′); O4 (the clause on A, and the marked line); O5 (the first sentence on "bad"); O6 (with referee j22a's point on R1244).

**What the referees drew at their second looks**, each marked in its head as read by nobody: the look-up of T21 (part 3); the reading of the "Given" of R18b's theorem and the marked line with 131478 (part 4); the argument for Remark F6 (part 3). Each was looked up or formed again by a program of mine; each stands.

**Numbers.** No number of Theorem J22 or of a quoted statement changed. The counts of part 0 changed with the text (the old ones cut from the copy as at the second looks by program): the quotations standing in it from @@NQ_SL@@ to @@NQ@@; the sums formed again from @@NS_SL@@ to @@NSUMS@@ expressions; the quotations from texts with a copy as at the second looks from @@NQ2_SL@@ to @@NQ2@@, and those not whole there from @@NNEW_SL@@ to @@NNEW@@; the typed phrases held against the files from @@NTQ_SL@@ to @@NTQ@@; the clauses of T20's Remark 18, now quoted to its end, from 26 with 16 newer to @@R18_ALL@@ with @@R18_NEW@@ newer. Numbers of four or more digits that stand in my own sentences and tables now and did not at the second looks (by program): @@NEWNUMS2@@.

**Sentences outside the changes** (by a comparison of the two texts line by line). Besides the changes above and the account of the readings (the title's bracket, the first sentence, part 0, part 6, this part): the paragraph on what I did not read is brought up to date; and the program altered, with the text, the counts of part 0 and of check (e) told under "Numbers", the seconds of the longest run in the paragraph on the programs (by `runall.log`), the line of times and the list of what is newer than the second looks (the entry of T20's Remark 18 is longer, and one entry of R16a is new). I altered no other sentence. The differences are in `result.changes-after-second-looks.diff`.

**What I could not do.** Read R18b beyond its title, the first sentence of its part 0 and the "Given" with two items of its theorem. Open T19. Look below the "Given" lines of T21. What the first list could not do stands as it was.

**Files.** The template as at the second looks is `result.tmpl.as-at-second-look.md`; `revise2.py` makes the final template from it. The look-ups of the last replacements are `look11.py` and its output. `runall.sh` was run again: every return code is 0 and every error file is empty.''')

open("result.tmpl.md", "w", encoding="utf-8").write("\n".join(src))
print("result.tmpl.md rewritten after the second looks: %d lines" % len(src))
