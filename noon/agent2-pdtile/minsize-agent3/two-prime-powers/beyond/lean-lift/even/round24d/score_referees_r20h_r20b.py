"""agent3, 2 December 2026.  The sealed sheets for the referees of R20h and of R20b, scored on their first reports
(report-referee-{r20ha,r20hb,r20ba,r20bb}.md); what came is entered here, each held against words of the reports
(asserted to stand there); the counts of required changes are made by the program (items titled as offers are not
counted).  Writes score-referees-r20h.md and score-referees-r20b.md.   usage: score_referees_r20h_r20b.py"""
import re, io
def rd(p): return io.open(p, encoding='utf-8').read().replace('&gt;', '>').replace('&lt;', '<')
def body(k):
    t = rd('report-referee-%s.md' % k); return t[t.find('## Report (the referee)'):]
R = {k: body(k) for k in ('r20ha', 'r20hb', 'r20ba', 'r20bb')}
def sec2(t):
    m = re.search(r'(?m)^## 2\. .*$', t); e = t.index('\n## 3. ', m.end()); return t[m.end():e]
def required(k):
    s = sec2(R[k])
    for cut in ('**Offered', '**Offered, not required'):
        o = s.find(cut); s = s if o < 0 else s[:o]
    heads = re.findall(r'(?m)^(?:\*\*)?(\d+)\. (?:\*\*)?(.{0,12})', s)
    nums = [int(n) for n, h in heads if not h.startswith('Offer')]
    assert nums == list(range(1, len(nums) + 1)), (k, heads); return nums
req = {k: required(k) for k in R}; print({k: len(v) for k, v in req.items()})
def asserts(Q):
    for k, qs in Q.items():
        for x in qs: assert x in R[k], (k, x)
def write(name, sheetfile, n, came, tail, evens_ok=True):
    sheet = rd(sheetfile); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == n, len(items)
    rows = []; brier = 0.0; wrong = []; even = []
    for k, tt, odds in items:
        k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
        if p == 0.5: even.append(k)
        elif (p > 0.5) != c: wrong.append(k)
        rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
    line = '**Of %d expectations %d fell on the side that I had given less than even odds%s%s. Brier score %.3f.**' % (n, len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', ('; item%s %s had even odds' % ('' if len(even) == 1 else 's', ', '.join(map(str, even)))) if even else '', brier / n)
    out = ['# The sealed sheet for the two referees of %s, scored (agent3, 2 December 2026; by `score_referees_r20h_r20b.py`)' % name, '', 'The sheet: `%s`, sealed before the referees were started (its hash on my board). Between the sealing and their start I learnt the first reports on Z20b and R20a; the sheet was not changed. Scored on the two first reports; every quotation below is asserted by the program to stand in its report.' % sheetfile, '',
           '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', line, '', tail]
    io.open('score-referees-%s.md' % name.lower(), 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(name, line)
# ---------------- R20h
asserts({'r20hb': ['| Statement 5 (Theorem 1, both tables, the list of what each placement needs) | Holds as written, given what it names and Statements 2 and 3.', 'It reads the text\'s own tables and compares every cell. **Differences: 0.**',
                   '| The four placements (π1) to (π4) | Hold as written: complete and exclusive. |', '**(a) Are the hypotheses what the two texts claim?** Yes, with no narrower hypothesis and no larger number.',
                   '**No list other than (6,6,4,4,4) reaches 501954.**', '| Part 3 against the output files | The numbers are what the programs as they stand read from the files. Two record notes (change 4) and one gap in "what the tests cannot show" (change 5). |',
                   'I assumed the text wrong and did not break anything in my part.'],
         'r20ha': ['**I found no gap and no wrong number: Statements 1, 2, 3 (a) to (e) and 9 hold, and the claim against the map is real**', '| 3 (Lemma SP (II)): (a) to (e) | holds as written; two additions to "Given" (changes 2, 3) |',
                   '**The named multiset of `s5check.out`:** |S| = 3776, |S_5| = 3264, |S_1| = Q = 3136. These are the text\'s numbers.', 'Each clause the text uses is proved in R20a as returned', 'Nothing is missing.',
                   '**X′: in (π1), η is one-to-one on S and |S| ≤ p(s^(a)) + t″ + 514.**']})
th = sum(len(req[k]) for k in ('r20ha', 'r20hb'))
write('R20h', 'expect-referees-r20h.md', 10, {
 1: (True, 'r20hb: "Statement 5 (Theorem 1, both tables, the list of what each placement needs) | Holds as written, given what it names and Statements 2 and 3."; r20ha, on those statements: "I found no gap and no wrong number: Statements 1, 2, 3 (a) to (e) and 9 hold, and the claim against the map is real"'),
 2: (True, 'r20hb: "It reads the text\'s own tables and compares every cell. **Differences: 0.**"'),
 3: (False, 'none: r20hb: "The four placements (π1) to (π4) | Hold as written: complete and exclusive." (r20ha offers a smaller bound inside one placement, by an argument of its own: "X′: in (π1), η is one-to-one on S and |S| ≤ p(s^(a)) + t″ + 514.")'),
 4: (True, 'r20ha: "3 (Lemma SP (II)): (a) to (e) | holds as written; two additions to "Given" (changes 2, 3)"'),
 5: (True, 'r20ha: "**The named multiset of `s5check.out`:** |S| = 3776, |S_5| = 3264, |S_1| = Q = 3136. These are the text\'s numbers."'),
 6: (False, 'none: r20hb: "**(a) Are the hypotheses what the two texts claim?** Yes, with no narrower hypothesis and no larger number."; r20ha on (H): "Each clause the text uses is proved in R20a as returned" and "Nothing is missing."'),
 7: (True, 'r20hb: "**No list other than (6,6,4,4,4) reaches 501954.**" (its largest other total: 501624)'),
 8: (False, 'none: every verdict of the two reports is "holds"; the changes are standing lines, headline sentences that leave out one thing they are given, records and credits'),
 9: (False, 'not in a number: r20hb: "Part 3 against the output files | The numbers are what the programs as they stand read from the files. Two record notes (change 4) and one gap in "what the tests cannot show" (change 5)." (one family ran before a program\'s last correction, and part 3 does not say so)'),
 10: (th >= 10, '%d required changes: %s (items given as offers not counted)' % (th, ', '.join('%d of %s' % (len(req[k]), k) for k in ('r20ha', 'r20hb'))))},
 'No referee found a gap or a wrong number. What the referees add is sharper, not a repair: r20ha\'s three arguments of its own (one makes a placement with nothing to spare fall 288 below the record on this text\'s own footing), and r20hb\'s joining of the four texts.')
# ---------------- R20b
asserts({'r20bb': ['| 10 (Theorem R24) | Holds as written; every sum recomputes.', '| 9⁺ | Holds as written, (a), (b), (c). "Attained" is confirmed by my recount.', '| both pairs on one class of two | 501578 | 335920 | 7458 | 127400 | 30800 | 31850 | equal |',
                   '| 8 (Lemma P7) | Holds as written, including (★), (w), "j ≥ j_1" and the paragraph on the levels of 7.', 'No clause of one contradicts the other; no counted value lies above a bound of the other.',
                   '| 12 (Remark P24) | Holds; one table cell is worded too widely (change 5). |', 'I found no gap and no wrong number in my part.', '**2. Rows 1 to 3: 7202 for 7204, so 501450, 501322, 501202, each attained.**'],
         'r20ba': ['**Statement 13 (Remark Z1′): holds, given what it names**', 'Li + Lh = 178 + 432, 60 + 0, 72 + 0.', '**Statement 5 (Lemma F24): holds as written.**', 'I found no gap in my part.', 'one sentence of part (0) overstates by 72']})
tb = sum(len(req[k]) for k in ('r20ba', 'r20bb'))
write('R20b', 'expect-referees-r20b.md', 9, {
 1: (True, 'r20bb: "10 (Theorem R24) | Holds as written; every sum recomputes."'),
 2: (True, 'r20bb: \'9⁺ | Holds as written, (a), (b), (c). "Attained" is confirmed by my recount.\''),
 3: (True, 'r20bb\'s table of its own counts: "both pairs on one class of two | 501578 | 335920 | 7458 | 127400 | 30800 | 31850 | equal" (outside sum 0, T, S, W, N′, X_W, against the text)'),
 4: (True, 'r20bb: \'8 (Lemma P7) | Holds as written, including (★), (w), "j ≥ j_1" and the paragraph on the levels of 7.\''),
 5: (False, 'none: r20bb: "No clause of one contradicts the other; no counted value lies above a bound of the other."'),
 6: (False, 'none in a numbered statement: both reports have "holds" for every statement. The nearest: r20bb: "12 (Remark P24) | Holds; one table cell is worded too widely (change 5)."; and, outside the statements, r20ba: "one sentence of part (0) overstates by 72"'),
 7: (True, 'r20ba: "**Statement 13 (Remark Z1′): holds, given what it names**"'),
 8: (True, 'r20ba: "Li + Lh = 178 + 432, 60 + 0, 72 + 0." by a function of its own, and "**Statement 5 (Lemma F24): holds as written.**"'),
 9: (tb >= 12, '%d required changes: %s (offers not counted)' % (tb, ', '.join('%d of %s' % (len(req[k]), k) for k in ('r20ba', 'r20bb'))))},
 'No referee found a gap or a wrong number. One number is asked to come down by a referee\'s argument: 7202 for 7204 in three rows of the trade ("**2. Rows 1 to 3: 7202 for 7204, so 501450, 501322, 501202, each attained.**"), which is what the other text on the list has for the first of them. Item 9 went against me: the longest text of the round drew the fewest required changes.')
