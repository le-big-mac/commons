"""T24, AFTER THE REPORTS: the changes of the programs that write part 3 and the summary sentences (exact replacements, each once)."""
def apply(fname, reps):
    s = open(fname).read(); bad = 0
    for old, new in reps:
        if s.count(old) != 1: print('NOT ONCE (%d) in %s: %s' % (s.count(old), fname, old[:90])); bad += 1; continue
        s = s.replace(old, new)
    if bad: print('%s NOT written' % fname); return False
    open(fname, 'w').write(s); print('%s: %d replacements made' % (fname, len(reps))); return True
M3 = [
(r'''Its own test (`fast24.out`; all lines):''', r'''Its own test (`fast24.out`; made again after the reports with the program as it stands: \'\'\' + times('fast24') + \'\'\'; the output as returned, kept as `fast24.as-returned.out`, was older than the last change of the program, which added two outputs: the second referee's change 5; the referee ran the program as it stands and found the same lines but for the seconds, and so does this run; all lines):'''.replace("\\'", "'")),
(r'''(each of at least two elements) | yes | `check_row` (runs `rows`, `l996`, `tests24b.py`) |''', r'''(each of at least two elements) | yes, the three numbers. NOT asserted by my programs: the inclusions behind them (τ ∈ N(X ∪ Y), ρ ∈ N′(Y ∪ Z)); the "more exactly" of (b) on two multisets only (`exact_rows.py`, `after_ref.py`). The second referee's programs assert the inclusions for every signing of II, (b) in both forms and both orders, (c) and (R6″): 957 multisets, no failure (its count). (Said after its report, change 4.) | `check_row` (runs `rows`, `l996`, `tests24b.py`) |'''),
(r'''30928, 501868, 495676 | `r1842.check` |''', r'''30928, 501868, 495676. As returned every line of mine that shows a and b had b = 0, so the term 6b and the clause b ≤ 2·\\|N′(X)\\| were tested at b = 0 only (after the reports: b = 1024 and b = 1088 in `a-after.out`); (iii) is asserted as an inequality of two counts, not signing by signing. The second referee's programs assert (i), (ii) with b > 0 and (iii) signing by signing: 751 multisets, no failure (its count). (Said after its report, change 4.) | `r1842.check` |'''),
(r'''(`tests24.py named`, output `a-named.out`; the coordinator's multisets''', r'''(`tests24.py named`, output `a-named.out`; made again after the reports, \'\'\' + times('a-named') + \'\'\', the output as returned being older than the last change of the program (the second referee's change 5; its rerun was byte-identical, and this one is too: `a-named.as-returned.out`); the coordinator's multisets'''.replace("\\'", "'")),
(r'''(`r1842.py named`, output `a-r1842-named.out`: the best multiset''', r'''(`r1842.py named`, output `a-r1842-named.out`; made again after the reports for its times, \'\'\' + times('a-r1842-named') + \'\'\'; the same lines: the best multiset'''.replace("\\'", "'")),
(r'''(one Python process at a time; for each run its times by command, its exit code, and its first lines verbatim; the whole outputs are the files named).''', r'''(one Python process at a time; for each run its times by command, its exit code, and its first lines verbatim; the whole outputs are the files named). The runs of the table, of `sens24.py`, `exact_rows.py`, `after_ref.py`, `fast24.py`, `tests24.py named` and `r1842.py named` were made after the reports (`run_all3.sh`), with the programs as they stand now; the other runs are those of the text as returned, and their programs have not changed since.'''),
(r'''\'\'\' + block('a-guess.out') + '\n')'''.replace("\\'", "'"), r'''\'\'\' + block('a-guess.out') + \'\'\'

*AFTER THE REPORTS: recounts of what the referees drew, and the counts that their changes ask for* (`after_ref.py`, output `a-after.out`; \'\'\' + times('a-after') + \'\'\'), whole:

\'\'\' + block('a-after.out') + '\n')'''.replace("\\'", "'")),
]
MT = [
(r'''with unequal sums the largest count is %s of 34816 (`a-fam-1.out`): (c) is far from anything counted;''', r'''with unequal sums the largest count of my runs as returned was %s of 34816 (`a-fam-1.out`); the planner's family has 7120 and the second referee's 7660 (both recounted after the reports: `a-after.out`): (c)'s 34816 is more than four times above the largest count known;'''),
(r'''the largest |N| met %s of 62838);''', r'''the largest |N| met %s of 62838; after the reports: 2050 outside N on one built multiset, the second referee's value, `a-after.out`);'''),
(r'''L996 %s of 186268;''', r'''L996 %s of 186268 (with unequal sums of the two odd classes 7660 of 34816: the second referee's family, recounted);'''),
(r'''`exact_rows.py` (`a-exact.out`), `guess259.py` (`a-guess.out`);''', r'''`exact_rows.py` (`a-exact.out`), `guess259.py` (`a-guess.out`), and after the reports `after_ref.py` (`a-after.out`);'''),
(r'''`run_all.sh`, `run_all2.sh` and `run_one.sh`''', r'''`run_all.sh`, `run_all2.sh`, `run_one.sh` and, after the reports, `run_all3.sh`'''),
(r'''`apply_after_exact.sh`, `verify_numbers.sh`.''', r'''`apply_after_exact.sh`, `verify_numbers.sh`; after the reports `revise1.py`, `revise2.py`, `revise3.py`, and the programs, parts and outputs as returned beside the changed ones (`*.as-returned.*`).

**The referees' own tests** (added after the reports; their counts, from their reports; their programs are in `../referee-t24a/` and `../referee-t24b/`; I did not run them). The second referee's counter, written from the definition, gave no failure on 2896 multisets and asserts what mine do not: the inclusions of Lemma L996 for every signing of II (957 multisets), Remark R1842′ (i), (ii) with b > 0 and (iii) signing by signing (751), Lemma L213 (i) signing by signing (310) and (ii) (216), Lemma L195 by case with the set III° of Remark L195′ formed from its definition (662), and the fact on four and on two elements (960 cases). The first referee's counter, by a criterion of its own, asserts the single terms of (R4) and of (R6), (R3) in its finer form (met with equality) and the clauses of Remark OS′ on targeted multisets of its two rows; its table program gives the table of statement 9 in every column of all 61 rows.'''),
]
ok = apply('make_part3.py', M3); ok = apply('make_tail.py', MT) and ok
s = open('assemble.sh').read()
old = '''echo -n " *Times* (by command): the first command at $(cat start-time.txt) UTC on $(cat start-date.txt); this text put together at $(date -u +%H:%M) UTC on $(date -u +%F)."'''
assert s.count(old) == 1
s = s.replace(old, '''echo -n " *Times* (by command): the first command at $(cat start-time.txt) UTC on $(cat start-date.txt); the text as returned was put together at 05:32 UTC (its own line, by command then); revised after the two reports from $(cat start-time-after-referees.txt) UTC (my first command of the revision) on $(cat start-date-after-referees.txt), and put together again at $(date -u +%H:%M) UTC on $(date -u +%F)."''')
old = '''  cat part7.md
} > result.md'''
assert s.count(old) == 1
s = s.replace(old, '''  cat part7.md
  echo
  cat part8.md
} > result.md''')
open('assemble.sh', 'w').write(s); print('assemble.sh changed')
