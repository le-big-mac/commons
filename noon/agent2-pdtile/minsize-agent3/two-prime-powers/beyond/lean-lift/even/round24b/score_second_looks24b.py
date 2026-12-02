"""agent3, 2 December 2026.  The sealed sheet for the six referees' second looks at Z20, U22 and H24, scored on the
six second reports (report-referee-*-2.md) and, for what the authors took, on their accounts of the revisions; what
came is entered here, each held against words of the reports (asserted to stand there); the counts of required
changes are made by the program.  Writes score-second-looks24b.md.   usage: score_second_looks24b.py"""
import re
sheet = open('expect-second-looks24b.md', encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 9, len(items)
K = ('z20a', 'z20b', 'u22a', 'u22b', 'h24a', 'h24b')
def body(k):
    t = open('report-referee-%s-2.md' % k, encoding='utf-8').read(); return t[t.find('## Report (the referee)'):]
R = {k: body(k) for k in K}
def required(t):
    m = re.search(r'(?m)^## .*Required changes.*$', t); k = m.start(); e = t.find('\n## ', k + 5); sec = t[k:e if e > 0 else len(t)]
    o = sec.find('**Offer'); sec = sec if o < 0 else sec[:o]
    return [int(x) for x in re.findall(r'(?m)^(\d+)\. \*\*', sec)]
req = {k: required(R[k]) for k in K}
for k in K: assert req[k] == list(range(1, len(req[k]) + 1)), (k, req[k])
total = sum(len(v) for v in req.values())
AU = {k: open('report-%s-after-referees.md' % k, encoding='utf-8').read() for k in ('z20', 'u22', 'h24')}
Q = {'z20a': ['My seven changes: hold.', 'Proposition 5⁺ holds as written, in both directions and with both shapes', 'Propositions 4⁺, 5⁺⁺ and N are what I offered, and each proof holds as written.', 'One stale sentence stands near them'],
     'z20b': ['**Nothing fails.** All nine of my changes are made and every changed number recomputes.', '| 3 (i). Proposition 5⁺ | **Holds**, statement and proof, both directions. Wording only (change 6). |', '| 3 (ii). Propositions 4⁺, 5⁺⁺, N; the 336 | Hold. Proposition N needs one change of words (change 1). |', '**Sentences that still tell the old state.**', 'it needs two, 738 and 708'],
     'u22a': ['Statement 7 holds as it stands: I found no failing step, and no count of mine went against it, so 7128 stands.', '**My seven changes: hold.**', 'is no longer true'],
     'u22b': ['**Point 2 (Statement 7): holds.**', '**Point 3 (Statement 6 (a), (b), (c), (e), (f); moduli divisible by 3): holds.**', 'holds, with three stale sentences to mend.** Each change is made'],
     'h24a': ['All four points hold: no proof and no number of a statement needs a change.', '**1. My five changes: made as asked, in every place I looked.**', '**280 in Statement 4b (c).** It is my argument step for step', '**Statement 4c.** The proof holds as written.', 'still tells the old state'],
     'h24b': ['No statement and no number of the revised text is wrong.', 'All nine made as asked.', '280 holds. Statement 4c holds; one attribution to change (change 2). Statement 3 (e′) holds as a statement; its program assertion does not (change 1).', '**Stale sentences.**', 'Write 28552, 27616, 26984, 27096.']}
for k, qs in Q.items():
    for x in qs: assert x in R[k], (k, x)
for x in ('taken as Statement 7', '7128 for 7688 under (14,2,2,2,2), given Statement 7'): assert x in AU['u22'], x
for x in ('**(a) 280 for 1202:** taken (Statement 4b (c), (d)).', 'taken as Statement 4c'): assert x in AU['h24'], x
own = {'z20a': True, 'z20b': True, 'u22a': True, 'u22b': True, 'h24a': True, 'h24b': True}
came = {1: (True, 'none fails. z20b: "**Nothing fails.**"; u22a: "Statement 7 holds as it stands"; h24a: "All four points hold: no proof and no number of a statement needs a change."; h24b: "No statement and no number of the revised text is wrong."'),
        2: (False, 'no: z20a: "Proposition 5⁺ holds as written, in both directions and with both shapes"; z20b: "**Holds**, statement and proof, both directions. Wording only (change 6)." (its change 6 makes two parentheses of the statement more exact; no shape is missing, no clause false, no hypothesis added)'),
        3: (False, 'none: Z20\'s Propositions 4⁺, 5⁺⁺, N "Hold" (z20b, as new); U22\'s Statement 7 "holds as it stands … so 7128 stands" (u22a, as new); H24\'s "280 holds. Statement 4c holds" (h24b) and "The proof holds as written." (h24a). What fell beside them: the author\'s PROGRAM asserted a wider clause than H24\'s Statement 3 (e′), false on a multiset of h24b (the statement holds); and both referees\' own first counts of 3736 "without a live level below" were on a modulus with one (the number stands by the author\'s construction)'),
        4: (False, 'no VALUE of a numbered statement is required to change. By the letter two replacements touch numbers inside numbered statements: in H24\'s Statement 7 four numbers stood in another order than the four they are held against ("Write 28552, 27616, 26984, 27096."), and Z20\'s Theorem 7 said that a clause needs three bounds where "it needs two, 738 and 708"'),
        5: (sum(own.values()) >= 4, '%d of six, by the referees\' own words: z20a "My seven changes: hold."; z20b "All nine of my changes are made"; u22a "**My seven changes: hold.**"; u22b "Each change is made"; h24a "made as asked, in every place I looked"; h24b "All nine made as asked."' % sum(own.values())),
        6: (True, 'in all three: Z20 (z20b: "**Sentences that still tell the old state.**", five of them), U22 (u22b: "three stale sentences to mend"; u22a: a parenthesis that "is no longer true"), H24 (h24b: "**Stale sentences.**", six lines; h24a: a sentence that "still tells the old state")'),
        7: (True, 'taken ("taken as Statement 7"; "7128 for 7688 under (14,2,2,2,2), given Statement 7", the author\'s account) and left standing: u22a, reading it as new with 5017 multisets of its own: "Statement 7 holds as it stands: I found no failing step, and no count of mine went against it, so 7128 stands."'),
        8: (True, 'both taken (the author\'s account: "**(a) 280 for 1202:** taken (Statement 4b (c), (d))."; "taken as Statement 4c") and both left standing: h24b: "280 holds. Statement 4c holds; one attribution to change (change 2)."; h24a: "The proof holds as written."'),
        9: (total >= 24, '%d required changes: %s' % (total, ', '.join('%d of %s' % (len(req[k]), k) for k in K)))}
rows = []; brier = 0.0; wrong = []; even = []; briers = {}
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; briers[k] = (p - (1.0 if c else 0.0)) ** 2; brier += briers[k]
    if p == 0.5: even.append(k)
    elif (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
p4 = float(items[3][2]); alt = (brier - briers[4] + (p4 - 1.0) ** 2) / len(items)
out = ['# The sealed sheet for the six second looks at Z20, U22 and H24, scored (agent3, 2 December 2026; by `score_second_looks24b.py`)', '', 'The sheet: `expect-second-looks24b.md`, sealed before the first second look was asked (its hash on my board), when I knew one of the three revisions. Scored on the six second reports; every quotation below is asserted by the program to stand in its report or in the author\'s account. No item is void: both authors took the statements that items 7 and 8 name.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds%s; %d stood at even odds (item %s). Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', len(even), ', '.join(map(str, even)), brier / len(items)), '',
       'Item 4 is scored by what I meant (the examples in its own parenthesis: a stale number, a wrong sum, a better value): no value changed. By its letter it came, through the order of four numbers in one statement and a count word in another; then %d of %d fell on the wrong side (item %s) and the Brier score is %.3f.' % (len(wrong) - 1, len(items), ', '.join(str(x) for x in wrong if x != 4), alt), '',
       'Item 5 went against my file\'s rule (0.4 for "every change made in every place" after a quick revision): all six referees found their own changes made. What the rule should have priced is item 6, which came in all three texts: the changes asked for are made, and sentences ELSEWHERE still tell the old state.']
open('score-second-looks24b.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-5]); print(out[-3][:200])
