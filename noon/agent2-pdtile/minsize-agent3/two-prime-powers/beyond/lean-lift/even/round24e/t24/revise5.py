"""T24, AFTER THE SECOND LOOKS: the last replacements in part 8 and in the programs that write part 3, the summary sentences
and the assembly; each an exact replacement that must match once."""
def apply(fname, reps):
    s = open(fname).read(); bad = 0
    for old, new in reps:
        if s.count(old) != 1: print('NOT ONCE (%d) in %s: %s' % (s.count(old), fname, old[:90])); bad += 1; continue
        s = s.replace(old, new)
    if bad: print('%s NOT written' % fname); return False
    open(fname, 'w').write(s); print('%s: %d replacements made' % (fname, len(reps))); return True
P8 = [
(r'''## 8. Changes after the two referees' reports (read by nobody as made)
''', r'''## 8. Changes after the two referees' reports, and the last replacements after their second looks

*The first list (the changes after the first reports) was read by the two referees at their second looks, as part 0 says. The second list, at the end of this part (the last replacements), has been read by nobody.*
'''),
(r'''Part 5 is rewritten with the quotation and with what is put together here (the sum (R6″) for a row with one even class, and with it the row (9,9,6));''', r'''Part 5 is rewritten with the quotation (as revised it also said what was "put together here", the sum (R6″) for a row with one even class and with it the row (9,9,6): that claimed too much for the sum and is changed after the second looks, the second list below);'''),
(r'''the referee's own multiset is not printed in its output, so I could not recount that one.''', r'''the referee's own multiset was not printed in its output then; its second report writes it out, on Z_105, and it is recounted now (`a-last.out`, (3): the second list below).'''),
(r'''**One quotation not made as the report has it**: the report quotes of (8.11) "the 92 and its proof are the referee's"; I did not find these words in T12 by my searches of that text and quote the sentence that I found there ("changed with (8.11) after the second referee's report").''', r'''The quotation of (8.11) stands now as the report has it (made after the second looks: the second list below).'''),
(r'''**What I could not do.** Find in T12 the words that the first report quotes for the credit of 92; recount the second referee's own multiset with 2050 (it is not printed); prove or refute the second referee's lead on 2^x; look for the first text with the rule of (c).''', r'''**What I could not do.** Prove or refute the second referee's lead on 2^x; say which text is the first with the rule of (c). (As revised this list had two more entries, struck after the second looks: the words of T12 that the first report quotes are found, and the second referee's multiset with 2050 is written out in its second report and recounted.)'''),
]
M3 = [
(r'''("yes": a failing multiset stops the run; all runs ended without a failure and with empty error files):''', r'''("yes": a failing multiset stops the run; no assertion of a clause failed; one run of `after_ref.py` stopped at a wrong expectation of mine (a = 0 where the count is 952: part 7), and its files were overwritten by the corrected run; the error files of the runs quoted here are empty):'''),
(r'''| yes, the column's number; the finer structure (which tuples) is not asserted | `check_row` |''', r'''| yes, the column's number; the finer structure (which tuples) is not asserted by my programs (the first referee's assert (R3) in its finer form and the single terms of (R6), as its counts: the paragraph on the referees' tests below) | `check_row` |'''),
(r'''| yes; the single terms t, u are not asserted | `check_row` |''', r'''| yes; the single terms t, u are not asserted by my programs (the first referee's assert them, as its counts: below) | `check_row` |'''),
(r'''between the count and 151452) | yes | `exact_rows.py` |''', r'''between the count and 151452) | yes; the clauses added after the first reports (15184 = 8064 + 7120 on Z_15, 16396 = 8736 + 7660 on Z_105, the exact form of (b) equal to 141120 on Z_105) by `after_ref.py` | `exact_rows.py`, `after_ref.py` |'''),
(r'''(the kind of its top case) | yes | `exact_rows.py` |''', r'''(the kind of its top case) | yes; the equality 10248 = 4·1026 + 6·1024 of (i) and b = 1088, added after the first reports, by `after_ref.py` | `exact_rows.py`, `after_ref.py` |'''),
(r'''so the remark is tested on few multisets or none | `tests24b.py` |''', r'''so by my programs the remark is tested on few multisets or none; the first referee asserted its two class clauses and its two numbers on targeted multisets of the two rows (its counts: part 6, item 7) | `tests24b.py` |'''),
(r'''| Remark X24 | yes | `exact_rows.py` |''', r'''| Remark X24 | yes; (iii), added after the first reports, by `after_ref.py` (the split (22,2), III \\ F_0 = 262996, II inside N) | `exact_rows.py`, `after_ref.py` |
| after the second looks: the rows (7,4,3) of T14 and (9,4,3), (7,5,4) of T16 against NU(x+y)·M(z) + NP(y+z)·2^x (312, 1136, 1038); referee t24b's multiset of twenty-one elements with 2050; referee t24a's arithmetic with 9772 and 35558 | yes | `last_ref.py` |'''),
(r'''The runs of the table, of `sens24.py`, `exact_rows.py`, `after_ref.py`, `fast24.py`, `tests24.py named` and `r1842.py named` were made after the reports (`run_all3.sh`), with the programs as they stand now; the other runs are those of the text as returned, and their programs have not changed since.''', r'''The runs of the table, of `sens24.py`, `exact_rows.py`, `fast24.py`, `tests24.py named` and `r1842.py named` were made after the first reports (`run_all3.sh`), with the programs as they stand now; the quoted run of `after_ref.py` is the later one, made alone after the correction of my wrong expectation (part 7); `last_ref.py` was run after the second looks. The other runs are those of the text as returned, and their own files have not changed since; `tables24.py`, which `tests24.py` and `tests24b.py` import, was changed in three lines after those seven runs, which ran with `tables24.as-returned.py`; the two states give the same rows, case lists and (R6″) numbers (by both referees), and `tests24.py named` was run again with the new state. (This sentence changed after the second looks: the second referee's change 1, in its words, with the first referee's change 4.)'''),
(r'''was older than the last change of the program, which added two outputs: the second referee's change 5;''', r'''was older than the last change of the program: the second referee's change 5;'''),
(r'''(`after_ref.py`, output `a-after.out`; \'\'\' + times('a-after') + \'\'\'), whole:'''.replace("\\'", "'"), r'''(`after_ref.py`, output `a-after.out`; \'\'\' + times('a-after') + \'\'\'; this is the run made alone after the correction; in its line (2) the classes "modulo 7" are printed for a multiset on Z_15, where they mean nothing: the program prints them whatever the modulus), whole:'''.replace("\\'", "'")),
(r'''\'\'\' + block('a-after.out') + '\n')'''.replace("\\'", "'"), r'''\'\'\' + block('a-after.out') + \'\'\'

*AFTER THE SECOND LOOKS: the three rows of T14 and T16 against the rule; the two quotations cut out of their files by program; the multiset of twenty-one elements with 2050 that referee t24b wrote out in its second report (that referee's multiset, recounted here); referee t24a's arithmetic with the numbers of T22's Remark B as they were returned there* (`last_ref.py`, output `a-last.out`; \'\'\' + times('a-last') + \'\'\'), whole:

\'\'\' + block('a-last.out') + '\n')'''.replace("\\'", "'")),
]
MT = [
(r'''no assertion failed in any run.''', r'''no assertion of a clause failed; one run of `after_ref.py` stopped at a wrong expectation of mine (a = 0 where the count is 952: part 7), and its files were overwritten by the corrected run.'''),
(r'''after the reports: 2050 outside N on one built multiset, the second referee's value, `a-after.out`);''', r'''after the reports: 2050 outside N on one built multiset of mine, `a-after.out`, and on the second referee's own multiset, on Z_105, which its second report writes out: `a-last.out`, (3));'''),
(r'''and after the reports `after_ref.py` (`a-after.out`);''', r'''and after the reports `after_ref.py` (`a-after.out`), after the second looks `last_ref.py` (`a-last.out`, `t14-quote.txt`, `t12-quote.txt`);'''),
(r'''beside the changed ones (`*.as-returned.*`).''', r'''beside the changed ones (`*.as-returned.*`); after the second looks `revise4.py`, `revise5.py`, and the parts and programs as at the second look (`*.at-second-look.*`).'''),
(r'''first what is changed and added after the reports, which nobody has read;''', r'''first what is changed after the second looks, which nobody has read, above all the credit of the sum (R6″), which rests on one referee's reading;'''),
]
ok = apply('part8.md', P8); ok = apply('make_part3.py', M3) and ok; ok = apply('make_tail.py', MT) and ok
s = open('assemble.sh').read()
old = '''revised after the two reports from $(cat start-time-after-referees.txt) UTC (my first command of the revision) on $(cat start-date-after-referees.txt), and put together again at $(date -u +%H:%M) UTC on $(date -u +%F)."'''
assert s.count(old) == 1
s = s.replace(old, '''revised after the two reports from $(cat start-time-after-referees.txt) UTC (my first command of the revision) on $(cat start-date-after-referees.txt), and $(grep -o 'put together again at [0-9:]* UTC' result.as-at-second-look.md) (that text's own line); the last replacements after the second looks from $(cat start-time-last.txt) UTC (my first command) on $(cat start-date-last.txt), put together at $(date -u +%H:%M) UTC on $(date -u +%F)."''')
open('assemble.sh', 'w').write(s); print('assemble.sh changed')
