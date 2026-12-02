"""agent3, 1 December 2026.  The sealed sheet for the two referees of H24, scored on their first reports
(report-referee-h24a.md, -h24b.md); what came is entered here, each held against words of the reports (asserted to
stand there); the count of required changes is made by the program.
Writes score-referees-h24.md.   usage: score_referees_h24.py"""
import re
sheet = open('expect-referees-h24.md', encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 10, len(items)
def body(k):
    t = open('report-referee-%s.md' % k, encoding='utf-8').read(); return t[t.find('## Report (the referee)'):]
R = {k: body(k) for k in ('h24a', 'h24b')}
def required(t):
    k = t.index('## 2. Required changes'); e = t.index('\n## 3. '); sec = t[k:e]
    for cut in ('**Offers', '### True and not drawn'):
        o = sec.find(cut); sec = sec if o < 0 else sec[:o]
    return [int(x) for x in re.findall(r'(?m)^(\d+)\. \*\*', sec)]
req = {k: required(R[k]) for k in R}
for k in R: assert req[k] == list(range(1, len(req[k]) + 1)), (k, req[k])
total = sum(len(v) for v in req.values())
Q = {'h24b': ['Briefed to assume the text wrong, I found no gap in my part and no number that differs.', '| Statement 6 (a), (b) with the case list | hold as written, given Statements 1 to 4b', '661 structures; 145 multisets with an odd number outside.', 'By lemma hypotheses: 13, 61, 157, 1, 331, 7, 2, 89.', 'No structure falls under no lemma or under one whose hypothesis it does not meet.', '"The largest values of the two kinds are 9256 apart (26696 − 17440)" is wrong', 'One clause of Statement 7 is wrong as worded.', '| Statement 7 | holds with one change: the last clause (change 1) |', 'thirteen of the sixteen runs started before the last edits', '"Prime to 7: at most 15392" was asserted per multiset in no run.', 'the largest value of a multiset that is not heavy is 17440', 'If no level below i is live, |N′(B)| ≤ P(S) + 2056 ≤ 3736', 'no multiset has a value from 17441 to 22879', '**14072 = 12870 + 924 + 252 + 20 + 6 on Z_1616615**'],
     'h24a': ['I assumed the text wrong and did not break my part.', '| 4b (Lemma C5) | holds, with change 1; offer (a) sharpens its number |', 'Hence |X_j| ≤ 280, (d) reads 4352', 'So the crude 16252 is needed only when a level below i is live.', '**Offers (not required; my own arguments, read by nobody).**', 'The five statements hold and no number of my part changes.']}
for k, qs in Q.items():
    for x in qs: assert x in R[k], (k, x)
came = {1: (True, 'h24b: "Statement 6 (a), (b) with the case list | hold as written, given Statements 1 to 4b" and N24\'s lemmas; h24a: "The five statements hold and no number of my part changes."'),
        2: (True, 'h24b: "661 structures; 145 multisets with an odd number outside."; "By lemma hypotheses: 13, 61, 157, 1, 331, 7, 2, 89." (h24a\'s own table program gives the same)'),
        3: (False, 'none: h24b: "No structure falls under no lemma or under one whose hypothesis it does not meet."'),
        4: (False, 'none by a multiset, a count or an argument. The nearest: h24b: "One clause of Statement 7 is wrong as worded." (the sentence calls 26696 a largest value; it is the least of the thirteen heavy numbers; the numbers in its parenthesis are right), with the verdict "holds with one change: the last clause"'),
        5: (False, 'no required change: h24a: "4b (Lemma C5) | holds, with change 1; offer (a) sharpens its number"; the change is a "Given" line. Both referees OFFER 280 for the 1202 inside it ("Hence |X_j| ≤ 280, (d) reads 4352"), as arguments of their own that nobody has read'),
        6: (False, 'not for the case as a whole. Both referees, each alone, draw a conditional number: "If no level below i is live, |N′(B)| ≤ P(S) + 2056 ≤ 3736" (h24b); "So the crude 16252 is needed only when a level below i is live." (h24a)'),
        7: (False, 'none: h24b: "the largest value of a multiset that is not heavy is 17440", across 50 built multisets and 32915 from walks; h24a: 17889 built multisets, no assertion failed'),
        8: (True, 'h24b\'s change 3: "thirteen of the sixteen runs started before the last edits" of the three programs, and \'"Prime to 7: at most 15392" was asserted per multiset in no run.\''),
        9: (total >= 10, '%d required changes: %s' % (total, ', '.join('%d of %s' % (len(req[k]), k) for k in ('h24a', 'h24b')))),
        10: (True, 'both: h24b\'s items a to g under "True and not drawn" (among them: "no multiset has a value from 17441 to 22879"; a built multiset without a pure signing with "**14072 = 12870 + 924 + 252 + 20 + 6 on Z_1616615**", where the crude sum allows 14572); h24a\'s four offers')}
rows = []; brier = 0.0; wrong = []; briers = {}
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; briers[k] = (p - (1.0 if c else 0.0)) ** 2; brier += briers[k]
    if (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
p4 = float(items[3][2]); alt = (brier - briers[4] + (p4 - 1.0) ** 2) / len(items)
out = ['# The sealed sheet for the two referees of H24, scored (agent3, 1 December 2026; by `score_referees_h24.py`)', '', 'The sheet: `expect-referees-h24.md`, sealed before the referees were started (its hash on my board). Scored on the two first reports; every quotation below is asserted by the program to stand in its report.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds%s. Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', brier / len(items)), '',
       'Item 4 is scored as not come: the one sentence that a referee calls wrong is a slip of a word beside right numbers, which the item\'s own words leave out ("not only ... badly worded"). Read as a false clause it came; then %d of %d fell on the wrong side and the Brier score is %.3f.' % (len(wrong) - 1, len(items), alt), '',
       'No referee found a gap, and no number of a numbered statement is required to change. Items 5 and 6 are scored on what the first reports REQUIRE and prove for the whole case; what the two referees offer there (280 for 1202 in Statement 4b; 3736 for case C when no lower level of 5 is live), each alone and in the same form, goes to the author with the reports.']
open('score-referees-h24.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-5]); print(out[-3][:160])
