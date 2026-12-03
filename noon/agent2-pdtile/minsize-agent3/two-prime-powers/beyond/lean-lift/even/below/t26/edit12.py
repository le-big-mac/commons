# edit12.py : the revision after the referees' reports is spliced into text26.src.md; assemble26.py gets the new blocks (run once)
p = 'text26.src.md'
s = open(p, encoding='utf-8').read()
i1 = s.index('## 1. Setting and words')
i2 = s.index('## 2. Theorem T26, with its "Given"')
i3 = s.index('## 3. The proof')
s = open('new-head.md', encoding='utf-8').read() + s[i1:i2] + open('new-thm.md', encoding='utf-8').read() + s[i3:]
reps = [
 ("**(i) Every multiset falls under a row, and the row's number bounds it.** Let B have m elements, m even.",
  "*(Written for both statements; the sizes are 18 to 38 in (I) and 25 to 38 in (II); where the two differ it is said.)*\n\n"
  "**(i) Every multiset falls under a row, and the row's number bounds it.** Let B have m elements, m even."),
 ("first splits of the sizes 25 to 38 that exactly one sentence applies*:",
  "first splits of the sizes 25 to 38 that exactly one sentence applies* (and in (I) for each of the @@NROWS_I@@ first splits of the sizes 18 to 38):"),
 ('Suppose that for all sizes s below the size at hand the numbers b(s), os(s), NP(s), NU(s) are bounds (for s ≤ 24 by (4), (5) of the "Given"; os(s) for s ≤ 23 by (O6) with Remark O7 applied at s with numbers of smaller sizes, or T24\'s).',
  'Suppose that for all sizes s below the size at hand the numbers b(s), os(s), NP(s), NU(s) are bounds. *The start.* In (I): for s ≤ 17 by (4-I) of the "Given"; os(15) and os(17) by (O6) with Remark O7 applied at fifteen and seventeen with numbers of smaller sizes. In (II): for s ≤ 24 by (4-I), (4-II), (5-II); os(15), …, os(23) by (O6) with Remark O7 applied at s with numbers of smaller sizes. *Below the start the pair (O(s), os(s)) comes from two sources* (the b(s) of the "Given" beside the rule\'s os(s)), and the clause (os) asks os(s) ≤ O(s). It holds number by number: 3538 ≤ 4654 and 13072 ≤ 17394 (both statements), and in (II) also 49036 ≤ 65526, 184582 ≤ 248462, 701110 ≤ 947100; for s ≤ 13 both numbers are T24\'s. (ADDED AFTER THE REPORTS: this step was not written in the text as returned; referee tb\'s change 5, its five inequalities, each of which stands in `table26.out`; asserted for every odd size of both statements by `formc26.py`; inside PP both of my functions also take the smaller of os(r) and O(r) at every use. R\'s Remark OS≤ has a count for these sizes, "@@Q_OSLE_COUNT@@", and names as what it does not reach "@@Q_OSLE_LIMIT@@".)'),
 ("(asserted for the fourteen sizes), and at twenty-six exactly its (i):", "(asserted for the fourteen sizes of (II)), and at twenty-six exactly its (i):"),
 ("the 67 other rows nothing beyond NP(26).",
  "the 67 other rows nothing beyond NP(26). In (I) the same guard stands over the sizes 18 to 38, and what (I) takes of T24's \"Given\" is the list under (I) (c), by the program's log."),
 ("(asserted, `more26.out`); so,", "(asserted, `more26.out`; in (I) every number up to 38 is even too: `formc26.out`); so,"),
 ("(the first where a cell has two) in 61 of 61 rows", "(the first where a cell has two: the Rules' number, not that of T24's lemmas) in 61 of 61 rows"),
 ("which stand in R's output `oddrows_r.out` and not in its text.",
  "which stand in R's part 4 and in its output `oddrows_r.out` (as returned: \"and not in its text\", which was untrue: referee tb's change 1)."),
 ("\n*Tables as files:* `tables/rows-25.txt`",
  "8. **Statement (I) against referee tb's program** (`formc26.py`, `formc26.out`; added after the reports). The recursion started at eighteen gives the referee's seven numbers b(18), …, b(24), its X(38) = 44519516880 with the share 0.99840 and the room 71567821, its os(25), os(27), os(29), and X(26), …, X(36) unchanged. My functions A and B agree in each of the @@NROWS_I@@ rows of the sizes 18 to 38 (37, 40, 44, 48, 52, 56, 61 rows for 18 to 24) and in the 60 rows of fifteen and seventeen. The three largest rows by the Rules at 20, 22, 24 stand in the table texts (looked up): 40012 in T20 (\"@@Q_T20RULES@@\"), 155772 as the first number of T22's row (10,6,6), 593440 as the first number of T24's row (10,8,6). *What it does not test:* the two programs are two readings of the same statements of R; the statements, and the lemma numbers that (I) still takes, are tested by neither.\n"
  "9. **The referees' own tables** (their reports; I did not run their programs). Both formed all 1406 rows of (II) by programs written from R's statements and found my numbers: referee ta 1352 rows equal in every column and 54 that \"differ only in how one and the same number is split between E and \"II other\"\"; referee tb \"1406 rows, 0 differences\".\n"
  "\n*Tables as files:* `tables/rows-25.txt`"),
 ("`beyond/rows-39.txt`, …, `beyond/rows-42.txt` are the run that is not part of the theorem.",
  "`beyond/rows-39.txt`, …, `beyond/rows-42.txt` are the run that is not part of the theorem. `tables-I/rows-18.txt`, …, `tables-I/rows-38.txt` are the rows of statement (I). At odd sizes the rows with a class of one element carry the label and the terms of (O3) or (O4), never (O5); the (R5) number of (O5) is the same number in all 105 such rows of 25 to 37 (referee ta's offered point 3; Remark R5 of part 5)."),
 ("## 5. What the table shows, and what it does not\n\n",
  "## 5. What the table shows, and what it does not\n\n*(This part is about statement (II), the table from 25 on, as in the text as returned, unless (I) is named; the remarks at its end are added after the reports.)*\n\n"),
 ("smaller in 8 of the 16 rows of its kind at 25 and in 23 of 30 at 38, and in some rows at every size between.",
  "makes the row's number smaller in 8 of the 10 rows of three odd classes of at least three at 25 and in 23 of the 30 rows of three even classes at 38, and in some rows at every size between (as returned \"8 of the 16 rows of its kind\": that kind included the six rows (a, c, 1), beside which (R5) stands; referee ta's offered point 4, counted again in `formc26.out`)."),
 ("smaller than (R6) in 9 of 36 rows of its kind at 25, 9 of 30 at 26, and 30 of 72 at 38.",
  "smaller than (R6) in 9 of the 30 rows of its kind without a class of one element at 25 (as returned \"9 of 36\", with the six rows (a, c, 1)), 9 of 30 at 26, and 30 of 72 at 38."),
 ("Nothing is proved for 40 or 42 by this; the rows are in `beyond/`.",
  "Nothing is proved for 40 or 42 by this; the rows are in `beyond/`. In statement (I): @@BEYOND_I@@."),
 ("In J's form: a constant up to about @@CONST@@ in the place of 0.0046355 would do for these seven sizes.",
  "In J's form NP(m) = 2·⌊c·2^(m−1)⌋ all seven sizes close for c = 0.0051542 and thirty-six fails for c = 0.0051543 (by 392; the largest c in units of 10^−12 is 0.005154294311); the product 0.0046355·1.111919 = 0.0051543005… is not the threshold in that form, because the factor is applied to J's rounded numbers (it gives NP(26) = 345896 where the constant gives 345898). (CHANGED AFTER THE REPORTS: as returned \"a constant up to about 0.0051543 … would do\", which fails at thirty-six: referee ta's change 1, its numbers and its reason, formed again by `formc26.py`.) In statement (I) the room is smaller: all seven close with the factor 1.045074 and thirty-eight fails at 1.045075; in J's form the largest c is 0.004844442380."),
 ("I did not look up what those four numbers are themselves given (J22's head says that T20's Corollary B20 is itself given the joined β(18) in one row unless a remark of T20 is taken), so this is a statement about numbers, not about footing.",
  "(CHANGED AFTER THE REPORTS.) What those four numbers are themselves given I had not looked up; referee tb did (its report, point 3, with a table: its own look-up, which I repeated only so far as to find each number at the place it names: \"57604/262144 ≤ β(18) ≤ 57898/262144\" in T18; \"the upper end is 219190/1048576 ≤ β(20) ≤ 220294/1048576, carried by the row (16,2,2)\" in T20; 851172 in the last column of T22's row (10,6,6); 3261692 in T24's Corollary B24). By that look-up each is a proved bound of one table text, but those for twenty, twenty-two and twenty-four are free of the joined values only through a remark each and two comparisons that no text draws (Remark B below has the comparisons, formed again). So with the four numbers the footing is not yet free of the joined values; statement (I) is."),
 ("## 6. What is taken from which text", open('new-remarks.md', encoding='utf-8').read() + "## 6. What is taken from which text"),
 ("**What I read.**", open('new-given-add.md', encoding='utf-8').read() + "**What I read.**"),
 ("Not opened: the four tables for odd sizes",
  "*After the reports:* both referees' reports, whole; R's part 4, the paragraph \"The odd rules against the exact values\"; the head of J24's Remark E6; in T18, T20 and T22 only the places that a search for 57898, 220294, 40012, 155772 and 145740 found; no program and no output of a referee. Not opened: the four tables for odd sizes"),
 ("- The two remarks on R in part 0, item 7: mine; unread. (That 701110 is formed \"recursively\" stands in R's output `oddrows_r.out`; what I add is that T24's os(21) does not give it.)",
  "- The two remarks on R in part 0, item 8: mine. (That 701110 is formed \"recursively\" stands in R's part 4 and in its output; what I add is that T24's os(21) does not give it. As returned this bullet named the output only: referee tb's change 1.)\n"
  "- *Added after the reports.* Statement (I): by the coordinator's message the question which lighter \"Given\" the theorem could have stands in its brief to referee tb; the answer by R's rules from eighteen on, with its numbers, is referee tb's (its \"form C\", by its report its own and unread); mine are the second program, the restatement in two statements and its proof. The runs from 12 and from 10: referee tb's; from 16, 14 and 8: mine. The correction of the constant in J's form, the count of 56 rows, the argument on the (R5) number: referee ta's, each by its report its own. The two comparisons and the 525412 of (20,2,2): referee tb's. That os(23) is the row (18,5): both referees, each its own. The five inequalities of proof (ii): referee tb's. Mine, unread: R's U in the place of NU, J's formula in the place of NP(18), …, NP(24), the lists \"raised alone\" in (I), the factor 1.045074 and the constant 0.004844442380 of (I), (I) at 40 and 42. By `assemble26.py` the numbers 59092, 224768, 861204, 3297596, 44519516880 stand in none of the plan, R, J and this text as returned (a search for the digits; the coordinator's message says the like of its briefs)."),
 ("1. **A reading of a rule shared by my two functions.**",
  "0. **Statement (I) and everything else added after the reports is unread.** Two programs, referee tb's and mine, give its numbers; its \"Given\", the start of its induction (os(15), os(17) by the rule beside the b(s) of the \"Given\") and Remarks S and N have been read by nobody. Its room at thirty-eight is @@PCT_I38@@ per cent of the bound, and a factor of 1.046 on J's numbers loses that size. The N-lemmas' NP(16), …, NP(24) are taken at full value by the largest rows of both statements, and I did not trace what their texts are given.\n"
  "1. **A reading of a rule shared by my two functions.**"),
 ("test 7 shows that every row is what R's author's own functions give.",
  "test 7 shows that every row is what R's author's own functions give, and by their reports both referees' own programs give the 1406 rows of (II)."),
 ("the remark of part 5 says how far it may rise.", "the remark of part 5 says how far it may rise. This is statement (II) only; (I) takes the rule's 59092."),
 ("- *Process:* test 7 imports",
  "- *Found at fault by the referees in the text as returned* (part 11): three sentences that said that numbers of R stand only in its output (I had not read R's part 4); the constant \"in J's form\"; a quoted clause of T24 that is untrue of this table; the head naming one joined value where four were taken; a standing of R's Statement 4 told narrower than R tells it; one step of the proof not written; counts \"of its kind\" that included rows of another kind.\n"
  "- *After the reports:* my first count of the rows that take b(23) was 63, because my functions ask for b(23) also where it is multiplied by b(1) = 0; the check failed as worded and now tells the referee's 56 and the 7. Not done: the tracing of what the lemma texts are given; I ran no program of a referee.\n"
  "- *Process:* test 7 imports"),
 ("`tables/`, `beyond/`; `gen-given.md`, `given-heads.txt`.",
  "`tables/`, `beyond/`; `gen-given.md`, `given-heads.txt`. After the reports: `formc26.py` with `formc26.out` (statement (I), the remarks, the referees' findings), `tables-I/` (the rows of (I)), `table26.rerun.out` (the table program run again after `core26.py` got its start size: identical to `table26.out`), `asmadd26.py`, `new-head.md`, `new-thm.md`, `new-remarks.md`, `new-given-add.md`, `new-part11.md`, `edit10.py` to `edit12.py` (the pieces and scripts of the revision), `result.as-returned.md`, `result.changes-after-referees.diff`, `result.after-referees.sha256`."),
]
for a, b in reps:
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)
s = s.rstrip('\n') + '\n' + open('new-part11.md', encoding='utf-8').read()
open(p, 'w', encoding='utf-8').write(s)

p = 'assemble26.py'
a = open(p, encoding='utf-8').read()
old = "src = text(os.path.join(HERE, 'text26.src.md'))\n"
new = "import asmadd26\nEXTRA = asmadd26.add(G, inp, full, env, HERE)\nsrc = text(os.path.join(HERE, 'text26.src.md'))\n"
assert a.count(old) == 1
a = a.replace(old, new)
old = "for f in ('table26.out', 'more26.out', 'ucalc26.out', 'cmpr26.out'):\n    for line in"
new = "for f in ('table26.out', 'more26.out', 'ucalc26.out', 'cmpr26.out', 'formc26.out'):\n    for line in"
assert a.count(old) == 1
a = a.replace(old, new)
old = "corpus = ''\n"
new = "corpus = EXTRA\n"
assert a.count(old) == 1
a = a.replace(old, new)
old = "assert nfail == 0 and 'FAILED CHECKS: none' in text(os.path.join(HERE, 'table26.out')) and 'FAILED CHECKS: none' in text(os.path.join(HERE, 'more26.out'))"
new = old + " and 'FAILED CHECKS: none' in text(os.path.join(HERE, 'formc26.out'))"
assert a.count(old) == 1
a = a.replace(old, new)
open(p, 'w', encoding='utf-8').write(a)
print('spliced')
