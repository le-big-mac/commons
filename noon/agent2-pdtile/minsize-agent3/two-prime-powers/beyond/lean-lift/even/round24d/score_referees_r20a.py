"""agent3, 2 December 2026.  The sealed sheet for the two referees of R20a, scored on their first reports
(report-referee-r20aa.md, -r20ab.md); what came is entered here, each held against words of the reports (asserted to
stand there); the count of required changes is made by the program.
Writes score-referees-r20a.md.   usage: score_referees_r20a.py"""
import re
sheet = open('expect-referees-r20a.md', encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 10, len(items)
def body(k):
    t = open('report-referee-%s.md' % k, encoding='utf-8').read(); return t[t.find('## Report (the referee)'):]
R = {k: body(k) for k in ('r20aa', 'r20ab')}
def required(t):
    k = t.index('## 2. Required changes'); e = t.index('\n## 3. '); sec = t[k:e]
    for cut in ('**Offers', '**Offered, not required'):
        o = sec.find(cut); sec = sec if o < 0 else sec[:o]
    return [int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. ', sec)]
req = {k: required(R[k]) for k in R}
for k in R: assert req[k] == list(range(1, len(req[k]) + 1)), (k, req[k])
total = sum(len(v) for v in req.values())
Q = {'r20aa': ['I assumed the text wrong and could not break statements 1 to 5.', '| 1. Proposition 1 | holds as written |', '| 2. Lemma I24 | (a), (a⁺), (b) hold as written; (c) holds, its "Given" lacks the standing (change 5) |',
               "**(b)** is U22's (H) clause for clause", 'Statement 10 (Lemma Y20) is true as worded but must change: its closing parenthesis is false and its number is 34 worse than its own sources give.',
               '| 10. Lemma Y20 | (a) holds as written; (b), (c) are true but hold with changes (change 1) |', '32328 needs |Y(C)| ≤ 544, not θ one-to-one.'],
     'r20ab': ['I assumed the text wrong and did not break a numbered statement of my part.', '| 11 | Theorem R24 | holds, every case with its sum, given what it says |', '| 7 | Lemma P7 (a), (b), (c) | holds as written;',
               '| 9 | Lemma X7 (a), (b), (c) | holds as written; "attained" is right;', 'My own counter gives 501954 = 335920 + 127392 + 7714 + 30928 for the brief\'s multiset, 501450 for Lemma X7 (c) on multisets of my own',
               'nothing above 501954 was met', 'The six clauses of statement 13 hold, but a seventh necessary condition is missing, and the structural clauses do not suffice (501666 on a multiset that has them).',
               "Statement 12 holds but is not the author's: it stands in R866 as Remark L1 with a sentence of Remark L2.", '| 13 | Remark R24″ | clauses (1) to (6) hold; one clause is missing and the last sentence is to be replaced (change 1); (5) lacks its "Given" (change 3) |']}
for k, qs in Q.items():
    for x in qs: assert x in R[k], (k, x)
came = {1: (True, 'r20ab: "Theorem R24 | holds, every case with its sum, given what it says"; r20aa on what the theorem takes from its part: "I assumed the text wrong and could not break statements 1 to 5."'),
        2: (True, 'r20aa: "1. Proposition 1 | holds as written"; "2. Lemma I24 | (a), (a⁺), (b) hold as written; (c) holds, its "Given" lacks the standing (change 5)"; and "(b) is U22\'s (H) clause for clause". Scored as come: the one thing not "as written" is the "Given" line of clause (c)'),
        3: (True, 'r20ab: "Lemma P7 (a), (b), (c) | holds as written"; its change there is the standing of the passage of Z20\'s proof that (a) reads'),
        4: (True, 'r20ab: "Lemma X7 (a), (b), (c) | holds as written; "attained" is right"; and it offers that (b) is not sharp (501578 for 501834)'),
        5: (True, 'one, by an argument: r20aa on statement 10 (c): "its closing parenthesis is false" ("32328 needs |Y(C)| ≤ 544, not θ one-to-one."); the bounds of the statement are true ("true as worded", "(b), (c) are true but hold with changes"). Nothing else: r20ab did "not break a numbered statement"'),
        6: (True, 'r20ab: "My own counter gives 501954 = 335920 + 127392 + 7714 + 30928 for the brief\'s multiset, 501450 for Lemma X7 (c) on multisets of my own"; r20aa\'s counter has the four pieces of the record too'),
        7: (False, 'none: r20ab: "nothing above 501954 was met"; r20aa: no assertion failed on 326 multisets of twenty-four elements'),
        8: (True, 'Remark R24″, by addition: r20ab: "The six clauses of statement 13 hold, but a seventh necessary condition is missing, and the structural clauses do not suffice (501666 on a multiset that has them)."; the closing sentence is to be replaced. No clause that stands is found false, the number and "a multiple of 467775" stand. Lemma III⁺ changes in credit only: "it stands in R866 as Remark L1 with a sentence of Remark L2"'),
        9: (True, 'r20aa: "10. Lemma Y20 | (a) holds as written; (b), (c) are true but hold with changes (change 1)": Z1 holds with 32362 and, by the sources that the lemma itself names, with 32328'),
        10: (total >= 12, '%d required changes: %s' % (total, ', '.join('%d of %s' % (len(req[k]), k) for k in ('r20aa', 'r20ab'))))}
rows = []; brier = 0.0; wrong = []; briers = {}
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; briers[k] = (p - (1.0 if c else 0.0)) ** 2; brier += briers[k]
    if (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
p5 = float(items[4][2]); p8 = float(items[7][2])
alt = (brier - briers[5] - briers[8] + p5 ** 2 + p8 ** 2) / len(items); altwrong = [k for k in wrong if k != 8] + [5]
out = ['# The sealed sheet for the two referees of R20a, scored (agent3, 2 December 2026; by `score_referees_r20a.py`)', '', 'The sheet: `expect-referees-r20a.md`, sealed before the referees were started (its hash on my board). Scored on the two first reports; every quotation below is asserted by the program to stand in its report.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds%s. Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', brier / len(items)), '',
       'Items 5 and 8 are scored as come on the wider reading of each: in item 5 the false thing is a parenthesis about what another number would need, inside a statement whose bounds are true; in item 8 the remark must change by a seventh clause and a new closing sentence, while each of its six clauses holds. Read narrowly (a false bound; a clause that stands found wrong) neither came; then %d of %d fell on the wrong side (item%s %s) and the Brier score is %.3f.' % (len(altwrong), len(items), '' if len(altwrong) == 1 else 's', ', '.join(map(str, sorted(altwrong))), alt), '',
       'No referee found a gap, and no number of a numbered statement is required to grow. What is required to shrink: Lemma Y20\'s 578 becomes 544 and its 32362 becomes 32328, by the sources that the lemma itself names (32328 is the number that the other role, Z20b, has, and that Z20\'s own last part already named), and with them the 500662 of Theorem R24 (iii) becomes 500526.']
for x in ('544 for 578, 32328 for 32362', '500662 becomes 335920 + 4·32328 + 4366 + 30928 = **500526**', 'Z20\'s part (7) reads'): assert x in R['r20aa'], x
open('score-referees-r20a.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-5]); print(out[-3]); print(out[-1])
