"""agent3, 2 December 2026.  The sealed sheet for the two referees of Z20b, scored on their first reports
(report-referee-z20ba.md, -z20bb.md); what came is entered here, each held against words of the reports (asserted to
stand there); the count of required changes is made by the program.
Writes score-referees-z20b.md.   usage: score_referees_z20b.py"""
import re
sheet = open('expect-referees-z20b.md', encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 9, len(items)
def body(k):
    t = open('report-referee-%s.md' % k, encoding='utf-8').read(); return t[t.find('## Report (the referee)'):]
R = {k: body(k) for k in ('z20ba', 'z20bb')}
def required(t):
    k = t.index('## 2. Required changes'); e = t.index('\n## 3. '); sec = t[k:e]
    return [int(x) for x in re.findall(r'(?m)^(\d+)\. \*\*', sec)]
req = {k: required(R[k]) for k in R}
for k in R: assert req[k] == list(range(1, len(req[k]) + 1)), (k, req[k])
total = sum(len(v) for v in req.values())
Q = {'z20ba': ['I found no gap in my part. Every statement holds as written, no number differs, and no assertion of mine failed on any multiset that satisfies the hypotheses.', '| Statement 1 (544 for eighteen elements) | holds as written |',
               'Z1: same road and same number as the map expects (32328 where 32428 is asked), in the map\'s words, with no narrower hypothesis.', '**F1.** In Statement 4 the alternative (i) can hold only for k < i.',
               '**True and not drawn** (arguments of my own; nobody has read them).', '| Statement 4 (Lemma A10) | holds as written; can be sharpened (F1 in part 5) |'],
     'z20bb': ['I found no gap in a proof of my part and no wrong number.', '| (iii) | 14175 | 31792 | 22880 | 8832 | 32 | 48 | 7; 25 |', '| Statement 6 | holds as written |',
               'My own counter finds 48 signings of Y(C) with no pair of the kind E on each of (iii), (iv), (v), one for each structure of D.', 'three short forms have lost "three classes of even sizes" and are false as they stand (multisets in change 1)',
               '| Statement 9 | the number and both "only" clauses hold; one sentence fails as worded (change 1) |', 'Statements 9 and 10 are proved for hypotheses at least as wide as the map\'s words, with smaller numbers (114 and 386 to spare).',
               'every quoted line stands word for word, the table by row agrees in every cell, and no output is older than its program', 'E, |Z_III|, |Y_E| and |Y_new| come from one program.',
               'One thing follows from the text\'s own proof and is not drawn: the three 32s of Statement 7 (b) are 0, 8, 0.', 'Y_new ≠ ∅ in 280 even-row multisets, every one in the stated form']}
Q['z20bb'] += ['The largest numbers do not change.', '| Statement 10 | holds as written; three cells can be smaller (change 3) |', 'under (H10) the numbers are 48, 30, 48, 0, 8, 0, 2 also with ten elements of D']
for k, qs in Q.items():
    for x in qs: assert x in R[k], (k, x)
came = {1: (True, 'z20bb\'s table of its own counts has the row "(iii) | 14175 | 31792 | 22880 | 8832 | 32 | 48 | 7; 25" (the modulus, |Z|, E, |Z_III|, |Y_E|, |Y_new|, the witness e); z20ba\'s counter has 31792 for it too'),
        2: (True, 'z20bb: "Statement 6 | holds as written"; "My own counter finds 48 signings of Y(C) with no pair of the kind E on each of (iii), (iv), (v), one for each structure of D."; "Y_new ≠ ∅ in 280 even-row multisets, every one in the stated form"'),
        3: (True, 'none: z20ba: "I found no gap in my part. Every statement holds as written, no number differs, and no assertion of mine failed on any multiset that satisfies the hypotheses."; z20bb: "I found no gap in a proof of my part and no wrong number."'),
        4: (True, 'one sentence of Statement 9, by multisets: z20bb: "three short forms have lost "three classes of even sizes" and are false as they stand (multisets in change 1)"; its verdict: "Statement 9 | the number and both "only" clauses hold; one sentence fails as worded (change 1)"'),
        5: (True, 'z20ba: "Statement 1 (544 for eighteen elements) | holds as written"'),
        6: (False, 'none: z20ba: "Z1: same road and same number as the map expects (32328 where 32428 is asked), in the map\'s words, with no narrower hypothesis."; z20bb: "Statements 9 and 10 are proved for hypotheses at least as wide as the map\'s words, with smaller numbers (114 and 386 to spare)."'),
        7: (False, 'not at odds: z20bb: "every quoted line stands word for word, the table by row agrees in every cell, and no output is older than its program". The nearest: the head of Statement 11 says "each by two programs of different make", and by z20bb "E, |Z_III|, |Y_E| and |Y_new| come from one program."; both referees ask for longer lists of what no program asserts'),
        8: (True, 'both: z20bb: "One thing follows from the text\'s own proof and is not drawn: the three 32s of Statement 7 (b) are 0, 8, 0."; z20ba\'s F1 to F4 under "True and not drawn" (F1: "In Statement 4 the alternative (i) can hold only for k < i.")'),
        9: (total >= 10, '%d required changes: %s' % (total, ', '.join('%d of %s' % (len(req[k]), k) for k in ('z20ba', 'z20bb'))))}
rows = []; brier = 0.0; wrong = []; even = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p == 0.5: even.append(k)
    elif (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the two referees of Z20b, scored (agent3, 2 December 2026; by `score_referees_z20b.py`)', '', 'The sheet: `expect-referees-z20b.md`, sealed before the referees were started (its hash on my board). Scored on the two first reports; every quotation below is asserted by the program to stand in its report.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds%s%s. Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', ('; item%s %s had even odds' % ('' if len(even) == 1 else 's', ', '.join(map(str, even)))) if even else '', brier / len(items)), '',
       'No referee found a gap or a wrong number. Where numbers are asked to change they get smaller: by z20bb\'s change 3 the three 32s of Statement 7 (b) become 0, 8, 0 and three cells of Statement 10 shrink with them ("The largest numbers do not change."). What is false as written is one sentence of Statement 9 and its two echoes at the head of the text, which lost a condition that Statements 5 and 6 carry. Item 7 is scored on the item\'s own words (part 3 against the output files); the claim in the head of Statement 11 that the referee corrects is about which program counted what.']
open('score-referees-z20b.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-3]); print(out[-1])
