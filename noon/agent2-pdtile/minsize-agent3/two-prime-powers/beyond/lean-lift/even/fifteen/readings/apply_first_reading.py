"""Section 32: the changes after the reader's first report (report-reader.md: 21 required, 17 offered), to the section's
draft.  Each old stretch must stand exactly once.  The reader's replacements are taken word for word where it gave
words; where I word a change myself the comment says so.  Run once, in the round's folder."""
import io
def change(name, pairs):
    s = io.open(name, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a[:90]); s = s.replace(a, b)
    io.open(name, 'w', encoding='utf-8').write(s)
change('section-32.draft.md', [
 # 5: why my climb failed says more than the records
 ("My climb moved one element at a time (`lean-lift/even/fourteen/climb14.py`), so that from a multiset with pairs it could reach another only through worse ones.",
  "My climb moved one element at a time (`lean-lift/even/fourteen/climb14.py`) and made 179,851 exact counts in one process; T14's first search moved one element or a pair of equal elements together and made about 3.8 million counts, by a hash, in three processes. Which of the differences mattered I have not tested: T14's two runs that did not start from pairs met 4044 too (after 387 and 564 seconds, at multisets that are not all pairs), and its later run from seven random pairs on Z_675, Z_945 and Z_2025 ended at 4038."),
 ("in a run that starts from seven pairs of equal elements and moves a pair together",
  "in a run that starts from seven random pairs of equal elements and moves one element or, nine times in ten where there is an equal one, the pair together"),
 # 6
 ("fourteen elements have larger numbers at divisors prime to 3, each excluded by the heavy structure of 5 or costing more than it brings;",
  "fourteen elements at divisors prime to 3 (its Lemma C14: at most 32, 20, 2 and 0 signings outside \"sum 0\" by the largest prime 5, 7, 11, 13), where, in its words, \"the 32 and the 2 are excluded by the heavy structure of 5 or cost more than they bring, and the 20 at 7 come on top of the 252\";"),
 # 7
 ("By its report it went through every multiset of four families on Z_35, Z_175 and Z_245 (counted as tables of class sizes) and met at most 34.",
  "By its report it went through every multiset of three families on Z_35 and Z_245 and of eight forms of a fourth on Z_175 (counted as tables of class sizes; on Z_175 three more forms were stopped by time and two not started), and met at most 34; it also went through families on Z_55, Z_65 and Z_77."),
 # 8
 ("No modulus was gone through completely for fourteen or for fifteen elements, except in the families named above.",
  "No modulus was gone through completely for fourteen or for fifteen elements, except in the families named above and in one run of RI's for T15's Lemma C14: all 291129 trees of class sizes of fourteen elements on nine prime-power moduli (Z_5, Z_7, Z_11, Z_13, Z_25, Z_49, Z_121, Z_169, Z_125); in its words, \"I could not reach an exhaustive run on any modulus with two primes.\""),
 # 9
 ("a multiset with 4046 has a modulus divisible by 945, and its two pairs together are one of the two classes of four at its first live level of 5",
  "a multiset on an odd modulus with 4046 has a modulus divisible by 945, and the two classes of two of its first split together are one of the two classes of four at its first live level of 5"),
 ("and that 945 divides the modulus of every multiset with 4046", "and that 945 divides the modulus of every multiset with 4046 on an odd modulus (its first report, too, lacked \"odd\")"),
 # 10
 ("RL took Lemma N14's 34 and the other rows as stated",
  "RL took Lemma N14's 34, the other rows and the statement drawn from the proof of the twelve-element text's Lemma N12 as stated (of the last it checked the use and read that proof once)"),
 # 13
 ("by two multisets of mine on even moduli (runs of mine, read with this section)",
  "by two multisets on even moduli from runs of mine (read with this section; the one of fourteen elements is T14's multiset on Z_945 with residues chosen modulo 1890, to which it reduces modulo 945; the one of fifteen reduces modulo 15015 to a multiset with (i) to (vi) other than the brief's)"),
 ("the two multisets on even moduli;", "the two lifts to even moduli (the choice of residues and the counts; the fourteen-element multiset lifted is T14's, the fifteen-element one is from a run of mine);"),
 # 14
 ("a multiset has more than 4634 only with (i), (ii), (iii) and (vi), and the multisets with exactly 4652 are listed (its Corollary 5)",
  "a multiset has more than 4634 only with (i), (ii), (iii) and (vi) (its Proposition 4 (b)), and the multisets with exactly 4652 are listed (its Corollary 5)"),
 ("with one row, (11, 3, 1), exactly 3992 and attained", "with five rows exact and attained, among them (11, 3, 1) with 3992 (Lemma S, its table and the 4384 of Theorem 1 \"stand as they were\" beside it)"),
 # 15
 ("of the offered ones \"All were taken\", and three further changes, \"each marked where it stands\"; \"No statement, proof or number changed otherwise.\"",
  "of the offered ones \"All were taken\" (RJ's ninth \"in my own words, since no Old → New was given\": a sentence at the end of Remark S″ (d) that four of the twenty rows for thirteen elements are exact; RH's second puts \"at most 1034\" beside the 1036 of Proposition B′, for which the author made three short runs more), and three further changes, \"each marked where it stands\"; \"No statement, proof or number changed otherwise.\""),
 # 16
 ("five replacements still required, one of them because the first clause of that remark lacked the word \"odd\" and was \"false as worded for even moduli\".",
  "five replacements still required: three because the first clause of that remark, its opening and its short form lacked \"odd\" and \"of fourteen elements\" (the clause was \"false as worded for even moduli\"), two because sentences of the text said \"slightly more about my look than I did\"."),
 # 17
 ("None reran a program of the authors.", "None reran a test of the authors; RH's program imported T15's table program once, to set its tables against RH's own."),
 # 18
 ("The texts of sections 30 and 31 on which both stand have last replacements that no referee read as made.",
  "The texts of sections 30 and 31 on which both stand have last replacements that their own referees did not read as made (of section 30's first text the two referees of section 31 \"read the differences\", section 31; of what Lemma S and T14's rows quote, RJ and RM compared the statements before and after, as told above)."),
 # 19
 ("T15's Proposition B′ gives the number that its road would need at divisors prime to 3 for fifteen elements, and nothing more is done.",
  "T15's Proposition B′ gives the largest number of bad signings of fifteen elements at divisors prime to 3, 1202, of which RJ's report says \"That is the number a text on seventeen elements would need\"; nothing more is done."),
 # 21 (the reader's wording said "has not been run again"; I ran it again after the report, so the sentence is mine)
 ("Nothing in Lean. The paper (`paper-signs/`) is as it was.",
  "No better ceiling for sixteen to twenty-one elements comes from the accounting of section 17's third text: run again with the values for fourteen and fifteen put in, it gives nothing below the picture's ceilings there (`fifteen/mine/third_text_bookkeeping_up_to_15.py`, made after the first reading of this section from section 31's run; the loop is mine, the terms are that text's program's). Nothing in Lean. The paper (`paper-signs/`) is as it was."),
 # 1: sixteen elements (my wording, with the runs made since the reader's report)
 ("Sixteen elements: between 7587/32768 and 10737/32768.",
  "Sixteen elements: between 7609/32768 and 10737/32768; the lower end is a count of this afternoon with no text behind it (\"Sixteen elements, a new count\" above)."),
 # offered 22
 ("It says itself that it uses in five places what earlier proofs show and their statements do not say;",
  "It says itself that it uses in five places what earlier proofs show and their statements do not say (four in the text as returned; the fifth, the numbers for a class of five, is RM's change 4);"),
 # offered 23
 ("each refereed by three fresh instances in two looks", "each refereed in three parts by three fresh instances, one a part, in two looks (the second a short one)"),
 ("By six fresh instances, each alone and each briefed to assume that its text is wrong",
  "By six fresh instances, each without sight of the others' work at its first look (RH split its own among three copies of itself, RM between two) and each briefed to assume that its text is wrong"),
 # offered 24
 ("RK (the divisors prime to 3: Lemmas R14 and N14)", "RK (the divisors prime to 3: Lemmas R14 and N14, and the statement that the row (10, 2, 2) takes from the proof of the twelve-element text's Lemma N12)"),
 ("RL (the row (10, 2, 2), Theorem B14, Corollary D)", "RL (the row (10, 2, 2) with Fact Q and the opening of the proof of Theorem A14, Theorem B14, Corollary D)"),
 ("RM (the 23 other rows).", "RM (the 23 other rows, Lemmas S6 and 11s)."),
 # offered 25
 ("each read at the second look of the referee whose it is.", "each read at the second look of a referee whose it is (Proposition B′, which is RH's and RJ's, by RH; RJ used it as stated)."),
 # offered 26
 ("*Neither* opened the other's folder, by their reports;", "*Neither* opened the other's folder, by their reports (each saw, in a list of running processes, command lines of the other role);"),
 # offered 27
 ("my text of section 30 had the multiset and the number 4654 as the most that a multiset of its kind can have",
  "my text of section 30 had the kind of multiset and the number 4654 as the most that a multiset of its kind can have (the multiset itself stands in that text's table file and in my brief)"),
 # offered 28
 ("the level of 7 can carry 254 signings where the heavy structure has 252, but only in a multiset without the heavy structure of 5, which then has at most 4522;",
  "with the heavy structure of 7 the prime 7 can carry 254 signings, two more than the 252 of that level, but only in a multiset without the heavy structure of 5, which then has at most 4522 if its first split is (13, 1, 1);"),
 # offered 29
 ("RM did the like for what its rows quote", "RM did the like for what its rows quote, and found section 30's first text differing by one added sentence about names"),
 # offered 30
 ("attained, where the twelve-element text's row has 92", "attained (that text already prints 64 as the largest its second referee met), where the twelve-element text's row has 92"),
 # offered 31, with what the same sheet says of the fourteen-element lift
 ("I had sealed 0.75 for one of the ten having such a pattern",
  "I had sealed 0.75, a minute after the start and before any output was looked at, for one of the ten having such a pattern; the lift of the fourteen I had run without a sheet, against my own rule"),
 # offered 32
 ("my brief gave them the texts of sections 17, 30 and 31, the two lower ends, and",
  "my brief gave them the texts of sections 17, 30 and 31, section 25's structure statement and my text of section 30, the two ends for each size, and"),
 # offered 37: a consequence that no line drew (my wording)
 ("| least share of good signings on every Z_n | 2073/4096 | 5865/8192 |",
  "| least share of good signings on every Z_n | 2073/4096 | 5865/8192 |\n\n2073/4096 is more than a half: given the texts, fourteen is the first even number of elements for which every multiset on every Z_n has more than half of its signings good (for twelve the least share is 485/1024). The reader of this section drew it."),
 # offered 38: what the texts and the referees say of their own limits (my wording around their words)
 ("A slip of mine: my brief to RM spoke of",
  "By its part 6, T15's list of the structures of 7 \"is made by program\", its author \"read no proof of T12's\", and \"The tests are random, not exhaustive\". By T14's parts 4 and 6, its author did not check the rows of section 30's Theorem 5 \"line by line\", says of the 24 rows \"I wrote all 24 in one pass\", and of its tests \"The built families follow my own proofs\". RM says of the nine rows with odd classes that they \"stayed far below their numbers in every test; there the check is the reading on paper, the pair tests and the test of (C), (D)\". That 945 divides the modulus (Remark D′ (1)) is RL's own argument, written out by the author and read since by RL alone. A slip of mine: my brief to RM spoke of"),
 # what it changes above: the new brackets (findings 2, 3, 4 and the offered 34) and the sixteen
 ("Section 31's paragraph on fourteen elements, its sentences on my two runs, its sentence on the other first splits of thirteen elements and its \"What is not done\" have dated brackets pointing here; so have section 30's sentence on fifteen and seventeen elements, the bracket in section 17 and the brackets in sections 18 and 21 on the bound 1/√m. The picture page has its dots on the line up to fifteen marks, with the new marking for fourteen. The page of statements has dated lines, and the clock page's short account of the question about signs has its table continued to fifteen marks.",
  "Section 31's paragraph on fourteen elements, its sentences on my two runs, on the bound 1/√m, on the other first splits of thirteen elements, on sixteen elements and on the picture, and its \"What is not done\" (in two places: the sizes, and the row (6, 6) of the twelve-element text's table) have dated brackets pointing here; so have section 30's sentences on fifteen and seventeen elements, on the bound for even m and on the picture, the bracket in section 17 and the brackets in sections 18 and 21 on the bound 1/√m. The picture page has its dots on the line up to fifteen marks, with new markings for fourteen and sixteen. The page of statements has dated lines; the clock page's short account of the question about signs has its table continued to fifteen marks, and its full account has two dated additions."),
])
print('applied to the draft: the first reading')
