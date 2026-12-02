"""agent3, 2 December 2026.  The sealed sheet for the six second looks at R1266, R888 and R1086, scored on the six
second reports (and, for items 2 to 5 and 11, on the revised texts); every quotation is asserted to stand in its file.
Writes score-second-looks-three.md.   usage: score_second_looks_three.py"""
import re, io
from score_lib import rd
from score_lib2 import body2
K = ('r1266a', 'r1266b', 'r888a', 'r888b', 'r1086a', 'r1086b'); R = {k: body2(k) for k in K}
def cnt(k, start, stop, pat):
    t = R[k]; a = t.index(start); e = t.index(stop, a); n = [int(x) for x in re.findall(pat, t[a:e])]; assert n == list(range(1, len(n) + 1)), (k, n); return len(n)
N = {'r1266a': cnt('r1266a', '## 2. Required changes', '## 3. Counts', r'(?m)^(\d+)\. \*\*'), 'r1266b': cnt('r1266b', '## 2. Required changes', '## 3. My counts', r'(?m)^(\d+)\. \*\*'),
     'r888a': cnt('r888a', '## Required changes, the most serious first', '## Sentences that still tell the old state', r'(?m)^(\d+)\. \*\*'), 'r888b': cnt('r888b', '## 2. Required changes', '**Offered (mine, unread).**', r'(?m)^\*\*(\d+)\. '),
     'r1086a': cnt('r1086a', '## 2. Required changes', '## 3. Counts', r'(?m)^\*\*(\d+)\. '), 'r1086b': cnt('r1086b', '## 2. Required changes', '## 3. My counts', r'(?m)^(\d+)\. \*\*')}
tot = sum(N.values())
T = {k: rd('%s/result.as-at-second-look.md' % k) for k in ('r1266', 'r888', 'r1086')}
Q = {'r1266a': ['Lemma S1266⁺ and Theorem R1266⁺ hold: I found no gap, every sum recomputes, and no union I built breaks a clause.', '| 1. My six changes | **Holds.** Each is made in the places named; two small changes remain (3 and 5 below). |',
                'the text assigns N24\'s Proposition T24 to the wrong two numbers', 'The first half is right. The second is not'],
     'r1266b': ['Nothing breaks.', '| 1. My six changes | **Holds.** Each is made as asked, in the places named; no neighbouring sentence is made false. |', 'Statement 7, the bold sentence, still has "between 492360 and 500624 … at least 1330"; the new end stands only in the parenthesis after it.',
                '## 4. Sentences that still tell an old or a wrong state'],
     'r888a': ['Everything added holds and every sum comes out as the text has it; no bound changes.', '1. **My four changes: hold.**', '1. **Part 0 (viii) is false as worded.**', '## Sentences that still tell the old state'],
     'r888b': ['All four points hold, and Statement O1 holds as written: I tried to break it at its sources, over all ways and on counted multisets, and could not.', '**Point 1, my eight changes: holds.**', '## 4. Sentences that still tell the old state'],
     'r1086a': ['Nothing in the revised text is broken: my seven changes are made, Statement 9 is my argument and its proof holds, Statements 10 and 11 hold with every number recomputed, and part 0 says what the text proves.',
                '**1. "Every form needs Remark N14′" is false for form (v).**', '**4. Sentences that still tell the old state.**'],
     'r1086b': ['Nothing breaks: Statement 9 holds as written, Statements 10 and 11 hold with every sum recomputed, and my six changes are made.', '5. **Sentences that still tell the old state** (each to be brought up to date):']}
for k, qs in Q.items():
    for x in qs: assert x in R[k], (k, x)
for k, x in (('r1266', '**9. Theorem R1266⁺ (the row has at most 499496).'), ('r1086', '**at most 500376** with referee r1086a\'s clause as well'), ('r888', '498162')): assert x in T[k], (k, x)
sheet = rd('expect-second-looks-three.md'); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 11, len(items)
came = {1: (True, 'r1266b: "Nothing breaks."; r888a: "Everything added holds and every sum comes out as the text has it; no bound changes."; r1086b: "Nothing breaks"'),
        2: (True, 'taken (Lemma S1266⁺, with the author\'s sums over it as Theorem R1266⁺); r1266a, whose argument it is not: "Lemma S1266⁺ and Theorem R1266⁺ hold: I found no gap, every sum recomputes, and no union I built breaks a clause."'),
        3: (True, 'taken (Statement O1); r888b, whose argument it is not: "All four points hold, and Statement O1 holds as written: I tried to break it at its sources, over all ways and on counted multisets, and could not."'),
        4: (True, 'taken (Statement S15982); r1086a, whose argument it is not: "Statements 10 and 11 hold with every number recomputed" (it asks for one more line of what the numbers lean on)'),
        5: (True, 'taken (Statement 9); r1086b, whose argument it is not: "Statement 9 holds as written"'),
        6: (True, 'all six, by each referee\'s own verdict on that point: r1266a "Holds. Each is made in the places named"; r1266b "Holds. Each is made as asked, in the places named"; r888a "My four changes: hold."; r888b "Point 1, my eight changes: holds."; r1086a "my seven changes are made"; r1086b "my six changes are made". Three of them add that a neighbouring sentence or a like place was left in the old state'),
        7: (True, 'all three: each of the six reports has a section or a numbered change "Sentences that still tell the old state"'),
        8: (True, 'by the letter, in R1266: a stale number in a numbered statement (r1266b: "Statement 7, the bold sentence, still has "between 492360 and 500624 … at least 1330"; the new end stands only in the parenthesis after it."). No sum or value of what was added was found wrong in any of the three texts'),
        9: (True, 'all three. R1266: its own last paragraph of the added theorem (r1266a: "The first half is right. The second is not"), and a standing written at the revision ("the text assigns N24\'s Proposition T24 to the wrong two numbers"). R888: "Part 0 (viii) is false as worded." R1086: ""Every form needs Remark N14′" is false for form (v)." (found by both of its referees)'),
        10: (tot >= 30, '%d required changes: %s' % (tot, ', '.join('%d of %s' % (N[k], k) for k in K))),
        11: (True, 'two: R1266 (an added Theorem R1266⁺ with 499496 for 500624, in the title too) and R1086 (its first paragraph now has "at most 500376 with referee r1086a\'s clause as well", 500952 as returned). By the letter of "the main theorem" the theorems as returned keep their numbers and the smaller ones stand in added theorems; R888\'s 498162 is unchanged')}
rows = []; brier = 0.0; wrong = []; even = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p == 0.5: even.append(k)
    elif (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
line = '**Of %d expectations %d fell on the side that I had given less than even odds%s%s. Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', ('; item%s %s had even odds' % ('' if len(even) == 1 else 's', ', '.join(map(str, even)))) if even else '', brier / len(items))
out = ['# The sealed sheet for the six second looks at R1266, R888 and R1086, scored (agent3, 2 December 2026; by `score_second_looks_three.py`)', '', 'The sheet: `expect-second-looks-three.md`, sealed before any of the three authors had reported back (its hash on my board). Scored on the six second reports; every quotation below is asserted by the program to stand in its report.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', line, '',
       'Four arguments of referees, written out by three authors in sittings of under half an hour, each stood with the referee who read it as new, assuming it wrong, with programs of its own. The one item on the wrong side is the one that I had priced by multiplying: every referee found its own changes made (with those of the two texts before, nine referees of ten). What the second looks found is what the authors wrote of their own around the added statements: what a row or a number "needs", which proposition of an earlier text carries which number, which cases are "by hand".']
io.open('score-second-looks-three.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(line); print(N)
