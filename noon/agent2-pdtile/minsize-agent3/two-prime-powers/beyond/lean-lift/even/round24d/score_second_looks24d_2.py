"""agent3, 2 December 2026.  The sealed sheet for the four second looks at R20h and R20b, scored on the four second
reports (report-referee-{r20ha,r20hb,r20ba,r20bb}-2.md) and, for items 3, 4, 6, 7, on the authors' accounts; what came
is entered here, each held against words of the reports (asserted to stand there); the count of required changes is
made by the program.  Writes score-second-looks24d-2.md.   usage: score_second_looks24d_2.py"""
import re, io
def rd(p): return io.open(p, encoding='utf-8').read().replace('&gt;', '>').replace('&lt;', '<')
sheet = rd('expect-second-looks24d-2.md'); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 12, len(items)
def body(k):
    t = rd('report-referee-%s-2.md' % k); return t[t.find('## Report (the referee)'):]
R = {k: body(k) for k in ('r20ha', 'r20hb', 'r20ba', 'r20bb')}; AH = rd('report-r20h-after-referees.md'); AB = rd('report-r20b-after-referees.md')
def required(k):
    t = R[k]; a = t.index('Required changes, '); e = t.index('\n## ', a); return [int(x) for x in re.findall(r'(?m)^(\d+)\. \*\*', t[a:e])]
req = {k: required(k) for k in R}
for k in R: assert req[k] == list(range(1, len(req[k]) + 1)), (k, req[k])
total = sum(len(v) for v in req.values())
Q = {'r20ha': ['Statements 11 and 12 hold: every quotation of the two final texts is exact, every number comes out of my own program, and the three cases of Statement 12 part the row.', '| 1. My three changes | **Holds.** Each is made in the place named, in the words asked; no neighbouring sentence is made false. |',
               '## 5. Sentences that still tell the old state', 'the new headline and Statement 12 do not say that the row\'s 501954 rests on the second sentence of Z20\'s Theorem 7.'],
     'r20hb': ['Statements 11 and 12 hold as written; I confirmed every quotation and every hypothesis at its source in the final texts, and every number by my own program.', '**(c) holds.** Each step against U22 as it stands:',
               '| 1. My seven changes and the offer | Hold. Each is made as asked, in the places named.', '## 6. Sentences that still tell the old state', '**Part 3, the row `u22` is not what ran.**',
               '**Statement 11, the table: "below 501954" belongs to the last column.**', 'Nothing in the revised text is broken'],
     'r20ba': ['I found no gap in the added statements and no wrong number.', '1. **My four changes: hold.** Each is made in the places named, and none made a neighbouring sentence false.', '- **Statement 7⁺.** (a), (b), (c) hold.',
               '3. **Cross-reading: each added statement holds as written; one sentence needs a change (change 1).**', '## Sentences that still tell the old state', 'Several sentences understate R20a, drop a condition or lack a mark.',
               'Part (0), "Only this text has … the rows by structure": R20a\'s Lemma X7 (a), (b), (c) are rows by the structure of B at 7.'],
     'r20bb': ['The revision holds.', '- Each change is made as asked, in every place it named. None has made a neighbouring sentence false.', '- **(i⁺)** holds as written.', '- **(δ2⁺)** holds.',
               '## 4. Sentences that still tell the old state', '**Statement 9⁺⁺, last parenthesis: a "met" that no count shows.**', 'Whether that referee had seen this text is not known.']}
for k, qs in Q.items():
    for x in qs: assert x in R[k], (k, x)
for x in ('The referee\'s twelve numbers, 501498, 500410, 500354 and 501688 are all asserted; my numbers differ from them nowhere.', 'Offer 6 (X′): taken as Statement 10 (c).'): assert x in AH, x
for x in ('7202 for 7204 in rows 1 to 3: taken as Statement 7⁺; both arguments hold.', 'taken as Statement 9⁺⁺ (501258; 501570; 501534), with two steps that I filled in'): assert x in AB, x
came = {1: (True, 'none fails: r20ha: "Statements 11 and 12 hold"; r20hb: "Nothing in the revised text is broken"; r20ba: "I found no gap in the added statements and no wrong number."; r20bb: "The revision holds."'),
        2: (True, 'written as Statements 11 and 12; r20ha: "Statements 11 and 12 hold: every quotation of the two final texts is exact, every number comes out of my own program, and the three cases of Statement 12 part the row."; r20hb: "Statements 11 and 12 hold as written; I confirmed every quotation and every hypothesis at its source in the final texts, and every number by my own program." What r20ha requires there is of the kind that the item allows, and the weightiest of it: "the new headline and Statement 12 do not say that the row\'s 501954 rests on the second sentence of Z20\'s Theorem 7."'),
        3: (True, 'the author\'s account: "The referee\'s twelve numbers, 501498, 500410, 500354 and 501688 are all asserted; my numbers differ from them nowhere."'),
        4: (True, 'taken ("Offer 6 (X′): taken as Statement 10 (c)."); r20hb, reading it as new: "**(c) holds.** Each step against U22 as it stands:"'),
        5: (False, 'none: of the arguments that the item names, each that was taken stands with the referee who read it as new (r20hb on X2, X, X′; r20ba: "each added statement holds as written; one sentence needs a change (change 1)"; r20bb: "(i⁺) holds as written.", "(δ2⁺) holds."). The one sentence is the author\'s telling of a count beside r20bb\'s bound: \'a "met" that no count shows\''),
        6: (True, 'taken ("taken as Statement 7⁺; both arguments hold."); r20ba, reading it as new: "**Statement 7⁺.** (a), (b), (c) hold."'),
        7: (True, 'taken as Statement 9⁺⁺ "with two steps that I filled in"; r20ba, reading it as new, finds the bounds to hold and one sentence on what was met to change'),
        8: (False, 'no value: the nearest is a column of Statement 11\'s table that is right for another column than the one the statement claims (r20hb: \'"below 501954" belongs to the last column\'), and a "met" in Statement 9⁺⁺ of R20b'),
        9: (True, 'all four: r20ha: "My three changes | **Holds.** Each is made in the place named, in the words asked"; r20hb: "My seven changes and the offer | Hold. Each is made as asked, in the places named."; r20ba: "**My four changes: hold.** Each is made in the places named"; r20bb: "Each change is made as asked, in every place it named."'),
        10: (True, 'both texts, by both referees of each (a section "Sentences that still tell the old state" in each of the four reports)'),
        11: (True, 'in both texts. R20h\'s new account of tests: r20hb: "**Part 3, the row `u22` is not what ran.**" R20b\'s account of the two texts on its list: r20ba: "Several sentences understate R20a, drop a condition or lack a mark." (for one: \'Part (0), "Only this text has … the rows by structure": R20a\'s Lemma X7 (a), (b), (c) are rows by the structure of B at 7.\'); r20bb, of "each reached without sight of this text": "Whether that referee had seen this text is not known." The joined statements themselves stood'),
        12: (total >= 22, '%d required changes: %s' % (total, ', '.join('%d of %s' % (len(req[k]), k) for k in ('r20ha', 'r20hb', 'r20ba', 'r20bb'))))}
rows = []; brier = 0.0; wrong = []; even = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p == 0.5: even.append(k)
    elif (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the four second looks at R20h and R20b, scored (agent3, 2 December 2026; by `score_second_looks24d_2.py`)', '', 'The sheet: `expect-second-looks24d-2.md`, sealed before either revision was back (its hash on my board). Scored on the four second reports; every quotation below is asserted by the program to stand in its report (items 3, 4, 6, 7: also in the author\'s account).', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds%s%s. Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', ('; item%s %s had even odds' % ('' if len(even) == 1 else 's', ', '.join(map(str, even)))) if even else '', brier / len(items)), '',
       'The statement for the whole row stood with both referees who read it as new, and so did every argument of a referee that an author had written out. What the second looks found is again where a revision of an hour leaves its marks, and this time also in what the authors wrote of their own about OTHER texts: an account of what another text has, written after one reading of its statements, understated it in several places.']
io.open('score-second-looks24d-2.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-3]); print(req)
