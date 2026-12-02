"""T24: writes part3.md from the output files of the runs (no number of a run is typed: the lines are copied)."""
import os, re, glob
def lines(f): return [l.rstrip('\n') for l in open(f)] if os.path.exists(f) else ['(the file %s is missing)' % f]
def block(f, first=None, pick=None):
    ls = lines(f); 
    if pick: ls = [l for l in ls if re.search(pick, l)]
    if first: ls = ls[:first]
    return '\n'.join('    ' + l for l in ls)
def times(tag): 
    a = lines(tag + '.start')[0] if os.path.exists(tag + '.start') else '?'; b = lines(tag + '.end')[0] if os.path.exists(tag + '.end') else '?'; e = lines(tag + '.exit')[0] if os.path.exists(tag + '.exit') else '?'
    err = os.path.getsize(tag + '.err') if os.path.exists(tag + '.err') else -1
    return '%s to %s UTC, %s, error file %s' % (a, b, e, 'empty' if err == 0 else ('%d bytes' % err))
def met(sp):
    m = [re.search(r': (\d+) multisets', l) for l in lines('a-fam-1.out') if l.strip().startswith(sp + ':')]
    return m[0].group(1) if m and m[0] else '0'
out = []
out.append('''## 3. The tests

**The counter.** Every count of this part is exact and from the definition: `fast24.py` forms, for every divisor d of the modulus, the set of ALL signings (with first sign +) that are bad at d: the integer vector of each element in Z[ζ_d] (T18's tensor form, `lib24t.py`), one random integer functional first (the values of all 2^23 signings as the outer sum of two halves, in exact integers), then the whole vector for every signing that passes. From these sets it forms F_0, N′ (bad at some e > 1 prime to 3, outside F_0), II (v_3(d) = j_0), III (v_3(d) > j_0), E and the class sums. No count uses Lemma T, (Q) or any statement of this text. Its own test (`fast24.out`; made again after the reports with the program as it stands: ''' + times('fast24') + '''; the output as returned, kept as `fast24.as-returned.out`, was older than the last change of the program: the second referee's change 5; the referee ran the program as it stands and found the same lines but for the seconds; this run has the same lines as the output as returned; all lines):

''' + block('fast24.out') + '''

**What each program ASSERTS, clause by clause** ("yes": a failing multiset stops the run; no assertion of a clause failed; one run of `after_ref.py` stopped at a wrong expectation of mine (a = 0 where the count is 952: part 7), and its files were overwritten by the corrected run; the error files of the runs quoted here are empty):

| statement, clause | asserted? | where |
|---|---|---|
| Lemma T's (T<) for B ("bad at d with 0 < v_3(d) < j_0 ⟹ in N(B)"); (R0) | yes, for every multiset of twenty-four elements counted | `fast24.pieces` (the flags), `tests24.check_row`, `r1842.check` |
| (R1): II = III = ∅ for (24), (23,1); two classes: II \\ F_0 ⊂ N′(B) | yes | `check_row` |
| (R2), (R3), (R6): III \\ F_0 at most the column (the lemma number where the table takes one) | yes, the column's number; the finer structure (which tuples) is not asserted by my programs (the first referee's assert (R3) in its finer form and the single terms of (R6), as its counts: the paragraph on the referees' tests below) | `check_row` |
| (R4): \\|E\\| equal to the column, E ⊂ II; S′ at most the column (with (R4′)) | yes; the single terms t, u are not asserted by my programs (the first referee's assert them, as its counts: below) | `check_row` |
| (R5): III = ∅, \\|II\\| at most the column | yes | `check_row` |
| (R6): \\|II\\| at most the column | yes | `check_row` |
| Lemma L213 (i): at most 65016 with a sum other than ±3; those outside N at most \\|N′(D)\\| ≤ 2178; \\|N\\| ≤ 62838; all bad ≤ 248462 | yes | `tests24.py l213i` |
| Lemma L213 (ii): \\|III \\ F_0\\| ≤ a + 2o (a, o counted on the class of twenty-one) ≤ the number of its case (313478 or 431996) | yes | `tests24.py l213` |
| Lemma L195: \\|III \\ F_0\\| at most the number of its CASE (3-splits and split levels of C and K) | yes | `tests24.py l195` |
| Remark L195′ | only in the weaker form "\\|III \\ (F_0 ∪ N′(B))\\| at most the number of its case without N with N"; the set III° itself is not formed | `tests24.py l195` |
| Lemma L996 (b), (c), (R6″): \\|II_=\\| and \\|II_≠\\| each at most its term, \\|II\\| ≤ (R6″), in EVERY multiset met with one even and two odd classes (each of at least two elements) | yes, the three numbers. NOT asserted by my programs: the inclusions behind them (τ ∈ N(X ∪ Y), ρ ∈ N′(Y ∪ Z)); the "more exactly" of (b) on two multisets only (`exact_rows.py`, `after_ref.py`). The second referee's programs assert the inclusions for every signing of II, (b) in both forms and both orders, (c) and (R6″): 957 multisets, no failure (its count). (Said after its report, change 4.) | `check_row` (runs `rows`, `l996`, `tests24b.py`) |
| Lemma L996 (a) | no (it is not used) | |
| Remark L996′ (141120 on Z_105 and on Z_5775, by the least divisor; 141338 on Z_15015, with \\|N(X ∪ Y)\\| = 1202 there and the exact form of (b) between the count and 151452) | yes; the clauses added after the first reports (15184 = 8064 + 7120 on Z_15, 16396 = 8736 + 7660 on Z_105, the exact form of (b) equal to 141120 on Z_105) by `after_ref.py` | `exact_rows.py`, `after_ref.py` |
| Remark R1842′ (iv): 12·8468 = 101616 occurs as the piece III \\ (F_0 ∪ N′(B)); the examples for Lemma L213 (ii) (a + 2o met exactly) and for Lemma L195 (the kind of its top case) | yes; the equality 10248 = 4·1026 + 6·1024 of (i) and b = 1088, added after the first reports, by `after_ref.py` | `exact_rows.py`, `after_ref.py` |
| Lemma R1842: \\|E\\| = 350064; S′ ≤ 13068; III \\ F_0 ≤ 107808; N′ ≤ 30928; the whole ≤ 501868 | yes, for every multiset of the row counted | `r1842.check`, `check_row` |
| Remark R1842′ (i): S′ ≤ 4a + 6b, a + b ≤ 2178 (a, b counted on X ∪ Z); (ii): b ≤ 2·\\|N′(X)\\| ≤ 1088 and S′ ≤ 10888 if the two elements of Z are congruent modulo n′; (iii): \\|III \\ (F_0 ∪ N′(B))\\| ≤ 12·\\|Z(X)\\| with Z(X) counted on X from W18's definition, \\|Z(X)\\| ≤ 8468, \\|III \\ F_0\\| ≤ 12·O(X) | yes for the multisets checked in full (the named ones and the end of each climb); in the scans and inside the climbs only the numbers 13068, 107808, 101616, 30928, 501868, 495676. As returned every line of mine that shows a and b had b = 0, so the term 6b and the clause b ≤ 2·\\|N′(X)\\| were tested at b = 0 only (after the reports: b = 1024 and b = 1088 in `a-after.out`); (iii) is asserted as an inequality of two counts, not signing by signing. The second referee's programs assert (i), (ii) with b > 0 and (iii) signing by signing: 751 multisets, no failure (its count). (Said after its report, change 4.) | `r1842.check` |
| Theorem A24: the arithmetic | asserted equal to T22's printed table (52 rows, with the numbers for twenty-two) and to the planner's `table24.out` (61 rows, three columns); the lemma numbers 65016, 431996, 377412, 34788, 186268 asserted | `tables24.py` |
| Remark OS′ | the arithmetic (`sens24.py`); the two numbers 429632, 420864 are asserted on every multiset of the rows (17,7), (15,9) that the families run meets: ''' + met('(17,7)') + ''' of (17,7) and ''' + met('(15,9)') + ''' of (15,9), so by my programs the remark is tested on few multisets or none; the first referee asserted its two class clauses and its two numbers on targeted multisets of the two rows (its counts: part 6, item 7) | `tests24b.py` |
| Remark X24 | yes; (iii), added after the first reports, by `after_ref.py` (the split (22,2), III \\ F_0 = 262996, II inside N) | `exact_rows.py`, `after_ref.py` |
| after the second looks: the rows (7,4,3) of T14 and (9,4,3), (7,5,4) of T16 against NU(x+y)·M(z) + NP(y+z)·2^x (312, 1136, 1038); referee t24b's multiset of twenty-one elements with 2050; referee t24a's arithmetic with 9772 and 35558 | yes | `last_ref.py` |
| the count from below (3206110, with its pieces) | yes | `fast24.py`, `exact_rows.py` |
| the map's lead for L996 ("at most 259" signings of N(X ∪ Z) with one given part on X): 252, 262, 265 occur | yes (the three counts) | `guess259.py` |

**The runs** (one Python process at a time; for each run its times by command, its exit code, and its first lines verbatim; the whole outputs are the files named). The runs of the table, of `sens24.py`, `exact_rows.py`, `fast24.py`, `tests24.py named` and `r1842.py named` were made after the first reports (`run_all3.sh`), with the programs as they stand now; the quoted run of `after_ref.py` is the later one, made alone after the correction of my wrong expectation (part 7); `last_ref.py` was run after the second looks. The other runs are those of the text as returned, and their own files have not changed since; `tables24.py`, which `tests24.py` and `tests24b.py` import, was changed in three lines after those seven runs, which ran with `tables24.as-returned.py`; the two states give the same rows, case lists and (R6″) numbers (by both referees), and `tests24.py named` was run again with the new state. (This sentence changed after the second looks: the second referee's change 1, in its words, with the first referee's change 4.)

*The table* (`tables24.py`, output `tables24.out`; ''' + times('tables24') + '''): lines (1) to (3):

''' + block('tables24.out', pick=r'^\((1|2|3)\)|^    L') + '''

*What the closed rows need* (`sens24.py`, output `a-sens.out`; ''' + times('a-sens') + '''), whole:

''' + block('a-sens.out') + '''

*The Rules, row by row, on built multisets* (`tests24.py rows`; output `a-rows-1.out`; ''' + times('a-rows-1') + '''; the first line; the 61 lines by first split are in the file):

''' + block('a-rows-1.out', first=1) + '''

*The Rules on families with signings in II and III* (`tests24b.py`; output `a-fam-1.out`; ''' + times('a-fam-1') + '''; the first two lines; the lines by first split are in the file):

''' + block('a-fam-1.out', first=2) + '''

*The best multisets of pairs known, one or two for each first split of three even classes* (`tests24.py named`, output `a-named.out`; made again after the reports, ''' + times('a-named') + ''', the output as returned being older than the last change of the program (the second referee's change 5; its rerun was byte-identical, and this one is too: `a-named.as-returned.out`); the coordinator's multisets on Z_8505, each counted here from the definition, the total asserted equal to the coordinator's, every column of its row asserted):

''' + block('a-named.out') + '''

*Lemma L213 (i)* (`tests24.py l213i`; `a-l213i-1.out`; ''' + times('a-l213i-1') + '''):

''' + block('a-l213i-1.out') + '''

*Lemma L213 (ii)* (`tests24.py l213`; `a-l213-1.out`; ''' + times('a-l213-1') + '''):

''' + block('a-l213-1.out') + '''

*Lemma L195 and Remark L195′* (`tests24.py l195`; `a-l195-1.out`; ''' + times('a-l195-1') + '''):

''' + block('a-l195-1.out') + '''

*Lemma L996* (`tests24.py l996`, two runs; `a-l996-1.out`, `a-l996-2.out`; ''' + times('a-l996-1') + '''; ''' + times('a-l996-2') + '''):

''' + block('a-l996-1.out') + '\n' + block('a-l996-2.out') + '''

*The row (18,4,2)* (`r1842.py named`, output `a-r1842-named.out`; made again after the reports for its times, ''' + times('a-r1842-named') + '''; the same lines: the best multiset of pairs known, on Z_8505 and lifted to Z_42525 and Z_59535, checked in full):

''' + block('a-r1842-named.out') + '''

*The row (18,4,2) with single elements and a second level of 5 and of 7* (`r1842.py scan`: complete scans of one neighbourhood of the best multiset of pairs, lifted to Z_42525 = Z_(3^5·5^2·7) and to Z_59535 = Z_(3^5·5·7^2): one pair is replaced by two single elements, one of them moved in one digit of one prime; `a-scan-25.out`, `a-scan-49.out`; ''' + times('a-scan-25') + '''; ''' + times('a-scan-49') + '''):

''' + block('a-scan-25.out') + '\n' + block('a-scan-49.out') + '''

*Whole pairs in the new digits* (`scanpair.py MOD new`: one whole pair, or the four equal elements of the class of four, moved in one digit that Z_8505 does not have: the second digit of 5 on Z_42525, the second digit of 7 on Z_59535; ''' + '; '.join('`%s`: %s' % (f, times(f[:-4])) for f in sorted(glob.glob('a-pscan-*.out'))) + '''):

''' + '\n'.join(block(f) for f in sorted(glob.glob('a-pscan-*.out'))) + '''

*The row (18,4,2) from W18's class with |Z(C)| = 8468* (`r1842.py seed`: climbs with moves of single elements; `a-seed-1.out`, `a-seed-2.out`; ''' + times('a-seed-1') + '''; ''' + times('a-seed-2') + '''):

''' + block('a-seed-1.out') + '\n' + block('a-seed-2.out') + '''

*Remark X24, Remark L996′ and the count from below* (`exact_rows.py`, output `a-exact.out`; ''' + times('a-exact') + '''), whole:

''' + block('a-exact.out') + '''

*The map's guessed bound 259 for its own way to L996* (`guess259.py`, output `a-guess.out`; ''' + times('a-guess') + '''), whole:

''' + block('a-guess.out') + '''

*AFTER THE REPORTS: recounts of what the referees drew, and the counts that their changes ask for* (`after_ref.py`, output `a-after.out`; ''' + times('a-after') + '''; this is the run made alone after the correction; in its line (2) the classes "modulo 7" are printed for a multiset on Z_15, where they mean nothing: the program prints them whatever the modulus), whole:

''' + block('a-after.out') + '''

*AFTER THE SECOND LOOKS: the three rows of T14 and T16 against the rule; the two quotations cut out of their files by program; the multiset of twenty-one elements with 2050 that referee t24b wrote out in its second report (that referee's multiset, recounted here); referee t24a's arithmetic with the numbers of T22's Remark B as they were returned there* (`last_ref.py`, output `a-last.out`; ''' + times('a-last') + '''), whole:

''' + block('a-last.out') + '\n')
extra = 'part3_tail.md'
if os.path.exists(extra): out.append(open(extra).read())
open('part3.md', 'w').write('\n'.join(out))
print('part3.md written: %d characters' % len('\n'.join(out)))
