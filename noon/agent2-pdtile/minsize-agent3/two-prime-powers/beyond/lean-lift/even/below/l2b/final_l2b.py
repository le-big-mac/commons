# final_l2b.py -- the last replacements: builds result.md from result.as-at-second-look.md after the three
# second reports.  Every replacement is asserted to match exactly once; every quotation of a final text or of a
# report is asserted to stand in its file (line breaks taken out); the numbers of fin_claims.out are asserted.
import re, os, time, hashlib

B = '/home/agent3/lean/lift-check/even/below/'
src = open('result.as-at-second-look.md').read()
assert hashlib.sha256(src.encode()).hexdigest().startswith('bac79fe2e6a52648')
lines = src.split('\n')


def flat(path):
    return open(path).read().replace('\n', ' ')


TXT = {'T200': flat(B + 't200/result.final.md'), 'N': flat(B + 'n1/result.final.md'), 'L1': flat(B + 'l1/result.final.md'),
       'ba2': flat(B + 'report-referee-l2ba-2.md'), 'bb2': flat(B + 'report-referee-l2bb-2.md'), 'bc2': flat(B + 'report-referee-l2bc-2.md'),
       'ba': flat(B + 'report-referee-l2ba.md'), 'bc': flat(B + 'report-referee-l2bc.md')}
NQ = [0]


def q(name, s):
    assert s in TXT[name], (name, s[:80])
    NQ[0] += 1
    return s


V2A = q('ba2', 'The revised text stands in my part. No clause of the theorem and no number of the proof has moved, and my five changes are made in the places named.')
V2B = q('bb2', 'The theorem and every number of the proof stand as at my first look. My four changes are made, and my findings are carried with the right numbers and the right standing.')
V2C = q('bc2', 'The revised text stands in my part. Every number the revision added comes out of my own program, and no clause or number of the proof has changed except the three rooms.')
q('ba2', "as if it were the author's"); q('bb2', 'holds line by line'); q('ba2', '20900 rows')
QT1 = q('T200', 'os(19) = 49036 = 16668 + 8·4046, os(21) = 184582 = 62838 + 8·15218')
QT2 = q('T200', '3538 ≤ 4654 and 13072 ≤ 17394')
QT3 = q('T200', 'os(r) = NU(r) + b(5)·b(r − 5) = NU(r) + 8·b(r − 5)')
QT2ND = q('T200', 'the text as revised (`result.as-at-second-look.md`) was read by the same two referees at short second looks, where the new line for NP°(m), the step (ii′) of the proof, stands with both, and neither required a number or a bound of a numbered statement to change')
QL2ND = q('L1', 'At short second looks the two referees required eight changes, none of them a number or a bound of a numbered statement')
QLC = q('L1', 'one classical fact that is taken and not proved: a power series may be differentiated term by term inside its interval of convergence')
QL3G = q('L1', "that the sums are |E| and the sum of (O6) is R's (O3), (O6), (R4)")
q('L1', '**Statement 4 (B4).** *Given: Statement 2 (b).*'); q('L1', '**Statement 1 (B1).** *Given: nothing but the definitions.*')
q('L1', "**Statement 2 (B2).** *Given: nothing but the definitions; Wallis' inequality is (a) and is proved.*")
QII = 'U(r)/M(r) ≤ 0.190110 + 0.8197/r for every odd r ≥ 201, and 0.190110 + 0.8196/r fails at r = 201'
assert TXT['L1'].count(QII) == 1 and TXT['L1'][:TXT['L1'].find('## 1.')].count(QII) == 1
q('N', 'the transfer of Lemma J (ii) and Lemma J′ of `kpairs/p2`')
assert 'inputs200.out' not in TXT['T200'] and 'inputs200.py' in TXT['T200']
for name, s in (('ba', "rows whose number differs from the author's `l2lib.py`: 0"), ('bc', 'agrees with mine in 3216 of 3216 (size, kind) cells'),
                ('ba', '1591044 comparisons; rises: 0'), ('ba', "I derived all eleven from R's rules and got the text's formulas"),
                ('bc', 'I re-derived the eleven family functions'), ('bb2', '280 border rows a size (2170 and 2190 at 30000 and 30001 in my wider run)'),
                ('bb2', '0.212804'), ('bc2', '0.212804'), ('bc2', '8991 of the 20150 rows'), ('bb2', 'above 0.6849 for six'),
                ('bc2', '21 stretches of twelve or more signs between quote marks'), ('bc2', 'Over the whole text I find 36 in a final text'),
                ('bc2', '0.214043 and 0.394055'), ('bb2', 'row (595,3,3) has the row\'s number 0.558618, above 11/20, and the number of (O6) 0.275957')):
    assert s in TXT[name], (name, s)
fc = open('fin_claims.out').read()
for s in ('b(10) = 292: 0', 'b(11) = 344: 0', 'b(12) = 1078: 0', 'b(13) = 1260: 0', 'b(14) = 4046: 1', 'b(15) = 4654: 1', 'b(16) = 15218: 1', 'b(17) = 17394: 1',
          "odd m from 201 to 601: 719689; with the row's number above 11/20: 201", 'small classes (3, 3): at 201 sizes, from 201 to 601',
          'the largest number of (O6) among them: 0.279034', '601, (595,3,3): row 0.558618; number of (O6) 0.275957',
          '1001, (995,3,3): row 0.557407', '10001, (9995,3,3): row 0.555772', '100001, (99995,3,3): row 0.555609',
          "rows 20150; the clause for (a, c, 1) gives less than the bound for S' alone in 8991",
          "m = 201: rows 50; largest exact NU + S' 0.202572; largest NU + 4NP(m-1) + NP(a+1)M(c) 0.235502; NU/M + 0.023338(3 + 2/m) 0.264586; chain holds at every row: True",
          "m = 601: rows 150; largest exact NU + S' 0.199679; largest NU + 4NP(m-1) + NP(a+1)M(c) 0.232295; NU/M + 0.023338(3 + 2/m) 0.261616; chain holds at every row: True",
          "m = 2001: rows 500; largest exact NU + S' 0.198680; largest NU + 4NP(m-1) + NP(a+1)M(c) 0.231258; NU/M + 0.023338(3 + 2/m) 0.260573; chain holds at every row: True",
          "m = 10001: rows 2500; largest exact NU + S' 0.198337; largest NU + 4NP(m-1) + NP(a+1)M(c) 0.230902; NU/M + 0.023338(3 + 2/m) 0.260214; chain holds at every row: True",
          "m = 100001: rows 7; largest exact NU + S' 0.198260; largest NU + 4NP(m-1) + NP(a+1)M(c) 0.230822; NU/M + 0.023338(3 + 2/m) 0.260133; chain holds at every row: True",
          "pairs 2600; above 0.6849: 6: ('L', 25) 0.698821, ('L', 27) 0.696758, ('L', 7) 0.692858, ('L', 29) 0.691015, ('L', 5) 0.690000, ('L', 31) 0.686743; above 0.69: 4",
          'even (201,13) 0.214043; (191,11) 0.212804; (201,11) 0.208647; odd (202,12) 0.394055; (190,12) 0.393916',
          '(99786,201,13) of 100000 by 0.000029; (99787,202,12) of 100001 by 0.000044', 'RESULT: fin_claims done'):
    assert s in fc, s
rv = open('revise_l2b.py').read()
NCALL = len(re.findall(r"(?<![A-Za-z_])q\('", rv))
assert NCALL == 38


def idx(prefix):
    k = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(k) == 1, (prefix, len(k))
    return k[0]


def rep_line(prefix, new):
    lines[idx(prefix)] = new


def app_line(prefix, add):
    i = idx(prefix)
    lines[i] = lines[i] + add


def sub(old, new):
    k = [i for i, l in enumerate(lines) if old in l]
    assert len(k) == 1 and lines[k[0]].count(old) == 1, (old[:70], len(k))
    lines[k[0]] = lines[k[0]].replace(old, new)


now = time.strftime('%H:%M UTC on %Y-%m-%d', time.gmtime())
first = time.strftime('%H:%M UTC on %Y-%m-%d', time.gmtime(os.path.getmtime('fin_claims.py')))
MARK = '*Added after the second looks, read by nobody'

# ---- title, head
sub('3 December 2026; revised after three referees\' reports)', '3 December 2026; final: revised after three referees\' reports and after their second looks)')
sub('without the transferred lemma (the numbers of every size up to 200', 'without the transfer of Lemma J (ii) and Lemma J′ of `kpairs/p2` (the numbers of every size up to 200')
sub('and what is taken was held against the final texts (part 9):', 'and what is taken was held against the final texts (part 9; L1\'s Statements 1 to 4 by the three referees, not by me):')
sub('have read the text as returned, a part each, and found no gap; this revision after their reports changes no clause of the theorem and no number of the proof (three rooms that were rounded up are rounded down now), and what it changes or adds has been read by nobody.**',
    'have read the text as returned, a part each, and found no gap, and at short second looks the text as revised, where it stands with all three; the revision after their reports changed no clause (a), (b), (c) of the theorem and no number of the proof (three rooms that were rounded up are rounded down now), and the last replacements, made after the second looks and marked where they stand, change none either and have been read by nobody.**')

# ---- part 0
i1 = idx('1. **The planner\'s Statement L holds in its wide form')
lines.insert(i1, r'''*Second looks, and the last replacements.* All three referees took a second look at the text as revised (frozen for them as `result.as-at-second-look.md`), each also reading as new what was made of the two others' findings. Referee l2ba, in its words: "''' + V2A + r'''" It held (G2) clause by clause against T200's final theorem, looked at its own hand estimate again line by line "as if it were the author's" and asserted each line on 20900 rows, and required four changes; by its word two come from its own first report. Referee l2bb, in its words: "''' + V2B + r'''" It formed test 9 again by its own rule functions (twenty single rows and two blocks of 900, equal to the text), read the other referee's hand estimate as new and found that it "holds line by line", and required six changes, all of wording. Referee l2bc, in its words: "''' + V2C + r'''" It formed every added number again, compared the text as returned and as revised by program (the three clause lines word for word), found the two limits of the rows that rise by its own arithmetic, and required three changes; one corrects a sentence of its own first report. None required a clause (a), (b), (c) of the theorem or a number of the proof to change. Each second look was short (by the coordinator's files the reports came back 8, 11 and 12 minutes after the referees were asked), and each report says at its end what was not read (among it: 3.1 by referees l2ba and l2bb, the list of 3.2 by referee l2bb, the unchanged lines by referee l2bc, and my revision programs but for their lines on quotations). The second reports are `../report-referee-l2ba-2.md`, `../report-referee-l2bb-2.md`, `../report-referee-l2bc-2.md`; the differences since those looks are `result.changes-after-second-looks.diff`. All required changes of the second reports are made (part 15). **What I changed after the second looks (the sentences of part 15's list and the lines marked "added after the second looks") has been read by nobody.**
''')
sub('with T200\'s table without the transferred lemma.', 'with T200\'s table without the transfer.')
sub('With N\'s number with the transferred lemma (0.011654)', 'With N\'s number with the transfer (0.011654)')
sub('take a number of (O6) and not the row\'s number (0.573902 for (597,3,1) of 601). For that the form of (O6) for three odd classes suffices',
    'take a number of (O6) and not the row\'s number (0.573902 for (597,3,1) of 601). ' + MARK + r''' (referee l2bb's finding, its second report, offered a; formed again by `fin_claims.py`):* the same is so of one kind of row of three odd classes of at least three, the rows (m − 6, 3, 3): at 601 the row (595,3,3) has the row's number 0.558618, above 11/20, and the number of (O6) 0.275957; among the 719689 rows of three odd classes of at least three of the odd sizes 201 to 601 the row's number is above 11/20 in exactly 201, the row (m − 6, 3, 3) of each of the 201 sizes, and their number of (O6) is at most 0.279034; at 1001, 10001 and 100001 the row (m − 6, 3, 3) is 0.557407, 0.555772 and 0.555609. So the bound 11/20 needs Remark O7 and the number of (O6) in the place of the row's number in rows of three odd classes, those with a class of one element included. Given: R's (O3), (O6); the numbers of 3.0. *Not reached:* the rows of three odd classes of the odd sizes above 601 other than these three single rows (for them the theorem needs, and 3.2 and 3.3 bound, the number of (O6) only). For the rows (a, c, 1) the form of (O6) for three odd classes suffices''')
app_line('5. **Tests** (part 5):', ' Added at the first revision: single rows of the two cases that rise with m, to 100001 (test 9).')
app_line('*Times* (by command):', ' The last replacements after the second looks: from %s (the stamp of their first program, `fin_claims.py`), put together at %s.' % (first, now))

# ---- part 1, (G2), (G3), (G4)
OLD1 = 'T200\'s text does not print the even ones; my program reads the seventeen from the line "T24 Given b" of `t200/inputs200.out`'
sub(OLD1, r'''T200's final text prints no list of the seventeen. Searched there as separate numbers (`fin_claims.out`), of the eight values of three or more digits it has four, each once and in passing: b(14) = 4046 and b(16) = 15218 in "''' + QT1 + r'''", b(15) = 4654 and b(17) = 17394 in "''' + QT2 + r'''"; 292, 344, 1078 and 1260 do not stand in it; the values below 100 cannot be told from other numbers by a search, and of them b(5) = 8 stands in "''' + QT3 + r'''". (This clause changed after the second looks, the three referees, each alone: as revised it read "T200's text does not print the even ones", which is untrue; the wording came from two of the first reports, and both referees take it back.) My program reads the seventeen from the line "T24 Given b" of `t200/inputs200.out`''')
sub('an output of T200\'s program that T200\'s text does not name.', 'an output of T200\'s program `inputs200.py`; T200\'s text names the program and not this output.')
sub('- *(G2) T200\'s Theorem T200 (I°), (a) and (b), with all that it is given', '- *(G2) T200\'s Theorem T200 (I°), (a), (b) and (c), with all that it is given')
sub('of which T200\'s text does not print the even ones (part 1 says where my program reads them).',
    'which T200\'s text does not print as a list (it has four of them in passing, b(14) = 4046, b(15) = 4654, b(16) = 15218, b(17) = 17394, and b(5) = 8 as a factor; part 1 has the places and says where my program reads the seventeen).')
sub('the forms of T200 as returned.)*', 'the forms of T200 as returned. Changed after the second looks: "(a), (b) and (c)" in the opening, because the body takes a line of (c); and the clause on what T200\'s text prints of the seventeen numbers, which as revised read "of which T200\'s text does not print the even ones".)*')
sub('its "Given" for (a) names sa\'s Lemma A1', 'its "Given" for (a) names, as its four numbered heads, sa\'s Lemma A1')
rep_line('- *(G4)', r'''- *(G4) L1's Statement 6 (ii): U(r)/M(r) ≤ 0.190110 + 0.85/r for every odd r ≥ 201; and L1's Statements 1 (a), (c), (d), 2 (b), (c), 3 (a), (b), (c), 4; each with what its "Given" names (Statement 6: "the definition of U(r) in R's Statement 3 (nothing of its proof); Statements 1, 2, 5", numbers by L1's programs, and, in the same "Given", "''' + QLC + r'''"; Statements 1 and 2: the definitions; Statement 3: also "''' + QL3G + r'''"; Statement 4: "Statement 2 (b)". The bracket is changed after the second looks, referee l2ba's change 1 and referee l2bb's change 6: as revised it had neither the classical fact nor what Statements 3 and 4 are given).*''')

# ---- 3.2, 3.3
sub('and so is ⌊NU(x+y)/2⌋ of the order (Z, Y), which does not rise. Every term left out',
    'and so is ⌊NU(x+y)/2⌋ of the order (Z, Y), which does not rise; in Oe (added after the second looks, referee l2ba\'s change 4; read by nobody) the row\'s number is the smaller of (R5) and the number of (O3) (odd a, c) or of (O4) (even a, c), and for os and odd c the smaller of the bound for S′ and (R5) − 2·C·C; the family takes (R5), or (R5) − 2·C·C, alone, and the other entry of each of these two minima is left out, whether it rises or not. Every term left out')
sub('so (P3) stands only together with (P1) and (P2), which give the hypothesis for the smaller sizes)',
    'so (P3) stands only inside the induction: the hypothesis for the smaller sizes is given by (P1) up to 602 and by (P2) with (P3) at the smaller sizes above 600; changed after the second looks, referees l2bb and l2bc)')
sub('`rev_claims.out`; referee l2bc\'s change 3.)', '`rev_claims.out`; referee l2bc\'s change 3. The output file and the program are unchanged.)')

# ---- tests
app_line('3. **The fall of the family functions**', ' (Added after the second looks: by their first reports referee l2ba ran the fall on 601 to 700 and on three windows up to 5004, 1591044 comparisons, and referee l2bc at every m from 601 to 700 and at single sizes up to 100001, with no rise; their runs, not formed again by me.)')
sub('for the cases of (f′) see test 8.', 'for the cases of (f′) see test 8. (Test 9, added at the first revision, has single rows and two blocks of rows beyond 10001.)')
sub('*Not exercised:* sizes above 10000; odd sizes (the cases of (O4′) were not counted apart).', '*Not exercised:* sizes above 10000; odd sizes (the cases of (O4′) were not counted apart). (Test 9 has single rows of both parities beyond.)')
sub('(its tables have the largest row of the case where it formed them)', '(beyond 3800 its tables have the largest of the border rows that it formed, by its second report 280 border rows a size, and 2170 and 2190 at 30000 and 30001 in a wider run; not the largest of the whole case)')
sub('the family (m − 214, 201, 13) tends to 0.214043 and the family (m − 214, 202, 12) to 0.394055.',
    'the family (m − 214, 201, 13) tends to 0.214043 and the family (m − 214, 202, 12) to 0.394055. ' + MARK + r''':* referee l2bc found the same two numbers by its own arithmetic (its second report), so two referees have them, each alone; and I formed the arithmetic again (`fin_claims.py`, `fin_claims.out`): with R(m, s) = 1, ū = 0.190110, (R6″) left out and the numbers of 3.0 without their integer parts, the rules give 0.214043 for the small classes (201, 13) and 0.394055 for (202, 12); 0.212804 for (191, 11), the family that my sentence as returned named (the reading of referees l2bb and l2bc, each alone, at their second looks), 0.208647 for (201, 11) and 0.393916 for (190, 12). My rows of 100000 and 100001 are above the first two numbers by 0.000029 and 0.000044 (referee l2bc's remark, formed again). Given: the rules as 3.2 forms them. *Not reached:* that the rows tend to these numbers; the arithmetic is at the limit values, the passage to the limit (that (R6″) is not the smaller in the end, R(m, s) → 1) is a reading by hand and no proof, and the theorem does not use it.''')

# ---- part 6, part 7
sub('which referee l2bb\'s rows contradict', 'which the rows formed do not bear out')
sub('L1\'s final Statement 6 (ii′) has the least constant of that form: "', 'L1\'s final text has the least constant of that form, in the words of its part 0 on its Statement 6 (ii′): "')
sub('With N\'s number with the transferred lemma, ν = 0.011654', 'With N\'s number with the transfer, ν = 0.011654')

# ---- part 8
sub('**I9\'s constant 0.6849 ("0.69")** holds only if both odd classes are above 200; for all sizes it is K3 = 0.776771 (part 0, item 2).',
    '**I9\'s constant 0.6849 ("0.69")** is derived with b ≤ (3/4)·M and os ≤ (11/20)·M for both odd classes, which is assured above 200 only; with a class of the table the plan\'s formula is above 0.69 for four of the 2600 pairs counted below; a constant that holds for all sizes is K3 = 0.776771 (part 0, item 2). (Sentence changed after the second looks, referees l2ba and l2bb, each alone: as revised it still read "holds only if both odd classes are above 200; for all sizes it is K3", the state before the count below.)')
sub('K3 is a constant that holds for all sizes, not the least: its three ratios are the largest of the table at three different sizes.',
    'K3 is a constant that holds for all sizes, not the least: two of its three ratios are the table\'s largest, 0.8 at 5 and 7 and 0.584457 at 25; the third is the 5/4 of the hypothesis, above the table\'s 1.249170 at 40 (changed after the second looks, referee l2bc\'s change 3: as revised "its three ratios are the largest of the table").')
sub('and the largest value is 0.698821; for two classes above 200 it is 0.683125:',
    'and the largest value is 0.698821 (' + MARK[1:] + ': referee l2bb\'s count at its second look, formed again by `fin_claims.py`: the formula is above 0.6849 for six pairs, these four and a class above 200 with one of 5 or 31 elements, where it is 0.69 exactly and 0.686743); for two classes above 200 it is 0.683125:')
sub('is not needed for V̄ (part 0, item 2; changed after referee l2ba\'s report, its change 2).',
    'is not needed for V̄ (part 0, item 2; changed after referee l2ba\'s report, its change 2). ' + MARK + ':* the rows (m − 6, 3, 3) of three classes of at least three take the number of (O6) as well (referee l2bb\'s finding; part 0, item 2, has the numbers).')
app_line('2. **O3 (os ≤ V̄)**', ' ' + MARK + r''' (referee l2bc's, its second report; formed again by `fin_claims.py`):* the estimate beside the exact number, as shares of M(m), at 201, 601, 2001, 10001 (every row of the kind) and 100001 (the seven rows with c ≤ 13): the largest exact NU(m) + S′ is 0.202572, 0.199679, 0.198680, 0.198337, 0.198260; the largest NU(m) + 4·NP(m−1) + NP(a+1)·M(c) is 0.235502, 0.232295, 0.231258, 0.230902, 0.230822; NU(m)/M(m) + 0.023338·(3 + 2/m) is 0.264586, 0.261616, 0.260573, 0.260214, 0.260133; the chain holds at every one of these rows. And the clause for (a, c, 1) gives less than the bound for S′ alone in 8991 of the 20150 rows of 201 to 601; so "as the clause for (a, c, 1) does", in part 0, is said of the row (597,3,1) and not of every row. Given: the estimate above, with all that it is given. *Not reached:* the rows of 100001 other than the seven; the table shows how far the estimate is above the exact number, it proves nothing more than the chain does.''')

# ---- part 9, part 10
sub('found no gap", and "what is changed or added after the second looks has been read by nobody".',
    'found no gap", "' + QT2ND + '", and "what is changed or added after the second looks has been read by nobody".')
sub('and found no gap", and "what is changed after the second looks', 'and found no gap", "' + QL2ND + '", and "what is changed after the second looks')
app_line('- **One level down**', r'''
- **What the count of quotations counts** (''' + MARK[1:] + r'''; referee l2bc's reading of my program, which is right). The "41 quotations asserted" of my account of the first revision is the number of strings that `revise_l2b.py` asserts to stand in a file: ''' + str(NCALL) + r''' calls of its function, one of them inside a loop over four name stems of N's "Given". Three of the 41 are the referees' verdicts, held against their reports; the others are held against the final texts of T200, N, L1, R and T24, and some of them are stems that this text does not print between quote marks. So it is not the count of part 9's quotations. By referee l2bc's count part 9 has 21 stretches of twelve or more signs between quote marks from a final text (T200 8, N 5, L1 8), and the whole text as revised 36, none missing in its source: its count, not formed again by me. At the last replacements `final_l2b.py` asserts its own strings in the same way.''')
app_line('- **The referees\', taken at this revision**', r'''
- **The referees', at their second looks** (each by its second report its own and unread; formed again by me where the text says so; read by nobody but its referee and me). Referee l2ba: that T200's final text has four single values of b and no list; the entries of Oe that the list of 3.2 lacked; that the bracket of (G4) was short by L1's classical fact. Referee l2bb: that T200's text has b(14), b(16), b(15), b(17) and b(5) in passing; that the rows of three odd classes of at least three, the row (595,3,3) of 601, need the number of (O6) too; the six pairs above 0.6849; the reading 0.212804 for the family (m − 202, 191, 11); what L1's Statements 3 and 4 are given. Referee l2bc: the hand estimate beside the exact number at five sizes; the 8991 rows; its own arithmetic for the two limits and for 0.212804 and 0.393916; how my count of 41 is made up; that one of K3's three ratios is not the table's. The three, each alone: that "T200's text does not print the even ones" is untrue; two, each alone: that the first sentence of part 8, item 1 told the old state, and that (P3) stands inside the induction and not with (P1) and (P2) alone.''')

# ---- part 11, 12, 13
sub('Tested on 601 to 660 only.', 'Tested by me on 601 to 660 only; by their first reports referee l2ba ran it on 601 to 700 and on three windows up to 5004 and referee l2bc on 601 to 700 and at single sizes up to 100001, with no rise (test 3).')
sub('which checks the formula at two sizes, not its derivation.', 'which checks the formula at two sizes, not its derivation; by their first reports referees l2ba and l2bc each derived the eleven functions again from R\'s rules and held them against their own integer rows at twelve sizes (test 2).')
sub('a rule misread in the same way by all would pass.', 'a rule misread in the same way by all would pass. Since then two more programs, written from R\'s words by referees l2ba and l2bc, agree with it, by their first reports: in every one of the 5932381 rows of 201 to 602 (l2ba: no row whose number differs) and in 3216 of 3216 (size, kind) cells of my output (l2bc).')
app_line('9. **Of what is added at this revision:**', '\n10. **Of the last replacements (read by nobody):** the rows (m − 6, 3, 3) are formed at every odd size from 201 to 601 and at three sizes beyond only; the numbers called limits are arithmetic at limit values and no proof; what T200\'s text has of the seventeen numbers is a search by program, right for the eight values of three or more digits only.')
sub('a second, independent program for the family functions (the integer rows are the check);', 'a second, independent program of my own for the family functions (the integer rows are the check; referees l2ba and l2bc each wrote one, by their reports);')
app_line('Programs: `l2lib.py`', ' *Added at the last replacements, after the second looks:* `fin_claims.py` with `fin_claims.out` (the look-ups and numbers), `fin_look.py`, `final_l2b.py` (builds this text from `result.as-at-second-look.md`, in the way of `revise_l2b.py`); `result.changes-after-second-looks.diff`, `result.final.sha256`.')

# ---- part 15
lines.append(r'''## 15. The second list: changes after the second looks

Every numbered change of the three second reports, with what I did; where two or three ask for the same thing it is made once. Each offered wording was looked up at its source first.

*Referee l2ba.*
1. ((G4), the bracket: L1's classical fact.) **Made word for word**, the quotation asserted in L1's final text.
2. ((G2) and part 1, "does not print the even ones".) **Made otherwise:** by my own search of T200's final text for each of the seventeen as a separate number: no list; 4046, 4654, 15218, 17394 once each, in the two sentences quoted; 292, 344, 1078, 1260 not; b(5) = 8 as a factor in one formula (referee l2bb's); the values below 100 cannot be told by a search. Also: T200's text names the program `inputs200.py`, not its output.
3. (Part 8 item 1, first sentence.) **Made otherwise:** the referee's sentence with "is assured above 200 only" for "holds above 200 only", and with the count of four pairs from referee l2bb's wording.
4. (3.2, the entries left out in Oe.) **Made otherwise:** the referee's sentence without its last clause, "the entries left out there do not rise", which I did not prove; the text says that the other entry of each minimum is left out "whether it rises or not", which is all the proof needs.

*Referee l2bb.*
1. ("does not print the even ones".) **Made** with l2ba's 2.
2. (Part 8 item 1, first sentence.) **Made** with l2ba's 3.
3. (Head: "no clause (a), (b), (c)".) **Made word for word.**
4. (3.3: (P3) inside the induction.) **Made**, in referee l2bc's wording of the same change.
5. ((G2), opening: "(a), (b) and (c)".) **Made word for word.**
6. ((G4): what L1's Statements 3 and 4 are given.) **Made otherwise:** with L1's own words quoted for Statement 3, in the place of the offered "also that its sums are R's".

*Referee l2bc.*
1. ("does not print the even ones".) **Made** with l2ba's 2.
2. (3.3.) **Made word for word.**
3. (Part 8 item 1: "its three ratios".) **Made word for word.**

*The sentences that still told the old state:* part 11 items 3, 5, 8, test 3, "Not exercised" in tests 5 and 8, "Not done" in part 12: each brought up to date, the referees' runs told as theirs, each looked up in their first reports. "The transferred lemma": now "the transfer" (of Lemma J (ii) and Lemma J′ of `kpairs/p2`, in the head), in the head, part 0 items 1 and 4 and part 7; the one place left quotes the sentence as returned. Part 0 item 2, "which holds above 200 only": left as returned (referee l2bb: loosely right).

*Offered, taken:* "names, as its four numbered heads" in (G3) (l2ba); T200's and L1's sentences on their second looks in part 9 (l2ba); who held L1's Statements 1 to 4, in the head (l2ba, l2bb); test 9 named in part 0 item 5 (l2ba); "which the rows formed do not bear out" in part 6 (l2bb); what its tables have beyond 3800 (l2bb); that the words of (ii′) stand in L1's part 0 (l2bc); that the output file is unchanged, in the note (l2bc). *Offered, not taken:* none.

*What the referees drew at the second looks* (each formed again or checked; each marked "read by nobody" where it stands): the rows (m − 6, 3, 3) and what the bound 11/20 needs (l2bb): part 0 item 2, part 8 item 2; the hand estimate beside the exact number at five sizes, and the 8991 rows (l2bc): part 8 item 2; the two limits by a second referee, with my own arithmetic, and 0.212804 (l2bc, l2bb): test 9; six pairs above 0.6849 (l2bb): part 8 item 1; what the count of 41 counts (l2bc): part 9.

*Numbers that changed after the second looks:* none of the theorem, none of the proof, none of the text as revised. *Numbers added:* 719689, 201, 0.558618, 0.275957, 0.279034, 0.557407, 0.555772, 0.555609 (the rows (m − 6, 3, 3)); the fifteen numbers of the table of the estimate, and 8991; six, 0.69 and 0.686743 (the pairs); 0.212804, 0.208647, 0.393916, 0.000029, 0.000044 (the limit arithmetic); 38, 21, 36 (the quotations); 20900, 280, 2170, 2190, 1591044, 3216 (the referees' own counts, named as theirs).

*What I could not do:* prove that the rows of test 9 tend to the numbers of the limit arithmetic; form the rows of three odd classes of every odd size above 601; count the quotations of part 9 myself.
''')

out = '\n'.join(lines)
assert 'does not print the even ones;' not in out
open('result.md', 'w').write(out)
h = hashlib.sha256(out.encode()).hexdigest()
open('result.final.sha256', 'w').write(h + '  result.md\n')
print('result.md written: %d words; %d strings asserted in their files; sha256 %s; put together at %s' % (len(out.split()), NQ[0], h, now))
