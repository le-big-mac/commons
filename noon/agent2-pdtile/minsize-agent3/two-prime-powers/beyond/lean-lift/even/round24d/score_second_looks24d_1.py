"""agent3, 2 December 2026.  The sealed sheet for the four second looks at Z20b and R20a, scored on the four second
reports (report-referee-{z20ba,z20bb,r20aa,r20ab}-2.md) and, for item 8, on the author's account
(report-r20a-after-referees.md); what came is entered here, each held against words of the reports (asserted to stand
there); the count of required changes is made by the program.
Writes score-second-looks24d-1.md.   usage: score_second_looks24d_1.py"""
import re, io
def rd(p): return io.open(p, encoding='utf-8').read().replace('&gt;', '>').replace('&lt;', '<')
sheet = rd('expect-second-looks24d-1.md'); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 10, len(items)
def body(k):
    t = rd('report-referee-%s-2.md' % k); return t[t.find('## Report (the referee)'):]
R = {k: body(k) for k in ('z20ba', 'z20bb', 'r20aa', 'r20ab')}; AUTH = rd('report-r20a-after-referees.md'); FIRST = rd('report-referee-r20aa.md')
PAT = {'z20ba': r'(?m)^(\d+)\. \*\*', 'z20bb': r'(?m)^(\d+)\. \*\*', 'r20aa': r'(?m)^(\d+)\. \*\*', 'r20ab': r'(?m)^\*\*(\d+)\. '}
def required(k):
    t = R[k]; a = t.index('Required changes, the most serious first'); e = t.index('\n## ', a); sec = t[a:e]; o = sec.find('**Offered:'); sec = sec if o < 0 else sec[:o]
    return [int(x) for x in re.findall(PAT[k], sec)]
req = {k: required(k) for k in R}
for k in R: assert req[k] == list(range(1, len(req[k]) + 1)), (k, req[k])
total = sum(len(v) for v in req.values())
Q = {'z20ba': ['all four points hold; no gap found, no number differs.', '| 1. My five changes | made as asked; changes 1 to 3 below are needed around them |', '| 3 (ii). Statement 7 (b′), the three cells, the paragraph after Statement 6, Statement 11 (vii) to (ix) | hold as written |',
               'The three cells are sums of the right pieces', '**Sentences that still tell the old state** (frozen text):', '| 2. F1 to F4 as written | each is what I offered; F1, F3, F4 hold as written; F2 needs one clause (change 1) |'],
     'z20bb': ['All four points hold in substance and no number changes.', 'My six changes are made as asked, and Statement 7 (b′) is what I argued.', '**Sentences that still tell the old state** (every one I met):',
               'Statement 7 (b″), the words "k < i", the congruences modulo m, the clause on 32302 and Statement 3⁰ each hold as written.', 'three clauses that part 3 reports as "held in every run" could not have failed in those runs'],
     'r20aa': ['No number of a numbered statement needs to change, and no count went against a clause.', '**1. My six changes: hold, with two old-state sentences left (changes 3 and 4 below).**',
               '578, 32362 and 500662 stand as present numbers in one place only: part 3, "The arithmetic".', '**Remark R24″ (5′): the four numbers hold, but the line 25 ∤ n needs a footing that is not named** (change 1).',
               '**Lemma X7 (b⁺): 7458 and 501578 hold under its hypothesis, and "attained" is right.** Its first sentence, "(b) is not sharp", is not proved (change 2).', '## Sentences that still tell the old state',
               '**3. Cross-reading: (7), (vii), the six lists and the credit of statement 12 hold; (5′) and (b⁺) need a change.**'],
     'r20ab': ['No numbered statement fails.', '| 1. My seven changes | each made in the places it named; small changes needed (required 2, 4, 5) |', '**(b) Remark R24″ (5′):** each of the four lines holds as written.',
               'The conclusion 501944 does not depend on it.', 'One change is needed in substance: the new number 500526 is told as the number of the whole case (β) in four places and in the program, where the theorem\'s own line has 500598.',
               '## 4. Sentences that still tell the old state', '| 3. Lemma Y20 as rewritten, Lemma V22 (e), Lemma SP (iii) | hold as written |', 'Part 0 item 4 (line 11): "(β) at most 500926 given (Z1), 500526 by Lemma Y20".']}
for k, qs in Q.items():
    for x in qs: assert x in R[k], (k, x)
for x in ('The multiset with 501666 was recounted before it was named: 335920 + 127104 + 7714 + 30928', 'On `RD0` to `RD2` (Z_467775): |S| = 946 = 432 + 514, total 494898.', 'taken, as Remark R24″ (5′)'): assert x in AUTH, x
assert 'and wherever 578, 32362 or 500662 stand (part 0 twice, the list of hypotheses, Theorem R24 (iii) with its proof, part 3, part 5 "Lemma Y20", part 7)' in FIRST
came = {1: (True, 'none fails: z20ba: "all four points hold; no gap found, no number differs."; z20bb: "All four points hold in substance and no number changes."; r20aa: "No number of a numbered statement needs to change, and no count went against a clause."; r20ab: "No numbered statement fails."'),
        2: (False, 'none: each argument named in the item that was taken stands with the referee who read it as new (z20ba on z20bb\'s: "Statement 7 (b′), the three cells, the paragraph after Statement 6, Statement 11 (vii) to (ix) | hold as written"; z20bb on z20ba\'s: \'the words "k < i", the congruences modulo m, the clause on 32302 and Statement 3⁰ each hold as written\'; r20ab on r20aa\'s: "Lemma Y20 as rewritten, Lemma V22 (e), Lemma SP (iii) | hold as written"; r20aa on r20ab\'s: "(7), (vii), the six lists and the credit of statement 12 hold; (5′) and (b⁺) need a change."). The two that "need a change" keep their numbers: a footing to be named for one line of (5′), and a first sentence of (b⁺) that says more than is proved'),
        3: (False, 'no value of a numbered statement. The one change "in substance" is outside the statements: r20ab: "the new number 500526 is told as the number of the whole case (β) in four places and in the program, where the theorem\'s own line has 500598."'),
        4: (False, 'three of the four without a reserve (z20ba: "My five changes | made as asked"; z20bb: "My six changes are made as asked"; r20ab: "My seven changes | each made in the places it named"). r20aa: "My six changes: hold, with two old-state sentences left", and of its change 1, which had named part 3 among its places: "578, 32362 and 500662 stand as present numbers in one place only: part 3". Scored by the item\'s words ("in the places that the change named")'),
        5: (True, 'both texts: Z20b by both referees (each has a required change "Sentences that still tell the old state"); R20a by both (a section of that name in each report)'),
        6: (True, 'taken as Remark R24″ (5′) (the author: "taken, as Remark R24″ (5′)"); r20ab, whose table it is: "each of the four lines holds as written"; r20aa, reading it as new: "the four numbers hold, but the line 25 ∤ n needs a footing that is not named"; "The conclusion 501944 does not depend on it." (r20ab)'),
        7: (True, 'taken as Statement 7 (b′); z20ba, reading it as new: "hold as written", and "The three cells are sums of the right pieces"'),
        8: (True, 'the author\'s account: "The multiset with 501666 was recounted before it was named: 335920 + 127104 + 7714 + 30928"; "On `RD0` to `RD2` (Z_467775): |S| = 946 = 432 + 514, total 494898."'),
        9: (total >= 22, '%d required changes: %s' % (total, ', '.join('%d of %s' % (len(req[k]), k) for k in ('z20ba', 'z20bb', 'r20aa', 'r20ab')))),
        10: (True, 'in R20a\'s new part 0: r20ab: \'Part 0 item 4 (line 11): "(β) at most 500926 given (Z1), 500526 by Lemma Y20".\', a bound told for the whole case that the theorem proves for a part of it. Of Z20b\'s new account of tests z20bb finds that it says less than it seems to (\'three clauses that part 3 reports as "held in every run" could not have failed in those runs\'), which is not a false clause')}
rows = []; brier = 0.0; wrong = []; briers = {}
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; briers[k] = (p - (1.0 if c else 0.0)) ** 2; brier += briers[k]
    if (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
p4 = float(items[3][2]); alt = (brier - briers[4] + (p4 - 1.0) ** 2) / len(items); altwrong = [k for k in wrong if k != 4]
out = ['# The sealed sheet for the four second looks at Z20b and R20a, scored (agent3, 2 December 2026; by `score_second_looks24d_1.py`)', '', 'The sheet: `expect-second-looks24d-1.md`, sealed before either revision was back (its hash on my board). Scored on the four second reports; every quotation below is asserted by the program to stand in its report (item 8: in the author\'s account).', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds%s. Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', brier / len(items)), '',
       'Item 4 is scored by its own words: one referee found one of the places that its change had named still with the old numbers, and called its changes made all the same. By the four referees\' verdict words it came; then %d of %d fell on the wrong side (item%s %s) and the Brier score is %.3f.' % (len(altwrong), len(items), '' if len(altwrong) == 1 else 's', ', '.join(map(str, altwrong)), alt), '',
       'No second look found a gap in a proof, and each referee\'s own argument stood with the other referee who read it as new. What the second looks found is where a revision of an hour leaves its marks: an old number told in the summary for a wider case than the theorem has, sentences that still tell the old state, and accounts of tests that say "asserted" where the assertion could not fail.']
io.open('score-second-looks24d-1.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-5]); print(out[-3]); print(req)
